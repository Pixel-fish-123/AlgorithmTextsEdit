---
id: cf-comb-01
title: 组合数预处理（阶乘 + 阶乘逆元）
kind: new
target: new
target_title: 组合数（阶乘逆元）
tags: [组合数学, 乘法逆元]
source: solutions/codeforces/gym106235A_solution.md
source_commit: eb29d10
complexity: 预处理 O(n)，单次询问 O(1)，空间 O(n)
status: pending
compile: pass
recommendation: 强烈推荐
batch: E3
base_hash: ""
summary: 模质数下的阶乘与阶乘逆元预处理，O(1) 求 C(n,k)。
---

## 用途

在模质数 $p$ 意义下预处理 $0! \dots n!$ 及其逆元，之后 $O(1)$ 计算组合数

$$\binom{n}{k} \equiv fact[n] \cdot invFact[k] \cdot invFact[n-k] \pmod p .$$

用于组合计数、容斥、概率期望、二项式系数递推等。要求 $n < p$，且 $p$ 为质数（用费马小定理求逆元）。

## 代码

```cpp
#include <vector>

using LL = long long;

const LL MOD = 998244353;   // 必须是质数，且 n < MOD

std::vector<LL> fact, invFact;

LL qpow(LL a, LL e, LL mod) {
    LL res = 1;
    a %= mod;
    for (; e; e >>= 1) {
        if (e & 1) res = res * a % mod;
        a = a * a % mod;
    }
    return res;
}

// 预处理 0..n 的阶乘与阶乘逆元
void initComb(int n) {
    fact.assign(n + 1, 1);
    invFact.assign(n + 1, 1);
    for (int i = 1; i <= n; i++) {
        fact[i] = fact[i - 1] * i % MOD;
    }
    invFact[n] = qpow(fact[n], MOD - 2, MOD);
    for (int i = n; i >= 1; i--) {
        invFact[i - 1] = invFact[i] * i % MOD;
    }
}

LL C(int n, int k) {
    if (k < 0 || k > n) return 0;
    return fact[n] * invFact[k] % MOD * invFact[n - k] % MOD;
}
```

## 调用示例

```cpp
initComb(5000);

LL total = C(n, k);
for (int i = 1; i <= n; i++) {
    total = (total - C(cnt[i], k - 1) + MOD) % MOD;
}
```

## 与现有版本的差异

- `docs/` 没有组合数预处理小节；`assets/tags.yml` 中「组合数学」的目标为 `new`。
- 建议放在 Part 5「数论与数值计算」，新增「组合数（阶乘逆元）」一节，排在乘法逆元之后。
- 与每次询问都用快速幂求逆元相比，预处理后单次 $O(1)$；与原题代码相比只去掉了题目数组和 `solve()`，接口不变。

## 坑点

- `MOD` 必须是质数，且预处理的 `n < MOD`；否则 `fact[n]` 可能为 0，费马求逆失败。
- 若要换模数，`fact` / `invFact` 必须重新预处理；不要一份数组混用两个模数。
- `C(n, k)` 对 `k < 0`、`k > n` 返回 0，方便容斥里直接调用。
- 减法取模要 `(a - b + MOD) % MOD`，避免负数。
- $n \ge MOD$ 时本模板不适用，需要 Lucas 定理。
- 阶乘逆元是从 `invFact[n]` 倒推的，`initComb` 的 `n` 必须就是实际最大上界。

