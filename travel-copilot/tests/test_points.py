from datetime import date

import pytest

from conftest import make_option
from travel_copilot.models import RoundTrip
from travel_copilot.partners import REGISTRY, TransferPartner, get_partner
from travel_copilot.points import amex_points_for_miles, estimate_round_trip

TODAY = date(2026, 7, 19)


def test_one_to_one_rounds_up_to_increment():
    partner = get_partner("flyingblue")
    assert amex_points_for_miles(55_500, partner, TODAY) == 56_000
    assert amex_points_for_miles(55_000, partner, TODAY) == 55_000


def test_jetblue_ratio_and_increment():
    jetblue = get_partner("jetblue")
    # 0.8 ratio: 20,000 TrueBlue needs 25,000 MR; increment 250.
    assert amex_points_for_miles(20_000, jetblue, TODAY) == 25_000
    assert amex_points_for_miles(20_100, jetblue, TODAY) == 25_250


def test_bonus_applies_only_within_window():
    partner = TransferPartner(
        source="testair", program_name="Test Air", amex_eligible=True,
        ratio=1.0, transfer_increment=1000, bonus=0.25,
        bonus_start=date(2026, 7, 1), bonus_end=date(2026, 7, 31),
    )
    # In window: 100k miles needs 80k points (100k / 1.25).
    assert amex_points_for_miles(100_000, partner, date(2026, 7, 15)) == 80_000
    # Outside window: full 100k.
    assert amex_points_for_miles(100_000, partner, date(2026, 8, 1)) == 100_000


def test_round_trip_estimate_covers_both_travelers_and_directions():
    trip = RoundTrip(
        outbound=make_option(miles=55_000),
        inbound=make_option(
            origin="CDG", destination="TPA",
            travel_date=date(2026, 9, 20), miles=55_000,
        ),
    )
    est = estimate_round_trip(trip, get_partner("flyingblue"), travelers=2, on=TODAY)
    assert est.airline_miles_per_traveler == 110_000
    assert est.airline_miles_total == 220_000
    assert est.amex_points_total == 220_000
    assert est.transfer_bonus == 0.0


def test_no_bonus_assumed_without_configuration():
    for partner in REGISTRY.values():
        if partner.amex_eligible:
            assert partner.effective_ratio(TODAY) == pytest.approx(partner.ratio)
