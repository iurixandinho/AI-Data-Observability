import unittest
import pandas as pd

from observability.demo import generate

from observability.executive import (
    classify_severity,
    executive_metrics,
    severity_report,
    pipeline_ranking,
    historical_trends,
    executive_summary
)


class ExecutiveTests(unittest.TestCase):

    def setUp(self):
        self.frame = generate()
        self.metrics = executive_metrics(self.frame)

    def test_total_observations(self):
        self.assertEqual(self.metrics["observations"], 90)

    def test_consistent(self):
        self.assertEqual(self.metrics["consistent"], 80)

    def test_mismatches(self):
        self.assertEqual(self.metrics["mismatches"], 10)

    def test_mismatch_rate(self):
        self.assertAlmostEqual(
            self.metrics["mismatch_rate"], 11.11, places=2
        )

    def test_quality_score(self):
        self.assertAlmostEqual(
            self.metrics["data_quality_score"], 88.89, places=2
        )

    def test_sla_compliance(self):
        self.assertAlmostEqual(
            self.metrics["sla_compliance"], 87.78, places=2
        )

    def test_sla_violations(self):
        self.assertEqual(self.metrics["sla_violations"], 11)

    def test_health_score(self):
        self.assertAlmostEqual(
            self.metrics["pipeline_health_score"],
            88.44,
            places=2
        )

    def test_total_records(self):
        self.assertEqual(self.metrics["total_records"], 9883)

    def test_absolute_difference(self):
        self.assertEqual(
            self.metrics["absolute_difference_cents"],
            30852261
        )

    def test_critical_mismatches(self):
        self.assertEqual(
            self.metrics["critical_mismatches"], 10
        )

    def test_severity_consistent(self):
        self.assertEqual(classify_severity(0), "CONSISTENT")

    def test_severity_low(self):
        for amount in [1, 9999, -9999]:
            with self.subTest(amount=amount):
                self.assertEqual(
                    classify_severity(amount), "LOW"
                )

    def test_severity_medium(self):
        for amount in [10000, 99999, -10000]:
            with self.subTest(amount=amount):
                self.assertEqual(
                    classify_severity(amount), "MEDIUM"
                )

    def test_severity_high(self):
        for amount in [100000, 999999, -100000]:
            with self.subTest(amount=amount):
                self.assertEqual(
                    classify_severity(amount), "HIGH"
                )

    def test_severity_critical(self):
        for amount in [1000000, -1000000, 5000000]:
            with self.subTest(amount=amount):
                self.assertEqual(
                    classify_severity(amount), "CRITICAL"
                )

    def test_severity_report(self):
        result = severity_report(self.frame)

        self.assertEqual(len(result), 90)

        self.assertEqual(
            int((result["severity"] == "CRITICAL").sum()),
            10
        )

        self.assertEqual(
            int((result["severity"] == "CONSISTENT").sum()),
            80
        )

    def test_pipeline_ranking(self):
        result = pipeline_ranking(self.frame)

        self.assertEqual(len(result), 3)

        self.assertEqual(
            set(result["pipeline"]),
            {"Alpha", "Beta", "Gamma"}
        )

        self.assertEqual(
            result["rank"].tolist(), [1, 2, 3]
        )

        self.assertTrue(
            result["pipeline_health_score"]
            .is_monotonic_decreasing
        )

        self.assertEqual(
            int(result["observations"].sum()), 90
        )

    def test_historical_trends(self):
        result = historical_trends(self.frame)

        self.assertEqual(len(result), 30)

        self.assertEqual(
            int(result["observations"].sum()), 90
        )

        self.assertTrue(
            result["date"].is_monotonic_increasing
        )

    def test_summary_and_invalid_inputs(self):
        result = executive_summary(self.frame)

        self.assertIn("90 synthetic observations", result)

        self.assertIn(
            "not confirmed losses", result
        )

        for invalid_sla in [0, -1, float("nan"), float("inf")]:
            with self.subTest(sla=invalid_sla):
                with self.assertRaises(ValueError):
                    executive_metrics(
                        self.frame,
                        sla_seconds=invalid_sla
                    )

        with self.assertRaises(ValueError):
            executive_metrics(self.frame.iloc[0:0])

        relaxed = executive_metrics(
            self.frame,
            sla_seconds=60
        )

        self.assertEqual(
            relaxed["sla_compliance"], 100.0
        )


if __name__ == "__main__":
    unittest.main()
