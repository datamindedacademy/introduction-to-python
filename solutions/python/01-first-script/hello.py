# Reference solution for exercise 01.
import sys

station_id = "WS-0042"
wind_speeds_kmh = [72, 74, 71]
average_kmh = sum(wind_speeds_kmh) / len(wind_speeds_kmh)

print("Hello, Ada!")
print("Station:", station_id)
print("Average wind speed in km/h:", average_kmh)
print("Python version:", sys.version.split()[0])
print("Python runs from:", sys.executable)
