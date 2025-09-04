from expenses_tracker import add_expense, set_budget_limit
import pytest


def test_add_expenses():
    assert add_expense("Food", 30, "", "2020-03-21") == ["Food", 30, "", "2020-03-21"]
    assert add_expense("Good", 150, "Good purchased", "2020-03-12") == ["Good", 150, "Good purchased", "2020-03-12"]
    assert add_expense("Laptop", 23.4, "Laptop purchased", "2020-3-20") == ["Laptop", 23.4, "Laptop purchased", "2020-3-20"]


def test_set_budget_limit():
    dict = {}
    assert set_budget_limit(dict, "Food", 23) == {"Food": 23}
    assert set_budget_limit(dict, "Good", 70) == {"Food": 23, "Good": 70}
    assert set_budget_limit(dict, "Food", 100) == {"Food": 100, "Good": 70}
    assert set_budget_limit(dict, "Laptop", 123) == {"Food": 100, "Good": 70, "Laptop": 123}

# Call the main function that is part of pytest so that the
# computer will execute the test functions in this file.
pytest.main(["-v", "--tb=line", "-rN", __file__])
