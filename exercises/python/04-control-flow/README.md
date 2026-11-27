# 04 - Control flow

**Words to use:** condition, comparison operator, branch, for loop, iteration, indentation, enumerate, list comprehension.

## Goal

Make decisions with `if`, repeat work with `for`, count readings that are outside the limits, and build lists with list comprehensions.

## Why this matters

A loop with a condition is the core of nearly every automation script: go over all readings, files or runs and act on some of them. List comprehensions are what you will meet most in code from colleagues and from AI assistants, so you need to read them fluently.

## Background

- `if`, `elif` and `else` choose one path. Python checks the conditions from top to bottom and runs the first one that is true.
- **Comparison** operators: `>`, `<`, `>=`, `<=`, `==` (equal), `!=` (not equal). Combine with `and`, `or` and `not`.
- A `for` loop takes the items of a collection one by one:

  ```python
  for name in names:
      print("Hello", name)
  ```

  `enumerate(names)` gives the position and the item together, and `enumerate(names, start=1)` starts counting at 1.
- **Indentation** (4 spaces) is part of the syntax. Everything indented under `if` or `for` belongs to it.
- A **list comprehension** builds a list in one line. `[t for t in temperatures_c if t > 90]` gives the same list as this loop:

  ```python
  hot = []
  for t in temperatures_c:
      if t > 90:
          hot.append(t)
  ```

  Without the `if` part it converts every item: `[t * 2 for t in temperatures_c]`.

## Tasks

Open `exercises/python/04-control-flow/alarms.py`. There are three tasks. Each one states the output to reach. Run with:

```sh
uv run python exercises/python/04-control-flow/alarms.py
```

### Task 1: classify every reading

Go over `wind_speeds_kmh`. For each reading print its number (counting from 1), the value and its class: ALARM above `WIND_ALARM_KMH`, WARNING above `WIND_WARNING_KMH`, OK otherwise. After the loop print the number of alarms.

```text
Reading 1: 71 km/h -> OK
Reading 2: 76 km/h -> OK
Reading 3: 81 km/h -> WARNING
Reading 4: 84 km/h -> WARNING
Reading 5: 87 km/h -> ALARM
Reading 6: 79 km/h -> OK
Reading 7: 86 km/h -> ALARM
Reading 8: 73 km/h -> OK
Alarms: 2
```

### Task 2: list comprehensions

Build two lists, each with one list comprehension: the readings above `WIND_ALARM_KMH`, and all readings converted from km/h to mph (1 km/h is 0.621371 mph), rounded to 1 decimal.

```text
Alarm readings: [87, 86]
In mph: [44.1, 47.2, 50.3, 52.2, 54.1, 49.1, 53.4, 45.4]
```

### Task 3: alarm episodes

This one is much harder.

`trend_kmh` holds 14 readings. An **episode** is a run of consecutive readings above `WIND_WARNING_KMH`. Print every episode with the numbers of its first and last reading (counting from 1), its length and its highest value. Then print the longest episode.

```text
Episode 1: readings 2 to 4, length 3, peak 83
Episode 2: readings 6 to 6, length 1, peak 84
Episode 3: readings 8 to 11, length 4, peak 89
Episode 4: readings 13 to 14, length 2, peak 85
Longest: readings 8 to 11, 4 readings
```

Rules:

- Find the episodes in one `for` loop over the readings, with `enumerate`. No `import`.
- It must also work when the last reading is above the limit.
- For a list of your own with no episode at all, it prints `No episodes` and nothing else.

## Open question

Take your list comprehension and replace the square brackets with round ones. Print the result. What did you get? Why would that difference matter for a log with ten million rows?
