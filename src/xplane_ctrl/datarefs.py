"""
DataRef path constants for X-Plane 12 — Cessna 172SP Skyhawk.

DataRefs are named variables inside X-Plane's simulation engine.
Full reference: https://developer.x-plane.com/datarefs/

These are string constants — no implementation needed.
Add new DataRefs here as you discover useful ones.
"""

# ── Position & orientation ────────────────────
DREF_LATITUDE       = "sim/flightmodel/position/latitude"       # degrees
DREF_LONGITUDE      = "sim/flightmodel/position/longitude"      # degrees
DREF_ALTITUDE_MSL   = "sim/flightmodel/position/elevation"      # meters MSL
DREF_ALTITUDE_AGL   = "sim/flightmodel/position/y_agl"          # meters AGL
DREF_PITCH          = "sim/flightmodel/position/theta"          # degrees
DREF_ROLL           = "sim/flightmodel/position/phi"            # degrees
DREF_HEADING_TRUE   = "sim/flightmodel/position/psi"            # degrees true
DREF_HEADING_MAG    = "sim/flightmodel/position/mag_psi"        # degrees magnetic

# ── Speeds ────────────────────────────────────
DREF_IAS            = "sim/flightmodel/position/indicated_airspeed"  # knots
DREF_TAS            = "sim/flightmodel/position/true_airspeed"       # m/s
DREF_GROUNDSPEED    = "sim/flightmodel/position/groundspeed"         # m/s
DREF_VERTICAL_SPEED = "sim/flightmodel/position/vh_ind_fpm"         # ft/min

# ── Angular rates ─────────────────────────────
DREF_PITCH_RATE = "sim/flightmodel/position/Q"   # deg/s
DREF_ROLL_RATE  = "sim/flightmodel/position/P"   # deg/s
DREF_YAW_RATE   = "sim/flightmodel/position/R"   # deg/s

# ── Control inputs (write these to override joystick) ──
DREF_YOKE_PITCH   = "sim/joystick/yoke_pitch_ratio"     # -1 to 1
DREF_YOKE_ROLL    = "sim/joystick/yoke_roll_ratio"       # -1 to 1
DREF_YOKE_HEADING = "sim/joystick/yoke_heading_ratio"    # -1 to 1

# ── Engine (single engine — C172SP) ───────────
DREF_THROTTLE = "sim/cockpit2/engine/actuators/throttle_ratio_all"
DREF_MIXTURE  = "sim/cockpit2/engine/actuators/mixture_ratio_all"
DREF_RPM      = "sim/cockpit2/engine/indicators/engine_speed_rpm[0]"

# ── Gear & brakes ─────────────────────────────
DREF_GEAR_HANDLE   = "sim/cockpit2/controls/gear_handle_down"
DREF_PARKING_BRAKE = "sim/cockpit2/controls/parking_brake_ratio"
DREF_FLAP_HANDLE   = "sim/cockpit2/controls/flap_ratio"

# ── Simulation ────────────────────────────────
DREF_SIM_SPEED = "sim/time/sim_speed"

# ── Convenience groups ────────────────────────
POSITION_DREFS    = [DREF_LATITUDE, DREF_LONGITUDE, DREF_ALTITUDE_MSL]
ORIENTATION_DREFS = [DREF_PITCH, DREF_ROLL, DREF_HEADING_TRUE]
SPEED_DREFS       = [DREF_IAS, DREF_TAS, DREF_GROUNDSPEED, DREF_VERTICAL_SPEED]
RATE_DREFS        = [DREF_PITCH_RATE, DREF_ROLL_RATE, DREF_YAW_RATE]
FULL_STATE_DREFS  = POSITION_DREFS + ORIENTATION_DREFS + SPEED_DREFS + RATE_DREFS

# ── Cessna 172SP reference performance ────────
C172_SPECS = {
    "name": "Cessna 172SP Skyhawk",
    "cruise_speed_ktas": 122,
    "vs0_kias": 40,     # stall, flaps down
    "vs1_kias": 48,     # stall, clean
    "vne_kias": 163,    # never exceed
    "vfe_kias": 110,    # max flap extension speed
    "max_weight_lbs": 2550,
    "ceiling_ft": 14000,
}
