---
part: 4
section: '4.3'
title: Tarjan 算法求无向图双连通分量
file: 03-Tarjan算法求无向图双连通分量.md
source: sources/docx/算法手册1.docx
status: converted
---

# 4.3 Tarjan 算法求无向图双连通分量

## 定义 / 核心思想

- **割点**：删除该点及其关联的边后，图的连通块数量增加。
- **桥（割边）**：删除该边后，图的连通块数量增加。
- **点双连通分量**：没有割点的极大连通子图，不同点双可共用割点。
- **边双连通分量**：删去所有桥后剩下的连通块，每个点恰好属于一个边双。
- `dfn[u]`：首次访问 `u` 的时间戳。
- `low[u]`：从 `u` 沿树边向下、再至多走一条返祖边，能到达的最小时间戳。

## 适用场景

- **点双**：处理删点后的连通性，也可建圆方树。
- **边双**：处理删边后的连通性；边双缩点并保留桥得森林，原图连通时是一棵树。

## 模板代码

### 点双连通分量（洛谷 P8435）

显式栈只存点编号：扫描进度存 `cur[u]`，进入该点的边编号存 `in_edge[u]`（根为 -1），用来跳过来时的边。

设 `v` 是刚扫描完的点（代码中的 `now`），`u` 是其父节点（`parent`）：

1. 若 `low[v] >= dfn[u]`：`v` 的子树回不到 `u` 的祖先，从 `st` 弹出 `v` 及其上方的点，再把 `u` 写入答案，构成一个点双。
2. `u` 不从 `st` 弹出，因此可属于多个点双。每个点入栈恰好一次，分量内自然无重复，无需排序去重。
3. 根没有访问到其他点时（`dfn[start] == num`），单独构成一个分量。末尾的 `st.pop_back()` 与开头的 `st.push_back(start)` 配对，清掉栈底的根。

**点双弹出与割点判定是两回事**：非根 `u` 有孩子 `v` 满足 `low[v] >= dfn[u]` 时 `u` 是割点，根则需要至少两个孩子；但只有一个孩子的根同样要按此条件弹出点双。

```cpp
//点双连通分量
using namespace std;
const int MAXL = 500010;  // 按题目修改
int N, M;
struct edge
{
    int to, id;
};

int dfn[MAXL], low[MAXL];
int cur[MAXL], in_edge[MAXL];
int num = 0, cnt = 0;

vector<edge> G[MAXL];
vector<int> st;
vector<int> ans[MAXL];

vector<int> dfs_stack;

void tarjan(int start) {
    dfn[start] = low[start] = ++ num;
    in_edge[start] = -1;
    cur[start] = 0;

    dfs_stack.push_back(start);
    st.push_back(start);

    while (!dfs_stack.empty()) {
        int now = dfs_stack.back();

        if (cur[now] < G[now].size()) {
            edge e = G[now][cur[now]];
            cur[now] ++;
            int next = e.to;

            if (e.id == in_edge[now]) continue;

            if (!dfn[next]) {
                dfn[next] = low[next] = ++ num;
                in_edge[next] = e.id;
                cur[next] = 0;
                
                dfs_stack.push_back(next);
                st.push_back(next);
            }
            else if (dfn[next] < dfn[now]) {
                low[now] = std::min(low[now], dfn[next]);
            }
        }
        else {
            dfs_stack.pop_back();
            if (dfs_stack.empty()) break;

            int parent = dfs_stack.back();
            low[parent] = std::min(low[parent], low[now]);

            if (low[now] >= dfn[parent]) {
                cnt ++;
                while (true) {
                    int u = st.back();
                    st.pop_back();

                    ans[cnt].push_back(u);

                    if (u == now) break;
                }
                ans[cnt].push_back(parent);
            }
        }
    }

    if (dfn[start] == num) {
        cnt ++;
        ans[cnt].push_back(start);
    }

    st.pop_back();
}

void solve()
{
    cin >> N >> M;

    for (int i = 0; i < M; i ++) {
        int u, v;
        cin >> u >> v;

        G[u].push_back({v, i});
        G[v].push_back({u, i});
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

### 边双连通分量（洛谷 P8436）

当前点 `u`（`now`）扫描结束后，若 `low[u] == dfn[u]`，从 `st` 弹出 `u` 及其上方的点写入 `ans[cnt]`，并用 `belong` 记录分量编号。

- **非根**：返祖边至多回到父节点 `p`（`parent`）或更高，故有返祖边时 `low[u] <= dfn[p]`；否则入边 `p—u` 是桥。
- **根与孤立点**：没有更早的祖先，扫描结束时必有 `low[u] == dfn[u]`，用同一条件弹出。

子树中已划出的边双先行弹出，栈里剩下的从栈顶到 `u` 的点与 `u` 同属一个边双。一次 DFS 直接得到全部边双，无需另标桥或第二遍遍历。

```cpp
//边双连通分量
using namespace std;
const int MAXL = 500010;  // 按题目修改
int N, M;
struct edge
{
    int to, id;
};

int dfn[MAXL], low[MAXL];
int cur[MAXL], in_edge[MAXL];
int belong[MAXL];

int num = 0, cnt = 0;

vector<edge> G[MAXL];
vector<int> st;
vector<int> ans[MAXL];

vector<int> dfs_stack;

void tarjan(int start) {
    dfn[start] = low[start] = ++ num;
    in_edge[start] = -1;
    cur[start] = 0;

    dfs_stack.push_back(start);
    st.push_back(start);

    while (!dfs_stack.empty()) {
        int now = dfs_stack.back();

        if (cur[now] < G[now].size()) {
            edge e = G[now][cur[now]];
            cur[now] ++;
            int next = e.to;

            if (e.id == in_edge[now]) continue;

            if (!dfn[next]) {
                dfn[next] = low[next] = ++ num;
                in_edge[next] = e.id;
                cur[next] = 0;
                
                dfs_stack.push_back(next);
                st.push_back(next);
            }
            else if (dfn[next] < dfn[now]) {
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

        G[u].push_back({v, i});
        G[v].push_back({u, i});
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

两份模板的时间、空间复杂度均为 $O(n + m)$。

- **时间**：邻接表共扫 $2m$ 条记录，每个点在两个栈中各进出一次；点双每个分量最多额外写入一个父节点，总输出 $O(n)$。
- **空间**：邻接表占 $O(n + m)$，其余数组、两个点栈和答案均为 $O(n)$。

## 易错点 / 注意事项

> [!WARNING]
> 孤立点单独构成一个点双和一个边双；一条桥的两端构成一个点双，但分属两个边双。

> [!WARNING]
> `low[v] == dfn[u]` 时点双模板会弹出分量，但 `v` 的子树仍能经另一条边回到 `u`，树边 `u—v` 不是桥。父子间两条重边就是这种情况。

> [!WARNING]
> 显式 DFS 栈在长链上也要 $O(n)$ 空间，由 `vector` 分配，不占函数调用栈。
