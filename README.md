# XPlaneControls

A Python framework for programmatically controlling aircraft in X-Plane 12 via its native UDP protocol. Supports parametric curve trajectory following.

## Aircraft

**Cessna 172SP Skyhawk** — included with every copy of X-Plane 12 (including the free demo). Stable, simple, ideal for control algorithm development.

## Architecture

```
Your Computer                         X-Plane 12
┌──────────────────┐                 ┌──────────────────┐
│  Python Scripts   │   UDP :49000   │  Flight Sim      │
│                   │ ──────────────►│  (Cessna 172SP)  │
│  xplane_ctrl      │                │                  │
│  ├─ udp_client    │   UDP :49001   │  Receives DREF   │
│  ├─ datarefs      │ ◄──────────── │  Sends state     │
│  ├─ pid           │                │                  │
│  ├─ controller    │                │                  │
│  └─ trajectory    │                │                  │
└──────────────────┘                 └──────────────────┘
```

## Prerequisites

- Python 3.10+
- X-Plane 12 (free demo works — 15-min flight sessions)
- Both running on the same machine (localhost UDP)

## Setup

```bash
git clone https://github.com/RaviAdluru/XPlaneControls.git
cd XPlaneControls
python -m venv venv
source venv/bin/activate        # macOS/Linux
# venv\Scripts\activate         # Windows
pip install -r requirements.txt
pip install -r requirements-dev.txt  # for testing/linting
```

## X-Plane Configuration

1. Open X-Plane 12, load the **Cessna 172SP** at any airport
2. The UDP protocol is active by default on port 49000
3. Run `python -m examples.connection_test` to verify

## Project Structure

```
XPlaneControls/
├── README.md
├── requirements.txt
├── requirements-dev.txt
├── setup.py
├── .gitignore
├── configs/
│   └── default.yaml
├── docs/
│   ├── implementation_guide.md    ← What to build and in what order
│   ├── xplane_setup.md           ← Detailed X-Plane config
│   └── contributing.md           ← How to contribute
├── src/
│   └── xplane_ctrl/
│       ├── __init__.py
│       ├── udp_client.py          ← STUB — Core UDP protocol
│       ├── datarefs.py            ← DONE — DataRef constants
│       ├── pid.py                 ← STUB — PID controller
│       ├── controller.py          ← STUB — Autopilot modes
│       ├── trajectory.py          ← STUB — Parametric curves
│       └── logger.py              ← STUB — CSV flight recorder
├── examples/
│   ├── connection_test.py         ← STUB
│   ├── fly_circle.py              ← STUB
│   └── fly_figure_eight.py        ← STUB
├── tests/
│   ├── test_pid.py                ← STUB
│   ├── test_trajectory.py         ← STUB
│   └── test_datarefs.py           ← STUB
└── scripts/
    └── plot_flight.py             ← STUB — visualize flight logs
```

Files marked **STUB** contain class/function signatures, docstrings, and detailed TODOs but raise `NotImplementedError`. See [docs/implementation_guide.md](docs/implementation_guide.md) for what to implement and in what order.

## Demo Version Notes

The free X-Plane 12 demo has a 15-minute flight session limit. After 15 minutes the sim resets. All plugin/UDP functionality works identically to the full version.

## License

MIT
