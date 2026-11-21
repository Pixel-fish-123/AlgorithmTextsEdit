---
id: lg-block-01
title: 块内有序的分块（区间 ≥ c 计数 + 单点修改）
kind: addition
target: '3.8'
tags: [分块, 二分, 排序]
source: solutions/luogu/SP18185_solution.md
source_commit: eb29d10
complexity: 建块 O(n log √n)，单次查询/修改 O(√n log √n)
status: pending
compile: pass
recommendation: 强烈推荐
batch: E6
base_hash: ""
summary: 每块维护一份有序副本，支持区间内值不小于 c 的元素计数和单点修改。
---

## 用途

维护一个长度 $n$ 的数组，支持两种操作：

- `query(l, r, c)`：统计区间 $[l,r]$ 中值 $\ge c$ 的元素个数；
- `update(pos, val)`：把 `a[pos]` 改成 `val`。

做法是普通分块：整块在块内的有序副本上二分，散块暴力扫描；修改后只重建所在块的有序副本。适用于 $n\le 5\times 10^5$、操作数 $Q$ 在 $10^5$ 量级的题目（洛谷 SP18185 GIVEAWAY）。

## 代码

```cpp
#include <algorithm>
#include <cmath>
#include <vector>

struct SqrtBlock {
    int n, blen, bnum;
    std::vector<int> a;        // 原数组，1-indexed，a[0] 不用
    std::vector<int> sorted;   // 每块内部的有序副本
    std::vector<int> bi;       // bi[i]：位置 i 所属块
    std::vector<int> bl, br;   // 每块的左右端点

    explicit SqrtBlock(const std::vector<int> &init) {
        n = (int)init.size() - 1;
        a = init;
        blen = std::max(1, (int)std::sqrt((double)n));
        bnum = (n + blen - 1) / blen;
        bi.assign(n + 1, 0);
        bl.assign(bnum + 1, 0);
        br.assign(bnum + 1, 0);
        sorted = a;

        for (int i = 1; i <= n; ++i) bi[i] = (i - 1) / blen + 1;
        for (int i = 1; i <= bnum; ++i) {
            bl[i] = (i - 1) * blen + 1;
            br[i] = std::min(i * blen, n);
        }
        for (int i = 1; i <= bnum; ++i) {
            std::sort(sorted.begin() + bl[i], sorted.begin() + br[i] + 1);
        }
    }

    // 第 b 块中值 >= val 的元素个数
    int countInBlock(int b, int val) const {
        int l = bl[b], r = br[b];
        int first = (int)(std::lower_bound(sorted.begin() + l,
                                           sorted.begin() + r + 1, val) -
                          sorted.begin());
        return r - first + 1;
    }

    // [l, r] 中值 >= val 的元素个数
    int query(int l, int r, int val) const {
        int res = 0;
        if (bi[l] == bi[r]) {
            for (int i = l; i <= r; ++i) {
                if (a[i] >= val) ++res;
            }
        } else {
            for (int i = l; i <= br[bi[l]]; ++i) {
                if (a[i] >= val) ++res;
            }
            for (int i = bl[bi[r]]; i <= r; ++i) {
                if (a[i] >= val) ++res;
            }
            for (int b = bi[l] + 1; b <= bi[r] - 1; ++b) {
                res += countInBlock(b, val);
            }
        }
        return res;
    }

    // 单点修改：a[pos] = val
    void update(int pos, int val) {
        a[pos] = val;
        int b = bi[pos];
        for (int i = bl[b]; i <= br[b]; ++i) sorted[i] = a[i];
        std::sort(sorted.begin() + bl[b], sorted.begin() + br[b] + 1);
    }
};
```

## 调用示例

```cpp
std::vector<int> a = {0, 5, 1, 4, 2, 3};   // a[0] 占位
SqrtBlock sb(a);
int x = sb.query(1, 5, 3);                 // 3（5、4、3）
sb.update(2, 0);
int y = sb.query(1, 5, 3);                 // 2
```

## 与现有版本的差异

- `docs/3.8` 目前只有建块的 `build()`，没有查询和修改；本候选补齐了可实际使用的 `query()` / `update()`，属于同一小节的 `addition`。
- 源题解 `SP18185` 的 `query()` 在“两端同块”分支写成了 `for (int i = 1; i <= r; ++i)`，起点是 1 而不是 `l`，会多统计 `[1, l-1]`。本候选已改为从 `l` 开始，这是必须修掉的实质缺陷。
- 源题解的 `getCnt()` 用手写二分；这里改用 `std::lower_bound`，语义相同且更不容易写错。

## 坑点

- 数组必须 1-indexed，`a[0]` 只作占位；构造时 `init.size()` 要等于 $n+1$。
- 块长用 `max(1, (int)sqrt(n))`，否则 $n=1$ 时块长为 0 会除零。
- “两端同块”分支必须从 `l` 扫到 `r`，不能从 1 开始；这是源题解的实际 bug。
- 散块扫描只扫 `[l, br[bi[l]]]` 和 `[bl[bi[r]], r]`，整块从 `bi[l]+1` 到 `bi[r]-1`；边界块不要重复统计。
- `lower_bound` 返回第一个 $\ge val$ 的位置，块内数量是 `r - first + 1`；若全部小于 `val`，`first = r+1`，结果为 0。
- 修改后必须把整个块重新拷贝到 `sorted` 并重排，不能只改一个位置，否则有序副本失效。
- 时间复杂度带一个 $\log$：查询 $O(\sqrt n\log\sqrt n)$，修改 $O(\sqrt n\log\sqrt n)$；若值域小、操作多，可以考虑值域分块或树套树。
