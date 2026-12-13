"""Compile-check fenced C++ blocks in docs and write reports/code-audit.md.

Complete programs (containing ``int main``) must compile on their own.
Fragments are compiled with the 1.1 template prefix; failures there usually
mean the snippet depends on globals/context, not necessarily a syntax error.
"""

from __future__ import annotations

import subprocess

from common import DOCS, ROOT, code_blocks, write_text


def extract_blocks(text: str) -> list[tuple[int, str]]:
    return [(line, code) for line, lang, code in code_blocks(text) if lang in ("cpp", "c++", "")]


def compile_block(code: str, prefix: bool) -> tuple[bool, str]:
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
    result = subprocess.run(
        ["g++", "-std=c++17", "-fsyntax-only", "-I.", "-x", "c++", "-"],
        input=text,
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
    rows = []
    for path in sorted(DOCS.rglob("*.md")):
        text = path.read_text(encoding="utf-8")
        for line, code in extract_blocks(text):
            standalone = "int main" in code
            ok, err = compile_block(code, prefix=not standalone)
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

    write_text(ROOT / "reports" / "code-audit.md", "\n".join(lines).rstrip() + "\n")
    print(
        f"blocks: {len(rows)}, complete: {len(complete)} "
        f"(fail {len(complete_fail)}), fragments: {len(fragments)} "
        f"(need context {len(fragment_fail)})"
    )
    print("wrote reports/code-audit.md")
    return 1 if complete_fail else 0


if __name__ == "__main__":
    raise SystemExit(main())
