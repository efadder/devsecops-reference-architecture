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
