---
part: 4
section: '4.7'
title: 最小环（Floyd）
file: 07-最小环（Floyd）.md
source: sources/docx/算法手册1.docx
status: converted
---

# 4.7 最小环（Floyd）

## 定义 / 核心思想

**最小环是边权和最小的环**。

本题即洛谷 P6175 无向图的最小环：环至少包含 3 个点；

**Floyd 求最小环**：枚举环上编号最大的点 `k`，把环拆成三段——直接边 `i—k`、直接边 `k—j`，加上一条只经过编号小于 `k` 的点、从 `i` 到 `j` 的最短路（`i < j < k`）：

$$i \to k \to j \to \cdots \to i$$

- `dist[i][j]`：此刻只经过 `< k` 的点的最短路；
- `w[i][k] + w[k][j]`：两条直接边；
- 相加就是一个经过 `k` 的环。

## 适用场景

**无向图**最小环，点数 $n \le 500$ 量级，稠密图更合适。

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
const int MAXL = 510;  // 按题目修改

int N, M;

LL w[MAXL][MAXL];
LL dist[MAXL][MAXL];

LL floyd() {
    LL ans = INF_LL;
    for (int k = 1; k <= N; k ++) {
        // 先统计以 k 为最大编号节点的候选环
        for (int i = 1; i < k; i ++) {
            for (int j = i + 1; j < k; j ++) {
                if (w[i][k] == INF_LL || w[k][j] == INF_LL || dist[i][j] == INF_LL) continue;
                ans = std::min(ans, dist[i][j] + w[i][k] + w[k][j]);
            }
        }
        // 再更新最短路
        for (int i = 1; i <= N; i ++) {
            if (dist[i][k] == INF_LL) continue;
            for (int j = 1; j <= N; j ++) {
                if (dist[k][j] == INF_LL) continue;
                dist[i][j] = std::min(dist[i][j], dist[i][k] + dist[k][j]);
            }
        }
    }
    return ans;
}

void solve()
{
    cin >> N >> M;

    for (int i = 1; i <= N; i ++) {
        for (int j = 1; j <= N; j ++) {
            w[i][j] = INF_LL;
            dist[i][j] = INF_LL;
        }
        dist[i][i] = 0;
    }

    for (int i = 0; i < M; i ++) {
        int u, v;
        LL val;
        cin >> u >> v >> val;

        if (u == v) continue;
        w[u][v] = w[v][u] = std::min(w[u][v], val);
        dist[u][v] = dist[v][u] = w[u][v];
    }

    LL ans = floyd();

    if (ans == INF_LL) {
        cout << "No solution." << endl;
    }
    else {
        cout << ans << endl;
    }
    return;
}
```

## 复杂度分析

- 时间：$O(n^3)$，Floyd 的三重循环。
- 空间：$O(n^2)$，`w` 和 `dist` 两个邻接矩阵。

## 易错点 / 注意事项

> [!WARNING]
> 统计答案必须在 Floyd 用 `k` 更新 `dist` 之前。先更新再统计会让 `dist[i][j]` 经过 `k`，同一个环被重复计算，甚至把错误路径算成环。

> [!WARNING]
> `w[i][i]` 要保留 `INF`，不要把 `w` 的对角线也设成 0；否则会把自环当成答案。`dist[i][i] = 0` 是给最短路用的，两者不要混。

> [!WARNING]
> 无向图用 `i < j < k` 统计一次即可；如果写成所有 `i, j` 会把同一个环统计多次。有向图的最小环需要另外处理自环和二元环。

> [!WARNING]
> 边权和可能超过 `int`，`dist`、`w`、`ans` 都要用 `long long`，`INF` 要足够大且不会在相加时溢出。

> [!WARNING]
> 重边要取最小值，否则直接边可能不是最优的。
