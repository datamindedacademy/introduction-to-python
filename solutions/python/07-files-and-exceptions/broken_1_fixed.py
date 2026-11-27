# Fixed version of broken_1.py.
# Error: NameError: name 'maximum_kmh' is not defined (line 12 of the broken file).
# The variable maximum_kmh was never created. Python only knows names that you assigned before.

wind_speeds_kmh = [71, 74, 76, 72]

total = 0
for wind in wind_speeds_kmh:
    total = total + wind

average_kmh = total / len(wind_speeds_kmh)
maximum_kmh = max(wind_speeds_kmh)
print("Average wind speed:", average_kmh)
print("Highest wind speed:", maximum_kmh)
