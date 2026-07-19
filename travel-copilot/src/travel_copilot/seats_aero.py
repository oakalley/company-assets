"""Seats.aero Partner API client.

Credential hygiene (per product guidelines):
- The API key is read from the ``SEATS_AERO_API_KEY`` environment variable
  (or passed explicitly by the caller from secure configuration).
- It is sent only in the ``Partner-Authorization`` header.
- It is never hard-coded, displayed, logged, stored in results, or exported;
  ``repr()`` of the client masks it and normalized results carry no headers.

Data freshness: everything returned here is *cached* availability. Callers
must surface the standard verification warning before any point transfer.
"""

from __future__ import annotations

import logging
import os
from dataclasses import dataclass
from datetime import date, datetime

import requests

from .models import AwardOption, Cabin, Confidence, Segment

logger = logging.getLogger(__name__)

BASE_URL = "https://seats.aero/partnerapi"
API_KEY_ENV_VAR = "SEATS_AERO_API_KEY"


class SeatsAeroError(RuntimeError):
    pass


class MissingApiKeyError(SeatsAeroError):
    def __init__(self) -> None:
        super().__init__(
            f"Seats.aero API key not configured. Set the {API_KEY_ENV_VAR} "
            "environment variable (never hard-code the key)."
        )


@dataclass
class SearchPage:
    options: list[AwardOption]
    cursor: str | None
    has_more: bool


class SeatsAeroClient:
    def __init__(
        self,
        api_key: str | None = None,
        base_url: str = BASE_URL,
        session: requests.Session | None = None,
        timeout: float = 30.0,
    ) -> None:
        key = api_key or os.environ.get(API_KEY_ENV_VAR, "")
        if not key:
            raise MissingApiKeyError()
        self._api_key = key
        self._base_url = base_url.rstrip("/")
        self._session = session or requests.Session()
        self._timeout = timeout

    def __repr__(self) -> str:  # never expose the key
        return f"SeatsAeroClient(base_url={self._base_url!r}, api_key='***')"

    # -- HTTP ---------------------------------------------------------------

    def _get(self, path: str, params: dict | None = None) -> dict:
        url = f"{self._base_url}/{path.lstrip('/')}"
        logger.debug("GET %s params=%s", url, params)  # key is not logged
        resp = self._session.get(
            url,
            params=params,
            headers={
                "Partner-Authorization": self._api_key,
                "Accept": "application/json",
            },
            timeout=self._timeout,
        )
        if resp.status_code == 401:
            raise SeatsAeroError("Seats.aero rejected the API key (401).")
        if resp.status_code == 429:
            raise SeatsAeroError("Seats.aero rate limit hit (429); retry later.")
        if not resp.ok:
            raise SeatsAeroError(
                f"Seats.aero request failed ({resp.status_code}) for {path}."
            )
        return resp.json()

    # -- Endpoints ----------------------------------------------------------

    def cached_search(
        self,
        origins: list[str],
        destinations: list[str],
        start_date: date,
        end_date: date,
        cabin: Cabin | None = None,
        sources: list[str] | None = None,
        only_direct: bool = False,
        cursor: str | None = None,
        take: int = 500,
    ) -> SearchPage:
        """Broad cached-availability search (step 1 of the tiered workflow)."""
        params: dict = {
            "origin_airport": ",".join(a.upper() for a in origins),
            "destination_airport": ",".join(a.upper() for a in destinations),
            "start_date": start_date.isoformat(),
            "end_date": end_date.isoformat(),
            "take": take,
            "include_trips": "false",
        }
        if cabin is not None:
            params["cabin"] = cabin.seats_aero_code.lower()
        if sources:
            params["sources"] = ",".join(sources)
        if only_direct:
            params["only_direct_flights"] = "true"
        if cursor:
            params["cursor"] = cursor
        payload = self._get("search", params)
        options: list[AwardOption] = []
        for row in payload.get("data", []):
            options.extend(parse_availability(row, cabin))
        return SearchPage(
            options=options,
            cursor=payload.get("cursor"),
            has_more=bool(payload.get("hasMore")),
        )

    def cached_search_all(self, *args, max_pages: int = 10, **kwargs) -> list[AwardOption]:
        """Follow pagination cursors up to ``max_pages``."""
        options: list[AwardOption] = []
        cursor = None
        for _ in range(max_pages):
            page = self.cached_search(*args, cursor=cursor, **kwargs)
            options.extend(page.options)
            if not page.has_more or not page.cursor:
                break
            cursor = page.cursor
        return options

    def trip_details(self, availability_id: str) -> list[dict]:
        """Detailed itineraries for one shortlisted availability entry."""
        payload = self._get(f"trips/{availability_id}")
        return payload.get("data", [])


# ---------------------------------------------------------------------------
# Normalization
# ---------------------------------------------------------------------------

_CABIN_CODES = ["Y", "W", "J", "F"]


def _parse_date(value: str | None) -> date | None:
    if not value:
        return None
    try:
        return date.fromisoformat(value[:10])
    except ValueError:
        return None


def parse_availability(row: dict, cabin_filter: Cabin | None = None) -> list[AwardOption]:
    """Turn one cached-search row into per-cabin ``AwardOption`` entries.

    Seats.aero rows carry per-cabin field groups (Y/W/J/F). Rows or cabins
    with missing critical data are skipped here and later counted by the
    pipeline as incomplete rather than silently invented.
    """
    route = row.get("Route", {}) or {}
    origin = route.get("OriginAirport") or row.get("OriginAirport")
    destination = route.get("DestinationAirport") or row.get("DestinationAirport")
    source = (route.get("Source") or row.get("Source") or "").lower()
    travel_date = _parse_date(row.get("Date") or row.get("ParsedDate"))
    availability_id = row.get("ID") or ""
    if not (origin and destination and source and travel_date and availability_id):
        return []

    options: list[AwardOption] = []
    for code in _CABIN_CODES:
        cabin = Cabin.from_seats_aero_code(code)
        if cabin_filter is not None and cabin is not cabin_filter:
            continue
        if not row.get(f"{code}Available"):
            continue
        direct = bool(row.get(f"{code}Direct"))
        # Prefer direct-specific pricing/seats when the direct flag is set.
        if direct:
            miles = row.get(f"{code}DirectMileageCostRaw") or row.get(f"{code}DirectMileageCost")
            seats = row.get(f"{code}DirectRemainingSeats")
            taxes = row.get(f"{code}DirectTotalTaxesRaw")
        else:
            miles = None
            seats = None
            taxes = None
        if not miles:
            miles = row.get(f"{code}MileageCostRaw") or row.get(f"{code}MileageCost")
        if seats in (None, 0):
            seats = row.get(f"{code}RemainingSeats")
        if taxes is None:
            taxes = row.get(f"{code}TotalTaxesRaw")
        try:
            miles_int = int(miles)
        except (TypeError, ValueError):
            continue
        if miles_int <= 0:
            continue
        seats_int: int | None
        try:
            seats_int = int(seats) if seats is not None else None
        except (TypeError, ValueError):
            seats_int = None
        if seats_int == 0:
            seats_int = None  # Seats.aero uses 0 for "unknown count"
        taxes_val: float | None
        try:
            # TotalTaxesRaw is in minor currency units (e.g. cents).
            taxes_val = float(taxes) / 100.0 if taxes is not None else None
        except (TypeError, ValueError):
            taxes_val = None
        options.append(
            AwardOption(
                availability_id=availability_id,
                origin=origin.upper(),
                destination=destination.upper(),
                travel_date=travel_date,
                cabin=cabin,
                source=source,
                miles_per_traveler=miles_int,
                remaining_seats=seats_int,
                direct=direct,
                taxes_fees=taxes_val,
                taxes_currency=row.get("TaxesCurrency") or None,
                confidence=Confidence.CACHED if seats_int else Confidence.UNVERIFIED,
            )
        )
    return options


def _parse_dt(value: str | None) -> datetime | None:
    if not value:
        return None
    try:
        return datetime.fromisoformat(value.replace("Z", "+00:00"))
    except ValueError:
        return None


def apply_trip_details(option: AwardOption, trips: list[dict]) -> AwardOption:
    """Refine a shortlisted option with /trips data (step 5-6 of the workflow).

    Picks the best matching itinerary for the option's cabin: fewest stops,
    then most remaining seats. Upgrades confidence to VERIFIED when seat
    count and segments are confirmed.
    """
    matching = [t for t in trips if _cabin_matches(t.get("Cabin"), option.cabin)]
    if not matching:
        return option

    def sort_key(t: dict) -> tuple:
        return (t.get("Stops") or 0, -(t.get("RemainingSeats") or 0))

    best = sorted(matching, key=sort_key)[0]
    stops = best.get("Stops")
    seats = best.get("RemainingSeats")
    option.stops = int(stops) if stops is not None else option.stops
    if seats is not None and int(seats) > 0:
        option.remaining_seats = int(seats)
    option.direct = (option.stops == 0) if option.stops is not None else option.direct
    if best.get("MileageCost"):
        option.miles_per_traveler = int(best["MileageCost"])
    if best.get("TotalTaxes") is not None:
        try:
            option.taxes_fees = float(best["TotalTaxes"]) / 100.0
            option.taxes_currency = best.get("TaxesCurrency") or option.taxes_currency
        except (TypeError, ValueError):
            pass
    segments_raw = best.get("AvailabilitySegments") or []
    option.segments = [
        Segment(
            flight_number=s.get("FlightNumber"),
            operating_carrier=s.get("OperatingCarrierCode") or best.get("Carriers"),
            origin=s.get("OriginAirport"),
            destination=s.get("DestinationAirport"),
            departs_at=_parse_dt(s.get("DepartsAt")),
            arrives_at=_parse_dt(s.get("ArrivesAt")),
        )
        for s in segments_raw
    ]
    if not option.segments:
        dep = _parse_dt(best.get("DepartsAt"))
        arr = _parse_dt(best.get("ArrivesAt"))
        if dep or arr:
            option.segments = [
                Segment(
                    flight_number=best.get("FlightNumbers"),
                    operating_carrier=best.get("Carriers"),
                    origin=option.origin,
                    destination=option.destination,
                    departs_at=dep,
                    arrives_at=arr,
                )
            ]
    option.overnight_connection = _has_overnight_connection(option.segments)
    if option.remaining_seats is not None and option.stops is not None:
        option.confidence = Confidence.VERIFIED
    return option


def _cabin_matches(raw: str | None, cabin: Cabin) -> bool:
    if not raw:
        return False
    raw_l = raw.strip().lower()
    return raw_l in {
        cabin.value,
        cabin.seats_aero_code.lower(),
        cabin.display_name.lower(),
        "premium" if cabin is Cabin.PREMIUM_ECONOMY else "",
    }


def _has_overnight_connection(segments: list[Segment]) -> bool:
    """True when a layover crosses local midnight or exceeds six hours."""
    for prev, nxt in zip(segments, segments[1:]):
        if prev.arrives_at is None or nxt.departs_at is None:
            continue
        layover = nxt.departs_at - prev.arrives_at
        if layover.total_seconds() > 6 * 3600:
            return True
        if nxt.departs_at.date() != prev.arrives_at.date():
            return True
    return False
