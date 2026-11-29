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

有向图中任意两点互相可达称为强连通，极大的强连通子图叫强连通分量。Tarjan 算法一次 DFS 求出全部分量：当前点扫描结束时若 `low[u] == dfn[u]`，点栈 `st` 中 `u` 及其上方的点构成一个分量。

- `dfn[u]`：首次访问 `u` 的时间戳。
- `low[u]`：从 `u` 沿树边向下、再经至多一条指向**栈中**节点的边，能到达的最小时间戳。

## 适用场景

有向图缩点、2-SAT、基环树找环、求 DAG 上的最长路等。缩点后原图变成一个 DAG，可以在上面做拓扑排序或 DP。

## 模板代码

与 4.3 的双连通分量模板同一套显式栈骨架：`dfs_stack` 只存点，扫描进度存 `cur[u]`。有向图的边天然不会回头，邻接表直接存点编号，不需要 4.3 的入边编号。

关键在于 `belong` 兼作「在栈中」标记：每个已访问的点恰处两种状态之一——还在 `st` 中（`belong` 为 0），或已归入某分量（`belong` 非零）。

所以扫到已访问的 `next` 时，`!belong[next]` 就表示 `next` 仍在栈中、这条边参与 `low` 更新；分量已完结的点不满足条件，自动被跳过。一次 DFS 结束时根的分量恰好弹出，两个栈自动清空，多次调用无需清理。

```cpp
using namespace std;
const int MAXL = 500010;  // 按题目修改
int N, M;
int dfn[MAXL], low[MAXL];
int cur[MAXL];
int belong[MAXL];

int num = 0, cnt = 0;

vector<int> G[MAXL];
vector<int> st;
vector<int> ans[MAXL];

vector<int> dfs_stack;

void tarjan(int start) {
    dfn[start] = low[start] = ++ num;
    cur[start] = 0;

    dfs_stack.push_back(start);
    st.push_back(start);

    while (!dfs_stack.empty()) {
        int now = dfs_stack.back();

        if (cur[now] < G[now].size()) {
            int next = G[now][cur[now]];
            cur[now] ++;

            if (!dfn[next]) {
                dfn[next] = low[next] = ++ num;
                cur[next] = 0;

                dfs_stack.push_back(next);
                st.push_back(next);
            }
            else if (!belong[next]) {
                low[now] = std::min(low[now], dfn[next]);
            }
        }
        else {
            if (low[now] == dfn[now]) {
                cnt ++;
                while (true) {
                    int u = st.back();
                    st.pop_back();

                    ans[cnt].push_back(u);
                    belong[u] = cnt;

                    if (u == now) break;
                }
            }

            dfs_stack.pop_back();
            if (dfs_stack.empty()) break;

            int parent = dfs_stack.back();
            low[parent] = std::min(low[parent], low[now]);
        }
    }
}

void solve()
{
    cin >> N >> M;

    for (int i = 0; i < M; i ++) {
        int u, v;
        cin >> u >> v;
        G[u].push_back(v);
    }

    for (int i = 1; i <= N; i ++) {
        if (!dfn[i]) {
            tarjan(i);
        }
    }

    cout << cnt << endl;

    for (int i = 1; i <= cnt; i ++) {
        cout << ans[i].size();

        for (int j = 0; j < ans[i].size(); j ++) {
            cout << " " << ans[i][j];
        }

        cout << endl;
    }
    return;
}
```

## 复杂度分析

- **时间** $O(n + m)$：每条边恰好扫描一次，每个点在两个栈中各进出一次。
- **空间** $O(n + m)$：邻接表占大头，其余数组、两个栈和答案均为 $O(n)$。

## 易错点 / 注意事项

> [!WARNING]
> 更新 `low` 前判断 `!belong[next]`：若 `next` 已访问但 `belong` 非零，它的分量已经完结，这条横叉边通向「下游」、与环无关，必须忽略；否则 `low` 被拖低，弹出条件会在不该触发的点失灵，出现永不弹出的分量。

> [!WARNING]
> `low` 的更新分两种：树边孩子退栈时用其 `low` 回传；指向栈中点的边用该点的 `dfn`。用错会得到错误的分量划分。

> [!WARNING]
> 缩点后要按分量标号重新建图（重边可去可不去），度数统计与新图的边口径一致；`belong[u] == belong[v]` 的分量内部边要跳过，否则混入自环。

