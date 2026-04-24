"""Tests for dataref constants."""

import sys
sys.path.insert(0, "src")

from xplane_ctrl import datarefs as dr


class TestDatarefs:

    def test_all_drefs_are_strings(self):
        for dref in dr.FULL_STATE_DREFS:
            assert isinstance(dref, str)

    def test_all_drefs_start_with_sim(self):
        for dref in dr.FULL_STATE_DREFS:
            assert dref.startswith("sim/"), f"{dref} doesn't start with sim/"

    def test_no_duplicate_drefs(self):
        assert len(dr.FULL_STATE_DREFS) == len(set(dr.FULL_STATE_DREFS))

    def test_c172_specs_has_required_keys(self):
        required = {"name", "cruise_speed_ktas", "vs0_kias", "vs1_kias"}
        assert required.issubset(dr.C172_SPECS.keys())
