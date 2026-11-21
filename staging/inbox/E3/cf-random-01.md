---
id: cf-random-01
title: 均匀随机整数与三角区域秩映射
kind: appendix
target: new
target_title: 随机化
tags: [随机化, 组合数学]
source: solutions/codeforces/gym105122A_solution.md
source_commit: eb29d10
complexity: randomBelow 期望 O(1)，rankToPair O(log k)，空间 O(1)
status: pending
compile: pass
recommendation: 仅参考
batch: E3
base_hash: ""
summary: 用 mt19937_64 与拒绝采样生成无偏随机整数，并把秩解码为 1≤a≤b≤k 的数对。
---

## 用途

两个可复用的小工具：

1. `randomBelow(bound)`：均匀返回 $[0, bound)$ 内的 64 位无符号整数。用拒绝采样去掉 `% bound` 的取模偏差，适合随机化算法、随机测试和交互构造。
2. `rankToPair(r, k)`：把 $[0, k(k+1)/2)$ 内的秩 $r$ 唯一解码成 $1 \le a \le b \le k$。配合 `randomBelow(k*(k+1)/2)` 就能等概率生成一对 $(a,b)$，也用于组合对象的 rank / unrank。

## 代码

```cpp
#include <cstdint>
#include <random>
#include <chrono>
#include <utility>

using u64 = std::uint64_t;

static std::mt19937_64 rng_engine;

void initRng() {
    std::random_device rd;
    u64 seed = (u64(rd()) << 32) ^ (u64)rd();
    seed ^= (u64)std::chrono::steady_clock::now().time_since_epoch().count();
    seed ^= (u64)(std::uintptr_t)&seed;
    rng_engine.seed(seed);
}

u64 randomU64() {
    return rng_engine();
}

// 均匀返回 [0, bound) 内的整数，要求 bound > 0
u64 randomBelow(u64 bound) {
    const u64 limit = UINT64_MAX - UINT64_MAX % bound;
    u64 x;
    do {
        x = randomU64();
    } while (x >= limit);
    return x % bound;
}

// 把 [0, k(k+1)/2) 的秩 r 解码成 1 <= a <= b <= k
std::pair<long long, long long> rankToPair(long long r, long long k) {
    auto pref = [&](long long a) {
        return a * (k + 1) - a * (a + 1) / 2;
    };
    long long lo = 1, hi = k, a = 1;
    while (lo <= hi) {
        long long mid = lo + (hi - lo) / 2;
        if (pref(mid) > r) {
            a = mid;
            hi = mid - 1;
        } else {
            lo = mid + 1;
        }
    }
    long long b = a + (r - pref(a - 1));
    return {a, b};
}
```

## 调用示例

```cpp
initRng();
long long k = 1000000000LL;
long long total = k * (k + 1) / 2;
u64 r = randomBelow((u64)total);
auto [a, b] = rankToPair((long long)r, k);   // 等概率的一对
```

## 与现有版本的差异

- `docs/` 没有随机化小节；`assets/tags.yml` 中「随机化」的目标为 `new`。
- 建议作为附录，或放在 Part 1「常用技巧」的「随机化」小节；不属于核心算法。
- 与 `rand() % n` 相比，`mt19937_64` 周期更长，拒绝采样保证严格均匀；`rankToPair` 的原题还用于把三角形区域按前缀计数二分解码，属于通用的组合 rank / unrank 写法。

## 坑点

- `bound` 必须大于 0；传入 0 会除零。
- 拒绝循环的接受概率大于 $1/2$，期望迭代少于 2 次，不会死循环。
- `limit = UINT64_MAX - UINT64_MAX % bound` 能被 `bound` 整除，接受区间是 $[0, limit)$，所以 `x % bound` 无偏。
- 多测只 `initRng()` 一次；需要复现时改成固定种子，不要每次调用都构造 `random_device`。
- `rankToPair` 要求 $0 \le r < k(k+1)/2$ 且 $k \ge 1$；越界会得到错误的 $b$。
- `pref` 里的 `a * (k + 1)` 在 $k$ 约 $3 \times 10^9$ 时接近 `long long` 上限；`total = k(k+1)/2` 在 $k$ 约 $4.3 \times 10^9$ 时溢出。更大的 $k$ 需改用 `__int128`。
- 三角形前缀 `pref(a) = a(k+1) - a(a+1)/2` 单调递增，二分找第一个 `pref(a) > r`；`pref(0) = 0`。

