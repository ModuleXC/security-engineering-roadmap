"""Reference logic for exactly two fictional classroom rules, not rule engines."""
from dataclasses import dataclass
import hashlib


def metadata(data: bytes) -> dict:
    return {"size": len(data), "sha256": hashlib.sha256(data).hexdigest()}


def marker(data: bytes) -> bool:
    return len(data) < 4096 and b"TRAINING_CASE_42" in data and b"REVIEW_FIXTURE" in data


def process_marker(event: dict) -> bool | None:
    """None = wrong/missing source or fields; no conclusion about activity."""
    if event.get("source") != "windows_process_creation":
        return None
    image, command = event.get("Image"), event.get("CommandLine")
    if not isinstance(image, str) or not isinstance(command, str):
        return None
    return image.casefold().endswith(r"\trainingviewer.exe") and "--training-review" in command.casefold()


@dataclass(frozen=True)
class Metrics:
    tp: int
    fp: int
    fn: int
    tn: int
    unknown: int

    @property
    def precision(self):
        return self.tp / (self.tp + self.fp) if self.tp + self.fp else None

    @property
    def recall(self):
        return self.tp / (self.tp + self.fn) if self.tp + self.fn else None


def evaluate(pairs) -> Metrics:
    counts = [0] * 5
    for expected, observed in pairs:
        if type(expected) is not bool or (observed is not None and type(observed) is not bool):
            raise ValueError("labels must be boolean, observation may be unknown")
        i = 4 if observed is None else 0 if expected and observed else 1 if observed else 2 if expected else 3
        counts[i] += 1
    return Metrics(*counts)


REPORT = {
    "case": "fictional-release-42",
    "observations": [
        {"time_utc": "2026-04-01T10:00:00Z", "source": "training_file",
         "fact": "Plain text contained both classroom markers."},
        {"time_utc": "2026-04-01T10:01:00Z", "source": "windows_process_creation",
         "Image": r"C:\Lab\TrainingViewer.exe", "CommandLine": "TrainingViewer.exe --training-review"},
        {"time_utc": "2026-04-01T10:03:00Z", "source": "collector",
         "fact": "File-access telemetry unavailable for the next five minutes."},
    ],
    "unknown": ["Whether a release was distributed", "Activity during the visibility gap"],
    "scope": "Fictional report; no sample was executed.",
}


if __name__ == "__main__":
    import json
    print(json.dumps(REPORT, indent=2))
