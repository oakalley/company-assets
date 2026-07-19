"""Deterministic, transparent trip ranking.

No AI is involved in scoring — every component below is an explicit rule,
and the per-component breakdown is kept on each recommendation so the user
can see exactly why a trip ranked where it did.

Component weights (total 100):
    nonstop            38   highest-priority preference
    airport            15   PIE 15 / TPA 14 / MCO 10 / FLL 6 / MIA 5
    points efficiency  18   budget-share bands from the guidelines
    cabin              10   business-first default ordering
    trip length fit     5   center of the requested night range
    schedule            4   neutral when times are unknown
    taxes               4   lower cash outlay scores higher
    data confidence     6   verified > cached > unverified
"""

from __future__ import annotations

from .config import SearchCriteria
from .models import (
    Cabin,
    Confidence,
    PointsEstimate,
    Recommendation,
    RoundTrip,
    ScoreBreakdown,
)

NONSTOP_WEIGHT = 38.0
AIRPORT_WEIGHT = 15.0
POINTS_WEIGHT = 18.0
CABIN_WEIGHT = 10.0
LENGTH_WEIGHT = 5.0
SCHEDULE_WEIGHT = 4.0
TAXES_WEIGHT = 4.0
CONFIDENCE_WEIGHT = 6.0


def score_nonstop(trip: RoundTrip) -> float:
    out_stops = trip.outbound.effective_stops
    in_stops = trip.inbound.effective_stops
    if out_stops == 0 and in_stops == 0:
        return NONSTOP_WEIGHT
    if out_stops == 0 or in_stops == 0:
        return NONSTOP_WEIGHT * 0.55
    if out_stops <= 1 and in_stops <= 1:
        return NONSTOP_WEIGHT * 0.25
    return 0.0  # two-plus stops: heavily penalized (usually excluded earlier)


def score_airport(trip: RoundTrip, criteria: SearchCriteria) -> float:
    return float(criteria.airport_score(trip.origin))


def score_points_efficiency(points_total: int, budget: int) -> float:
    """Budget-share bands from the guidelines, mapped onto POINTS_WEIGHT."""
    if budget <= 0 or points_total > budget:
        return 0.0
    share = points_total / budget
    if share <= 0.50:
        return POINTS_WEIGHT  # excellent
    if share <= 0.65:
        return POINTS_WEIGHT * 0.80  # strong
    if share <= 0.80:
        return POINTS_WEIGHT * 0.55  # reasonable
    if share <= 0.90:
        return POINTS_WEIGHT * 0.30  # expensive
    return POINTS_WEIGHT * 0.10  # 90-100%: only for exceptional trips


def score_cabin(trip: RoundTrip) -> float:
    # Default preference order: business, premium economy, economy, first.
    # First does not automatically outrank business — it scores just below,
    # so it wins only when other components (usually points) favor it.
    return {
        Cabin.BUSINESS: CABIN_WEIGHT,
        Cabin.FIRST: CABIN_WEIGHT * 0.85,
        Cabin.PREMIUM_ECONOMY: CABIN_WEIGHT * 0.70,
        Cabin.ECONOMY: CABIN_WEIGHT * 0.40,
    }[trip.cabin]


def score_trip_length(trip: RoundTrip, criteria: SearchCriteria) -> float:
    lo, hi = criteria.min_nights, criteria.max_nights
    if not (lo <= trip.nights <= hi):
        return 0.0
    if hi == lo:
        return LENGTH_WEIGHT
    # Full marks at the center of the requested range, tapering to 60% at
    # the edges — an in-range trip is never punished harshly for length.
    center = (lo + hi) / 2
    half_span = (hi - lo) / 2
    distance = abs(trip.nights - center) / half_span
    return LENGTH_WEIGHT * (1.0 - 0.4 * distance)


def score_schedule(trip: RoundTrip) -> float:
    """Neutral without timing data; penalize red-eye-style departures when known."""
    known = [
        seg.departs_at
        for opt in (trip.outbound, trip.inbound)
        for seg in opt.segments[:1]
        if seg.departs_at is not None
    ]
    if not known:
        return SCHEDULE_WEIGHT * 0.5  # unknown: neutral, not rewarded
    score = SCHEDULE_WEIGHT
    for dt in known:
        if dt.hour < 6 or dt.hour >= 23:
            score -= SCHEDULE_WEIGHT * 0.25
    return max(score, 0.0)


def score_taxes(trip: RoundTrip, travelers: int) -> float:
    taxes = [
        opt.taxes_fees for opt in (trip.outbound, trip.inbound) if opt.taxes_fees
    ]
    if not taxes:
        return TAXES_WEIGHT * 0.5  # unknown: neutral
    total = sum(taxes) * travelers
    if total <= 200:
        return TAXES_WEIGHT
    if total <= 600:
        return TAXES_WEIGHT * 0.75
    if total <= 1200:
        return TAXES_WEIGHT * 0.40
    return TAXES_WEIGHT * 0.10  # heavy carrier surcharges


def score_confidence(trip: RoundTrip) -> float:
    return {
        Confidence.VERIFIED: CONFIDENCE_WEIGHT,
        Confidence.CACHED: CONFIDENCE_WEIGHT * 0.6,
        Confidence.UNVERIFIED: CONFIDENCE_WEIGHT * 0.2,
    }[trip.confidence]


def build_recommendation(
    trip: RoundTrip, points: PointsEstimate, criteria: SearchCriteria
) -> Recommendation:
    breakdown = ScoreBreakdown(
        nonstop=score_nonstop(trip),
        airport=score_airport(trip, criteria),
        points_efficiency=score_points_efficiency(
            points.amex_points_total, criteria.max_points
        ),
        cabin=score_cabin(trip),
        schedule=score_schedule(trip),
        trip_length=score_trip_length(trip, criteria),
        taxes=score_taxes(trip, criteria.travelers),
        confidence=score_confidence(trip),
    )
    return Recommendation(
        trip=trip,
        points=points,
        score=breakdown,
        highlights=_highlights(trip, points, criteria),
        concerns=_concerns(trip, points, criteria),
        verification_steps=[
            "Current award availability on the airline's own website",
            "Transfer ratio and any active transfer bonus",
            "Taxes, fees, and carrier surcharges",
            "Exact flight numbers, times, and cabin for every segment",
        ],
    )


def rank(recommendations: list[Recommendation]) -> list[Recommendation]:
    """Deterministic ordering: score desc, then fewer points, then preferred
    airport order, then earlier departure — fully reproducible."""
    return sorted(
        recommendations,
        key=lambda r: (
            -r.score.total,
            r.points.amex_points_total,
            -r.score.airport,
            r.trip.outbound.travel_date,
            r.trip.origin,
            r.trip.destination,
        ),
    )


def _highlights(
    trip: RoundTrip, points: PointsEstimate, criteria: SearchCriteria
) -> list[str]:
    notes: list[str] = []
    out_ns = trip.outbound.effective_stops == 0
    in_ns = trip.inbound.effective_stops == 0
    if out_ns and in_ns:
        notes.append("Nonstop in both directions")
    elif out_ns or in_ns:
        notes.append("Nonstop in one direction")
    if criteria.airport_score(trip.origin) >= 10:
        notes.append(f"Preferred departure airport ({trip.origin})")
    share = points.amex_points_total / criteria.max_points if criteria.max_points else 1
    if share <= 0.50:
        notes.append("Uses half the points budget or less")
    elif share <= 0.65:
        notes.append("Strong points value")
    if trip.cabin in (Cabin.BUSINESS, Cabin.FIRST):
        notes.append(f"{trip.cabin.display_name} class for both travelers")
    seats = trip.min_seats
    if seats is not None and seats >= criteria.travelers:
        notes.append(f"{seats} award seats showing")
    return notes


def _concerns(
    trip: RoundTrip, points: PointsEstimate, criteria: SearchCriteria
) -> list[str]:
    notes: list[str] = []
    if trip.min_seats is None:
        notes.append("Seat count for two travelers is not confirmed")
    if trip.confidence is not Confidence.VERIFIED:
        notes.append("Based on cached data; availability may have changed")
    if trip.outbound.effective_stops > 0 or trip.inbound.effective_stops > 0:
        notes.append("Itinerary includes at least one connection")
    share = points.amex_points_total / criteria.max_points if criteria.max_points else 1
    if share > 0.90:
        notes.append("Uses over 90% of the points budget")
    elif share > 0.80:
        notes.append("Expensive relative to the points budget")
    taxes = [o.taxes_fees for o in (trip.outbound, trip.inbound) if o.taxes_fees]
    if taxes and sum(taxes) * criteria.travelers > 1200:
        notes.append("High taxes/surcharges for two travelers")
    return notes
