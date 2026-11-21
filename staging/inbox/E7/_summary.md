# 批次 E7 摘要

处理文件 20 篇，产出候选 5 个。5 个候选均能独立编译（`g++ -std=c++17 -fsyntax-only`，并额外通过最小功能测试），无 `fail`、无 `not-applicable`。

| ID | 标题 | 类型 | 目标 | 来源 | 编译 | 推荐 |
|---|---|---|---|---|---|---|
| ct-seg-01 | 线段树：区间赋值、区间和与第 k 个空位 | addition | 3.10 | hdu/hdu4614_solution.md | pass | 强烈推荐 |
| ct-dsu-01 | 并查集（按大小合并 + 路径压缩 + 连通块代表） | new | new（并查集） | icpc_2025_henan/C_solution.md | pass | 强烈推荐 |
| ct-topo-01 | 小根堆拓扑排序（字典序最小拓扑序 / 判环） | new | new（拓扑排序） | icpc_2026_online_ver1/C_solution.md | pass | 强烈推荐 |
| ct-trie-01 | 整数序列 Trie（差分序列 + 分隔符编码） | variant | 6.2 | nowcoder/nowcoder_pt1_solution.md | pass | 可替代 |
| ct-bit-01 | 按位贪心：掩码子立方体取最小可行值与最小可行掩码 | new | new（位运算技巧） | nowcoder_summer_holiday_competition7/A_solution.md | pass | 仅参考 |

## 跳过

| 文件 | 原因 |
|---|---|
| ccpc_2025_invitation_zhengzhou/G_solution.md | 按 `n mod 3` 拼树的构造题，结构完全由题目约束决定。 |
| ccpc_2025_invitation_zhengzhou/M_solution.md | 仅递归 DFS 数连通块，属基础遍历，无特殊写法；`m-n+2c-1` 公式也是题目特定。 |
| icpc_2024_online_ver2/I_solution.md | 32 位“奇怪二进制分解”构造，强依赖题目定义与输出格式。 |
| icpc_2025_henan/B_solution.md | “不超过 n 的最大全 1 数”可用一行公式表达，过于简单；来源还是循环枚举，不单独成板。 |
| icpc_2025_henan/L_solution.md | 文本编辑器模拟，按键语义与光标移动全部绑定题意。 |
| icpc_2025_online_ver2/C_solution.md | 3 人分工的 Hall 条件化闭式，题目特定。 |
| icpc_2026_online_ver1/A_solution.md | 逆向扫描求截止时刻 + 正序栈重建，强绑定记录/栈语义。 |
| icpc_2026_online_ver1/L_solution.md | Trie 按深度维护最大 cnt 并做单点修正，绑定 LCP 求和；通用 Trie 已有 6.2，序列前缀变体见 ct-trie-01。 |
| icpc_2026_online_ver2/K_solution.md | 按互补值分组 + Hall 逐步枚举，题目特定。 |
| nowcoder_summer_holiday_competition3/G_solution.md | 二维差分模板已在 docs 1.5；按值压缩行极值的前后缀部分是题目特定。 |
| nowcoder_summer_holiday_competition4/B_solution.md | 二次剩余同余构造，依赖题目的对称化技巧。 |
| nowcoder_summer_holiday_competition6/G_solution.md | 图上博弈的阈值 BFS，传播规则（两个已验证邻居才继续）题目特定。 |
| nowcoder_summer_holiday_competition7/K_solution.md | 缩写逐轮细化模拟，题目特定。 |
| nowcoder_summer_holiday_competition7/L_solution.md | CRT 视角的计数推导，没有可复用的 CRT 代码；公式题目特定。 |
| original_problems/U746948_solution.md | 滚动数组 DP，状态与食堂开放窗口规则绑定。 |

## 说明

- **去重**：`hdu4614` 的线段树与 docs 3.10 同属区间赋值线段树，但新增了“第 k 个 0”的顺序统计查询，因此保留为 `addition`，不是重复模板。`nowcoder_pt1` 的 Trie 与 docs 6.2 同属前缀计数，但解决了“大整数/负数序列”的编码问题，保留为 `variant`。
- **未单独成板的公共写法**：`ccpc M` 的递归 DFS、`henan B` 的最大全 1 数、`nowcoder3 G` 的二维差分都太基础或已在 docs 中存在，写进跳过表。
- **编译**：每个候选的“代码”块都单独抽出，加最小 `main()` 后用 `g++ -std=c++17 -fsyntax-only` 检查；另外对线段树 `kthZero`、并查集代表元、拓扑排序字典序、差分 Trie 前缀计数、`minAtLeast` 边界做了断言测试。
