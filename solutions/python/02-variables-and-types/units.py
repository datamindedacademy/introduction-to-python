# Reference solution for exercise 02.

KMH_TO_MPH = 0.621371
ALARM_LIMIT_KMH = 70

# --- Task 1: text to numbers ---
wind_text = "75 km/h"
temperature_text = "7 degC"

wind_kmh = float(wind_text.split()[0])
wind_mph = wind_kmh * KMH_TO_MPH
print(f"Wind speed: {wind_kmh:.2f} km/h = {wind_mph:.2f} mph")

temperature_c = float(temperature_text.split()[0])
temperature_k = temperature_c + 273.15
print(f"Temperature: {temperature_c:.2f} degC = {temperature_k:.2f} K")

# --- Task 2: read an error ---
# The broken line was: print("Wind speed: " + wind_kmh)
print("Wind speed: " + str(wind_kmh) + " km/h")

# --- Task 3: a full reading ---
reading_line = "2026-01-15 09:00:00;W1;46.6 mph;44.6 degF"

timestamp_text, sensor, mph_text, degf_text = reading_line.split(";")
date_text, time_text = timestamp_text.split(" ")
reading_kmh = float(mph_text.split(" ")[0]) / KMH_TO_MPH
reading_c = (float(degf_text.split(" ")[0]) - 32) * 5 / 9
above_limit = reading_kmh > ALARM_LIMIT_KMH

print(f"Sensor {sensor} at {time_text} on {date_text}")
print(f"Wind speed: {reading_kmh:.2f} km/h")
print(f"Temperature: {reading_c:.2f} degC")
print("Above limit:", above_limit)
