"""
Parametric trajectory generation and following.

This is the core module for defining flight paths as parametric curves
and computing the guidance commands to follow them.

─────────────────────────────────────────────────────────────────────
CONCEPT: PARAMETRIC CURVES AS FLIGHT PATHS
─────────────────────────────────────────────────────────────────────

A parametric curve defines position as a function of a single
parameter t ∈ [0, 1]:

    x(t), y(t), z(t)   where  t=0 is start,  t=1 is end

In our coordinate system:
    x = longitude offset (degrees, scaled to meters via cosine correction)
    y = latitude offset (degrees, scaled to meters)
    z = altitude (feet MSL)

Examples of curves you can define:

    Circle:
        x(t) = R·cos(2πt)
        y(t) = R·sin(2πt)
        z(t) = constant altitude

    Figure-8:
        x(t) = R·sin(2πt)
        y(t) = R·sin(4πt) / 2
        z(t) = constant altitude

    Helix (climbing spiral):
        x(t) = R·cos(2πNt)
        y(t) = R·sin(2πNt)
        z(t) = z_start + (z_end - z_start) · t

    Racetrack (oval holding pattern):
        Piecewise: straight → semicircle → straight → semicircle

    Custom waypoints (cubic spline through N points):
        Fit a smooth spline through user-supplied (lat, lon, alt) waypoints.

─────────────────────────────────────────────────────────────────────
GUIDANCE: HOW TO FOLLOW THE CURVE
─────────────────────────────────────────────────────────────────────

At each control loop tick:

    1. Find the nearest point on the curve to the aircraft's current
       position. This gives you t_closest.

    2. Look ahead: compute a target point at t_target = t_closest + Δt.
       The lookahead distance Δt controls how "aggressively" the
       aircraft cuts toward the path vs smoothly approaching it.

    3. Compute the bearing from the aircraft to the target point.
       This becomes the heading setpoint for the heading PID.

    4. Compute the altitude at t_target.
       This becomes the altitude setpoint for the altitude PID.

    5. Compute cross-track error (perpendicular distance from the
       aircraft to the curve). This is useful for logging how
       accurately the aircraft follows the path.

─────────────────────────────────────────────────────────────────────
COORDINATE MATH
─────────────────────────────────────────────────────────────────────

Since the Cessna 172 operates at small scales (a few miles), we can
use a flat-earth approximation:

    meters_per_deg_lat ≈ 111_320
    meters_per_deg_lon ≈ 111_320 * cos(latitude_rad)

To convert a trajectory defined in meters (relative to a center point)
into lat/lon offsets:

    Δlat = y_meters / 111_320
    Δlon = x_meters / (111_320 * cos(center_lat_rad))

─────────────────────────────────────────────────────────────────────
TODO — IMPLEMENT THE CLASSES BELOW
─────────────────────────────────────────────────────────────────────
"""

import math
from dataclasses import dataclass


# ── Data types ────────────────────────────────

@dataclass
class TrajectoryPoint:
    """A single point on the trajectory."""
    latitude: float    # degrees
    longitude: float   # degrees
    altitude_ft: float # feet MSL
    heading: float     # degrees true (tangent direction at this point)
    t: float           # parameter value [0, 1]


@dataclass
class GuidanceCommand:
    """Output of the trajectory follower for one control tick."""
    target_heading: float     # degrees true — feed to heading PID
    target_altitude_ft: float # feet MSL — feed to altitude PID
    cross_track_error_m: float  # signed distance from path (+ = right of path)
    distance_to_next_m: float   # distance to the lookahead point
    t_closest: float            # current progress along curve [0, 1]
    path_complete: bool         # True when t_closest ≈ 1.0


# ── Trajectory Definitions ───────────────────

class TrajectoryBase:
    """Abstract base class for all trajectory types.

    TODO — implement in each subclass:

        evaluate(t: float) -> tuple[float, float, float]
            Return (x_meters, y_meters, altitude_ft) at parameter t.
            x and y are in meters relative to the trajectory center point.

        tangent(t: float) -> tuple[float, float]
            Return the (dx/dt, dy/dt) tangent vector at parameter t.
            Used to compute the heading along the curve.

        to_latlon(x_m, y_m) -> tuple[float, float]
            Convert local x,y meters to absolute lat/lon using the
            center_lat/center_lon and flat-earth approximation.

        from_latlon(lat, lon) -> tuple[float, float]
            Convert absolute lat/lon to local x,y meters.
    """

    def __init__(self, center_lat: float, center_lon: float):
        """
        Args:
            center_lat: Latitude of the trajectory origin (degrees).
            center_lon: Longitude of the trajectory origin (degrees).
        """
        self.center_lat = center_lat
        self.center_lon = center_lon
        # TODO: precompute meters_per_deg_lon using cos(center_lat)

    def evaluate(self, t: float) -> tuple[float, float, float]:
        raise NotImplementedError

    def tangent(self, t: float) -> tuple[float, float]:
        raise NotImplementedError

    def to_latlon(self, x_m: float, y_m: float) -> tuple[float, float]:
        raise NotImplementedError("TODO: flat-earth conversion")

    def from_latlon(self, lat: float, lon: float) -> tuple[float, float]:
        raise NotImplementedError("TODO: inverse flat-earth conversion")


class CircleTrajectory(TrajectoryBase):
    """Circular orbit at constant altitude.

    TODO — implement evaluate() and tangent():

        evaluate(t):
            x = radius_m * cos(2π * t)
            y = radius_m * sin(2π * t)
            z = altitude_ft
            return (x, y, z)

        tangent(t):
            dx = -radius_m * 2π * sin(2π * t)
            dy =  radius_m * 2π * cos(2π * t)
            return (dx, dy)
    """

    def __init__(self, center_lat, center_lon, radius_m: float, altitude_ft: float):
        super().__init__(center_lat, center_lon)
        self.radius_m = radius_m
        self.altitude_ft = altitude_ft

    def evaluate(self, t):
        raise NotImplementedError("TODO")

    def tangent(self, t):
        raise NotImplementedError("TODO")


class FigureEightTrajectory(TrajectoryBase):
    """Figure-8 (lemniscate) pattern at constant altitude.

    TODO — implement evaluate() and tangent():

        evaluate(t):
            x = radius_m * sin(2π * t)
            y = radius_m * sin(4π * t) / 2
            z = altitude_ft
            return (x, y, z)
    """

    def __init__(self, center_lat, center_lon, radius_m: float, altitude_ft: float):
        super().__init__(center_lat, center_lon)
        self.radius_m = radius_m
        self.altitude_ft = altitude_ft

    def evaluate(self, t):
        raise NotImplementedError("TODO")

    def tangent(self, t):
        raise NotImplementedError("TODO")


class HelixTrajectory(TrajectoryBase):
    """Climbing or descending spiral.

    TODO — implement evaluate() and tangent():

        evaluate(t):
            x = radius_m * cos(2π * num_loops * t)
            y = radius_m * sin(2π * num_loops * t)
            z = alt_start + (alt_end - alt_start) * t
            return (x, y, z)
    """

    def __init__(
        self, center_lat, center_lon,
        radius_m: float, alt_start_ft: float, alt_end_ft: float,
        num_loops: int = 3,
    ):
        super().__init__(center_lat, center_lon)
        self.radius_m = radius_m
        self.alt_start_ft = alt_start_ft
        self.alt_end_ft = alt_end_ft
        self.num_loops = num_loops

    def evaluate(self, t):
        raise NotImplementedError("TODO")

    def tangent(self, t):
        raise NotImplementedError("TODO")


class SplineTrajectory(TrajectoryBase):
    """Smooth cubic spline through user-defined waypoints.

    TODO — implement:

        __init__: accept a list of (lat, lon, alt) waypoints.
                  Convert to local x,y. Fit a cubic spline using
                  scipy.interpolate.CubicSpline or a manual implementation.

        evaluate(t): interpolate the spline at parameter t.

        tangent(t):  compute the spline derivative at t.

    This is the most flexible trajectory type — any shape is possible.
    """

    def __init__(self, center_lat, center_lon, waypoints: list[tuple[float, float, float]]):
        super().__init__(center_lat, center_lon)
        self.waypoints = waypoints
        # TODO: convert waypoints to local coords and fit cubic spline

    def evaluate(self, t):
        raise NotImplementedError("TODO")

    def tangent(self, t):
        raise NotImplementedError("TODO")


# ── Trajectory Follower ──────────────────────

class TrajectoryFollower:
    """Guidance algorithm that follows a TrajectoryBase curve.

    TODO — implement:

        __init__(trajectory, lookahead_t, num_search_points)
            Store the trajectory and guidance parameters.

        find_closest_t(lat, lon) -> float
            Sample the curve at num_search_points evenly spaced t values.
            Compute distance from (lat, lon) to each sample.
            Return the t with the smallest distance.
            (For better accuracy: refine with bisection around the best sample.)

        compute_guidance(lat, lon, alt_ft) -> GuidanceCommand
            1. t_closest = find_closest_t(lat, lon)
            2. t_target = t_closest + lookahead_t (clamped to 1.0)
            3. Evaluate trajectory at t_target → target lat/lon/alt
            4. Compute bearing from aircraft to target → target_heading
            5. Compute cross-track error (signed perpendicular distance)
            6. Return GuidanceCommand with all fields populated

        bearing_to(lat1, lon1, lat2, lon2) -> float
            Compute compass bearing in degrees from point 1 to point 2.
            Formula: atan2(sin(Δlon)·cos(lat2), cos(lat1)·sin(lat2) - sin(lat1)·cos(lat2)·cos(Δlon))

        distance_m(lat1, lon1, lat2, lon2) -> float
            Flat-earth distance in meters between two lat/lon points.
    """

    def __init__(
        self,
        trajectory: TrajectoryBase,
        lookahead_t: float = 0.02,
        num_search_points: int = 200,
    ):
        self.trajectory = trajectory
        self.lookahead_t = lookahead_t
        self.num_search_points = num_search_points

    def find_closest_t(self, lat: float, lon: float) -> float:
        raise NotImplementedError("TODO")

    def compute_guidance(self, lat: float, lon: float, alt_ft: float) -> GuidanceCommand:
        raise NotImplementedError("TODO")

    @staticmethod
    def bearing_to(lat1: float, lon1: float, lat2: float, lon2: float) -> float:
        raise NotImplementedError("TODO")

    @staticmethod
    def distance_m(lat1: float, lon1: float, lat2: float, lon2: float) -> float:
        raise NotImplementedError("TODO")
