from datetime import date

from conftest import make_option
from travel_copilot.eligibility import option_exclusions, trip_exclusions
from travel_copilot.models import Cabin, ExclusionReason, NonstopMode, RoundTrip


def rt(out_kwargs=None, in_kwargs=None):
    out = make_option(**(out_kwargs or {}))
    inbound_defaults = dict(
        origin="CDG", destination="TPA", travel_date=date(2026, 9, 20)
    )
    inbound_defaults.update(in_kwargs or {})
    return RoundTrip(outbound=out, inbound=make_option(**inbound_defaults))


def test_single_seat_excluded(criteria):
    assert ExclusionReason.INSUFFICIENT_SEATS in option_exclusions(
        make_option(seats=1), criteria
    )


def test_two_seats_pass(criteria):
    assert option_exclusions(make_option(seats=2), criteria) == []


def test_unknown_seats_kept_unless_hidden(criteria):
    opt = make_option(seats=None)
    assert ExclusionReason.UNVERIFIED_SEATS not in option_exclusions(opt, criteria)
    criteria.hide_unverified = True
    assert ExclusionReason.UNVERIFIED_SEATS in option_exclusions(opt, criteria)


def test_non_partner_program_excluded(criteria):
    assert ExclusionReason.NOT_TRANSFER_PARTNER in option_exclusions(
        make_option(source="united"), criteria
    )
    assert ExclusionReason.NOT_TRANSFER_PARTNER in option_exclusions(
        make_option(source="unknown_program"), criteria
    )


def test_nonstop_only_mode_rejects_connections(criteria):
    criteria.nonstop_mode = NonstopMode.NONSTOP_ONLY
    assert ExclusionReason.CONNECTION_IN_NONSTOP_MODE in option_exclusions(
        make_option(direct=False), criteria
    )


def test_strongly_prefer_keeps_one_stop_excludes_two(criteria):
    one_stop = make_option(direct=False, stops=1)
    assert option_exclusions(one_stop, criteria) == []
    two_stop = make_option(direct=False, stops=2)
    assert ExclusionReason.TOO_MANY_STOPS in option_exclusions(two_stop, criteria)


def test_overnight_connection_excluded_by_default(criteria):
    opt = make_option(direct=False, stops=1, overnight_connection=True)
    assert ExclusionReason.OVERNIGHT_CONNECTION in option_exclusions(opt, criteria)
    criteria.allow_overnight_connections = True
    assert ExclusionReason.OVERNIGHT_CONNECTION not in option_exclusions(opt, criteria)


def test_over_budget_trip_rejected(criteria):
    trip = rt()
    assert ExclusionReason.OVER_BUDGET in trip_exclusions(trip, 280_000, criteria)
    assert ExclusionReason.OVER_BUDGET not in trip_exclusions(trip, 220_000, criteria)


def test_trip_length_bounds(criteria):
    short = rt(in_kwargs={"travel_date": date(2026, 9, 14)})  # 2 nights
    assert ExclusionReason.TRIP_LENGTH in trip_exclusions(short, 100_000, criteria)
    good = rt()  # 8 nights
    assert ExclusionReason.TRIP_LENGTH not in trip_exclusions(good, 100_000, criteria)


def test_mixed_cabin_round_trip_rejected(criteria):
    trip = rt(in_kwargs={"cabin": Cabin.ECONOMY})
    assert ExclusionReason.MIXED_CABIN in trip_exclusions(trip, 100_000, criteria)
    criteria.allow_mixed_cabin = True
    assert ExclusionReason.MIXED_CABIN not in trip_exclusions(trip, 100_000, criteria)
