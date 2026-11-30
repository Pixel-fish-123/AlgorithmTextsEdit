# 候选板子看板

> 共 45 个候选；原始产物在 `staging/inbox/`，去重后文件在 `staging/snippets/`。

## 使用方式

- 在“采用”列把 `[ ]` 改成 `[x]` 表示采用；“不采用”表示候选初筛未选中，保留来源参考。也可在候选文件中修改 `status`；`tools/review.py` 尚未实现。
- ID 可直接点开。合并前查阅候选正文与 [P2 历史审计](../reports/snippet-audit.md)。
- 推荐等级：强烈推荐 / 可替代 / 仅参考 / 不建议。
- 编译列保留 P2 记录。Part 7 的本地复验见下方整理记录；P3 全部完成后按[统一评审清单](../reports/p3-part7-review.md#p3-完成后的统一评审)评审正式板子。

## 统计

- 候选：45
- P3：待筛选 43，初筛不采用 2（[Part 7 整理记录](../reports/p3-part7-review.md)）
- 强烈推荐：21
- 可替代：14
- 仅参考：10
- 不建议：0
- 代码编译 pass：45
- not-applicable：0
- fail：0

## 新增章节候选

| 建议章节 | 候选 |
|---|---|
| CDQ 分治 | `lg-cdq-01`, `lg-cdq-02` |
| bitset 优化背包 | `cf-bitset-01` |
| 二分阈值（第 k 大 / 前 k 大之和） | `cf-threshold-01` |
| 位并行 LCS | `cf-bitlcs-01` |
| 位运算技巧 | `cf-bit-01`, `cf-bit-02`, `ct-bit-01` |
| 区间 DP | `lg-intervaldp-01` |
| 同余与逆元 | `ot-inv-01` |
| 并查集 | `ct-dsu-01`, `lg-dsu-01` |
| 扫描线 | `ot-scan-01` |
| 拓扑排序 | `ct-topo-01` |
| 整除分块 | `cf-divblock-01` |
| 最大子段和（Kadane） | `lg-kadane-01` |
| 树上差分（异或 / 奇偶） | `cf-treexr-01` |
| 树的重心 | `lg-treecenter-01` |
| 欧拉回路与欧拉路径 | `cf-euler-01`, `cf-euler-02` |
| 状压 DP | `cf-bitdp-01` |
| 环形数组技巧 | `cf-circular-01` |
| 矩阵快速幂 | `cf-matrix-01` |
| 线性基 | `lg-basis-01` |
| 组合数（阶乘逆元） | `cf-comb-01` |
| 莫比乌斯反演 | `cf-mobius-01` |
| 贪心 | `cf-greedy-01`, `ot-greedy-01` |
| 随机化 | `cf-random-01` |
| 随机化哈希（状态哈希） | `cf-statehash-01` |

## 候选列表

| 采用 | ID | 标题 | 类型 | 目标 | 来源 | 复杂度 | 编译 | 推荐 | 备注 |
|---|---|---|---|---|---|---|---|---|---|
| [ ] | [cf-interval-01](snippets/part3/sec3.6-单调队列/cf-interval-01.md) | 覆盖每个位置的最远区间（单调队列）与差分补缺 | addition | 3.6 单调队列 | `solutions/codeforces/gym106764H_solution.md` | O(n) | pass | 可替代 | 用单调队列预处理每个位置被覆盖区间的最右右端点，再用差分数组按缺口贪心加覆盖。 |
| [ ] | [ot-huffman-01](snippets/part3/sec3.7-哈夫曼树-哈夫曼编码/ot-huffman-01.md) | 双队列线性哈夫曼合并 | variant | 3.7 哈夫曼树 / 哈夫曼编码 | `solutions/greedy_tuition/3_solution.md` | O(n + V)，V 为权值值域 | pass | 可替代 | 权值桶排序后用“原序列 + 新合并序列”两个单调队列 O(1) 取最小两堆，求最小合并代价。 |
| [ ] | [lg-block-01](snippets/part3/sec3.8-分块/lg-block-01.md) | 块内有序的分块（区间 ≥ c 计数 + 单点修改） | addition | 3.8 分块 | `solutions/luogu/SP18185_solution.md` | 建块 O(n log √n)，单次查询/修改 O(√n log √n) | pass | 强烈推荐 | 每块维护一份有序副本，支持区间内值不小于 c 的元素计数和单点修改。 |
| [ ] | [ct-seg-01](snippets/part3/sec3.10-线段树（区间赋值+区间加法）/ct-seg-01.md) | 线段树：区间赋值、区间和与第 k 个空位 | addition | 3.10 线段树（区间赋值 + 区间加法） | `solutions/hdu/hdu4614_solution.md` | 建树 O(n)，区间赋值/查询 O(log n)，kthZero O(log^2 n) | pass | 强烈推荐 | 维护 0/1 序列的区间覆盖与区间和，并支持从某位置起查找第 k 个 0，适合插花、分房、座位分配等模型。 |
| [ ] | [ot-seg-01](snippets/part3/sec3.10-线段树（区间赋值+区间加法）/ot-seg-01.md) | 区间赋值 + 区间最大值线段树 | addition | 3.10 线段树（区间赋值 + 区间加法） | `solutions/leetcode/leetcode699_solution.md` | 初始化 O(n)，每次赋值或查询 O(log n) | pass | 可替代 | 带赋值懒标记的线段树，支持区间整体覆盖与区间最大值查询，常配合端点离散化处理落块/天际线。 |
| [ ] | [cf-lehmer-01](snippets/part3/sec3.11-树状数组/cf-lehmer-01.md) | 树状数组求排列的逆序向量（Lehmer 码） | addition | 3.11 树状数组 | `solutions/codeforces/gym106785F_solution.md` | O(n log n) | pass | 可替代 | 用点加 + 前缀和的树状数组，求排列中每个元素左侧比它小的元素个数。 |
| [ ] | [lg-lca-01](snippets/part3/sec3.12-最近公共祖先（LCA，倍增）/lg-lca-01.md) | 最近公共祖先（Tarjan 离线 + 并查集） | variant | 3.12 最近公共祖先（LCA，倍增） | `solutions/luogu/P3379(tarjan)_solution.md` | O((n + q) α(n)) | pass | 可替代 | 把询问挂在两端点，DFS 后序回溯时用并查集合并子树，离线求出所有 LCA。 |
| [ ] | [cf-cart-01](snippets/part3/sec3.14-笛卡尔树/cf-cart-01.md) | 笛卡尔树单调栈建树（最左极值 / 支持重复值） | variant | 3.14 笛卡尔树 | `solutions/codeforces/cf1748E_solution.md` | O(n) | pass | 仅参考 | 用单调栈 O(n) 建笛卡尔树，比较符取严格不等号时相等元素保留最左者为祖先，可切换最左最大值/最左最小值语义。 |
| [ ] | [cf-dijkstra-01](snippets/part4/sec4.1-单源最短路径/cf-dijkstra-01.md) | 最大值 Dijkstra（最大瓶颈路 / 最晚出发时间） | variant | 4.1 单源最短路径 | `solutions/codeforces/gym106728F_solution.md` | O((n + m) log n)，空间 O(n + m) | pass | 可替代 | 把 Dijkstra 的松弛改成 max/min，求最大瓶颈路或最晚出发时间。 |
| [ ] | [cf-prime-01](snippets/part5/sec5.1-素数判定：试除法/cf-prime-01.md) | 试除法求不同质因子 | addition | 5.1 素数判定：试除法 | `solutions/codeforces/cf2267C_solution.md` | O(sqrt(x)) | pass | 强烈推荐 | 用试除法在 O(sqrt(x)) 内返回 x 的所有不同质因子，是 5.1 素数判定的自然扩展。 |
| [ ] | [ot-kmp-01](snippets/part6/sec6.1-前缀函数与KMP算法/ot-kmp-01.md) | 任意整数序列上的 KMP（匹配后显式回退） | addition | 6.1 前缀函数与 KMP 算法 | `solutions/leetcode/leetcode572_solution.md` | O(n + m) | pass | 可替代 | 把 KMP 写成 vector<T> 版本，匹配成功后显式回退，并可用于树的先序哨兵序列做子树匹配。 |
| [ ] | [ot-trie-01](snippets/part6/sec6.2-Trie树/ot-trie-01.md) | 0-1 Trie 求最大异或对 | addition | 6.2 Trie 树 | `solutions/leetcode/leetcode421_solution.md` | O(nB)，B 为二进制位数（int 取 31） | pass | 强烈推荐 | 把非负整数按二进制插入 0-1 Trie，从高位到低位贪心寻找与 x 异或最大的数。 |
| [ ] | [ct-trie-01](snippets/part6/sec6.2-Trie树/ct-trie-01.md) | 整数序列 Trie（差分序列 + 分隔符编码） | variant | 6.2 Trie 树 | `solutions/nowcoder/nowcoder_pt1_solution.md` | O(C·(Σ\|a\|+Σ\|b\|))，C 为单个差值的编码长度；空间 O(C·Σ\|a\|) | pass | 可替代 | 把整数序列的相邻差分编码成 12 字符集后建 Trie，统计有多少序列以给定序列的差分为前缀。 |
| 不采用 | [lg-game-01](snippets/part7/sec7.2-Nim与Anti-Nim/lg-game-01.md) | Anti-Nim（SJ 定理）判定 | addition | 7.2 Nim 与 Anti-Nim | `solutions/luogu/P4279_solution.md` | O(n) | pass | 仅参考 | 采用路线模板，覆盖零堆和反常终态。 |
| 不采用 | [lg-game-02](snippets/part7/sec7.4-FibonacciNim（斐波那契博弈）/lg-game-02.md) | Fibonacci Nim 与齐肯多夫表示 | addition | 7.4 Fibonacci Nim（斐波那契博弈） | `solutions/luogu/P6487_solution.md` | O(log_φ n) | pass | 仅参考 | 采用路线模板，区分当前上限并防止加法溢出。 |
| [ ] | [cf-bit-01](snippets/new/位运算技巧/cf-bit-01.md) | 区间按位或的 O(1) 闭式 | new | new: 位运算技巧 | `solutions/codeforces/cf2261B_solution.md` | O(1) | pass | 强烈推荐 | 用最高不同位 k 直接算出 [l, r] 所有整数的按位或：r \| ((1 << (k + 1)) - 1)。 |
| [ ] | [cf-bitlcs-01](snippets/new/位并行LCS/cf-bitlcs-01.md) | 位并行 LCS（多字 bitset 优化） | new | new: 位并行 LCS | `solutions/codeforces/gym102307C_solution.md` | O(n * ceil(m / 64)) 时间，O(sigma * ceil(m / 64)) 空间 | pass | 强烈推荐 | 把 LCS 的一行 DP 压成二进制差分向量，用三行位运算做到 O(nm/64)，支持长度超过 64 的串。 |
| [ ] | [cf-comb-01](snippets/new/组合数（阶乘逆元）/cf-comb-01.md) | 组合数预处理（阶乘 + 阶乘逆元） | new | new: 组合数（阶乘逆元） | `solutions/codeforces/gym106235A_solution.md` | 预处理 O(n)，单次询问 O(1)，空间 O(n) | pass | 强烈推荐 | 模质数下的阶乘与阶乘逆元预处理，O(1) 求 C(n,k)。 |
| [ ] | [cf-divblock-01](snippets/new/整除分块/cf-divblock-01.md) | 整除分块（数论分块）枚举 | new | new: 整除分块 | `solutions/codeforces/gym101059D_solution.md` | O(sqrt n) 段 | pass | 强烈推荐 | 把 floor(n/i) 相同的 i 合并成一段 [l,r]，在 O(sqrt n) 段内完成求和或计数。 |
| [ ] | [cf-greedy-01](snippets/new/贪心/cf-greedy-01.md) | Moore–Hodgson 反悔贪心（截止时间调度） | new | new: 贪心 | `solutions/codeforces/gym101047F_solution.md` | O(n log n) | pass | 强烈推荐 | 按截止时间排序，用大根堆维护已选任务耗时，超时即弹出最大耗时，O(n log n) 求最多按时完成的任务数。 |
| [ ] | [cf-matrix-01](snippets/new/矩阵快速幂/cf-matrix-01.md) | 矩阵快速幂（vector 版） | new | new: 矩阵快速幂 | `solutions/codeforces/gym105109D_solution.md` | O(n^3 log e)，空间 O(n^2) | pass | 强烈推荐 | 方阵乘法与快速幂，支持任意模数，用于常系数线性递推和路径计数。 |
| [ ] | [cf-threshold-01](snippets/new/二分阈值（第k大-前k大之和）/cf-threshold-01.md) | 二分阈值求前 k 大之和 | new | new: 二分阈值（第 k 大 / 前 k 大之和） | `solutions/codeforces/gym106733F_solution.md` | O(log V * (T_count + T_sum))，V 为值域 | pass | 强烈推荐 | 通过二分第 k 大的值，把“取前 k 大之和”转化为 count_ge 与 sum_ge 两次查询。 |
| [ ] | [ct-dsu-01](snippets/new/并查集/ct-dsu-01.md) | 并查集（按大小合并 + 路径压缩 + 连通块代表） | new | new: 并查集 | `solutions/icpc_2025_henan/C_solution.md` | 单次合并/查询均摊 O(α(n))，空间 O(n) | pass | 强烈推荐 | 带连通块大小、连通块个数和稳定代表元的并查集，便于按连通块分组统计。 |
| [ ] | [ct-topo-01](snippets/new/拓扑排序/ct-topo-01.md) | 小根堆拓扑排序（字典序最小拓扑序 / 判环） | new | new: 拓扑排序 | `solutions/icpc_2026_online_ver1/C_solution.md` | O((n + m) log n)，空间 O(n + m) | pass | 强烈推荐 | 用优先队列每次取最小编号点的 Kahn 拓扑排序，返回字典序最小拓扑序，并用出队点数判环。 |
| [ ] | [lg-basis-01](snippets/new/线性基/lg-basis-01.md) | 异或线性基（插入 + 最大异或和） | new | new: 线性基 | `solutions/luogu/P3812_solution.md` | 单次插入 O(log V)，查询最大异或和 O(log V) | pass | 强烈推荐 | 维护一组最高位互不相同的基向量，支持插入整数并查询任意子集的最大异或和。 |
| [ ] | [lg-cdq-01](snippets/new/CDQ分治/lg-cdq-01.md) | CDQ 分治 + 树状数组（动态逆序对 / 三维偏序） | new | new: CDQ 分治 | `solutions/luogu/P3157_solution.md` | O((n + m) log^2(n + m))（每层归并排序 + 树状数组各一个 log；值域为 V 时树状数组部分为 log V） | pass | 强烈推荐 | 按时间分治、归并时按位置排序并用树状数组统计值维，支持插入/删除事件的逆序对贡献累计。 |
| [ ] | [lg-cdq-02](snippets/new/CDQ分治/lg-cdq-02.md) | CDQ 分治 + 树状数组求三维偏序 | new | new: CDQ 分治 | `solutions/luogu/P3810_solution.md` | O(n log^2 n) | pass | 强烈推荐 | 按第一维排序后 CDQ 分治，归并第二维并用树状数组维护第三维，统计三维偏序并处理重复三元组。 |
| [ ] | [lg-dsu-01](snippets/new/并查集/lg-dsu-01.md) | 扩展域并查集（敌人并查集 / 二染色约束） | new | new: 并查集 | `solutions/luogu/P1525_solution.md` | O((n + m) α(n))（不含排序） | pass | 强烈推荐 | 用 2n 个扩展域维护“两点必须不同集合”的约束，冲突时立即返回 false，可做敌人并查集与二分图判定。 |
| [ ] | [lg-intervaldp-01](snippets/new/区间DP/lg-intervaldp-01.md) | 区间 DP：最少插入次数构造回文串 | new | new: 区间 DP | `solutions/luogu/P1435_solution.md` | O(n^2) 时间，O(n^2) 空间 | pass | 强烈推荐 | 按区间长度从小到大 DP，求把字符串变成回文串的最少插入字符数，兼可求最长回文子序列。 |
| [ ] | [lg-treecenter-01](snippets/new/树的重心/lg-treecenter-01.md) | 树的重心（含到所有点的距离和） | new | new: 树的重心 | `solutions/luogu/P1395_solution.md` | O(n) 时间，O(n) 空间 | pass | 强烈推荐 | 一次 DFS 求子树大小并找出重心（并列取编号最小），可同时求重心到所有点的距离和。 |
| [ ] | [ot-inv-01](snippets/new/同余与逆元/ot-inv-01.md) | 线性逆元表与调和数前缀 | new | new: 同余与逆元 | `solutions/atcoder/agc_028B_solution.md` | O(n) 预处理，O(1) 查询 | pass | 强烈推荐 | O(n) 递推 1..n 的模逆元，并顺带得到调和数前缀和，用于含 1/i 的期望与计数题。 |
| [ ] | [ot-scan-01](snippets/new/扫描线/ot-scan-01.md) | 区间最大重叠（扫描线 + 小根堆） | new | new: 扫描线 | `solutions/greedy_tuition/1_solution.md` | O(n log n) | pass | 强烈推荐 | 按左端点扫描、堆维护未结束线段的右端点，求同一位置被最多多少条线段覆盖。 |
| [ ] | [cf-bitdp-01](snippets/new/状压DP/cf-bitdp-01.md) | 状压 DP 统计拓扑序（线性扩展）数量 | new | new: 状压 DP | `solutions/codeforces/gym106235B_solution.md` | O(n 2^n)，空间 O(2^n) | pass | 可替代 | 用子集 DP 统计偏序集 / DAG 的线性扩展数，即合法拓扑序个数。 |
| [ ] | [cf-bitset-01](snippets/new/bitset优化背包/cf-bitset-01.md) | bitset 0/1 背包与最近可达和 | new | new: bitset 优化背包 | `solutions/codeforces/gym103577L_solution.md` | 加入 O(MAXS / 64)，nextGE O(MAXS)，单次查询 O(1) | pass | 可替代 | 用 bitset 的 dp \|= dp << v 做 0/1 子集和，并预处理不小于 i 的最小可达和。 |
| [ ] | [cf-euler-01](snippets/new/欧拉回路与欧拉路径/cf-euler-01.md) | 补边使无向图存在欧拉回路（奇度点配对） | new | new: 欧拉回路与欧拉路径 | `solutions/codeforces/gym101879C_solution.md` | O(n + m)，m 为可选边数 | pass | 可替代 | 在可选边图上 DFS，把仍为奇度的点与父亲配对加边，使全图度数为偶，从而存在欧拉回路。 |
| [ ] | [cf-mobius-01](snippets/new/莫比乌斯反演/cf-mobius-01.md) | 莫比乌斯函数筛法与无平方因子数计数 | new | new: 莫比乌斯反演 | `solutions/codeforces/gym101055C_solution.md` | 筛法 O(n log n)，单次计数 O(sqrt x)，第 k 个 O(sqrt x log x) | pass | 可替代 | O(n log n) 筛莫比乌斯函数，用 sum mu(d)*floor(x/d^2) 统计无平方因子数，并可二分求第 k 个。 |
| [ ] | [cf-statehash-01](snippets/new/随机化哈希（状态哈希）/cf-statehash-01.md) | 随机权值哈希维护排列状态 | new | new: 随机化哈希（状态哈希） | `solutions/codeforces/gym106788B_solution.md` | O(k + n log n) | pass | 可替代 | 给每个位置随机赋 64 位权值，用 sum w[i]*p[i] 表示排列状态，交换两元素时 O(1) 增量更新。 |
| [ ] | [ot-greedy-01](snippets/new/贪心/ot-greedy-01.md) | 邻项交换排序：拼接最大数比较器 | new | new: 贪心 | `solutions/greedy_tuition/5_solution.md` | O(n log n · L)，L 为数字串长度 | pass | 可替代 | 按 a+b > b+a 排序，把若干数字串拼成数值最大的整数。 |
| [ ] | [cf-bit-02](snippets/new/位运算技巧/cf-bit-02.md) | 不超过 x 的最大 s 子掩码 | new | new: 位运算技巧 | `solutions/codeforces/cf2260C_solution.md` | O(log V) | pass | 仅参考 | 在 O(位数) 内求最大的 a，使 a 的 1 位全部来自 s 且 a <= x，用于子掩码/低位冲突消去类构造。 |
| [ ] | [cf-circular-01](snippets/new/环形数组技巧/cf-circular-01.md) | 环形数组同值最大间距（倍长扫描） | appendix | new: 环形数组技巧 | `solutions/codeforces/gym101059B_solution.md` | O(n + V)，V 为值域 | pass | 仅参考 | 把数组复制一份接在后面，用 last 位置统计每个值相邻出现之间的最大空档，跨环间隔也能算到。 |
| [ ] | [cf-euler-02](snippets/new/欧拉回路与欧拉路径/cf-euler-02.md) | 树的欧拉环游（MST 2-近似 TSP 回路） | appendix | new: 欧拉回路与欧拉路径 | `solutions/codeforces/gym104518F_solution.md` | O(n) | pass | 仅参考 | 对树做 DFS，进入时输出一次、每返回一个儿子再输出一次，得到长度 2n-1、每条树边恰好走两次的闭合环游。 |
| [ ] | [cf-random-01](snippets/new/随机化/cf-random-01.md) | 均匀随机整数与三角区域秩映射 | appendix | new: 随机化 | `solutions/codeforces/gym105122A_solution.md` | randomBelow 期望 O(1)，rankToPair O(log k)，空间 O(1) | pass | 仅参考 | 用 mt19937_64 与拒绝采样生成无偏随机整数，并把秩解码为 1≤a≤b≤k 的数对。 |
| [ ] | [cf-treexr-01](snippets/new/树上差分（异或-奇偶）/cf-treexr-01.md) | 树上异或差分（边覆盖奇偶） | new | new: 树上差分（异或 / 奇偶） | `solutions/codeforces/gym106353C_solution.md` | O(n + m)，空间 O(n) | pass | 仅参考 | 用端点异或标记加自底向上子树异或，求每条树边被奇数还是偶数条路径覆盖。 |
| [ ] | [ct-bit-01](snippets/new/位运算技巧/ct-bit-01.md) | 按位贪心：掩码子立方体取最小可行值与最小可行掩码 | new | new: 位运算技巧 | `solutions/nowcoder_summer_holiday_competition7/A_solution.md` | minAtLeast O(B)；minFeasibleMask 做 B+1 次 check，每次 O(nB) 时总计 O(nB^2) | pass | 仅参考 | 在固定位与自由位组成的子立方体中求不小于下界的最小数，并从高位到低位确定数值最小的可行掩码。 |
| [ ] | [lg-kadane-01](snippets/new/最大子段和（Kadane）/lg-kadane-01.md) | 最大子段和（Kadane 线性扫描） | new | new: 最大子段和（Kadane） | `solutions/luogu/P1115_solution.md` | O(n) 时间，O(1) 额外空间 | pass | 仅参考 | 求非空连续子段的最大和，滚动变量实现 O(n) 时间 O(1) 空间。 |

## 编译失败 / 不可编译

无。

## 去重记录

无。
