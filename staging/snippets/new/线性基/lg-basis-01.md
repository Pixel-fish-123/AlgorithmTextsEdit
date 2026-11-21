---
id: lg-basis-01
title: 异或线性基（插入 + 最大异或和）
kind: new
target: new
target_title: 线性基
tags: [线性基, 位运算, 高斯消元]
source: solutions/luogu/P3812_solution.md
source_commit: eb29d10
complexity: 单次插入 O(log V)，查询最大异或和 O(log V)
status: pending
compile: pass
recommendation: 强烈推荐
batch: E6
base_hash: ""
summary: 维护一组最高位互不相同的基向量，支持插入整数并查询任意子集的最大异或和。
---

## 用途

给出 $n$ 个整数，从中选任意个（可以为空）求最大异或和。线性基把原集合的异或空间压缩成至多 $\log V$ 个基向量，插入和查询都只需从高位到低位扫一遍。

`p[i]` 非零时，其最高二进制位恰为第 $i$ 位。查询最大值时从高位到低位贪心：若 `res ^ p[i]` 更大就异或进去。适用于 $V<2^{63}$ 的非负整数；若值域到 $2^{64}-1$，把 `B` 改成 63 并改用 `unsigned long long`。

## 代码

```cpp
#include <algorithm>

struct XorBasis {
    static constexpr int B = 62;   // 覆盖 [0, 2^63)
    long long p[B + 1];

    XorBasis() {
        std::fill(p, p + B + 1, 0);
    }

    // 插入 x；返回 false 表示 x 已被当前基表出
    bool insert(long long x) {
        for (int i = B; i >= 0; --i) {
            if (((x >> i) & 1LL) == 0) continue;
            if (p[i] == 0) {
                p[i] = x;
                return true;
            }
            x ^= p[i];
        }
        return false;
    }

    // 任意子集（含空集）的最大异或和
    long long queryMax() const {
        long long res = 0;
        for (int i = B; i >= 0; --i) {
            res = std::max(res, res ^ p[i]);
        }
        return res;
    }
};
```

## 调用示例

```cpp
XorBasis basis;
for (long long x : a) basis.insert(x);
long long ans = basis.queryMax();   // 空集也允许，答案至少为 0
```

## 与现有版本的差异

- `docs/` 没有线性基小节；建议放在 Part 5「数论与数值计算」，新增 5.7「线性基」。
- 源题解把基数组和插入 lambda 写在 `solve()` 里，这里封装成结构体，去掉题目 I/O，并补了插入返回值。
- 与高斯消元的关系：插入过程就是对异或方程组做消元，`p[i]` 是主元最高位为 $i$ 的行。

## 坑点

- `p` 必须全部初始化为 0；未初始化的全局数组碰巧为 0 也不能依赖。
- `B` 要覆盖所有输入的最高位。`long long` 非负整数最高位是第 62 位，所以 `B=62`；无符号 64 位要改成 63。
- 插入时先从最高位找 1，若该位已有基就异或掉；顺序不能反，否则会破坏“最高位唯一”的不变式。
- 查询最大值从高位到低位贪心，`res = max(res, res ^ p[i])`；不能写成只在 `res` 该位为 0 时异或而漏掉低位更优的情况。
- 查询的是“任意子集”的最大值，允许空集，所以答案初始为 0；若题目要求非空子集，需要额外处理全零/只有一个元素的情况。
- 若需要第 $k$ 小异或和，必须先把基化成行最简（每个基向量消去其它基在该位的 1），本模板只做最大异或和，不能直接套用。
- 负数右移是实现定义行为，本模板只接受非负整数。
