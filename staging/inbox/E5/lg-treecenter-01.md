---
id: lg-treecenter-01
title: 树的重心（含到所有点的距离和）
kind: new
target: new
target_title: 树的重心
tags: [树的重心, 树上问题, DFS]
source: solutions/luogu/P1395_solution.md
source_commit: eb29d10
complexity: O(n) 时间，O(n) 空间
status: pending
compile: pass
recommendation: 强烈推荐
batch: E5
base_hash: ""
summary: 一次 DFS 求子树大小并找出重心（并列取编号最小），可同时求重心到所有点的距离和。
---

## 用途

在无向树（边权为 1）上求**重心**：删除该点后，剩余连通块的最大大小最小。若存在多个重心，本模板取编号最小的一个，便于输出唯一答案。

同时提供 `distance_sum()`：从重心出发再 DFS 一次，求所有点到重心的距离和。该值也是“选一个会议点使所有人到会距离总和最小”的答案。手册目前没有树的重心章节，建议放入 Part 3 数据结构，与 `3.12 LCA`、`3.13 树链剖分` 相邻。

## 代码

```cpp
#include <algorithm>
#include <vector>

struct TreeCentroid {
    int n;
    std::vector<std::vector<int>> g;
    std::vector<int> sz;   // 子树大小
    std::vector<int> mx;   // 删除该点后最大连通块的大小
    int centroid = 0;

    explicit TreeCentroid(int n = 0) { init(n); }

    void init(int n_) {
        n = n_;
        g.assign(n + 1, {});
        sz.assign(n + 1, 0);
        mx.assign(n + 1, 0);
        centroid = 0;
    }

    void add_edge(int u, int v) {
        g[u].push_back(v);
        g[v].push_back(u);
    }

    void dfs_size(int u, int p) {
        sz[u] = 1;
        mx[u] = 0;
        for (int v : g[u]) {
            if (v == p) continue;
            dfs_size(v, u);
            sz[u] += sz[v];
            mx[u] = std::max(mx[u], sz[v]);
        }
        mx[u] = std::max(mx[u], n - sz[u]); // 父亲一侧的连通块
        if (centroid == 0 || mx[u] < mx[centroid] ||
            (mx[u] == mx[centroid] && u < centroid)) {
            centroid = u;
        }
    }

    int find_centroid(int root = 1) {
        centroid = 0;
        dfs_size(root, 0);
        return centroid;
    }

    long long dfs_dist(int u, int p, int d) {
        long long res = d;
        for (int v : g[u]) {
            if (v != p) res += dfs_dist(v, u, d + 1);
        }
        return res;
    }

    long long distance_sum(int root = 1) {
        int c = find_centroid(root);
        return dfs_dist(c, 0, 0);
    }
};
```

## 调用示例

```cpp
TreeCentroid tc(n);
for (int i = 1; i < n; ++i) {
    int u, v;
    std::cin >> u >> v;
    tc.add_edge(u, v);
}
int c = tc.find_centroid();          // 重心编号（并列取最小）
long long sum = tc.distance_sum();   // 重心到所有点的距离和
```

## 与现有版本的差异

- 原题解使用全局数组 `size/f/vis` 与两个全局 DFS 函数，这里封装为结构体，节点编号、建边、查询接口集中，便于直接复制。
- 保留原题“并列取编号最小”的比较，输出稳定。
- 手册无树的重心小节，属于新增内容；`tags.yml` 中已有 `树的重心` 标签，建议与“树的直径”合并为一节。

## 坑点

- 本模板按 1 开始编号，节点范围 `1..n`，`0` 仅作父亲哨兵。
- `mx[u]` 要同时考虑儿子的 `sz[v]` 和父亲一侧的 `n - sz[u]`，漏掉后者会退化成“最大子树”。
- 找重心的 DFS 必须以整棵树的根调用；在子树里调用时 `n - sz[u]` 的含义会变。
- 递归深度最坏为 O(n)，n 很大且树退化成链时可能爆栈；可改为显式栈的迭代 DFS。
- 距离和用 `long long`：n 可达 1e5 以上时 `n * n` 级别会超过 `int`。
