"""Illustrative evidence and bounded timeline; all built-in data is fictional."""
from dataclasses import dataclass, asdict
from datetime import datetime, timedelta, timezone
import hashlib
import json


@dataclass(frozen=True)
class Evidence:
    evidence_id: str
    size: int
    sha256: str


def manifest(evidence_id: str, payload: bytes) -> Evidence:
    if not evidence_id:
        raise ValueError("missing ID")
    return Evidence(evidence_id, len(payload), hashlib.sha256(payload).hexdigest())


def verify(record: Evidence, payload: bytes) -> bool:
    return record == manifest(record.evidence_id, payload)


@dataclass(frozen=True)
class Event:
    event_id: str
    source: str
    timestamp: str
    clock_ahead_seconds: int
    uncertainty_seconds: int
    observation: str

    def interval(self):
        if not self.event_id or not self.source or self.uncertainty_seconds < 0:
            raise ValueError("invalid event")
        t = datetime.fromisoformat(self.timestamp)
        if t.tzinfo is None or t.utcoffset() is None:
            raise ValueError("timezone required")
        corrected = t.astimezone(timezone.utc) - timedelta(seconds=self.clock_ahead_seconds)
        uncertainty = timedelta(seconds=self.uncertainty_seconds)
        return corrected - uncertainty, corrected + uncertainty


def timeline(events):
    unique = {}
    for event in events:
        event.interval()
        if event.event_id in unique and unique[event.event_id] != event:
            raise ValueError("conflicting event ID")
        unique[event.event_id] = event
    return sorted(unique.values(), key=lambda e: (e.interval()[0], e.event_id))


def relation(a: Event, b: Event) -> str:
    a0, a1 = a.interval()
    b0, b1 = b.interval()
    if a1 < b0:
        return "before"
    if b1 < a0:
        return "after"
    return "uncertain"


def missing_sources(events, required):
    return sorted(set(required) - {e.source for e in events})


FIXTURE = b"FICTIONAL CASE 42\nExpected release digest differs from copied manifest.\n"
EVENTS = (
    Event("build-1", "build", "2026-04-01T10:00:00+00:00", 0, 1, "Own synthetic release produced"),
    Event("review-1", "review", "2026-04-01T12:00:04+02:00", 2, 2, "Digest mismatch reported"),
    Event("collector-1", "collector", "2026-04-01T10:00:07Z", 0, 1, "Delivery log unavailable"),
)
PROCESSES = (
    {"pid": 100, "parent": None, "name": "TrainingLauncher"},
    {"pid": 101, "parent": 100, "name": "TrainingViewer"},
)
REQUIRED = ("build", "review", "collector", "delivery")


if __name__ == "__main__":
    original = manifest("ev-42", FIXTURE)
    print(json.dumps({
        "evidence": asdict(original),
        "changed_copy_matches": verify(original, FIXTURE + b"x"),
        "timeline": [{"event": asdict(e), "utc_interval": [t.isoformat() for t in e.interval()]}
                     for e in timeline(EVENTS + (EVENTS[0],))],
        "relations": [relation(EVENTS[0], EVENTS[1]), relation(EVENTS[1], EVENTS[2])],
        "missing_sources": missing_sources(EVENTS, REQUIRED),
        "fictional_processes": PROCESSES,
    }, indent=2))
