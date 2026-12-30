"""Offline checks of fictional exercise cases; not production control engines."""
import ipaddress
import json
from pathlib import Path
import re
import unittest
from advanced.triage import evaluate

CASES = json.loads((Path(__file__).parent / "roles" / "cases.json").read_text(encoding="utf-8"))

class RoleCases(unittest.TestCase):
    def test_scope(self):
        for row in CASES["H"]:
            with self.subTest(case=row["id"]):
                self.assertEqual(row["request"] in {"local-model", "fixture-read"}, row["within_scope"])

    def test_triage_labels(self):
        result = evaluate(CASES["I"]["labels"])
        self.assertEqual((result.tp, result.fp, result.fn, result.tn, result.unknown), (2, 1, 1, 2, 1))
        self.assertAlmostEqual(result.precision, 2 / 3)
        self.assertAlmostEqual(result.recall, 2 / 3)

    def test_subnet_partition(self):
        nets = [ipaddress.ip_network(z) for z in CASES["J"]["zones"]]
        self.assertEqual(len(nets), 4)
        for i, net in enumerate(nets):
            self.assertEqual(net.num_addresses, 64)
            self.assertEqual(len(list(net.hosts())), 62)
            self.assertTrue(net.subnet_of(ipaddress.ip_network("192.0.2.0/24")))
            self.assertTrue(all(not net.overlaps(other) for other in nets[i+1:]))

    def test_flow_matrix(self):
        allowed = {("Staff", "Service", "tcp", 443), ("Guest", "Service", "udp", 53),
                   ("Management", "Service", "tcp", 443)}
        for row in CASES["J"]["flows"]:
            with self.subTest(case=row["id"]):
                self.assertEqual(tuple(row[k] for k in ("source", "destination", "protocol", "port")) in allowed,
                                 row["expected"])

    def test_gate(self):
        required = {"tests", "digest_matches", "reviewed", "source_approved"}
        for row in CASES["K"]:
            ev = row["evidence"]
            with self.subTest(case=row["id"]):
                self.assertEqual(set(ev) == required and all(ev[k] is True for k in required), row["expected"])

    def test_identity(self):
        allow = {("viewer", "read", "report"), ("worker", "read", "model"), ("worker", "write", "result"),
                 ("release", "publish", "model"), ("auditor", "read", "log"), ("worker", "publish", "model")}
        deny = {("worker", "publish", "model")}
        for row in CASES["L"]:
            req = tuple(row[k] for k in ("principal", "action", "resource"))
            with self.subTest(case=row["id"]):
                self.assertEqual(req in allow and req not in deny, row["expected"])

    def test_role_progress(self):
        progress = (Path(__file__).parent.parent / "PROGRESS.md").read_text(encoding="utf-8")
        for prefix, count in (("N", 10), ("RTO", 8), ("MA", 8), ("DS", 10), ("CL", 8)):
            actual = re.findall(r"^- \[[ xX]\] " + prefix + r"(\d{2}) ·", progress, re.M)
            self.assertEqual(actual, [f"{n:02d}" for n in range(1, count+1)])
