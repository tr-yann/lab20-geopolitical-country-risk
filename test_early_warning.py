import unittest
from early_warning import Indicator, IndicatorInputError, assess_indicators

class EarlyWarningTests(unittest.TestCase):
    def item(self, **kw):
        d=dict(indicator_id="FX-1",name="Currency depreciation",unit="percent",observed_value=12,
               warning_threshold=10,critical_threshold=20,direction="HIGHER_IS_WORSE",
               observed_on="2026-06-01",source_reference="SRC-1",owner="Analyst",
               confidence=.8,exposure_link="Import cost")
        d.update(kw); return Indicator(**d)
    def test_warning(self):
        self.assertEqual(assess_indicators([self.item()],"2026-06-30")["indicators"][0]["level"],"WARNING")
    def test_critical(self):
        self.assertEqual(assess_indicators([self.item(observed_value=22)],"2026-06-30")["indicators"][0]["level"],"CRITICAL")
    def test_stale_data_escalates(self):
        r=assess_indicators([self.item(observed_value=1,observed_on="2025-01-01")],"2026-06-30")
        self.assertEqual(r["indicators"][0]["level"],"DATA_STALE")
        self.assertIn("FX-1",r["escalation_ids"])
    def test_lower_is_worse(self):
        x=self.item(observed_value=4,warning_threshold=5,critical_threshold=2,direction="LOWER_IS_WORSE")
        self.assertEqual(assess_indicators([x],"2026-06-30")["indicators"][0]["level"],"WARNING")
    def test_invalid_threshold_order(self):
        with self.assertRaises(IndicatorInputError):
            assess_indicators([self.item(warning_threshold=20,critical_threshold=10)],"2026-06-30")
    def test_future_observation_rejected(self):
        with self.assertRaises(IndicatorInputError):
            assess_indicators([self.item(observed_on="2027-01-01")],"2026-06-30")
    def test_non_finite_observation_rejected(self):
        with self.assertRaises(IndicatorInputError):
            assess_indicators([self.item(observed_value=float("nan"))],"2026-06-30")
    def test_stale_critical_signal_retains_severity(self):
        result=assess_indicators([self.item(observed_value=25,observed_on="2025-01-01")],"2026-06-30")
        self.assertEqual(result["indicators"][0]["level"],"STALE_CRITICAL")

if __name__=="__main__": unittest.main()
