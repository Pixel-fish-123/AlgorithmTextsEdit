---
id: cf-euler-02
title: 树的欧拉环游（MST 2-近似 TSP 回路）
kind: appendix
target: new
target_title: 欧拉回路与欧拉路径
tags: [欧拉回路, 最小生成树, DFS, 构造]
source: solutions/codeforces/gym104518F_solution.md
source_commit: eb29d10
complexity: O(n)
status: pending
compile: pass
recommendation: 仅参考
batch: E2
base_hash: ""
summary: 对树做 DFS，进入时输出一次、每返回一个儿子再输出一次，得到长度 2n-1、每条树边恰好走两次的闭合环游。
---

## 用途

给定一棵树，输出一条从根出发、回到根、经过所有点的闭合游走，使每条树边恰好正反各走一次，序列长度为 `2n - 1`。这是 MST 2-近似 TSP 的标准构造：最小生成树权值 `W <= OPT`，把每条树边正反各走一次得到花费 `2W <= 2 * OPT`，因此不需要求真正的最优回路。适用于“输出任意一条不超过最优解 2 倍的旅行回路”这类构造题。

## 代码

```cpp
// 从 u 出发遍历树（父节点为 p），每条树边正反各走一次。
// tour 长度恰为 2 * 子树点数 - 1，首尾都是 u。
void eulerTour(int u, int p, const vector<vector<int>>& tree, vector<int>& tour) {
    tour.push_back(u);
    for (int v : tree[u]) {
        if (v == p) continue;
        eulerTour(v, u, tree, tour);
        tour.push_back(u);
    }
}
```

## 调用示例

```cpp
vector<vector<int>> tree(n + 1);   // 最小生成树的邻接表
// ... 用 Kruskal 建树 ...

vector<int> tour;
eulerTour(1, 0, tree, tour);      // 长度 2n-1，首尾都是 1
// 输出 tour 即为一条合法闭合游走
```

## 与现有版本的差异

- `docs/` 的 4.2 最小生成树只算权值，没有“在 MST 上构造旅行回路”的应用。
- 建议放在 Part 4 新增的“欧拉回路与欧拉路径”小节，作为 4.2 MST 的应用/附录；也可直接附在 4.2 之后。
- 代码本身只是 DFS，价值在“每条树边正反各走一次”的构造和 `2W <= 2 * OPT` 的证明；两者要一起写进正文。
- 与 `cf-euler-01` 互补：一个补边成欧拉图，一个在树上直接构造欧拉环游。

## 坑点

- 树必须连通；非连通图要先说明或先做生成森林。
- `tour` 长度是 `2n - 1`，不是 `2n`；根节点输出次数等于儿子数加一，叶子只出现一次。
- 递归深度为 `O(n)`，深链会爆栈；必要时改成显式栈。
- 只适用于无向树；有向图或非树边不能直接用这个序列。
- 若题目要求输出边编号而不是点编号，要在递归进入/返回时记录父子边。
- 输出序列长度可能超过题目限制（如 `2e6`），`n` 很大时要先确认 `2n-1` 是否可接受。
