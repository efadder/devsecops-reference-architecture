import unittest
from src.report import summarize


class Summary(unittest.TestCase):
    def test_counts(self):
        self.assertEqual(summarize([{"severity": "low"}] * 2), {"low": 2})

    def test_missing_label(self):
        with self.assertRaises(KeyError):
            summarize([{}])
