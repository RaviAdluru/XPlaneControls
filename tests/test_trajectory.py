"""Tests for trajectory generation and following."""

import sys
import math
sys.path.insert(0, "src")


class TestCircleTrajectory:

    def test_evaluate_returns_on_circle(self):
        """evaluate(t) should return a point at distance radius from origin."""
        pass  # TODO

    def test_full_loop_returns_to_start(self):
        """evaluate(0) and evaluate(1) should be the same point."""
        pass  # TODO

    def test_tangent_is_perpendicular_to_radius(self):
        """The tangent vector should be perpendicular to the position vector."""
        pass  # TODO


class TestFigureEightTrajectory:

    def test_crosses_origin_twice(self):
        """The figure-8 should pass through (0,0) at t=0 and t=0.5."""
        pass  # TODO


class TestTrajectoryFollower:

    def test_find_closest_t_at_known_point(self):
        """Aircraft sitting on the circle should find t_closest near that point."""
        pass  # TODO

    def test_guidance_heading_points_along_curve(self):
        """Target heading from compute_guidance should roughly match curve tangent."""
        pass  # TODO

    def test_bearing_to_north(self):
        """Bearing from (0,0) to (1,0) should be ~0° (north)."""
        pass  # TODO

    def test_distance_known_points(self):
        """1 degree of latitude ≈ 111,320 meters."""
        pass  # TODO
