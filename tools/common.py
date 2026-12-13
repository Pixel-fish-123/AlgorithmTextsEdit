"""Shared paths and Markdown conventions for the handbook scripts."""

import os
import re
from collections.abc import Iterator
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
INBOX = ROOT / "staging" / "inbox"
PANDOC = ROOT / "tools" / "bin" / "pandoc" / "pandoc.exe"
SOLUTION_REPO = Path(os.environ.get("ACM_ICPC_ROOT", ROOT.parent / "acm-icpc"))
SOLUTIONS = SOLUTION_REPO / "solutions"


def write_text(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8", newline="\n")


def sanitize_filename(name: str) -> str:
    name = re.sub(r'[/\\:*?"<>|]', "-", name)
    return re.sub(r"-{2,}", "-", re.sub(r"\s+", "", name)).strip(" .-")


def split_front_matter(text: str) -> tuple[dict, str]:
    # verify_env must be able to import this module before dependencies exist.
    import yaml

    if text.startswith("---\n"):
        end = text.find("\n---\n", 4)
        if end >= 0:
            return yaml.safe_load(text[4:end]) or {}, text[end + 5 :]
    return {}, text


FENCED = re.compile(
    r"^ {0,3}(`{3,})([^`\n]*)\n(.*?)^ {0,3}\1`*[ \t]*$", re.M | re.S
)


def code_blocks(text: str) -> Iterator[tuple[int, str, str]]:
    """Yield opening line number, language and source, respecting longer fences."""
    for match in FENCED.finditer(text):
        language = match[2].strip().split(maxsplit=1)
        line = text.count("\n", 0, match.start()) + 1
        yield line, language[0] if language else "", match[3].removesuffix("\n")


def count_math(text: str) -> tuple[int, int]:
    body = FENCED.sub("", text)
    body, display = re.subn(r"(?<!\\)\$\$(.+?)(?<!\\)\$\$", "", body, flags=re.S)
    inline = re.findall(r"(?<!\\)\$(.+?)(?<!\\)\$", body, flags=re.S)
    return display, len(inline)
