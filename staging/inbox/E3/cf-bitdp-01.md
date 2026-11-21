---
id: cf-bitdp-01
title: 状压 DP 统计拓扑序（线性扩展）数量
kind: new
target: new
target_title: 状压 DP
tags: [状压DP, 拓扑排序, DP]
source: solutions/codeforces/gym106235B_solution.md
source_commit: eb29d10
complexity: O(n 2^n)，空间 O(2^n)
status: pending
compile: pass
recommendation: 可替代
batch: E3
base_hash: ""
summary: 用子集 DP 统计偏序集 / DAG 的线性扩展数，即合法拓扑序个数。
---

## 用途

给定 $n$ 个点之间的偏序（或一张 DAG），统计有多少个排列满足所有「$u$ 必须排在 $v$ 前面」的约束，也就是线性扩展数 / 拓扑序个数。

设 `need[v]` 为必须排在 $v$ 前面的点集。令 $f[S]$ 表示把集合 $S$ 排成前缀的方案数，枚举 $S$ 中最后一个点 $v$：

$$f[S] = \sum_{v \in S,\ need[v] \subseteq S} f[S \setminus \{v\}], \qquad f[\varnothing] = 1 .$$

`need[v]` 只放**直接前驱**即可，DP 会沿链自动保证间接前驱。若图中有环，结果为 0。

## 代码

```cpp
#include <vector>

using LL = long long;

// need[v]：必须排在 v 前面的点集（只给直接前驱即可）
// 返回 n 个点的线性扩展（拓扑序）数量，要求 n <= 20
LL countLinearExtensions(int n, const std::vector<int>& need) {
    int full = (1 << n) - 1;
    std::vector<LL> f(1 << n, 0);
    f[0] = 1;
    for (int S = 1; S <= full; S++) {
        LL sum = 0;
        for (int T = S; T; T &= T - 1) {
            int v = __builtin_ctz(T);
            if ((need[v] & ~S) == 0) {
                sum += f[S ^ (1 << v)];
            }
        }
        f[S] = sum;
    }
    return f[full];
}
```

## 调用示例

```cpp
int n = 5;
std::vector<int> need(n, 0);
// 加约束 a -> b：a 必须排在 b 前面
need[b] |= 1 << a;

LL ways = countLinearExtensions(n, need);
```

## 与现有版本的差异

- `docs/` 的 2.5 是「子集枚举与 SOS DP」，处理的是子集求和；本模板是「按子集最后一位」的计数 DP，属于状压 DP 的另一类用法。
- `assets/tags.yml` 中「状压DP」的目标为 `new`，建议在 DP 部分新增「状压 DP」一节，本条作为「统计拓扑序 / 线性扩展」子模板。
- 原题用这段 DP 在交互中统计相容全序个数；抽取后去掉了传递闭包维护和交互 I/O，只保留计数核心。

## 坑点

- $n \le 20$：$20! \approx 2.43 \times 10^{18}$ 还在 `long long` 内，$n = 21$ 会溢出。
- `need[v]` 只使用低 $n$ 位；`need[v] & ~S` 中 `~S` 的高位为 1，但不会影响结果。
- `__builtin_ctz(T)` 要求 `T > 0`，循环条件 `T` 已保证；这是 GCC/Clang 内建函数，MSVC 需改用 `_BitScanForward`。
- 内存 $O(2^n)$，$n = 20$ 时 `f` 约 8 MB；多组数据要重新 `assign`。
- 有环时所有点都无法放入，最终 `f[full] = 0`，不需要额外判环。
- 若只需要判断是否存在拓扑序，直接拓扑排序即可，不必做这个 DP。

