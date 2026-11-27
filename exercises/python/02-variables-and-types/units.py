# Variables, types and conversions for a weather station.
# The data arrives as text, as it does from a file.
# Run from the repo root:
#   uv run python exercises/python/02-variables-and-types/units.py
# No loop and no `if` is needed. They come in exercise 04.

KMH_TO_MPH = 0.621371
ALARM_LIMIT_KMH = 70

# --- Task 1: text to numbers ---
wind_text = "75 km/h"
temperature_text = "7 degC"
# Print these two lines. Build them from the text values above, not by typing the numbers.
#   Wind speed: 75.00 km/h = 46.60 mph
#   Temperature: 7.00 degC = 280.15 K


# --- Task 2: read an error ---
# See the README. Add the line there below this comment.


# --- Task 3: a full reading ---
# See the README.
reading_line = "2026-01-15 09:00:00;W1;46.6 mph;44.6 degF"
