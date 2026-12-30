"""Автономная модель доставки событий. Только вымышленные данные и временные файлы."""
from dataclasses import asdict, dataclass
import json
from pathlib import Path
from tempfile import TemporaryDirectory


@dataclass(frozen=True)
class Event:
    seq: int
    action: str
    actor_ref: str
    request_ref: str


SAMPLE = (
    Event(1, "login_ok", "u7", "r1"),
    Event(2, "export_requested", "u7", "r2"),
    Event(3, "export_denied", "u7", "r2"),
)


class Collector:
    """Один учебный отправитель, упорядоченная доставка, часы получателя в секундах."""

    def __init__(self, folder: Path):
        self.folder = folder
        self.folder.mkdir()
        self.last_seq = 0
        self.last_seen = None

    def receive(self, event: Event, now: int) -> str:
        if type(now) is not int or now < 0 or (self.last_seen is not None and now < self.last_seen):
            raise ValueError("invalid collector time")
        if type(event.seq) is not int or not 1 <= event.seq <= 999999:
            raise ValueError("invalid sequence")
        if (event.action not in {"login_ok", "export_requested", "export_denied", "heartbeat"}
                or event.actor_ref not in {"u7", "system"}
                or event.request_ref not in {"r1", "r2", "health"}):
            raise ValueError("synthetic events only")
        entry = asdict(event)
        path = self.folder / f"{event.seq:06d}.json"
        if event.seq > self.last_seq + 1:
            return "gap"
        if event.seq <= self.last_seq:
            # Отсутствие ранее принятого объекта — сбой. Повтор его не восстанавливает.
            original = json.loads(path.read_text(encoding="utf-8"))
            return "duplicate" if original["event"] == entry else "conflict"
        # 'x' создаёт новый файл и не заменяет существующий.
        with path.open("x", encoding="utf-8") as f:
            json.dump({"received_s": now, "event": entry}, f)
        self.last_seen = now
        self.last_seq = event.seq
        return "accepted"

    def silent(self, now: int) -> bool:
        """Учебное правило. Через 30 секунд без свежих событий поднимается тревога."""
        if type(now) is not int or now < 0 or (self.last_seen is not None and now < self.last_seen):
            raise ValueError("invalid collector time")
        return self.last_seen is None or now - self.last_seen >= 30


def export_allowed(*, authorized: bool, audit_ack: bool, alarm: bool) -> bool:
    """Модель допуска к одной ценной выгрузке на независимом шлюзе."""
    return authorized is True and audit_ack is True and alarm is False


def demo():
    with TemporaryDirectory(prefix="study-logs-") as tmp:
        root = Path(tmp)
        source = root / "simulated-source.json"
        source.write_text(json.dumps([asdict(e) for e in SAMPLE]), encoding="utf-8")
        collector = Collector(root / "simulated-collector")
        for t, entry in enumerate(json.loads(source.read_text(encoding="utf-8"))):
            status = collector.receive(Event(**entry), t)
            if status != "accepted":
                raise RuntimeError(status)
        # Исчезает только что созданная учебная копия. Системные журналы не открываются.
        source.unlink()
        records = [json.loads(p.read_text(encoding="utf-8"))
                   for p in sorted(collector.folder.glob("*.json"))]
        print("Local copy exists:", source.exists())
        print("Collector:", [r["event"]["action"] for r in records])
        print("Replay:", collector.receive(SAMPLE[0], 15))
        print("Same ID, changed event:", collector.receive(Event(3, "login_ok", "u7", "r1"), 16))
        print("Missing #4:", collector.receive(Event(5, "heartbeat", "system", "health"), 22))
        print("Silent at t=32:", collector.silent(32))
        print("New export allowed:", export_allowed(authorized=True, audit_ack=False,
                                                    alarm=collector.silent(32)))
        return records


if __name__ == "__main__":
    demo()
