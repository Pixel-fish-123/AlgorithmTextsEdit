---
part: 4
section: '4.5'
title: 有向图负环判定（SPFA）
file: 05-有向图负环判定（SPFA）.md
source: sources/docx/算法手册1.docx
status: converted
---

# 4.5 有向图负环判定（SPFA）

## 定义 / 核心思想

算法类型：SPFA + 入队次数计数判负环。

建图：按题意逐行加边——$w \geq \ 0$ 加双向两条边，$w < 0$ 只加 $u \rightarrow \ v$ 的单向边。

判定原理：从源点 $1$ 出发跑 SPFA（队列优化的 Bellman-Ford）。额外维护 `cnt[x]` 表示点 $x$ 被压入队列的次数：

- 无负环时：最短路边数不超过 $n - 1$，每个点的最短路最多被松弛 $O(n)$ 次，入队次数有界；
- 存在从 $1$ 可达的负环时：沿着负环每绕一圈，环上点的 `dist` 都会继续变小、无限次触发松弛，环上点会不断重新入队。

因此一旦某点入队次数超过 $n$（`cnt[next] > N`），即可断定存在从 $1$ 出发可达的负环，立即返回；SPFA 自然结束则说明无负环。由于松弛只发生在从 $1$ 可达的点上，判定范围恰好就是"从顶点 $1$ 出发能到达"的负环，与题意一致。

存在输出 `YES`，否则输出 `NO`。

## 适用场景

判断有向图中是否存在从源点可达的负环；若存在，最短路无意义。

## 模板代码

```cpp
#include<math.h>
#include<iostream>
#include<cstring>
#include<stdio.h>
#include<algorithm>
#include<vector>
#include<queue>
#include<iomanip>
#include<string>
#include<map>
#include<stack>
#include<set>
#include<bitset>
#include<random>
#define LL long long
#define ULL unsigned long long
#define pair_int pair<int, int>
#define pair_LL pair<LL, LL>
const int INF_INT = 0x3f3f3f3f;
const LL INF_LL = 1e18;
const LL mod = 998244353;
const LL MAXL = 3e3 + 5;
using std::cin;
using std::cout;
using std::endl;
struct edge{
    int u, v;
};
void add(int x, int y, int w, std::vector<edge> e[])
{
    edge next_ = {y, w};
    e[x].push_back(next_);
    return;
}
bool spfa(std::vector<edge> e[], int N)
{
    std::queue<int> q;
    std::vector<int> dist(N + 2, INF_INT);
    std::vector<int> cnt(N + 2, 0);
    std::vector<bool> v(N + 2, false);
    dist[1] = 0, v[1] = 1;
    //cnt[1] ++;
    q.push(1);
    while (!q.empty()) {
        int now = q.front();
        //cout << "now:" << now << endl;
        q.pop();
        v[now] = 0;
        for(int i = 0; i < e[now].size(); i ++) {
            int next_ = e[now][i].u, val = e[now][i].v;
            //cout << now << "--- >" << next_ << " " << cnt[now] << " " << cnt[next_] << endl;
            if(dist[next_] > dist[now] + val) {
                dist[next_] = dist[now] + val;
                if (!v[next_]) {
                    v[next_] = 1;
                    q.push(next_);
                    cnt[next_] ++;
                    if(cnt[next_] > N) return 1;
                }
            }
        }
    }
    return 0;
}
void solve()
{
    int N, M;
    cin >> N >> M;
    std::vector<edge> e[N + 2];
    for(int i = 0; i < M; i ++) {
        int x, y, w;
        cin >> x >> y >> w;
        add(x, y, w, e);
        if(w >= 0) add(y, x, w, e);
    }
    if(spfa(e, N)) cout << "YES" << endl;
    else cout << "NO" << endl;
    return;
}
int main()
{
    /*std::ios::sync_with_stdio(false); cin.tie(nullptr); cout.tie(nullptr);
    freopen("test.in", "r", stdin);
    freopen("output.out", "w", stdout);*/
    int _ = 1;
    cin >> _;
    for (int i = 0; i < _; i++) {
        solve();
    }
    return 0;
}
```

## 复杂度分析

- 时间复杂度：单组数据最坏 $O(nm)$（SPFA 上界，本题规模 $n \leq \ 2 \times \ 10^{3}$、$m \leq \ 3 \times \ 10^{3}$ 完全可过）；负环被检出时往往远早于上界就会触发。
- 空间复杂度：$O(n + m)$。

## 易错点 / 注意事项

> [!WARNING]
> 判定条件是「某点入队次数 $> \ n$」，不是 $\geq \ n$；写错会在无负环时误判。

> [!WARNING]
> 题目要的是从顶点 1 出发可达的负环，所以只从 1 号点跑 SPFA，不要对每个点都跑一遍。

> [!WARNING]
> $w\  \geq \ 0$ 要加双向边，$w\  < \ 0$ 只加单向边——题目说的 $m$ 不是边数，别按 $m$ 开边数组。
