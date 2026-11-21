---
id: ot-inv-01
title: 线性逆元表与调和数前缀
kind: new
target: new
target_title: 同余与逆元
tags: [数论, 乘法逆元, 组合数学]
source: solutions/atcoder/agc_028B_solution.md
source_commit: eb29d10
complexity: O(n) 预处理，O(1) 查询
status: pending
compile: pass
recommendation: 强烈推荐
batch: E8
base_hash: ""
summary: O(n) 递推 1..n 的模逆元，并顺带得到调和数前缀和，用于含 1/i 的期望与计数题。
---

## 用途

- 在模素数 `p` 下求 `1..n` 的全部逆元，替代对每个数做一次快速幂的 `O(n log p)` 写法。
- 适用条件：`p` 为素数，且 `n < p`；常见取 `p = 1e9 + 7`、`n <= 1e6`。
- `harmonic_prefix` 求 `h[i] = 1 + 1/2 + ... + 1/i (mod p)`。它常用于“随机排列中某元素是区间内最早/最晚被选中”的期望求和，例如 AGC028B 的 `E[height(i)] = h[i] + h[n-i+1] - 1`。
- 与现有手册的关系：`docs/part5` 目前只有素性判定、筛法、辛普森积分和博弈，没有逆元小节；建议在 Part 5 新增“同余与逆元”小节，本模板作为第一个条目。
- 依赖：`linear_inverse` 返回长度 `n+1` 的数组，下标 `1..n` 有效；`harmonic_prefix` 依赖该数组。

## 代码

```cpp
// 线性逆元表：inv[i] = i^{-1} (mod p)，要求 p 为素数且 n < p
vector<long long> linear_inverse(int n, long long p) {
    vector<long long> inv(n + 1, 0);
    if (n >= 1) inv[1] = 1;
    for (int i = 2; i <= n; i++) {
        inv[i] = (p - (p / i) * inv[p % i] % p) % p;
    }
    return inv;
}

// 调和数前缀：h[i] = 1 + 1/2 + ... + 1/i (mod p)
vector<long long> harmonic_prefix(const vector<long long>& inv, long long p) {
    int n = (int)inv.size() - 1;
    vector<long long> h(n + 1, 0);
    for (int i = 1; i <= n; i++) {
        h[i] = (h[i - 1] + inv[i]) % p;
    }
    return h;
}
```

## 调用示例

```cpp
const long long MOD = 1000000007LL;
auto inv = linear_inverse(n, MOD);
auto h = harmonic_prefix(inv, MOD);

long long ans = 0;
for (int i = 1; i <= n; i++) {
    long long coef = (h[i] + h[n - i + 1] - 1 + MOD) % MOD;
    ans = (ans + coef * a[i]) % MOD;
}
for (int i = 1; i <= n; i++) ans = ans * i % MOD;  // 乘 n!
```

## 与现有版本的差异

- `docs/part5` 没有“逆元”小节，这是新章节内容；建议放在 Part 5 数论，排在筛法之后。
- 比逐个快速幂少一个 `log p`；比扩展欧几里得批量求逆更短，且不需要处理负数。
- 调和数前缀是配套的小工具，单独看只有三行，但在“随机顺序/最早元素”类期望题里出现频率很高。

## 坑点

- 必须满足 `n < p`。若 `i == p`，递推中 `p % i == 0`，会取到未定义的 `inv[0]`，结果全错。
- `inv[1] = 1` 要单独初始化；`n == 0` 时直接返回空表，不要访问 `inv[1]`。
- `(p - (p / i) * inv[p % i] % p) % p` 的外层取模不能省，否则可能得到 `p` 而不是 `0`。
- `p` 接近 `1e9` 时 `(p / i) * inv[p % i]` 约为 `p^2`，`long long` 仍安全；若 `p > 3e9`，需要改用 `__int128`。
- 公式里的 `-1` 是去掉 `x = i` 这一项，调用时先 `+MOD` 再取模，避免负数。
