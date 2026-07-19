# Travel Copilot: Product Goal and Functional Guidelines

## Product Goal

Build a private travel advisory application that helps a married couple discover and evaluate high-value trips using American Express Membership Rewards points.

The application should use Seats.aero as the primary source for airline award availability and transform raw award-search results into practical, ranked trip recommendations.

The central question the application should answer is:

> What are the best complete trips available for two travelers from our preferred Florida airports, using our available American Express points, while strongly prioritizing nonstop flights?

The application is an award-travel discovery and decision-support tool. It is not intended to book flights, transfer points, purchase hotels, or make reservations automatically.

---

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

---

## Preferred Departure Airports

Rank departure airports in this exact order:

1. **PIE** — St. Pete-Clearwater International Airport
2. **TPA** — Tampa International Airport
3. **MCO** — Orlando International Airport
4. **FLL** — Fort Lauderdale-Hollywood International Airport
5. **MIA** — Miami International Airport

Airport preference should influence ranking, but it should not override a materially better itinerary.

Examples:

- A nonstop flight from TPA should usually rank above a connecting flight from PIE
- A nonstop flight from MCO may rank above a significantly more expensive nonstop flight from TPA
- MIA and FLL should remain valid options when they provide materially better international award availability
- PIE should be searched and ranked first as a preference, while recognizing that it has a smaller airline network and may produce fewer useful award opportunities

Initially, complete round trips should return to the same Florida airport from which the traveler departed.

Separate-ticket positioning flights should be excluded by default.

---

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

The application should support:

- Economy
- Premium economy
- Business
- First

Default search order:

1. Business
2. Premium economy
3. Economy
4. First only when it represents reasonable value

Mixed-cabin itineraries should be excluded by default.

A first-class itinerary should not automatically outrank business class if it requires substantially more points.

### Trip Structure

The application should primarily recommend complete round trips.

Each recommendation should include:

- Outbound flight
- Return flight
- Total number of nights
- Total points required for both travelers
- Mileage program used
- Cabin
- Nonstop status in each direction
- Number of available seats
- Taxes and fees when available
- Any important uncertainty or verification requirement

One-way results may be shown during discovery, but they should not be presented as complete trip recommendations unless a compatible return is also found.

---

## Seats.aero Integration

Seats.aero should be the primary award-availability source.

The application should use the Seats.aero Partner API with the API key supplied through secure application configuration.

Authentication should use the required Seats.aero partner authorization header.

The application should never:

- Hard-code the API key
- Display the API key
- Log the API key
- Store the API key in search results
- Include the API key in exported files

### Primary Seats.aero Functions

The application should use Seats.aero to:

- Search cached award availability
- Search multiple origin airports
- Search multiple destinations
- Search date ranges
- Filter by cabin
- Filter for direct flights where supported
- Filter by mileage program
- Retrieve detailed itinerary information for shortlisted results
- Confirm flight segments, cabin, seat count, and direct-flight status where available

### Search Strategy

The application should not perform unnecessary detail requests for every result.

Preferred workflow:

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

Seats.aero data may be cached and may not reflect real-time airline availability.

Every result should include a clear warning:

> Verify award availability directly with the airline before transferring American Express Membership Rewards points.

The application should not imply that an award seat is guaranteed until verified on the airline's own website.

---

## American Express Transfer Logic

The application should only recommend mileage programs that are currently compatible with American Express Membership Rewards.

Maintain a configurable list of:

- Airline loyalty program
- Seats.aero source identifier
- American Express transfer eligibility
- Base transfer ratio
- Active transfer bonus, if any
- Effective transfer ratio
- Transfer increment
- Date last verified

Do not assume transfer relationships or ratios are permanent.

### Points Calculation

The application should distinguish between:

- Airline miles required
- American Express points required
- Transfer ratio
- Transfer bonus
- Total points required for two travelers
- Total points required for the round trip

Use conservative rounding.

All displayed totals should be labeled as estimates until transfer ratios and award pricing are verified.

Do not assume a transfer bonus is active unless it is explicitly configured and valid for the current date.

---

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

The application should track and display exclusion reasons rather than silently dropping results.

Example:

- 28 results excluded for insufficient seats
- 17 results exceeded the points budget
- 11 results lacked a compatible return
- 8 results required unsupported mileage programs
- 6 results were excluded for connections

---

## Ranking Guidelines

The ranking system should be deterministic and transparent.

Do not use an AI model to perform core arithmetic, filtering, or scoring.

AI may be used later to summarize results or explain tradeoffs, but the ranking itself should be based on explicit rules.

### Suggested Ranking Priorities

1. Nonstop status
2. Departure airport preference
3. Total American Express points required
4. Cabin quality
5. Schedule quality
6. Trip length fit
7. Taxes and fees
8. Data confidence

### Nonstop Ranking Rule

A complete nonstop round trip should rank above a connecting itinerary unless:

- The nonstop trip exceeds the points budget
- The nonstop result is materially incomplete or unreliable
- The nonstop itinerary has unacceptable dates or schedule
- The user explicitly chooses to allow and prioritize connections

Suggested nonstop ranking:

- Both directions nonstop: highest priority
- One direction nonstop: medium priority
- One stop in both directions: low priority
- Two or more stops: heavily penalized or excluded

### Airport Ranking

Suggested airport preference scoring:

| Airport | Score |
|---------|-------|
| PIE     | 15    |
| TPA     | 14    |
| MCO     | 10    |
| FLL     | 6     |
| MIA     | 5     |

Airport scoring should not be strong enough to make a poor PIE itinerary outrank a clearly superior nonstop TPA or MCO itinerary.

### Points Efficiency

The system should reward itineraries that use less of the available budget.

Suggested interpretation:

| Budget usage      | Interpretation                                        |
|-------------------|-------------------------------------------------------|
| 50% or less       | Excellent                                             |
| 50% to 65%        | Strong                                                |
| 65% to 80%        | Reasonable                                            |
| 80% to 90%        | Expensive                                             |
| 90% to 100%       | Only recommend when the trip quality is exceptional   |
| Above budget      | Reject                                                |

---

## Search Inputs

The application should allow the user to define:

- Number of travelers
- Selected origin airports
- Earliest departure date
- Latest departure date
- Minimum trip length
- Maximum trip length
- Specific destinations or destination groups
- Cabin preferences
- Nonstop preference
- Maximum American Express points
- Allowed mileage programs
- Whether mixed cabins are allowed
- Whether overnight connections are allowed
- Whether separate-ticket positioning flights are allowed

Default values should reflect the traveler profile described above.

---

## Destination Search

The application should support both:

### Specific Destination Search

Examples:

- LHR
- CDG
- AMS
- AUA
- MBJ

### Destination Group Search

Examples:

- Europe
- Caribbean
- Canada
- Western United States
- Mexico
- Central America

Destination groups should expand into configurable airport lists.

The application should not claim to search "everywhere" unless the underlying Seats.aero API workflow genuinely supports broad destination discovery.

---

## Result Presentation

Each complete trip recommendation should display:

- Overall score
- Departure airport
- Destination airport
- Outbound date
- Return date
- Number of nights
- Outbound nonstop status
- Return nonstop status
- Cabin
- Mileage program
- Airline miles required per traveler
- Estimated American Express points required for two travelers
- Total round-trip points
- Seat count
- Taxes and fees when available
- Operating carrier
- Flight numbers when available
- Departure and arrival times when available
- Number of segments
- Data-confidence status
- Reasons the trip ranked highly
- Potential concerns
- Required verification steps

Example:

> **Score: 92/100**
> TPA to CDG
> September 12 to September 20
> 8 nights
> Nonstop in both directions
> Business class
> Flying Blue
> Two seats confirmed
> Estimated total: 220,000 American Express points
>
> **Why it ranked highly:**
> Nonstop in both directions, strong departure airport, fits within budget, and business class for both travelers.
>
> **Verify before transferring:**
> Current award availability, transfer ratio, taxes, carrier surcharges, and exact flight details.

---

## Filtering and Sorting

The user should be able to:

- Sort by overall score
- Sort by lowest points
- Sort by preferred airport
- Filter by nonstop
- Filter by cabin
- Filter by mileage program
- Filter by departure airport
- Filter by destination
- Filter by maximum points
- Filter by trip length
- Hide unverified results

---

## Future Enhancements

The initial application should remain focused on award flights.

The architecture may later support:

- Google Places for hotels, sports bars, restaurants, and attractions
- Weather and seasonal suitability
- Ticketmaster events
- Cash-fare comparisons
- Hotel-price estimates
- Saved searches
- Daily monitoring
- Email alerts
- Transfer-bonus tracking
- Historical award-availability tracking
- Natural-language trip requests
- AI-generated trip summaries

These are secondary enhancements and should not delay the core Seats.aero award-search functionality.

---

## Core Success Criteria

The application is successful when it can:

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
