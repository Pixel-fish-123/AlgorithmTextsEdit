---
id: cf-treexr-01
title: 树上异或差分（边覆盖奇偶）
kind: new
target: new
target_title: 树上差分（异或 / 奇偶）
tags: [树上差分, 树上问题]
source: solutions/codeforces/gym106353C_solution.md
source_commit: eb29d10
complexity: O(n + m)，空间 O(n)
status: pending
compile: pass
recommendation: 仅参考
batch: E3
base_hash: ""
summary: 用端点异或标记加自底向上子树异或，求每条树边被奇数还是偶数条路径覆盖。
---

## 用途

给定一棵树和若干条树上的路径，只关心每条边被**奇数**还是**偶数**条路径覆盖。做法：

- 对每条路径 $(u,v)$，令 `xr[u] ^= 1`、`xr[v] ^= 1`；
- 从根开始自底向上做子树异或，`xr[u]` 就是边 $(u, parent[u])$ 被覆盖次数的奇偶。

这相当于把标准树上差分的「加法」换成「异或」，因此不需要求 LCA，适合只问奇偶的题（例如欧拉回路中判断哪些树边必须选）。如果要求具体覆盖次数，必须用 LCA + 差分数组。

## 代码

```cpp
#include <vector>

// 路径 (u, v) 覆盖边次数的奇偶：xorTag[u] ^= 1, xorTag[v] ^= 1
// 自底向上做子树异或，则 xorTag[u] 是边 (u, parent) 被覆盖次数的奇偶
void dfsXor(int u, int p, const std::vector<std::vector<int>>& g, std::vector<int>& xr) {
    for (int v : g[u]) {
        if (v == p) continue;
        dfsXor(v, u, g, xr);
        xr[u] ^= xr[v];
    }
}
```

## 调用示例

```cpp
std::vector<int> xr(n + 1, 0);
for (auto [u, v] : paths) {
    xr[u] ^= 1;
    xr[v] ^= 1;
}
dfsXor(1, 0, g, xr);
// xr[u] == 1：边 (u, parent[u]) 被奇数条路径覆盖
```

## 与现有版本的差异

- `docs/` 3.12 是 LCA 倍增，3.13 是树链剖分，没有「树上差分」小节；`assets/tags.yml` 中「树上差分」的目标为 `new`。
- 标准树上差分用 `cnt[u]++`、`cnt[v]++`、`cnt[lca] -= 2` 求具体覆盖次数；本模板是奇偶版，省掉 LCA，但只能回答奇偶。
- 建议放在「树上问题」下新增「树上差分」小节，本条作为「异或 / 奇偶」变体；具体次数版可另立一条。

## 坑点

- 只适用于树；有环图不成立。
- 根节点的 `xr[root]` 应为 0；若不为 0，说明路径端点统计有误或数据不合法。
- 递归深度 $O(n)$，链状树会爆栈；改成显式栈或增大栈。
- `xr` 初值全 0；每条路径两个端点各异或 1，端点相同会抵消，符合「不覆盖边」。
- 自底向上合并时子节点必须先算完再异或给父节点，顺序不能反。
- 若要求具体覆盖次数，必须用 LCA + 差分，本模板不能给出次数。

