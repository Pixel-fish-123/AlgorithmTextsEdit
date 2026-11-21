---
id: lg-cdq-01
title: CDQ 分治 + 树状数组（动态逆序对 / 三维偏序）
kind: new
target: new
target_title: CDQ 分治
tags: [CDQ分治, 树状数组, 三维偏序]
source: solutions/luogu/P3157_solution.md
source_commit: eb29d10
complexity: O((n + m) log^2(n + m))（每层归并排序 + 树状数组各一个 log；值域为 V 时树状数组部分为 log V）
status: pending
compile: pass
recommendation: 强烈推荐
batch: E5
base_hash: ""
summary: 按时间分治、归并时按位置排序并用树状数组统计值维，支持插入/删除事件的逆序对贡献累计。
---

## 用途

处理“按时间依次插入或删除元素，统计每次操作前逆序对数”一类问题，也可作为三维偏序的 CDQ 框架：

- 第一维：事件发生的时间顺序（CDQ 分治维）；
- 第二维：位置 `pos`（归并时排序）；
- 第三维：值 `val`（树状数组统计）。

每个事件带权 `delta`：插入 `+1`，删除 `-1`。归并时统计两半之间的两类配对：

1. 左半 `pos < 右半 pos` 且左半 `val > 右半 val`；
2. 左半 `pos > 右半 pos` 且左半 `val < 右半 val`。

`ans[qid]` 累计该事件收到的贡献；`qid = 0` 的事件只贡献、不单独查询，可用来汇总初始逆序对总数。动态逆序对的典型用法：

- 初始每个元素作为插入事件，`qid = 0`；
- 第 `i` 次删除作为删除事件，`qid = i`；
- 跑完后 `ans[0]` 是初始逆序对总数，`ans[i]` 是第 `i` 次删除“移除的逆序对数”的相反数；
- 对 `ans` 做前缀和，即得每次删除前的逆序对数。

## 代码

```cpp
#include <algorithm>
#include <vector>

struct Event {
    int pos;    // 第二维：位置
    int val;    // 第三维：值，范围 1..maxv
    int delta;  // 事件权值：插入 +1，删除 -1
    int qid;    // 贡献记入 ans[qid]，0 表示仅贡献
};

struct CDQCounter {
    int maxv;
    std::vector<Event> e;
    std::vector<long long> ans;
    std::vector<int> bit;

    CDQCounter(int maxv, int qcnt)
        : maxv(maxv), ans(qcnt + 1, 0), bit(maxv + 1, 0) {}

    void add_event(int pos, int val, int delta, int qid) {
        e.push_back({pos, val, delta, qid});
    }

    void bit_add(int p, int v) {
        for (; p <= maxv; p += p & -p) bit[p] += v;
    }

    int bit_sum(int p) {
        int s = 0;
        for (; p > 0; p -= p & -p) s += bit[p];
        return s;
    }

    void merge(int l, int r, int mid) {
        // 1) 左半 pos < 右半 pos，统计左半 val > 右半 val
        int p = l - 1;
        for (int j = mid + 1; j <= r; ++j) {
            while (p + 1 <= mid && e[p + 1].pos < e[j].pos) {
                ++p;
                bit_add(e[p].val, e[p].delta);
            }
            ans[e[j].qid] +=
                1LL * e[j].delta * (bit_sum(maxv) - bit_sum(e[j].val));
        }
        for (int i = l; i <= p; ++i) bit_add(e[i].val, -e[i].delta);

        // 2) 左半 pos > 右半 pos，统计左半 val < 右半 val
        p = mid + 1;
        for (int j = r; j > mid; --j) {
            while (p - 1 >= l && e[p - 1].pos > e[j].pos) {
                --p;
                bit_add(e[p].val, e[p].delta);
            }
            ans[e[j].qid] += 1LL * e[j].delta * bit_sum(e[j].val - 1);
        }
        for (int i = mid; i >= p; --i) bit_add(e[i].val, -e[i].delta);

        // 归并排序：按 pos 升序，供上一层使用
        std::sort(e.begin() + l, e.begin() + r + 1,
                  [](const Event& a, const Event& b) { return a.pos < b.pos; });
    }

    void cdq(int l, int r) {
        if (l >= r) return;
        int mid = (l + r) >> 1;
        cdq(l, mid);
        cdq(mid + 1, r);
        merge(l, r, mid);
    }

    // 返回 ans，下标 0..qcnt；调用前用 add_event 按时间顺序加入所有事件
    std::vector<long long> solve() {
        if (!e.empty()) cdq(0, static_cast<int>(e.size()) - 1);
        return ans;
    }
};
```

## 调用示例

```cpp
// a[1..n] 为排列，del[1..m] 为依次删除的值，pos[x] 为 x 的位置
CDQCounter cdq(n, m);
for (int i = 1; i <= n; ++i) cdq.add_event(i, a[i], +1, 0);
for (int i = 1; i <= m; ++i) cdq.add_event(pos[del[i]], del[i], -1, i);

auto ans = cdq.solve();
for (int i = 1; i <= m; ++i) ans[i] += ans[i - 1];
// 输出 ans[0..m-1]：第 i+1 次删除前的逆序对数
```

## 与现有版本的差异

- 原题解把 `N/M/arr/tree/ans` 全部写成全局变量，并在 `solve()` 中直接读入；这里封装为 `CDQCounter`，事件定义与统计分离，便于迁移到其他三维偏序题。
- 保留原写法的两趟归并和“按加入权值取相反数清空树状数组”的技巧，未改动算法。
- 手册没有 CDQ 分治章节，属于新增内容；`tags.yml` 已提议新增 `CDQ 分治`。

## 坑点

- 事件必须按时间顺序 `add_event`；CDQ 递归会破坏原顺序（改为按 `pos` 排序），不能中途再按下标访问原始时间顺序。
- `solve()` 只能调用一次；第二次调用时 `e` 已按 `pos` 排序，会重复统计。
- `val` 必须在 `1..maxv`，树状数组下标从 1 开始；有 0 或负数时先离散化或整体平移。
- `qid` 不能超过构造时传入的 `qcnt`，否则 `ans[qid]` 越界。
- 第一趟的区间是 `pos_i < pos_j`、贡献 `val_i > val_j`；第二趟是 `pos_i > pos_j`、贡献 `val_i < val_j`，两趟方向都不能写反。
- 清空树状数组时按 `-delta` 逐个撤销，不要 `memset` 整个数组，否则复杂度退化。
- 复杂度带值域 `V` 的对数；`val` 范围很大时要先离散化到 `1..n`。
- 事件数 `n + m`，答案与中间贡献用 `long long`，逆序对总数可达 `n(n-1)/2`。
