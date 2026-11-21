# P2 强烈推荐清单

> 共 21 个候选。完整列表见 `staging/INDEX.md`。

| 采用 | ID | 标题 | 目标 | 来源 | 备注 |
|---|---|---|---|---|---|
| [ ] | [lg-block-01](snippets/part3/sec3.8-分块/lg-block-01.md) | 块内有序的分块（区间 ≥ c 计数 + 单点修改） | 3.8 分块 | `solutions/luogu/SP18185_solution.md` | 每块维护一份有序副本，支持区间内值不小于 c 的元素计数和单点修改。 |
| [ ] | [ct-seg-01](snippets/part3/sec3.10-线段树（动态开点+区间修改）/ct-seg-01.md) | 线段树：区间赋值、区间和与第 k 个空位 | 3.10 线段树（动态开点 + 区间修改） | `solutions/hdu/hdu4614_solution.md` | 维护 0/1 序列的区间覆盖与区间和，并支持从某位置起查找第 k 个 0，适合插花、分房、座位分配等模型。 |
| [ ] | [cf-prime-01](snippets/part5/sec5.1-素数判定：试除法/cf-prime-01.md) | 试除法求不同质因子 | 5.1 素数判定：试除法 | `solutions/codeforces/cf2267C_solution.md` | 用试除法在 O(sqrt(x)) 内返回 x 的所有不同质因子，是 5.1 素数判定的自然扩展。 |
| [ ] | [ot-trie-01](snippets/part6/sec6.2-Trie树/ot-trie-01.md) | 0-1 Trie 求最大异或对 | 6.2 Trie 树 | `solutions/leetcode/leetcode421_solution.md` | 把非负整数按二进制插入 0-1 Trie，从高位到低位贪心寻找与 x 异或最大的数。 |
| [ ] | [cf-bit-01](snippets/new/位运算技巧/cf-bit-01.md) | 区间按位或的 O(1) 闭式 | new: 位运算技巧 | `solutions/codeforces/cf2261B_solution.md` | 用最高不同位 k 直接算出 [l, r] 所有整数的按位或：r \| ((1 << (k + 1)) - 1)。 |
| [ ] | [cf-bitlcs-01](snippets/new/位并行LCS/cf-bitlcs-01.md) | 位并行 LCS（多字 bitset 优化） | new: 位并行 LCS | `solutions/codeforces/gym102307C_solution.md` | 把 LCS 的一行 DP 压成二进制差分向量，用三行位运算做到 O(nm/64)，支持长度超过 64 的串。 |
| [ ] | [cf-comb-01](snippets/new/组合数（阶乘逆元）/cf-comb-01.md) | 组合数预处理（阶乘 + 阶乘逆元） | new: 组合数（阶乘逆元） | `solutions/codeforces/gym106235A_solution.md` | 模质数下的阶乘与阶乘逆元预处理，O(1) 求 C(n,k)。 |
| [ ] | [cf-divblock-01](snippets/new/整除分块/cf-divblock-01.md) | 整除分块（数论分块）枚举 | new: 整除分块 | `solutions/codeforces/gym101059D_solution.md` | 把 floor(n/i) 相同的 i 合并成一段 [l,r]，在 O(sqrt n) 段内完成求和或计数。 |
| [ ] | [cf-greedy-01](snippets/new/贪心/cf-greedy-01.md) | Moore–Hodgson 反悔贪心（截止时间调度） | new: 贪心 | `solutions/codeforces/gym101047F_solution.md` | 按截止时间排序，用大根堆维护已选任务耗时，超时即弹出最大耗时，O(n log n) 求最多按时完成的任务数。 |
| [ ] | [cf-matrix-01](snippets/new/矩阵快速幂/cf-matrix-01.md) | 矩阵快速幂（vector 版） | new: 矩阵快速幂 | `solutions/codeforces/gym105109D_solution.md` | 方阵乘法与快速幂，支持任意模数，用于常系数线性递推和路径计数。 |
| [ ] | [cf-threshold-01](snippets/new/二分阈值（第k大-前k大之和）/cf-threshold-01.md) | 二分阈值求前 k 大之和 | new: 二分阈值（第 k 大 / 前 k 大之和） | `solutions/codeforces/gym106733F_solution.md` | 通过二分第 k 大的值，把“取前 k 大之和”转化为 count_ge 与 sum_ge 两次查询。 |
| [ ] | [ct-dsu-01](snippets/new/并查集/ct-dsu-01.md) | 并查集（按大小合并 + 路径压缩 + 连通块代表） | new: 并查集 | `solutions/icpc_2025_henan/C_solution.md` | 带连通块大小、连通块个数和稳定代表元的并查集，便于按连通块分组统计。 |
| [ ] | [ct-topo-01](snippets/new/拓扑排序/ct-topo-01.md) | 小根堆拓扑排序（字典序最小拓扑序 / 判环） | new: 拓扑排序 | `solutions/icpc_2026_online_ver1/C_solution.md` | 用优先队列每次取最小编号点的 Kahn 拓扑排序，返回字典序最小拓扑序，并用出队点数判环。 |
| [ ] | [lg-basis-01](snippets/new/线性基/lg-basis-01.md) | 异或线性基（插入 + 最大异或和） | new: 线性基 | `solutions/luogu/P3812_solution.md` | 维护一组最高位互不相同的基向量，支持插入整数并查询任意子集的最大异或和。 |
| [ ] | [lg-cdq-01](snippets/new/CDQ分治/lg-cdq-01.md) | CDQ 分治 + 树状数组（动态逆序对 / 三维偏序） | new: CDQ 分治 | `solutions/luogu/P3157_solution.md` | 按时间分治、归并时按位置排序并用树状数组统计值维，支持插入/删除事件的逆序对贡献累计。 |
| [ ] | [lg-cdq-02](snippets/new/CDQ分治/lg-cdq-02.md) | CDQ 分治 + 树状数组求三维偏序 | new: CDQ 分治 | `solutions/luogu/P3810_solution.md` | 按第一维排序后 CDQ 分治，归并第二维并用树状数组维护第三维，统计三维偏序并处理重复三元组。 |
| [ ] | [lg-dsu-01](snippets/new/并查集/lg-dsu-01.md) | 扩展域并查集（敌人并查集 / 二染色约束） | new: 并查集 | `solutions/luogu/P1525_solution.md` | 用 2n 个扩展域维护“两点必须不同集合”的约束，冲突时立即返回 false，可做敌人并查集与二分图判定。 |
| [ ] | [lg-intervaldp-01](snippets/new/区间DP/lg-intervaldp-01.md) | 区间 DP：最少插入次数构造回文串 | new: 区间 DP | `solutions/luogu/P1435_solution.md` | 按区间长度从小到大 DP，求把字符串变成回文串的最少插入字符数，兼可求最长回文子序列。 |
| [ ] | [lg-treecenter-01](snippets/new/树的重心/lg-treecenter-01.md) | 树的重心（含到所有点的距离和） | new: 树的重心 | `solutions/luogu/P1395_solution.md` | 一次 DFS 求子树大小并找出重心（并列取编号最小），可同时求重心到所有点的距离和。 |
| [ ] | [ot-inv-01](snippets/new/同余与逆元/ot-inv-01.md) | 线性逆元表与调和数前缀 | new: 同余与逆元 | `solutions/atcoder/agc_028B_solution.md` | O(n) 递推 1..n 的模逆元，并顺带得到调和数前缀和，用于含 1/i 的期望与计数题。 |
| [ ] | [ot-scan-01](snippets/new/扫描线/ot-scan-01.md) | 区间最大重叠（扫描线 + 小根堆） | new: 扫描线 | `solutions/greedy_tuition/1_solution.md` | 按左端点扫描、堆维护未结束线段的右端点，求同一位置被最多多少条线段覆盖。 |
