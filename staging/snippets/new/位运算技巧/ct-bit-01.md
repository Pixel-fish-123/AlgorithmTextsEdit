---
id: ct-bit-01
title: 按位贪心：掩码子立方体取最小可行值与最小可行掩码
kind: new
target: new
target_title: 位运算技巧
tags: [位运算, 贪心]
source: solutions/nowcoder_summer_holiday_competition7/A_solution.md
source_commit: eb29d10
complexity: minAtLeast O(B)；minFeasibleMask 做 B+1 次 check，每次 O(nB) 时总计 O(nB^2)
status: pending
compile: pass
recommendation: 仅参考
batch: E7
base_hash: ""
summary: 在固定位与自由位组成的子立方体中求不小于下界的最小数，并从高位到低位确定数值最小的可行掩码。
---

## 用途

两个配套的位运算贪心工具：

1. `minAtLeast(r, mask, lower)`：在集合 `{ r | t : t 是 mask 的子集 }` 中，求不小于 `lower` 的最小数。也就是“固定位为 `r`、自由位为 `mask`”的子立方体里的下界后继。
2. `minFeasibleMask(B, check)`：在 `check` 关于掩码单调（掩码变大不会由可行变不可行）时，从高位到低位确定数值最小的可行掩码。

典型场景：题目允许花代价“购买”某些二进制位，买了之后每个元素的这些位可以任意取 0/1；要求整个序列满足某个单调/大小关系，求最小代价。来源题解正是用它把数组变成非递减：`r = a[i] & ~mask`，再用 `minAtLeast` 取不小于前一个数的最小数。

手册目前没有位运算技巧小节，建议新增到 Part 1 常用技巧，或作为“按位贪心”条目。`minAtLeast` 是可直接复用的核心；`minFeasibleMask` 是框架，`check` 必须按题目自己写，所以整体标为“仅参考”。

依赖：`<functional>`（`std::function`）。

## 代码

```cpp
// 在 { r | t : t 是 mask 的子集 } 中求 >= lower 的最小值；不存在返回 -1。
// 要求 (r & mask) == 0，B 为最高位下标（long long 取 B <= 62）。
long long minAtLeast(long long r, long long mask, long long lower, int B = 62) {
    if ((r | mask) < lower) return -1;
    long long x = r;
    for (int k = B; k >= 0; --k) {
        if ((mask >> k) & 1LL) {
            // 先假设第 k 位取 0，低位全取 1，看能否达到 lower
            if ((x | (mask & ((1LL << k) - 1))) < lower) {
                x |= (1LL << k);
            }
        }
    }
    return x;
}

// 从高位到低位确定数值最小的 mask，使 check(mask) 为真。
// 要求 check 单调：mask 变大（多买位）不会由可行变成不可行。
long long minFeasibleMask(int B, const std::function<bool(long long)>& check) {
    long long ans = 0;
    for (int k = B; k >= 0; --k) {
        long long cand = ans | ((1LL << k) - 1);  // 第 k 位取 0，低位全取 1
        if (!check(cand)) ans |= (1LL << k);       // 第 k 位必须取 1
    }
    return ans;
}
```

## 调用示例

```cpp
// 例：购买掩码 mask 后，a[i] 的 mask 位可任意取 0/1，
// 判断能否把数组变成非递减。
auto feasible = [&](long long mask) -> bool {
    long long pre = 0;
    for (int i = 1; i <= n; ++i) {
        long long r = a[i] & ~mask;                 // 固定位
        long long x = minAtLeast(r, mask, pre);     // 最小的 >= pre 的可达值
        if (x < 0) return false;
        pre = x;                                     // 给后面留最大余地
    }
    return true;
};

long long ans = minFeasibleMask(30, feasible);      // 数值最小的可行掩码
```

## 与现有版本的差异

- 手册没有位运算专题；这是新增内容，建议放在 Part 1 的常用技巧，标题可用“位运算技巧”或“按位贪心”。
- `minAtLeast` 是通用子程序：只要“某些位固定、某些位自由”，就能用它求下界后继；不需要把子立方体里的数全部枚举。
- `minFeasibleMask` 体现了“高位优先、低位全 1 作为最宽松假设”的贪心框架。它与“从高位到低位试填答案”的二分类似，但这里试的是掩码的每一位。
- 来源题解还用这个框架求“最小总花费”，因为花费就是掩码的数值；若代价不是二进制权值，不能直接套用。

## 坑点

- `minAtLeast` 要求 `(r & mask) == 0`。调用前先写 `r = a[i] & ~mask`，否则 `r | t` 的含义不对。
- 两个函数都只适用于非负整数；负数的补码位序与数值序不一致，不能直接套用。
- `minFeasibleMask` 的 `check` 必须满足单调性：掩码可行，则它的超集也可行。否则逐位贪心会得到错误答案。
- 调用 `minFeasibleMask` 前要确认至少存在一个可行掩码（例如全 1 掩码可行），否则返回的全 1 掩码也未必可行。
- 位宽 `B` 不要超过 62；`1LL << 63` 是符号位，会溢出。`int` 版本应把 `1LL` 换成 `1` 并限制 `B <= 30`。
- `minAtLeast` 返回 `-1` 表示不存在；合法值可能是 0，不能只写 `if (x)` 判断失败。
- `minFeasibleMask` 求的是数值最小，不是位数最少；在高位权值更大的代价模型里才等价于最小花费。
- `(1LL << k) - 1` 在 `k = 62` 时仍然安全；`k = 63` 不要使用。
