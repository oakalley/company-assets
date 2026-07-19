"""American Express Membership Rewards transfer-partner registry.

Keyed by the Seats.aero ``source`` identifier so search results map directly
to transfer eligibility. Nothing here is assumed permanent: every entry
carries a ``last_verified`` date, and totals derived from these ratios are
always presented as estimates.

``ratio`` is the number of airline miles received per Amex point at the base
rate (e.g. 1.0 for 1:1, 0.8 for JetBlue's 250:200). ``bonus`` is an active
transfer-bonus fraction (0.25 = 25% bonus) valid only within its window —
never assumed active unless explicitly configured with a current window.
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import date


@dataclass(frozen=True)
class TransferPartner:
    source: str  # Seats.aero source identifier
    program_name: str
    amex_eligible: bool
    ratio: float = 1.0  # airline miles per Amex point (base)
    transfer_increment: int = 1000
    bonus: float = 0.0
    bonus_start: date | None = None
    bonus_end: date | None = None
    last_verified: date | None = None
    notes: str = ""

    def effective_ratio(self, on: date) -> float:
        """Base ratio adjusted for a bonus only when its window covers ``on``."""
        if (
            self.bonus > 0
            and self.bonus_start is not None
            and self.bonus_end is not None
            and self.bonus_start <= on <= self.bonus_end
        ):
            return self.ratio * (1.0 + self.bonus)
        return self.ratio


_VERIFIED = date(2026, 7, 19)

# U.S. Amex Membership Rewards relationships, mapped to Seats.aero sources.
# Edit this table (or override via a config file) as partnerships change.
REGISTRY: dict[str, TransferPartner] = {
    p.source: p
    for p in [
        TransferPartner("aeroplan", "Air Canada Aeroplan", True, 1.0, 1000, last_verified=_VERIFIED),
        TransferPartner("flyingblue", "Air France/KLM Flying Blue", True, 1.0, 1000, last_verified=_VERIFIED),
        TransferPartner("virginatlantic", "Virgin Atlantic Flying Club", True, 1.0, 1000, last_verified=_VERIFIED),
        TransferPartner("lifemiles", "Avianca LifeMiles", True, 1.0, 1000, last_verified=_VERIFIED),
        TransferPartner("qantas", "Qantas Frequent Flyer", True, 1.0, 1000, last_verified=_VERIFIED),
        TransferPartner("qatar", "Qatar Airways Privilege Club (Avios)", True, 1.0, 1000, last_verified=_VERIFIED),
        TransferPartner("etihad", "Etihad Guest", True, 1.0, 1000, last_verified=_VERIFIED),
        TransferPartner("emirates", "Emirates Skywards", True, 1.0, 1000, last_verified=_VERIFIED),
        TransferPartner("singapore", "Singapore KrisFlyer", True, 1.0, 1000, last_verified=_VERIFIED),
        TransferPartner("delta", "Delta SkyMiles", True, 1.0, 1000, last_verified=_VERIFIED),
        TransferPartner("jetblue", "JetBlue TrueBlue", True, 0.8, 250, last_verified=_VERIFIED,
                        notes="250 MR -> 200 TrueBlue"),
        TransferPartner("aeromexico", "Aeromexico Rewards", True, 1.6, 1000, last_verified=_VERIFIED,
                        notes="1000 MR -> 1600 Aeromexico points"),
        # Not Amex transfer partners (verified against U.S. MR program):
        TransferPartner("united", "United MileagePlus", False, last_verified=_VERIFIED),
        TransferPartner("american", "American AAdvantage", False, last_verified=_VERIFIED),
        TransferPartner("alaska", "Alaska Mileage Plan", False, last_verified=_VERIFIED),
        TransferPartner("turkish", "Turkish Miles&Smiles", False, last_verified=_VERIFIED),
        TransferPartner("velocity", "Virgin Australia Velocity", False, last_verified=_VERIFIED),
        TransferPartner("eurobonus", "SAS EuroBonus", False, last_verified=_VERIFIED),
        TransferPartner("smiles", "GOL Smiles", False, last_verified=_VERIFIED),
        TransferPartner("azul", "Azul TudoAzul", False, last_verified=_VERIFIED),
        TransferPartner("connectmiles", "Copa ConnectMiles", False, last_verified=_VERIFIED),
        TransferPartner("saudia", "Saudia Alfursan", False, last_verified=_VERIFIED),
        TransferPartner("ethiopian", "Ethiopian ShebaMiles", False, last_verified=_VERIFIED),
    ]
}


def get_partner(source: str) -> TransferPartner | None:
    return REGISTRY.get(source.lower())


def amex_eligible_sources() -> list[str]:
    return [s for s, p in REGISTRY.items() if p.amex_eligible]
