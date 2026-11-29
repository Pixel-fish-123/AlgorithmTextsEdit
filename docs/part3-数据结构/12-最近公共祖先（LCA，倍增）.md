---
part: 3
section: '3.12'
title: 最近公共祖先（LCA，倍增）
file: 12-最近公共祖先（LCA，倍增）.md
source: sources/docx/算法手册1.docx
status: converted
---

# 3.12 最近公共祖先（LCA，倍增）

## 定义 / 核心思想

最近公共祖先（LCA）：在有根树中，两个点 `u, v` 的 LCA 是同时为它们祖先的节点中深度最大的那个。

倍增法先预处理每个点向上跳 $2^j$ 步到达的祖先 `anc[u][j]`，查询时把两个点按二进制拆分向上跳到同一深度，再一起向上跳到 LCA 的下一层。

预处理递推：

$$
anc[u][0]=parent(u),\qquad
anc[u][j]=anc[\,anc[u][j-1]\,][j-1].
$$

根的祖先指向自己：`depth[root] = 1`、`anc[root][0] = root`。这样即使跳跃越过根，也会停在根上，不需要额外判空。

预处理遍历用 **BFS / 队列**，不要用递归 DFS：$N$ 可达 $5\times 10^5$，链状树上的递归深度等于 $N$，在默认栈大小下很容易爆栈。BFS 只依赖队列，没有递归深度问题。

## 适用场景

树上两点间路径、树上距离、树上差分、需要反复求 LCA 的题目。倍增法在预处理后可以按任意顺序在线回答询问；若询问全部已知，可用 Tarjan 离线做到近似线性。

## 模板代码

```cpp
#include <bits/stdc++.h>
using namespace std;

const int MAXL = 500000 + 10;
const int LOG = 20;              // 2^19 = 524288 > 5e5

int N, M, root;
vector<int> G[MAXL];
int depth[MAXL];
int anc[MAXL][LOG + 1];

void bfs(int rt) {
    queue<int> q;
    q.push(rt);
    depth[rt] = 1;
    anc[rt][0] = rt;

    while (!q.empty()) {
        int u = q.front();
        q.pop();
        for (int v : G[u]) {
            if (v == anc[u][0]) continue;   // 跳过父亲
            depth[v] = depth[u] + 1;
            anc[v][0] = u;
            q.push(v);
        }
    }
}

void init() {
    for (int j = 1; j <= LOG; j++) {
        for (int i = 1; i <= N; i++) {
            anc[i][j] = anc[anc[i][j - 1]][j - 1];
        }
    }
}

int lca(int u, int v) {
    if (depth[u] < depth[v]) swap(u, v);

    int diff = depth[u] - depth[v];    // 1. 深度对齐：按二进制拆分向上跳
    for (int j = 0; j <= LOG; j++) {
        if ((diff >> j) & 1) u = anc[u][j];
    }

    if (u == v) return u;  // 2. 重合则直接返回
    
    for (int j = LOG; j >= 0; j--) {  // 3. 一起上跳，停在 LCA 的下一层
        if (anc[u][j] != anc[v][j]) {
            u = anc[u][j];
            v = anc[v][j];
        }
    }
    return anc[u][0];
}

void solve() {
    cin >> N >> M >> root;

    // 多测时清空上一组数据
    for (int i = 1; i <= N; i++) {
        G[i].clear();
        depth[i] = 0;
        for (int j = 0; j <= LOG; j++) anc[i][j] = 0;
    }

    for (int i = 0; i < N - 1; i++) {
        int u, v;
        cin >> u >> v;
        G[u].push_back(v);
        G[v].push_back(u);
    }

    bfs(root);
    init();

    for (int i = 0; i < M; i++) {
        int u, v;
        cin >> u >> v;
        cout << lca(u, v) << '\n';
    }
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int T = 1;
    // cin >> T;
    while (T--) solve();
    return 0;
}
```

## 复杂度分析

- 预处理：BFS 为 $O(N)$，倍增表为 $O(N\log N)$。
- 单次询问：$O(\log N)$。
- 空间：$O(N\log N)$，`anc` 占主要部分。

## 易错点 / 注意事项

> [!WARNING]
> 链状树会让递归 DFS 的调用深度达到 $N$。当 $N$ 达到 $5\times 10^5$ 时，递归可能超过评测机的调用栈上限。本模板使用 BFS 来避免这个问题；用显式栈写迭代 DFS 也可以完成同样的预处理。

> [!WARNING]
> `depth[root] = 1`、`anc[root][0] = root`：根的祖先指向自身，这样「跳出根」的跳跃会自动停在根上，不需要额外判空。

> [!WARNING]
> `LOG` 要覆盖最大深度差。$N \le 5\times 10^5$ 时，$2^{19}=524288$，所以 `LOG = 20`（下标 0..20）是安全的；开小了会漏跳。

> [!WARNING]
> 查询分三步：深度对齐、若已重合直接返回、同步上跳。漏掉「特判重合」这一步，在询问两点相同时会多跳一层。

> [!WARNING]
> **祖先不同，决定能不能跳；从大到小，保证一轮跳到位。** 同步上跳时两点已经同深。如果跳到 LCA 或更高，两边就会落在同一个点，所以只有 `anc[u][j] != anc[v][j]` 时才跳。

> [!WARNING]
> **换根不等于改树。** 如果只换根、不改边，不用重建倍增表。设新根为 `r`，仍用原来的根计算 `lca(u, v)`、`lca(u, r)`、`lca(v, r)`，取三者中按**原根深度**最深的节点，就是新根下 `u` 和 `v` 的 LCA，单次询问仍为 $O(\log N)$。加边、删边才会改变树的结构，原倍增表可能失效；如果要频繁改边，可以考虑 Link-Cut Tree 等动态树做法。
