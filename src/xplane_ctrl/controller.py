"""
High-level aircraft controller — combines PIDs + trajectory following.

TODO — implement:

    AircraftController:

        __init__(client: XPlaneUDP, loop_hz: float)
            Create PID instances for roll, pitch, heading, altitude.
            Store the UDP client reference.

        subscribe()
            Subscribe to all FULL_STATE_DREFS at the loop frequency.

        read_state() -> dict
            Call receive_rref(), convert units (meters→feet, m/s→knots),
            return a clean dict with keys like altitude_ft, roll_deg, etc.

        set_mode(mode: str)
            Switch between IDLE / WINGS_LEVEL / HEADING_HOLD /
            ALTITUDE_HOLD / FULL_AUTO / TRAJECTORY_FOLLOW.
            Reset all PIDs when switching.

        set_trajectory(trajectory, follower)
            Attach a TrajectoryBase and TrajectoryFollower for
            TRAJECTORY_FOLLOW mode.

        update() -> dict
            One control loop tick:
            1. Read aircraft state
            2. Based on mode, compute PID errors:
               - WINGS_LEVEL: roll error = 0 - current_roll
               - HEADING_HOLD: heading error → target bank → roll error
               - ALTITUDE_HOLD: alt error → target pitch → pitch error
               - TRAJECTORY_FOLLOW: call follower.compute_guidance()
                 to get target heading + altitude, then use heading
                 and altitude PID chains
            3. Send control commands via client.send_control()
            4. Return the state dict (for logging)

        _heading_error(target, current) -> float
            Shortest-path heading difference in [-180, +180].
            Positive = turn right.

    Suggested PID gains for Cessna 172SP (starting points):
        roll:     kp=0.02,  ki=0.001, kd=0.01
        pitch:    kp=0.03,  ki=0.002, kd=0.015
        heading:  kp=1.5,   ki=0.05,  kd=0.3
        altitude: kp=0.01,  ki=0.001, kd=0.005
"""

from .udp_client import XPlaneUDP
from .pid import PIDController
from .trajectory import TrajectoryBase, TrajectoryFollower


class AircraftController:

    VALID_MODES = {
        "IDLE", "WINGS_LEVEL", "HEADING_HOLD",
        "ALTITUDE_HOLD", "FULL_AUTO", "TRAJECTORY_FOLLOW",
    }

    def __init__(self, client: XPlaneUDP, loop_hz: float = 10.0):
        raise NotImplementedError("TODO")

    def subscribe(self) -> None:
        raise NotImplementedError("TODO")

    def read_state(self) -> dict[str, float]:
        raise NotImplementedError("TODO")

    def set_mode(self, mode: str) -> None:
        raise NotImplementedError("TODO")

    def set_target_heading(self, heading_deg: float) -> None:
        raise NotImplementedError("TODO")

    def set_target_altitude(self, altitude_ft: float) -> None:
        raise NotImplementedError("TODO")

    def set_trajectory(self, trajectory: TrajectoryBase, follower: TrajectoryFollower) -> None:
        raise NotImplementedError("TODO")

    def update(self) -> dict[str, float]:
        raise NotImplementedError("TODO")

    @staticmethod
    def _heading_error(target: float, current: float) -> float:
        raise NotImplementedError("TODO")
