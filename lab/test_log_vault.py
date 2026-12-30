"""Проверки модели. Все файлы создаются в отдельных временных каталогах."""
from contextlib import redirect_stdout
from dataclasses import asdict, replace
from io import StringIO
from itertools import product
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from log_vault import Collector, Event, SAMPLE, demo, export_allowed


class LogVault(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory(prefix="vault-test-")
        self.addCleanup(tmp.cleanup)
        self.vault = Collector(Path(tmp.name) / "archive")

    def test_source_loss(self):
        out = StringIO()
        with redirect_stdout(out):
            rows = demo()
        self.assertIn("Local copy exists: False", out.getvalue())
        self.assertEqual([r["event"] for r in rows], [asdict(e) for e in SAMPLE])
        self.assertEqual([r["received_s"] for r in rows], [0, 1, 2])

    def test_duplicate_and_conflict_keep_first_copy(self):
        self.assertEqual(self.vault.receive(SAMPLE[0], 1), "accepted")
        [file] = self.vault.folder.iterdir()
        before = file.read_bytes()
        self.assertEqual(self.vault.receive(SAMPLE[0], 20), "duplicate")
        other = replace(SAMPLE[0], action="export_requested")
        self.assertEqual(self.vault.receive(other, 23), "conflict")
        self.assertEqual(file.read_bytes(), before)
        self.assertTrue(self.vault.silent(31))

    def test_gap_then_ordered_retry(self):
        self.assertEqual(self.vault.receive(SAMPLE[1], 0), "gap")
        self.assertTrue(self.vault.silent(1))
        self.assertEqual(self.vault.receive(SAMPLE[0], 2), "accepted")
        self.assertEqual(self.vault.receive(SAMPLE[1], 3), "accepted")

    def test_heartbeat_boundary(self):
        self.assertTrue(self.vault.silent(0))
        self.vault.receive(SAMPLE[0], 2)
        self.assertFalse(self.vault.silent(31))
        self.assertTrue(self.vault.silent(32))
        event = Event(2, "heartbeat", "system", "health")
        self.assertEqual(self.vault.receive(event, 33), "accepted")
        self.assertFalse(self.vault.silent(34))

    def test_input_and_clock(self):
        for change in (dict(seq=True), dict(seq=0), dict(seq=1.2), dict(action="unknown"),
                       dict(actor_ref="unlisted"), dict(request_ref="unlisted")):
            with self.subTest(change=change), self.assertRaises(ValueError):
                self.vault.receive(replace(SAMPLE[0], **change), 1)
        self.assertEqual(list(self.vault.folder.iterdir()), [])
        self.vault.receive(SAMPLE[0], 4)
        with self.assertRaises(ValueError):
            self.vault.receive(SAMPLE[1], 3)
        with self.assertRaises(ValueError):
            self.vault.silent(3)

    def test_export_policy(self):
        for auth, ack, alarm in product((False, True), repeat=3):
            actual = export_allowed(authorized=auth, audit_ack=ack, alarm=alarm)
            self.assertEqual(actual, (auth, ack, alarm) == (True, True, False))
        self.assertFalse(export_allowed(authorized=True, audit_ack=True, alarm=None))
        self.assertFalse(export_allowed(authorized="yes", audit_ack=True, alarm=False))
