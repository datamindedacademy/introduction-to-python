"""Convert a value between units of the same family (speed or temperature)."""

# unit: (family, factor, offset). Base value (m/s or K) = value * factor + offset.
UNITS = {
    "m/s": ("speed", 1.0, 0.0),
    "km/h": ("speed", 1 / 3.6, 0.0),
    "mph": ("speed", 0.44704, 0.0),
    "K": ("temperature", 1.0, 0.0),
    "degC": ("temperature", 1.0, 273.15),
    "degF": ("temperature", 5 / 9, 273.15 - 32 * 5 / 9),
}


def convert(value, from_unit, to_unit):
    """Convert `value` from `from_unit` to `to_unit`."""
    for unit in (from_unit, to_unit):
        if unit not in UNITS:
            raise ValueError(f"Unknown unit: {unit!r}. Use one of {list(UNITS)}.")
    from_family, from_factor, from_offset = UNITS[from_unit]
    to_family, to_factor, to_offset = UNITS[to_unit]
    if from_family != to_family:
        raise ValueError(f"Cannot convert {from_family} ({from_unit}) to {to_family} ({to_unit}).")
    base = value * from_factor + from_offset
    return (base - to_offset) / to_factor


if __name__ == "__main__":
    print(round(convert(75, "km/h", "mph"), 4))
    print(round(convert(100, "degC", "degF"), 4))
    print(round(convert(0, "K", "degC"), 4))
