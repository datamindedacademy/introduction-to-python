"""Helper functions for weather station readings.

This file is a module: other scripts can import the functions from it.
The tests in test_station.py describe what each function must do.
"""

# How many of each unit make 1 km/h.
UNITS_PER_KMH = {"km/h": 1.0, "mph": 0.621371, "m/s": 1 / 3.6}


def parse_reading(text: str) -> tuple[float, str]:
    """Split a reading like "75 km/h" into its value and its unit."""
    # Task 1: make test_parse_reading and its two friends pass.
    return 0.0, ""


def to_kmh(value: float, unit: str = "km/h") -> float:
    """Convert a wind speed in km/h, mph or m/s to km/h."""
    # Done for you as an example: look the unit up in the dict.
    return value / UNITS_PER_KMH[unit]


def summarize(values: list[float], decimals: int = 2) -> dict:
    """Return count, min, max, mean and median of the values, rounded."""
    # Task 1: make the four test_summarize tests pass.
    return {}


# Task 2, part A: write the function classify here, after its tests fail.
# Write its tests in test_station.py FIRST.
# Task 3 does not go in this file. See the README.
