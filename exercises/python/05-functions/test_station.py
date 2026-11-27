"""Tests for station.py.

Run them from the repo root:
    uv run pytest exercises/python/05-functions

A test is a function whose name starts with test_. It calls your code and
states with `assert` what the result must be. If the statement after `assert`
is false, the test fails.
"""

import pytest
import station

# pytest.approx compares floats with a tiny tolerance, because floats can have
# small rounding errors (0.1 + 0.2 is not exactly 0.3).


def test_parse_reading():
    assert station.parse_reading("75 km/h") == (75.0, "km/h")
    assert station.parse_reading("21.1 m/s") == (21.1, "m/s")


def test_parse_reading_extra_spaces():
    assert station.parse_reading("  46.6   mph ") == (46.6, "mph")


def test_parse_reading_decimal_comma():
    assert station.parse_reading("20,8 m/s") == (20.8, "m/s")


def test_to_kmh():
    # This function is already written, so this test passes.
    assert station.to_kmh(0.621371, "mph") == pytest.approx(1.0)
    assert station.to_kmh(21.1, "m/s") == pytest.approx(75.96)
    assert station.to_kmh(75, "km/h") == 75


def test_to_kmh_default_unit_is_kmh():
    assert station.to_kmh(75) == 75


def test_summarize_odd_count():
    assert station.summarize([74, 71, 72]) == {
        "count": 3,
        "min": 71,
        "max": 74,
        "mean": 72.33,
        "median": 72,
    }


def test_summarize_even_count():
    assert station.summarize([70, 90, 80, 72]) == {
        "count": 4,
        "min": 70,
        "max": 90,
        "mean": 78.0,
        "median": 76.0,
    }


def test_summarize_decimals():
    result = station.summarize([71.4, 73.2, 79.7], decimals=1)
    assert result == {"count": 3, "min": 71.4, "max": 79.7, "mean": 74.8, "median": 73.2}


def test_summarize_empty():
    assert station.summarize([]) == {"count": 0}


# Task 2, part A: write your tests for classify here, BEFORE you write it.
# The function does not exist yet. Run the tests: they must fail first.
