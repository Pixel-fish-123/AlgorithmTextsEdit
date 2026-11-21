"""Verify the P1 Word -> Markdown conversion.

Usage:
    .venv\\Scripts\\python.exe tools\\verify.py \
        --source sources/docx/算法手册1.docx \
        --docs docs \
        --report reports/convert-audit.md
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

import docx
import yaml
from docx.oxml.ns import qn

ROOT = Path(__file__).resolve().parent.parent


def write_text(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)


def split_front_matter(text: str) -> tuple[dict, str]:
    if not text.startswith("---\n"):
        return {}, text
    end = text.find("\n---\n", 4)
    if end < 0:
        return {}, text
    meta = yaml.safe_load(text[4:end]) or {}
    return meta, text[end + 5 :]


def load_source(path: Path) -> list[dict]:
    doc = docx.Document(str(path))
    sections: list[dict] = []
    part = 0
    current: dict | None = None
    index = 0
    for p in doc.paragraphs:
        if p.style.name == "Heading 1":
            m = re.match(r"Part\s+(\d+)", p.text.strip())
            if m:
                part = int(m.group(1))
                current = None
            continue
        if p.style.name == "Heading 2":
            index += 1
            current = {
                "part": part,
                "number": f"{part}.{len([s for s in sections if s['part'] == part]) + 1}",
                "title": p.text.strip(),
                "paragraphs": [],
                "headings": [],
                "code_groups": [],
                "math": 0,
                "callouts": 0,
            }
            sections.append(current)
            continue
        if current is None:
            continue

        math = len(p._p.findall(".//" + qn("m:oMath")))
        current["math"] += math

        if p.style.name == "CodeBlock":
            if not current["code_groups"] or current["code_groups"][-1].get("closed"):
                current["code_groups"].append({"lines": [], "closed": False})
            current["code_groups"][-1]["lines"].append(p.text)
            continue

        if current["code_groups"] and not current["code_groups"][-1]["closed"]:
            current["code_groups"][-1]["closed"] = True

        if p.style.name in ("Heading 3", "Heading 4"):
            current["headings"].append(p.text.strip())
        else:
            if p.style.name == "Callout":
                current["callouts"] += 1
            current["paragraphs"].append({"style": p.style.name, "text": p.text})
    return sections


def load_docs(docs: Path) -> dict[str, dict]:
    result: dict[str, dict] = {}
    for path in sorted(docs.glob("part*/*.md")):
        text = path.read_text(encoding="utf-8")
        meta, body = split_front_matter(text)
        number = str(meta.get("section", ""))
        if not number:
            continue
        result[number] = {
            "path": path,
            "meta": meta,
            "body": body,
            "math": count_math(body),
            "callouts": body.count("> [!WARNING]"),
            "headings": re.findall(r"^#{2,3}\s+(.+)$", body, flags=re.M),
            "code": extract_code(body),
        }
    return result


def extract_code(text: str) -> list[list[str]]:
    blocks: list[list[str]] = []
    current: list[str] | None = None
    fence = ""
    for line in text.split("\n"):
        if current is None:
            m = re.match(r"^(`{3,})", line)
            if m:
                current = []
                fence = m.group(1)
        elif line.startswith(fence):
            blocks.append(current)
            current = None
        else:
            current.append(line)
    return blocks


def strip_markdown(text: str) -> str:
    lines = text.split("\n")
    out: list[str] = []
    in_fence = False
    fence = ""
    for line in lines:
        if not in_fence:
            m = re.match(r"^(`{3,})", line)
            if m:
                in_fence = True
                fence = m.group(1)
                continue
            if line.startswith("> [!WARNING]"):
                continue
            line = re.sub(r"^>\s?", "", line)
            line = re.sub(r"^#{1,6}\s+", "", line)
            line = re.sub(r"^\s*(?:[-*+]|\d+\.)\s+", "", line)
            out.append(line)
        elif line.startswith(fence):
            in_fence = False
    body = "\n".join(out)
    body = re.sub(r"(?<!\\)\$\$(.+?)(?<!\\)\$\$", " ", body, flags=re.S)
    body = re.sub(r"(?<!\\)\$(.+?)(?<!\\)\$", " ", body, flags=re.S)
    return body


def normalize(text: str) -> str:
    return re.sub(r"\s+", "", text)


def normalize_source(text: str) -> str:
    text = re.sub(r"^\s*(?:[-*+]|\d+\.)\s+", "", text)
    return normalize(text)


def count_math(text: str) -> int:
    lines = text.split("\n")
    out: list[str] = []
    in_fence = False
    fence = ""
    for line in lines:
        if not in_fence:
            m = re.match(r"^(`{3,})", line)
            if m:
                in_fence = True
                fence = m.group(1)
                continue
            out.append(line)
        elif line.startswith(fence):
            in_fence = False
    body = "\n".join(out)
    display = re.findall(r"(?<!\\)\$\$(.+?)(?<!\\)\$\$", body, flags=re.S)
    body = re.sub(r"(?<!\\)\$\$(.+?)(?<!\\)\$\$", "", body, flags=re.S)
    inline = re.findall(r"(?<!\\)\$(.+?)(?<!\\)\$", body, flags=re.S)
    return len(display) + len(inline)


def trim_blank(lines: list[str]) -> list[str]:
    lines = list(lines)
    while lines and not lines[0].strip():
        lines.pop(0)
    while lines and not lines[-1].strip():
        lines.pop()
    return lines


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, default=ROOT / "sources/docx/算法手册1.docx")
    parser.add_argument("--docs", type=Path, default=ROOT / "docs")
    parser.add_argument("--report", type=Path, default=ROOT / "reports/convert-audit.md")
    parser.add_argument(
        "--formula-report",
        type=Path,
        default=ROOT / "reports/formula-audit.md",
    )
    args = parser.parse_args()

    source_sections = load_source(args.source.resolve())
    docs = load_docs(args.docs.resolve())

    issues: list[str] = []
    if len(source_sections) != 41:
        issues.append(f"源文档小节数为 {len(source_sections)}，预期 41。")
    if len(docs) != 41:
        issues.append(f"docs 小节文件数为 {len(docs)}，预期 41。")

    for sec in source_sections:
        number = sec["number"]
        doc = docs.get(number)
        if doc is None:
            issues.append(f"{number} {sec['title']}：docs 中缺少对应文件。")
            continue

        if sec["title"] != doc["meta"].get("title"):
            issues.append(
                f"{number}：标题不一致，源「{sec['title']}」/ docs「{doc['meta'].get('title')}」。"
            )

        # Code blocks: compare non-blank lines exactly.
        src_blocks = [trim_blank(g["lines"]) for g in sec["code_groups"]]
        doc_blocks = [trim_blank(b) for b in doc["code"]]
        if len(src_blocks) != len(doc_blocks):
            issues.append(
                f"{number}：代码块数量不一致，源 {len(src_blocks)} / docs {len(doc_blocks)}。"
            )
        for i, (a, b) in enumerate(zip(src_blocks, doc_blocks), 1):
            a_nonblank = [line for line in a if line.strip()]
            b_nonblank = [line for line in b if line.strip()]
            if a_nonblank != b_nonblank:
                issues.append(f"{number}：第 {i} 个代码块正文不一致。")

        # Math and callouts.
        if sec["math"] != doc["math"]:
            issues.append(
                f"{number}：公式数量不一致，源 {sec['math']} / docs {doc['math']}。"
            )
        if sec["callouts"] != doc["callouts"]:
            issues.append(
                f"{number}：Callout 数量不一致，源 {sec['callouts']} / docs {doc['callouts']}。"
            )

        # Headings H3/H4 -> H2/H3.
        if sec["headings"] != doc["headings"]:
            issues.append(
                f"{number}：子标题序列不一致，源 {sec['headings']} / docs {doc['headings']}。"
            )

        # Prose coverage.
        docs_key = normalize(strip_markdown(doc["body"]))
        for para in sec["paragraphs"]:
            text = para["text"].strip()
            if not text:
                continue
            key = normalize_source(text)
            if key and key not in docs_key:
                issues.append(
                    f"{number}：正文段落未在 docs 中找到：{text[:80]!r}"
                )

    # Index links.
    index = args.docs / "index.md"
    if index.exists():
        text = index.read_text(encoding="utf-8")
        for link in re.findall(r"\]\(([^)]+)\)", text):
            if link.startswith(("http://", "https://", "#")):
                continue
            if not (args.docs / link).exists():
                issues.append(f"index.md 链接不存在：{link}")
    else:
        issues.append("缺少 docs/index.md。")

    total_math = sum(s["math"] for s in source_sections)
    total_code_lines = sum(
        len(g["lines"]) for s in source_sections for g in s["code_groups"]
    )
    total_nonblank = sum(
        1
        for s in source_sections
        for g in s["code_groups"]
        for line in g["lines"]
        if line.strip()
    )
    total_callouts = sum(s["callouts"] for s in source_sections)

    report = [
        "# P1 转换审计",
        "",
        f"- 源文件：`{args.source}`",
        f"- docs：`{args.docs}`",
        f"- 小节：{len(source_sections)}（docs {len(docs)}）",
        f"- 公式：{total_math}",
        f"- Callout：{total_callouts}",
        f"- 源代码行：{total_code_lines}（非空 {total_nonblank}）",
        f"- 问题：{len(issues)}",
        "",
    ]
    if issues:
        report.append("## 问题")
        report.append("")
        report.extend(f"- {issue}" for issue in issues)
    else:
        report.append("## 结果")
        report.append("")
        report.append("所有检查通过：小节、标题、正文、代码、公式、Callout、索引链接均一致。")
    write_text(args.report, "\n".join(report).rstrip() + "\n")

    formula_lines = [
        "# 公式逐节核对",
        "",
        "| 小节 | 源 OMML | docs 公式 | 结果 |",
        "|---|---:|---:|---|",
    ]
    for sec in source_sections:
        doc = docs.get(sec["number"])
        doc_math = doc["math"] if doc else 0
        status = "OK" if sec["math"] == doc_math else "DIFF"
        formula_lines.append(
            f"| {sec['number']} {sec['title']} | {sec['math']} | {doc_math} | {status} |"
        )
    formula_lines.extend(
        [
            f"| **合计** | **{total_math}** | **{sum(d['math'] for d in docs.values())}** | **{'OK' if total_math == sum(d['math'] for d in docs.values()) else 'DIFF'}** |",
            "",
        ]
    )
    write_text(args.formula_report, "\n".join(formula_lines))
    print(f"formula report: {args.formula_report}")

    print(f"sections: {len(source_sections)} / docs {len(docs)}")
    print(f"math: {total_math}")
    print(f"callouts: {total_callouts}")
    print(f"code lines: {total_code_lines} (nonblank {total_nonblank})")
    print(f"issues: {len(issues)}")
    for issue in issues[:20]:
        print(" -", issue)
    print(f"report: {args.report}")
    return 1 if issues else 0


if __name__ == "__main__":
    sys.exit(main())
