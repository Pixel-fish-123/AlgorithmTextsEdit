---
id: ct-seg-01
title: 线段树：区间赋值、区间和与第 k 个空位
kind: addition
target: '3.10'
tags: [线段树, 二分, 区间赋值]
source: solutions/hdu/hdu4614_solution.md
source_commit: eb29d10
complexity: 建树 O(n)，区间赋值/查询 O(log n)，kthZero O(log^2 n)
status: pending
compile: pass
recommendation: 强烈推荐
batch: E7
base_hash: ""
summary: 维护 0/1 序列的区间覆盖与区间和，并支持从某位置起查找第 k 个 0，适合插花、分房、座位分配等模型。
---

## 用途

维护一个长度为 `n` 的 0/1 序列，支持：

- 区间整体赋值为 0 或 1；
- 区间求和（即区间内 1 的个数）；
- 从某个位置 `from` 开始，找第 `k` 个 0 的位置。

典型模型：花瓶插花、酒店房间分配、连续座位占用。把“空”记 0、“占用”记 1，插入一段时先数后缀空位数，再找第 1 个和第 `c` 个空位，最后把整段赋 1。

与手册 3.10 的关系：3.10 已给出动态开点、支持区间加/区间赋值的线段树，但没有“第 k 个 0”这类顺序统计查询。本模板是 0/1 赋值的精简版，补上 `kthZero`，作为 3.10 的子模板收进去即可，不替换原模板。

依赖：`<vector>`；调用示例里的 `std::min` 还需要 `<algorithm>`。

## 代码

```cpp
struct SegTree01 {
    int n = 0;
    std::vector<int> sum;   // 区间内 1 的个数
    std::vector<int> lazy;  // -1 无标记，0/1 表示整段赋值

    SegTree01() = default;
    explicit SegTree01(int n_) { init(n_); }

    void init(int n_) {
        n = n_;
        sum.assign(4 * n + 5, 0);
        lazy.assign(4 * n + 5, -1);
    }

    void apply(int p, int l, int r, int v) {
        sum[p] = v * (r - l + 1);
        lazy[p] = v;
    }

    void pushdown(int p, int l, int r) {
        if (lazy[p] == -1 || l == r) return;
        int mid = (l + r) >> 1;
        apply(p << 1, l, mid, lazy[p]);
        apply(p << 1 | 1, mid + 1, r, lazy[p]);
        lazy[p] = -1;
    }

    void assign(int p, int l, int r, int ql, int qr, int v) {
        if (ql <= l && r <= qr) {
            apply(p, l, r, v);
            return;
        }
        pushdown(p, l, r);
        int mid = (l + r) >> 1;
        if (ql <= mid) assign(p << 1, l, mid, ql, qr, v);
        if (qr > mid) assign(p << 1 | 1, mid + 1, r, ql, qr, v);
        sum[p] = sum[p << 1] + sum[p << 1 | 1];
    }

    void assign(int l, int r, int v) { assign(1, 1, n, l, r, v); }

    int query(int p, int l, int r, int ql, int qr) {
        if (ql <= l && r <= qr) return sum[p];
        pushdown(p, l, r);
        int mid = (l + r) >> 1, ans = 0;
        if (ql <= mid) ans += query(p << 1, l, mid, ql, qr);
        if (qr > mid) ans += query(p << 1 | 1, mid + 1, r, ql, qr);
        return ans;
    }

    int query(int l, int r) { return query(1, 1, n, l, r); }

    // 在 [from, n] 中找第 k 个 0 的位置（1-index），不存在返回 0
    int kthZero(int from, int k) {
        if (from > n || k <= 0) return 0;
        int zero = (n - from + 1) - query(from, n);
        if (zero < k) return 0;
        int l = from, r = n, ans = 0;
        while (l <= r) {
            int mid = (l + r) >> 1;
            int z = (mid - from + 1) - query(from, mid);
            if (z >= k) {
                ans = mid;
                r = mid - 1;
            } else {
                l = mid + 1;
            }
        }
        return ans;
    }
};
```

## 调用示例

```cpp
SegTree01 seg(n);                    // 初始全 0，下标 1..n
seg.assign(l, r, 1);                 // [l, r] 全部置 1
int ones = seg.query(l, r);          // 区间内 1 的个数

int from = 5, need = 3;
int zero = (n - from + 1) - seg.query(from, n);
int c = std::min(zero, need);
if (c > 0) {
    int st = seg.kthZero(from, 1);   // 第一个空位
    int ed = seg.kthZero(from, c);   // 第 c 个空位
    seg.assign(st, ed, 1);           // 这段空位全部占用
}
```

## 与现有版本的差异

- 3.10 的 `SegTree` 同时支持区间加和区间赋值，通用性更强；本模板只处理 0/1 赋值，`lazy` 用 `-1` 表示无标记，代码更短。
- 新增 `kthZero`：先用一次后缀查询判断是否有第 `k` 个 0，再在 `[from, n]` 上二分前缀零的个数。二分加查询是 `O(log^2 n)`，与原题解一致。
- 若单次操作量很大，可把 `kthZero` 改成线段树下降：在节点上维护零的个数，递归时先看左儿子，整体降到 `O(log n)`。本模板保留题解的二分写法，便于理解和直接复制。

## 坑点

- 所有下标按 1-index 使用，`kthZero` 返回 0 表示“不存在”，合法位置一定从 1 开始。
- `lazy` 必须初始化为 `-1`，不能用 0 表示“无标记”，否则与“整段赋 0”混淆。
- `pushdown` 在叶子节点直接返回，避免 `p << 1` 越界。
- `kthZero` 必须先检查后缀零的总数，否则二分可能收敛到 0 或越界位置。
- 多组数据要重新 `init(n)`，同时清空 `sum` 和 `lazy`。
- 二分版本是 `O(log^2 n)`；`n, m` 达到 `10^6` 级别时建议改成线段树下降的 `O(log n)` 写法。
