import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

import main


class ForecastTests(unittest.TestCase):
    def test_demo_cli(self):
        root = Path(__file__).resolve().parent
        with tempfile.TemporaryDirectory() as out:
            subprocess.run([sys.executable, str(root / 'main.py')], check=True,
                           env=dict(os.environ, MAKEFUN_INPUT_DIR=str(root / 'examples'),
                                    MAKEFUN_OUTPUT_DIR=out))
            rows = json.loads(Path(out, 'demo.out').read_text())['hours']
        self.assertEqual([r['hour'] for r in rows], list(range(2, 25)))
        self.assertEqual(rows[0]['q'][2], 1500)
        previous = [0] * 5
        for row in rows:
            q = row['q']
            self.assertEqual(len(q), 5)
            self.assertEqual(q, sorted(q))
            self.assertTrue(all(0 < x <= 1e9 and x >= p for x, p in zip(q, previous)))
            previous = q

    def test_no_history_keeps_median_at_anchor(self):
        self.assertTrue(all(r['q'][2] == 100 for r in main._build_hours(100, [])))

    def test_kernel_prefers_similar_openings(self):
        self.assertGreater(main._kernel_weight(100, 110), main._kernel_weight(100, 500))
