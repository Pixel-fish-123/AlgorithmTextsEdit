---
id: ot-huffman-01
title: 双队列线性哈夫曼合并
kind: variant
target: '3.7'
tags: [贪心, 排序]
source: solutions/greedy_tuition/3_solution.md
source_commit: eb29d10
complexity: O(n + V)，V 为权值值域
status: pending
compile: pass
recommendation: 可替代
batch: E8
base_hash: ""
summary: 权值桶排序后用“原序列 + 新合并序列”两个单调队列 O(1) 取最小两堆，求最小合并代价。
---

## 用途

- 合并果子/最优合并问题：每次取当前最小的两堆合并，代价为两堆之和，求把 `n` 堆合成一堆的最小总代价（即哈夫曼树的带权路径长度）。
- 当 `n` 很大（如 `1e7`）且 `a[i]` 值域很小（如 `1e5`）时，`priority_queue` 的 `O(n log n)` 会超时；本模板为 `O(n + V)`。
- `huffman_merge` 只负责“给定升序权值后的双队列合并”，若权值已经有序可直接调用；`counting_sort_values` 负责小值域桶排序。
- 与 3.7 现有模板的关系：现有模板用 `priority_queue` 建哈夫曼树并求编码，是 `O(n log n)`；本模板是只求合并代价的线性变体，不替换原模板。
- 依赖：`counting_sort_values` 要求 `0 <= a[i] <= V`；`huffman_merge` 要求传入的 `w` 已升序。

## 代码

```cpp
// 值域 [0, V] 的计数排序，返回升序权值
vector<long long> counting_sort_values(const vector<int>& a, int V) {
    vector<int> cnt(V + 1, 0);
    for (int x : a) cnt[x]++;
    vector<long long> b;
    b.reserve(a.size());
    for (int v = 0; v <= V; v++) {
        while (cnt[v] > 0) {
            b.push_back(v);
            cnt[v]--;
        }
    }
    return b;
}

// w 必须已升序；返回最小总合并代价
long long huffman_merge(const vector<long long>& w) {
    int n = (int)w.size();
    if (n <= 1) return 0;
    vector<long long> merged;
    merged.reserve(n - 1);
    int i = 0, j = 0;
    auto pop_min = [&]() -> long long {
        if (i < n && (j >= (int)merged.size() || w[i] <= merged[j])) {
            return w[i++];
        }
        return merged[j++];
    };
    long long ans = 0;
    for (int k = 0; k < n - 1; k++) {
        long long x = pop_min();
        long long y = pop_min();
        ans += x + y;
        merged.push_back(x + y);
    }
    return ans;
}
```

## 调用示例

```cpp
int V = 100000;
auto w = counting_sort_values(a, V);   // a[i] 必须在 [0, V]
long long cost = huffman_merge(w);

// 已有升序权值时可直接调用：
long long cost2 = huffman_merge({1, 2, 3, 4});  // 19
```

## 与现有版本的差异

- 3.7 的 `priority_queue` 版本同时建树、求编码，适合需要编码的场景；本模板只算合并代价，省掉堆的 `log`，`n = 1e7` 时差距明显。
- 正确性依赖两个队列都单调：`w` 是升序原序列；`merged` 中后合并出的权值不小于先合并出的权值（每次取的都是当时全局最小两堆）。
- 建议作为 3.7 的“线性合并 / 双队列”变体，排在现有建树模板之后。

## 坑点

- 值域 `V` 远大于 `n log n` 时，桶排序的 `O(V)` 反而不如直接 `std::sort`；此时先排序再调用 `huffman_merge`，仍比堆常数小。
- 合并代价可能超过 `int`，用 `long long` 累加；若 `n = 1e7`，`vector<long long>` 约占 80MB，内存紧张时可改 `int`（前提是答案在 `int` 范围内）。
- `n <= 1` 时没有合并操作，返回 0。
- `pop_min` 中的 `j >= (int)merged.size()` 必须判断；总弹出次数恰好为 `2(n-1)`，不会取空。
- 双队列的单调性依赖“每次取全局最小两堆”，不能任意改变合并顺序。
