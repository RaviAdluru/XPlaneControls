"""
Fly a figure-8 trajectory around the current position.

Steps:
    1. Take off in X-Plane, climb to ~3000 ft
    2. Run: python -m examples.fly_figure_eight [radius_m] [altitude_ft]
    3. Ctrl+C to disengage

TODO — implement main():
    Same structure as fly_circle.py but using FigureEightTrajectory.
"""

import sys
sys.path.insert(0, "src")


def main():
    raise NotImplementedError("TODO: see docstring above")


if __name__ == "__main__":
    main()
