"""
Flight data logger — records telemetry to CSV.

TODO — implement:

    FlightLogger:

        __init__(log_dir)
            Store the output directory path.

        start() -> Path
            Create the log directory if needed.
            Open a new CSV file named flight_YYYYMMDD_HHMMSS.csv.
            Write the header row.
            Record the start timestamp.

        record(state: dict)
            Write one row from the state dict returned by controller.update().
            Flush to disk every ~50 rows so data survives a crash.

        stop()
            Flush and close the file.

    Suggested CSV columns:
        timestamp, elapsed_sec, latitude, longitude, altitude_ft,
        pitch_deg, roll_deg, heading_true, ias_knots, vs_fpm,
        aileron_cmd, elevator_cmd, cross_track_error_m, mode
"""

from pathlib import Path


class FlightLogger:

    def __init__(self, log_dir: str | Path = "flight_logs"):
        raise NotImplementedError("TODO")

    def start(self) -> Path:
        raise NotImplementedError("TODO")

    def record(self, state: dict) -> None:
        raise NotImplementedError("TODO")

    def stop(self) -> None:
        raise NotImplementedError("TODO")
