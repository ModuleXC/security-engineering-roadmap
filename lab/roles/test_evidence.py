"""Regression checks for the extra evidence tasks in I and L."""
import json
import os
import unittest

from . import observe_viewer, s3_review


class StorageReview(unittest.TestCase):
    def setUp(self):
        data = json.loads(s3_review.CASES.read_text(encoding="utf-8"),
                          object_pairs_hook=s3_review.unique_keys)
        self.template = data["template"]
        self.shots = data["snapshots"]
        self.after = self.shots["after"]
        self.settings = self.after["blockResponse"]["PublicAccessBlockConfiguration"]

    def test_three_snapshots(self):
        for name, expected in (("before", "FAIL"), ("partial", "UNKNOWN"), ("after", "PASS")):
            status, notes = s3_review.review(self.template, self.shots[name])
            with self.subTest(name=name):
                self.assertEqual(status, expected)
                self.assertEqual(bool(notes), status != "PASS")

    def test_each_disabled_flag_is_drift(self):
        for name in ("BlockPublicAcls", "IgnorePublicAcls", "BlockPublicPolicy",
                     "RestrictPublicBuckets"):
            with self.subTest(name=name):
                self.settings[name] = False
                status, notes = s3_review.review(self.template, self.after)
                self.assertEqual(status, "FAIL")
                self.assertIn(f"drift: {name}", notes)
                self.settings[name] = True

    def test_matching_weak_config_is_still_rejected(self):
        props = self.template["Resources"]["ModelStore"]["Properties"]
        props["PublicAccessBlockConfiguration"]["IgnorePublicAcls"] = False
        self.settings["IgnorePublicAcls"] = False
        status, notes = s3_review.review(self.template, self.after)
        self.assertEqual(status, "FAIL")
        self.assertFalse(any(reason.startswith("drift:") for reason in notes))

    def test_missing_and_non_boolean_flags_are_unknown(self):
        del self.settings["BlockPublicAcls"]
        self.assertEqual(s3_review.review(self.template, self.after)[0], "UNKNOWN")
        for invalid in (None, "true", 1, [], {}):
            with self.subTest(invalid=invalid):
                self.settings["BlockPublicAcls"] = invalid
                self.assertEqual(s3_review.review(self.template, self.after)[0], "UNKNOWN")

    def test_public_policy_and_wrong_type(self):
        for value, expected in ((True, "FAIL"), (0, "UNKNOWN"), ("false", "UNKNOWN")):
            with self.subTest(value=value):
                self.after["policyResponse"]["PolicyStatus"]["IsPublic"] = value
                self.assertEqual(s3_review.review(self.template, self.after)[0], expected)

    def test_confirmed_failure_preserves_evidence_gap(self):
        del self.after["policyResponse"]
        self.settings["RestrictPublicBuckets"] = False
        status, notes = s3_review.review(self.template, self.after)
        self.assertEqual(status, "FAIL")
        self.assertTrue(any("IsPublic" in reason for reason in notes))

    def test_wrong_or_unreadable_source(self):
        self.assertEqual(s3_review.review(None, self.after)[0], "UNKNOWN")
        self.assertEqual(s3_review.review(self.template, [self.after])[0], "UNKNOWN")
        self.after["logicalId"] = "OtherStore"
        self.assertEqual(s3_review.review(self.template, self.after)[0], "UNKNOWN")

    def test_duplicate_key(self):
        with self.assertRaises(ValueError):
            json.loads('{"IsPublic": true, "IsPublic": false}',
                       object_pairs_hook=s3_review.unique_keys)


class ViewerObservation(unittest.TestCase):
    @unittest.skipUnless(os.environ.get("ROADMAP_CHECK_CPP") == "1",
                         "opt in with ROADMAP_CHECK_CPP=1 from a C++ development shell")
    def test_fresh_build_and_four_runs(self):
        report = observe_viewer.measure()
        self.assertRegex(report["sha256"], r"^[0-9a-f]{64}$")
        self.assertTrue(report["same_binary_after_runs"])
        rows = report["observations"]
        self.assertTrue(all(row["same_input_after_run"] for row in rows))
        self.assertEqual([(r["case"], r["input_bytes"], r["exit"], r["stdout"]) for r in rows], [
            ("A", 32, 0, "TrainingViewer TRAINING_CASE_42"),
            ("B", 32, 0, "bytes_read=32"),
            ("C", None, 2, "open_failed"),
            ("D", 5, 0, "bytes_read=5"),
        ])
        self.assertEqual(len({r["mode"] for r in rows[1:]}), 1)
