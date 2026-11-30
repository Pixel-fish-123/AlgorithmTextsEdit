"""Inventory the solution blog and build tag/section maps for P2.

Outputs:
    reports/solutions-inventory.csv
    reports/solutions-inventory.md
    reports/tag-frequency.md
    reports/new-sections.md
    assets/sections.yml
    assets/tags.yml
"""

from __future__ import annotations

import csv
import re
from collections import Counter, defaultdict
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
SOLUTIONS = Path(r"D:\MyProject\acm-icpc\solutions")
DOCS = ROOT / "docs"


TAG_MAP: dict[str, dict] = {
    # 思想 / 技巧
    "贪心": {"group": "思想", "targets": ["new"], "proposed": "贪心"},
    "反悔贪心": {"group": "思想", "targets": ["new"], "proposed": "贪心", "canonical": "贪心"},
    "构造": {"group": "思想", "targets": ["new"], "proposed": "构造"},
    "模拟": {"group": "思想", "targets": ["new"], "proposed": "模拟"},
    "枚举": {"group": "思想", "targets": ["2.5"], "proposed": "枚举与搜索"},
    "交互": {"group": "思想", "targets": ["new"], "proposed": "交互题"},
    "随机化": {"group": "思想", "targets": ["new"], "proposed": "随机化"},
    "位运算": {"group": "技巧", "targets": ["new"], "proposed": "位运算技巧"},
    # 基础
    "排序": {"group": "基础", "targets": ["2.1", "2.3"]},
    "二分": {"group": "基础", "targets": ["2.4"]},
    "前缀和": {"group": "基础", "targets": ["1.5"]},
    "差分": {"group": "基础", "targets": ["1.5"]},
    "双指针": {"group": "基础", "targets": ["1.6"]},
    "离散化": {"group": "基础", "targets": ["1.3"]},
    # 数据结构
    "栈": {"group": "数据结构", "targets": ["3.1"]},
    "单调栈": {"group": "数据结构", "targets": ["3.4"]},
    "单调队列": {"group": "数据结构", "targets": ["3.6"]},
    "堆": {"group": "数据结构", "targets": ["new"], "proposed": "堆与优先队列"},
    "分块": {"group": "数据结构", "targets": ["3.8"]},
    "莫队": {"group": "数据结构", "targets": ["3.9"], "canonical": "莫队算法"},
    "树状数组": {"group": "数据结构", "targets": ["3.11"]},
    "线段树": {"group": "数据结构", "targets": ["3.10"]},
    "权值线段树": {"group": "数据结构", "targets": ["3.15"], "canonical": "线段树"},
    "线段树合并": {"group": "数据结构", "targets": ["3.15"], "canonical": "线段树"},
    "扫描线": {"group": "数据结构", "targets": ["new"], "proposed": "扫描线", "canonical": "线段树"},
    "树链剖分": {"group": "数据结构", "targets": ["3.13"]},
    "笛卡尔树": {"group": "数据结构", "targets": ["3.14"]},
    "LCA": {"group": "数据结构", "targets": ["3.12"]},
    "倍增": {"group": "数据结构", "targets": ["3.12"], "canonical": "LCA"},
    "树上问题": {"group": "数据结构", "targets": ["new"], "proposed": "树上问题"},
    "树上差分": {"group": "数据结构", "targets": ["new"], "proposed": "树上差分", "canonical": "树上问题"},
    "树的直径": {"group": "数据结构", "targets": ["new"], "proposed": "树的直径与重心", "canonical": "树上问题"},
    "树的重心": {"group": "数据结构", "targets": ["new"], "proposed": "树的直径与重心", "canonical": "树上问题"},
    # 图论
    "DFS": {"group": "图论", "targets": ["new"], "proposed": "DFS"},
    "BFS": {"group": "图论", "targets": ["new"], "proposed": "BFS"},
    "拓扑排序": {"group": "图论", "targets": ["new"], "proposed": "拓扑排序"},
    "并查集": {"group": "图论", "targets": ["new"], "proposed": "并查集"},
    "带权并查集": {"group": "图论", "targets": ["new"], "proposed": "并查集", "canonical": "并查集"},
    "二分图": {"group": "图论", "targets": ["new"], "proposed": "二分图"},
    "最短路": {"group": "图论", "targets": ["4.1"]},
    "最小生成树": {"group": "图论", "targets": ["4.2"]},
    "欧拉回路": {"group": "图论", "targets": ["new"], "proposed": "欧拉回路"},
    "Tarjan": {"group": "图论", "targets": ["4.3", "4.4", "4.6"]},
    "强连通分量": {"group": "图论", "targets": ["4.4"], "canonical": "Tarjan"},
    "双连通分量": {"group": "图论", "targets": ["4.3"], "canonical": "Tarjan"},
    "割点与桥": {"group": "图论", "targets": ["4.3"], "canonical": "Tarjan"},
    "2-SAT": {"group": "图论", "targets": ["4.6"]},
    "网络流": {"group": "图论", "targets": ["new"], "proposed": "网络流"},
    "最小割": {"group": "图论", "targets": ["new"], "proposed": "网络流", "canonical": "网络流"},
    # DP
    "线性DP": {"group": "DP", "targets": ["new"], "proposed": "线性 DP"},
    "树形DP": {"group": "DP", "targets": ["new"], "proposed": "树形 DP"},
    "计数DP": {"group": "DP", "targets": ["new"], "proposed": "计数 DP"},
    "背包DP": {"group": "DP", "targets": ["new"], "proposed": "背包 DP"},
    "区间DP": {"group": "DP", "targets": ["new"], "proposed": "区间 DP"},
    "状压DP": {"group": "DP", "targets": ["new"], "proposed": "状压 DP"},
    "CDQ分治": {"group": "DP", "targets": ["new"], "proposed": "CDQ 分治"},
    # 数学
    "数学": {"group": "数学", "targets": ["new"], "proposed": "数学技巧"},
    "数论": {"group": "数学", "targets": ["new"], "proposed": "数论技巧"},
    "同余": {"group": "数学", "targets": ["new"], "proposed": "同余与逆元", "canonical": "数论"},
    "乘法逆元": {"group": "数学", "targets": ["new"], "proposed": "同余与逆元", "canonical": "数论"},
    "中国剩余定理": {"group": "数学", "targets": ["new"], "proposed": "数论技巧", "canonical": "数论"},
    "莫比乌斯反演": {"group": "数学", "targets": ["new"], "proposed": "数论技巧", "canonical": "数论"},
    "组合数学": {"group": "数学", "targets": ["new"], "proposed": "组合数学"},
    "容斥原理": {"group": "数学", "targets": ["new"], "proposed": "组合数学", "canonical": "组合数学"},
    "概率期望": {"group": "数学", "targets": ["new"], "proposed": "概率与期望"},
    "矩阵快速幂": {"group": "数学", "targets": ["new"], "proposed": "矩阵快速幂"},
    "线性基": {"group": "数学", "targets": ["new"], "proposed": "线性基"},
    "高斯消元": {"group": "数学", "targets": ["new"], "proposed": "高斯消元"},
    "约瑟夫问题": {"group": "数学", "targets": ["new"], "proposed": "约瑟夫问题"},
    "计算几何": {"group": "数学", "targets": ["new"], "proposed": "计算几何"},
    # 博弈
    "博弈论": {"group": "博弈", "targets": ["7.1", "7.2", "7.3", "7.4", "7.5"]},
    # 字符串
    "KMP": {"group": "字符串", "targets": ["6.1"]},
    "Trie": {"group": "字符串", "targets": ["6.2"]},
    "0-1Trie": {"group": "字符串", "targets": ["6.2"], "canonical": "Trie"},
    "哈希": {"group": "字符串", "targets": ["new"], "proposed": "哈希"},
}


def parse_front_matter(text: str) -> dict:
    if not text.startswith("---\n"):
        return {}
    end = text.find("\n---\n", 4)
    if end < 0:
        return {}
    return yaml.safe_load(text[4:end]) or {}


def main() -> int:
    files = sorted(SOLUTIONS.glob("**/*.md"))
    if len(files) != 136:
        print(f"WARNING: found {len(files)} solution files, expected 136")

    rows: list[dict] = []
    tag_counter: Counter[str] = Counter()
    folder_counter: Counter[str] = Counter()
    tag_examples: dict[str, list[str]] = defaultdict(list)

    for path in files:
        text = path.read_text(encoding="utf-8")
        meta = parse_front_matter(text)
        tags = meta.get("tags") or []
        if isinstance(tags, str):
            tags = [t.strip() for t in re.split(r"[,，]", tags) if t.strip()]
        tags = [str(t).strip() for t in tags if str(t).strip()]

        title = ""
        m = re.search(r"^#\s+(.+)$", text, re.M)
        if m:
            title = m.group(1).strip()

        code_blocks = re.findall(r"```[^\n]*\n(.*?)```", text, re.S)
        code_lines = sum(len(block.splitlines()) for block in code_blocks)
        full_template = any("int main()" in block and "solve()" in block for block in code_blocks)

        rel = path.relative_to(SOLUTIONS).as_posix()
        folder = path.parent.name
        rows.append(
            {
                "folder": folder,
                "file": rel,
                "title": title,
                "tags": "; ".join(tags),
                "difficulty": meta.get("difficulty", ""),
                "source_url": meta.get("source", ""),
                "code_blocks": len(code_blocks),
                "code_lines": code_lines,
                "full_template": "yes" if full_template else "no",
            }
        )
        folder_counter[folder] += 1
        for tag in tags:
            tag_counter[tag] += 1
            if len(tag_examples[tag]) < 3:
                tag_examples[tag].append(rel)

    # CSV (UTF-8 with BOM so Excel opens Chinese correctly)
    csv_path = ROOT / "reports" / "solutions-inventory.csv"
    csv_path.parent.mkdir(parents=True, exist_ok=True)
    with csv_path.open("w", encoding="utf-8-sig", newline="") as fh:
        writer = csv.DictWriter(
            fh,
            fieldnames=[
                "folder",
                "file",
                "title",
                "tags",
                "difficulty",
                "source_url",
                "code_blocks",
                "code_lines",
                "full_template",
            ],
        )
        writer.writeheader()
        writer.writerows(rows)

    # Section map
    sections: list[dict] = []
    for order_path in sorted(DOCS.glob("part*/_order.yml")):
        order = yaml.safe_load(order_path.read_text(encoding="utf-8"))
        part_dir = order_path.parent
        for sec in order["sections"]:
            sections.append(
                {
                    "part": order["part"],
                    "part_title": order["title"],
                    "number": sec["number"],
                    "title": sec["title"],
                    "path": (part_dir / sec["file"]).relative_to(ROOT).as_posix(),
                }
            )
    sections_path = ROOT / "assets" / "sections.yml"
    sections_path.write_text(
        yaml.safe_dump({"sections": sections}, allow_unicode=True, sort_keys=False),
        encoding="utf-8",
        newline="\n",
    )

    # Tag map, enriched with counts and examples
    tags_payload: dict[str, dict] = {}
    for tag, count in tag_counter.most_common():
        info = dict(TAG_MAP.get(tag, {"group": "未分类", "targets": ["new"], "proposed": tag}))
        info["count"] = count
        info["examples"] = tag_examples[tag]
        tags_payload[tag] = info
    tags_path = ROOT / "assets" / "tags.yml"
    tags_path.write_text(
        yaml.safe_dump(
            {
                "version": 1,
                "source": "D:/MyProject/acm-icpc/solutions",
                "tags": tags_payload,
            },
            allow_unicode=True,
            sort_keys=False,
        ),
        encoding="utf-8",
        newline="\n",
    )

    # Markdown summary
    lines = [
        "# 题解库盘点",
        "",
        f"- 题解文件：{len(rows)}",
        f"- 标签：{len(tag_counter)}",
        f"- 代码块：{sum(r['code_blocks'] for r in rows)}",
        f"- 代码行：{sum(r['code_lines'] for r in rows)}",
        "",
        "## 按目录",
        "",
        "| 目录 | 篇数 |",
        "|---|---:|",
    ]
    for folder, count in folder_counter.most_common():
        lines.append(f"| `{folder}` | {count} |")
    lines.extend(["", "## 标签频次", "", "| 标签 | 篇数 | 建议目标 |", "|---|---:|---|"])
    for tag, count in tag_counter.most_common():
        info = tags_payload[tag]
        target = ", ".join(info["targets"])
        lines.append(f"| {tag} | {count} | {target} |")
    (ROOT / "reports" / "solutions-inventory.md").write_text(
        "\n".join(lines).rstrip() + "\n", encoding="utf-8", newline="\n"
    )

    # Standalone tag frequency file
    (ROOT / "reports" / "tag-frequency.md").write_text(
        "\n".join(lines[lines.index("## 标签频次") :]).rstrip() + "\n",
        encoding="utf-8",
        newline="\n",
    )

    # New sections proposal
    new_tags = [
        (tag, info)
        for tag, info in tags_payload.items()
        if info["targets"] == ["new"]
    ]
    new_lines = [
        "# 建议新增章节",
        "",
        "以下标签没有直接对应的现有小节。P2 抽取时，候选可以用 `target: new` 并填写 `target_title`。",
        "",
        "| 标签 | 频次 | 建议章节 | 示例来源 |",
        "|---|---:|---|---|",
    ]
    for tag, info in new_tags:
        examples = "<br>".join(f"`{e}`" for e in info["examples"])
        new_lines.append(
            f"| {tag} | {info['count']} | {info.get('proposed', tag)} | {examples} |"
        )
    (ROOT / "reports" / "new-sections.md").write_text(
        "\n".join(new_lines).rstrip() + "\n", encoding="utf-8", newline="\n"
    )

    print(f"files: {len(rows)}")
    print(f"tags: {len(tag_counter)}")
    print(f"code blocks: {sum(r['code_blocks'] for r in rows)}")
    print(f"code lines: {sum(r['code_lines'] for r in rows)}")
    print(f"wrote {csv_path}")
    print(f"wrote {sections_path}")
    print(f"wrote {tags_path}")
    print("wrote reports/solutions-inventory.md, tag-frequency.md, new-sections.md")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
