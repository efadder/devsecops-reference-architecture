import unittest
from test_contract import example
from engine import evaluate


class Decisions(unittest.TestCase):

    def test_duplicate(self):
        d = example()
        d["approved"]["lab_adaptor"] = "1.2.0"
        with self.assertRaises(ValueError):
            evaluate(d)

    def test_unknown_inventory(self):
        d = example()
        d["bom"]["components"] = []
        with self.assertRaises(ValueError):
            evaluate(d)

    def test_purl_mismatch(self):
        d = example()
        d["bom"]["components"][0]["version"] = "9.9"
        with self.assertRaises(ValueError):
            evaluate(d)

    def test_qualified_purl_cannot_hide_in_version(self):
        d = example()
        component = d["bom"]["components"][0]
        component["version"] = d["approved"]["lab.adaptor"] = "1.2.0?source=lab"
        component["purl"] += "?source=lab"
        with self.assertRaises(ValueError):
            evaluate(d)

    def test_manifest_normalization_collision(self):
        d = example()
        d["approved"]["LAB__adaptor"] = "1.2.0"
        with self.assertRaises(ValueError):
            evaluate(d)

    def test_bad_package_coordinates(self):
        for name, version in (("bad/name", "1"), (" ", "1"), ("lab", 1), ("lab", " ")):
            d = example()
            d["approved"][name] = version
            with self.assertRaises(ValueError):
                evaluate(d)

    def test_duplicate_sbom_reference(self):
        d = example()
        for component in d["bom"]["components"]:
            component["bom-ref"] = "ambiguous"
        with self.assertRaises(ValueError):
            evaluate(d)

    def test_non_library_is_out_of_scope(self):
        d = example()
        d["bom"]["components"][0]["type"] = "device"
        with self.assertRaises(ValueError):
            evaluate(d)
