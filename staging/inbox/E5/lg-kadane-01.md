---
id: lg-kadane-01
title: 最大子段和（Kadane 线性扫描）
kind: new
target: new
target_title: 最大子段和（Kadane）
tags: [线性DP, 前缀和]
source: solutions/luogu/P1115_solution.md
source_commit: eb29d10
complexity: O(n) 时间，O(1) 额外空间
status: pending
compile: pass
recommendation: 仅参考
batch: E5
base_hash: ""
summary: 求非空连续子段的最大和，滚动变量实现 O(n) 时间 O(1) 空间。
---

## 用途

求一个序列中**非空连续子段**的最大和。设 `cur` 为以当前位置结尾的最大子段和，则
`cur = max(cur + a[i], a[i])`，全局答案取所有 `cur` 的最大值。

适用条件：子段必须非空；若允许空段，则把答案初值改为 0。与现有手册的关系：手册目前没有线性 DP / 最大子段和章节，建议在 Part 2 的 `2.5 子集枚举与 SOS DP` 之后新增一节，或放入未来的“线性 DP”小节。

## 代码

```cpp
#include <algorithm>
#include <cstddef>
#include <vector>

// 返回非空连续子段的最大和；调用前保证 a 非空。
template <class T>
T max_subarray_sum(const std::vector<T>& a) {
    T best = a[0];
    T cur = a[0];
    for (std::size_t i = 1; i < a.size(); ++i) {
        cur = std::max(cur + a[i], a[i]);
        best = std::max(best, cur);
    }
    return best;
}
```

## 调用示例

```cpp
std::vector<long long> a = {-2, 1, -3, 4, -1, 2, 1, -5, 4};
long long ans = max_subarray_sum(a); // 6，对应子段 [4, -1, 2, 1]
```

## 与现有版本的差异

- 原题解使用 `dp[N+1]` 数组，空间 O(n)；这里只保留 `cur` 与 `best` 两个变量，空间降为 O(1)。
- 模板化元素类型，`int` / `long long` 均可直接使用。
- 手册无对应小节，属于新增基础算法，不替换任何现有模板。

## 坑点

- 必须用 `best = a[0]` 初始化，不能初始化为 0，否则全负数序列会错误地返回空段和 0。
- `cur + a[i]` 可能溢出，元素绝对值大或 n 大时用 `long long`（必要时 `__int128`）。
- 序列为空时 `a[0]` 越界，调用前需单独处理 n = 0。
- 若题目允许空子段，答案初值改为 0，并让 `cur = max(cur + a[i], T(0))`。
