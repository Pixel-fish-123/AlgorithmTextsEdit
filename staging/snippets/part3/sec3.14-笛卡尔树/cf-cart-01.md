---
id: cf-cart-01
title: 笛卡尔树单调栈建树（最左极值 / 支持重复值）
kind: variant
target: '3.14'
tags: [笛卡尔树, 单调栈]
source: solutions/codeforces/cf1748E_solution.md
source_commit: eb29d10
complexity: O(n)
status: pending
compile: pass
recommendation: 仅参考
batch: E1
base_hash: ""
summary: 用单调栈 O(n) 建笛卡尔树，比较符取严格不等号时相等元素保留最左者为祖先，可切换最左最大值/最左最小值语义。
---

## 用途

现有 3.14 的模板只给出小根堆写法（弹栈条件 `arr[top] > arr[i]`），没有讨论重复值。本写法把比较符作为唯一开关：

- 用 `<`：大根笛卡尔树，区间根为**最左最大值**；
- 用 `>`：小根笛卡尔树，区间根为**最左最小值**。

相等时不弹栈，因此重复值中靠左的那个会成为靠右者的祖先，这正是 cf1748E 中「所有子段的最左最大值位置」所需要的稳定 tie-break。适用于需要把「子段极值位置」翻译成树形结构的题（RMQ 转 LCA、最左最大值计数等）。

函数返回根下标，`0` 表示空树/空儿子；数组按 1-indexed 传入。

## 代码

```cpp
#include <stack>
#include <vector>

// a[1..n]；返回根下标（0 表示空树）。
// '<' 为大根（最左最大值）；改成 '>' 即小根（最左最小值）。
int build_cartesian(const std::vector<long long>& a,
                    std::vector<int>& lson,
                    std::vector<int>& rson) {
    int n = (int)a.size() - 1;
    lson.assign(n + 1, 0);
    rson.assign(n + 1, 0);

    std::stack<int> stk;
    for (int i = 1; i <= n; ++i) {
        int last = 0;
        while (!stk.empty() && a[stk.top()] < a[i]) {
            last = stk.top();
            stk.pop();
        }
        if (!stk.empty()) rson[stk.top()] = i;
        lson[i] = last;
        stk.push(i);
    }

    while (stk.size() > 1) stk.pop();
    return stk.empty() ? 0 : stk.top();
}
```

## 调用示例

```cpp
std::vector<long long> a = {0, 1, 3, 2};  // 1-indexed
std::vector<int> lson, rson;
int root = build_cartesian(a, lson, rson);  // root = 2
// 左儿子 lson[2] = 1，右儿子 rson[2] = 3
```

## 与现有版本的差异

- 3.14 的模板固定为小根堆，且建完树后只统计答案；这里把建树封装成函数并返回根。
- 明确说明重复值的处理：必须用严格 `<` / `>` 才是「最左」；用 `<=` / `>=` 会变成「最右」。
- 每次调用会重置 `lson/rson`，可直接用于多测。

## 坑点

- 相等时是否弹栈决定 tie-break：严格不等号保留最左，带等号保留最右。
- `0` 是空儿子哨兵，数组必须 1-indexed；`a[0]` 不参与比较。
- 建完后栈里剩下的是一条右链，根在栈底，必须弹到只剩一个再返回。
- 大根/小根只改比较符，左右儿子的赋值方向不要动。
- 重复值较多时树可能退化成链，递归遍历要改成显式栈，避免爆栈。
