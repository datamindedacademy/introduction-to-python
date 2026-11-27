# Reference solution for task 2 in exercise 07.

import csv
from pathlib import Path

logs_folder = Path(__file__).parent / "logs"

for path in sorted(logs_folder.glob("*.csv")):
    wind_speeds_kmh = []
    skipped = 0

    with open(path, newline="") as file:
        for row in csv.DictReader(file):
            try:
                wind_speeds_kmh.append(float(row["wind_kmh"]))
            except ValueError:
                skipped += 1

    mean_kmh = round(sum(wind_speeds_kmh) / len(wind_speeds_kmh), 2)
    print(f"{path.stem}: mean {mean_kmh} km/h, {skipped} rows skipped")
