"""End-to-end search pipeline implementing the tiered Seats.aero strategy:

1. Broad cached searches (outbound and return legs)
2. Filter origins/destinations/dates/cabins/programs
3. Require or prioritize two-traveler availability
4. Preliminary ranking
5. Detail lookups for shortlisted candidates only
6. Validate nonstop status, seats, cabin, segments
7. Pair outbound + return into complete trips
8. Estimate total Amex points
9. Final deterministic ranking, with exclusion tallies throughout
"""

from __future__ import annotations

import logging
from dataclasses import dataclass, field
from datetime import date, timedelta

from .config import SearchCriteria
from .eligibility import option_exclusions, trip_exclusions
from .models import (
    AwardOption,
    ExclusionReason,
    ExclusionTally,
    Recommendation,
    RoundTrip,
)
from .pairing import pair_round_trips
from .partners import amex_eligible_sources, get_partner
from .points import estimate_round_trip
from .ranking import build_recommendation, rank
from .seats_aero import SeatsAeroClient, apply_trip_details

logger = logging.getLogger(__name__)

# Detail lookups are limited to the strongest candidates to avoid
# unnecessary API calls (guidelines: no detail request per raw result).
DEFAULT_SHORTLIST_SIZE = 20


@dataclass
class SearchReport:
    recommendations: list[Recommendation] = field(default_factory=list)
    exclusions: ExclusionTally = field(default_factory=ExclusionTally)
    raw_outbound_count: int = 0
    raw_return_count: int = 0
    searched_destinations: list[str] = field(default_factory=list)


def run_search(
    client: SeatsAeroClient,
    criteria: SearchCriteria,
    today: date | None = None,
    shortlist_size: int = DEFAULT_SHORTLIST_SIZE,
    fetch_details: bool = True,
) -> SearchReport:
    today = today or date.today()
    report = SearchReport(searched_destinations=list(criteria.destinations))
    if not criteria.destinations:
        raise ValueError(
            "No destinations resolved. Specify airports or a known "
            "destination group; this tool does not search 'everywhere'."
        )
    if criteria.earliest_departure is None or criteria.latest_departure is None:
        raise ValueError("Both earliest and latest departure dates are required.")

    sources = criteria.allowed_programs or amex_eligible_sources()
    only_direct = False  # keep connections in cache pull; modes filter later

    # -- Steps 1-2: broad cached searches, one call per direction ----------
    outbounds: list[AwardOption] = []
    return_start = criteria.earliest_departure + timedelta(days=criteria.min_nights)
    return_end = criteria.latest_departure + timedelta(days=criteria.max_nights)
    inbounds: list[AwardOption] = []
    for cabin in criteria.cabins:
        outbounds.extend(
            client.cached_search_all(
                origins=criteria.origins,
                destinations=criteria.destinations,
                start_date=criteria.earliest_departure,
                end_date=criteria.latest_departure,
                cabin=cabin,
                sources=sources,
                only_direct=only_direct,
            )
        )
        inbounds.extend(
            client.cached_search_all(
                origins=criteria.destinations,
                destinations=criteria.origins,
                start_date=return_start,
                end_date=return_end,
                cabin=cabin,
                sources=sources,
                only_direct=only_direct,
            )
        )
    report.raw_outbound_count = len(outbounds)
    report.raw_return_count = len(inbounds)
    logger.info(
        "Cached search returned %d outbound / %d return options",
        len(outbounds),
        len(inbounds),
    )

    # -- Step 3: per-direction eligibility with exclusion tracking ---------
    outbounds = _filter_options(outbounds, criteria, report.exclusions)
    inbounds = _filter_options(inbounds, criteria, report.exclusions)

    # -- Step 7 (early): pair into candidate round trips -------------------
    trips, unmatched = pair_round_trips(outbounds, inbounds, criteria)
    if unmatched:
        report.exclusions.add(ExclusionReason.NO_COMPATIBLE_RETURN, len(unmatched))

    # -- Steps 4 + 8: preliminary estimate & rank, then shortlist ----------
    candidates: list[Recommendation] = []
    for trip in trips:
        partner = get_partner(trip.source)
        if partner is None or not partner.amex_eligible:
            report.exclusions.add(ExclusionReason.NOT_TRANSFER_PARTNER)
            continue
        points = estimate_round_trip(trip, partner, criteria.travelers, today)
        reasons = trip_exclusions(trip, points.amex_points_total, criteria)
        if reasons:
            for reason in reasons:
                report.exclusions.add(reason)
            continue
        candidates.append(build_recommendation(trip, points, criteria))
    candidates = rank(candidates)

    # -- Steps 5-6: detail lookups for the shortlist only ------------------
    shortlist = candidates[:shortlist_size]
    if fetch_details:
        shortlist = _verify_shortlist(client, shortlist, criteria, today, report)

    report.recommendations = rank(shortlist)
    return report


def _filter_options(
    options: list[AwardOption],
    criteria: SearchCriteria,
    tally: ExclusionTally,
) -> list[AwardOption]:
    kept: list[AwardOption] = []
    for opt in options:
        reasons = option_exclusions(opt, criteria)
        if reasons:
            for reason in reasons:
                tally.add(reason)
        else:
            kept.append(opt)
    return kept


def _verify_shortlist(
    client: SeatsAeroClient,
    shortlist: list[Recommendation],
    criteria: SearchCriteria,
    today: date,
    report: SearchReport,
) -> list[Recommendation]:
    """Refine shortlisted trips with /trips detail data and re-validate.

    One detail call per distinct availability entry; results are cached so a
    leg shared by several pairings is fetched once.
    """
    detail_cache: dict[str, list[dict]] = {}

    def details(availability_id: str) -> list[dict]:
        if availability_id not in detail_cache:
            try:
                detail_cache[availability_id] = client.trip_details(availability_id)
            except Exception as exc:  # keep cached-level data on detail failure
                logger.warning("Detail lookup failed for %s: %s", availability_id, exc)
                detail_cache[availability_id] = []
        return detail_cache[availability_id]

    verified: list[Recommendation] = []
    for rec in shortlist:
        trip = rec.trip
        for opt in (trip.outbound, trip.inbound):
            trip_data = details(opt.availability_id)
            if trip_data:
                apply_trip_details(opt, trip_data)
        # Re-run eligibility with the refined data.
        leg_reasons = option_exclusions(trip.outbound, criteria) + option_exclusions(
            trip.inbound, criteria
        )
        partner = get_partner(trip.source)
        if partner is None:
            report.exclusions.add(ExclusionReason.NOT_TRANSFER_PARTNER)
            continue
        points = estimate_round_trip(trip, partner, criteria.travelers, today)
        reasons = leg_reasons + trip_exclusions(
            trip, points.amex_points_total, criteria
        )
        if reasons:
            for reason in set(reasons):
                report.exclusions.add(reason)
            continue
        verified.append(build_recommendation(trip, points, criteria))
    return verified
