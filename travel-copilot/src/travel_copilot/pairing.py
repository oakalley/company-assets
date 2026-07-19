"""Pair outbound and return award options into complete round trips.

Round trips return to the same Florida airport the traveler departed from,
use the same mileage program (a single transfer target), and by default the
same cabin in both directions (mixed cabins are excluded elsewhere when
disallowed).
"""

from __future__ import annotations

from .config import SearchCriteria
from .models import AwardOption, RoundTrip


def pair_round_trips(
    outbounds: list[AwardOption],
    inbounds: list[AwardOption],
    criteria: SearchCriteria,
) -> tuple[list[RoundTrip], list[AwardOption]]:
    """Build all valid round-trip pairings.

    Returns ``(trips, unmatched_outbounds)`` — outbounds with no compatible
    return are surfaced so the pipeline can count them as exclusions rather
    than dropping them silently.
    """
    trips: list[RoundTrip] = []
    unmatched: list[AwardOption] = []
    # Index returns by (origin=destination of outbound, destination=origin,
    # program, cabin) for O(1) candidate lookup.
    index: dict[tuple[str, str, str, str], list[AwardOption]] = {}
    for ret in inbounds:
        key = (ret.origin, ret.destination, ret.source, ret.cabin.value)
        index.setdefault(key, []).append(ret)

    for out in outbounds:
        key = (out.destination, out.origin, out.source, out.cabin.value)
        matched = False
        for ret in index.get(key, []):
            nights = (ret.travel_date - out.travel_date).days
            if criteria.min_nights <= nights <= criteria.max_nights:
                trips.append(RoundTrip(outbound=out, inbound=ret))
                matched = True
        if not matched:
            unmatched.append(out)
    return trips, unmatched
