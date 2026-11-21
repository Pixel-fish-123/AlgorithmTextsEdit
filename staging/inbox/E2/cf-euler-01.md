---
id: cf-euler-01
title: 补边使无向图存在欧拉回路（奇度点配对）
kind: new
target: new
target_title: 欧拉回路与欧拉路径
tags: [欧拉回路, 图论, DFS, 构造]
source: solutions/codeforces/gym101879C_solution.md
source_commit: eb29d10
complexity: O(n + m)，m 为可选边数
status: pending
compile: pass
recommendation: 可替代
batch: E2
base_hash: ""
summary: 在可选边图上 DFS，把仍为奇度的点与父亲配对加边，使全图度数为偶，从而存在欧拉回路。
---

## 用途

无向连通图存在欧拉回路当且仅当所有点度数为偶数。若已有边固定、还可以从另一张“可选边图” `G` 中选若干条加入，那么加入一条边 `(u,v)` 会同时翻转 `u`、`v` 的度数奇偶性。本模板在每个可选边连通分量内任取一棵生成树，自底向上把仍为奇度的点与父亲配对；若某个分量内奇度点个数为奇数，则无解。适用于“补最少的边使图欧拉”“判断能否加可选边得到欧拉回路”一类构造题。

## 代码

```cpp
// deg[u] 为原图中 u 的度数奇偶性（0/1）。
// G 为可选边组成的无向图。
// 返回能否通过加入若干条 G 中的边，使所有点度为偶数；成功时 added 为所加边。
bool completeEulerParity(int n, vector<int>& deg,
                         const vector<vector<int>>& G,
                         vector<pair<int, int>>& added) {
    vector<int> vis(n + 1, 0);
    added.clear();

    function<bool(int, int)> dfs = [&](int u, int p) -> bool {
        vis[u] = 1;
        for (int v : G[u]) {
            if (v == p || vis[v]) continue;
            if (!dfs(v, u)) return false;
        }
        if (deg[u]) {
            if (p == 0) return false; // 根仍为奇度：该分量奇度点个数为奇数
            deg[u] ^= 1;
            deg[p] ^= 1;
            added.push_back({u, p});
        }
        return true;
    };

    for (int i = 1; i <= n; ++i) {
        if (!vis[i] && !dfs(i, 0)) return false;
    }
    return true;
}
```

## 调用示例

```cpp
vector<int> deg(n + 1, 0);
for (auto [u, v] : requiredEdges) {   // 已有边只记奇偶性
    deg[u] ^= 1;
    deg[v] ^= 1;
}

vector<vector<int>> opt(n + 1);
for (auto [u, v] : optionalEdges) {
    opt[u].push_back(v);
    opt[v].push_back(u);
}

vector<pair<int, int>> added;
bool ok = completeEulerParity(n, deg, opt, added);
```

## 与现有版本的差异

- `docs/` 的 4.3 是 Tarjan 求双连通分量，4.4 是 Tarjan 求强连通分量，4.6 是 2-SAT；没有欧拉回路/欧拉路径小节。
- 建议在 Part 4 新增“欧拉回路与欧拉路径”，放在 4.4 之后、4.5 负环之前或 4.6 之后均可。
- 本模板只负责“选哪些可选边”，不负责输出欧拉回路本身；输出回路可另配 Hierholzer，本节可一并补充。
- 与 `cf-euler-02` 同属欧拉回路小节：本模板解决“补边使图欧拉化”，另一个解决“树的欧拉环游构造”。

## 坑点

- `deg` 存的是奇偶性 `0/1`，不是实际度数；若存实际度数，先对 2 取模。
- 每个可选边连通分量内奇度点个数必须为偶数，否则无解；根节点返回 `false` 正是在判这一点。
- 递归深度可达 `O(n)`，深链会爆栈；必要时改成显式栈的迭代 DFS。
- 失败时 `deg` 和 `added` 可能已被部分修改；需要保留原状态时传副本。
- 本模板只保证所有点度为偶；欧拉回路还要求图连通（原题保证已建边连通），不连通时只能得到若干欧拉回路的并。
- 代码使用 `std::function` 递归，需要 `<functional>`；也可以改成 `auto self` 泛型 lambda 避免这一依赖。
- 只适用于无向图；有向图欧拉回路要求每个点入度等于出度（或起点/终点差 1），不能直接用奇偶配对。
- 自环对度数贡献 2，不影响奇偶性；重边正常处理，但 DFS 里 `vis[v]` 会跳过已访问点，只保留生成树边。
- 可选边图不连通时，各分量独立判断；某个分量无解则整体无解。
