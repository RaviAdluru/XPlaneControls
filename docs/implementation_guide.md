# Implementation Guide

This document explains what each module does, what you need to implement, the order to do it in, and how the trajectory system works.

## Implementation Order

Build these in order — each layer depends on the one before it.

```
Layer 1:  pid.py            (standalone, no dependencies)
Layer 2:  udp_client.py     (standalone, just sockets)
Layer 3:  logger.py         (standalone, just CSV writing)
Layer 4:  controller.py     (depends on pid + udp_client)
Layer 5:  trajectory.py     (depends on nothing, but used by controller)
Layer 6:  examples/         (wires everything together)
Layer 7:  scripts/plot_flight.py  (post-processing, uses matplotlib)
```

---

## Layer 1: `pid.py` — PID Controller

**What it is:** A feedback controller that takes an error signal (how far you are from where you want to be) and outputs a correction.

**What to implement:**

`__init__` — Store kp, ki, kd gains. Set `_integral = 0.0`, `_prev_error = None`, `_prev_time = None`. Store output clamp range and integral limit.

`update(error, dt)` — The core math:
```
P = kp * error
_integral += error * dt     (clamp to ±integral_limit)
I = ki * _integral
D = kd * (error - _prev_error) / dt    (0 on first call)
output = clamp(P + I + D, output_min, output_max)
```
Store `_prev_error` and `_prev_time` for next call. Return output.

`reset()` — Zero out all internal state.

`set_gains(kp, ki, kd)` — Update gains at runtime.

**How to test:** Run `pytest tests/test_pid.py` — fill in the test stubs too.

**What this looks like in X-Plane:** Nothing yet — this is a math module. But when connected, the PID output directly becomes the control surface deflection. If you set a target roll of 0° and the plane is rolled 10° right, the PID computes a negative aileron command to roll it back left.

---

## Layer 2: `udp_client.py` — X-Plane Communication

**What it is:** Sends and receives UDP packets using X-Plane's binary protocol.

**What to implement:**

`__init__` — Create a `socket.socket(AF_INET, SOCK_DGRAM)`, set timeout, bind to `local_port`.

`subscribe_dref(dref, freq_hz)` — Build this exact binary packet:
```python
packet = b"RREF\x00" + struct.pack("<ii", freq_hz, index) + dref.encode().ljust(400, b"\x00")
self._socket.sendto(packet, (self.xp_host, self.xp_port))
```
Track which index maps to which dref name. Increment index for each new subscription.

`receive_rref()` — Read from socket, verify header is `b"RREF"`, then parse 8-byte chunks:
```python
idx, value = struct.unpack_from("<if", data, offset)   # offset starts at 5, steps by 8
```
Map each index back to its dref name via your tracking dict.

`set_dref(dref, value)` — Build this packet:
```python
packet = b"DREF\x00" + struct.pack("<f", value) + dref.encode().ljust(500, b"\x00")
self._socket.sendto(packet, (self.xp_host, self.xp_port))
```

`send_control(elevator, aileron, rudder, ...)` — Call `set_dref` for each axis using the DREF paths from `datarefs.py`.

**How to test:** Start X-Plane with the Cessna 172 on a runway, run `connection_test.py`. You should see lat/lon/altitude values printing.

**What this looks like in X-Plane:** When you call `set_dref("sim/joystick/yoke_roll_ratio", 0.5)`, the yoke in the cockpit will visibly deflect to the right and the aircraft will start rolling.

---

## Layer 3: `logger.py` — Flight Data Recorder

**What it is:** Writes state dicts to a timestamped CSV file.

**What to implement:** Standard Python `csv.DictWriter`. Open a file in `start()`, write rows in `record()`, close in `stop()`. Flush every ~50 rows.

**What this looks like in X-Plane:** Nothing visible — but the CSV lets you plot altitude-over-time, cross-track error, etc. after a flight.

---

## Layer 4: `controller.py` — Autopilot

**What it is:** Reads aircraft state, computes errors, runs PIDs, sends commands. Each mode uses a different combination of PIDs.

**What to implement:**

The key insight is **cascaded PID loops**:

```
WINGS_LEVEL:
    error = 0 - current_roll
    aileron_cmd = roll_pid.update(error)

HEADING_HOLD:
    heading_error = target_heading - current_heading   (wrapped to ±180°)
    target_bank = heading_pid.update(heading_error)    (output: ±25° bank)
    roll_error = target_bank - current_roll
    aileron_cmd = roll_pid.update(roll_error)

ALTITUDE_HOLD:
    alt_error = target_alt - current_alt
    target_pitch = altitude_pid.update(alt_error)      (output: ±15° pitch)
    pitch_error = target_pitch - current_pitch
    elevator_cmd = pitch_pid.update(pitch_error)

FULL_AUTO:
    heading_hold + altitude_hold combined

TRAJECTORY_FOLLOW:
    guidance = follower.compute_guidance(lat, lon, alt)
    target_heading = guidance.target_heading
    target_altitude = guidance.target_altitude_ft
    → then run the FULL_AUTO PID chains with those targets
```

**What this looks like in X-Plane:** In WINGS_LEVEL mode, release the controls and the aircraft will stop rolling and fly straight. In HEADING_HOLD, the aircraft will bank and turn to the target heading, then level out. In TRAJECTORY_FOLLOW, the aircraft will fly the parametric curve you defined.

---

## Layer 5: `trajectory.py` — Parametric Curves

**What it is:** Defines flight paths as math functions and computes guidance commands to follow them.

### The Math

A parametric curve gives you a position for any value of t ∈ [0, 1]:

```
Circle:          x(t) = R·cos(2πt),       y(t) = R·sin(2πt)
Figure-8:        x(t) = R·sin(2πt),       y(t) = R·sin(4πt)/2
Helix:           x(t) = R·cos(2πNt),      y(t) = R·sin(2πNt),    z(t) = z₀ + (z₁-z₀)·t
Spline:          Cubic interpolation through arbitrary waypoints
```

x and y are in **meters relative to a center point**. To convert to lat/lon:

```
Δlat = y_meters / 111320
Δlon = x_meters / (111320 · cos(center_lat_radians))
```

### The Guidance Algorithm

Every control tick (10× per second):

```
1. FIND CLOSEST POINT
   Sample the curve at ~200 evenly-spaced t values.
   Compute distance from aircraft to each sample.
   The t with the smallest distance is t_closest.

2. LOOK AHEAD
   t_target = t_closest + lookahead_t   (e.g., 0.02)
   Evaluate the curve at t_target to get the target lat/lon/alt.

3. COMPUTE BEARING
   bearing = atan2(sin(Δlon)·cos(lat2),
                   cos(lat1)·sin(lat2) - sin(lat1)·cos(lat2)·cos(Δlon))
   Convert to degrees. This is the heading setpoint.

4. CROSS-TRACK ERROR
   The perpendicular distance from the aircraft to the curve.
   Positive = aircraft is right of the path.
   Log this to measure tracking accuracy.

5. RETURN GuidanceCommand
   target_heading, target_altitude, cross_track_error, progress
```

### What This Looks Like in X-Plane

When TRAJECTORY_FOLLOW mode is active with a CircleTrajectory:

- The aircraft will bank into a sustained turn
- It will maintain constant altitude around the circle
- The radius depends on airspeed and bank angle
- You can watch the heading continuously change as it orbits

With a HelixTrajectory:
- Same circling motion but the aircraft climbs (or descends) steadily
- Useful for altitude change maneuvers

With a FigureEightTrajectory:
- The aircraft will fly one lobe, then reverse its bank and fly the other
- The crossover point in the middle is where the bank transitions from left to right

### Visualizing the Trajectory

X-Plane doesn't draw your trajectory natively. Two ways to see it:

1. **Post-flight plotting:** Log lat/lon to CSV, then plot the actual path vs. the intended curve using `scripts/plot_flight.py` with matplotlib.

2. **Real-time in X-Plane:** Use X-Plane's map view (keyboard shortcut `m`) to see the aircraft's position. The trail it leaves on the map IS your trajectory visualization.

---

## Layer 6: Examples

Stub scripts that wire everything together. Each should be a `main()` function that:

1. Creates an `XPlaneUDP` client
2. Creates an `AircraftController`
3. (For trajectory examples) Creates a trajectory + follower
4. Runs a `while True` control loop with `ctrl.update()`
5. Prints status to terminal
6. Catches `Ctrl+C` to shut down cleanly

---

## Layer 7: `scripts/plot_flight.py`

Read a flight log CSV with pandas, plot:
- Top-down view: actual lat/lon path vs. intended trajectory curve
- Altitude over time
- Cross-track error over time
- Control surface commands over time

Use `matplotlib`. This is how you evaluate whether your implementation is working.

---

## PID Tuning Tips

The default gains in `configs/default.yaml` are starting points. To tune:

1. Start with P only (ki=0, kd=0). Increase kp until the aircraft responds but oscillates.
2. Add D to dampen the oscillation. Increase kd until oscillation stops.
3. Add a small I to eliminate steady-state offset (the aircraft drifting slightly off target).
4. If the aircraft oscillates wildly, your gains are too high. Halve everything and try again.

The Cessna 172 at ~100 knots is forgiving. Faster aircraft or tighter trajectories will need more careful tuning.
