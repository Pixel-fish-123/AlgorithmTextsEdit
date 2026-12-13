"""Check the handbook index, totals and section map. Use --write to refresh them."""

import argparse
from pathlib import Path

import yaml

from common import DOCS, ROOT, split_front_matter, write_text

SECTIONS_PATH = ROOT / "assets" / "sections.yml"
META_PATH = DOCS / "_meta.yml"


def build_catalog() -> dict[Path, str]:
    meta = yaml.safe_load(META_PATH.read_text(encoding="utf-8"))
    lines = [
        f"# {meta['title']}", "",
        f"> 由 `{meta['source']}` 初转，后续以本目录的正式 Markdown 为准。",
        "", "## 前置", "",
    ]
    for path in sorted(DOCS.glob("[0-9][0-9]-*.md")):
        title = path.read_text(encoding="utf-8").splitlines()[0].removeprefix("# ")
        lines.append(f"- [{title}]({path.name})")

    orders = [p for p in DOCS.glob("part*") if p.is_dir()]
    sections = []
    for part, folder in enumerate(sorted(orders, key=lambda p: int(p.name[4:].split("-")[0])), 1):
        order = yaml.safe_load((folder / "_order.yml").read_text(encoding="utf-8"))
        if order["part"] != part:
            raise ValueError(f"{folder.name}: expected part {part}")
        lines.extend(["", f"## {order['title']}", ""])
        files = {p.name for p in folder.glob("*.md")}
        if guide := order.get("guide"):
            files.remove(guide)
            lines.append(f"- [{Path(guide).stem}]({folder.name}/{guide})")
        for ordinal, sec in enumerate(order["sections"], 1):
            path = folder / sec["file"]
            files.remove(path.name)
            header, body = split_front_matter(path.read_text(encoding="utf-8"))
            number = f"{part}.{ordinal}"
            title = sec["title"]
            expected = dict(part=part, section=number, file=path.name, title=title)
            if sec["number"] != number or any(header.get(k) != v for k, v in expected.items()):
                raise ValueError(f"{path}: front matter or order mismatch, expected {expected}")
            if body.strip().splitlines()[0] != f"# {number} {title}":
                raise ValueError(f"{path}: heading mismatch")
            lines.append(f"- [{number} {title}]({path.relative_to(DOCS).as_posix()})")
            sections.append(dict(part=part, part_title=order["title"], number=number,
                                 title=title, path=path.relative_to(ROOT).as_posix()))
        if files:
            raise ValueError(f"{folder.name}: unlisted files {sorted(files)}")
    if not sections:
        raise ValueError("No handbook sections found")
    meta.update(parts=len(orders), sections=len(sections))
    return {
        DOCS / "index.md": "\n".join(lines) + "\n",
        META_PATH: yaml.safe_dump(meta, allow_unicode=True, sort_keys=False),
        SECTIONS_PATH: yaml.safe_dump({"sections": sections}, allow_unicode=True, sort_keys=False),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    stale = []
    for path, content in build_catalog().items():
        if not path.exists() or path.read_text(encoding="utf-8") != content:
            stale.append(path.relative_to(ROOT).as_posix())
            if args.write:
                write_text(path, content)
    print("Updated:" if args.write else "Out of date:", ", ".join(stale) or "none")
    return int(bool(stale) and not args.write)


if __name__ == "__main__":
    raise SystemExit(main())
