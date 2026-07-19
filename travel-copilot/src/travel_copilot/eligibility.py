"""Eligibility rules: why a trip is rejected, never silently.

Each check returns the full list of applicable exclusion reasons so the
pipeline can tally and display them (e.g. "17 results exceeded the points
budget") instead of dropping results without explanation.
"""

from __future__ import annotations

from .config import SearchCriteria
from .models import (
    AwardOption,
    Cabin,
    Confidence,
    ExclusionReason,
    NonstopMode,
    RoundTrip,
)
from .partners import get_partner


def option_exclusions(
    option: AwardOption, criteria: SearchCriteria
) -> list[ExclusionReason]:
    """Rules that can be applied to a single direction before pairing."""
    reasons: list[ExclusionReason] = []

    partner = get_partner(option.source)
    if partner is None or not partner.amex_eligible:
        reasons.append(ExclusionReason.NOT_TRANSFER_PARTNER)
    if criteria.allowed_programs is not None and option.source not in [
        s.lower() for s in criteria.allowed_programs
    ]:
        reasons.append(ExclusionReason.NOT_TRANSFER_PARTNER)

    if option.remaining_seats is not None and option.remaining_seats < criteria.travelers:
        reasons.append(ExclusionReason.INSUFFICIENT_SEATS)
    if option.remaining_seats is None and criteria.hide_unverified:
        reasons.append(ExclusionReason.UNVERIFIED_SEATS)

    if option.mixed_cabin and not criteria.allow_mixed_cabin:
        reasons.append(ExclusionReason.MIXED_CABIN)

    if criteria.nonstop_mode is NonstopMode.NONSTOP_ONLY and option.effective_stops > 0:
        reasons.append(ExclusionReason.CONNECTION_IN_NONSTOP_MODE)
    if (
        criteria.nonstop_mode is NonstopMode.STRONGLY_PREFER_NONSTOP
        and option.effective_stops >= 2
    ):
        reasons.append(ExclusionReason.TOO_MANY_STOPS)

    if option.overnight_connection and not criteria.allow_overnight_connections:
        reasons.append(ExclusionReason.OVERNIGHT_CONNECTION)
    if option.separate_ticket and not criteria.allow_positioning_flights:
        reasons.append(ExclusionReason.POSITIONING_REQUIRED)

    if option.miles_per_traveler <= 0:
        reasons.append(ExclusionReason.INCOMPLETE_DATA)

    return reasons


def trip_exclusions(
    trip: RoundTrip, amex_points_total: int, criteria: SearchCriteria
) -> list[ExclusionReason]:
    """Rules for a paired round trip (assumes both directions passed above)."""
    reasons: list[ExclusionReason] = []

    if amex_points_total > criteria.max_points:
        reasons.append(ExclusionReason.OVER_BUDGET)

    if not (criteria.min_nights <= trip.nights <= criteria.max_nights):
        reasons.append(ExclusionReason.TRIP_LENGTH)

    if trip.outbound.cabin is not trip.inbound.cabin and not criteria.allow_mixed_cabin:
        reasons.append(ExclusionReason.MIXED_CABIN)

    seats = trip.min_seats
    if seats is not None and seats < criteria.travelers:
        reasons.append(ExclusionReason.INSUFFICIENT_SEATS)
    if seats is None and criteria.hide_unverified:
        reasons.append(ExclusionReason.UNVERIFIED_SEATS)

    if trip.confidence is Confidence.UNVERIFIED and criteria.hide_unverified:
        reasons.append(ExclusionReason.UNVERIFIED_SEATS)

    return reasons


def first_class_reasonable_value(
    trip: RoundTrip, business_alternatives: list[int]
) -> bool:
    """First class only counts as reasonable value when it does not require
    substantially more points than known business-class options on the route.

    ``business_alternatives`` is a list of business-class round-trip mileage
    costs for comparable trips; with no comparison data, first class is kept
    but callers should rank it below business by default.
    """
    if trip.cabin is not Cabin.FIRST or not business_alternatives:
        return True
    cheapest_business = min(business_alternatives)
    return trip.miles_per_traveler <= cheapest_business * 1.25
