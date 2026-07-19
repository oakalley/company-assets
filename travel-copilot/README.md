# Travel Copilot

A private award-travel advisory tool for two travelers. It turns Seats.aero
cached award-availability data into ranked, complete round-trip
recommendations from preferred Florida airports (PIE, TPA, MCO, FLL, MIA),
priced in American Express Membership Rewards points.

**Decision support only.** It never books flights, transfers points, or makes
reservations — and no result is guaranteed until verified on the airline's
own website.

## How it works

1. **Broad cached search** against the Seats.aero Partner API for outbound
   and return legs across the selected origins, destinations, dates, cabins,
   and Amex-eligible mileage programs.
2. **Eligibility filtering** with tracked exclusion reasons (insufficient
   seats, over budget, non-partner program, too many stops, overnight
   connections, mixed cabins, no compatible return, incomplete data) —
   nothing is dropped silently.
3. **Pairing** of outbound + return into complete round trips (same Florida
   airport, same program, same cabin, within the requested night range).
4. **Points math**: airline miles → Amex points via the configured transfer
   ratio, with conservative round-up to the program's transfer increment.
   Transfer bonuses apply only when explicitly configured with a valid date
   window. All totals cover **both travelers, both directions** and are
   labeled estimates.
5. **Detail verification** (Seats.aero `/trips`) for shortlisted candidates
   only — confirming segments, seat counts, nonstop status, and flagging
   overnight connections — never one detail call per raw result.
6. **Deterministic ranking** with a transparent 100-point breakdown. No AI
   is involved in filtering, arithmetic, or scoring.

### Ranking weights

| Component | Weight | Rule |
|---|---|---|
| Nonstop status | 38 | both directions 38 · one direction 20.9 · one-stop both ways 9.5 · 2+ stops 0/excluded |
| Departure airport | 15 | PIE 15 · TPA 14 · MCO 10 · FLL 6 · MIA 5 |
| Points efficiency | 18 | ≤50% of budget full marks, banded down to >90% |
| Cabin | 10 | business 10 · first 8.5 · premium economy 7 · economy 4 |
| Trip length fit | 5 | full marks at center of requested night range |
| Schedule | 4 | neutral when times unknown; red-eye departures penalized |
| Taxes/fees | 4 | lower cash outlay scores higher |
| Data confidence | 6 | verified 6 · cached 3.6 · unverified 1.2 |

The airport bonus (max 15) can never outweigh the nonstop gap (17.1+ points
between tiers), so a connecting PIE itinerary cannot outrank a nonstop TPA
one — matching the product guidelines. First class scores slightly below
business, so it wins only when it's also the better value.

## Setup

```bash
cd travel-copilot
pip install -e .[dev]
export SEATS_AERO_API_KEY=...   # or copy .env.example to .env and source it
```

The key is read from the environment, sent only in the
`Partner-Authorization` header, and never displayed, logged, stored in
results, or exported.

## Usage

```bash
# Show the Amex transfer-partner registry (with last-verified dates)
travel-copilot partners

# Show configured destination groups
travel-copilot destinations

# Search: Europe in September, 6-10 nights, business or premium economy
travel-copilot search \
  --destinations europe \
  --depart-after 2026-09-01 --depart-before 2026-09-30 \
  --min-nights 6 --max-nights 10 \
  --cabins business premium_economy

# Caribbean, nonstop only, economy, custom budget
travel-copilot search \
  --destinations caribbean \
  --depart-after 2026-11-01 --depart-before 2026-11-20 \
  --min-nights 4 --max-nights 7 \
  --cabins economy --nonstop nonstop_only --max-points 120000
```

Defaults mirror the traveler profile: 2 travelers, origins `PIE TPA MCO FLL
MIA` (in preference order), budget **270,000** points (preserving a ~15k
reserve from the 285k balance), mode `strongly_prefer_nonstop`, cabin order
business → premium economy → economy → first, mixed cabins / overnight
connections / positioning flights all off.

Destination groups (`europe`, `caribbean`, `canada`, `western_us`, `mexico`,
`central_america`) expand to the exact airport lists in
`src/travel_copilot/destinations.py` — the tool never claims to search
"everywhere".

## Output

Each recommendation shows the score, route, dates, nights, per-direction
nonstop status, cabin, program, airline miles per traveler, estimated total
Amex points for two travelers, seat count (or an explicit UNVERIFIED flag),
taxes when available, flight details when verified, why it ranked highly,
concerns, and required verification steps. Excluded results are tallied by
reason at the bottom, and every report ends with:

> Verify award availability directly with the airline before transferring
> American Express Membership Rewards points.

## Configuration

- **Transfer partners** — `src/travel_copilot/partners.py`: Seats.aero source
  ↔ program name, Amex eligibility, ratio, increment, optional bonus window,
  last-verified date. Nothing is assumed permanent; edit as partnerships
  change.
- **Traveler profile & defaults** — `src/travel_copilot/config.py`.
- **Destination groups** — `src/travel_copilot/destinations.py`.

## Tests

```bash
python3 -m pytest
```

41 tests cover points math (ratios, increments, bonus windows), eligibility
rules, pairing, ranking invariants (nonstop beats cheaper connections;
nonstop TPA beats connecting PIE; first doesn't outrank business on price),
Seats.aero response parsing, API-key hygiene, and the full pipeline against
a fake client.

## Roadmap (deliberately out of scope for now)

Hotels/attractions (Google Places), weather, events, cash-fare comparisons,
saved searches, daily monitoring and alerts, transfer-bonus tracking, and
AI-generated trip summaries (explanation only — never core ranking).
