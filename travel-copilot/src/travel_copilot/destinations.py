"""Destination groups that expand into configurable airport lists.

The tool never claims to search "everywhere" — a group search is exactly the
expansion listed here, and the CLI reports which airports were searched.
"""

from __future__ import annotations

DESTINATION_GROUPS: dict[str, list[str]] = {
    "europe": [
        "LHR", "LGW", "CDG", "ORY", "AMS", "FRA", "MUC", "MAD", "BCN",
        "FCO", "MXP", "LIS", "OPO", "DUB", "ZRH", "GVA", "VIE", "BRU",
        "CPH", "ARN", "OSL", "ATH", "EDI",
    ],
    "caribbean": [
        "AUA", "CUR", "BON", "MBJ", "KIN", "NAS", "PUJ", "SDQ", "SJU",
        "STT", "SXM", "PLS", "GCM", "BGI", "ANU", "STX", "UVF", "GND",
    ],
    "canada": ["YYZ", "YUL", "YVR", "YYC", "YOW", "YHZ"],
    "western_us": [
        "LAS", "PHX", "DEN", "SLC", "LAX", "SAN", "SFO", "SJC", "OAK",
        "SEA", "PDX", "ABQ", "TUS",
    ],
    "mexico": ["CUN", "MEX", "GDL", "PVR", "SJD", "CZM", "MID"],
    "central_america": ["SJO", "LIR", "PTY", "GUA", "BZE", "SAL", "RTB"],
}


def expand_destinations(tokens: list[str]) -> tuple[list[str], list[str]]:
    """Expand a mix of airport codes and group names.

    Returns ``(airports, unknown_tokens)``. Group names are matched
    case-insensitively with spaces/hyphens treated as underscores; anything
    that looks like a 3-letter IATA code passes through as an airport.
    """
    airports: list[str] = []
    unknown: list[str] = []
    for token in tokens:
        key = token.strip().lower().replace(" ", "_").replace("-", "_")
        if key in DESTINATION_GROUPS:
            airports.extend(DESTINATION_GROUPS[key])
        elif len(token.strip()) == 3 and token.strip().isalpha():
            airports.append(token.strip().upper())
        else:
            unknown.append(token)
    # De-duplicate, preserving order.
    seen: set[str] = set()
    unique = [a for a in airports if not (a in seen or seen.add(a))]
    return unique, unknown
