---
part: 4
section: '4.6'
title: 2-SAT（Tarjan 强连通分量）
file: 06-2-SAT（Tarjan强连通分量）.md
source: sources/docx/算法手册1.docx
status: converted
---

# 4.6 2-SAT（Tarjan 强连通分量）

## 定义 / 核心思想

**洛谷 P4782【模板】2-SAT 问题**：$n$ 个布尔变量、$m$ 个条件，每个条件形如「$x_{x_1} = v_1$ 或 $x_{x_2} = v_2$」，求一组满足全部条件的取值或判定无解。

每个变量拆成两个文字节点：$i$ 表示「$x_i$ 为真」，$i + N$ 表示「$x_i$ 为假」，文字 $L$ 的节点记作 $[L]$。条件「$a$ 或 $b$」等价于两条对称的蕴含边：

$$[\neg a] \to [b],\quad [\neg b] \to [a]$$

含义是「这一半不成立，则另一半必须成立」。代码用 `id(x, v)` 把「变量 $x$ 取值 $v$」映射到节点，`other(u)` 取否定文字（$\pm N$ 切换），两条边统一写成 `other(a) → b` 与 `other(b) → a`，四种 $(v_1, v_2)$ 组合自然涵盖。

判定：跑一遍 Tarjan 求全部强连通分量。若 `belong[i] == belong[i + N]`，「$x_i$ 真」与「$x_i$ 假」互相可达，输出 `IMPOSSIBLE`；否则必有解。

构造：Tarjan 的分量编号是缩点 DAG 拓扑序的**逆序**（编号小 = 拓扑靠后）。对每个变量取拓扑靠后的文字为真：`belong[i] < belong[i + N]` 时输出 `1`，否则输出 `0`。

## 适用场景

若干「二选一」的限制条件需要同时满足，求一组可行解或判定无解的题目。

## 模板代码

```cpp
#include <bits/stdc++.h>
using namespace std;

using LL = long long;
using ULL = unsigned long long;
using PII = pair<int, int>;

const int INF_INT = 0x3f3f3f3f;
const LL INF_LL = 1e18;
const LL MOD1 = 998244353;
const LL MOD2 = 1e9 + 7;
const int MAXL = 2000010;  // 按题目修改

int N, M;
int head[MAXL], nxt[MAXL], to[MAXL];
int tot = 0;

int dfn[MAXL], low[MAXL];
int cur[MAXL], belong[MAXL];
int num = 0, cnt = 0;

vector<int> st;
vector<int> dfs_stack;

void addEdge(int u, int v) {
    tot ++;
    to[tot] = v;
    nxt[tot] = head[u];
    head[u] = tot;
}

int id(int x, int v) {
    return v == 1 ? x : x + N;
}

int other(int u) {
    if (u <= N) return u + N;
    return u - N;
}

void tarjan(int start) {
    dfn[start] = low[start] = ++ num;
    cur[start] = head[start];

    dfs_stack.push_back(start);
    st.push_back(start);

    while (!dfs_stack.empty()) {
        int now = dfs_stack.back();
        if (cur[now]) {
            int e = cur[now];
            cur[now] = nxt[e];
            int next = to[e];

            if (!dfn[next]) {
                dfn[next] = low[next] = ++ num;
                cur[next] = head[next];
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

    st.reserve(2 * N);
    dfs_stack.reserve(2 * N);

    for (int i = 0; i < M; i ++) {
        int x1, v1, x2, v2;
        cin >> x1 >> v1 >> x2 >> v2;

        int a = id(x1, v1);
        int b = id(x2, v2);

        addEdge(other(a), b);
        addEdge(other(b), a);
    }

    for (int i = 1; i <= 2 * N; i ++) {
        if (!dfn[i]) {
            tarjan(i);
        }
    }

    for (int i = 1; i <= N; i ++) {
        if (belong[i] == belong[i + N]) {
            cout << "IMPOSSIBLE" << endl;
            return;
        }
    }

    cout << "POSSIBLE" << endl;

    for (int i = 1; i <= N; i ++) {
        if (belong[i] < belong[i + N]) {
            cout << "1 ";
        }
        else {
            cout << "0 ";
        }
    }
    cout << endl;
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

- **时间**：$O(n + m)$，Tarjan 对 $2n$ 个点、$2m$ 条边各访问一次。
- **空间**：$O(n + m)$，链式前向星占大头。

## 易错点 / 注意事项

> [!WARNING]
> 每个变量拆两个文字节点：$i$ 表示「$x_i$ 为真」，$i + N$ 表示「$x_i$ 为假」，$\neg$ 就是编号 $\pm N$ 切换。蕴含边方向是 `other(a) → b`，别写反。

> [!WARNING]
> 无解判定是 `belong[i] == belong[i+N]`——真、假两个文字落在同一强连通分量里。

> [!WARNING]
> 取值用 `belong[i] < belong[i+N]`：编号小 = 拓扑靠后，取它才能保证被选文字对蕴含封闭，推导见「构造」。

> [!WARNING]
> 点数 $2n$、边数 $2m$，数组开到 $2 \times 10^6$ 级别。

> [!WARNING]
> 本模板按单组数据实现：`st`、`dfs_stack` 结束时自动清空，但 `dfn`、`belong`、`head`、`tot` 不会复位，多组数据需补清空。

## 完整提交代码

### 洛谷 P5782 [POI 2001 R2] 和平委员会

```cpp
//
#include <bits/stdc++.h>
using namespace std;

using LL = long long;
using ULL = unsigned long long;
using PII = pair<int, int>;

const int INF_INT = 0x3f3f3f3f;
const LL INF_LL = 1e18;
const LL MOD1 = 998244353;
const LL MOD2 = 1e9 + 7;
const int MAXL = 20010;  // 按题目修改

int N, M;

int dfn[MAXL], low[MAXL];
int cur[MAXL], belong[MAXL];
int num = 0, cnt = 0;

vector<int> G[MAXL];
vector<int> st;
vector<int> dfs_stack;

int other(int x) {
    return (x & 1) ? x + 1 : x - 1;
}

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
        G[u].push_back(other(v));
        G[v].push_back(other(u));
    }

    for (int i = 1; i <= 2 * N; i ++) {
        if (!dfn[i]) {
            tarjan(i);
        }
    }

    for (int i = 1; i <= N; i ++) {
        int a = 2 * i - 1;
        int b = 2 * i;

        if (belong[a] == belong[b]) {
            cout << "NIE" << endl;
            return;
        }
    }

    for (int i = 1; i <= N; i ++) {
        int a = 2 * i - 1;
        int b = 2 * i;

        if (belong[a] < belong[b]) {
            cout << a << endl;
        }
        else {
            cout << b << endl;
        }
    }
    return;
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
