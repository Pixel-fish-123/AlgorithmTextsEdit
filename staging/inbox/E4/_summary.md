# 批次 E4 摘要

处理文件 17 篇，产出候选 4 个。本批以 gym 题为主，题目特定构造/博弈较多，只保留可脱离原题使用的模板。

| ID | 标题 | 类型 | 目标 | 来源 | 编译 | 推荐 |
|---|---|---|---|---|---|---|
| cf-threshold-01 | 二分阈值求前 k 大之和 | new | new（二分阈值） | solutions/codeforces/gym106733F_solution.md | pass | 强烈推荐 |
| cf-interval-01 | 覆盖每个位置的最远区间（单调队列）与差分补缺 | addition | 3.6 | solutions/codeforces/gym106764H_solution.md | pass | 可替代 |
| cf-statehash-01 | 随机权值哈希维护排列状态 | new | new（随机化哈希） | solutions/codeforces/gym106788B_solution.md | pass | 可替代 |
| cf-lehmer-01 | 树状数组求排列的逆序向量（Lehmer 码） | addition | 3.11 | solutions/codeforces/gym106785F_solution.md | pass | 可替代 |

## 跳过

| 文件 | 原因 |
|---|---|
| codeforces/gym106744G_solution.md | 用 1..K 面额凑 N 的具体构造，只有题目特定的取余数流程，没有可复用接口。 |
| codeforces/gym106760D_solution.md | 构造原图的平方 G²（距离恰为 2 的点对连边），依赖题目“最短路减半”的要求，通用性低。 |
| codeforces/gym106782D_solution.md | 满二叉树先序遍历构造答案序列，完全由题目状态模型决定。 |
| codeforces/gym106782J_solution.md | 后缀和公式 2Σceil(suf_i/c) 只有 5 行，属于单题推导，不足以独立成板子；思路可并入 1.5 的说明。 |
| codeforces/gym106785G_solution.md | 判断包围盒四个极值角点是否同时存在，题目特定。 |
| codeforces/gym106795D_solution.md | 模 3 不变量 + 同色合并的博弈构造，题目特定。 |
| codeforces/gym106796I_solution.md | 模 5 余数分类的贪心，收益分组规则完全由题面四舍五入方式决定。 |
| codeforces/gym106797B_solution.md | 树上烟花覆盖贪心依赖 p_i < i 的拓扑序和根节点兜底，通用化收益低。 |
| codeforces/gym106802F_solution.md | 交互题随机试探 + 最后单雷交集定位，题目特定交互协议。 |
| codeforces/gym106806D_solution.md | 排序后检查“最长边不超过其余边之和”，仅 5 行判定，作为附录价值也偏低。 |
| codeforces/gym106806E_solution.md | KMP 最小周期判定与 docs/6.1 的 P4391 模板完全重复，`n - next[n]` 已覆盖。 |
| codeforces/gym106821H_solution.md | MEX 单调性与自由步数奇偶的博弈分析，题目特定。 |
| codeforces/gym106825D_solution.md | 二分 + 保质期贪心的 check 函数高度依赖“汤/饺子”两类物品，无法抽出通用判定。 |

## 去重说明

- `gym106785F` 里的树状数组结构体与 `docs/3.11` 的区间加/区间和版本功能重叠，只保留其“排列逆序向量（Lehmer 码）”应用，作为 3.11 的点加 + 前缀和补充。
- `gym106806E` 的 KMP `next` 数组写法与 docs/6.1 已有模板逐字相同，直接跳过。
- `gym106733F` 的 `__int128` 输出已并入 `cf-threshold-01` 的代码块，不再单列候选。
