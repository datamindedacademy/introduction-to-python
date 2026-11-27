# 06 - The standard library: math, pathlib, csv, json

**Words to use:** standard library, import, path, glob pattern, header, DictReader, DictWriter, JSON, command-line argument.

## Goal

Use a few modules that come with Python. Write your first **automation script**: it loops over all CSV logs in a folder, reads each one, and writes files with the results.

## Why this matters

This is the main outcome of the course: work you now do by hand for each file is done by one script for a whole folder of station logs. Everything used here ships with Python, so there is nothing extra to install.

## Background

- The **standard library** is the set of modules that ship with Python. You do not install them. You only `import` them.
- `math` has maths tools: `math.sqrt`, `math.pi`, `math.isclose` and more.
- `pathlib` gives you `Path` objects for file paths. Join paths with `/`: `folder / "data.csv"`. This works on Windows, macOS and Linux, so never type `\` in a path yourself.
- `folder.glob("*.csv")` lists all files in a folder that match a pattern. `path.name` is `station_01.csv`, `path.stem` is `station_01`.
- `csv.DictReader` reads a CSV file and gives you every row as a dict, with the header names as keys.
- `json` saves and loads data in the JSON format: a text format for dicts, lists, numbers and text.
- `with open(path, newline="") as file:` opens a file and closes it for you when the block ends.
- `some_folder.mkdir(exist_ok=True)` creates a folder, and does nothing when it already exists. Writing a file into a folder that does not exist fails.
- `sys.argv` is the list of words typed after the script name. `sys.argv[0]` is the script itself, `sys.argv[1]` the first argument. It holds text.

## Tasks

Open `exercises/python/06-standard-library/summarize_stations.py`. The folder `stations/` holds the logs of three weather stations on the same morning: one row per minute, with a `timestamp`, `wind_kmh` and `temperature_c` column. Each task states the output to reach. Run with:

```sh
uv run python exercises/python/06-standard-library/summarize_stations.py
```

### Task 1: one file

Read `stations/station_01.csv` and print its number of rows, its mean wind speed and its max wind speed.

```text
Rows: 8
Mean wind speed: 72.51 km/h
Max wind speed: 75.0 km/h
```

### Task 2: every file

Do the same for every CSV file in `stations/`, and write the results to `output/summary.json`: a list with one object per station. The `output/` folder may not exist yet. Open the file in your editor and read it.

```text
Wrote 3 summaries to output/summary.json
```

The first object of `summary.json`:

```json
{
  "station": "station_01",
  "rows": 8,
  "wind_mean_kmh": 72.51,
  "wind_max_kmh": 75.0
}
```

### Task 3: find the odd station

This one is much harder.

A station behind a hedge or on a roof measures a different wind than its neighbours. Compare every station with all the other stations, and flag the stations that do not fit. For one station: take the readings of all the other stations together, and calculate their mean and their standard deviation (divide by the number of readings). The deviation of the station is its mean wind speed minus the mean of the others, divided by the standard deviation of the others. Flag the station when the deviation is above a threshold, in either direction.

Write `output/outliers.csv`, with one row per station, sorted from the largest deviation to the smallest (ignore the sign). Print a line for every flagged station. The stations folder is the first command-line argument and the threshold the second. Both are optional: the defaults are the `stations/` folder and 1.8.

```text
Flagged: station_01 (-1.85 standard deviations, limit 1.8)
```

`output/outliers.csv`:

```text
station,mean_kmh,others_mean_kmh,deviation_std,flagged
station_01,72.51,76.14,-1.85,True
station_02,77.34,73.72,1.74,False
station_03,74.94,74.92,0.0,False
```

Run it with a different threshold, to see more stations flagged:

```sh
uv run python exercises/python/06-standard-library/summarize_stations.py exercises/python/06-standard-library/stations 1.5
```

Rules:

- Only `math`, `csv`, `json`, `sys` and `pathlib`. No `statistics`, no pandas.
- Write the CSV with `csv.DictWriter`.
- Adding a fourth file to `stations/` must work without changing the code.

## Open question

Your script reads each log completely into memory. How would you summarise a 50 GB log on a laptop with 16 GB of memory, with only the standard library? Can you still get the standard deviation if you may read every row only once?
