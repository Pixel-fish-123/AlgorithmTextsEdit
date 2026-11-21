# 批次 E2 摘要

| ID | 标题 | 类型 | 目标 | 来源 | 编译 | 推荐 |
|---|---|---|---|---|---|---|
| cf-mobius-01 | 莫比乌斯函数筛法与无平方因子数计数 | new | new 莫比乌斯反演 | codeforces/gym101055C | pass | 可替代 |
| cf-bitlcs-01 | 位并行 LCS（多字 bitset 优化） | new | new 位并行 LCS | codeforces/gym102307C | pass | 强烈推荐 |
| cf-bitset-01 | bitset 0/1 背包与最近可达和 | new | new bitset 优化背包 | codeforces/gym103577L | pass | 可替代 |
| cf-divblock-01 | 整除分块（数论分块）枚举 | new | new 整除分块 | codeforces/gym101059D | pass | 强烈推荐 |
| cf-euler-01 | 补边使无向图存在欧拉回路（奇度点配对） | new | new 欧拉回路与欧拉路径 | codeforces/gym101879C | pass | 可替代 |
| cf-euler-02 | 树的欧拉环游（MST 2-近似 TSP 回路） | appendix | new 欧拉回路与欧拉路径 | codeforces/gym104518F | pass | 仅参考 |
| cf-circular-01 | 环形数组同值最大间距（倍长扫描） | appendix | new 环形数组技巧 | codeforces/gym101059B | pass | 仅参考 |

## 跳过

| 文件 | 原因 |
|---|---|
| codeforces/gym101061F_solution.md | 线性 DP 的状态“当前差值绝对值 + 历史最大差”是题目特定建模，换题后状态定义完全不同。 |
| codeforces/gym101064F_solution.md | 约瑟夫变形模拟，答案计算依赖“交替报警、报警者回队尾”的题目规则，属于题目特定模拟。 |
| codeforces/gym101915G_solution.md | 按边权把参数 x 划分成树上区间再离线双指针，依赖“走小于 x 的最大边”这一题目规则，通用性低。 |
| codeforces/gym102307K_solution.md | 斐波那契相邻项求和、gcd 恒等式和闭式公式，是题目特定数学结论，不是模板。 |
| codeforces/gym102319E_solution.md | 交互题，用“合数因子个数”作探针的删点构造，完全依赖本题交互器语义。 |
| codeforces/gym102365C_solution.md | 交互题，利用“离根最远点必为叶子”找叶子，是题目特定交互策略。 |
| codeforces/gym102829I_solution.md | 阶乘/逆元/组合数预处理与 E3 已抽取的 `cf-comb-01` 基本重复；本批不再重复出候选，仅保留该题的公式推导在原题解中。 |
| codeforces/gym103414B_solution.md | 交互题，在封锁区间限制下用前缀和逐个还原数组，属于题目特定构造。 |
| codeforces/gym104012E_solution.md | 行列独立计数，依赖三角形朝向和相邻格限制，是题目特定组合计数。 |
| codeforces/gym104333A_solution.md | 按位统计异或贡献再乘排列对称因子，是题目特定公式推导。 |
| codeforces/gym104381L_solution.md | 状态最短路（点 + 已走积雪边数），转移代价 `w * k` 依赖题目“疲惫值”规则；SPFA 框架已在 4.1，状态设计不可直接复用。 |

## 说明

- `gym101059D` 同时包含树状数组、莫队奇偶排序和整除分块；前两者分别与 `docs/` 的 3.11、3.9 重复，本批次只抽取整除分块。
- `gym102829I` 的快速幂与组合数预处理和 E3 的 `cf-comb-01` 重复；为满足“同一算法最多 1–2 个变体”和避免跨批次 ID 冲突，本批直接跳过，调用 E3 的版本即可。
- `gym103577L` 的树形 DP 部分依赖“每次给点集加 x、最小化总和”的题目约束，未抽取；只保留可复用的 bitset 子集和与 `nextGE`。
- `gym101879C` 与 `gym104518F` 都属于欧拉回路主题，但一个是“补可选边使图欧拉化”，一个是“在 MST 上构造 2-近似回路”，互为补充，保留为两个候选。
- 所有候选都用 `g++ -std=c++17 -fsyntax-only` 检查，并额外编译运行了随机/边界对拍；临时检查文件已清理，未写入 `docs/`。
