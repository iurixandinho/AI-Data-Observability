import unittest
import tempfile
from pathlib import Path
from observability.demo import generate
from observability.analytics import audit, anomalies, summarize, explain
from observability.access import allowed, require
from observability.storage import save, load

class CoreTests(unittest.TestCase):
    def setUp(self): self.frame = generate()
    def test_size(self): self.assertEqual(len(self.frame),90)
    def test_repeatability(self): self.assertTrue(self.frame.equals(generate()))
    def test_days(self):
        with self.assertRaises(ValueError): generate(days=1)
    def test_audit(self):
        a=audit(self.frame); self.assertTrue((a.mismatch == (a.difference_cents != 0)).all())
    def test_amount(self): self.assertGreater(summarize(self.frame)['absolute_difference_cents'],0)
    def test_anomalies(self): self.assertGreater(int(anomalies(self.frame).anomaly.sum()),0)
    def test_small_sample(self):
        with self.assertRaises(ValueError): anomalies(self.frame.head(3))
    def test_role(self): self.assertTrue(allowed('Analyst','audit'))
    def test_denial(self):
        with self.assertRaises(PermissionError): require('Viewer','audit')
    def test_unknown(self): self.assertFalse(allowed('Unknown','overview'))
    def test_storage(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/'demo.db'; save(self.frame,p); self.assertEqual(len(load(p)),90)
    def test_explain(self): self.assertIn('not evidence of loss',explain(self.frame))
