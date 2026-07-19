"""Render recommendations and exclusion tallies as readable text.

Every rendered result carries the data-freshness warning; nothing is ever
presented as guaranteed until verified on the airline's own website.
"""

from __future__ import annotations

from .config import VERIFY_WARNING, SearchCriteria
from .models import Confidence, Recommendation
from .pipeline import SearchReport


def _nonstop_label(stops: int) -> str:
    if stops == 0:
        return "Nonstop"
    return f"{stops} stop{'s' if stops > 1 else ''}"


def render_recommendation(
    rec: Recommendation, criteria: SearchCriteria, position: int
) -> str:
    trip = rec.trip
    out, ret = trip.outbound, trip.inbound
    lines: list[str] = []
    lines.append(f"#{position}  Score: {rec.score.total:.0f}/100")
    lines.append(f"{trip.origin} to {trip.destination}")
    lines.append(
        f"{out.travel_date:%B %-d} to {ret.travel_date:%B %-d} ({trip.nights} nights)"
    )
    lines.append(
        f"Outbound: {_nonstop_label(out.effective_stops)} | "
        f"Return: {_nonstop_label(ret.effective_stops)}"
    )
    lines.append(f"Cabin: {trip.cabin.display_name}")
    lines.append(f"Program: {rec.points.program_name}")
    lines.append(
        f"Airline miles per traveler: {rec.points.airline_miles_per_traveler:,} "
        f"(round trip)"
    )
    bonus = (
        f" (includes {rec.points.transfer_bonus:.0%} transfer bonus)"
        if rec.points.transfer_bonus
        else ""
    )
    lines.append(
        f"Estimated total: {rec.points.amex_points_total:,} Amex points "
        f"for {criteria.travelers} travelers{bonus} — estimate, verify before transfer"
    )
    seats = trip.min_seats
    if seats is not None:
        confirmed = "confirmed" if trip.confidence is Confidence.VERIFIED else "showing (cached)"
        lines.append(f"Seats: {seats} {confirmed}")
    else:
        lines.append("Seats: UNVERIFIED — seat count for two travelers not confirmed")
    taxes = [o.taxes_fees for o in (out, ret) if o.taxes_fees is not None]
    if taxes:
        currency = out.taxes_currency or ret.taxes_currency or ""
        lines.append(
            f"Taxes/fees: ~{sum(taxes) * criteria.travelers:,.0f} {currency} "
            f"total for {criteria.travelers} travelers"
        )
    for opt, label in ((out, "Outbound"), (ret, "Return")):
        for seg in opt.segments:
            bits = [b for b in [
                seg.flight_number,
                seg.operating_carrier and f"operated by {seg.operating_carrier}",
                seg.departs_at and f"dep {seg.departs_at:%H:%M}",
                seg.arrives_at and f"arr {seg.arrives_at:%H:%M}",
            ] if b]
            if bits:
                lines.append(f"  {label} segment: {' | '.join(bits)}")
    lines.append(f"Data confidence: {trip.confidence.value}")
    if rec.highlights:
        lines.append("Why it ranked highly: " + "; ".join(rec.highlights) + ".")
    if rec.concerns:
        lines.append("Potential concerns: " + "; ".join(rec.concerns) + ".")
    lines.append("Verify before transferring: " + "; ".join(rec.verification_steps) + ".")
    return "\n".join(lines)


def render_report(report: SearchReport, criteria: SearchCriteria) -> str:
    sections: list[str] = []
    header = (
        f"Travel Copilot — {criteria.travelers} travelers, budget "
        f"{criteria.max_points:,} Amex points, mode: {criteria.nonstop_mode.value}"
    )
    sections.append(header)
    sections.append(
        f"Searched {report.raw_outbound_count} outbound and "
        f"{report.raw_return_count} return cached results across "
        f"{len(report.searched_destinations)} destination airports."
    )
    sections.append("")
    if not report.recommendations:
        sections.append("No complete trips passed all requirements.")
    for i, rec in enumerate(report.recommendations, start=1):
        sections.append(render_recommendation(rec, criteria, i))
        sections.append("-" * 60)
    if report.exclusions.total:
        sections.append("Excluded results:")
        sections.extend("  " + line for line in report.exclusions.summary_lines())
    sections.append("")
    sections.append("NOTE: " + VERIFY_WARNING)
    sections.append(
        "All point totals are estimates until transfer ratios and award "
        "pricing are verified. Cached data may not reflect real-time "
        "airline availability."
    )
    return "\n".join(sections)
