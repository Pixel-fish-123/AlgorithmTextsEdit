---
id: lg-cdq-02
title: CDQ 分治 + 树状数组求三维偏序
kind: new
target: new
target_title: CDQ 分治
tags: [CDQ分治, 树状数组, 排序]
source: solutions/luogu/P3810_solution.md
source_commit: eb29d10
complexity: O(n log^2 n)
status: pending
compile: pass
recommendation: 强烈推荐
batch: E6
base_hash: ""
summary: 按第一维排序后 CDQ 分治，归并第二维并用树状数组维护第三维，统计三维偏序并处理重复三元组。
---

## 用途

求三维偏序：对每个元素 $i$，统计满足 $a_j\le a_i$、$b_j\le b_i$、$c_j\le c_i$ 且 $j\ne i$ 的元素个数 $f(i)$，最后输出 $f(i)=d$ 的元素个数。适用于 $n\le 10^5$、值域 $c_i\le 2\times 10^5$ 的模板题（洛谷 P3810 陌上花开）。

做法是“第一维排序、第二维 CDQ、第三维树状数组”：排序后第一维自动满足；CDQ 分治时左半区间的第一维一定不大于右半区间；归并过程中把左半元素按第二维插入树状数组，右半元素查询第三维前缀和，得到跨半贡献。三元组完全相同的元素在 `prepare()` 中预先处理，避免重复计数。

## 代码

```cpp
#include <algorithm>
#include <vector>

struct CDQ3D {
    struct Node {
        int a, b, c, id;
    };

    int n, k;                  // n 个元素，第三维值域为 [1, k]
    std::vector<Node> e;       // 1-indexed
    std::vector<int> bit;      // 树状数组，下标为 c
    std::vector<int> f;        // f[id]：三维都不大于该元素的元素个数（不含自身）

    CDQ3D(int n_, int k_)
        : n(n_), k(k_), e(n_ + 1), bit(k_ + 1, 0), f(n_ + 1, 0) {}

    void set(int i, int a, int b, int c) {
        e[i] = {a, b, c, i};
    }

    static bool cmpABC(const Node &x, const Node &y) {
        if (x.a != y.a) return x.a < y.a;
        if (x.b != y.b) return x.b < y.b;
        return x.c < y.c;
    }

    static bool cmpB(const Node &x, const Node &y) {
        return x.b < y.b;
    }

    int lowbit(int x) const {
        return x & -x;
    }

    void add(int x, int v) {
        for (; x <= k; x += lowbit(x)) bit[x] += v;
    }

    int ask(int x) const {
        int s = 0;
        for (; x > 0; x -= lowbit(x)) s += bit[x];
        return s;
    }

    void prepare() {
        std::sort(e.begin() + 1, e.end(), cmpABC);
        for (int l = 1, r = 1; l <= n; l = ++r) {
            while (r + 1 <= n && e[l].a == e[r + 1].a &&
                   e[l].b == e[r + 1].b && e[l].c == e[r + 1].c) {
                ++r;
            }
            // 同一组内排在 i 后面的元素都 <= i，先计入，避免 CDQ 重复统计
            for (int i = l; i <= r; ++i) f[e[i].id] = r - i;
        }
    }

    void merge(int l, int r, int mid) {
        int p1 = l - 1;
        for (int p2 = mid + 1; p2 <= r; ++p2) {
            while (p1 + 1 <= mid && e[p1 + 1].b <= e[p2].b) {
                ++p1;
                add(e[p1].c, 1);
            }
            f[e[p2].id] += ask(e[p2].c);
        }
        for (int i = l; i <= p1; ++i) add(e[i].c, -1);
        std::sort(e.begin() + l, e.begin() + r + 1, cmpB);
    }

    void cdq(int l, int r) {
        if (l >= r) return;
        int mid = (l + r) >> 1;
        cdq(l, mid);
        cdq(mid + 1, r);
        merge(l, r, mid);
    }

    // 返回 cnt[d]：f(id) == d 的元素个数，d 在 [0, n)
    std::vector<int> solve() {
        prepare();
        cdq(1, n);
        std::vector<int> cnt(n, 0);
        for (int i = 1; i <= n; ++i) ++cnt[f[i]];
        return cnt;
    }
};
```

## 调用示例

```cpp
CDQ3D cdq(n, k);                       // k 为 c 的最大值
for (int i = 1; i <= n; ++i) {
    cdq.set(i, a[i], b[i], c[i]);      // 原始编号 1..n
}
std::vector<int> cnt = cdq.solve();
// cnt[d] 即 f(i) == d 的元素个数，按 d = 0..n-1 输出
```

## 与现有版本的差异

- `docs/` 目前没有 CDQ 分治小节；建议放在 Part 2「排序、查找与分治」末尾，新增 2.6「CDQ 分治」。
- 源题解是完整提交代码，这里去掉 `main()`、输入输出和题目专用全局数组，封装成可复用的 `CDQ3D`。
- 保留源题解的“重复三元组预处理”写法：相同三元组在排序后相邻，组内 `f` 先置为 `r-i`，CDQ 只统计严格跨半贡献，避免重复计数。

## 坑点

- 必须按 $(a,b,c)$ 三关键字排序后再 CDQ；只按 $a$ 排序时相同 $a$ 的元素会被分到两侧，重复组处理会失效。
- 第二维归并条件必须是 `b_left <= b_right`，写成 `<` 会漏掉 $b$ 相等的偏序对。
- 树状数组下标是第三维的值，`k` 要取第三维最大值；`bit` 大小至少 `k+1`。
- 每次 `merge` 结束必须把左半元素在树状数组中的 `+1` 全部撤销，否则后续层会读到脏数据。
- `f` 用原始编号索引，不能用排序后的数组下标，因为 `prepare` 和每层归并都会改变数组顺序。
- 相同三元组不能直接交给 CDQ 统计，否则组内每对会被重复计算；必须先在 `prepare` 中处理。
- 本实现每层调用一次 `std::sort` 按 $b$ 排序，复杂度 $O(n\log^2 n)$；若改成归并排序式合并，排序部分可降为 $O(n\log n)$，但树状数组仍有 $O(\log k)$，总复杂度仍是 $O(n\log n\log k)$。
