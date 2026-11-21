"""Convert the source handbook docx into chapter Markdown.

The converter uses a hybrid pipeline:

1. python-docx removes the old title/TOC and replaces each consecutive
   ``CodeBlock`` run with a unique placeholder.
2. Each ``Callout`` paragraph gets a marker paragraph before it; the callout
   itself is left intact so pandoc can convert formulas inside it.
3. pandoc converts the temporary docx to Markdown, preserving OMML math as
   LaTeX (``markdown+tex_math_dollars``).
4. The placeholders are replaced with fenced C++ blocks, callout markers are
   turned into blockquotes, and the result is split into one file per section.
"""

from __future__ import annotations

import argparse
import hashlib
import re
import subprocess
import sys
from datetime import date
from pathlib import Path

import docx
import yaml
from docx.oxml.ns import qn

ROOT = Path(__file__).resolve().parent.parent
PANDOC = ROOT / "tools" / "bin" / "pandoc" / "pandoc.exe"
SOURCE = ROOT / "sources" / "docx" / "算法手册1.docx"
WORK_DOCX = ROOT / ".tmp" / "docx2md_work.docx"
RAW_MD = ROOT / ".tmp" / "docx2md_raw.md"


def write_text(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)


def load_yaml(path: Path) -> dict:
    if not path.exists():
        return {}
    return yaml.safe_load(path.read_text(encoding="utf-8")) or {}


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def sanitize_filename(name: str) -> str:
    name = name.replace("/", "-").replace("\\", "-")
    name = re.sub(r'[:*?"<>|]', "-", name)
    name = re.sub(r"\s+", "", name)
    name = re.sub(r"-{2,}", "-", name)
    return name.strip(" .-")


def remove_front_matter(doc: docx.Document) -> None:
    """Drop the old title page and hand-written TOC."""
    paras = list(doc.paragraphs)
    start = None
    for i, p in enumerate(paras):
        if p.style.name == "Heading 1" and p.text.strip() == "前言":
            start = i
            break
    if start is None:
        raise RuntimeError("Cannot find the Heading 1 '前言' in the source docx.")
    for p in paras[:start]:
        p._element.getparent().remove(p._element)


def preprocess(doc: docx.Document) -> tuple[list[dict], list[dict]]:
    """Replace code runs with placeholders and mark callout paragraphs."""
    code_blocks: list[dict] = []
    callouts: list[dict] = []
    paras = list(doc.paragraphs)
    i = 0
    while i < len(paras):
        p = paras[i]

        if p.style.name == "CodeBlock":
            group = [p]
            j = i + 1
            while j < len(paras) and paras[j].style.name == "CodeBlock":
                group.append(paras[j])
                j += 1

            token = f"ALGOCODEBLOCK{len(code_blocks):04d}Z"
            lines: list[str] = []
            for item in group:
                lines.extend(item.text.split("\n"))

            group[0].insert_paragraph_before(token, style=doc.styles["Normal"])
            for item in group:
                item._element.getparent().remove(item._element)

            code_blocks.append({"token": token, "lines": lines})
            i = j
            continue

        if p.style.name == "Callout":
            token = f"ALGOCALLOUT{len(callouts):04d}Z"
            p.insert_paragraph_before(token, style=doc.styles["Normal"])
            callouts.append({"token": token, "text": p.text})
            i += 1
            continue

        i += 1

    # Pandoc normalizes curly quotes and em dashes; protect them so the
    # converted Markdown keeps the source typography exactly.
    for node in doc.element.body.iter(qn("w:t")):
        if node.text:
            node.text = (
                node.text.replace("“", "ALGOQUOTEOPENZ")
                .replace("”", "ALGOQUOTECLOSEZ")
                .replace("—", "ALGOEMDASHZ")
            )

    return code_blocks, callouts


def run_pandoc(src: Path, dst: Path) -> None:
    if not PANDOC.exists():
        raise RuntimeError(f"pandoc not found: {PANDOC}")
    cmd = [
        str(PANDOC),
        str(src),
        "-f",
        "docx",
        "-t",
        "markdown+tex_math_dollars",
        "--wrap=none",
        "-o",
        str(dst),
    ]
    subprocess.run(cmd, check=True, cwd=str(ROOT))


def replace_code_blocks(text: str, code_blocks: list[dict]) -> str:
    for block in code_blocks:
        token = block["token"]
        source_lines = block["lines"]
        # Blank CodeBlock paragraphs at the edges are separators, not code.
        lines = list(source_lines)
        while lines and not lines[0].strip():
            lines.pop(0)
        while lines and not lines[-1].strip():
            lines.pop()
        block["written_lines"] = len(lines)
        block["written_nonblank"] = sum(1 for line in lines if line.strip())
        fence = "````" if any(line.strip().startswith("```") for line in lines) else "```"
        code = "\n".join(lines)
        replacement = f"{fence}cpp\n{code}\n{fence}"
        pattern = re.compile(rf"(?m)^{re.escape(token)}\s*$")
        text, count = pattern.subn(lambda _m: replacement, text)
        block["replaced"] = count
    return text


def restore_inline_markup(text: str) -> str:
    """Undo pandoc's escaping of inline code and prose punctuation.

    Pandoc sees the literal backticks in the docx as Markdown syntax and
    escapes them (``\\`code\\```).  It also escapes list markers and other
    punctuation.  Math is protected first so LaTeX commands keep their
    backslashes.
    """
    text = (
        text.replace("ALGOQUOTEOPENZ", "“")
        .replace("ALGOQUOTECLOSEZ", "”")
        .replace("ALGOEMDASHZ", "—")
    )

    math_tokens: list[str] = []

    def stash(match: re.Match) -> str:
        token = f"ALGOMATH{len(math_tokens):04d}Z"
        math_tokens.append(match.group(0))
        return token

    text = re.sub(r"(?<!\\)\$\$(.+?)(?<!\\)\$\$", stash, text, flags=re.S)
    text = re.sub(r"(?<!\\)\$(.+?)(?<!\\)\$", stash, text, flags=re.S)

    lines = text.split("\n")
    out: list[str] = []
    in_fence = False
    for line in lines:
        if line.startswith("```"):
            in_fence = not in_fence
            out.append(line)
            continue
        if not in_fence:
            # Restore backslash-escaped ASCII punctuation.
            line = re.sub(
                r"\\([\\`\[\]{}()<>*_~^.+!|#\"$%&,;:=?@'/-])",
                r"\1",
                line,
            )
        out.append(line)

    text = "\n".join(out)
    for i, original in enumerate(math_tokens):
        text = text.replace(f"ALGOMATH{i:04d}Z", original)
    return text


def ensure_spacing(text: str) -> str:
    """Keep headings and paragraphs separated from code fences."""
    lines = text.split("\n")
    out: list[str] = []
    in_fence = False
    for line in lines:
        if not in_fence and line.startswith("#") and out and out[-1].strip():
            out.append("")
        out.append(line)
        if line.startswith("```"):
            if in_fence:
                in_fence = False
                out.append("")
            else:
                in_fence = True
    return "\n".join(out)


def tighten_lists(text: str) -> str:
    """Remove blank lines between adjacent list items (tight lists)."""
    lines = text.split("\n")
    out: list[str] = []
    in_fence = False
    item_re = re.compile(r"^\s*(?:[-*+]|\d+\.)\s+")
    for i, line in enumerate(lines):
        if line.startswith("```"):
            in_fence = not in_fence
        if (
            not in_fence
            and not line.strip()
            and out
            and i + 1 < len(lines)
            and item_re.match(out[-1])
            and item_re.match(lines[i + 1])
        ):
            continue
        out.append(line)
    return "\n".join(out)


def normalize_blank_lines(text: str) -> str:
    lines = text.split("\n")
    out: list[str] = []
    in_fence = False
    for line in lines:
        if line.startswith("```"):
            in_fence = not in_fence
        if not in_fence and not line.strip() and out and not out[-1].strip():
            continue
        out.append(line)
    return "\n".join(out).strip() + "\n"


def replace_callouts(text: str, callouts: list[dict]) -> str:
    tokens = {c["token"]: i for i, c in enumerate(callouts)}
    lines = text.split("\n")
    out: list[str] = []
    i = 0
    while i < len(lines):
        stripped = lines[i].strip()
        if stripped in tokens:
            idx = tokens[stripped]
            i += 1
            while i < len(lines) and not lines[i].strip():
                i += 1
            content: list[str] = []
            while i < len(lines) and lines[i].strip():
                content.append(lines[i])
                i += 1
            body = "\n".join(content)
            body = body.replace("**", "")
            out.append("> [!WARNING]")
            for line in body.split("\n"):
                out.append("> " + line if line.strip() else ">")
            out.append("")
            callouts[idx]["replaced"] = 1
        else:
            out.append(lines[i])
            i += 1
    return "\n".join(out)


def parse_markdown(text: str) -> tuple[list[dict], list[dict]]:
    front: list[dict] = []
    parts: list[dict] = []
    current_part: dict | None = None
    current_section: dict | None = None
    current_front: dict | None = None
    in_fence = False

    for line in text.split("\n"):
        if line.startswith("```"):
            in_fence = not in_fence

        if not in_fence and re.match(r"^#\s+", line):
            title = line[2:].strip()
            m = re.match(r"Part\s+(\d+)\s+(.*)", title)
            if m:
                current_part = {
                    "number": int(m.group(1)),
                    "title": f"Part {m.group(1)} {m.group(2)}",
                    "sections": [],
                }
                parts.append(current_part)
                current_section = None
                current_front = None
            else:
                current_front = {"title": title, "lines": []}
                front.append(current_front)
                current_part = None
                current_section = None
            continue

        if not in_fence and re.match(r"^##\s+", line) and current_part is not None:
            current_section = {"title": line[3:].strip(), "lines": []}
            current_part["sections"].append(current_section)
            continue

        if current_section is not None:
            current_section["lines"].append(line)
        elif current_front is not None:
            current_front["lines"].append(line)

    return front, parts


def trim_lines(lines: list[str]) -> list[str]:
    while lines and not lines[0].strip():
        lines.pop(0)
    while lines and not lines[-1].strip():
        lines.pop()
    return lines


def demote_headings(lines: list[str]) -> list[str]:
    out: list[str] = []
    in_fence = False
    for line in lines:
        if line.startswith("```"):
            in_fence = not in_fence
        if not in_fence:
            if line.startswith("#### "):
                line = "### " + line[5:]
            elif line.startswith("### "):
                line = "## " + line[4:]
        out.append(line)
    return out


def count_math(text: str) -> tuple[int, int]:
    """Count display and inline math spans outside fenced code."""
    lines = text.split("\n")
    outside: list[str] = []
    in_fence = False
    for line in lines:
        if line.startswith("```"):
            in_fence = not in_fence
            continue
        if not in_fence:
            outside.append(line)
    body = "\n".join(outside)
    display = re.findall(r"(?<!\\)\$\$(.+?)(?<!\\)\$\$", body, flags=re.S)
    body = re.sub(r"(?<!\\)\$\$(.+?)(?<!\\)\$\$", "", body, flags=re.S)
    inline = re.findall(r"(?<!\\)\$(.+?)(?<!\\)\$", body, flags=re.S)
    return len(display), len(inline)


def build_index(front: list[dict], parts: list[dict], out_dir: Path) -> str:
    lines = [
        "# 算法手册",
        "",
        "> 由 `sources/docx/算法手册1.docx` 自动转换。",
        "",
    ]
    if front:
        lines.append("## 前置")
        lines.append("")
        for i, item in enumerate(front):
            filename = f"{i:02d}-{sanitize_filename(item['title'])}.md"
            lines.append(f"- [{item['title']}]({filename})")
        lines.append("")

    for part in parts:
        part_title = part["title"]
        part_dir = f"part{part['number']}-{sanitize_filename(part_title.split(' ', 2)[2])}"
        lines.append(f"## {part_title}")
        lines.append("")
        for idx, sec in enumerate(part["sections"], 1):
            filename = f"{idx:02d}-{sanitize_filename(sec['title'])}.md"
            number = f"{part['number']}.{idx}"
            lines.append(f"- [{number} {sec['title']}]({part_dir}/{filename})")
        lines.append("")
    return "\n".join(lines).rstrip() + "\n"


def write_docs(
    front: list[dict],
    parts: list[dict],
    out_dir: Path,
    meta: dict,
    only_part: int | None = None,
) -> list[Path]:
    written: list[Path] = []

    for i, item in enumerate(front):
        filename = f"{i:02d}-{sanitize_filename(item['title'])}.md"
        lines = trim_lines(item["lines"])
        body = f"# {item['title']}\n\n" + "\n".join(lines).strip() + "\n"
        path = out_dir / filename
        write_text(path, body)
        written.append(path)

    for part in parts:
        if only_part is not None and part["number"] != only_part:
            continue
        part_name = part["title"].split(" ", 2)[2]
        part_dir = out_dir / f"part{part['number']}-{sanitize_filename(part_name)}"
        order = {"part": part["number"], "title": part["title"], "sections": []}

        for idx, sec in enumerate(part["sections"], 1):
            number = f"{part['number']}.{idx}"
            title = sec["title"]
            filename = f"{idx:02d}-{sanitize_filename(title)}.md"
            content = trim_lines(demote_headings(sec["lines"]))
            front_matter = {
                "part": part["number"],
                "section": number,
                "title": title,
                "file": filename,
                "source": "sources/docx/算法手册1.docx",
                "status": "converted",
            }
            body = (
                "---\n"
                + yaml.safe_dump(front_matter, allow_unicode=True, sort_keys=False).strip()
                + "\n---\n\n"
                + f"# {number} {title}\n\n"
                + "\n".join(content).strip()
                + "\n"
            )
            path = part_dir / filename
            write_text(path, body)
            written.append(path)
            order["sections"].append(
                {"number": number, "title": title, "file": filename}
            )

        write_text(
            part_dir / "_order.yml",
            yaml.safe_dump(order, allow_unicode=True, sort_keys=False),
        )
        written.append(part_dir / "_order.yml")

    index_parts = [
        part for part in parts if only_part is None or part["number"] == only_part
    ]
    write_text(
        out_dir / "_meta.yml",
        yaml.safe_dump(meta, allow_unicode=True, sort_keys=False),
    )
    write_text(out_dir / "index.md", build_index(front, index_parts, out_dir))
    written.extend([out_dir / "_meta.yml", out_dir / "index.md"])
    return written


def build_report(
    mode: str,
    src: Path,
    out_dir: Path,
    code_blocks: list[dict],
    callouts: list[dict],
    front: list[dict],
    parts: list[dict],
    final_text: str,
    written: list[Path],
) -> str:
    code_lines = sum(len(b["lines"]) for b in code_blocks)
    written_code_lines = sum(b.get("written_lines", 0) for b in code_blocks)
    nonblank_source = sum(1 for b in code_blocks for line in b["lines"] if line.strip())
    nonblank_written = sum(b.get("written_nonblank", 0) for b in code_blocks)
    code_ok = sum(1 for b in code_blocks if b.get("replaced") == 1)
    callout_ok = sum(1 for c in callouts if c.get("replaced") == 1)
    display, inline = count_math(final_text)
    sections = sum(len(p["sections"]) for p in parts)
    lines = [
        "# Word → Markdown 转换报告",
        "",
        f"- 模式：{mode}",
        f"- 源文件：`{src}`",
        f"- 输出目录：`{out_dir}`",
        f"- 源 SHA256：`{sha256(src)}`",
        "",
        "## 计数",
        "",
        "| 项目 | 数量 |",
        "|---|---:|",
        f"| Part | {len(parts)} |",
        f"| 小节 | {sections} |",
        f"| 前置章节 | {len(front)} |",
        f"| 代码块 | {len(code_blocks)}（成功落位 {code_ok}） |",
        f"| 代码行（源，含首尾空行） | {code_lines} |",
        f"| 代码行（写入，去首尾空行） | {written_code_lines} |",
        f"| 非空代码行 | {nonblank_source} → {nonblank_written} |",
        f"| Callout | {len(callouts)}（成功落位 {callout_ok}） |",
        f"| 公式（行内 + 独立） | {inline} + {display} = {inline + display} |",
        f"| 输出文件 | {len(written)} |",
        "",
        "## 说明",
        "",
        "- 代码块使用占位符替换，pandoc 不接触代码正文，缩进与内部空行按源文档保留。",
        "- 代码块首尾的分隔空行在写入时去掉，避免代码框末尾出现空白行。",
        "- Callout 使用 marker 段落定位，内容仍由 pandoc 处理，因此提示框内的公式不会丢失。",
        "- 公式计数忽略代码块内的 `$`。",
    ]
    if code_ok != len(code_blocks):
        lines.append(f"- **警告**：有 {len(code_blocks) - code_ok} 个代码占位符未落位。")
    if nonblank_source != nonblank_written:
        lines.append(
            f"- **警告**：非空代码行 {nonblank_source} → {nonblank_written}，有代码内容被改动。"
        )
    if callout_ok != len(callouts):
        lines.append(f"- **警告**：有 {len(callouts) - callout_ok} 个 Callout marker 未落位。")
    if inline + display != 332:
        lines.append(
            f"- **注意**：公式计数为 {inline + display}，源文档 OMML 统计为 332，需抽查。"
        )
    return "\n".join(lines).rstrip() + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--src", type=Path, default=SOURCE)
    parser.add_argument("--out", type=Path, default=ROOT / "docs")
    parser.add_argument(
        "--part",
        type=int,
        default=None,
        help="Only write this Part number (pilot mode).",
    )
    parser.add_argument(
        "--report",
        type=Path,
        default=ROOT / "reports" / "convert-report.md",
    )
    parser.add_argument(
        "--keep-temp",
        action="store_true",
        help="Keep .tmp/docx2md_work.docx and raw markdown.",
    )
    args = parser.parse_args()

    src = args.src.resolve()
    out_dir = args.out.resolve()
    if not src.exists():
        raise SystemExit(f"source not found: {src}")

    (ROOT / ".tmp").mkdir(parents=True, exist_ok=True)

    doc = docx.Document(str(src))
    remove_front_matter(doc)
    code_blocks, callouts = preprocess(doc)
    doc.save(str(WORK_DOCX))

    run_pandoc(WORK_DOCX, RAW_MD)
    raw = RAW_MD.read_text(encoding="utf-8")

    text = replace_code_blocks(raw, code_blocks)
    text = replace_callouts(text, callouts)
    text = restore_inline_markup(text)
    text = tighten_lists(text)
    text = ensure_spacing(text)
    text = normalize_blank_lines(text)

    front, parts = parse_markdown(text)

    meta = {
        "title": "算法手册",
        "version": "2.0",
        "source": "sources/docx/算法手册1.docx",
        "source_sha256": sha256(src),
        "generated": date.today().isoformat(),
        "parts": len(parts),
        "sections": sum(len(p["sections"]) for p in parts),
        "mode": f"pilot-part{args.part}" if args.part else "full",
    }
    written = write_docs(front, parts, out_dir, meta, only_part=args.part)

    report = build_report(
        "pilot" if args.part else "full",
        src,
        out_dir,
        code_blocks,
        callouts,
        front,
        parts,
        text,
        written,
    )
    write_text(args.report, report)

    print(f"parts: {len(parts)}")
    print(f"sections: {sum(len(p['sections']) for p in parts)}")
    print(f"code blocks: {len(code_blocks)} ({sum(1 for b in code_blocks if b.get('replaced') == 1)} placed)")
    print(f"code lines: {sum(len(b['lines']) for b in code_blocks)}")
    print(f"callouts: {len(callouts)} ({sum(1 for c in callouts if c.get('replaced') == 1)} placed)")
    display, inline = count_math(text)
    print(f"math: {inline} inline + {display} display = {inline + display}")
    print(f"written: {len(written)} files -> {out_dir}")
    print(f"report: {args.report}")

    if not args.keep_temp:
        WORK_DOCX.unlink(missing_ok=True)
        RAW_MD.unlink(missing_ok=True)

    placed = sum(1 for b in code_blocks if b.get("replaced") == 1)
    callout_placed = sum(1 for c in callouts if c.get("replaced") == 1)
    if placed != len(code_blocks) or callout_placed != len(callouts):
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
