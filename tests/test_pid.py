"""Tests for PID controller — write tests as you implement."""

import sys
sys.path.insert(0, "src")


class TestPIDController:

    def test_proportional_output(self):
        """P-only: output should equal kp * error (within clamp range)."""
        pass  # TODO

    def test_output_is_clamped(self):
        """Output must never exceed output_min / output_max."""
        pass  # TODO

    def test_integral_accumulates(self):
        """Repeated calls with constant error should grow I term."""
        pass  # TODO

    def test_integral_windup_protection(self):
        """Integral term must not exceed integral_limit."""
        pass  # TODO

    def test_derivative_responds_to_change(self):
        """D term should be nonzero when error changes between calls."""
        pass  # TODO

    def test_reset_clears_state(self):
        """After reset(), output should match a fresh controller."""
        pass  # TODO

    def test_zero_error_gives_zero(self):
        """Zero error with no history should give zero output."""
        pass  # TODO
