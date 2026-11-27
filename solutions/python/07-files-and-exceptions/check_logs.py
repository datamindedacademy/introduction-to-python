# Reference solution for task 3 in exercise 07.
# Usage: check_logs.py [--strict] [file ...]   (no files: all of logs/)

import csv
import sys
from pathlib import Path

MAX_BAD_SHARE = 0.2
logs_folder = Path(__file__).parent / "logs"


def read_wind_speeds(path, strict):
    """Return (good wind speeds, number of bad rows) of one log."""
    wind_speeds_kmh = []
    bad = 0
    with open(path, newline="") as file:
        reader = csv.DictReader(file)
        for row in reader:
            try:
                wind_speeds_kmh.append(float(row["wind_kmh"]))
            except ValueError as err:
                value = row["wind_kmh"]
                message = f"{path.name} line {reader.line_num}: cannot convert {value!r}"
                if strict:
                    raise ValueError(message) from err
                bad += 1
                print("Warning:", message)
    rows = len(wind_speeds_kmh) + bad
    if bad / rows > MAX_BAD_SHARE:
        limit = f"{MAX_BAD_SHARE:.0%}"
        raise ValueError(f"{path.name}: {bad} of {rows} rows are bad, the limit is {limit}")
    return wind_speeds_kmh, bad


strict = "--strict" in sys.argv
paths = [Path(arg) for arg in sys.argv[1:] if arg != "--strict"]
try:
    for path in paths or sorted(logs_folder.glob("*.csv")):
        wind_speeds_kmh, bad = read_wind_speeds(path, strict)
        mean_kmh = round(sum(wind_speeds_kmh) / len(wind_speeds_kmh), 2)
        print(f"{path.stem}: mean {mean_kmh} km/h, {bad} rows skipped")
except FileNotFoundError as err:
    sys.exit(f"File not found: {Path(err.filename).name}")
except ValueError as err:
    sys.exit(f"Error: {err}")
