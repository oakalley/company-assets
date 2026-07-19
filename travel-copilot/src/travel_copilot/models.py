"""Core domain models for Travel Copilot."""

from __future__ import annotations

import enum
from dataclasses import dataclass, field
from datetime import date, datetime


class Cabin(enum.Enum):
    ECONOMY = "economy"
    PREMIUM_ECONOMY = "premium_economy"
    BUSINESS = "business"
    FIRST = "first"

    @property
    def seats_aero_code(self) -> str:
        return {
            Cabin.ECONOMY: "Y",
            Cabin.PREMIUM_ECONOMY: "W",
            Cabin.BUSINESS: "J",
            Cabin.FIRST: "F",
        }[self]

    @classmethod
    def from_seats_aero_code(cls, code: str) -> "Cabin":
        return {
            "Y": cls.ECONOMY,
            "W": cls.PREMIUM_ECONOMY,
            "J": cls.BUSINESS,
            "F": cls.FIRST,
        }[code.upper()]

    @property
    def display_name(self) -> str:
        return {
            Cabin.ECONOMY: "Economy",
            Cabin.PREMIUM_ECONOMY: "Premium economy",
            Cabin.BUSINESS: "Business",
            Cabin.FIRST: "First",
        }[self]


class NonstopMode(enum.Enum):
    """Search modes for connection tolerance."""

    NONSTOP_ONLY = "nonstop_only"
    STRONGLY_PREFER_NONSTOP = "strongly_prefer_nonstop"  # default
    ALLOW_CONNECTIONS = "allow_connections"


class Confidence(enum.Enum):
    """How much the underlying availability data can be trusted."""

    VERIFIED = "verified"  # seat count and segments confirmed via detail lookup
    CACHED = "cached"  # cached search result; seat count present but unverified
    UNVERIFIED = "unverified"  # seat count missing or ambiguous


class ExclusionReason(enum.Enum):
    INSUFFICIENT_SEATS = "fewer than two seats available"
    UNVERIFIED_SEATS = "seat count could not be verified"
    OVER_BUDGET = "estimated points exceed the selected budget"
    NOT_TRANSFER_PARTNER = "mileage program is not an Amex transfer partner"
    NO_COMPATIBLE_RETURN = "no compatible return flight"
    TRIP_LENGTH = "trip length outside the requested range"
    MIXED_CABIN = "mixed cabins not allowed"
    CONNECTION_IN_NONSTOP_MODE = "connection present in nonstop-only mode"
    TOO_MANY_STOPS = "two or more stops"
    POSITIONING_REQUIRED = "requires a separate-ticket positioning flight"
    OVERNIGHT_CONNECTION = "overnight connection not allowed"
    INCOMPLETE_DATA = "data too incomplete for a reliable recommendation"


@dataclass
class Segment:
    """A single flight segment, available when trip details are retrieved."""

    flight_number: str | None = None
    operating_carrier: str | None = None
    origin: str | None = None
    destination: str | None = None
    departs_at: datetime | None = None
    arrives_at: datetime | None = None


@dataclass
class AwardOption:
    """One direction of award availability, normalized from Seats.aero data.

    ``availability_id`` allows a follow-up trip-detail lookup for shortlisted
    results only, per the tiered search strategy.
    """

    availability_id: str
    origin: str
    destination: str
    travel_date: date
    cabin: Cabin
    source: str  # Seats.aero mileage-program identifier, e.g. "flyingblue"
    miles_per_traveler: int
    remaining_seats: int | None
    direct: bool
    stops: int | None = None  # known only after detail lookup; None = unknown
    taxes_fees: float | None = None  # per traveler, in taxes_currency
    taxes_currency: str | None = None
    mixed_cabin: bool = False
    confidence: Confidence = Confidence.CACHED
    segments: list[Segment] = field(default_factory=list)
    overnight_connection: bool = False
    separate_ticket: bool = False

    @property
    def effective_stops(self) -> int:
        """Best-known stop count. Direct flag implies zero stops."""
        if self.stops is not None:
            return self.stops
        return 0 if self.direct else 1

    @property
    def seats_known(self) -> bool:
        return self.remaining_seats is not None and self.remaining_seats > 0


@dataclass
class RoundTrip:
    """A paired outbound + return forming a complete trip candidate."""

    outbound: AwardOption
    inbound: AwardOption

    @property
    def origin(self) -> str:
        return self.outbound.origin

    @property
    def destination(self) -> str:
        return self.outbound.destination

    @property
    def nights(self) -> int:
        return (self.inbound.travel_date - self.outbound.travel_date).days

    @property
    def cabin(self) -> Cabin:
        return self.outbound.cabin

    @property
    def source(self) -> str:
        return self.outbound.source

    @property
    def miles_per_traveler(self) -> int:
        return self.outbound.miles_per_traveler + self.inbound.miles_per_traveler

    @property
    def confidence(self) -> Confidence:
        order = [Confidence.UNVERIFIED, Confidence.CACHED, Confidence.VERIFIED]
        return min(
            (self.outbound.confidence, self.inbound.confidence), key=order.index
        )

    @property
    def min_seats(self) -> int | None:
        seats = [
            s
            for s in (self.outbound.remaining_seats, self.inbound.remaining_seats)
            if s is not None
        ]
        if len(seats) < 2:
            return None
        return min(seats)


@dataclass
class PointsEstimate:
    """Amex points math for a round trip, always labeled an estimate."""

    airline_miles_per_traveler: int
    airline_miles_total: int  # both travelers, both directions
    transfer_ratio: float  # airline miles received per Amex point
    transfer_bonus: float  # e.g. 0.25 for a 25% bonus; 0 when none active
    amex_points_total: int  # conservative (rounded up to transfer increment)
    program_name: str


@dataclass
class ScoreBreakdown:
    """Per-component scores so ranking stays transparent."""

    nonstop: float = 0.0
    airport: float = 0.0
    points_efficiency: float = 0.0
    cabin: float = 0.0
    schedule: float = 0.0
    trip_length: float = 0.0
    taxes: float = 0.0
    confidence: float = 0.0

    @property
    def total(self) -> float:
        return round(
            self.nonstop
            + self.airport
            + self.points_efficiency
            + self.cabin
            + self.schedule
            + self.trip_length
            + self.taxes
            + self.confidence,
            1,
        )


@dataclass
class Recommendation:
    """A ranked, complete trip recommendation ready for presentation."""

    trip: RoundTrip
    points: PointsEstimate
    score: ScoreBreakdown
    highlights: list[str] = field(default_factory=list)
    concerns: list[str] = field(default_factory=list)
    verification_steps: list[str] = field(default_factory=list)


@dataclass
class ExclusionTally:
    """Counts of excluded results by reason, so nothing is dropped silently."""

    counts: dict[ExclusionReason, int] = field(default_factory=dict)

    def add(self, reason: ExclusionReason, n: int = 1) -> None:
        self.counts[reason] = self.counts.get(reason, 0) + n

    @property
    def total(self) -> int:
        return sum(self.counts.values())

    def summary_lines(self) -> list[str]:
        return [
            f"{count} result{'s' if count != 1 else ''} excluded: {reason.value}"
            for reason, count in sorted(
                self.counts.items(), key=lambda kv: -kv[1]
            )
        ]
