"""Tests for convert() in units.py (reference solution)."""

import pytest
from units import UNITS, convert


def test_speed():
    assert convert(75, "km/h", "mph") == pytest.approx(46.6028, abs=1e-4)
    assert convert(36, "km/h", "m/s") == pytest.approx(10.0)


def test_temperature():
    assert convert(100, "degC", "degF") == pytest.approx(212.0)
    assert convert(0, "K", "degC") == pytest.approx(-273.15)
    assert convert(32, "degF", "K") == pytest.approx(273.15)


def test_unknown_unit_raises():
    with pytest.raises(ValueError):
        convert(1, "km/h", "knot")
    with pytest.raises(ValueError):
        convert(1, "knot", "km/h")


def test_mixed_families_raise():
    with pytest.raises(ValueError):
        convert(1, "km/h", "K")
    with pytest.raises(ValueError):
        convert(1, "degF", "mph")


def test_round_trip_every_pair():
    for a in UNITS:
        for b in UNITS:
            if UNITS[a][0] == UNITS[b][0]:
                assert convert(convert(12.5, a, b), b, a) == pytest.approx(12.5)
