# P2 候选板子抽取指南

## 1. 你的任务

你负责一个批次（E1–E8）的题解文件。逐篇阅读，判断其中是否包含**可复用、可脱离原题使用**的 C++ 模板、结构体、函数或关键写法，并把它们整理成候选板子。

目标不是把每篇题解都变成候选，而是从 136 篇里沉淀出真正能进算法手册的几十个板子。

## 2. 输入

- 批次文件列表：`staging/inbox/<批次>/_files.txt`
- 题解库根目录：`D:\MyProject\acm-icpc`
- 现有手册章节：`assets/sections.yml`
- 标签映射：`assets/tags.yml`
- 现有正式稿：`docs/`（只读，用于判断是否重复）

题解库版本：`eb29d10`。

## 3. 什么算候选

候选必须满足：

- 是 C++ 模板、结构体、函数、关键写法或小技巧。
- 能脱离原题使用，或只需少量依赖。
- 有明确接口、复杂度、适用条件。
- 不包含题目特定输入输出、题目特定数组、题目特定分支。
- 改造后尽量能编译；不能编译的要说明原因。

不算候选：

- 整题提交代码。
- 只对某道题成立的贪心/构造/模拟细节。
- 与 `docs/` 现有模板几乎相同、没有明显改进的代码。
- 只是 `#include`、宏、快读之类的公共模板（除非写法明显不同）。

## 4. 候选类型

| 类型 | 含义 |
|---|---|
| `replacement` | 替换手册现有模板，要求更优或更常用 |
| `addition` | 在现有小节里新增一个子模板 |
| `variant` | 与现有模板并列的另一种写法 |
| `new` | 现有手册没有对应小节，建议新增 |
| `appendix` | 附录资料，不进入正文 |

默认优先 `addition` / `variant` / `new`；`replacement` 要谨慎，必须写清为什么更好。

## 5. 目标章节

- 现有小节编号和路径见 `assets/sections.yml`。
- 标签建议目标见 `assets/tags.yml`。
- 能归入现有小节就填编号，例如 `target: '3.11'`。
- 归不进现有小节就填 `target: new`，并写 `target_title`，例如：
  ```yaml
  target: new
  target_title: 反悔贪心
  ```
- 目标不唯一时，选最贴近的主算法；其他标签放 `tags`。

## 6. 候选文件格式

每份候选一个 md 文件，文件名 `<id>.md`。

````markdown
---
id: cf-greedy-01
title: 反悔贪心的堆维护模板
kind: new                 # replacement / addition / variant / new / appendix
target: new               # 现有小节编号，或 new
target_title: 反悔贪心    # target 为 new 时必填
tags: [贪心, 反悔贪心, 堆]
source: solutions/codeforces/cf1234A_solution.md
source_commit: eb29d10
complexity: O(n log n)
status: pending
compile: pass             # pass / fail / not-applicable
recommendation: 强烈推荐   # 强烈推荐 / 可替代 / 仅参考 / 不建议
batch: E1
base_hash: ""
summary: 一句话说明这个板子解决什么问题。
---

## 用途

说明它解决什么问题、适用条件、与现有手册的关系。

## 代码

```cpp
// 最小可复用代码；去掉题目 I/O 和题目特定部分
```

## 调用示例

```cpp
// 3–10 行，展示怎么调用
```

## 与现有版本的差异

- 如果 `docs/` 已有类似模板，说明差异和为什么值得收。
- 如果是新章节，写清建议放在哪个 Part。

## 坑点

- 每条一行，写清边界、溢出、下标、初始化等。
````

要求：

- `source` 使用题解库内相对路径，例如 `solutions/luogu/P3374_solution.md`。
- `tags` 用 `assets/tags.yml` 里的标签；可以加同义标签。
- `compile` 必须真实：
  - 能独立编译：`pass`
  - 编译失败：`fail`，并在正文写错误
  - 只是片段、无法独立编译：`not-applicable`，并写原因
- `recommendation` 按质量如实填写，不要全部“强烈推荐”。
- `summary` 一句话，便于做 INDEX。

## 7. 代码改造规则

1. 去掉 `main()`、题目输入输出、题目特定全局数组。
2. 保留必要依赖，例如 `MAXL`、`fa`、`dfn` 等；在“用途”或“坑点”里写清依赖。
3. 结构体/函数接口要能直接复制；必要时补一个最小调用示例。
4. 不要为了“通用”而改坏算法；不确定时保留原写法并注明。
5. 缩进 4 空格，代码块标 `cpp`；伪代码标 `text`。
6. 代码中不要出现中文全角空格；注释可以中文。

## 8. 编译检查

在项目根目录用：

```bash
g++ -std=c++17 -fsyntax-only path/to/harness.cpp
```

建议把候选代码和最小 harness 写到 `.tmp/E1_check.cpp`（或你批次的临时文件），编译后删除。不要把临时文件写进 `docs/`。

## 9. 去重

- 同一批次内，同一算法最多保留 1–2 个变体。
- 如果两篇题解用同一份模板，选代码更完整、注释更清楚的一篇作为来源，其他篇在 `source` 里用逗号列出或在正文注明。
- 如果候选与 `docs/` 现有模板重复，且没有改进，直接跳过，写进 `_summary.md` 的“跳过”表。

## 10. ID 规则

- E1–E4（codeforces）：`cf-<算法slug>-<序号>`，例如 `cf-bit-01`。
- E5–E6（luogu）：`lg-<算法slug>-<序号>`，例如 `lg-seg-01`。
- E7（比赛）：`ct-<算法slug>-<序号>`。
- E8（greedy/atcoder/leetcode）：`ot-<算法slug>-<序号>`。
- 序号在批次内从 01 开始；同一批次不要重复。
- slug 用短英文/拼音，例如 `bit`、`seg`、`dsu`、`tarjan`、`kmp`、`greedy`。

## 11. 输出

只写你自己的目录：

```text
staging/inbox/<批次>/
├─ _files.txt        # 已存在，不要改
├─ _summary.md       # 你写
├─ <id>.md           # 候选
└─ ...
```

`_summary.md` 格式：

```markdown
# 批次 E1 摘要

| ID | 标题 | 类型 | 目标 | 来源 | 编译 | 推荐 |
|---|---|---|---|---|---|---|
| cf-bit-01 | ... | addition | 3.11 | ... | pass | 强烈推荐 |

## 跳过

| 文件 | 原因 |
|---|---|
| ... | ... |
```

## 12. 禁止事项

- 不修改 `docs/`、`sources/`、`assets/`、题解库、其他批次目录。
- 不把整题代码直接放进候选。
- 不伪造编译结果。
- 不写 `status: accepted` 或 `merged`；统一 `pending`。
- 不删除或重命名 `_files.txt`。
- 不在候选里粘贴题目全文；只保留必要的题意摘要。

## 13. 质量优先

宁可少交几个真正能用的板子，也不要交一堆题目特定代码。每个候选都要能回答：

> 如果我在比赛里遇到同类问题，会直接复制这段代码吗？

如果答案是否定的，就不要交，写进“跳过”。
