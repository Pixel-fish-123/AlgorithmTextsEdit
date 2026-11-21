---
id: cf-bit-01
title: 区间按位或的 O(1) 闭式
kind: new
target: new
target_title: 位运算技巧
tags: [位运算, 数学]
source: solutions/codeforces/cf2261B_solution.md
source_commit: eb29d10
complexity: O(1)
status: pending
compile: pass
recommendation: 强烈推荐
batch: E1
base_hash: ""
summary: 用最高不同位 k 直接算出 [l, r] 所有整数的按位或：r | ((1 << (k + 1)) - 1)。
---

## 用途

求闭区间 `[l, r]` 内所有整数的按位或。朴素做法要扫 `r - l + 1` 个数，利用「区间长度足够覆盖低位」的性质可以 O(1) 得到：

- 记 `k = msb(l ^ r)`，即 `l` 与 `r` 最高的不同位；
- 高于 `k` 的位在区间内不变，等于 `r` 的对应位；
- 第 `0..k` 位在区间内必然都出现过 1（长度超过 `2^k`），所以全部置 1。

cf2261B 用这个闭式把「每个位置可在 `[mn, M]` 内取值时的最大按位或」直接写成 `M | ((1 << (k + 1)) - 1)`。

## 代码

```cpp
// 返回 [l, r] 中所有整数的按位或，要求 0 <= l <= r < 2^63。
long long range_or(long long l, long long r) {
    if (l == r) return l;  // l ^ r == 0 时 clz 无定义
    int k = 63 - __builtin_clzll((unsigned long long)(l ^ r));
    return r | ((1LL << (k + 1)) - 1);
}
```

## 调用示例

```cpp
range_or(5, 6);   // 5 | 6 = 7
range_or(8, 10);  // 8 | 9 | 10 = 11
range_or(7, 7);   // 7
```

## 与现有版本的差异

- `docs/` 没有位运算小节，建议在 Part 1 新增 1.8「位运算技巧」。
- 相比逐个数求或，本模板 O(1)，适合作为构造/贪心题里的结论直接调用。
- 与「区间 AND」不同：区间 AND 是 `l & r` 再保留公共前缀，不能套本公式。

## 坑点

- `l == r` 必须特判，否则 `l ^ r == 0`，`__builtin_clzll(0)` 是未定义行为。
- 只适用于非负整数；负数在补码下高位全 1，公式不成立。
- 限制 `r < 2^63`：若 `k = 62`，`1LL << 63` 会溢出（有符号左移 UB）。
- `__builtin_clzll` 的参数类型是 `unsigned long long`，显式转换避免有符号扩展。
- 闭区间直接传 `r`；半开区间 `[l, r)` 要传 `r - 1`。
- 结果可能超过 `int`，统一用 `long long`。
