"""
PID (Proportional-Integral-Derivative) Controller.

Theory:
    output = Kp * error  +  Ki * ∫error·dt  +  Kd * d(error)/dt

TODO — implement:

    __init__(kp, ki, kd, output_min, output_max, integral_limit, name)
        Store gains, set output clamp range, initialize internal state
        (_integral=0, _prev_error=None, _prev_time=None).

    update(error: float, dt: float | None) -> float
        1. Compute P term:  kp * error
        2. Accumulate I term:  _integral += error * dt, clamp to ±integral_limit
        3. Compute D term:  kd * (error - _prev_error) / dt  (0 on first call)
        4. Sum all three, clamp to [output_min, output_max]
        5. Store _prev_error and _prev_time for next call
        6. Return the clamped output

    reset()
        Zero out _integral, _prev_error, _prev_time.

    set_gains(kp, ki, kd)
        Update gains at runtime (useful for live tuning).
"""


class PIDController:

    def __init__(
        self,
        kp: float = 1.0,
        ki: float = 0.0,
        kd: float = 0.0,
        output_min: float = -1.0,
        output_max: float = 1.0,
        integral_limit: float = 10.0,
        name: str = "pid",
    ):
        raise NotImplementedError("TODO")

    def update(self, error: float, dt: float | None = None) -> float:
        raise NotImplementedError("TODO")

    def reset(self) -> None:
        raise NotImplementedError("TODO")

    def set_gains(self, kp: float, ki: float, kd: float) -> None:
        raise NotImplementedError("TODO")
