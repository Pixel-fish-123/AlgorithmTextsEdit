---
id: cf-interval-01
title: 覆盖每个位置的最远区间（单调队列）与差分补缺
kind: addition
target: '3.6'
tags: [单调队列, 差分, 贪心, 区间覆盖]
source: solutions/codeforces/gym106764H_solution.md
source_commit: eb29d10
complexity: O(n)
status: pending
compile: pass
recommendation: 可替代
batch: E4
base_hash: ""
summary: 用单调队列预处理每个位置被覆盖区间的最右右端点，再用差分数组按缺口贪心加覆盖。
---

## 用途

给定若干闭区间 `[l_i, r_i]`，需要快速回答：对每个位置 `p`，所有覆盖 `p` 的区间中，右端点最远能到哪。这个问题常出现在“区间覆盖 + 贪心”的判定里：

- 从左往右扫，遇到当前位置还有缺口时，必须选一个覆盖它的区间补上；
- 为了让这次补覆盖尽量多地帮到右边，应选右端点最远的那个区间；
- 用差分数组维护“已经补了多少次覆盖”，就能在 O(n) 内完成一次判定。

`docs/` 的 3.6 只有滑动窗口最值，没有“按左端点动态加入区间、维护最大右端点”的写法，可作为该节的补充模板。原题在此之上套了一层二分答案。

## 代码

```cpp
#include <algorithm>
#include <deque>
#include <utility>
#include <vector>

// 对每个位置 p，求所有覆盖 p 的闭区间 [l, r] 中最大的 r；无覆盖为 -1。
// 要求 1 <= l <= r <= n，返回下标 1..n。
std::vector<int> farthest_right_end(
    int n, const std::vector<std::pair<int, int>>& segs) {
    std::vector<std::vector<int>> add(n + 2);
    for (auto [l, r] : segs) {
        l = std::max(l, 1);
        r = std::min(r, n);
        if (l <= r) add[l].push_back(r);
    }

    std::vector<int> best(n + 1, -1);
    std::deque<int> dq;  // 存右端点，从队头到队尾单调递减

    for (int p = 1; p <= n; ++p) {
        // 左端点为 p 的区间从此刻开始可用
        for (int r : add[p]) {
            while (!dq.empty() && dq.back() <= r) dq.pop_back();
            dq.push_back(r);
        }
        // 右端点 < p 的区间已经不可能覆盖 p
        while (!dq.empty() && dq.front() < p) dq.pop_front();
        if (!dq.empty()) best[p] = dq.front();
    }
    return best;
}

// 位置 p 至少要被覆盖 need[p] 次。
// 每次补覆盖时，在覆盖 p 的区间中选右端点最远的（即 best[p]）。
// limit 是最多允许补多少次，返回是否可行。
bool cover_demands(int n, const std::vector<long long>& need,
                   const std::vector<int>& best, long long limit) {
    std::vector<long long> diff(n + 2, 0);
    long long cur = 0;   // 当前位置已经获得的覆盖次数
    long long used = 0;  // 总共补了多少次

    for (int p = 1; p <= n; ++p) {
        cur += diff[p];
        if (cur >= need[p]) continue;

        long long d = need[p] - cur;
        if (best[p] < p || d > limit - used) return false;

        used += d;
        diff[p] += d;
        if (best[p] + 1 <= n) diff[best[p] + 1] -= d;
        cur += d;
    }
    return true;
}
```

## 调用示例

```cpp
// 区间 [1,3]、[2,5]、[4,4]，问每个位置的最远右端点
std::vector<std::pair<int, int>> segs = {{1, 3}, {2, 5}, {4, 4}};
auto best = farthest_right_end(5, segs);   // {3, 5, 5, 5, 5}

// 每个位置都至少覆盖 1 次，最多允许补 2 次
std::vector<long long> need = {0, 1, 1, 1, 1, 1};
bool ok = cover_demands(5, need, best, 2); // true
```

## 与现有版本的差异

- 3.6 的单调队列模板处理固定长度窗口；这里处理的是“区间按左端点逐个激活、按右端点过期”，队列里存的是右端点而不是下标。
- 差分补缺的部分与 1.5 的差分数组配合使用：每次在 `[p, best[p]]` 上加 `d`，表示这 `d` 次覆盖同时照顾了右边。

## 坑点

- 区间端点要先裁到 `[1, n]`，否则 `add[l]` 会越界。
- 单调队列按右端点递减维护；弹出队尾的条件是 `<= r`，相等时也弹掉，避免重复。
- 过期检查必须用 `dq.front() < p`，因为队头是最大右端点；被压在后面的小右端点即使过期也不会先成为队头，之后会自然被弹出。
- `best[p] < p` 表示没有区间覆盖当前位置，直接判不可行。
- `used`、`cur`、`need` 用 `long long`，覆盖次数可能很大。
