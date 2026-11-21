---
id: ct-dsu-01
title: 并查集（按大小合并 + 路径压缩 + 连通块代表）
kind: new
target: new
target_title: 并查集
tags: [并查集, 图论]
source: solutions/icpc_2025_henan/C_solution.md
source_commit: eb29d10
complexity: 单次合并/查询均摊 O(α(n))，空间 O(n)
status: pending
compile: pass
recommendation: 强烈推荐
batch: E7
base_hash: ""
summary: 带连通块大小、连通块个数和稳定代表元的并查集，便于按连通块分组统计。
---

## 用途

维护无向图的连通性，支持：

- 合并两个点所在连通块；
- 查询两个点是否连通；
- 查询某点所在连通块的大小；
- 查询当前连通块个数；
- 取某点所在连通块的稳定代表元（块内最小编号），可直接作为分组的 key。

`top` 与 `find` 的区别：`find(x)` 返回当前的树根，合并后可能变化；`top[find(x)]` 返回块内最小编号，只会在合并时变小，最终稳定。把两张图的 `top` 组成二元组 `(d1[x], d2[x])`，就能统计“在两张图中都连通”的点对，这是来源题解的核心用法。

手册目前没有并查集小节，建议新增到 Part 3 数据结构（也可放在 Part 4 图论）。标签表中“并查集”的 proposed 也是 new。

依赖：`<vector>`、`<numeric>`（`std::iota`）、`<algorithm>`（`std::swap`、`std::min`）。

## 代码

```cpp
struct DSU {
    std::vector<int> fa, siz, top;
    int comps = 0;  // 连通块个数

    DSU() = default;
    explicit DSU(int n) { init(n); }

    void init(int n) {
        fa.resize(n + 1);
        siz.assign(n + 1, 1);
        top.resize(n + 1);
        std::iota(fa.begin(), fa.end(), 0);
        std::iota(top.begin(), top.end(), 0);
        comps = n;
    }

    int find(int x) {
        return fa[x] == x ? x : fa[x] = find(fa[x]);
    }

    // 合并 a、b；返回是否真的合并
    bool unite(int a, int b) {
        a = find(a);
        b = find(b);
        if (a == b) return false;
        if (siz[a] < siz[b]) std::swap(a, b);
        fa[b] = a;
        siz[a] += siz[b];
        top[a] = std::min(top[a], top[b]);  // 代表元取块内最小编号
        --comps;
        return true;
    }

    void operator()(int a, int b) { unite(a, b); }

    // 连通块代表元（块内最小编号）
    int operator[](int x) { return top[find(x)]; }

    int size(int x) { return siz[find(x)]; }
};
```

## 调用示例

```cpp
DSU d(n);
for (auto [u, v] : edges) d.unite(u, v);

if (d.find(u) == d.find(v)) { /* 连通 */ }
int cnt = d.comps;        // 连通块个数
int sz = d.size(u);       // u 所在块大小
int key = d[u];           // 块内最小编号，可作分组 key

// 两张图的连通块二元组
DSU d1(n), d2(n);
// ... 分别加边 ...
std::map<std::pair<int, int>, int> mp;
for (int i = 1; i <= n; ++i) ++mp[{d1[i], d2[i]}];
```

## 与现有版本的差异

- 手册没有并查集模板，这是新增小节，不存在替换关系。
- 额外维护 `top`：普通的 `find` 只保证同块同根，根编号会随合并方向变化；`top` 固定为块内最小编号，适合在全部合并结束后做分组、哈希或计数。
- 同时维护 `comps`，省去每次重新数根的操作。
- 按大小合并保证树高 `O(log n)`，递归 `find` 不会爆栈；路径压缩后均摊 `O(α(n))`。

## 坑点

- 本模板默认结点编号为 `1..n`，`comps` 初始为 `n`；若使用 `0..n-1`，应传 `n-1` 或自行把 `comps` 设为 `n`。
- `top[x]` 只对根有意义，外部一律通过 `operator[]` 或 `top[find(x)]` 访问。
- 合并时先 `fa[b] = a`，再更新 `top[a] = min(top[a], top[b])`；此时 `top[b]` 仍是原块的合法代表元。
- 只有真正合并（`a != b`）才递减 `comps`，重复边不能重复计数。
- `init(0)` 会保留下标 0 的哨兵，`comps = 0`；不要访问不存在的点。
- 多组数据要重新 `init(n)`，不要只清 `fa` 而漏掉 `siz`、`top`、`comps`。
