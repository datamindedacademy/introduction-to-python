# /// script
# requires-python = ">=3.13"
# dependencies = [
#     "matplotlib>=3.10",
# ]
# ///

# Reference solution for exercise 08, task 2: the script carries its own dependencies.

import sys

import matplotlib

matplotlib.use("Agg")  # draw to a file, no window needed
import matplotlib.pyplot as plt  # noqa: E402

minutes = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
wind_speeds_kmh = [71, 73, 74, 72, 76, 75, 78, 77, 74, 73]
alarm_limit_kmh = 85

plt.plot(minutes, wind_speeds_kmh, marker="o", label="Wind speed")
plt.axhline(alarm_limit_kmh, color="red", linestyle="--", label="Alarm limit")
plt.xlabel("Time (min)")
plt.ylabel("Wind speed (km/h)")
plt.title("Station WS-0042")
plt.legend()

output_file = sys.argv[1] if len(sys.argv) > 1 else "wind.png"
plt.savefig(output_file, dpi=150)
print("Saved", output_file)
