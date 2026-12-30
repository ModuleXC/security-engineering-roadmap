import unittest
from advanced.triage import metadata, marker, process_marker, evaluate, REPORT


class Triage(unittest.TestCase):
    def test_identity(self):
        self.assertEqual(metadata(b"a")["size"], 1)
        self.assertNotEqual(metadata(b"a")["sha256"], metadata(b"b")["sha256"])
        self.assertEqual(metadata(b"a"), metadata(b"a"))

    def test_marker_positive(self):
        self.assertTrue(marker(b"TRAINING_CASE_42 REVIEW_FIXTURE"))

    def test_marker_negative(self):
        self.assertFalse(marker(b"TRAINING_CASE_42"))
        self.assertFalse(marker(b"REVIEW_FIXTURE"))
        self.assertFalse(marker(b"training_case_42 REVIEW_FIXTURE"))

    def test_marker_size_boundary(self):
        value = b"TRAINING_CASE_42 REVIEW_FIXTURE"
        self.assertTrue(marker(value.ljust(4095, b" ")))
        self.assertFalse(marker(value.ljust(4096, b" ")))

    def test_process_positive(self):
        self.assertTrue(process_marker(REPORT["observations"][1]))

    def test_process_negative(self):
        event = dict(REPORT["observations"][1], CommandLine="TrainingViewer.exe")
        self.assertFalse(process_marker(event))

    def test_process_wrong_source(self):
        self.assertIsNone(process_marker(dict(REPORT["observations"][1], source="other")))

    def test_process_missing_field(self):
        self.assertIsNone(process_marker({"source": "windows_process_creation", "Image": "abc"}))

    def test_metrics(self):
        result = evaluate([(True, True), (False, True), (True, False), (False, False), (True, None)])
        self.assertEqual((result.tp, result.fp, result.fn, result.tn, result.unknown), (1, 1, 1, 1, 1))
        self.assertEqual((result.precision, result.recall), (0.5, 0.5))

    def test_undefined(self):
        result = evaluate([(False, False)])
        self.assertIsNone(result.precision)
        self.assertIsNone(result.recall)

    def test_invalid_label(self):
        with self.assertRaises(ValueError):
            evaluate([(1, True)])
