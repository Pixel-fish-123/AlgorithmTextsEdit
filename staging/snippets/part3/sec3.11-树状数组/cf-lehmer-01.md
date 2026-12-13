---
id: cf-lehmer-01
title: 树状数组求排列的逆序向量（Lehmer 码）
kind: addition
target: '3.11'
tags: [树状数组, 排序, 组合数学]
source: solutions/codeforces/gym106785F_solution.md
source_commit: eb29d10
complexity: O(n log n)
status: pending
compile: pass
recommendation: 可替代
batch: E4
base_hash: ""
summary: 用点加 + 前缀和的树状数组，求排列中每个元素左侧比它小的元素个数。
---

## 用途

对排列 `p[1..n]`，定义 `rank[x]` 为“在 `p` 中 `x` 左边且小于 `x` 的元素个数”。这一组数（逆序向量，也常按值域形式称作 Lehmer 码）唯一确定排列的相对顺序：

- 若两个排列对所有 `x` 的 `rank[x]` 都相同，则它们的相对顺序完全一致；
- 常见用法是比较两个排列的“最长相同相对顺序前缀”、康托展开、或用 rank 是否相等快速判断前缀状态。

从左到右扫描，用 3.11 的 `BITPoint` 维护已经出现的值。先计算 `rank[p[i]] = bit.sum(p[i] - 1)`，再执行 `bit.add(p[i], 1)`。

## 代码

```cpp
#include <vector>

// p 是 1..n 的排列，1-indexed，p[0] 不使用。
// 返回 r[x] = 在 p 中 x 左侧且小于 x 的元素个数。
std::vector<int> lehmer_rank(const std::vector<int>& p) {
    int n = (int)p.size() - 1;
    std::vector<int> bit(n + 1, 0), r(n + 1, 0);

    auto add = [&](int i) {
        for (; i <= n; i += i & -i) ++bit[i];
    };
    auto sum = [&](int i) {
        int s = 0;
        for (; i > 0; i -= i & -i) s += bit[i];
        return s;
    };

    for (int i = 1; i <= n; ++i) {
        r[p[i]] = sum(p[i] - 1);
        add(p[i]);
    }
    return r;
}
```

## 调用示例

```cpp
// p = [3, 1, 4, 2]
std::vector<int> p = {0, 3, 1, 4, 2};
std::vector<int> r = lehmer_rank(p);
// r[1] = 0, r[2] = 1, r[3] = 0, r[4] = 2
```

## 与现有版本的差异

- 3.11 已有普通、差分和双树状数组。这里的 `add`、`sum` 仅为独立运行而保留，合并时可直接复用普通版本，只补排列应用。
- 这里展示的是树状数组在排列上的典型应用。若元素不是 `1..n`，先离散化再用同样的代码。

## 坑点

- 树状数组下标必须从 1 开始；`p[i] - 1` 可能为 0，`sum(0)` 要能正常返回 0。
- 求的是“左侧且严格小于”，所以查询 `p[i] - 1`，不能查 `p[i]`。
- 只适用于排列或已经离散化的互异元素；有重复元素时得到的是“左侧严格小于它的个数”，不是排名。
- 若只需要比较两个排列的公共前缀，可以边扫描边比较 `rank`，发现不同立即停止，不必存完整数组。
