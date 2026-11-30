"""Validate P2 candidates, deduplicate them, and build staging/INDEX.md.

Usage:
    .venv\\Scripts\\python.exe tools\\qa_snippets.py --check
    .venv\\Scripts\\python.exe tools\\qa_snippets.py --rebuild  # P2 only
"""

from __future__ import annotations

import argparse
import re
import shutil
from collections import Counter, defaultdict
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
INBOX = ROOT / "staging" / "inbox"
SNIPPETS = ROOT / "staging" / "snippets"
SECTIONS_PATH = ROOT / "assets" / "sections.yml"
SOLUTIONS = Path(r"D:\MyProject\acm-icpc")

REQUIRED_FIELDS = [
    "id",
    "title",
    "kind",
    "target",
    "tags",
    "source",
    "source_commit",
    "complexity",
    "status",
    "compile",
    "recommendation",
    "batch",
    "base_hash",
    "summary",
]
ALLOWED_KIND = {"replacement", "addition", "variant", "new", "appendix"}
ALLOWED_COMPILE = {"pass", "fail", "not-applicable"}
ALLOWED_RECOMMENDATION = {"强烈推荐", "可替代", "仅参考", "不建议"}
BATCH_PREFIX = {
    "E1": "cf-",
    "E2": "cf-",
    "E3": "cf-",
    "E4": "cf-",
    "E5": "lg-",
    "E6": "lg-",
    "E7": "ct-",
    "E8": "ot-",
}


def split_front_matter(text: str) -> tuple[dict, str]:
    if not text.startswith("---\n"):
        return {}, text
    end = text.find("\n---\n", 4)
    if end < 0:
        return {}, text
    meta = yaml.safe_load(text[4:end]) or {}
    return meta, text[end + 5 :]


def extract_code_blocks(text: str) -> list[str]:
    blocks: list[str] = []
    current: list[str] | None = None
    fence = ""
    for line in text.split("\n"):
        if current is None:
            m = re.match(r"^(`{3,})", line)
            if m:
                current = []
                fence = m.group(1)
        elif line.startswith(fence):
            blocks.append("\n".join(current))
            current = None
        else:
            current.append(line)
    return blocks


def code_fingerprint(code: str) -> str:
    # Remove comments and whitespace so copied variants collapse.
    code = re.sub(r"//[^\n]*", "", code)
    code = re.sub(r"/\*.*?\*/", "", code, flags=re.S)
    return re.sub(r"\s+", "", code).lower()


def section_targets() -> dict[str, dict]:
    data = yaml.safe_load(SECTIONS_PATH.read_text(encoding="utf-8"))
    return {s["number"]: s for s in data["sections"]}


def target_slug(cand: dict) -> str:
    target = str(cand["target"])
    if target == "new":
        return "new/" + sanitize(cand.get("target_title", "未命名"))
    sec = SECTIONS.get(target)
    if sec:
        return f"part{sec['part']}/sec{target}-{sanitize(sec['title'])}"
    return "misc/" + sanitize(target)


def target_sort_key(cand: dict) -> tuple:
    target = str(cand.get("target"))
    rec = ALLOWED_RECOMMENDATION_ORDER.get(cand.get("recommendation"), 9)
    cid = str(cand.get("id", ""))
    if target == "new":
        return (99, 99, rec, cid)
    try:
        parts = [int(x) for x in target.split(".")]
        while len(parts) < 2:
            parts.append(0)
        return (parts[0], parts[1], rec, cid)
    except ValueError:
        return (98, 98, rec, cid)


def sanitize(name: str) -> str:
    name = str(name)
    name = name.replace("/", "-").replace("\\", "-")
    name = re.sub(r'[:*?"<>|]', "-", name)
    name = re.sub(r"\s+", "", name)
    name = re.sub(r"-{2,}", "-", name)
    return name.strip(" .-")


def body_sections(body: str) -> set[str]:
    return set(re.findall(r"^##\s+(.+)$", body, flags=re.M))


def load_candidates() -> list[dict]:
    candidates: list[dict] = []
    for path in sorted(INBOX.glob("E*/**/*.md")):
        if path.name.startswith("_"):
            continue
        text = path.read_text(encoding="utf-8")
        meta, body = split_front_matter(text)
        meta["_path"] = path
        meta["_body"] = body
        meta["_code_blocks"] = extract_code_blocks(body)
        meta["_sections"] = body_sections(body)
        candidates.append(meta)
    return candidates


def validate(cand: dict) -> list[str]:
    errors: list[str] = []
    cid = str(cand.get("id", ""))
    batch = str(cand.get("batch", ""))
    for field in REQUIRED_FIELDS:
        if field not in cand or cand[field] in (None, ""):
            if field == "base_hash" and cand.get("kind") != "replacement":
                continue
            errors.append(f"缺少字段 {field}")
    if not cid:
        return errors
    if batch not in BATCH_PREFIX:
        errors.append(f"未知批次 {batch}")
    elif not cid.startswith(BATCH_PREFIX[batch]):
        errors.append(f"ID 前缀应为 {BATCH_PREFIX[batch]}")
    if cand.get("kind") not in ALLOWED_KIND:
        errors.append(f"kind 非法：{cand.get('kind')}")
    if cand.get("compile") not in ALLOWED_COMPILE:
        errors.append(f"compile 非法：{cand.get('compile')}")
    if cand.get("recommendation") not in ALLOWED_RECOMMENDATION:
        errors.append(f"recommendation 非法：{cand.get('recommendation')}")
    if cand.get("status") != "pending":
        errors.append(f"status 应为 pending：{cand.get('status')}")
    if not isinstance(cand.get("tags"), list):
        errors.append("tags 必须是列表")
    target = str(cand.get("target", ""))
    if target != "new" and target not in SECTIONS:
        errors.append(f"target 不存在：{target}")
    if target == "new" and not cand.get("target_title"):
        errors.append("target 为 new 时必须写 target_title")
    source = str(cand.get("source", ""))
    if source and not (SOLUTIONS / source).exists():
        errors.append(f"source 不存在：{source}")
    missing = {"用途", "代码", "调用示例", "与现有版本的差异", "坑点"} - cand["_sections"]
    if missing:
        errors.append("缺少正文小节：" + "、".join(sorted(missing)))
    if not cand["_code_blocks"]:
        errors.append("正文中没有代码块")
    text = cand["_path"].read_text(encoding="utf-8")
    if text.count("```") % 2:
        errors.append("代码围栏不成对")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--check", action="store_true", help="Validate P2 inputs without writing")
    mode.add_argument("--rebuild", action="store_true", help="Rebuild staging/snippets")
    args = parser.parse_args()

    if not args.check:
        for path in SNIPPETS.rglob("*.md"):
            meta, _ = split_front_matter(path.read_text(encoding="utf-8"))
            if meta.get("status") in {"accepted", "rejected", "merged"}:
                parser.error(
                    f"P3 review exists in {path.relative_to(ROOT)}; "
                    "use --check, or regenerate P2 outputs in an isolated copy without staging/snippets"
                )

    global SECTIONS
    SECTIONS = section_targets()
    candidates = load_candidates()

    errors_by_candidate: dict[str, list[str]] = {}
    id_counts = Counter(c["id"] for c in candidates if c.get("id"))
    by_code: dict[str, list[dict]] = defaultdict(list)
    by_target_title: dict[tuple[str, str], list[dict]] = defaultdict(list)

    for cand in candidates:
        cid = str(cand.get("id", ""))
        errors = validate(cand)
        if id_counts[cid] > 1:
            errors.append(f"ID 重复：{cid}")
        errors_by_candidate[cid or str(cand["_path"])] = errors
        if cand["_code_blocks"]:
            by_code[code_fingerprint(cand["_code_blocks"][0])].append(cand)
        by_target_title[(str(cand.get("target")), str(cand.get("title")))].append(cand)

    # Pick one representative per duplicate group.
    duplicates: list[tuple[dict, dict, str]] = []
    selected: list[dict] = []
    seen_ids: set[str] = set()
    for group in by_code.values():
        if len(group) > 1:
            group_sorted = sorted(
                group,
                key=lambda c: (
                    c.get("compile") != "pass",
                    ALLOWED_RECOMMENDATION_ORDER.get(c.get("recommendation"), 9),
                    len(c["_code_blocks"][0]),
                ),
            )
            keeper = group_sorted[0]
            for other in group_sorted[1:]:
                duplicates.append((keeper, other, "代码指纹相同"))
        else:
            keeper = group[0]
        if keeper["id"] not in seen_ids:
            selected.append(keeper)
            seen_ids.add(keeper["id"])

    # Also dedup same target+title with different code.
    selected_ids = {c["id"] for c in selected}
    for (target, title), group in by_target_title.items():
        group = [c for c in group if c["id"] in selected_ids]
        if len(group) > 1:
            group_sorted = sorted(
                group,
                key=lambda c: (
                    c.get("compile") != "pass",
                    ALLOWED_RECOMMENDATION_ORDER.get(c.get("recommendation"), 9),
                ),
            )
            for other in group_sorted[1:]:
                duplicates.append((group_sorted[0], other, "目标标题相同"))
                selected_ids.discard(other["id"])
    selected = [c for c in selected if c["id"] in selected_ids]

    if args.check:
        problem_count = sum(len(errors) for errors in errors_by_candidate.values())
        print(f"raw candidates: {len(candidates)}")
        print(f"selected: {len(selected)}")
        print(f"duplicates: {len(duplicates)}")
        print(f"validation issues: {problem_count}")
        for cid, errors in errors_by_candidate.items():
            for error in errors:
                print(f"- {cid}: {error}")
        return int(problem_count != 0)

    # Copy selected candidates into staging/snippets/<target>/.
    if args.rebuild and SNIPPETS.exists():
        for child in SNIPPETS.iterdir():
            if child.is_dir():
                shutil.rmtree(child)
            elif child.name != ".gitkeep":
                child.unlink()
    for cand in selected:
        folder = SNIPPETS / target_slug(cand)
        folder.mkdir(parents=True, exist_ok=True)
        target_path = folder / f"{cand['id']}.md"
        shutil.copyfile(cand["_path"], target_path)

    # INDEX
    selected_sorted = sorted(selected, key=target_sort_key)
    rec_counts = Counter(c.get("recommendation") for c in selected)
    new_groups: dict[str, list[str]] = defaultdict(list)
    for cand in selected_sorted:
        if str(cand.get("target")) == "new":
            new_groups[str(cand.get("target_title", "未命名"))].append(cand["id"])

    lines = [
        "# P2 候选板子看板",
        "",
        f"> 共 {len(selected)} 个候选；原始产物在 `staging/inbox/`，去重后文件在 `staging/snippets/`。",
        "",
        "## 使用方式",
        "",
        "- 在“采用”列把 `[ ]` 改成 `[x]`，或直接运行 `python tools/review.py accept <id>`（P3 工具）。",
        "- 合并前先看 `reports/snippet-audit.md` 和候选文件正文；ID 可直接点开。",
        "- 推荐等级：强烈推荐 / 可替代 / 仅参考 / 不建议。",
        "",
        "## 统计",
        "",
        f"- 候选：{len(selected)}",
        f"- 强烈推荐：{rec_counts.get('强烈推荐', 0)}",
        f"- 可替代：{rec_counts.get('可替代', 0)}",
        f"- 仅参考：{rec_counts.get('仅参考', 0)}",
        f"- 不建议：{rec_counts.get('不建议', 0)}",
        f"- 代码编译 pass：{sum(1 for c in selected if c.get('compile') == 'pass')}",
        f"- not-applicable：{sum(1 for c in selected if c.get('compile') == 'not-applicable')}",
        f"- fail：{sum(1 for c in selected if c.get('compile') == 'fail')}",
        "",
        "## 新增章节候选",
        "",
        "| 建议章节 | 候选 |",
        "|---|---|",
    ]
    for title, ids in sorted(new_groups.items()):
        lines.append(f"| {title} | {', '.join(f'`{i}`' for i in ids)} |")

    lines.extend(
        [
            "",
            "## 候选列表",
            "",
            "| 采用 | ID | 标题 | 类型 | 目标 | 来源 | 复杂度 | 编译 | 推荐 | 备注 |",
            "|---|---|---|---|---|---|---|---|---|---|",
        ]
    )
    for cand in selected_sorted:
        target = str(cand.get("target"))
        if target == "new":
            target = "new: " + str(cand.get("target_title", ""))
        else:
            sec = SECTIONS.get(target)
            target = f"{target} {sec['title']}" if sec else target
        link = f"snippets/{target_slug(cand)}/{cand.get('id', '')}.md"
        lines.append(
            "| [ ] | [{id}]({link}) | {title} | {kind} | {target} | `{source}` | {complexity} | {compile} | {rec} | {summary} |".format(
                id=cand.get("id", ""),
                link=link,
                title=cand.get("title", "").replace("|", "\\|"),
                kind=cand.get("kind", ""),
                target=target.replace("|", "\\|"),
                source=cand.get("source", ""),
                complexity=cand.get("complexity", "").replace("|", "\\|"),
                compile=cand.get("compile", ""),
                rec=cand.get("recommendation", ""),
                summary=str(cand.get("summary", "")).replace("|", "\\|"),
            )
        )

    lines.extend(["", "## 编译失败 / 不可编译", ""])
    problem = [c for c in selected_sorted if c.get("compile") in {"fail", "not-applicable"}]
    if problem:
        for cand in problem:
            lines.append(f"- `{cand['id']}` `{cand['compile']}`：{cand.get('summary', '')}")
    else:
        lines.append("无。")

    lines.extend(["", "## 去重记录", ""])
    if duplicates:
        for keeper, other, reason in duplicates:
            lines.append(
                f"- `{other['id']}` 被 `{keeper['id']}` 吸收（{reason}）。"
            )
    else:
        lines.append("无。")

    (ROOT / "staging" / "INDEX.md").write_text(
        "\n".join(lines).rstrip() + "\n", encoding="utf-8", newline="\n"
    )

    # A shorter list for the first review pass.
    short = [c for c in selected_sorted if c.get("recommendation") == "强烈推荐"]
    short_lines = [
        "# P2 强烈推荐清单",
        "",
        f"> 共 {len(short)} 个候选。完整列表见 `staging/INDEX.md`。",
        "",
        "| 采用 | ID | 标题 | 目标 | 来源 | 备注 |",
        "|---|---|---|---|---|---|",
    ]
    for cand in short:
        target = str(cand.get("target"))
        if target == "new":
            target = "new: " + str(cand.get("target_title", ""))
        else:
            sec = SECTIONS.get(target)
            target = f"{target} {sec['title']}" if sec else target
        link = f"snippets/{target_slug(cand)}/{cand.get('id', '')}.md"
        short_lines.append(
            "| [ ] | [{id}]({link}) | {title} | {target} | `{source}` | {summary} |".format(
                id=cand.get("id", ""),
                link=link,
                title=cand.get("title", "").replace("|", "\\|"),
                target=target.replace("|", "\\|"),
                source=cand.get("source", ""),
                summary=str(cand.get("summary", "")).replace("|", "\\|"),
            )
        )
    (ROOT / "staging" / "SHORTLIST.md").write_text(
        "\n".join(short_lines).rstrip() + "\n", encoding="utf-8", newline="\n"
    )

    # Audit report
    batch_counts = Counter(c.get("batch") for c in candidates)
    target_counts = Counter(
        "new" if c.get("target") == "new" else str(c.get("target")) for c in selected
    )
    rec_counts = Counter(c.get("recommendation") for c in selected)
    compile_counts = Counter(c.get("compile") for c in selected)
    audit = [
        "# P2 候选板子审计",
        "",
        f"- 原始候选：{len(candidates)}",
        f"- 去重后：{len(selected)}",
        f"- 重复：{len(duplicates)}",
        "",
        "## 推荐分布",
        "",
        "| 等级 | 数量 |",
        "|---|---:|",
        f"| 强烈推荐 | {rec_counts.get('强烈推荐', 0)} |",
        f"| 可替代 | {rec_counts.get('可替代', 0)} |",
        f"| 仅参考 | {rec_counts.get('仅参考', 0)} |",
        f"| 不建议 | {rec_counts.get('不建议', 0)} |",
        "",
        "## 编译状态",
        "",
        "| 状态 | 数量 |",
        "|---|---:|",
        f"| pass | {compile_counts.get('pass', 0)} |",
        f"| fail | {compile_counts.get('fail', 0)} |",
        f"| not-applicable | {compile_counts.get('not-applicable', 0)} |",
        "",
        "## 按批次",
        "",
        "| 批次 | 原始候选 |",
        "|---|---:|",
    ]
    for batch in sorted(batch_counts):
        audit.append(f"| {batch} | {batch_counts[batch]} |")
    audit.extend(["", "## 按目标", "", "| 目标 | 候选数 |", "|---|---:|"])
    for target, count in target_counts.most_common():
        if target == "new":
            audit.append(f"| new | {count} |")
        else:
            sec = SECTIONS.get(target)
            label = f"{target} {sec['title']}" if sec else target
            audit.append(f"| {label} | {count} |")
    audit.extend(["", "## 校验问题", ""])
    problem_count = 0
    for cand in candidates:
        errs = errors_by_candidate.get(str(cand.get("id", "")), [])
        if errs:
            problem_count += len(errs)
            audit.append(f"### {cand.get('id', cand['_path'].name)}")
            audit.append("")
            audit.extend(f"- {e}" for e in errs)
            audit.append("")
    if problem_count == 0:
        audit.append("无。")
    audit.extend(["", "## 去重记录", ""])
    if duplicates:
        for keeper, other, reason in duplicates:
            audit.append(
                f"- `{other['id']}` 被 `{keeper['id']}` 吸收（{reason}）。"
            )
    else:
        audit.append("无。")
    (ROOT / "reports" / "snippet-audit.md").write_text(
        "\n".join(audit).rstrip() + "\n", encoding="utf-8", newline="\n"
    )

    print(f"raw candidates: {len(candidates)}")
    print(f"selected: {len(selected)}")
    print(f"duplicates: {len(duplicates)}")
    print(f"validation issues: {problem_count}")
    print(f"wrote staging/INDEX.md and reports/snippet-audit.md")
    return 0


ALLOWED_RECOMMENDATION_ORDER = {
    "强烈推荐": 0,
    "可替代": 1,
    "仅参考": 2,
    "不建议": 3,
}
SECTIONS: dict[str, dict] = {}


if __name__ == "__main__":
    raise SystemExit(main())
