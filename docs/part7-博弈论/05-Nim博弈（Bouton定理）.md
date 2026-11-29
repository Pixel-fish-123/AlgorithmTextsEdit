---
part: 5
section: '5.5'
title: Nim 博弈（Bouton 定理）
file: 05-Nim博弈（Bouton定理）.md
source: sources/docx/算法手册1.docx
status: converted
---

# 5.5 Nim 博弈（Bouton 定理）

## 定义 / 核心思想

算法类型：博弈论——Nim 博弈（Bouton 定理）。

结论：先手必胜当且仅当所有堆石子数的异或和不为 $0$。记 $S = a_{1} \oplus \ a_{2} \oplus \cdots \oplus \ a_{n}$，判定即 $S \neq \ 0$ 输出 `Yes`，否则输出 `No`。

证明要点（从必败态出发的双向论证）：

- $S = 0$ 时任意操作后必有 $S' \neq \ 0$：一次操作只改变某一堆 $a_{i}$，若 $S' = S = 0$ 则 $a_{i}' = a_{i}$，与"必须取走至少一枚"矛盾；
- $S \neq \ 0$ 时存在操作使 $S' = 0$：设 $S$ 的最高位为 $k$，必存在某堆 $a_{i}$ 的第 $k$ 位为 $1$，且 $a_{i} \oplus \ S < a_{i}$（异或后最高位被消去），从该堆取走 $a_{i} - (a_{i} \oplus \ S)$ 枚即可；
- 全零局面（终态，轮到者输）异或和恰为 $0$。

于是从异或和非零的局面出发，先手总能把异或和为零的局面留给对手，而对手任何操作都会破坏这一性质，最终先手拿到最后一枚石子获胜。代码对每组数据把所有堆异或起来判断即可。

## 适用场景

多堆石子轮流取、每次可从一堆取任意多枚的公平组合游戏；也是 SG 定理的最基本特例。

## 模板代码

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
const int MAXL = 0;
using std::cin;
using std::cout;
using std::endl;
using std::vector;
#define endl '\n' // 交互题记得去掉

void solve()
{
    // std::cout << std::fixed << std::setprecision(2);
    // std::cout.unsetf(std::ios::fixed);
    int N;
    int temp = 0;
    cin >> N;
    for (int i = 0; i < N; i ++) {
        int now;
        cin >> now;
        temp ^= now;
    }

    if (temp == 0) {
        cout << "No" << endl;
    }
    else {
        cout << "Yes" << endl;
    }
    return;
}

int main()
{
    std::ios::sync_with_stdio(false);
    cin.tie(nullptr);
    cout.tie(nullptr);
    int _ = 1;
    cin >> _;
    for (int i = 0; i < _; i ++)
    {
        solve();
    }
    return 0;
}
```

## 复杂度分析

- 时间复杂度：$O(n)$ 每组数据，总计 $O(\sum_{}^{}n)$。
- 空间复杂度：$O(1)$。

## 易错点 / 注意事项

> [!WARNING]
> 结论是「异或和 $\neq \ 0$ 则先手必胜」，不要记反。

> [!WARNING]
> 证明的两个方向都要会：$S = 0$ 时任何操作都让 $S' \neq 0$；$S \neq 0$ 时必存在一堆能取到让 $S' = 0$。

> [!WARNING]
> 每堆石子数可达 $2^{31} - 1$，异或用 `int` 即可；用 `long long` 也不会改变结果。异或运算不涉及取模，不要额外做取模。

## 完整提交代码

> 以下为独立提交程序，自带完整头文件；不要直接拼接进 1.1 模板。

下面是本题的完整可提交代码，主函数与输入输出框架都已写好，可直接复制提交。

### 洛谷 P4279 [SHOI2008] 小约翰的游戏（Anti-Nim）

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
const int MAXL = 0;
using std::cin;
using std::cout;
using std::endl;
using std::vector;
#define endl '\n' // 交互题记得去掉

void solve()
{
    // std::cout << std::fixed << std::setprecision(2);
    // std::cout.unsetf(std::ios::fixed);

    int N;
    int xor_ = 0;
    cin >> N;

    int tot = 0;
    for (int i = 0; i < N; i ++) {
        int now;
        cin >> now;
        if (now == 1) tot ++;
        xor_ ^= now;
    }

    if (tot == N) {
        if (tot % 2 == 0) cout << "John" << endl;
        else cout << "Brother" << endl;
    }
    else {
        if (xor_ != 0) {
            cout << "John" << endl;
        }
        else {
            cout << "Brother" << endl;
        }
    }
    return;
}

int main()
{
    std::ios::sync_with_stdio(false);
    cin.tie(nullptr);
    cout.tie(nullptr);
    int _ = 1;
    cin >> _;
    for (int i = 0; i < _; i ++)
    {
        solve();
    }
    return 0;
}
```

### 洛谷 P6487 [COCI 2010/2011 #4] HRPA（Fibonacci Nim）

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
const LL MAXL = 1005;
using std::cin;
using std::cout;
using std::endl;
using std::vector;
#define endl '\n' // 交互题记得去掉

LL fac[MAXL];
LL tot;
void build() {
    fac[1] = 1;
    fac[2] = 2;

    tot = 3;
    while (fac[tot - 1] <= 1e15) {
        fac[tot] = fac[tot - 1] + fac[tot - 2];
        tot ++;
    }

    return;
}


void solve()
{
    // std::cout << std::fixed << std::setprecision(2);
    // std::cout.unsetf(std::ios::fixed);
    LL N;
    LL res = INF_LL;

    build();
    cin >> N;

    // tot 指向最后一个已写元素的下一个位置，所以从 tot - 1 开始
    for (int i = tot - 1; i >= 1; i --) {
        if (N >= fac[i]) {
            N -= fac[i];
            res = fac[i];
        }
    }

    cout << res << endl;

    return;
}

int main()
{
    std::ios::sync_with_stdio(false);
    cin.tie(nullptr);
    cout.tie(nullptr);
    int _ = 1;
    // cin >> _;
    for (int i = 0; i < _; i ++)
    {
        solve();
    }
    return 0;
}
```
