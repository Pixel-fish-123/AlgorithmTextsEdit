---
id: cf-dijkstra-01
title: 最大值 Dijkstra（最大瓶颈路 / 最晚出发时间）
kind: variant
target: '4.1'
tags: [最短路, 堆]
source: solutions/codeforces/gym106728F_solution.md
source_commit: eb29d10
complexity: O((n + m) log n)，空间 O(n + m)
status: pending
compile: pass
recommendation: 可替代
batch: E3
base_hash: ""
summary: 把 Dijkstra 的松弛改成 max/min，求最大瓶颈路或最晚出发时间。
---

## 用途

普通 Dijkstra 求「路径边权和的最小值」；把松弛换成「最大化最小值」就得到最大值型 Dijkstra，常见于：

- **最大瓶颈路**：路径的瓶颈是路径上最小的边权，求 $s$ 到每个点所有路径中瓶颈的最大值；
- **最晚出发时间**：边有通行时间 $t$ 和淹没时刻 $h$，从 $u$ 出发需满足 $T + t \le h$，求还能到达终点的最晚 $T$（本题 gym106728F）；
- 最大剩余容量、最大最小距离等「最大化最小值」问题。

使用条件：转移函数关于当前 `dist` 单调不减，且沿边更新后的值不大于旧值（类比普通 Dijkstra 的非负边权），这样堆顶取出后不会再被更新。

## 代码

```cpp
#include <vector>
#include <queue>
#include <algorithm>

using LL = long long;

const LL DIJKSTRA_INF = 4000000000000000000LL;

struct Edge {
    int to;
    LL cap;
};

// 最大瓶颈路：dist[v] = 从 s 到 v 的所有路径中「最小边权」的最大值
// 不可达为 -DIJKSTRA_INF；dist[s] = DIJKSTRA_INF
std::vector<LL> widestPath(int n, const std::vector<std::vector<Edge>>& g, int s) {
    std::vector<LL> dist(n + 1, -DIJKSTRA_INF);
    std::priority_queue<std::pair<LL, int>> pq;
    dist[s] = DIJKSTRA_INF;
    pq.push({dist[s], s});
    while (!pq.empty()) {
        auto [d, u] = pq.top();
        pq.pop();
        if (d != dist[u]) continue;   // 过期元素
        for (const Edge& e : g[u]) {
            LL nd = std::min(d, e.cap);
            if (nd > dist[e.to]) {
                dist[e.to] = nd;
                pq.push({nd, e.to});
            }
        }
    }
    return dist;
}
```

## 调用示例

```cpp
int n, m;
std::vector<std::vector<Edge>> g(n + 1);
g[u].push_back({v, w});          // 无向图再加 g[v].push_back({u, w})
auto dist = widestPath(n, g, 1);
// dist[v] == -DIJKSTRA_INF 表示不可达

// 最晚出发时间：边存 {to, h, t}，把松弛改成
// LL nd = std::min(d, e.h) - e.t;
```

## 与现有版本的差异

- `docs/` 4.1 的 dijkstra 求最小和，出堆时用 `vis` 标记；本模板求最大值，不需要 `vis`，用 `d != dist[u]` 跳过过期元素。
- 结构只改三处：`dist` 初值与源点初值、优先队列方向、松弛函数。
- 建议作为 4.1 的 `variant` 子模板，标题「最大值 Dijkstra（最大瓶颈路 / 最晚出发时间）」。
- 原题代码的堆弹出写法较绕（内层 `while` 找非过期元素）；这里改成标准的「取堆顶、过期则 `continue`」，逻辑等价且更易读。

## 坑点

- `DIJKSTRA_INF` 必须大于所有可能的瓶颈值；若边权可达 $10^{18}$，要换更大的哨兵或 `__int128`。
- 松弛必须保证 `nd <= d`，否则出堆后仍可能被更新，贪心不成立。
- `if (d != dist[u]) continue;` 不能省，否则过期元素会重复松弛。
- 无向图要加两条有向边。
- 若求「最小化最大值」（最小瓶颈路），把 `max` / `min` 对调并使用小根堆。
- 最晚出发时间可能为负，`dist` 必须用 `long long`，不要用无符号类型。
- 原题的 `t >= 1` 保证新值严格小于旧值；若 `t = 0` 仍然正确，但相等值可能重复入堆，复杂度略升。

