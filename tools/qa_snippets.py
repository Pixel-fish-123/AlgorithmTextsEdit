"""Check candidates (default), refresh the review board or import a new batch."""

import argparse
import re
from collections import Counter
from pathlib import Path

import yaml

from common import (
    FENCED, INBOX, ROOT, SOLUTION_REPO, code_blocks, sanitize_filename,
    split_front_matter, write_text,
)
from sync_docs import SECTIONS_PATH

STAGING = ROOT / "staging"
SNIPPETS = STAGING / "snippets"
INDEX = STAGING / "INDEX.md"
STATUSES = {"pending": "待筛选", "accepted": "已采用", "rejected": "不采用", "merged": "已合并"}
RATINGS = ("强烈推荐", "可替代", "仅参考", "不建议")
PREFIXES = dict(zip(("E1", "E2", "E3", "E4", "E5", "E6", "E7", "E8"),
                    ("cf-", "cf-", "cf-", "cf-", "lg-", "lg-", "ct-", "ot-")))
REQUIRED = "id title kind target tags source source_commit complexity status compile recommendation batch summary"
HEADINGS = {"用途", "代码", "调用示例", "与现有版本的差异", "坑点"}


def load_candidate(path: Path, sections: dict, incoming: bool) -> dict:
    cand, body = split_front_matter(path.read_text(encoding="utf-8"))
    if not isinstance(cand, dict):
        raise ValueError("文件头应为 YAML 字典")
    missing = [k for k in REQUIRED.split() if not cand.get(k)]
    if missing:
        raise ValueError("缺少字段：" + ", ".join(missing))
    batch = cand["batch"]
    if batch not in PREFIXES or (incoming and path.parent.name != batch):
        raise ValueError(f"批次不匹配：{batch}")
    if cand["id"] != path.stem or not path.stem.startswith(PREFIXES[batch]):
        raise ValueError("ID 与文件名或批次前缀不符")
    if cand["status"] not in STATUSES or (incoming and cand["status"] != "pending"):
        raise ValueError(f"非法评审状态：{cand['status']}")
    if cand["kind"] not in {"replacement", "addition", "variant", "new", "appendix"}:
        raise ValueError("未知候选类型")
    if cand["kind"] == "replacement" and not cand.get("base_hash"):
        raise ValueError("替换候选缺少 base_hash")
    if cand["compile"] not in {"pass", "fail", "not-applicable"}:
        raise ValueError("未知编译结果")
    if cand["recommendation"] not in RATINGS or not isinstance(cand["tags"], list):
        raise ValueError("推荐等级或标签格式错误")
    source = Path(cand["source"])
    if source.is_absolute() or ".." in source.parts or not (SOLUTION_REPO / source).is_file():
        raise ValueError(f"题解来源不存在或非相对路径：{source}")

    target = str(cand["target"])
    if target == "new":
        title = cand.get("target_title", "")
        if not sanitize_filename(title):
            raise ValueError("新章节缺少有效 target_title")
        folder = SNIPPETS / "new" / sanitize_filename(title)
        cand["_label"] = f"new: {title}"
    elif target in sections:
        sec = sections[target]
        folder = SNIPPETS / f"part{sec['part']}" / f"sec{target}-{sanitize_filename(sec['title'])}"
        cand["_label"] = f"{target} {sec['title']}"
    else:
        raise ValueError(f"目标章节不存在：{target}")

    prose = FENCED.sub("", body)
    missing = HEADINGS - set(re.findall(r"^## +(.+)$", prose, re.M))
    if missing:
        raise ValueError("缺少正文小节：" + "、".join(sorted(missing)))
    if re.search(r"^ {0,3}`{3,}", prose, re.M):
        raise ValueError("代码围栏不成对")
    code = next((s for _, lang, s in code_blocks(body) if lang in ("cpp", "c++", "")), "")
    code = re.sub(r"//[^\n]*|/\*.*?\*/", "", code, flags=re.S)
    cand["_fingerprint"] = re.sub(r"\s+", "", code)
    if not cand["_fingerprint"]:
        raise ValueError("缺少模板代码")
    cand["_path"] = path
    cand["_dest"] = folder / path.name if incoming else path
    return cand


def render_board(candidates: list[dict]) -> str:
    counts = Counter(c["status"] for c in candidates)
    summary = "，".join(f"{label} {counts[key]}" for key, label in STATUSES.items())
    lines = [
        "# 候选板子看板", "",
        f"共 {len(candidates)} 个候选：{summary}。", "",
        "先看[强烈推荐](#强烈推荐)。点击 ID 阅读正文，在候选文件头修改 `status`，"
        "然后[刷新看板](README.md#评审)。本页自动生成。",
        "",
        "编译列来自[抽取记录](../reports/snippet-audit.md)。"
        "新章节需单独批准；[博弈候选的评审理由](../reports/p3-part7-review.md#候选初筛)。",
    ]
    for rating in RATINGS:
        group = [c for c in candidates if c["recommendation"] == rating]
        if not group:
            continue
        lines.extend([
            "", f"## {rating}", "",
            "| 状态 | ID | 标题 | 类型 | 目标 | 来源 | 复杂度 | 编译 | 备注 |",
            "|---|---|---|---|---|---|---|---|---|",
        ])
        for c in sorted(group, key=lambda c: (c["_order"], c["_label"], c["id"])):
            link = c["_dest"].relative_to(STAGING).as_posix()
            cells = [
                STATUSES[c["status"]], f"[{c['id']}]({link})", c["title"], c["kind"],
                c["_label"], f"`{c['source']}`", c["complexity"], c["compile"], c["summary"],
            ]
            lines.append("| " + " | ".join(str(v).replace("|", r"\|") for v in cells) + " |")
    return "\n".join(lines) + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--check", action="store_true", help="Check candidates and board without writing")
    mode.add_argument("--rebuild", action="store_true", help="Refresh INDEX.md from snippets only")
    mode.add_argument("--import-inbox", action="store_true", help="Move validated new candidates into snippets")
    args = parser.parse_args()
    sections = {s["number"]: s for s in yaml.safe_load(SECTIONS_PATH.read_text(encoding="utf-8"))["sections"]}
    order = {number: i for i, number in enumerate(sections)}
    candidates, errors = [], []
    seen = {}
    for directory in (SNIPPETS, INBOX):
        if directory == INBOX and args.rebuild:
            continue
        for path in sorted(directory.rglob("*.md")):
            if path.name.startswith("_"):
                continue
            try:
                cand = load_candidate(path, sections, directory == INBOX)
            except (ValueError, TypeError, yaml.YAMLError) as exc:
                errors.append(f"{path.relative_to(ROOT)}: {exc}")
                continue
            if directory == INBOX and cand["_dest"].exists():
                errors.append(f"{path.name}: 目标文件已存在")
            for key, value in (("ID", cand["id"]), ("代码指纹", cand["_fingerprint"]),
                               ("目标和标题", (cand["_label"], cand["title"]))):
                other = seen.setdefault((key, value), path)
                if other != path:
                    errors.append(f"{path.name}: {key} 与 {other.name} 重复")
            cand["_order"] = order.get(str(cand["target"]), len(order))
            candidates.append(cand)

    if not candidates:
        errors.append("没有可用候选")
    incoming = [c for c in candidates if c["_path"] != c["_dest"]]
    print(f"snippets: {len(candidates) - len(incoming)}, inbox: {len(incoming)}, issues: {len(errors)}")
    if errors:
        print("\n".join(errors))
        return 1
    if args.import_inbox:
        for cand in incoming:
            dest = cand["_dest"]
            dest.parent.mkdir(parents=True, exist_ok=True)
            cand["_path"].rename(dest)
    if args.rebuild or args.import_inbox:
        write_text(INDEX, render_board(candidates))
        print("Updated staging/INDEX.md")
    else:
        current = [c for c in candidates if c["_path"] == c["_dest"]]
        if current and (not INDEX.exists() or INDEX.read_text(encoding="utf-8") != render_board(current)):
            print("Board out of date: run qa_snippets.py --rebuild")
            return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
