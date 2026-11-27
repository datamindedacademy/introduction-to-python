# 05 - Functions and modules

**Words to use:** function, parameter, argument, keyword argument, default value, return value, type hint, docstring, module, import, test, assertion, test-driven development.

## Goal

Write functions in a module until given tests pass, write tests before a function exists, and import the module from a script.

## Why this matters

A function is the unit you can test, reuse and ask an AI assistant for. A test is how you accept code you did not write yourself.

## Background

- A **function** is a named block of code. You **define** it with `def` and **call** it with its name and brackets.
- **Parameters** are the inputs of a function. **Arguments** are the values you pass in.
- A **default value** makes a parameter optional: `def shorten(text, length=10)`. A call with one argument uses 10.
- A **keyword argument** names the parameter in the call: `shorten(text, length=5)`. It changes one default and leaves the others.
- `return` sends a result back to the caller. A function without `return` gives back `None`. A function can return a tuple: `return 75.0, "km/h"`. The caller unpacks it: `value, unit = f(text)`.
- A **type hint** says what a parameter or result should be: `def shorten(text: str, length: int = 10) -> str:`. Python does not check it, readers and AI assistants do.
- A **docstring** is a text in triple quotes on the first line of a function. It says what the function does.
- A **module** is a `.py` file with functions. You `import` it in another file.
- A **test** is a small function that calls your code and states what the result must be: `assert kg_to_lb(1) == 2.2046`. This statement is an **assertion**. When it is false, the test fails.
- **pytest** finds the functions named `test_...` and runs them. A failing test is **red**, a passing test **green**. See a red test, write code until it is green, go to the next one.
- **Test-driven development** means you write the test first and the code second. The test says what "correct" means, to you, to a colleague, or to an AI assistant.
- Compare floats with `pytest.approx(...)`, because `==` can fail on a correct float.

```python
def kg_to_lb(mass_kg: float) -> float:
    """Convert a mass from kilogram to pound."""
    return mass_kg * 2.2046
```

## How to read a failed test

This is a real failure from this exercise, shortened:

```text
>       assert station.parse_reading("75 km/h") == (75.0, "km/h")
E       AssertionError: assert (0.0, '') == (75.0, 'km/h')
E         At index 0 diff: 0.0 != 75.0

exercises/python/05-functions/test_station.py:19: AssertionError
========================= 7 failed, 2 passed in 0.03s ==========================
```

The `>` line is the failing assertion. The `E` lines give actual versus expected. The last line is the score. Read from the bottom up, like the tracebacks of exercise 07.

## Tasks

Tasks 1 and 2 use the files in `exercises/python/05-functions`. Task 3 uses new files in the same folder.

### Task 1: red to green

Run the tests and read the failures:

```sh
uv run pytest exercises/python/05-functions
```

Then complete `parse_reading` and `summarize` in `station.py`. `to_kmh` is done as an example. The tests are the specification. Run them until they all pass.

```text
============================== 9 passed in 0.03s ===============================
```

### Task 2: test first, then a script that uses the module

**Part A.** A function `classify(wind_kmh, warning_kmh=80, alarm_kmh=85)` does not exist yet. It returns `"OK"`, `"WARNING"` or `"ALARM"`. A wind speed at or above a limit counts as that level.

In `test_station.py`, write at least four tests for it first. Cover both boundaries and one call with a keyword argument that changes a limit. See them fail. Then write `classify` in `station.py` until they pass.

**Part B.** Open `report.py`. Write a `main()` that uses all four functions of `station.py` on `readings`: parse each reading, convert it to km/h, summarize the values, classify the highest one. Import the functions, do not copy them. Importing `report` must print nothing. Run it:

```sh
uv run python exercises/python/05-functions/report.py
```

```text
Readings: 5
Min: 71.0 km/h
Max: 87.07 km/h
Mean: 76.2 km/h
Median: 75.0 km/h
Status: ALARM
```

### Task 3: one convert function

This one is much harder.

Write a function `convert(value, from_unit, to_unit)` in a new file `units.py`, with its tests in a new file `test_units.py`, both in `exercises/python/05-functions`. Write the tests first. Run them with:

```sh
uv run pytest exercises/python/05-functions/test_units.py
```

The units are `km/h`, `m/s` and `mph` (speed) and `degC`, `K` and `degF` (temperature). Running `units.py` itself must print:

```text
46.6028
212.0
-273.15
```

Those are `convert(75, "km/h", "mph")`, `convert(100, "degC", "degF")` and `convert(0, "K", "degC")`, each rounded to 4 decimals.

Rules:

- One lookup dict for all units. No chain of `if`s over unit names.
- An unknown unit raises `ValueError`. Converting between a speed unit and a temperature unit raises `ValueError` too. Test both with `pytest.raises`.
- Write a round trip test: `convert(convert(x, a, b), b, a)` gives `x` with `pytest.approx`, for every pair of units of the same family.

## Open question

Write `def add_reading(value, readings=[]):` with a body that appends `value` to `readings` and returns `readings`. Call it three times with only the first argument. Explain the third result. What does this tell you about when Python evaluates a default value?
