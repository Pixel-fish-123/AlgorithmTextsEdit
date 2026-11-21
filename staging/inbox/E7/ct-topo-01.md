---
id: ct-topo-01
title: 小根堆拓扑排序（字典序最小拓扑序 / 判环）
kind: new
target: new
target_title: 拓扑排序
tags: [拓扑排序, 图论, 堆]
source: solutions/icpc_2026_online_ver1/C_solution.md
source_commit: eb29d10
complexity: O((n + m) log n)，空间 O(n + m)
status: pending
compile: pass
recommendation: 强烈推荐
batch: E7
base_hash: ""
summary: 用优先队列每次取最小编号点的 Kahn 拓扑排序，返回字典序最小拓扑序，并用出队点数判环。
---

## 用途

对有向图做拓扑排序：

- 图无环时返回字典序最小的拓扑序（每次从入度为 0 的点中取编号最小的）；
- 图有环时返回空 `vector`，用出队点数是否等于 `n` 判环。

适用于“约束是若干条严格不等式，求一个合法顺序”的题目。来源题解还证明了：在区间约束形成的偏序图上，字典序最小的拓扑序同时使逆序对最少；这个结论依赖具体约束结构，但“小根堆 Kahn”本身是通用模板。

手册目前没有拓扑排序小节，建议新增到 Part 4 图论。若只需要任意拓扑序，把 `priority_queue` 换成普通 `queue` 可做到 `O(n + m)`；需要字典序最小时才用本模板。

依赖：`<vector>`、`<queue>`、`<functional>`（`std::greater`）。

## 代码

```cpp
// 返回字典序最小的拓扑序；若图有环，返回空 vector
std::vector<int> topoSort(int n, const std::vector<std::vector<int>>& g,
                          std::vector<int> indeg) {
    std::priority_queue<int, std::vector<int>, std::greater<int>> pq;
    for (int i = 1; i <= n; ++i) {
        if (indeg[i] == 0) pq.push(i);
    }
    std::vector<int> order;
    order.reserve(n);
    while (!pq.empty()) {
        int u = pq.top();
        pq.pop();
        order.push_back(u);
        for (int v : g[u]) {
            if (--indeg[v] == 0) pq.push(v);
        }
    }
    if ((int)order.size() < n) return {};
    return order;
}
```

## 调用示例

```cpp
int n, m;
std::vector<std::vector<int>> g(n + 1);
std::vector<int> indeg(n + 1, 0);

// 加一条 u -> v 的边（表示 u 必须排在 v 前面）
g[u].push_back(v);
++indeg[v];

std::vector<int> order = topoSort(n, g, indeg);
if (order.empty()) {
    // 有环，无合法拓扑序
} else {
    for (int x : order) std::cout << x << ' ';
}
```

## 与现有版本的差异

- 手册没有拓扑排序模板，这是新增小节，建议放在 Part 4 图论的最短路、生成树之后。
- 与普通 Kahn 的唯一区别是用 `priority_queue<int, vector<int>, greater<int>>` 代替 `queue`，每次取当前可用的最小编号，得到字典序最小的拓扑序。
- `indeg` 按值传入，函数内部会把它减到 0；调用方的入度数组保持不变，方便复用或再次建图。
- 判环直接看 `order.size() < n`，不需要额外 DFS 或染色。

## 坑点

- 本模板按 1-index 使用，`g` 必须有 `n + 1` 个元素；`n = 0` 时返回空 `vector`，和“有环”无法区分，空图请单独处理。
- `indeg` 是按值传参，函数内会修改副本；不要误以为调用后原数组被更新。
- 重边会让入度重复累加，但 Kahn 仍然正确；如果题目要求去重，建图时先处理。
- 多组数据要清空 `g[1..n]` 和 `indeg[1..n]`；只清 `vector` 的 `size` 不会释放旧边。
- 小根堆版本是 `O((n + m) log n)`；`n, m` 达到 `10^6` 且不要求字典序时，改用普通队列。
- 拓扑序不唯一；题目若要求“逆序对最少”等额外最优性，必须确认该性质对当前约束成立，不能直接套用来源题解的证明。
