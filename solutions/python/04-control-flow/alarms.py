# Reference solution for exercise 04.

WIND_WARNING_KMH = 80
WIND_ALARM_KMH = 85

wind_speeds_kmh = [71, 76, 81, 84, 87, 79, 86, 73]

# --- Task 1: classify every reading ---
alarm_count = 0
for number, wind in enumerate(wind_speeds_kmh, start=1):
    if wind > WIND_ALARM_KMH:
        label = "ALARM"
        alarm_count += 1
    elif wind > WIND_WARNING_KMH:
        label = "WARNING"
    else:
        label = "OK"
    print(f"Reading {number}: {wind} km/h -> {label}")
print("Alarms:", alarm_count)

# --- Task 2: list comprehensions ---
alarm_readings = [w for w in wind_speeds_kmh if w > WIND_ALARM_KMH]
wind_speeds_mph = [round(w * 0.621371, 1) for w in wind_speeds_kmh]
print("Alarm readings:", alarm_readings)
print("In mph:", wind_speeds_mph)

# --- Task 3: alarm episodes ---
trend_kmh = [72, 81, 83, 82, 76, 84, 79, 82, 86, 89, 81, 78, 83, 85]

episodes = []  # each item: (start, end, length, peak), readings counted from 1
start = None
peak = 0
for number, wind in enumerate(trend_kmh, start=1):
    if wind > WIND_WARNING_KMH:
        if start is None:
            start = number
            peak = wind
        peak = max(peak, wind)
    elif start is not None:
        episodes.append((start, number - 1, number - start, peak))
        start = None
# An episode can still be open when the list ends.
if start is not None:
    episodes.append((start, len(trend_kmh), len(trend_kmh) - start + 1, peak))

if not episodes:
    print("No episodes")
else:
    longest = episodes[0]
    for i, episode in enumerate(episodes, start=1):
        first, last, length, high = episode
        print(f"Episode {i}: readings {first} to {last}, length {length}, peak {high}")
        if length > longest[2]:
            longest = episode
    print(f"Longest: readings {longest[0]} to {longest[1]}, {longest[2]} readings")
