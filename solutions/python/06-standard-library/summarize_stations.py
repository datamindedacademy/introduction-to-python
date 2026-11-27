# Reference solution for exercise 06 (all three tasks).
#
# Usage:
#   uv run python solutions/python/06-standard-library/summarize_stations.py
#   (optional: a stations folder and a threshold in standard deviations)

import csv
import json
import math
import sys
from pathlib import Path

folder = Path(__file__).parent
stations_folder = Path(sys.argv[1]) if len(sys.argv) > 1 else folder / "stations"
threshold = float(sys.argv[2]) if len(sys.argv) > 2 else 1.8
output_folder = folder / "output"


def read_wind_speeds(path):
    with open(path, newline="") as file:
        return [float(row["wind_kmh"]) for row in csv.DictReader(file)]


# Task 1: one file
wind_speeds_kmh = read_wind_speeds(stations_folder / "station_01.csv")
print(f"Rows: {len(wind_speeds_kmh)}")
print(f"Mean wind speed: {round(sum(wind_speeds_kmh) / len(wind_speeds_kmh), 2)} km/h")
print(f"Max wind speed: {max(wind_speeds_kmh)} km/h")

# Task 2: every file, one JSON summary
paths = sorted(stations_folder.glob("*.csv"))
wind_by_station = {path.stem: read_wind_speeds(path) for path in paths}
summaries = [
    {
        "station": station,
        "rows": len(values),
        "wind_mean_kmh": round(sum(values) / len(values), 2),
        "wind_max_kmh": max(values),
    }
    for station, values in wind_by_station.items()
]
output_folder.mkdir(exist_ok=True)
with open(output_folder / "summary.json", "w") as file:
    json.dump(summaries, file, indent=2)
print(f"Wrote {len(summaries)} summaries to output/summary.json")

# Task 3: compare each station with all the other stations
rows = []
for station, values in wind_by_station.items():
    others = [p for other, vs in wind_by_station.items() if other != station for p in vs]
    others_mean = sum(others) / len(others)
    others_std = math.sqrt(sum((p - others_mean) ** 2 for p in others) / len(others))
    mean = sum(values) / len(values)
    deviation = (mean - others_mean) / others_std
    rows.append(
        {
            "station": station,
            "mean_kmh": round(mean, 2),
            "others_mean_kmh": round(others_mean, 2),
            "deviation_std": round(deviation, 2),
            "flagged": abs(deviation) > threshold,
        }
    )
rows.sort(key=lambda row: abs(row["deviation_std"]), reverse=True)
with open(output_folder / "outliers.csv", "w", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=list(rows[0].keys()), lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
for row in rows:
    if row["flagged"]:
        print(
            f"Flagged: {row['station']} ({row['deviation_std']} standard deviations, "
            f"limit {threshold})"
        )
