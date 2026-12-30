"""Учебная модель. Вход — доверенные серверные записи, а не тело запроса."""
from dataclasses import dataclass


@dataclass(frozen=True)
class Actor:
    uid: str
    team: str
    role: str
    active: bool = True


@dataclass(frozen=True)
class Report:
    owner: str
    team: str
    status: str = "open"


def allowed(actor: Actor | None, action: str, report: Report) -> bool:
    """Читатель видит своё. Модератор видит очередь своей команды."""
    if actor is None or actor.active is not True:
        return False
    if not all(isinstance(s, str) and s.strip()
               for s in (actor.uid, actor.team, report.owner, report.team)):
        return False
    if actor.team != report.team or report.status not in ("open", "closed"):
        return False
    if action == "read":
        return actor.role == "moderator" or (
            actor.role == "author" and actor.uid == report.owner
        )
    if action == "resolve":
        return (actor.role == "moderator" and actor.uid != report.owner
                and report.status == "open")
    return False
