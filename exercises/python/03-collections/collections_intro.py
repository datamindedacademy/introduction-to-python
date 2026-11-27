# Lists, tuples, dicts and sets with weather station readings.
# Run from the repo root:
#   uv run python exercises/python/03-collections/collections_intro.py
# No loop and no `if` is needed. They come in exercise 04.

timestamps = ["09:00", "09:01", "09:02", "09:03", "09:04", "09:05"]
wind_speeds_kmh = [71, 73, 74, 72, 76, 75]

# --- Task 1: lists ---
# Print these three lines. The code must still be right when the list gets longer.
#   Last: 75
#   Top three: [76, 75, 74]
#   Trimmed mean: 73.5
# The trimmed mean is the mean without the single highest and single lowest reading.


# --- Task 2: dicts, tuples and sets ---
measurements = [
    {"timestamp": "09:00", "sensor": "W1", "wind_kmh": 71},
    {"timestamp": "09:01", "sensor": "W2", "wind_kmh": 74},
    {"timestamp": "09:02", "sensor": "W1", "wind_kmh": 76},
]
position = (52.01, 4.36)  # latitude and longitude of the station
sensor_ids = ["W1", "T1", "W1", "H1", "T1", "W2"]

# Add a fourth measurement: timestamp "09:03", sensor "W2", wind speed 73.
# Then print these four lines:
#   Measurements: 4
#   Wind speed of last: 73
#   Unique sensors: 4
#   Station: 52.01 N, 4.36 E


# --- Task 3: median and peak ---
# See the README.
