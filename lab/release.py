"""Проверка описания учебной партии без загрузки модели или файлов."""
from dataclasses import dataclass


@dataclass(frozen=True)
class Shard:
    source: str
    split: str
    document_ids: tuple[str, ...]
    reviewed: bool


def reasons(batch: list[Shard], approved: frozenset[str]) -> list[str]:
    """Пустой список означает, что только эти проверки пройдены."""
    errors = set()
    documents = {"train": set(), "validation": set()}
    for shard in batch:
        if shard.source not in approved:
            errors.add("source")
        if shard.reviewed is not True:
            errors.add("review")
        if shard.split not in documents:
            errors.add("split")
            continue
        if not shard.document_ids:
            errors.add("empty")
        for key in shard.document_ids:
            if not isinstance(key, str) or not key.strip() or key.strip() != key:
                errors.add("id")
            elif key in documents[shard.split]:
                errors.add("duplicate")
            else:
                documents[shard.split].add(key)
    if any(not ids for ids in documents.values()):
        errors.add("incomplete")
    if documents["train"] & documents["validation"]:
        errors.add("overlap")
    return sorted(errors)
