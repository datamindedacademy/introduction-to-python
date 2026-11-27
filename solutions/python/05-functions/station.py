"""Helper functions for weather station readings.

This file is a module: other scripts can import the functions from it.
"""

# How many of each unit make 1 km/h.
UNITS_PER_KMH = {"km/h": 1.0, "mph": 0.621371, "m/s": 1 / 3.6}


def parse_reading(text: str) -> tuple[float, str]:
    """Split a reading like "75 km/h" into its value and its unit."""
    value, unit = text.replace(",", ".").split()
    return float(value), unit


def to_kmh(value: float, unit: str = "km/h") -> float:
    """Convert a wind speed in km/h, mph or m/s to km/h."""
    return value / UNITS_PER_KMH[unit]


def summarize(values: list[float], decimals: int = 2) -> dict:
    """Return count, min, max, mean and median of the values, rounded."""
    if not values:
        return {"count": 0}
    ordered = sorted(values)
    middle = len(ordered) // 2
    if len(ordered) % 2 == 1:
        median = ordered[middle]
    else:
        median = (ordered[middle - 1] + ordered[middle]) / 2
    return {
        "count": len(values),
        "min": round(ordered[0], decimals),
        "max": round(ordered[-1], decimals),
        "mean": round(sum(values) / len(values), decimals),
        "median": round(median, decimals),
    }


def classify(wind_kmh, warning_kmh=80, alarm_kmh=85):
    """Return "OK", "WARNING" or "ALARM" for a wind speed."""
    if wind_kmh >= alarm_kmh:
        return "ALARM"
    if wind_kmh >= warning_kmh:
        return "WARNING"
    return "OK"


if __name__ == "__main__":
    print(round(to_kmh(46.6, "mph"), 4))
