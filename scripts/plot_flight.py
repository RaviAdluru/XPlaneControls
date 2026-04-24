"""
Plot a flight log CSV to visualize actual vs. intended trajectory.

Usage:
    python scripts/plot_flight.py flight_logs/flight_20260423_143000.csv

TODO — implement:
    1. Load CSV with pandas
    2. Create a 2x2 subplot figure:
       - Top-left:    lat vs lon (top-down flight path)
       - Top-right:   altitude vs time
       - Bottom-left:  cross_track_error_m vs time
       - Bottom-right: aileron_cmd and elevator_cmd vs time
    3. On the top-left plot, overlay the intended trajectory curve
       (requires knowing which trajectory type was used — could store
       this in the CSV header or a sidecar JSON file)
    4. Save the figure as a PNG next to the CSV file
"""

import sys


def main():
    if len(sys.argv) < 2:
        print("Usage: python scripts/plot_flight.py <flight_log.csv>")
        sys.exit(1)
    raise NotImplementedError("TODO: see docstring above")


if __name__ == "__main__":
    main()
