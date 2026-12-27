"""Regression checks for exposed answers and the historical comparison cohort."""
import contextlib
import io
import unittest

import listen_compare as lc


class ComparisonTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.items = lc.index(lc.DATA)
        cls.p09 = ("length/P09.mp3", "1")

    def report(self, answers, cohort="paired"):
        stream = io.StringIO()
        with contextlib.redirect_stdout(stream):
            lc.report(self.items, answers, cohort=cohort)
        return next(line for line in stream.getvalue().splitlines()
                    if line.startswith("length/mp3"))

    def test_original_baseline(self):
        self.assertEqual(len(self.items), 915)
        self.assertEqual(len({uid[0] for uid in self.items}), 276)
        trial = self.items[self.p09]
        self.assertTrue(trial.baseline_excluded)
        self.assertEqual(trial.response, "EXPOSED")
        line = self.report({uid: trial.response for uid, trial in self.items.items()})
        self.assertIn("total  14 omitted  5 abstained  0 excluded  1", line)
        self.assertIn("39/40 markers, 7 exact files", line)

    def test_p09_cannot_enter_paired_cohort(self):
        answers = {uid: trial.response for uid, trial in self.items.items()}
        before = self.report(answers)
        # Simulates a completed fresh answer, not a replay of the historical slot.
        answers[self.p09] = self.items[self.p09].key
        self.assertEqual(before, self.report(answers))
        independent = self.report(answers, cohort="independent")
        self.assertIn("excluded  0", independent)
        self.assertIn("44/45 markers, 8 exact files", independent)

    def test_exposed_new_answer_is_not_an_abstention_or_omission(self):
        answers = {uid: trial.response for uid, trial in self.items.items()}
        answers[self.p09] = "EXPOSED"
        independent = self.report(answers, cohort="independent")
        self.assertIn("omitted  5 abstained  0 excluded  1", independent)
        self.assertIn("39/40 markers", independent)

    def test_exposure_removes_only_affected_slot_from_exact_score(self):
        items = {
            ("x.wav", "1"): lc.Trial("test", "A", "A", "hash"),
            ("x.wav", "2"): lc.Trial("test", "B", "B", "hash"),
            ("x.wav", "3"): lc.Trial("test", "A", "A", "hash"),
            ("x.wav", "4"): lc.Trial("test", "B", "B", "hash"),
        }
        answers = dict(zip(items, ("A", "EXPOSED", "?", "OMIT")))
        stream = io.StringIO()
        with contextlib.redirect_stdout(stream):
            lc.report(items, answers)
        line = stream.getvalue()
        self.assertIn("total   4 omitted  1 abstained  1 excluded  1", line)
        self.assertIn("1/3 correct overall, 1 answered", line)


if __name__ == "__main__":
    unittest.main()
