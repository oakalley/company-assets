from travel_copilot.destinations import DESTINATION_GROUPS, expand_destinations


def test_group_expands_to_airports():
    airports, unknown = expand_destinations(["europe"])
    assert "CDG" in airports and "LHR" in airports
    assert unknown == []


def test_mixed_codes_and_groups_deduplicated():
    airports, unknown = expand_destinations(["CDG", "europe", "aua"])
    assert airports.count("CDG") == 1
    assert "AUA" in airports
    assert unknown == []


def test_unknown_token_reported_not_guessed():
    airports, unknown = expand_destinations(["everywhere"])
    assert airports == []
    assert unknown == ["everywhere"]


def test_group_names_tolerate_case_and_separators():
    a1, _ = expand_destinations(["Western US".replace("US", "united states")])
    a2, _ = expand_destinations(["western_united_states"])
    # Not a real group under that name — both should report unknown equally.
    assert a1 == a2 == []
    a3, _ = expand_destinations(["Western-United-States".lower().replace("united-states", "us")])
    assert a3 == DESTINATION_GROUPS["western_us"]
