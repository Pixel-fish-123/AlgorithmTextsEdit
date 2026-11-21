---
id: lg-dsu-01
title: 扩展域并查集（敌人并查集 / 二染色约束）
kind: new
target: new
target_title: 并查集
tags: [并查集, 二分图, 扩展域并查集]
source: solutions/luogu/P1525_solution.md
source_commit: eb29d10
complexity: O((n + m) α(n))（不含排序）
status: pending
compile: pass
recommendation: 强烈推荐
batch: E5
base_hash: ""
summary: 用 2n 个扩展域维护“两点必须不同集合”的约束，冲突时立即返回 false，可做敌人并查集与二分图判定。
---

## 用途

维护若干条形如“`x` 与 `y` 必须属于不同集合”的约束（例如把罪犯分到两座监狱、把点黑白染色）。每个元素 `x` 拆成两个域：

- `x`：表示 `x` 在集合 0；
- `x + n`：表示 `x` 在集合 1。

加入约束 `x != y` 时，合并 `(x, y+n)` 与 `(x+n, y)`。若在加入前发现 `find(x) == find(y)`，说明此前的约束已经强制 `x`、`y` 同集合，当前约束矛盾。

常见用法：把带权冲突边按权值从大到小排序，依次加入“必须分开”的约束；第一次矛盾时的边权就是“同色边最大权值最小”的答案。手册没有并查集章节，`tags.yml` 已提议新增 `并查集`，建议放在 Part 4 图论。

## 代码

```cpp
#include <algorithm>
#include <numeric>
#include <vector>

struct DSU {
    std::vector<int> fa, sz;

    explicit DSU(int n = 0) : fa(n + 1), sz(n + 1, 1) {
        std::iota(fa.begin(), fa.end(), 0);
    }

    int find(int x) {
        return fa[x] == x ? x : fa[x] = find(fa[x]);
    }

    bool unite(int a, int b) {
        a = find(a);
        b = find(b);
        if (a == b) return false;
        if (sz[a] < sz[b]) std::swap(a, b);
        fa[b] = a;
        sz[a] += sz[b];
        return true;
    }

    bool same(int a, int b) {
        return find(a) == find(b);
    }
};

// 扩展域并查集：元素编号 1..n，x 与 x+n 分别表示两个互斥的域。
struct BipartiteDSU {
    int n;
    DSU dsu;

    explicit BipartiteDSU(int n = 0) : n(n), dsu(2 * n) {}

    // 加入约束“x 与 y 必须不同域”；若与已有约束矛盾返回 false。
    bool must_differ(int x, int y) {
        if (dsu.same(x, y)) return false;
        dsu.unite(x, y + n);
        dsu.unite(x + n, y);
        return true;
    }

    bool same_side(int x, int y) {
        return dsu.same(x, y);
    }
};
```

## 调用示例

```cpp
struct Edge { int u, v, w; };
std::sort(e.begin(), e.end(), [](const Edge& a, const Edge& b) {
    return a.w > b.w;
});

BipartiteDSU d(n);
int answer = 0;
for (const Edge& x : e) {
    if (!d.must_differ(x.u, x.v)) { answer = x.w; break; }
}
```

## 与现有版本的差异

- 原题解使用全局 `fa[MAXL * 2]` 与 `get/merge` 两个函数；这里封装成 `DSU` + `BipartiteDSU`，接口明确，可在任意题中复用。
- `DSU` 增加按大小合并，避免仅路径压缩时树高退化。
- 手册无并查集小节，属于新增内容，不替换现有模板。

## 坑点

- `BipartiteDSU` 的编号是 1..n，内部数组开到 2n；传入 0 会用到 `0+n` 这个合法下标，但语义上应保持 1 开始。
- `must_differ` 必须先判断 `same(x, y)`；若已同域，再合并会把矛盾掩盖掉。
- 只维护“不同域”关系，不维护距离/权值；需要带权并查集时不能用这个模板。
- 并查集路径压缩是递归写法，极端情况下递归深度为树高；按大小合并后为 O(log n)，仍建议 n 很大时改成迭代。
- 约束矛盾只说明当前图不是二分图；“答案 0”等边界需由题目逻辑另行处理。
