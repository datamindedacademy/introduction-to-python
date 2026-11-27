# Reference solution for exercise 05.
from station import classify, parse_reading, summarize, to_kmh


def main():
    readings = ["71 km/h", "46.6 mph", "21.1 m/s", "72 km/h", "54.1 mph"]
    values_kmh = []
    for text in readings:
        value, unit = parse_reading(text)
        values_kmh.append(to_kmh(value, unit))
    stats = summarize(values_kmh)
    print(f"Readings: {stats['count']}")
    print(f"Min: {stats['min']} km/h")
    print(f"Max: {stats['max']} km/h")
    print(f"Mean: {stats['mean']} km/h")
    print(f"Median: {stats['median']} km/h")
    print(f"Status: {classify(stats['max'])}")


if __name__ == "__main__":
    main()
