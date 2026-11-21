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

- 割点：设一个无向连通图 G，如果删除某个顶点 u 以及所有和它相关联的边之后，图变得不连通，那么这个点 u 就叫做这个图的割点。
- 割边：设一个无向连通图 G，如果删除某条边 e 后，图变得不连通，那么这条边 e 就叫做这个图的桥，也叫割边。
- 点双连通分量：对于两个点 u, v，如果删去任意一个其他点（注意不能删 u, v 自己）都不能让它们失去连通性，就说它们点双连通；一个极大的点双连通子图，就叫点双连通分量。OI Wiki 指出：点双连通关系不具有传递性。
- 边双连通分量：对于两个点 u, v，如果删去任意一条边都不能让它们失去连通性，就说它们边双连通；一个极大的边双连通子图，就叫边双连通分量。OI Wiki 也强调：边双连通关系具有传递性。

求法：用 `dfn`（时间戳）和 `low`（能回溯到的最早时间戳）做一遍 DFS，通过 `low[v] >= dfn[u]` 判断割点、`low[v] > dfn[u]` 判断割边，并用栈维护当前连通块。

## 适用场景

求点双连通分量与边双连通分量，也可用于求割点、割边、缩点建树（圆方树）等。

## 模板代码

### 点双连通分量（洛谷 P8435）

```cpp
//点双连通分量
int N, M;
struct edge
{
    int to, id;
};
struct node
{
    int u, v;
};
vector<edge> G[MAXL];
int dfn[MAXL], low[MAXL];
int num = 0, cnt = 0;
vector<node> st;
vector<int> ans[MAXL];
void tarjan(int now, int in_edge) {
    dfn[now] = low[now] = ++ num;

    int child = 0;
    for (int i = 0; i < G[now].size(); i ++) {
        int next = G[now][i].to;
        int id = G[now][i].id;

        if (!dfn[next]) {
            child ++;
            st.push_back({now, next});

            tarjan(next, id);
            low[now] = std::min(low[now], low[next]);

            if (low[next] >= dfn[now]) {
                cnt ++;

                while (true) {
                    node e = st.back();
                    st.pop_back();

                    ans[cnt].push_back(e.u);
                    ans[cnt].push_back(e.v);

                    if (e.u == now && e.v == next) break;
                }
                std::sort(ans[cnt].begin(), ans[cnt].end());
                ans[cnt].erase(std::unique(ans[cnt].begin(), ans[cnt].end()), ans[cnt].end());
            }
        }
        else if (id != in_edge && dfn[next] < dfn[now]) {
            st.push_back({now, next});
            low[now] = std::min(low[now], dfn[next]);
        }
    }

    if (in_edge == -1 && child == 0) {
        cnt ++;
        ans[cnt].push_back(now);
    }
}

void solve()
{
    // std::cout << std::fixed << std::setprecision(2);
    // std::cout.unsetf(std::ios::fixed);
    cin >> N >> M;

    for (int i = 0; i < M; i ++) {
        int u, v;
        cin >> u >> v;

        G[u].push_back({v, i});
        G[v].push_back({u, i});
    }

    for (int i = 1; i <= N; i ++) {
        if (!dfn[i]) {
            tarjan(i, -1);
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

```cpp
//边双连通分量
struct edge
{
    int to, id;
};

int N, M;

vector<edge> G[MAXL];
int dfn[MAXL], low[MAXL], bel[MAXL];
bool bridge[MAXN];

int num = 0, cnt = 0;
vector<int> ans[MAXL];

void tarjan(int now, int in_edge) {
    dfn[now] = low[now] = ++ num;

    for (int i = 0; i < G[now].size(); i ++) {
        int next = G[now][i].to;
        int id = G[now][i].id;

        if (!dfn[next]) {
            tarjan(next, id);
            low[now] = std::min(low[now], low[next]);

            if (low[next] > dfn[now]) {
                bridge[id] = true;
            }
        }
        else if (id != in_edge) {
            low[now] = std::min(low[now], dfn[next]);
        }
    }
}

void dfs(int now) {
    bel[now] = cnt;
    ans[cnt].push_back(now);

    for (int i = 0; i < G[now].size(); i ++) {
        int next = G[now][i].to;
        int id = G[now][i].id;

        if (bel[next] || bridge[id]) continue;

        dfs(next);
    }
}

void solve()
{
    // std::cout << std::fixed << std::setprecision(2);
    // std::cout.unsetf(std::ios::fixed);
    cin >> N >> M;

    for (int i = 0; i < M; i ++) {
        int u, v;
        cin >> u >> v;

        G[u].push_back({v, i});
        G[v].push_back({u, i});
    }

    for (int i = 1; i <= N; i ++) {
        if (!dfn[i]) tarjan(i, -1);
    }

    for (int i = 1; i <= N; i ++) {
        if (!bel[i]) {
            cnt ++;
            dfs(i);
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

时间复杂度约为 $O(n + m)$。

## 易错点 / 注意事项

> [!WARNING]
> 割点的判定有两个条件 —— 根节点需要至少有 2 棵子树，非根节点满足 `low[v] >= dfn[u]`，漏掉根节点的特判会多判割点。

> [!WARNING]
> 割边的判定是 `low[v] > dfn[u]`（严格大于），写成大于等于就变成判割点了。

> [!WARNING]
> 无向图 DFS 要用「边」而不是「父节点」来防止走回头路，因为可能存在重边；链式前向星里用 `i != (e ^ 1)` 这类写法跳过来时的边。

> [!WARNING]
> 点双连通分量之间会共用割点，所以统计点数时不能简单累加各分量大小。

## 完整提交代码

下面是本题的完整可提交代码，主函数与输入输出框架都已写好，可直接复制提交。

### 洛谷 P3469 [POI 2008] BLO-Blockade

```cpp
//
#include <iostream>
#include <cstring>
#include <cstdio>
#include <algorithm>
#include <vector>
#include <queue>
#include <iomanip>
#include <string>
#include <map>
#include <stack>
#include <set>
#include <bitset>
#include <random>
#include <unordered_map>
#include <cmath>
#include <numeric>
#include <sstream>
// 支持lcm函数
#define LL long long
#define ULL unsigned long long
#define pair_int std::pair<int, int>
#define pair_LL std::pair<LL, LL>
const int INF_INT = 0x3f3f3f3f;
const LL INF_LL = 1e18;
const LL mod = 998244353;
const LL MAXL = 1e5 + 5;
using std::cin;
using std::cout;
using std::endl;
using std::vector;
#define endl '\n' // 交互题记得去掉

vector<int> G[MAXL];
int dfn[MAXL], low[MAXL];
int Tsize[MAXL];
bool cut[MAXL];
LL ans[MAXL];
LL num = 0;
int N, M;
void tarjan(int now) {
    dfn[now] = low[now] = ++ num;
    Tsize[now] = 1;

    LL flag = 0, sum = 0;
    for (int i = 0; i < G[now].size(); i ++) {
        int next = G[now][i];

        if (dfn[next] == 0) {
            tarjan(next);
            Tsize[now] += Tsize[next];
            low[now] = std::min(low[now], low[next]);
            if (low[next] >= dfn[now]) {
                flag ++;
                ans[now] += (LL)Tsize[next] * (N - Tsize[next]);
                sum += Tsize[next];
                if (now != 1 || flag > 1) cut[now] = true;
            }
        }
        else low[now] = std::min(low[now], dfn[next]);
    }
    if (cut[now]) {
        ans[now] += (LL)(N - sum - 1) * (sum + 1) + (N - 1);
    }
    else {
        ans[now] = 2 * (N - 1);
    }
}

void solve()
{
    // std::cout << std::fixed << std::setprecision(2);
    // std::cout.unsetf(std::ios::fixed);

    cin >> N >> M;
    for (int i = 0; i < M; i ++) {
        int u, v;

        cin >> u >> v;
        G[u].push_back(v);
        G[v].push_back(u);
    }

    tarjan(1);

    for (int i = 1; i <= N; i ++) {
        cout << ans[i] << endl;
    }

    return;
}

int main()
{
    std::ios::sync_with_stdio(false);
    cin.tie(nullptr);
    cout.tie(nullptr);
    int _ = 1;
    // cin >> _;
    for (int i = 0; i < _; i++)
    {
        solve();
    }
    return 0;
}
```

### 洛谷 P8435 【模板】点双连通分量

```cpp
//
#include <iostream>
#include <cstring>
#include <cstdio>
#include <algorithm>
#include <vector>
#include <queue>
#include <iomanip>
#include <string>
#include <map>
#include <stack>
#include <set>
#include <bitset>
#include <random>
#include <unordered_map>
#include <cmath>
#include <numeric>
#include <sstream>
// 支持lcm函数
#define LL long long
#define ULL unsigned long long
#define pair_int std::pair<int, int>
#define pair_LL std::pair<LL, LL>
const int INF_INT = 0x3f3f3f3f;
const LL INF_LL = 1e18;
const LL mod = 998244353;
const int MAXL = 5e5 + 10;
using std::cin;
using std::cout;
using std::endl;
using std::vector;
#define endl '\n' // 交互题记得去掉

int N, M;

struct edge
{
    int to, id;
};

struct node
{
    int u, v;
};

vector<edge> G[MAXL];

int dfn[MAXL], low[MAXL];
int num = 0, cnt = 0;

vector<node> st;
vector<int> ans[MAXL];


void tarjan(int now, int in_edge) {
    dfn[now] = low[now] = ++ num;

    int child = 0;
    for (int i = 0; i < G[now].size(); i ++) {
        int next = G[now][i].to;
        int id = G[now][i].id;

        if (!dfn[next]) {
            child ++;
            st.push_back({now, next});

            tarjan(next, id);
            low[now] = std::min(low[now], low[next]);

            if (low[next] >= dfn[now]) {
                cnt ++;

                while (true) {
                    node e = st.back();
                    st.pop_back();

                    ans[cnt].push_back(e.u);
                    ans[cnt].push_back(e.v);

                    if (e.u == now && e.v == next) break;
                }
                std::sort(ans[cnt].begin(), ans[cnt].end());
                ans[cnt].erase(std::unique(ans[cnt].begin(), ans[cnt].end()), ans[cnt].end());
            }
        }
        else if (id != in_edge && dfn[next] < dfn[now]) {
            st.push_back({now, next});
            low[now] = std::min(low[now], dfn[next]);
        }
    }

    if (in_edge == -1 && child == 0) {
        cnt ++;
        ans[cnt].push_back(now);
    }
}

void solve()
{
    // std::cout << std::fixed << std::setprecision(2);
    // std::cout.unsetf(std::ios::fixed);
    cin >> N >> M;

    for (int i = 0; i < M; i ++) {
        int u, v;
        cin >> u >> v;

        G[u].push_back({v, i});
        G[v].push_back({u, i});
    }

    for (int i = 1; i <= N; i ++) {
        if (!dfn[i]) {
            tarjan(i, -1);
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

int main()
{
    std::ios::sync_with_stdio(false);
    cin.tie(nullptr);
    cout.tie(nullptr);
    int _ = 1;
    // cin >> _;
    for (int i = 0; i < _; i++)
    {
        solve();
    }
    return 0;
}
```

### 洛谷 P8436 【模板】边双连通分量

```cpp
//
#include <iostream>
#include <cstring>
#include <cstdio>
#include <algorithm>
#include <vector>
#include <queue>
#include <iomanip>
#include <string>
#include <map>
#include <stack>
#include <set>
#include <bitset>
#include <random>
#include <unordered_map>
#include <cmath>
#include <numeric>
#include <sstream>
// 支持lcm函数
#define LL long long
#define ULL unsigned long long
#define pair_int std::pair<int, int>
#define pair_LL std::pair<LL, LL>
const int INF_INT = 0x3f3f3f3f;
const LL INF_LL = 1e18;
const LL mod = 998244353;
const int MAXL = 5e5 + 5;
const int MAXN = 2e6 + 5;
using std::cin;
using std::cout;
using std::endl;
using std::vector;
#define endl '\n' // 交互题记得去掉

struct edge
{
    int to, id;
};

int N, M;

vector<edge> G[MAXL];
int dfn[MAXL], low[MAXL], bel[MAXL];
bool bridge[MAXN];

int num = 0, cnt = 0;
vector<int> ans[MAXL];

void tarjan(int now, int in_edge) {
    dfn[now] = low[now] = ++ num;

    for (int i = 0; i < G[now].size(); i ++) {
        int next = G[now][i].to;
        int id = G[now][i].id;

        if (!dfn[next]) {
            tarjan(next, id);
            low[now] = std::min(low[now], low[next]);
            if (low[next] > dfn[now]) {
                bridge[id] = true;
            }
        }
        else if (id != in_edge) {
            low[now] = std::min(low[now], dfn[next]);
        }
    }
}

void dfs(int now) {
    bel[now] = cnt;
    ans[cnt].push_back(now);

    for (int i = 0; i < G[now].size(); i ++) {
        int next = G[now][i].to;
        int id = G[now][i].id;

        if (bel[next] || bridge[id]) continue;

        dfs(next);
    }
}

void solve()
{
    // std::cout << std::fixed << std::setprecision(2);
    // std::cout.unsetf(std::ios::fixed);
    cin >> N >> M;

    for (int i = 0; i < M; i ++) {
        int u, v;
        cin >> u >> v;

        G[u].push_back({v, i});
        G[v].push_back({u, i});
    }

    for (int i = 1; i <= N; i ++) {
        if (!dfn[i]) tarjan(i, -1);
    }

    for (int i = 1; i <= N; i ++) {
        if (!bel[i]) {
            cnt ++;
            dfs(i);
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

int main()
{
    std::ios::sync_with_stdio(false);
    cin.tie(nullptr);
    cout.tie(nullptr);
    int _ = 1;
    // cin >> _;
    for (int i = 0; i < _; i++)
    {
        solve();
    }
    return 0;
}
```
