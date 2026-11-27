# Work with the CSV station logs in the stations/ folder.
# Run from the repo root:
#   uv run python exercises/python/06-standard-library/summarize_stations.py

# Add the imports you need (csv, json, math, sys ...).
from pathlib import Path

# Path(__file__) is the path of this script. .parent is its folder.
# Building paths this way works on Windows, macOS and Linux, from any folder.
folder = Path(__file__).parent
stations_folder = folder / "stations"
output_folder = folder / "output"

# Task 1: read stations/station_01.csv and print its number of rows, its mean wind speed
# and its max wind speed. Every value from a CSV is text.

# Task 2: do the same for every CSV file in stations_folder, and write one JSON file,
# output/summary.json, with one object per station. Create the output folder if needed.

# Task 3: flag the stations that differ from the other stations. See the README.
