"""
Fly a circular trajectory around the current position.

Steps:
    1. Take off in X-Plane, climb to ~3000 ft
    2. Run: python -m examples.fly_circle [radius_m] [altitude_ft]
    3. The aircraft will orbit in a circle
    4. Ctrl+C to disengage

TODO — implement main():
    1. Create XPlaneUDP client
    2. Read current position to get center lat/lon
    3. Create CircleTrajectory(center_lat, center_lon, radius, altitude)
    4. Create TrajectoryFollower(trajectory)
    5. Create AircraftController, attach trajectory
    6. Set mode to TRAJECTORY_FOLLOW
    7. Run control loop: ctrl.update() at 10 Hz
    8. Print cross-track error and progress
    9. On Ctrl+C: neutralize controls, save flight log
"""

import sys
sys.path.insert(0, "src")


def main():
    raise NotImplementedError("TODO: see docstring above")


if __name__ == "__main__":
    main()
