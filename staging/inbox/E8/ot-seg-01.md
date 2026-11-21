---
id: ot-seg-01
title: 区间赋值 + 区间最大值线段树
kind: addition
target: '3.10'
tags: [线段树, 离散化, 二分]
source: solutions/leetcode/leetcode699_solution.md
source_commit: eb29d10
complexity: 初始化 O(n)，每次赋值或查询 O(log n)
status: pending
compile: pass
recommendation: 可替代
batch: E8
base_hash: ""
summary: 带赋值懒标记的线段树，支持区间整体覆盖与区间最大值查询，常配合端点离散化处理落块/天际线。
---

## 用途

- 维护一个数组，支持把 `[l, r]` 全部赋为 `v`，以及查询 `[l, r]` 的最大值。
- 典型题目：掉落的方块（leetcode699）、天际线、区间覆盖高度、扫描线求轮廓。
- 坐标值域很大时，先把所有区间端点收集起来排序去重，映射到 `1..n`，再用本模板；离散化本身见 1.3。
- 与 3.10 的关系：现有 `SegTree` 支持区间赋值 + 区间和、区间加；这里补“区间赋值 + 区间最大值”这一组合。赋值标记比加减标记简单，不需要 `add`。
- 依赖：`n >= 1`，区间下标为 `1..n`，初始值全为 0；若初始值不是 0，需要在构造时建树或逐点赋值。

## 代码

```cpp
struct SegMaxAssign {
    int n;
    vector<int> mx, tag;            // mx 区间最大值，tag 赋值懒标记
    static constexpr int NO_TAG = INT_MIN;

    explicit SegMaxAssign(int _n)
        : n(_n), mx(4 * _n + 5, 0), tag(4 * _n + 5, NO_TAG) {}

    void apply(int p, int v) {
        mx[p] = v;
        tag[p] = v;
    }

    void pushdown(int p) {
        if (tag[p] != NO_TAG) {
            apply(p << 1, tag[p]);
            apply(p << 1 | 1, tag[p]);
            tag[p] = NO_TAG;
        }
    }

    void range_assign(int ql, int qr, int v) {
        range_assign(1, 1, n, ql, qr, v);
    }

    int range_max(int ql, int qr) {
        return range_max(1, 1, n, ql, qr);
    }

    void range_assign(int p, int l, int r, int ql, int qr, int v) {
        if (ql <= l && r <= qr) {
            apply(p, v);
            return;
        }
        pushdown(p);
        int mid = (l + r) >> 1;
        if (ql <= mid) range_assign(p << 1, l, mid, ql, qr, v);
        if (qr > mid) range_assign(p << 1 | 1, mid + 1, r, ql, qr, v);
        mx[p] = max(mx[p << 1], mx[p << 1 | 1]);
    }

    int range_max(int p, int l, int r, int ql, int qr) {
        if (ql <= l && r <= qr) return mx[p];
        pushdown(p);
        int mid = (l + r) >> 1, ans = INT_MIN;
        if (ql <= mid) ans = max(ans, range_max(p << 1, l, mid, ql, qr));
        if (qr > mid) ans = max(ans, range_max(p << 1 | 1, mid + 1, r, ql, qr));
        return ans;
    }
};
```

## 调用示例

```cpp
// xs 为所有端点排序去重后的数组
vector<int> xs = {1, 4, 6, 9};
SegMaxAssign seg((int)xs.size());

auto id = [&](int v) {
    return (int)(lower_bound(xs.begin(), xs.end(), v) - xs.begin()) + 1;
};

int l = id(4), r = id(6);
int h = seg.range_max(l, r) + 5;
seg.range_assign(l, r, h);
cout << seg.range_max(1, (int)xs.size()) << '\n';  // 5
```

## 与现有版本的差异

- 3.10 的 `SegTree` 用 `sum` 维护区间和，`pushup` 是加法；本模板把 `sum` 换成 `mx`，`pushup` 改成取 `max`。
- 因为只需要区间赋值，`apply` 直接覆盖 `mx` 和 `tag`，不需要处理“赋值标记与加法标记的先后顺序”；代码比 3.10 的版本短。
- 若同时需要区间加和区间赋值，应使用 3.10 的完整版本扩展，而不是本模板。
- 建议作为 3.10 的“区间赋值 + 区间最大值”子模板，配合 1.3 离散化使用。

## 坑点

- `NO_TAG = INT_MIN` 要求赋值 `v` 不可能是 `INT_MIN`；若可能，改用 `long long` 的 `LLONG_MIN`，或额外开一个 `bool has_tag[]`。
- `n == 1` 时 `4 * n + 5` 足够；递归节点编号最大到 `4n`，不要只开 `2n`。
- `pushdown` 只下传赋值标记；因为进入非全覆盖分支时必然有 `l < r`，不会在叶子节点上把标记传给越界的孩子。
- `range_max` 在无交集时返回 `INT_MIN`；调用方要保证 `1 <= ql <= qr <= n`，不要用它直接处理空区间。
- 初始值全为 0。若题目初始高度不是 0，需要先建树或对每个位置 `range_assign(i, i, init[i])`。
- 离散化后线段树维护的是“端点编号”，不是原坐标长度；赋值/查询只关心编号区间，不需要维护区间长度。
