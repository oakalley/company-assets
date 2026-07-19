from datetime import date

from conftest import make_option
from travel_copilot.models import Cabin, RoundTrip
from travel_copilot.pairing import pair_round_trips
from travel_copilot.partners import get_partner
from travel_copilot.points import estimate_round_trip
from travel_copilot.ranking import build_recommendation, rank

TODAY = date(2026, 7, 19)


def test_pairing_requires_same_airport_program_cabin(criteria):
    out = make_option()  # TPA -> CDG flyingblue business
    good_ret = make_option(origin="CDG", destination="TPA", travel_date=date(2026, 9, 20))
    wrong_airport = make_option(origin="CDG", destination="MCO", travel_date=date(2026, 9, 20))
    wrong_program = make_option(
        origin="CDG", destination="TPA", travel_date=date(2026, 9, 20), source="aeroplan"
    )
    trips, unmatched = pair_round_trips([out], [good_ret, wrong_airport, wrong_program], criteria)
    assert len(trips) == 1
    assert trips[0].inbound is good_ret
    assert unmatched == []


def test_pairing_respects_night_range(criteria):
    out = make_option()
    too_soon = make_option(origin="CDG", destination="TPA", travel_date=date(2026, 9, 14))
    trips, unmatched = pair_round_trips([out], [too_soon], criteria)
    assert trips == []
    assert unmatched == [out]


def _rec(criteria, out_kwargs=None, in_kwargs=None):
    out = make_option(**(out_kwargs or {}))
    ret_defaults = dict(origin="CDG", destination="TPA", travel_date=date(2026, 9, 20))
    ret_defaults.update(in_kwargs or {})
    # Mirror origin/destination onto the return leg based on outbound.
    ret_defaults["origin"] = out.destination
    ret_defaults["destination"] = out.origin
    trip = RoundTrip(outbound=out, inbound=make_option(**ret_defaults))
    points = estimate_round_trip(trip, get_partner(trip.source), 2, TODAY)
    return build_recommendation(trip, points, criteria)


def test_nonstop_outranks_cheaper_connecting(criteria):
    nonstop = _rec(criteria, {"miles": 60_000}, {"miles": 60_000})
    cheaper_connecting = _rec(
        criteria,
        {"miles": 35_000, "direct": False, "stops": 1},
        {"miles": 35_000, "direct": False, "stops": 1},
    )
    ranked = rank([cheaper_connecting, nonstop])
    assert ranked[0] is nonstop


def test_nonstop_tpa_outranks_connecting_pie(criteria):
    tpa_nonstop = _rec(criteria, {"origin": "TPA"})
    pie_connecting = _rec(criteria, {"origin": "PIE", "direct": False, "stops": 1})
    ranked = rank([pie_connecting, tpa_nonstop])
    assert ranked[0] is tpa_nonstop


def test_pie_preferred_over_tpa_all_else_equal(criteria):
    pie = _rec(criteria, {"origin": "PIE"})
    tpa = _rec(criteria, {"origin": "TPA"})
    ranked = rank([tpa, pie])
    assert ranked[0] is pie


def test_first_class_does_not_outrank_business_at_higher_cost(criteria):
    business = _rec(criteria, {"cabin": Cabin.BUSINESS, "miles": 55_000},
                    {"cabin": Cabin.BUSINESS, "miles": 55_000})
    pricey_first = _rec(criteria, {"cabin": Cabin.FIRST, "miles": 90_000},
                        {"cabin": Cabin.FIRST, "miles": 90_000})
    ranked = rank([pricey_first, business])
    assert ranked[0] is business


def test_cheaper_points_wins_within_same_tier(criteria):
    cheap = _rec(criteria, {"miles": 40_000}, {"miles": 40_000})
    expensive = _rec(criteria, {"miles": 65_000}, {"miles": 65_000})
    ranked = rank([expensive, cheap])
    assert ranked[0] is cheap


def test_ranking_is_deterministic(criteria):
    recs = [
        _rec(criteria, {"origin": o, "miles": m})
        for o, m in [("TPA", 55_000), ("PIE", 55_000), ("MCO", 40_000), ("MIA", 60_000)]
    ]
    order1 = [r.trip.origin for r in rank(list(recs))]
    order2 = [r.trip.origin for r in rank(list(reversed(recs)))]
    assert order1 == order2


def test_score_breakdown_totals_are_bounded(criteria):
    rec = _rec(criteria)
    assert 0 < rec.score.total <= 100
