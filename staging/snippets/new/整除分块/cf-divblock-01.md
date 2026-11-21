---
id: cf-divblock-01
title: 整除分块（数论分块）枚举
kind: new
target: new
target_title: 整除分块
tags: [数论, 整除分块, 枚举]
source: solutions/codeforces/gym101059D_solution.md
source_commit: eb29d10
complexity: O(sqrt n) 段
status: pending
compile: pass
recommendation: 强烈推荐
batch: E2
base_hash: ""
summary: 把 floor(n/i) 相同的 i 合并成一段 [l,r]，在 O(sqrt n) 段内完成求和或计数。
---

## 用途

枚举 `i = 1..m` 时，`floor(n / i)` 只有 `O(sqrt n)` 种取值，且每种取值对应一段连续的 `i`。这个模板把每段的 `[l, r]` 和段内值 `q` 交给回调，适合所有 `sum f(floor(n/i))` 形式的数论求和、计数和离线查询。它也是莫比乌斯反演、杜教筛、以及“区间内乘积不超过 k 的数对计数”等问题的基础工具。

## 代码

```cpp
// 枚举 i in [1, m] 的每一段 [l, r]，使 floor(n / i) 在段内恒为 q。
// 要求 1 <= m <= n；总段数 O(sqrt(n))。
template <class F>
void forEachDivBlock(long long n, long long m, F f) {
    for (long long l = 1, r; l <= m; l = r + 1) {
        long long q = n / l;
        r = min(m, n / q);
        f(l, r, q);
    }
}
```

## 调用示例

```cpp
long long sum = 0;   // sum_{i=1..n} floor(n/i)
forEachDivBlock(n, n, [&](long long l, long long r, long long q) {
    sum += q * (r - l + 1);
});

long long cnt = 0;   // 只统计 i <= m 的部分
forEachDivBlock(n, m, [&](long long l, long long r, long long q) {
    cnt += q * (r - l + 1);
});
```

## 与现有版本的差异

- `docs/` 没有整除分块小节；5.3 线性筛只讲素数筛，不涉及 `floor(n/i)` 的分段。
- 建议放在 Part 5 数论，5.3 线性筛之后；在 `cf-mobius-01` 之前讲，读者更容易理解数论求和中的分段思想。
- 也可以放在 Part 1 常用技巧，作为“数论分块”独立小节。
- 与 `cf-mobius-01` 配套，但那个模板里的 `d^2` 步长不是线性的，仍以直接枚举 `d` 为主；本模板负责 `floor(n/i)` 型求和。

## 坑点

- `r = min(m, n / q)`，其中 `q = n / l`；不截断时写 `r = n / q`。
- 循环步进是 `l = r + 1`，不是 `l++`；否则会退化成 `O(n)`。
- `m < n` 时必须把 `r` 截断到 `m`，否则会枚举超过 `m` 的 `i`。
- `q >= 1` 因为 `l <= n`；若允许 `n = 0`，要单独处理除零。
- 段内 `q` 不变，但 `i` 的范围是 `[l, r]`；求和时乘 `(r - l + 1)`，不要漏掉长度。
- 段数是 `O(sqrt n)`，不要在每段内再暴力枚举 `i`，否则复杂度回到 `O(n)`。
