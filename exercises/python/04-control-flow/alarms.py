# Control flow: classify wind speeds against warning limits.
# Run from the repo root:
#   uv run python exercises/python/04-control-flow/alarms.py

WIND_WARNING_KMH = 80
WIND_ALARM_KMH = 85

wind_speeds_kmh = [71, 76, 81, 84, 87, 79, 86, 73]

# --- Task 1: classify every reading ---
# Print one line per reading, counting from 1, and then the number of alarms:
#   Reading 1: 71 km/h -> OK
#   ...
#   Reading 8: 73 km/h -> OK
#   Alarms: 2
# ALARM is above WIND_ALARM_KMH, WARNING is above WIND_WARNING_KMH, OK is the rest.


# --- Task 2: list comprehensions ---
# Print these two lines. Each list is one list comprehension.
#   Alarm readings: [87, 86]
#   In mph: [44.1, 47.2, 50.3, 52.2, 54.1, 49.1, 53.4, 45.4]
# 1 km/h is 0.621371 mph. Round each value to 1 decimal.


# --- Task 3: alarm episodes ---
# See the README.
trend_kmh = [72, 81, 83, 82, 76, 84, 79, 82, 86, 89, 81, 78, 83, 85]
