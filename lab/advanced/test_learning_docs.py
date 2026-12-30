"""Validate internal Markdown targets and explicit/ordinary heading anchors."""
from pathlib import Path
from urllib.parse import unquote, urlsplit
import re
import unicodedata
import unittest

ROOT = Path(__file__).resolve().parents[2]


def markdown_body(path):
    text = path.read_text(encoding="utf-8")
    return re.sub(r"(?ms)^\s*\x60\x60\x60.*?^\s*\x60\x60\x60[^\n]*", "", text)


def anchors(path):
    text = markdown_body(path)
    result = set(re.findall(r'<a\s+id="([^"]+)"', text))
    seen = {}
    for match in re.finditer(r"^#{1,6}\s+(.+?)\s*$", text, re.M):
        heading = re.sub(r"\[([^]]+)\]\([^)]*\)", r"\1", match.group(1)).lower()
        slug = "".join(c for c in heading if c in " -_" or unicodedata.category(c)[0] in "LN")
        slug = slug.replace(" ", "-")
        count = seen.get(slug, 0)
        seen[slug] = count + 1
        result.add(slug if count == 0 else f"{slug}-{count}")
    return result


class LearningDocs(unittest.TestCase):
    def test_relative_links_and_anchors(self):
        errors = []
        count = 0
        for path in ROOT.rglob("*.md"):
            if any(part.startswith(".") or part == "local" for part in path.relative_to(ROOT).parts):
                continue
            for href in re.findall(r"\]\(([^)]+)\)", markdown_body(path)):
                url = urlsplit(href)
                if url.scheme or url.netloc:
                    continue
                target = (path.parent / unquote(url.path)).resolve() if url.path else path
                count += 1
                if not target.is_relative_to(ROOT) or not target.exists():
                    errors.append((str(path.relative_to(ROOT)), href, "missing path"))
                elif url.fragment and target.suffix.lower() == ".md" and unquote(url.fragment) not in anchors(target):
                    errors.append((str(path.relative_to(ROOT)), href, "missing anchor"))
        self.assertGreater(count, 100)
        self.assertEqual(errors, [])

    def test_progress_has_48_plus_24_weeks(self):
        progress = (ROOT / "PROGRESS.md").read_text(encoding="utf-8")
        base = re.findall(r"^- \[[ xX]\] (\d{2}) ·", progress, re.M)
        advanced = re.findall(r"^- \[[ xX]\] A(\d{2}) ·", progress, re.M)
        self.assertEqual(base, [f"{n:02d}" for n in range(1, 49)])
        self.assertEqual(advanced, [f"{n:02d}" for n in range(1, 25)])
