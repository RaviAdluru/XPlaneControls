"""
Connection test — verify Python can talk to X-Plane.

Run with X-Plane open and a Cessna 172SP loaded:
    python -m examples.connection_test

TODO — implement main():
    1. Create an XPlaneUDP client
    2. Subscribe to POSITION_DREFS + ORIENTATION_DREFS + DREF_IAS
    3. Loop: receive_rref(), print lat/lon/alt/pitch/roll/heading/ias
    4. Handle KeyboardInterrupt to close cleanly
"""

import sys
sys.path.insert(0, "src")


def main():
    raise NotImplementedError("TODO: see docstring above")


if __name__ == "__main__":
    main()
