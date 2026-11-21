---
id: cf-prime-01
title: 试除法求不同质因子
kind: addition
target: '5.1'
tags: [数论, 质因数分解]
source: solutions/codeforces/cf2267C_solution.md
source_commit: eb29d10
complexity: O(sqrt(x))
status: pending
compile: pass
recommendation: 强烈推荐
batch: E1
base_hash: ""
summary: 用试除法在 O(sqrt(x)) 内返回 x 的所有不同质因子，是 5.1 素数判定的自然扩展。
---

## 用途

在 O(√x) 内枚举 `x` 的所有**不同**质因子，结果为升序。常用于：

- 按质因子分类统计（cf2267C 枚举 `x` 的质因子，分别累加能被该因子整除的 `a_i`）；
- 需要知道「一个数由哪些质数组成」但不需要指数的场景；
- 作为 Pollard-Rho 之前的暴力版本，`x <= 1e12` 左右可用。

与 5.1 的 `is_prime` 共用「只枚举到 √x」的思想，只是把「找到一个因子就返回」改成「找到一个因子就除干净再继续」。

## 代码

```cpp
#include <vector>

// 返回 x 的所有不同质因子（升序），时间复杂度 O(sqrt(x))。
std::vector<long long> distinct_prime_factors(long long x) {
    std::vector<long long> res;
    for (long long p = 2; p <= x / p; ++p) {
        if (x % p == 0) {
            res.push_back(p);
            while (x % p == 0) x /= p;  // 除干净，保证不同质因子
        }
    }
    if (x > 1) res.push_back(x);  // 剩下的大于 sqrt(原 x) 的质因子
    return res;
}
```

## 调用示例

```cpp
auto pf = distinct_prime_factors(12);  // {2, 3}
auto pf2 = distinct_prime_factors(97); // {97}
auto pf3 = distinct_prime_factors(1);  // {}
```

## 与现有版本的差异

- 5.1 只有素数判定，没有质因数分解；本模板填补这一空档，接口直接返回 `vector`。
- 5.2/5.3 的筛法适合预处理一段范围内的最小质因子；本模板适合单个较大 `x` 的即时分解。
- 若需要「质因子 + 指数」，把 `while` 循环里加一个计数器即可，本模板保持最小接口。

## 坑点

- 循环条件用 `p <= x / p`，不要写 `p * p <= x`，否则 `x` 接近 `LLONG_MAX` 时会溢出。
- `x` 在循环中被除小，循环上界会随之收紧，这是正确的。
- 返回的是不同质因子，不含指数；需要指数时另开 `vector<pair<long long,int>>`。
- `x = 0` 或 `x = 1` 返回空；负数先在调用处取绝对值。
- 单次 O(√x)；`x` 到 `1e18` 时试除法过慢，需要 Pollard-Rho。
- 多次查询同一批数时，先线性筛出最小质因子再分解更快。
