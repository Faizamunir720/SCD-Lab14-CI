"""Copy this into tests/ only on a temporary branch to demonstrate failure."""
import os
import unittest


class PipelineDemo(unittest.TestCase):
    def test_required_environment(self):
        self.assertEqual(os.environ.get("LAB_DEMO_MODE"), "ci",
                         "LAB_DEMO_MODE must be configured for this demo")
