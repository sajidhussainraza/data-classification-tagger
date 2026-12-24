import json, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from data_classification_tagger import evaluate, main, RULES

ROOT = Path(__file__).resolve().parents[1]
SAMPLE = json.loads((ROOT / "examples" / "sample.json").read_text())

class TestDataClassificationTagger(unittest.TestCase):
    def test_sample_passes(self):
        r = evaluate(SAMPLE)
        self.assertEqual(r["score"], 100); self.assertEqual(r["grade"], "pass")
        self.assertEqual(r["passed"], len(RULES)); self.assertEqual(r["findings"], [])
    def test_missing_field_fails(self):
        r = evaluate({})
        self.assertEqual(r["passed"], 0); self.assertEqual(len(r["findings"]), len(RULES))
        self.assertLess(r["score"], 100)
    def test_bad_input_type(self):
        with self.assertRaises(TypeError): evaluate([1, 2])
    def test_cli_fail_under(self):
        self.assertEqual(main(["--input", str(ROOT/"examples"/"sample.json"), "--fail-under", "90"]), 0)
        self.assertEqual(main(["--input", str(ROOT/"examples"/"failing.json"), "--fail-under", "100"]), 1)

if __name__ == "__main__": unittest.main()
