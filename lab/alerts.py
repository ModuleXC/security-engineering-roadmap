"""Пакетный пересчёт на синтетических событиях. Время — целые секунды."""
from collections import defaultdict, deque
from dataclasses import dataclass


@dataclass(frozen=True)
class Event:
    eid: str
    second: int
    team: str
    actor: str
    result: str


def alerts(events: list[Event], threshold: int = 3, window: int = 60):
    """Один сигнал при переходе через порог за интервал (t - window, t]."""
    if type(threshold) is not int or threshold < 1 or type(window) is not int or window < 1:
        raise ValueError("invalid rule")
    unique = {}
    for event in events:
        if not all(isinstance(s, str) and s.strip()
                   for s in (event.eid, event.team, event.actor)):
            raise ValueError("missing key")
        if type(event.second) is not int or event.second < 0:
            raise ValueError("invalid event time")
        if event.result not in ("allow", "deny"):
            raise ValueError("unknown decision")
        if unique.setdefault(event.eid, event) != event:
            raise ValueError("conflicting event id")
    queues = defaultdict(deque)
    output = []
    for e in sorted(unique.values(), key=lambda x: (x.second, x.eid)):
        if e.result != "deny":
            continue
        q = queues[(e.team, e.actor)]
        while q and q[0] <= e.second - window:
            q.popleft()
        q.append(e.second)
        if len(q) == threshold:
            output.append((e.team, e.actor, e.second))
    return output
