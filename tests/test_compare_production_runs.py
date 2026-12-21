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

    def test_coordination_metrics(self):
        for arm in self.doc["arms"]:
            self.pair[arm]["coordination"].update(journey="pass", rework_minutes=5,
                retries=1, integration_conflicts=0, criteria={"ui": "verified", "sound": "missing"})
        team = self.pair["forge"]["coordination"]
        team.update(rework_minutes=3, integration_conflicts=1, journey="fail")
        team["criteria"]["sound"] = "verified"
        result = compare(self.doc)
        self.assertEqual(result["arms"]["forge"]["completed"], 0)
        self.assertEqual(result["arms"]["forge"]["journeys"], {"fail": 1})
        for k, d in [("rework_minutes", -2), ("integration_conflicts", 1),
                     ("journey_passed", -1), ("evidence_coverage", .5)]:
            self.assertEqual(result["paired"][k]["median_delta"], d)

    def test_legacy_and_unknown(self):
        del self.pair["forge"]["coordination"]
        report = compare(self.doc)
        self.assertEqual(report["paired"]["journey_passed"]["omitted"], 1)
        self.assertEqual(report["arms"]["forge"]["journeys"], {"not_assessed": 1})
        self.assertIsNone(report["paired"]["evidence_coverage"]["median_delta"])

    def test_reject_bad_coordination(self):
        record = self.pair["forge"]["coordination"]
        for key, value in [("integration_conflicts", True), ("retries", -1),
                           ("criteria", {"other": "verified"}), ("journey", "winning")]:
            old = record[key]
            record[key] = value
            with self.assertRaises(ValueError):
                compare(self.doc)
            record[key] = old
