# 批次 E6 摘要

> P2 抽取快照：保留下文当时的目标编号；博弈候选在 [P3 Part 7 评审](../../../reports/p3-part7-review.md)中重定位。

处理 `_files.txt` 中的 17 篇洛谷题解，产出 5 个候选；其中 3 个补现有手册空白，2 个是博弈论子模板。所有候选代码均用 `g++ -std=c++17 -fsyntax-only` 检查通过，CDQ、线性基、分块另做了样例或随机对拍验证。

| ID | 标题 | 类型 | 目标 | 来源 | 编译 | 推荐 |
|---|---|---|---|---|---|---|
| lg-cdq-02 | CDQ 分治 + 树状数组求三维偏序 | new | new（CDQ 分治） | solutions/luogu/P3810_solution.md | pass | 强烈推荐 |
| lg-basis-01 | 异或线性基（插入 + 最大异或和） | new | new（线性基） | solutions/luogu/P3812_solution.md | pass | 强烈推荐 |
| lg-block-01 | 块内有序的分块（区间 ≥ c 计数 + 单点修改） | addition | 3.8 | solutions/luogu/SP18185_solution.md | pass | 强烈推荐 |
| lg-game-01 | Anti-Nim（SJ 定理）判定 | addition | 5.5 | solutions/luogu/P4279_solution.md | pass | 仅参考 |
| lg-game-02 | Fibonacci Nim 与齐肯多夫表示 | addition | 5.5 | solutions/luogu/P6487_solution.md | pass | 仅参考 |

## 统计

| 项目 | 数量 |
|---|---|
| 处理文件 | 17 |
| 候选 | 5 |
| compile pass | 5 |
| compile fail | 0 |
| compile not-applicable | 0 |
| 跳过 | 12 |

## 跳过

| 文件 | 原因 |
|---|---|
| luogu/P3469_solution.md | `docs/4.3` 已收录同一份完整代码（割点 + 删点连通块计数）；判割点主模板也已覆盖，未重复抽取。 |
| luogu/P4391_solution.md | `docs/6.1` 已收录同一份完整代码；最小周期公式 `L - next[L]` 已在 6.1 的适用场景中提及。 |
| luogu/P4556_solution.md | `docs/3.15` 已收录同一份完整代码，与源题解逐行相同。 |
| luogu/P4782_solution.md | `docs/4.6` 已收录同一份完整代码（链式前向星 Tarjan 2-SAT）。 |
| luogu/P4824_solution.md | `docs/6.1` 已收录同一份完整代码（KMP + 栈删除模式串）。 |
| luogu/P5782_solution.md | `docs/4.6` 已收录同一份完整代码（2-SAT 和平委员会）。 |
| luogu/P5854_solution.md | `docs/3.14` 已收录同一份完整代码（单调栈建笛卡尔树）。 |
| luogu/P5908_solution.md | 只是带深度限制的树上 DFS，代码不足 10 行，且与通用 DFS 写法重复，无独立模板价值。 |
| luogu/P6175_solution.md | `docs/4.2` 已收录同一份完整代码；虽然“最小环”放在“最小生成树”小节下归属可商榷，但代码重复，未再抽取。 |
| luogu/P6453_solution.md | 笛卡尔树建树与 `docs/3.14` 重复；DP 转移与直方图横条模型强绑定，脱离原题后通用性不足。 |
| luogu/P8435_solution.md | `docs/4.3` 已收录同一份完整代码（点双连通分量，边栈实现）。 |
| luogu/P8436_solution.md | `docs/4.3` 已收录同一份完整代码（边双连通分量，找桥后删桥 DFS）。 |

## 说明

- 本批多数文件正是 `docs/` 现有内容的来源，因此跳过率较高；真正的新增点集中在 CDQ、线性基、分块查询/修改这三处。
- `lg-cdq-02` 与 E5 的 `lg-cdq-01` 同属 CDQ 小节，但后者面向动态逆序对、带事件权值；本候选覆盖带重复三元组的三维偏序模板，二者可并存或在汇总阶段二选一。
- `SP18185` 源题解的 `query()` 在“两端同块”分支有下标 bug（从 1 而不是 `l` 开始扫），候选 `lg-block-01` 已修复并在正文注明；如果后续直接引用源题解代码，需要小心这一点。
- `P6453` 的“直方图按高度分层、每个笛卡尔树结点贡献 `(h[u]-h[fa]) * siz[u]` 个格子”是很好的建模结论，但代码层面与 3.14 重合较多；若后续要补“笛卡尔树上的树形 DP”，建议另开新节，而不是塞进 3.14。
- `P4279`、`P6487` 的整题代码已在 `docs/5.5` 的“完整提交代码”里，但正文主模板仍是普通 Nim；本批把两者提取成 `antiNimWin()` / `fibNimFirstMove()` 两个可直接调用的子模板，推荐级别按“仅参考”处理。
- `P6175` 的最小环代码目前在 `docs/4.2`（最小生成树）下，若后续整理章节，建议迁到 4.1 最短路径或单开“最小环”小节。
- 编译环境：`g++ (x86_64-w64-mingw32) 14.2.0`，命令 `g++ -std=c++17 -fsyntax-only`；临时 harness 放在系统临时目录，未写入项目目录。
