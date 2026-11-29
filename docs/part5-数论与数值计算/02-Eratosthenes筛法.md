---
part: 5
section: '5.2'
title: Eratosthenes 筛法
file: 02-Eratosthenes筛法.md
source: sources/docx/算法手册1.docx
status: converted
---

# 5.2 Eratosthenes 筛法

## 定义 / 核心思想

埃氏筛：从小到大遍历每个数，如果它没有被标记，就说明它是素数，然后把它的倍数全部标记为合数。

设 `composite[i]` 表示 `i` 是否已经被标记为合数。外层从 2 到 `n` 枚举 `i`；如果 `composite[i] == false`，说明 `i` 是素数，从 `i * i` 开始把 `i` 的倍数标记为合数。小于 `i * i` 的 `i` 的倍数一定含有更小的质因子，已经被更小的素数筛过了。

## 适用场景

求 $1 \sim n$ 之间的全部素数，$n$ 在 $10^7$ 量级以内时简单好用。

## 模板代码

```cpp
const int MAXL = 10000010;
using LL = long long;
bool composite[MAXL];
vector<LL> primes;

void sieve(LL n) {
    for (LL i = 2; i <= n; i ++) {
        if (composite[i]) continue;

        primes.push_back(i);

        for (LL j = 1LL * i * i; j <= n; j += i) {
            composite[j] = true;
        }
    }
}
```

`sieve(n)` 结束后，$2 \le i \le n$ 且 `!composite[i]` 的 `i` 就是素数，同时按升序存进了 `primes`。本模板不做越界检查，`n < MAXL` 由调用方保证。

## 复杂度分析

- **时间**：$O(n \log \log n)$。
- **空间**：$O(\text{MAXL})$，`composite` 约 10 MB；`primes` 为 $O(n / \ln n)$。

## 易错点 / 注意事项

> [!WARNING]
> 内层从 `i * i` 开始、而不是 `2 * i`，理由见「定义 / 核心思想」。`1LL * i * i` 的长整型乘法不可省略：$i$ 超过 $46341$ 后 `int` 乘法即溢出。

> [!WARNING]
> 同一个合数会被多个素因子重复筛到，这是埃氏筛比线性筛慢的原因。

