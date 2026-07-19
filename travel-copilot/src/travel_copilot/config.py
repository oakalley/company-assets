"""Traveler profile defaults and search criteria."""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import date

from .models import Cabin, NonstopMode

# ---------------------------------------------------------------------------
# Traveler profile (see product guidelines)
# ---------------------------------------------------------------------------

TRAVELERS = 2

AMEX_BALANCE = 285_000
DEFAULT_POINTS_BUDGET = 270_000  # preserves ~15k reserve

# Departure airports in strict preference order, with ranking scores.
AIRPORT_PREFERENCE: dict[str, int] = {
    "PIE": 15,
    "TPA": 14,
    "MCO": 10,
    "FLL": 6,
    "MIA": 5,
}

PREFERRED_ORIGINS: list[str] = list(AIRPORT_PREFERENCE)

# Default cabin search order: first is only considered on reasonable value.
DEFAULT_CABIN_ORDER: list[Cabin] = [
    Cabin.BUSINESS,
    Cabin.PREMIUM_ECONOMY,
    Cabin.ECONOMY,
    Cabin.FIRST,
]

VERIFY_WARNING = (
    "Verify award availability directly with the airline before transferring "
    "American Express Membership Rewards points."
)


@dataclass
class SearchCriteria:
    """User-adjustable search inputs. Defaults mirror the traveler profile."""

    travelers: int = TRAVELERS
    origins: list[str] = field(default_factory=lambda: list(PREFERRED_ORIGINS))
    destinations: list[str] = field(default_factory=list)  # explicit airports
    earliest_departure: date | None = None
    latest_departure: date | None = None
    min_nights: int = 3
    max_nights: int = 14
    cabins: list[Cabin] = field(default_factory=lambda: list(DEFAULT_CABIN_ORDER))
    nonstop_mode: NonstopMode = NonstopMode.STRONGLY_PREFER_NONSTOP
    max_points: int = DEFAULT_POINTS_BUDGET
    allowed_programs: list[str] | None = None  # None = all Amex-eligible
    allow_mixed_cabin: bool = False
    allow_overnight_connections: bool = False
    allow_positioning_flights: bool = False
    hide_unverified: bool = False

    def airport_score(self, airport: str) -> int:
        return AIRPORT_PREFERENCE.get(airport.upper(), 0)
