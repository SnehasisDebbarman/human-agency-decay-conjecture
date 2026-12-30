import math
import unittest
from simulation import metrics, scenario, threshold, SCENARIOS

class Tests(unittest.TestCase):
    def test_capacity_bound(self):
        for a in [1,10,100,1000]:
            for h in [0,1,30,1000]:
                m=metrics(a,h)
                self.assertAlmostEqual(m["coverage_ceiling"],min(1,h/a))
                self.assertAlmostEqual(m["permissive_unreviewed_fraction"],max(0,1-h/a))
                self.assertTrue(0<=m["coverage_ceiling"]<=1)

    def test_fail_closed(self):
        m=metrics(100,20)
        self.assertEqual(m["fail_closed_executed_fraction"],.2)
        self.assertEqual(m["fail_closed_executed_review_coverage"],1)
        self.assertIsNone(metrics(100,0)["fail_closed_executed_review_coverage"])

    def test_crossing(self):
        p=SCENARIOS["demand-leading"]
        t=threshold(*p,.1)
        self.assertAlmostEqual(scenario(p,t)["coverage_ceiling"],.1)
        self.assertLess(scenario(p,t+1)["coverage_ceiling"],.1)
        self.assertGreater(scenario(p,t-1)["coverage_ceiling"],.1)

    def test_long_run(self):
        self.assertLess(scenario(SCENARIOS["demand-leading"],100)["coverage_ceiling"],.001)
        self.assertEqual(scenario(SCENARIOS["matched-growth"],60)["coverage_ceiling"],1)
        self.assertEqual(scenario(SCENARIOS["oversight-leading"],60)["coverage_ceiling"],1)

    def test_invalid_inputs(self):
        for a,h in [(0,1),(-1,1),(10,-1)]:
            with self.assertRaises(ValueError):
                metrics(a,h)
        with self.assertRaises(ValueError):
            threshold(100,120,.1,.1,.1)

if __name__=="__main__":
    unittest.main()
