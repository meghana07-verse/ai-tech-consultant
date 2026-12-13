
from task3_meeting_to_scope.app.scope import (
    extract_requests,
    estimate,
    compare_scopes,
)


# Existing tests
def test_extract_request():
    assert extract_requests("Client: We need better search on the site.")


def test_estimate_default():
    assert estimate("Add a simple button") == 4


def test_estimate_search():
    assert estimate("Improve search") == 8


def test_diff_new():
    assert "payments" in compare_scopes([], ["payments"])["new"]


def test_diff_unchanged():
    assert compare_scopes(["search"], ["search"])["unchanged"] == ["search"]


# Additional tests
def test_extract_payment_request():
    assert extract_requests("We need a payment feature.")


def test_extract_login_request():
    assert extract_requests("We want to improve login.")


def test_extract_create_request():
    assert extract_requests("We want to create a dashboard.")


def test_extract_multiple_requests():
    result = extract_requests(
        "We need better search.\nWe want to add payments."
    )
    assert len(result) == 2


def test_extract_empty_transcript():
    assert extract_requests("") == []


def test_extract_ignores_unrelated_text():
    assert extract_requests("The weather is nice today.") == []


def test_estimate_payment():
    assert estimate("Add payment functionality") == 12


def test_estimate_login():
    assert estimate("Improve login page") == 6


def test_estimate_search_case_insensitive():
    assert estimate("Improve SEARCH functionality") == 8


def test_estimate_default_for_unknown_request():
    assert estimate("Build a dashboard") == 4


def test_estimate_returns_integer():
    assert isinstance(estimate("Add search"), int)


def test_diff_removed():
    result = compare_scopes(["login"], [])
    assert "login" in result["removed"]


def test_diff_multiple_new_items():
    result = compare_scopes(
        ["login"],
        ["search", "payments", "login"]
    )
    assert set(result["new"]) == {"search", "payments"}


def test_diff_multiple_removed_items():
    result = compare_scopes(
        ["login", "search"],
        ["login"]
    )
    assert result["removed"] == ["search"]


def test_diff_all_removed():
    result = compare_scopes(["login", "search"], [])
    assert set(result["removed"]) == {"login", "search"}


def test_diff_all_new():
    result = compare_scopes([], ["login", "search"])
    assert set(result["new"]) == {"login", "search"}
