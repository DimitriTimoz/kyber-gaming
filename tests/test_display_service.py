#!/usr/bin/env python3
"""Unit tests for display output selection and resolution switching in kyber_control_service."""

import os
import sys
import unittest
from unittest.mock import patch

SCRIPT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "scripts"))
if SCRIPT_DIR not in sys.path:
    sys.path.insert(0, SCRIPT_DIR)

import kyber_control_service as kcs


class TestDisplayControl(unittest.TestCase):
    def test_get_active_output_prefers_primary_over_first_connected(self):
        xrandr_sample = "\n".join([
            "Screen 0: minimum 8 x 8, current 1920 x 1080, maximum 32767 x 32767",
            "HDMI-0 connected (normal left inverted right x axis y axis)",
            "   1920x1080     60.00 +",
            "DFP-0 connected primary 1920x1080+0+0 (normal left inverted right x axis y axis) 600mm x 340mm",
            "   1920x1080     60.00*+",
        ])
        with patch.object(kcs, "run_cmd", return_value=xrandr_sample):
            self.assertEqual(kcs.get_active_output(), "DFP-0")

    def test_get_active_output_prefers_active_geometry_when_no_primary(self):
        xrandr_sample = "\n".join([
            "Screen 0: minimum 8 x 8, current 1920 x 1080, maximum 32767 x 32767",
            "DP-1 connected (normal left inverted right x axis y axis)",
            "HDMI-A-1 connected 1920x1080+0+0 (normal left inverted right x axis y axis)",
        ])
        with patch.object(kcs, "run_cmd", return_value=xrandr_sample):
            self.assertEqual(kcs.get_active_output(), "HDMI-A-1")

    def test_set_resolution_uses_existing_plain_mode_without_newmode(self):
        xrandr_sample = "\n".join([
            "Screen 0: minimum 8 x 8, current 1920 x 1080, maximum 32767 x 32767",
            "DFP-0 connected primary 1920x1080+0+0",
            "   1920x1080     60.00*+  120.00",
            "   2560x1440     60.00",
        ])
        calls = []

        def fake_run_cmd(cmd):
            calls.append(cmd)
            if cmd == "xrandr --current":
                return xrandr_sample
            return ""

        with patch.object(kcs, "run_cmd", side_effect=fake_run_cmd):
            result = kcs.set_resolution(2560, 1440, 60)

        self.assertEqual(result["status"], "ok")
        self.assertEqual(result["output"], "DFP-0")
        self.assertEqual(result["mode"], "2560x1440")
        self.assertFalse(any("--newmode" in c for c in calls))
        self.assertTrue(any("--output DFP-0 --mode 2560x1440 --rate 60" in c for c in calls))


if __name__ == "__main__":
    unittest.main()
