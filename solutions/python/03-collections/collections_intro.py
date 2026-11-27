# Reference solution for exercise 03.

timestamps = ["09:00", "09:01", "09:02", "09:03", "09:04", "09:05"]
wind_speeds_kmh = [71, 73, 74, 72, 76, 75]

# --- Task 1: lists ---
print("Last:", wind_speeds_kmh[-1])
print("Top three:", sorted(wind_speeds_kmh, reverse=True)[:3])
middle = sorted(wind_speeds_kmh)[1:-1]
print("Trimmed mean:", round(sum(middle) / len(middle), 3))

# --- Task 2: dicts, tuples and sets ---
measurements = [
    {"timestamp": "09:00", "sensor": "W1", "wind_kmh": 71},
    {"timestamp": "09:01", "sensor": "W2", "wind_kmh": 74},
    {"timestamp": "09:02", "sensor": "W1", "wind_kmh": 76},
]
position = (52.01, 4.36)  # latitude and longitude of the station
sensor_ids = ["W1", "T1", "W1", "H1", "T1", "W2"]

measurements.append({"timestamp": "09:03", "sensor": "W2", "wind_kmh": 73})
print("Measurements:", len(measurements))
print("Wind speed of last:", measurements[-1]["wind_kmh"])
print("Unique sensors:", len(set(sensor_ids)))
latitude, longitude = position
print(f"Station: {latitude} N, {longitude} E")

# --- Task 3: median and peak ---
# For an odd count both indexes point at the middle item.
# For an even count they point at the two middle items.
ordered = sorted(wind_speeds_kmh)
count = len(ordered)
median_all = (ordered[(count - 1) // 2] + ordered[count // 2]) / 2
print("Median of all six:", round(median_all, 3))

ordered = sorted(wind_speeds_kmh[:5])
count = len(ordered)
median_five = (ordered[(count - 1) // 2] + ordered[count // 2]) / 2
print("Median of first five:", round(median_five, 3))

peak_kmh = max(wind_speeds_kmh)
peak_time = timestamps[wind_speeds_kmh.index(peak_kmh)]
print(f"Peak: {peak_kmh} km/h at {peak_time}")
