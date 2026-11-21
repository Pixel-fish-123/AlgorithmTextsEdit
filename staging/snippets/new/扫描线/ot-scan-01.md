---
id: ot-scan-01
title: 区间最大重叠（扫描线 + 小根堆）
kind: new
target: new
target_title: 扫描线
tags: [贪心, 扫描线, 堆, 排序]
source: solutions/greedy_tuition/1_solution.md
source_commit: eb29d10
complexity: O(n log n)
status: pending
compile: pass
recommendation: 强烈推荐
batch: E8
base_hash: ""
summary: 按左端点扫描、堆维护未结束线段的右端点，求同一位置被最多多少条线段覆盖。
---

## 用途

- 给定 `n` 条线段 `[l, r]`，求某个位置最多被多少条线段同时覆盖。
- 本模板按“首尾相接不算重合”实现：`[1,2]` 与 `[2,3]` 的重叠数为 0。若题目把端点相接也算重叠，把弹出条件 `pq.top() <= l` 改成 `pq.top() < l`。
- 复杂度与坐标值域无关，不需要离散化；`n <= 1e6` 可用。
- 与 3.6 单调队列的区别：这里不要求窗口长度固定，堆里维护的是“当前仍未结束的区间集合”，只关心集合大小。
- 与线段树/差分的关系：差分数组要求坐标是整数且值域小；线段树能带权但代码长。本模板是纯扫描 + 堆，最轻量。

## 代码

```cpp
// 返回同一位置最多被多少条线段严格覆盖（首尾相接不算重合）
int max_overlap(vector<pair<int, int>> seg) {
    sort(seg.begin(), seg.end());
    priority_queue<int, vector<int>, greater<int>> pq;  // 活动线段的右端点
    int ans = 0;
    for (auto [l, r] : seg) {
        while (!pq.empty() && pq.top() <= l) pq.pop();  // 已在 l 之前或 l 处结束
        pq.push(r);
        ans = max(ans, (int)pq.size());
    }
    return ans;
}
```

## 调用示例

```cpp
vector<pair<int, int>> seg = {{1, 3}, {2, 3}, {4, 8}};
cout << max_overlap(seg) << '\n';  // 2

// 端点相接也算重叠时：
// while (!pq.empty() && pq.top() < l) pq.pop();
```

## 与现有版本的差异

- 手册目前没有“区间最大重叠/扫描线”小节，建议在 Part 3 数据结构新增“扫描线”小节，接在 3.6 单调队列之后；也可放在 Part 1 作为基础技巧。
- 比差分数组通用：不要求坐标为整数、不要求值域小；比线段树短很多，且不需要懒标记。
- 该写法只统计最大重叠数，不直接给出具体位置；若需要位置，把当前 `l` 一并记录即可。

## 坑点

- `seg` 按 `(l, r)` 字典序排序即可；只按 `l` 排序也不会错，因为堆会自动处理右端点。
- 弹出条件对应“严格重叠”：`pq.top() <= l` 表示该线段在 `l` 处已经结束或刚好相接。闭区间重叠改成 `< l`。
- 先弹后入堆的语义最清楚：弹出的是已经结束的线段，当前线段 `r > l`，刚入堆时不会被误弹。
- 题目保证 `l < r`；若允许退化线段 `l == r`，需要先明确它算不算覆盖一个点，再调整弹出条件。
- 答案是堆出现过的最大 `size()`，不是循环结束时的 `size()`。
