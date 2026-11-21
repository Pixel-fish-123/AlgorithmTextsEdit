---
id: cf-circular-01
title: 环形数组同值最大间距（倍长扫描）
kind: appendix
target: new
target_title: 环形数组技巧
tags: [枚举, 环形数组]
source: solutions/codeforces/gym101059B_solution.md
source_commit: eb29d10
complexity: O(n + V)，V 为值域
status: pending
compile: pass
recommendation: 仅参考
batch: E2
base_hash: ""
summary: 把数组复制一份接在后面，用 last 位置统计每个值相邻出现之间的最大空档，跨环间隔也能算到。
---

## 用途

给定一个环形数组，对每个出现过的值 `v`，求它相邻两次出现之间最多隔着多少个其他元素（包括跨过数组末尾回到开头的那一段）。做法是把数组在逻辑上复制一份接在后面，扫描 `2n` 个位置，用 `last[v]` 记录上一次出现的位置，`i - last[v] - 1` 就是这段空档。适用于“环形排列中同值元素的最大间隔”“环形数组上按值统计相邻出现”等小技巧。

## 代码

```cpp
// 环形数组中，每个值相邻两次出现之间最多隔多少个其他元素。
// 返回 gap[v]；gap[v] == -1 表示 v 没出现过。
vector<int> circularMaxGap(const vector<int>& a, int maxValue) {
    int n = (int)a.size();
    vector<int> last(maxValue + 1, -1), gap(maxValue + 1, -1);
    for (int i = 0; i < 2 * n; ++i) {
        int v = a[i % n];
        if (last[v] == -1) {
            last[v] = i;
        } else {
            gap[v] = max(gap[v], i - last[v] - 1);
            last[v] = i;
        }
    }
    return gap;
}
```

## 调用示例

```cpp
vector<int> a = {1, 2, 1, 2};
vector<int> gap = circularMaxGap(a, 2);

// gap[1] = 1，gap[2] = 1
// gap[v] == -1 表示值 v 没有出现
```

## 与现有版本的差异

- `docs/` 的 1.5 是前缀和与差分，1.6 是双指针求静态数组 mex，都针对线性数组；没有环形数组的通用技巧。
- 建议放在 Part 1 常用技巧，作为“环形数组”小节的附录；也可以放在 1.5 之后，作为“倍长数组”的用法。
- 代码很短，价值在“扫描 2n 个位置”这一写法：它把跨环的那一段间隔自动变成一次普通的相邻出现，不需要特判。
- 与 `cf-divblock-01` 无关；不要把它误当成双指针滑动窗口。

## 坑点

- `a[i]` 必须在 `[0, maxValue]` 内，否则 `last[v]` 数组越界；值域大时先离散化或改用 `unordered_map`。
- 必须扫描 `2n` 个位置，不是 `n` 个；只扫一遍会漏掉跨过数组末尾的间隔。
- `last` 初始化为 `-1`，不要用 `0`，因为下标 `0` 是合法位置。
- 只出现一次的值，`gap = n - 1`，表示绕一整圈才再次遇到自己；这是符合定义的，不要当成异常。
- `gap[v] == -1` 表示值 `v` 没出现过；对所有值取最小/最大时要跳过 `-1`。
- 若数组长度为 1，`gap` 为 `0`，不是 `-1`；边界要按题目定义确认。
