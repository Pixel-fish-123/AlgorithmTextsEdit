---
part: 4
section: '4.4'
title: Tarjan 求强连通分量
file: 04-Tarjan求强连通分量.md
source: sources/docx/算法手册1.docx
status: converted
---

# 4.4 Tarjan 求强连通分量

## 定义 / 核心思想

求有向图中的强连通分量，强连通分量内处处连通。Tarjan 算法用 `dfn` 和 `low` 配合栈，在 DFS 回溯时把 `low[u] == dfn[u]` 的节点及其上方节点弹出，形成一个强连通分量。

## 适用场景

有向图缩点、2-SAT、基环树找环、求 DAG 上的最长路等。缩点后原图变成一个 DAG，可以在上面做拓扑排序或 DP。

## 模板代码

```cpp
struct SCC {
    struct edge {
        int to;
    };
    int n;
    vector<vector<edge>> G;
    vector<int> dfn, low, bel, stk;
    vector<bool> instk;
    int num = 0, cnt = 0;
    vector<vector<int>> comp;

    SCC(int n) : n(n), G(n + 1), dfn(n + 1), low(n + 1), bel(n + 1), instk(n + 1) {}

    void add_edge(int u, int v) {
        G[u].push_back({v});
    }

    void tarjan(int now) {
        dfn[now] = low[now] = ++num;
        stk.push_back(now);
        instk[now] = true;
        for (auto &e : G[now]) {
            int next = e.to;
            if (!dfn[next]) {
                tarjan(next);
                low[now] = std::min(low[now], low[next]);
            }
            else if (instk[next]) {
                low[now] = std::min(low[now], dfn[next]);
            }
        }
        if (dfn[now] == low[now]) {
            ++ cnt;
            comp.emplace_back();   // 下标从 0 开始，但 cnt 从 1 开始
            int v;
            do {
                v = stk.back(); stk.pop_back();
                instk[v] = false;
                bel[v] = cnt;
                comp.back().push_back(v);
            } while (v != now);
        }
    }
    void work() {
        for (int i = 1; i <= n; i ++)
            if (!dfn[i]) tarjan(i);
    }

    // 返回强连通分量个数
    int scc_count() const { return cnt; }

    // 返回每个点所属的分量编号 (1..cnt)
    const vector<int>& belong() const { return bel; }

    // 返回所有分量的点集（0‑indexed 顺序，第 i 个对应编号 i+1 的分量）
    const vector<vector<int>>& components() const { return comp; }
};
```

## 复杂度分析

时间复杂度 $O(n + m)$。

## 易错点 / 注意事项

> [!WARNING]
> 判断节点是否在栈中用 `in_stack` 数组，不能只用 `dfn` 是否访问过，否则会把已经归入其他强连通分量的点算进来。

> [!WARNING]
> `low[u]` 的更新分两种情况 —— 遇到未访问节点时用子节点的 `low` 更新，遇到已在栈中的节点时用它的 `dfn` 更新，用错会得到错误的分量划分。

> [!WARNING]
> 缩点后要重新建图（去重可选），并统计入度出度时不要重复计数同一条边。
