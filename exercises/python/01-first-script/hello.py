# Your first Python script.
# Run it from the repo root:
#   uv run python exercises/python/01-first-script/hello.py
import sys

station_id = "WS-0042"
wind_speeds_kmh = [72, 74, 71]
average_kmh = sum(wind_speeds_kmh) / len(wind_speeds_kmh)

print("Hello, stranger!")
print("Station:", station_id)
print("Average wind speed in km/h:", average_kmh)

# --- Task 1 ---
# Make the first line greet you by name. Then add two lines that print the Python version
# and the path of the Python program that runs this script.
