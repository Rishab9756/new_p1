from pathlib import Path
import unittest
import jointscout as js

GOOD = Path("examples/gripper.urdf").read_text()


class Checks(unittest.TestCase):
    def codes(self, xml):
        return {i["code"] for i in js.inspect_robot(xml)["issues"]}

    def test_good(self):
        self.assertFalse(self.codes(GOOD))

    def test_broken(self):
        self.assertEqual(self.codes(Path("examples/broken.urdf").read_text()), {"LINK","AXIS","ROOT"})

    def test_cycle(self):
        self.assertIn("CYCLE", self.codes(GOOD.replace('link="mount"', 'link="left"', 1)))

    def test_multiple_parents(self):
        self.assertIn("PARENT", self.codes(GOOD.replace('link="right"', 'link="left"')))

    def test_limits(self):
        for bad in ["-1", "nan", "inf", ""]:
            self.assertIn("RANGE", self.codes(GOOD.replace("0.04", bad)))

    def test_mass(self):
        self.assertIn("MASS", self.codes('<robot><link name="a"><inertial><mass value="-1"/></inertial></link></robot>'))

    def test_type(self):
        self.assertIn("TYPE", self.codes(GOOD.replace("prismatic", "slide")))

    def test_duplicate(self):
        self.assertIn("NAME", self.codes(GOOD.replace("jaw_left", "jaw_right")))

    def test_escape(self):
        self.assertIn("&lt;test&gt;", js.webpage(js.inspect_robot(GOOD.replace("Bench", "&lt;test&gt;"))))

    def test_wrong_document(self):
        with self.assertRaises(ValueError):
            js.inspect_robot("<world/>")
