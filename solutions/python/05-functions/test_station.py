"""Tests for station.py (reference solution).

Run them from the repo root:
    uv run pytest solutions/python/05-functions
"""

import pytest
import station


def test_parse_reading():
    assert station.parse_reading("75 km/h") == (75.0, "km/h")
    assert station.parse_reading("21.1 m/s") == (21.1, "m/s")


def test_parse_reading_extra_spaces():
    assert station.parse_reading("  46.6   mph ") == (46.6, "mph")


def test_parse_reading_decimal_comma():
    assert station.parse_reading("20,8 m/s") == (20.8, "m/s")


def test_to_kmh():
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


# Task 2, part A: the tests you write before the function exists.
def test_classify_ok():
    assert station.classify(72) == "OK"


def test_classify_warning_boundary():
    assert station.classify(80) == "WARNING"
    assert station.classify(79.9) == "OK"


def test_classify_alarm_boundary():
    assert station.classify(85) == "ALARM"
    assert station.classify(84.9) == "WARNING"


def test_classify_keyword_limits():
    assert station.classify(72, warning_kmh=70) == "WARNING"
    assert station.classify(82, alarm_kmh=80) == "ALARM"
