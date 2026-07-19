"""Amex Membership Rewards points math.

Distinguishes airline miles from Amex points, applies the configured transfer
ratio (with a bonus only when its window covers today), and rounds
conservatively: transfers happen in program increments, so the estimate is
rounded *up* to the increment that fully covers the miles needed. All outputs
are estimates until ratios and award pricing are verified.
"""

from __future__ import annotations

import math
from datetime import date

from .models import PointsEstimate, RoundTrip
from .partners import TransferPartner


def amex_points_for_miles(
    miles: int, partner: TransferPartner, on: date
) -> int:
    """Amex points needed to yield at least ``miles`` in the partner program."""
    ratio = partner.effective_ratio(on)
    if ratio <= 0:
        raise ValueError(f"Invalid transfer ratio for {partner.program_name}")
    raw_points = miles / ratio
    increment = max(partner.transfer_increment, 1)
    return int(math.ceil(raw_points / increment) * increment)


def estimate_round_trip(
    trip: RoundTrip, partner: TransferPartner, travelers: int, on: date
) -> PointsEstimate:
    """Complete estimate for all travelers, both directions."""
    miles_per_traveler = trip.miles_per_traveler
    miles_total = miles_per_traveler * travelers
    ratio = partner.effective_ratio(on)
    bonus = ratio / partner.ratio - 1.0 if partner.ratio else 0.0
    return PointsEstimate(
        airline_miles_per_traveler=miles_per_traveler,
        airline_miles_total=miles_total,
        transfer_ratio=partner.ratio,
        transfer_bonus=round(bonus, 4),
        amex_points_total=amex_points_for_miles(miles_total, partner, on),
        program_name=partner.program_name,
    )
