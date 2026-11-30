---
id: lg-game-01
title: Anti-Nim（SJ 定理）判定
kind: addition
target: '7.2'
tags: [博弈论, 数学]
source: solutions/luogu/P4279_solution.md
source_commit: eb29d10
complexity: O(n)
status: rejected
compile: pass
recommendation: 仅参考
batch: E6
base_hash: ""
summary: 取到最后一颗石子者输的 Nim 变体，按全为 1 时看堆数奇偶、否则看异或和判定先手胜负。
---

## 用途

普通 Nim 是“取到最后一颗者胜”；Anti-Nim 反过来，规定取到最后一颗石子的人**输**。SJ 定理给出先手必胜的充要条件：

1. 所有堆都只有 1 颗石子，且堆数为偶数；
2. 存在大于 1 的堆，且所有堆的异或和非零。

函数只做一次线性扫描，适用于任意多组、每堆不超过 `int` 范围的 Anti-Nim 局面。

## 代码

```cpp
#include <vector>

// 取到最后一颗石子的人输；返回 true 表示先手必胜。
bool antiNimWin(const std::vector<int> &piles) {
    if (piles.empty()) return false;
    int xr = 0;
    int ones = 0;
    for (int x : piles) {
        xr ^= x;
        if (x == 1) ++ones;
    }
    if (ones == (int)piles.size()) {
        return ones % 2 == 0;
    }
    return xr != 0;
}
```

## 调用示例

```cpp
if (antiNimWin({1, 1})) {
    // 先手胜：两堆各 1，后手被迫取最后一颗
}
if (!antiNimWin({1, 1, 1})) {
    // 先手败：三堆各 1，先手取最后一颗
}
```

## 与现有版本的差异

- 抽取时，原 Nim 小节以普通 Nim 为主，P4279 只作为完整提交；本候选将 SJ 定理提取为独立函数。
- 现对应 7.2「Nim 与 Anti-Nim」。正式稿采用学习路线中处理空堆和反常终态的模板。
- 没有改算法，只去掉了题目 I/O 和多组数据的循环。

## 坑点

- 全为 1 的分支不能省：此时异或和只能反映堆数奇偶，但胜负规则与普通 Nim 相反。
- 只有一堆且大于 1 时，先手可以把它取到只剩 1 颗，把“奇数个 1”留给对手；公式仍然成立，不需要特判。
- 空数组不是合法局面，函数对空输入返回 `false`。
- 输入应保证每堆至少 1 颗；若含 0 堆，`ones == piles.size()` 会把 0 堆算进总数，导致“全为 1”分支误判，调用前应先过滤 0。
- `xr` 用 `int` 即可；若单堆超过 `2^31-1`，改成 `long long` 并同步修改参数类型。

## P3 评审

不合并此片段，保留作 P4279 的来源参考。路线模板覆盖同一判定，并能处理候选前提之外的零堆和反常终态；详见 [Part 7 评审记录](../../../../reports/p3-part7-review.md)。
