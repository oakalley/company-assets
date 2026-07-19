import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

import pytest

from travel_copilot.config import SearchCriteria
from travel_copilot.models import AwardOption, Cabin, Confidence


def make_option(
    origin="TPA",
    destination="CDG",
    travel_date=date(2026, 9, 12),
    cabin=Cabin.BUSINESS,
    source="flyingblue",
    miles=55_000,
    seats=2,
    direct=True,
    **kwargs,
) -> AwardOption:
    return AwardOption(
        availability_id=f"{origin}-{destination}-{travel_date}-{cabin.value}-{source}",
        origin=origin,
        destination=destination,
        travel_date=travel_date,
        cabin=cabin,
        source=source,
        miles_per_traveler=miles,
        remaining_seats=seats,
        direct=direct,
        confidence=Confidence.CACHED if seats else Confidence.UNVERIFIED,
        **kwargs,
    )


@pytest.fixture
def criteria() -> SearchCriteria:
    return SearchCriteria(
        destinations=["CDG"],
        earliest_departure=date(2026, 9, 1),
        latest_departure=date(2026, 9, 30),
        min_nights=5,
        max_nights=10,
    )
