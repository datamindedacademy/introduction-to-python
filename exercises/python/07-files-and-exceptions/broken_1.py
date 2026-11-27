# This script is broken on purpose. Run it, read the traceback and fix it.
#   uv run python exercises/python/07-files-and-exceptions/broken_1.py

wind_speeds_kmh = [71, 74, 76, 72]

total = 0
for wind in wind_speeds_kmh:
    total = total + wind

average_kmh = total / len(wind_speeds_kmh)
print("Average wind speed:", average_kmh)
print("Highest wind speed:", maximum_kmh)
