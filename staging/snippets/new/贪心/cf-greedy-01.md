---
id: cf-greedy-01
title: Moore–Hodgson 反悔贪心（截止时间调度）
kind: new
target: new
target_title: 贪心
tags: [贪心, 反悔贪心, 堆, 排序]
source: solutions/codeforces/gym101047F_solution.md
source_commit: eb29d10
complexity: O(n log n)
status: pending
compile: pass
recommendation: 强烈推荐
batch: E1
base_hash: ""
summary: 按截止时间排序，用大根堆维护已选任务耗时，超时即弹出最大耗时，O(n log n) 求最多按时完成的任务数。
---

## 用途

经典的单机调度问题：每个任务有耗时 `t` 和截止时间 `d`，求最多能按时完成多少个任务（等价于最少迟到多少个）。做法是按 `d` 升序扫描，先把当前任务加入已选集合，若总耗时超过当前截止时间，就反悔丢掉已选集合中耗时最大的任务。

这也是「反悔贪心 + 堆」的通用骨架：每一步先接受，出现冲突时用堆换出代价最大的决策。gym101047F 的掉血阶段可化归为该模型：净伤害 `d = x - y` 当作耗时，`H0 - y - 1` 当作截止时间；法术次数就是允许迟到的任务数。

## 代码

```cpp
#include <algorithm>
#include <queue>
#include <utility>
#include <vector>

// jobs[i] = {耗时, 截止时间}；返回最多能按时完成的任务数。
int max_on_time(std::vector<std::pair<long long, long long>> jobs) {
    std::sort(jobs.begin(), jobs.end(),
              [](const auto& a, const auto& b) {
                  return a.second < b.second;
              });

    std::priority_queue<long long> chosen;  // 已选任务的耗时，大根堆
    long long used = 0;

    for (auto [t, d] : jobs) {
        used += t;
        chosen.push(t);
        if (used > d) {  // 超时：反悔，去掉耗时最大的任务
            used -= chosen.top();
            chosen.pop();
        }
    }

    return (int)chosen.size();
}
```

## 调用示例

```cpp
std::vector<std::pair<long long, long long>> jobs = {
    {3, 5}, {2, 4}, {4, 8}
};
int done = max_on_time(jobs);
long long need_skip = (long long)jobs.size() - done;
// done = 2；若允许 K 次豁免，则 need_skip <= K 时可行
```

## 与现有版本的差异

- `docs/` 目前没有贪心章节，建议新增「贪心」小节（可作为 Part 1 之后的独立 Part，或 Part 2 的 2.6）。
- 相比题解里的完整模拟，这里去掉了血量、法术计数和题目分组，只保留可复用的调度内核。
- 若需要输出方案，把被弹出的任务标记为「迟到」即可；本模板只返回数量。

## 坑点

- `used` 必须用 `long long`，`n * t` 很容易超过 `int`。
- 每次只弹一个堆顶：加入一个任务后总耗时最多超出一个任务，弹掉最大耗时即可恢复可行。
- 题目要求「完成时刻严格小于截止」时，传入的截止时间要减 1。
- 耗时非负时成立；有负耗时或可分割任务时不能直接套。
- 截止时间相同的任务顺序任意，排序用 `<` 即可，不需要稳定排序。
- 返回的是按时完成数；若要「最少迟到数」，答案为 `n - max_on_time(jobs)`。
