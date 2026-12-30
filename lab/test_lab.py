"""Run from the project root with python -m unittest discover -s lab -v."""
import unittest
from dataclasses import replace
from alerts import Event, alerts
from policy import Actor, Report, allowed
from release import Shard, reasons


class Access(unittest.TestCase):
    def setUp(self):
        self.a = Actor("u1", "blue", "author")
        self.m = Actor("u2", "blue", "moderator")
        self.r = Report("u1", "blue")

    def test_read_own(self):
        self.assertTrue(allowed(self.a, "read", self.r))
        self.assertFalse(allowed(replace(self.a, uid="u3"), "read", self.r))

    def test_role(self):
        self.assertFalse(allowed(self.a, "resolve", self.r))
        self.assertTrue(allowed(self.m, "resolve", self.r))
        self.assertTrue(allowed(self.m, "read", self.r))

    def test_separate_teams(self):
        for subject in (self.a, self.m):
            for action in ("read", "resolve"):
                self.assertFalse(allowed(replace(subject, team="red"), action, self.r))

    def test_no_self_review(self):
        self.assertFalse(allowed(self.m, "resolve", replace(self.r, owner="u2")))

    def test_revoked(self):
        self.assertFalse(allowed(replace(self.m, active=False), "resolve", self.r))
        self.assertFalse(allowed(None, "read", self.r))

    def test_closed(self):
        closed = replace(self.r, status="closed")
        self.assertTrue(allowed(self.a, "read", closed))
        self.assertFalse(allowed(self.m, "resolve", closed))

    def test_unknown_is_denied(self):
        self.assertFalse(allowed(self.m, "publish", self.r))
        self.assertFalse(allowed(replace(self.a, role="unknown"), "read", self.r))
        self.assertFalse(allowed(self.m, "read", replace(self.r, status="unknown")))

    def test_missing_identity(self):
        self.assertFalse(allowed(replace(self.m, uid=" "), "read", self.r))


class Signals(unittest.TestCase):
    def setUp(self):
        self.events = [Event(str(t), t, "blue", "u1", "deny") for t in (0, 20, 59)]
        self.expected = [("blue", "u1", 59)]

    def test_threshold_and_order(self):
        self.assertEqual(alerts(self.events[::-1]), self.expected)
        self.assertEqual(alerts(self.events[:2]), [])

    def test_left_boundary(self):
        self.assertEqual(alerts(self.events[:2] + [Event("3", 60, "blue", "u1", "deny")]), [])

    def test_deduplicate(self):
        self.assertEqual(alerts(self.events[:2] * 3), [])

    def test_conflict(self):
        with self.assertRaises(ValueError):
            alerts(self.events + [replace(self.events[0], result="allow")])

    def test_isolation(self):
        for patch in (dict(team="red"), dict(actor="other"), dict(result="allow")):
            self.assertEqual(alerts(self.events[:2] + [replace(self.events[2], **patch)]), [])

    def test_rearm(self):
        later = [replace(e, eid="b"+e.eid, second=e.second+121) for e in self.events]
        extra = Event("x", 59, "blue", "u1", "deny")
        self.assertEqual(alerts(self.events + [extra] + later), self.expected + [("blue", "u1", 180)])

    def test_input_validation(self):
        with self.assertRaises(ValueError):
            alerts(self.events, window=0)
        with self.assertRaises(ValueError):
            alerts([replace(self.events[0], actor="")])


class Dataset(unittest.TestCase):
    def setUp(self):
        self.approved = frozenset({"local"})
        self.t = Shard("local", "train", ("a", "b"), True)
        self.v = Shard("local", "validation", ("c",), True)

    def test_pass(self):
        self.assertEqual(reasons([self.t, self.v], self.approved), [])

    def test_overlap(self):
        self.assertEqual(reasons([self.t, replace(self.v, document_ids=("b",))], self.approved), ["overlap"])

    def test_approval_and_review(self):
        invalid = replace(self.t, source="new", reviewed=False)
        self.assertEqual(reasons([invalid, self.v], self.approved), ["review", "source"])

    def test_missing_split(self):
        self.assertEqual(reasons([], self.approved), ["incomplete"])
        self.assertEqual(reasons([self.t], self.approved), ["incomplete"])

    def test_unknown_split(self):
        self.assertEqual(reasons([self.t, replace(self.v, split="dev")], self.approved), ["incomplete", "split"])

    def test_repeat_and_empty_id(self):
        invalid = replace(self.v, document_ids=("c", "c", " "))
        self.assertEqual(reasons([self.t, invalid], self.approved), ["duplicate", "id"])


if __name__ == "__main__":
    unittest.main()
