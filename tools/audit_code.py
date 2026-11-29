"""Compile-check fenced C++ blocks in docs and write reports/code-audit.md.

Complete programs (containing ``int main``) must compile on their own.
Fragments are compiled with the 1.1 template prefix; failures there usually
mean the snippet depends on globals/context, not necessarily a syntax error.
"""

from __future__ import annotations

import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
TMP = ROOT / ".tmp" / "code_audit"


def extract_blocks(text: str) -> list[tuple[int, str]]:
    blocks: list[tuple[int, str]] = []
    lines = text.splitlines()
    in_fence = False
    lang = ""
    start = 0
    buf: list[str] = []
    fence = ""
    for i, line in enumerate(lines, 1):
        if not in_fence:
            m = re.match(r"^(`{3,})(\w*)$", line.strip())
            if m:
                in_fence = True
                fence = m.group(1)
                lang = m.group(2)
                start = i
                buf = []
        elif line.startswith(fence):
            if lang in ("cpp", "c++", ""):
                blocks.append((start, "\n".join(buf)))
            in_fence = False
        else:
            buf.append(line)
    return blocks


def compile_block(name: str, code: str, prefix: bool) -> tuple[bool, str]:
    TMP.mkdir(parents=True, exist_ok=True)
    src = TMP / f"{name}.cpp"
    text = code
    if prefix:
        text = (
            "#include <bits/stdc++.h>\n"
            "using namespace std;\n"
            "using LL = long long;\n"
            "using ULL = unsigned long long;\n"
            "using PII = pair<int, int>;\n"
            + code
        )
    src.write_text(text, encoding="utf-8")
    result = subprocess.run(
        ["g++", "-std=c++17", "-fsyntax-only", "-I.", str(src)],
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        cwd=str(ROOT),
    )
    if result.returncode == 0:
        return True, ""
    err = (result.stderr or "").strip().splitlines()
    return False, "\n".join(err[:6])


def main() -> int:
    if TMP.exists():
        for p in TMP.glob("*"):
            p.unlink()
    rows = []
    for path in sorted(DOCS.rglob("*.md")):
        text = path.read_text(encoding="utf-8")
        for idx, (line, code) in enumerate(extract_blocks(text), 1):
            standalone = "int main" in code
            ok, err = compile_block(f"{path.stem}_{idx}", code, prefix=not standalone)
            rows.append((path, line, standalone, ok, err))

    complete = [r for r in rows if r[2]]
    fragments = [r for r in rows if not r[2]]
    complete_fail = [r for r in complete if not r[3]]
    fragment_fail = [r for r in fragments if not r[3]]

    lines = [
        "# P1 代码块编译检查",
        "",
        f"- 代码块：{len(rows)}",
        f"- 完整程序：{len(complete)}，通过 {len(complete) - len(complete_fail)}，失败 {len(complete_fail)}",
        f"- 片段：{len(fragments)}，默认模板下可独立通过 {len(fragments) - len(fragment_fail)}，需要上下文 {len(fragment_fail)}",
        "",
        "## 完整程序失败",
        "",
    ]
    if not complete_fail:
        lines.append("无。")
    for path, line, standalone, ok, err in complete_fail:
        lines.extend(
            [
                f"### {path.relative_to(ROOT)}:{line}",
                "",
                "```text",
                err,
                "```",
                "",
            ]
        )

    lines.extend(["", "## 片段需要上下文（不一定是错误）", ""])
    if not fragment_fail:
        lines.append("无。")
    for path, line, standalone, ok, err in fragment_fail:
        lines.extend(
            [
                f"### {path.relative_to(ROOT)}:{line}",
                "",
                "```text",
                err,
                "```",
                "",
            ]
        )

    (ROOT / "reports" / "code-audit.md").write_text(
        "\n".join(lines).rstrip() + "\n", encoding="utf-8", newline="\n"
    )
    print(
        f"blocks: {len(rows)}, complete: {len(complete)} "
        f"(fail {len(complete_fail)}), fragments: {len(fragments)} "
        f"(need context {len(fragment_fail)})"
    )
    print("wrote reports/code-audit.md")
    return 1 if complete_fail else 0


if __name__ == "__main__":
    raise SystemExit(main())
