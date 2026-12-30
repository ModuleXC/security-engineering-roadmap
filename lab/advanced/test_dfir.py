import unittest
from dataclasses import replace
from advanced.dfir import manifest, verify, timeline, relation, missing_sources, FIXTURE, EVENTS, REQUIRED


class EvidenceTest(unittest.TestCase):
    def test_copy(self):
        m = manifest("ev-42", FIXTURE)
        self.assertTrue(verify(m, bytes(FIXTURE)))
        self.assertFalse(verify(m, FIXTURE + b"x"))

    def test_missing_id(self):
        with self.assertRaises(ValueError):
            manifest("", FIXTURE)

    def test_utc_correction(self):
        lo, hi = EVENTS[1].interval()
        self.assertEqual(lo.isoformat(), "2026-04-01T10:00:00+00:00")
        self.assertEqual(hi.isoformat(), "2026-04-01T10:00:04+00:00")

    def test_overlap(self):
        self.assertEqual(relation(EVENTS[0], EVENTS[1]), "uncertain")
        self.assertEqual(relation(EVENTS[1], EVENTS[2]), "before")
        self.assertEqual(relation(EVENTS[2], EVENTS[1]), "after")

    def test_naive_time(self):
        with self.assertRaises(ValueError):
            replace(EVENTS[0], timestamp="2026-04-01T10:00:00").interval()

    def test_negative_uncertainty(self):
        with self.assertRaises(ValueError):
            replace(EVENTS[0], uncertainty_seconds=-1).interval()

    def test_deduplicate(self):
        self.assertEqual(timeline(list(reversed(EVENTS)) + [EVENTS[0]]), list(EVENTS))

    def test_conflict(self):
        with self.assertRaises(ValueError):
            timeline([EVENTS[0], replace(EVENTS[0], observation="different")])

    def test_missing_sources(self):
        self.assertEqual(missing_sources(EVENTS, REQUIRED), ["delivery"])
