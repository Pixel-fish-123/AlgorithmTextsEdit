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

算法类型：倍增求 LCA（在线算法）。

预处理：从根出发一次 DFS，记录每个点的深度 `depth` 与直接父亲 `anc[x][0]`；再通过递推

$$anc\lbrack i\rbrack\lbrack j\rbrack = anc\lbrack anc\lbrack i\rbrack\lbrack j - 1\rbrack\rbrack\lbrack j - 1\rbrack$$

预处理出每个点向上跳 $2^{j}$ 步到达的祖先。$N \leq \ 5 \times \ 10^{5} < 2^{19}$，$j$ 取到 $18$ 已足够覆盖任意深度差。注意代码中 `depth[root]=1`、`anc[root][0]=root`——根的祖先指向自身，使"跳出根"的跳跃自动失效（深度不再变化），不需要额外判界。

查询 `LCA(u, v)` 分三步：

1. 深度对齐：保证 $u$ 是较深的点，从高位到低位枚举 $j$，只要 $anc\lbrack u\rbrack\lbrack i\rbrack$ 的深度仍 $\geq \ depth\lbrack v\rbrack$ 就把 $u$ 上跳 $2^{i}$ 步，最终 $u,v$ 同深；
2. 特判重合：若此时 $u = v$（含询问两点相同的情形），$u$ 本身就是 LCA，直接返回——这一步覆盖了"不保证 $a \neq \ b$"的边界；
3. 同步上跳：再次从高位到低位，只要 $anc\lbrack u\rbrack\lbrack i\rbrack \neq \ anc\lbrack v\rbrack\lbrack i\rbrack$ 就把两点同时上跳。循环结束后两点恰好位于 LCA 的下一层，答案为 $anc\lbrack u\rbrack\lbrack 0\rbrack$。

从高位枚举是为了用二进制拆分精确凑出任意步数；"跳到不同点才跳"保证了不会越过 LCA。

## 适用场景

树上两点间路径、树上距离、树上差分、需要反复求 LCA 的题目。倍增法在线，支持随时插入询问；若询问全部已知，可用 Tarjan 离线做到近似线性。

## 模板代码

```cpp
#include<cmath>
#include<iostream>
#include<cstring>
#include<cstdio>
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
const LL MAXL = 5e5 + 10;
using std::cin;
using std::cout;
using std::endl;

int N, M, root;
std::vector<int> G[MAXL];
int depth[MAXL], fa[MAXL];
int anc[MAXL][20];

void init()
{
    for (int j = 1; j <= 18; j ++) {
        for (int i = 1; i <= N ; i ++) {
            anc[i][j] = anc[anc[i][j - 1]][j - 1];
        }
    }
    return;
}

void dfs (int now, int fa)
{
    for (int i = 0; i < G[now].size(); i ++) {
        int next_ = G[now][i];
        if (next_ == fa) continue;
        depth[next_] = depth[now] + 1;
        anc[next_][0] = now;
        dfs(next_, now);
    }
}

int LCA(int u, int v)
{
    if(depth[u] < depth[v]) std::swap(u, v);
    if(depth[u] > depth[v]) {
        for (int i = 18 ; i >= 0; i --) {
            if (depth[anc[u][i]] >= depth[v]) {
                u = anc[u][i];
            }
        }
    }
    if(u == v) return u;
    for(int i = 18 ; i >= 0; i --) {
        if(anc[u][i] != anc[v][i]) {
            u = anc[u][i];
            v = anc[v][i];
        }
    }
    return anc[u][0];
}

void solve()
{
    cin >> N >> M >> root;
    for(int i = 0; i < N - 1; i ++) {
        int u, v;
        cin >> u >> v;
        G[u].emplace_back(v);
        G[v].emplace_back(u);
    }
    depth[root] = 1;
    anc[root][0] = root;
    dfs(root, 0);
    init();
    for(int i = 0; i < M; i ++) {
        int u, v;
        cin >> u >> v;
        cout << LCA(u, v) << endl;
    }
    return;
}

int main()
{
    //std::ios::sync_with_stdio(false); cin.tie(nullptr); cout.tie(nullptr);
    int _ = 1;
    for (int i = 0; i < _; i++) {
        solve();
    }
    return 0;
}
```

## 复杂度分析

- 时间复杂度：预处理 $O(N\log\ N)$，单次询问 $O(\log\ N)$，总计 $O((N + M)\log\ N)$。
- 空间复杂度：$O(N\log\ N)$，倍增表 `anc`。

## 易错点 / 注意事项

> [!WARNING]
> `depth[root] = 1`、`anc[root][0] = root`：根的祖先指向自身，这样「跳出根」的跳跃自动失效，不需要额外判界。

> [!WARNING]
> 倍增表第二维要开到 $\lceil\ \log_{2}\ N\rceil$，$N\  \leq \ 5 \times 10^{5}$ 时开到 20 足够；开小了会漏跳。

> [!WARNING]
> 查询分三步：深度对齐 -> 若已重合直接返回 -> 同步上跳；漏掉「特判重合」这一步，在询问两点相同时会多跳一层。

> [!WARNING]
> 从高位向低位枚举 $j$，才能用二进制拆分精确凑出任意步数。
