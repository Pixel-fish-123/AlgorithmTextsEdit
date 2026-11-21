---
id: lg-lca-01
title: 最近公共祖先（Tarjan 离线 + 并查集）
kind: variant
target: '3.12'
tags: [LCA, Tarjan, 并查集, 树上问题]
source: solutions/luogu/P3379(tarjan)_solution.md
source_commit: eb29d10
complexity: O((n + q) α(n))
status: pending
compile: pass
recommendation: 可替代
batch: E5
base_hash: ""
summary: 把询问挂在两端点，DFS 后序回溯时用并查集合并子树，离线求出所有 LCA。
---

## 用途

给定一棵有根树和全部询问，离线求每次询问两点的最近公共祖先。相比 `3.12` 的倍增做法（在线、单次 O(log n)），Tarjan 离线做法在询问全部已知时做到近似线性 O((n+q)α(n))。

核心不变量：`dfs(u)` 进入时令 `fa[u] = u`；孩子 `v` 的子树整体回溯完后令 `fa[v] = u`。在 `u` 的后序位置回答挂在 `u` 上的询问 `(u, v)`：若 `v` 已访问，则 `find(v)` 就是 LCA。因为此时 `v` 位于某个仍在递归栈上的祖先的已回溯子树里，并查集代表恰好停在该祖先。

## 代码

```cpp
#include <utility>
#include <vector>

struct TarjanLCA {
    int n;
    std::vector<std::vector<int>> g;
    std::vector<std::vector<std::pair<int, int>>> q; // (另一点, 询问编号)
    std::vector<int> fa, vis, ans;

    explicit TarjanLCA(int n = 0) { init(n); }

    void init(int n_) {
        n = n_;
        g.assign(n + 1, {});
        q.assign(n + 1, {});
        fa.assign(n + 1, 0);
        vis.assign(n + 1, 0);
        ans.clear();
    }

    void add_edge(int u, int v) {
        g[u].push_back(v);
        g[v].push_back(u);
    }

    void add_query(int u, int v, int id) {
        q[u].push_back({v, id});
        q[v].push_back({u, id});
        if (static_cast<int>(ans.size()) <= id) ans.resize(id + 1, 0);
    }

    int find(int x) {
        return fa[x] == x ? x : fa[x] = find(fa[x]);
    }

    void dfs(int u) {
        fa[u] = u;
        vis[u] = 1;
        for (int v : g[u]) {
            if (vis[v]) continue;
            dfs(v);
            fa[v] = u; // 子树回溯完毕，整体并入 u
        }
        for (auto [v, id] : q[u]) {
            if (vis[v]) ans[id] = find(v);
        }
    }

    // 返回按询问编号排列的答案
    std::vector<int> solve(int root) {
        dfs(root);
        return ans;
    }
};
```

## 调用示例

```cpp
TarjanLCA lca(n);
for (int i = 1; i < n; ++i) lca.add_edge(edge_u[i], edge_v[i]);

for (int i = 0; i < m; ++i) lca.add_query(query_u[i], query_v[i], i);

std::vector<int> answer = lca.solve(root); // answer[i] 是第 i 个询问的 LCA
```

## 与现有版本的差异

- `3.12` 现有模板是倍增在线做法；本篇是 Tarjan 离线做法，询问全部已知时更快，且代码短、常数小。
- 原题解使用全局 `G/Q/fa/vis/ans` 与全局 `dfs`；这里封装为结构体，并保留“询问挂两端”的写法。
- 两点相同的询问（`u == v`）也能正确处理：访问到 `u` 时 `v` 已标记访问，`find(u)` 返回 `u` 本身。

## 坑点

- 询问必须离线全部读入后再 `solve`；不能边读边答。
- `fa[u] = u` 必须在进入 `dfs(u)` 时设置；只在根设置会导致 `find` 追到 0。
- 回答询问要放在**后序位置**（孩子全部回溯完、`fa[child] = u` 之后），放在前序会得到错误祖先。
- 递归深度最坏 O(n)，n 可达 5e5，链状树在默认栈上可能溢出；可改显式栈或按需扩栈。
- `ans` 按 `add_query` 的 `id` 存放，`id` 必须连续或不越界；本实现会在需要时自动扩容。
- 图必须是一棵连通树；有多个连通块时需对每个未访问点调用 `dfs`，但跨连通块的 LCA 无定义。
