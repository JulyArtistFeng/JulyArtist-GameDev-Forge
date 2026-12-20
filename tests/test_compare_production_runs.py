import unittest
from scripts.compare_production_runs import compare, template


class ProductionComparison(unittest.TestCase):
    def setUp(self):
        self.doc = template()
        self.pair = self.doc["pairs"][0]
        for arm in self.doc["arms"]:
            self.pair[arm].update(brief_sha256="a"*64, baseline="clean", host="fixture",
                                  model="test", tools="local", device="desktop", engine="test",
                                  budget_minutes=20, budget_usd=0, outcome="complete",
                                  evidence="run-"+arm, human_review=True, minutes_to_build=10)

    def test_missing_data(self):
        report = compare(self.doc)
        self.assertTrue(report["pilot"])
        self.assertIsNone(report["paired"]["cost_usd"]["median_delta"])

    def test_matched(self):
        self.pair["forge"]["minutes_to_build"] = 6
        self.assertEqual(compare(self.doc)["paired"]["minutes_to_build"]["median_delta"], -4)

    def test_hard_failure(self):
        self.pair["forge"]["hard_failures"] = ["broken save"]
        result = compare(self.doc)
        self.assertEqual(result["arms"]["forge"]["completed"], 0)
        self.assertEqual(result["paired"]["minutes_to_build"]["pairs"], 0)

    def test_unmatched(self):
        for field, value in (("device", "other"), ("evidence", "run-direct"),
                             ("budget_minutes", 10), ("cost_usd", float("nan"))):
            with self.subTest(field=field):
                row = self.pair["forge"]
                old = row[field]
                row[field] = value
                with self.assertRaises(ValueError):
                    compare(self.doc)
                row[field] = old

    def test_no_self_scoring(self):
        for arm in self.doc["arms"]:
            self.pair[arm]["scores"]["visual_quality"] = 5
        self.pair["direct"]["human_review"] = False
        self.assertIsNone(compare(self.doc)["paired"]["visual_quality"]["median_delta"])
