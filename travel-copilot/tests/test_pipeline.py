"""End-to-end pipeline test against a fake Seats.aero client."""

from datetime import date

from travel_copilot.config import SearchCriteria
from travel_copilot.models import Cabin, ExclusionReason
from travel_copilot.pipeline import run_search
from travel_copilot.presentation import render_report
from travel_copilot.seats_aero import SearchPage, parse_availability

TODAY = date(2026, 7, 19)


def row(
    rid, origin, destination, day, source="flyingblue",
    j_miles=55000, j_seats=2, j_direct=True,
):
    return {
        "ID": rid,
        "Date": day,
        "Route": {
            "OriginAirport": origin,
            "DestinationAirport": destination,
            "Source": source,
        },
        "JAvailable": True,
        "JDirect": j_direct,
        "JMileageCostRaw": j_miles,
        "JRemainingSeats": j_seats,
        "JTotalTaxesRaw": 20000,
        "TaxesCurrency": "USD",
    }


class FakeClient:
    """Serves canned cached-search rows and trip details, no network."""

    def __init__(self, rows, details=None):
        self.rows = rows
        self.details = details or {}
        self.detail_calls = []

    def cached_search_all(self, origins, destinations, start_date, end_date,
                          cabin=None, sources=None, only_direct=False):
        out = []
        for r in self.rows:
            route = r["Route"]
            d = date.fromisoformat(r["Date"])
            if (
                route["OriginAirport"] in origins
                and route["DestinationAirport"] in destinations
                and start_date <= d <= end_date
                # Note: sources param deliberately ignored so tests exercise
                # the pipeline's own transfer-partner filtering.
            ):
                out.extend(parse_availability(r, cabin))
        return out

    def cached_search(self, *a, **k):
        return SearchPage(options=self.cached_search_all(*a, **k), cursor=None, has_more=False)

    def trip_details(self, availability_id):
        self.detail_calls.append(availability_id)
        return self.details.get(availability_id, [])


def make_criteria(**overrides):
    base = dict(
        destinations=["CDG"],
        earliest_departure=date(2026, 9, 1),
        latest_departure=date(2026, 9, 30),
        min_nights=5,
        max_nights=10,
        cabins=[Cabin.BUSINESS],
    )
    base.update(overrides)
    return SearchCriteria(**base)


def test_full_pipeline_produces_ranked_round_trip():
    rows = [
        row("out1", "TPA", "CDG", "2026-09-12"),
        row("ret1", "CDG", "TPA", "2026-09-20"),
        # A cheaper connecting option that must not outrank the nonstop.
        row("out2", "TPA", "CDG", "2026-09-12", j_miles=35000, j_direct=False),
        row("ret2", "CDG", "TPA", "2026-09-20", j_miles=35000, j_direct=False),
        # A single-seat result that must be excluded.
        row("out3", "MCO", "CDG", "2026-09-12", j_seats=1),
        # A non-partner program that must be excluded.
        row("out4", "TPA", "CDG", "2026-09-12", source="united"),
    ]
    client = FakeClient(rows)
    report = run_search(client, make_criteria(), today=TODAY, fetch_details=False)

    assert report.recommendations, "expected at least one recommendation"
    top = report.recommendations[0]
    assert top.trip.outbound.direct and top.trip.inbound.direct
    assert top.points.amex_points_total == 220_000
    assert top.points.amex_points_total <= 270_000
    assert ExclusionReason.INSUFFICIENT_SEATS in report.exclusions.counts
    assert ExclusionReason.NOT_TRANSFER_PARTNER in report.exclusions.counts


def test_over_budget_trips_rejected_and_tallied():
    rows = [
        row("out1", "TPA", "CDG", "2026-09-12", j_miles=80000),
        row("ret1", "CDG", "TPA", "2026-09-20", j_miles=80000),
    ]
    report = run_search(FakeClient(rows), make_criteria(), today=TODAY, fetch_details=False)
    assert report.recommendations == []
    assert report.exclusions.counts.get(ExclusionReason.OVER_BUDGET) == 1


def test_unmatched_outbound_counted():
    rows = [row("out1", "TPA", "CDG", "2026-09-12")]
    report = run_search(FakeClient(rows), make_criteria(), today=TODAY, fetch_details=False)
    assert report.recommendations == []
    assert report.exclusions.counts.get(ExclusionReason.NO_COMPATIBLE_RETURN) == 1


def test_detail_lookup_only_for_shortlist_and_upgrades_confidence():
    rows = [
        row("out1", "TPA", "CDG", "2026-09-12"),
        row("ret1", "CDG", "TPA", "2026-09-20"),
    ]
    details = {
        rid: [{
            "Cabin": "business", "Stops": 0, "RemainingSeats": 2,
            "MileageCost": 55000, "TotalTaxes": 20000, "TaxesCurrency": "USD",
            "FlightNumbers": "AF 695", "Carriers": "AF",
            "DepartsAt": "2026-09-12T18:40:00Z", "ArrivesAt": "2026-09-13T09:20:00Z",
        }]
        for rid in ("out1", "ret1")
    }
    client = FakeClient(rows, details)
    report = run_search(client, make_criteria(), today=TODAY, fetch_details=True)
    assert len(report.recommendations) == 1
    assert report.recommendations[0].trip.confidence.value == "verified"
    assert set(client.detail_calls) == {"out1", "ret1"}


def test_render_report_includes_warning_and_exclusions():
    rows = [
        row("out1", "TPA", "CDG", "2026-09-12"),
        row("ret1", "CDG", "TPA", "2026-09-20"),
        row("out3", "MCO", "CDG", "2026-09-12", j_seats=1),
    ]
    criteria = make_criteria()
    report = run_search(FakeClient(rows), criteria, today=TODAY, fetch_details=False)
    text = render_report(report, criteria)
    assert "Verify award availability directly with the airline" in text
    assert "excluded" in text
    assert "220,000" in text
    assert "estimate" in text.lower()
