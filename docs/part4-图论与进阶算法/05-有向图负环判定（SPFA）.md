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

本题即洛谷 P3385【模板】负环：$T$ 组数据，判断有向图中是否存在从顶点 1 可达的负环，存在输出 `YES`，否则输出 `NO`。

判负环用 SPFA（队列优化的 Bellman-Ford）的路径计数变体：`cnt[x]` 记录当前到 `x` 的最短路候选路径的**边数**，每次松弛成功都把 `cnt[next]` 更新为 `cnt[now] + 1`，无论 `next` 是否已在队列中。

- 无负环时，最短路可以只走简单路径，边数至多 $n - 1$，`cnt` 永远达不到 $n$；
- 一旦 `cnt[next] >= N`，这条候选路径至少有 $n$ 条边，必然经过重复点——松弛链严格变小，其中的环只能是负环。

## 适用场景

判断有向图中是否存在从源点可达的负环；若存在，最短路无意义。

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
const int MAXL = 3005;  // 按题目修改

int N, M;

struct edge
{
    int to, w;
};

vector<edge> G[MAXL];

LL dist[MAXL];
int cnt[MAXL];
bool inque[MAXL];

bool spfa(int start) {
    for (int i = 1; i <= N; i ++) {
        dist[i] = INF_LL;
        cnt[i] = 0;
        inque[i] = false;
    }

    queue<int> q;
    dist[start] = 0;
    inque[start] = true;
    q.push(start);

    while (!q.empty()) {
        int now = q.front();
        q.pop();
        inque[now] = false;

        for (auto e : G[now]) {
            int next = e.to;
            int w = e.w;

            if (dist[next] > dist[now] + w) {
                dist[next] = dist[now] + w;
                cnt[next] = cnt[now] + 1;

                if (cnt[next] >= N) return true;

                if (!inque[next]) {
                    q.push(next);
                    inque[next] = true;
                }
            }
        }
    }

    return false;
}

void solve()
{
    cin >> N >> M;
    for (int i = 1; i <= N; i ++) {
        G[i].clear();
    }

    for (int i = 0; i < M; i ++) {
        int u, v, w;
        cin >> u >> v >> w;

        G[u].push_back({v, w});

        if (w >= 0) {
            G[v].push_back({u, w});
        }
    }

    if (spfa(1)) cout << "YES" << endl;
    else cout << "NO" << endl;
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int T = 1;
    cin >> T;
    while (T--) solve();
    return 0;
}
```

## 复杂度分析

- **时间**：单组最坏 $O(nm)$（SPFA 上界；本题 $n \le 2 \times 10^{3}$、$m \le 3 \times 10^{3}$ 完全可过，负环被检出时往往远早于上界触发）。
- **空间**：$O(n + m)$。

## 易错点 / 注意事项

> [!WARNING]
> 两种计数变体别混：本模板的 `cnt[x]` 是「当前到 `x` 的路径边数」，判定条件为 `cnt[next] >= N`；另一常见写法数「`x` 的入队次数」，判定条件为 `> n`。语义和阈值是配套的，交叉混用会误判或漏判。

> [!WARNING]
> 题目只要从顶点 1 出发可达的负环，所以只从 1 跑一遍 SPFA，不要对每个点都跑。

> [!WARNING]
> $w \ge 0$ 加双向边、$w < 0$ 只加单向边，边的实际条数可达 $2m$，容器按 $2m$ 预留。

> [!WARNING]
> 多组数据记得清空：`G` 在 `solve` 里清，`dist`、`cnt`、`inque` 在 `spfa` 里清。
