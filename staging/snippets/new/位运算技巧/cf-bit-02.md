---
id: cf-bit-02
title: 不超过 x 的最大 s 子掩码
kind: new
target: new
target_title: 位运算技巧
tags: [位运算, 贪心]
source: solutions/codeforces/cf2260C_solution.md
source_commit: eb29d10
complexity: O(log V)
status: pending
compile: pass
recommendation: 仅参考
batch: E1
base_hash: ""
summary: 在 O(位数) 内求最大的 a，使 a 的 1 位全部来自 s 且 a <= x，用于子掩码/低位冲突消去类构造。
---

## 用途

求 `max { a : a ⊆ s, a <= x }`，其中 `a ⊆ s` 表示 `a` 是 `s` 的子掩码（`(a & ~s) == 0`）。这是位运算构造题里的常见子问题：

- cf2260C 中操作保持 `x + y = s`，最终 `x' & y' = 0` 等价于 `x' ⊆ s`；最少操作次数就是 `x - max_submask_le(s, x)`。
- 也可用于「在不超过上界的前提下，尽量保留某些位」的贪心。

做法：从高到低找**最高**的冲突位 `i`（`x_i = 1` 且 `s_i = 0`）。高于 `i` 的位照抄 `x`，第 `i` 位取 0，低于 `i` 的位全部取 `s` 的 1，即得到最大值。若没有冲突位，`x` 本身就是 `s` 的子掩码。

## 代码

```cpp
// 返回最大的 a，满足 a 是 s 的子掩码且 a <= x。
// 要求 0 <= s, x < 2^63。
long long max_submask_le(long long s, long long x) {
    for (int i = 62; i >= 0; --i) {
        if (((x >> i) & 1) && !((s >> i) & 1)) {
            // i 是最高冲突位：高于 i 的位照抄 x，第 i 位取 0，低位全取 s 的 1
            long long high = (x >> (i + 1)) << (i + 1);
            long long low = s & ((1LL << i) - 1);
            return high | low;
        }
    }
    return x;  // 没有冲突位，x 已经是 s 的子掩码
}
```

## 调用示例

```cpp
max_submask_le(10, 6);  // 6 = 110, s = 1010，最高冲突位 2，答案 2
max_submask_le(9, 10);  // 10 = 1010, s = 1001，最高冲突位 1，答案 9
max_submask_le(7, 5);   // 5 本身就是 7 的子掩码，答案 5
```

## 与现有版本的差异

- `docs/` 没有位运算小节，建议与 `cf-bit-01` 一起放入 Part 1 新增的 1.8「位运算技巧」。
- 原题解是在线模拟「消去冲突位并累加代价」；这里抽取等价的闭式结论，封装成纯函数，去掉了 `x, y` 同步更新和题目 I/O。
- 与「求子掩码的个数」不同，本模板只求满足上界的最大子掩码。

## 坑点

- 冲突位是 `x_i = 1` 且 `s_i = 0`，必须取**最高**的一位；取最低位会漏掉更高位能带来的更大值。
- 找到最高冲突位后，低位可以无条件取 `s` 的全部 1，因为高位已经严格小于 `x`。
- 没有冲突位时返回 `x`，此时必然有 `x ⊆ s`，不要再清位。
- `1LL << i` 在 `i = 62` 时安全；不要扩展到第 63 位（有符号溢出）。
- 只处理非负整数；`s = 0` 时返回 0。
- 若上界是严格小于 `x`，把参数改成 `x - 1` 再调用。
