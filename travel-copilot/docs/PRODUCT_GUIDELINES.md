# Travel Copilot: Product Goal and Functional Guidelines

## Product Goal

Build a private travel advisory application that helps a married couple discover and evaluate high-value trips using American Express Membership Rewards points.

The application should use Seats.aero as the primary source for airline award availability and transform raw award-search results into practical, ranked trip recommendations.

The central question the application should answer is:

> What are the best complete trips available for two travelers from our preferred Florida airports, using our available American Express points, while strongly prioritizing nonstop flights?

The application is an award-travel discovery and decision-support tool. It is not intended to book flights, transfer points, purchase hotels, or make reservations automatically.

## Traveler Profile

### Number of Travelers

- Two adults
- All recommendations should assume that two award seats are required
- Results with only one confirmed seat should be excluded
- Results with unverified seat counts should be clearly marked rather than presented as confirmed

### Rewards Balance

- Current American Express Membership Rewards balance: 285,000 points
- Default recommended search budget: 270,000 points
- Preserve approximately 15,000 points as a reserve unless the user explicitly changes the budget
- Point totals should represent the complete estimated cost for both travelers and both directions whenever a round-trip recommendation is shown

## Preferred Departure Airports

Rank departure airports in this exact order:

1. PIE — St. Pete-Clearwater International Airport
2. TPA — Tampa International Airport
3. MCO — Orlando International Airport
4. FLL — Fort Lauderdale-Hollywood International Airport
5. MIA — Miami International Airport

Airport preference should influence ranking, but it should not override a materially better itinerary.

Examples:

- A nonstop flight from TPA should usually rank above a connecting flight from PIE
- A nonstop flight from MCO may rank above a significantly more expensive nonstop flight from TPA
- MIA and FLL should remain valid options when they provide materially better international award availability
- PIE should be searched and ranked first as a preference, while recognizing that it has a smaller airline network and may produce fewer useful award opportunities

Initially, complete round trips should return to the same Florida airport from which the traveler departed.

Separate-ticket positioning flights should be excluded by default.

## Flight Preferences

### Nonstop Priority

Nonstop flights are the highest-priority travel preference.

The application should support three search modes:

- Nonstop only
- Strongly prefer nonstop
- Allow connections

Default mode: **Strongly prefer nonstop**

In strongly preferred mode:

- A complete round trip with nonstop flights in both directions should rank above connecting itineraries
- A cheaper connecting itinerary should not automatically outrank a nonstop itinerary
- One-stop itineraries may be included when no reasonable nonstop option exists
- Two-stop itineraries should be heavily penalized or excluded by default
- Overnight connections should be excluded unless explicitly allowed
- Separate-ticket connections should be excluded unless explicitly allowed

### Cabin Preferences

The application should support: Economy, Premium economy, Business, First.

Default search order:

1. Business
2. Premium economy
3. Economy
4. First only when it represents reasonable value

Mixed-cabin itineraries should be excluded by default.

A first-class itinerary should not automatically outrank business class if it requires substantially more points.

### Trip Structure

The application should primarily recommend complete round trips.

Each recommendation should include: outbound flight, return flight, total number of nights, total points required for both travelers, mileage program used, cabin, nonstop status in each direction, number of available seats, taxes and fees when available, and any important uncertainty or verification requirement.

One-way results may be shown during discovery, but they should not be presented as complete trip recommendations unless a compatible return is also found.

## Seats.aero Integration

Seats.aero should be the primary award-availability source, via the Partner API with the API key supplied through secure application configuration, authenticating with the required partner authorization header.

The application should never: hard-code the API key, display it, log it, store it in search results, or include it in exported files.

### Primary Seats.aero Functions

Search cached award availability across multiple origins, destinations, and date ranges; filter by cabin, direct flights, and mileage program; retrieve detailed itinerary information for shortlisted results; confirm flight segments, cabin, seat count, and direct-flight status where available.

### Search Strategy

Do not perform unnecessary detail requests for every result.

1. Run broad cached availability searches
2. Filter for relevant origins, destinations, dates, cabins, and mileage programs
3. Require or prioritize availability for two travelers
4. Rank preliminary results
5. Retrieve detailed trip information only for shortlisted candidates
6. Validate nonstop status, seat count, cabin, and flight segments
7. Pair outbound and return results
8. Calculate total estimated American Express points required
9. Rank complete trip options

### Data Freshness

Seats.aero data may be cached and may not reflect real-time airline availability. Every result should include:

> Verify award availability directly with the airline before transferring American Express Membership Rewards points.

The application should not imply that an award seat is guaranteed until verified on the airline's own website.

## American Express Transfer Logic

Only recommend mileage programs currently compatible with American Express Membership Rewards. Maintain a configurable list of: airline loyalty program, Seats.aero source identifier, Amex transfer eligibility, base transfer ratio, active transfer bonus (if any), effective transfer ratio, transfer increment, and date last verified. Do not assume transfer relationships or ratios are permanent.

### Points Calculation

Distinguish between airline miles required, Amex points required, transfer ratio, transfer bonus, total points for two travelers, and total points for the round trip. Use conservative rounding. Label all totals as estimates until verified. Do not assume a transfer bonus is active unless explicitly configured and valid for the current date.

## Eligibility Rules

Reject or exclude a complete trip when any of the following apply:

- Fewer than two seats are available
- Seat count cannot be verified and the result is being presented as confirmed
- Total estimated American Express points exceed the selected budget
- The mileage program is not configured as an American Express transfer partner
- No compatible return flight exists
- The return produces a trip outside the requested minimum or maximum length
- Mixed cabins are present and mixed cabins are not allowed
- Nonstop-only mode is selected and either direction contains a connection
- The itinerary requires a separate-ticket positioning flight when positioning is disabled
- The itinerary contains an overnight connection when overnight connections are disabled
- The data is too incomplete to support a reliable recommendation

Track and display exclusion reasons rather than silently dropping results.

## Ranking Guidelines

The ranking system should be deterministic and transparent. Do not use an AI model to perform core arithmetic, filtering, or scoring. AI may be used later to summarize results or explain tradeoffs.

Priorities: (1) nonstop status, (2) departure airport preference, (3) total Amex points, (4) cabin quality, (5) schedule quality, (6) trip length fit, (7) taxes and fees, (8) data confidence.

A complete nonstop round trip should rank above a connecting itinerary unless the nonstop trip exceeds the budget, is materially incomplete or unreliable, has unacceptable dates or schedule, or the user explicitly prioritizes connections.

Nonstop tiers: both directions nonstop (highest), one direction nonstop (medium), one stop in both directions (low), two or more stops (heavily penalized or excluded).

Airport preference scoring: PIE 15, TPA 14, MCO 10, FLL 6, MIA 5 — never strong enough for a poor PIE itinerary to outrank a clearly superior nonstop TPA or MCO itinerary.

Points efficiency bands: ≤50% of budget excellent; 50–65% strong; 65–80% reasonable; 80–90% expensive; 90–100% only for exceptional trips; above budget rejected.

## Search Inputs

Number of travelers, origin airports, earliest/latest departure dates, min/max trip length, destinations or destination groups, cabin preferences, nonstop preference, maximum Amex points, allowed mileage programs, mixed-cabin toggle, overnight-connection toggle, positioning-flight toggle. Defaults reflect the traveler profile above.

## Destination Search

Support specific destinations (e.g. LHR, CDG, AMS, AUA, MBJ) and destination groups (Europe, Caribbean, Canada, Western United States, Mexico, Central America) that expand into configurable airport lists. Never claim to search "everywhere" unless the underlying API workflow genuinely supports it.

## Result Presentation

Each recommendation displays: overall score, airports, dates, nights, per-direction nonstop status, cabin, program, airline miles per traveler, estimated Amex points for two travelers, total round-trip points, seat count, taxes and fees when available, operating carrier, flight numbers and times when available, segment count, data-confidence status, reasons it ranked highly, potential concerns, and required verification steps.

## Filtering and Sorting

Sort by overall score, lowest points, or preferred airport; filter by nonstop, cabin, mileage program, departure airport, destination, maximum points, trip length; hide unverified results.

## Future Enhancements

Google Places (hotels, sports bars, restaurants, attractions), weather and seasonal suitability, Ticketmaster events, cash-fare comparisons, hotel-price estimates, saved searches, daily monitoring, email alerts, transfer-bonus tracking, historical award-availability tracking, natural-language trip requests, AI-generated trip summaries. These are secondary and must not delay the core Seats.aero award-search functionality.

## Core Success Criteria

1. Connect to the Seats.aero Partner API
2. Search award availability from PIE, TPA, MCO, FLL, and MIA
3. Require or verify two available seats
4. Strongly prioritize nonstop flights
5. Restrict recommendations to American Express transfer partners
6. Calculate estimated American Express points required
7. Pair outbound and return flights into complete trips
8. Reject trips exceeding the selected points budget
9. Rank trips using transparent rules
10. Clearly identify uncertainty and verification requirements
11. Present useful, complete trip recommendations rather than raw API results
12. Avoid exposing or mishandling API credentials
