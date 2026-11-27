"""Check that the reference solutions run and give the right results."""

import csv
import json
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).parent.parent
EXERCISES = ROOT / "exercises" / "python"
SOLUTIONS = ROOT / "solutions" / "python"


def run(script, *args, stdin="", cwd=ROOT):
    """Run a script with the current Python and return the finished process."""
    return subprocess.run(
        [sys.executable, str(script), *args],
        input=stdin,
        capture_output=True,
        text=True,
        cwd=cwd,
        timeout=60,
    )


def run_ok(script, *args, stdin=""):
    result = run(script, *args, stdin=stdin)
    assert result.returncode == 0, result.stderr
    return result.stdout


def test_01_hello():
    out = run_ok(SOLUTIONS / "01-first-script" / "hello.py")
    assert "Station: WS-0042" in out
    assert "Average wind speed in km/h: 72.33" in out
    assert "Python version: 3." in out
    assert "Python runs from:" in out


def test_01_notebooks_are_valid():
    for folder in (EXERCISES, SOLUTIONS):
        path = folder / "01-first-script" / "first_notebook.ipynb"
        with open(path) as file:
            notebook = json.load(file)
        assert notebook["nbformat"] == 4
        assert len(notebook["cells"]) >= 3
        for cell in notebook["cells"]:
            if cell["cell_type"] == "code":
                assert cell["outputs"] == []


def test_01_solution_notebook_code_runs():
    with open(SOLUTIONS / "01-first-script" / "first_notebook.ipynb") as file:
        notebook = json.load(file)
    code = "\n".join("".join(c["source"]) for c in notebook["cells"] if c["cell_type"] == "code")
    namespace = {}
    exec(code, namespace)
    assert namespace["average_kmh"] == pytest.approx(72.333, abs=1e-3)


def test_02_units():
    out = run_ok(SOLUTIONS / "02-variables-and-types" / "units.py")
    assert "Wind speed: 75.00 km/h = 46.60 mph" in out
    assert "Temperature: 7.00 degC = 280.15 K" in out
    assert "Wind speed: 75.0 km/h\n" in out
    assert "Sensor W1 at 09:00:00 on 2026-01-15" in out
    assert "Wind speed: 75.00 km/h\n" in out
    assert "Temperature: 7.00 degC\n" in out
    assert "Above limit: True" in out


def test_03_collections():
    out = run_ok(SOLUTIONS / "03-collections" / "collections_intro.py")
    assert "Last: 75" in out
    assert "Top three: [76, 75, 74]" in out
    assert "Trimmed mean: 73.5" in out
    assert "Measurements: 4" in out
    assert "Wind speed of last: 73" in out
    assert "Unique sensors: 4" in out
    assert "Station: 52.01 N, 4.36 E" in out
    assert "Median of all six: 73.5" in out
    assert "Median of first five: 73.0\n" in out
    assert "Peak: 76 km/h at 09:04" in out


def test_04_control_flow():
    out = run_ok(SOLUTIONS / "04-control-flow" / "alarms.py")
    assert "Reading 3: 81 km/h -> WARNING" in out
    assert "Reading 5: 87 km/h -> ALARM" in out
    assert "Reading 8: 73 km/h -> OK" in out
    assert "Alarms: 2" in out
    assert "Alarm readings: [87, 86]" in out
    assert "In mph: [44.1, 47.2, 50.3, 52.2, 54.1, 49.1, 53.4, 45.4]" in out
    assert "Episode 1: readings 2 to 4, length 3, peak 83" in out
    assert "Episode 2: readings 6 to 6, length 1, peak 84" in out
    assert "Episode 3: readings 8 to 11, length 4, peak 89" in out
    assert "Episode 4: readings 13 to 14, length 2, peak 85" in out
    assert "Longest: readings 8 to 11, 4 readings" in out


def test_05_import_has_no_side_effects():
    folder = SOLUTIONS / "05-functions"
    result = subprocess.run(
        [sys.executable, "-c", "import station, report; print(station.to_kmh(0.621371, 'mph'))"],
        capture_output=True,
        text=True,
        cwd=folder,
    )
    assert result.returncode == 0, result.stderr
    assert result.stdout.strip() == "1.0"


def test_05_report():
    out = run_ok(SOLUTIONS / "05-functions" / "report.py")
    assert out.splitlines() == [
        "Readings: 5",
        "Min: 71.0 km/h",
        "Max: 87.07 km/h",
        "Mean: 76.2 km/h",
        "Median: 75.0 km/h",
        "Status: ALARM",
    ]
    direct = run_ok(SOLUTIONS / "05-functions" / "station.py")
    assert direct.strip() == "74.9955"


def run_pytest(folder):
    """Run pytest on one folder in its own process.

    Each folder gets its own process, so the two `station.py` and
    `test_station.py` files (starter and solution) never meet in one run.
    """
    return subprocess.run(
        [sys.executable, "-m", "pytest", str(folder), "-q", "-p", "no:cacheprovider"],
        capture_output=True,
        text=True,
        cwd=ROOT,
        timeout=120,
    )


def test_05_solution_tests_pass():
    result = run_pytest(SOLUTIONS / "05-functions")
    assert result.returncode == 0, result.stdout
    assert "18 passed" in result.stdout
    assert "failed" not in result.stdout


def test_05_units():
    out = run_ok(SOLUTIONS / "05-functions" / "units.py")
    assert out.split() == ["46.6028", "212.0", "-273.15"]


def test_05_starter_tests_are_red():
    result = run_pytest(EXERCISES / "05-functions")
    assert result.returncode == 1, result.stdout
    assert "7 failed, 2 passed" in result.stdout
    out = result.stdout.replace("\\", "/")
    for name in (
        "test_parse_reading",
        "test_parse_reading_extra_spaces",
        "test_parse_reading_decimal_comma",
        "test_summarize_odd_count",
        "test_summarize_even_count",
        "test_summarize_decimals",
        "test_summarize_empty",
    ):
        assert f"FAILED exercises/python/05-functions/test_station.py::{name}" in out
    # Failures must be failed assertions, not import or collection errors.
    assert "error" not in out.lower().replace("assertionerror", "")


def test_05_starter_has_no_classify_yet():
    folder = EXERCISES / "05-functions"
    assert "def classify" not in (folder / "station.py").read_text()
    tests = (folder / "test_station.py").read_text()
    assert "classify" not in tests.split("def test_summarize_empty")[0]


def test_06_summarize_stations():
    stations = EXERCISES / "06-standard-library" / "stations"
    assert len(list(stations.glob("*.csv"))) == 3
    script = SOLUTIONS / "06-standard-library" / "summarize_stations.py"
    out = run_ok(script, str(stations))
    assert "Rows: 8\nMean wind speed: 72.51 km/h\nMax wind speed: 75.0 km/h" in out
    output = SOLUTIONS / "06-standard-library" / "output"
    with open(output / "summary.json") as file:
        summaries = json.load(file)
    assert [item["station"] for item in summaries] == ["station_01", "station_02", "station_03"]
    assert summaries[0]["rows"] == 8
    assert summaries[0]["wind_mean_kmh"] == pytest.approx(72.51)
    assert summaries[0]["wind_max_kmh"] == pytest.approx(75.0)
    with open(output / "outliers.csv", newline="") as file:
        rows = list(csv.DictReader(file))
    assert [row["station"] for row in rows] == ["station_01", "station_02", "station_03"]
    assert [row["flagged"] for row in rows] == ["True", "False", "False"]
    assert float(rows[0]["deviation_std"]) == pytest.approx(-1.85)
    assert "Flagged: station_01 (-1.85 standard deviations, limit 1.8)" in out
    assert "Flagged: station_02" not in out
    assert "Flagged: station_02" in run_ok(script, str(stations), "1.5")


def test_06_solution_stations_match_exercise_stations():
    for path in (EXERCISES / "06-standard-library" / "stations").glob("*.csv"):
        other = SOLUTIONS / "06-standard-library" / "stations" / path.name
        assert other.read_text() == path.read_text()


def test_06_default_paths():
    out = run_ok(SOLUTIONS / "06-standard-library" / "summarize_stations.py")
    assert "Flagged: station_01" in out
    assert (SOLUTIONS / "06-standard-library" / "output" / "summary.json").exists()


def test_07_summarize_logs_skips_and_counts():
    out = run_ok(SOLUTIONS / "07-files-and-exceptions" / "summarize_logs.py")
    assert "station_01: mean 72.51 km/h, 0 rows skipped" in out
    assert "station_02: mean 77.14 km/h, 1 rows skipped" in out
    assert "station_04: mean 73.67 km/h, 4 rows skipped" in out


def test_07_check_logs_strict_stops_at_first_bad_row():
    script = SOLUTIONS / "07-files-and-exceptions" / "check_logs.py"
    result = run(script, "--strict")
    assert result.returncode == 1
    assert result.stderr.strip() == "Error: station_02.csv line 4: cannot convert 'ERR'"
    assert "station_01: mean 72.51 km/h" in result.stdout
    assert "station_03" not in result.stdout


def test_07_check_logs_skips_until_too_many_bad_rows():
    script = SOLUTIONS / "07-files-and-exceptions" / "check_logs.py"
    result = run(script)
    assert result.returncode == 1
    assert "station_02: mean 77.14 km/h, 1 rows skipped" in result.stdout
    assert "station_03: mean 74.94 km/h, 0 rows skipped" in result.stdout
    assert result.stderr.strip() == (
        "Error: station_04.csv: 4 of 8 rows are bad, the limit is 20%"
    )
    station_02 = SOLUTIONS / "07-files-and-exceptions" / "logs" / "station_02.csv"
    assert run_ok(script, str(station_02)).endswith("1 rows skipped\n")


def test_07_check_logs_missing_file():
    result = run(SOLUTIONS / "07-files-and-exceptions" / "check_logs.py", "nope.csv")
    assert result.returncode == 1
    assert result.stderr.strip() == "File not found: nope.csv"


def test_07_broken_1_fails_as_intended():
    result = run(EXERCISES / "07-files-and-exceptions" / "broken_1.py")
    assert result.returncode != 0
    assert result.stderr.strip().splitlines()[-1].startswith("NameError:")


def test_07_broken_1_fixed_works():
    out = run_ok(SOLUTIONS / "07-files-and-exceptions" / "broken_1_fixed.py")
    assert "Highest wind speed: 76" in out


def test_08_plot(tmp_path):
    target = tmp_path / "wind.png"
    run_ok(SOLUTIONS / "08-uv-project" / "plot_wind.py", str(target))
    assert target.exists()
    assert target.read_bytes()[:8] == b"\x89PNG\r\n\x1a\n"
    header = (SOLUTIONS / "08-uv-project" / "plot_wind.py").read_text()
    assert header.startswith("# /// script\n")
    assert '"matplotlib' in header.split("# ///")[1]


@pytest.mark.parametrize(
    "script",
    [
        "01-first-script/hello.py",
        "02-variables-and-types/units.py",
        "03-collections/collections_intro.py",
        "04-control-flow/alarms.py",
        "05-functions/station.py",
        "05-functions/report.py",
        "06-standard-library/summarize_stations.py",
        "07-files-and-exceptions/summarize_logs.py",
        "07-files-and-exceptions/check_logs.py",
        "08-uv-project/plot_wind.py",
    ],
)
def test_starters_do_not_crash(script, tmp_path):
    args = [str(tmp_path / "x.png")] if script.startswith("08") else []
    result = run(EXERCISES / script, *args)
    assert result.returncode == 0, result.stderr
