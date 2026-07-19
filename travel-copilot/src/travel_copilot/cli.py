"""Command-line interface for Travel Copilot.

Examples:
    travel-copilot partners
    travel-copilot destinations
    travel-copilot search \
        --destinations europe \
        --depart-after 2026-09-01 --depart-before 2026-09-30 \
        --min-nights 6 --max-nights 10 \
        --cabins business premium_economy
"""

from __future__ import annotations

import argparse
import logging
import sys
from datetime import date

from .config import DEFAULT_POINTS_BUDGET, PREFERRED_ORIGINS, SearchCriteria
from .destinations import DESTINATION_GROUPS, expand_destinations
from .models import Cabin, NonstopMode
from .partners import REGISTRY
from .pipeline import run_search
from .presentation import render_report
from .seats_aero import MissingApiKeyError, SeatsAeroClient


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="travel-copilot",
        description=(
            "Award-travel discovery for two travelers from Florida airports "
            "using Amex Membership Rewards points (decision support only; "
            "never books or transfers)."
        ),
    )
    sub = parser.add_subparsers(dest="command", required=True)

    sub.add_parser("partners", help="List the Amex transfer-partner registry")
    sub.add_parser("destinations", help="List configured destination groups")

    search = sub.add_parser("search", help="Search for complete round trips")
    search.add_argument("--travelers", type=int, default=2)
    search.add_argument(
        "--origins", nargs="+", default=list(PREFERRED_ORIGINS),
        help="Departure airports in preference order (default: PIE TPA MCO FLL MIA)",
    )
    search.add_argument(
        "--destinations", nargs="+", required=True,
        help="Airport codes and/or group names (e.g. LHR CDG or 'europe')",
    )
    search.add_argument("--depart-after", type=date.fromisoformat, required=True)
    search.add_argument("--depart-before", type=date.fromisoformat, required=True)
    search.add_argument("--min-nights", type=int, default=3)
    search.add_argument("--max-nights", type=int, default=14)
    search.add_argument(
        "--cabins", nargs="+",
        choices=[c.value for c in Cabin],
        default=None,
        help="Cabin search order (default: business premium_economy economy first)",
    )
    search.add_argument(
        "--nonstop", choices=[m.value for m in NonstopMode],
        default=NonstopMode.STRONGLY_PREFER_NONSTOP.value,
    )
    search.add_argument(
        "--max-points", type=int, default=DEFAULT_POINTS_BUDGET,
        help=f"Amex points budget (default {DEFAULT_POINTS_BUDGET:,}, "
             "preserving the 15k reserve)",
    )
    search.add_argument(
        "--programs", nargs="+", default=None,
        help="Restrict to these Seats.aero program identifiers",
    )
    search.add_argument("--allow-mixed-cabin", action="store_true")
    search.add_argument("--allow-overnight-connections", action="store_true")
    search.add_argument("--allow-positioning", action="store_true")
    search.add_argument("--hide-unverified", action="store_true")
    search.add_argument(
        "--shortlist", type=int, default=20,
        help="How many top candidates get a detail lookup",
    )
    search.add_argument(
        "--no-details", action="store_true",
        help="Skip detail lookups (cached data only; lower confidence)",
    )
    search.add_argument("--verbose", action="store_true")
    return parser


def cmd_partners() -> int:
    print(f"{'Source':<16}{'Program':<38}{'Amex':<6}{'Ratio':<8}{'Incr':<7}Verified")
    for p in sorted(REGISTRY.values(), key=lambda p: (not p.amex_eligible, p.source)):
        print(
            f"{p.source:<16}{p.program_name:<38}"
            f"{'yes' if p.amex_eligible else 'no':<6}"
            f"{p.ratio:<8}{p.transfer_increment:<7}"
            f"{p.last_verified or 'never'}"
        )
    print("\nTransfer relationships and ratios change; re-verify before relying on them.")
    return 0


def cmd_destinations() -> int:
    for group, airports in DESTINATION_GROUPS.items():
        print(f"{group}: {', '.join(airports)}")
    return 0


def cmd_search(args: argparse.Namespace) -> int:
    logging.basicConfig(
        level=logging.DEBUG if args.verbose else logging.WARNING,
        format="%(levelname)s %(name)s: %(message)s",
    )
    destinations, unknown = expand_destinations(args.destinations)
    if unknown:
        print(
            f"Unknown destination(s): {', '.join(unknown)}. "
            f"Known groups: {', '.join(DESTINATION_GROUPS)}",
            file=sys.stderr,
        )
        return 2
    if not destinations:
        print("No destinations to search.", file=sys.stderr)
        return 2

    criteria = SearchCriteria(
        travelers=args.travelers,
        origins=[o.upper() for o in args.origins],
        destinations=destinations,
        earliest_departure=args.depart_after,
        latest_departure=args.depart_before,
        min_nights=args.min_nights,
        max_nights=args.max_nights,
        cabins=[Cabin(c) for c in args.cabins] if args.cabins else SearchCriteria().cabins,
        nonstop_mode=NonstopMode(args.nonstop),
        max_points=args.max_points,
        allowed_programs=args.programs,
        allow_mixed_cabin=args.allow_mixed_cabin,
        allow_overnight_connections=args.allow_overnight_connections,
        allow_positioning_flights=args.allow_positioning,
        hide_unverified=args.hide_unverified,
    )
    try:
        client = SeatsAeroClient()
    except MissingApiKeyError as exc:
        print(str(exc), file=sys.stderr)
        return 2
    report = run_search(
        client,
        criteria,
        shortlist_size=args.shortlist,
        fetch_details=not args.no_details,
    )
    print(render_report(report, criteria))
    return 0


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    if args.command == "partners":
        return cmd_partners()
    if args.command == "destinations":
        return cmd_destinations()
    return cmd_search(args)


if __name__ == "__main__":
    raise SystemExit(main())
