from datetime import date

import pytest

from travel_copilot.models import Cabin, Confidence
from travel_copilot.seats_aero import (
    MissingApiKeyError,
    SeatsAeroClient,
    apply_trip_details,
    parse_availability,
)
from conftest import make_option


ROW = {
    "ID": "abc123",
    "Date": "2026-09-12",
    "Route": {
        "OriginAirport": "TPA",
        "DestinationAirport": "CDG",
        "Source": "flyingblue",
    },
    "JAvailable": True,
    "JDirect": True,
    "JMileageCostRaw": 60000,
    "JDirectMileageCostRaw": 55000,
    "JDirectRemainingSeats": 2,
    "JRemainingSeats": 4,
    "JTotalTaxesRaw": 22050,
    "TaxesCurrency": "USD",
    "YAvailable": True,
    "YDirect": False,
    "YMileageCostRaw": 25000,
    "YRemainingSeats": 0,
}


def test_parse_availability_prefers_direct_fields():
    options = parse_availability(ROW)
    business = next(o for o in options if o.cabin is Cabin.BUSINESS)
    assert business.direct is True
    assert business.miles_per_traveler == 55000
    assert business.remaining_seats == 2
    assert business.origin == "TPA" and business.destination == "CDG"
    assert business.travel_date == date(2026, 9, 12)
    assert business.confidence is Confidence.CACHED


def test_parse_availability_zero_seats_means_unknown():
    options = parse_availability(ROW)
    economy = next(o for o in options if o.cabin is Cabin.ECONOMY)
    assert economy.remaining_seats is None
    assert economy.confidence is Confidence.UNVERIFIED
    assert economy.direct is False


def test_parse_availability_cabin_filter():
    options = parse_availability(ROW, cabin_filter=Cabin.BUSINESS)
    assert [o.cabin for o in options] == [Cabin.BUSINESS]


def test_parse_availability_skips_incomplete_rows():
    assert parse_availability({"ID": "x", "JAvailable": True}) == []


def test_missing_api_key_raises(monkeypatch):
    monkeypatch.delenv("SEATS_AERO_API_KEY", raising=False)
    with pytest.raises(MissingApiKeyError):
        SeatsAeroClient()


def test_repr_masks_api_key():
    client = SeatsAeroClient(api_key="super-secret-key")
    assert "super-secret-key" not in repr(client)


def test_apply_trip_details_upgrades_confidence():
    option = make_option(seats=None, direct=True)
    trips = [
        {
            "Cabin": "business",
            "Stops": 0,
            "RemainingSeats": 3,
            "MileageCost": 55000,
            "TotalTaxes": 22050,
            "TaxesCurrency": "USD",
            "FlightNumbers": "AF 695",
            "Carriers": "AF",
            "DepartsAt": "2026-09-12T18:40:00Z",
            "ArrivesAt": "2026-09-13T09:20:00Z",
        }
    ]
    refined = apply_trip_details(option, trips)
    assert refined.remaining_seats == 3
    assert refined.stops == 0
    assert refined.confidence is Confidence.VERIFIED
    assert refined.taxes_fees == pytest.approx(220.50)
    assert refined.segments[0].flight_number == "AF 695"


def test_apply_trip_details_flags_overnight_connection():
    option = make_option(direct=False)
    trips = [
        {
            "Cabin": "business",
            "Stops": 1,
            "RemainingSeats": 2,
            "AvailabilitySegments": [
                {
                    "FlightNumber": "DL 100",
                    "OriginAirport": "TPA",
                    "DestinationAirport": "JFK",
                    "DepartsAt": "2026-09-12T15:00:00Z",
                    "ArrivesAt": "2026-09-12T18:00:00Z",
                },
                {
                    "FlightNumber": "DL 200",
                    "OriginAirport": "JFK",
                    "DestinationAirport": "CDG",
                    "DepartsAt": "2026-09-13T07:00:00Z",
                    "ArrivesAt": "2026-09-13T20:00:00Z",
                },
            ],
        }
    ]
    refined = apply_trip_details(option, trips)
    assert refined.overnight_connection is True
    assert refined.stops == 1
