---
id: cf-mobius-01
title: 莫比乌斯函数筛法与无平方因子数计数
kind: new
target: new
target_title: 莫比乌斯反演
tags: [数论, 莫比乌斯反演, 容斥原理, 二分]
source: solutions/codeforces/gym101055C_solution.md
source_commit: eb29d10
complexity: 筛法 O(n log n)，单次计数 O(sqrt x)，第 k 个 O(sqrt x log x)
status: pending
compile: pass
recommendation: 可替代
batch: E2
base_hash: ""
summary: O(n log n) 筛莫比乌斯函数，用 sum mu(d)*floor(x/d^2) 统计无平方因子数，并可二分求第 k 个。
---

## 用途

求莫比乌斯函数 `mu[1..n]`，以及统计不超过 `x` 的无平方因子数个数。核心恒等式是

```text
[ n 无平方因子 ] = sum_{d^2 | n} mu(d)
C(x) = sum_{d=1..sqrt(x)} mu(d) * floor(x / d^2)
```

其中 `C(x)` 单调不减，因此“第 k 个无平方因子数”可以二分 `C(mid) >= k` 得到。适合 `x` 在 `1e10` 量级、询问数不多的题目。现有手册 5.3 只讲线性筛素数，没有莫比乌斯函数和无平方因子计数，建议作为新小节放在 Part 5。

## 代码

```cpp
// O(n log n) 筛莫比乌斯函数
vector<int> mobiusSieve(int n) {
    vector<int> mu(n + 1, 0);
    mu[1] = 1;
    for (int i = 1; i <= n; ++i) {
        for (int j = i + i; j <= n; j += i) {
            mu[j] -= mu[i];
        }
    }
    return mu;
}

// 统计 <= x 的无平方因子数个数，要求 mu 已筛到 sqrt(x)
long long countSquarefree(long long x, const vector<int>& mu) {
    long long res = 0;
    for (long long d = 1; d <= x / d; ++d) {
        res += 1LL * mu[d] * (x / (d * d));
    }
    return res;
}

// 第 k 个无平方因子数，要求 countSquarefree(hi) >= k
long long kthSquarefree(long long k, long long hi, const vector<int>& mu) {
    long long lo = 1;
    while (lo < hi) {
        long long mid = lo + (hi - lo) / 2;
        if (countSquarefree(mid, mu) >= k) hi = mid;
        else lo = mid + 1;
    }
    return lo;
}
```

## 调用示例

```cpp
// 上界 4e10 时，sqrt(4e10) = 2e5，筛到 2e5 即可
vector<int> mu = mobiusSieve(200000);

long long cnt = countSquarefree(10000000000LL, mu);   // <= 1e10 的无平方因子数
long long kth = kthSquarefree(10, 40000000000LL, mu); // 14
```

## 与现有版本的差异

- `docs/` 的 5.3 线性筛只筛素数，没有莫比乌斯函数；5.4 是自适应辛普森，5.5/5.6 是博弈，均无此内容。
- 这里用“枚举因子倍数”的 `O(n log n)` 写法，比线性筛更短；如果同时需要素数和 `mu`，用线性筛一次算两个函数更合适。
- 建议放在 Part 5 数论，5.3 线性筛之后、5.4 自适应辛普森之前。
- 与 `cf-divblock-01` 同属数论求和工具；但 `countSquarefree` 枚举的是 `d^2`，不是 `floor(x/i)` 的线性分段，直接枚举 `d` 更直观。

## 坑点

- `mobiusSieve(n)` 要求 `n >= 1`；`n = 0` 时 `mu[1]` 越界。
- `mu` 要筛到 `sqrt(最大 x)`，不是最大 `x`；原题 `x <= 4e10` 对应 `2e5`。筛小了 `countSquarefree` 会越界。
- `mu[1] = 1` 必须保留；内层从 `2 * i` 开始，不能从 `i` 开始，否则会把 `mu[i]` 自己减掉。
- 循环条件用 `d <= x / d`，避免 `d * d` 在接近 `long long` 上界时溢出。
- `mu[d]` 可能为负，累加必须用 `long long`。
- 二分上界必须保证 `countSquarefree(hi) >= k`；无平方因子数密度约为 `0.6079`，第 k 个约为 `1.645k`，取 `2k` 通常安全，但按题目上界取更稳。
- 多组询问可以复用同一份 `mu`，不要每次重新筛。
