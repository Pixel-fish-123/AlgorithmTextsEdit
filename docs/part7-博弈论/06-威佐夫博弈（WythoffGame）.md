---
part: 5
section: '5.6'
title: 威佐夫博弈（Wythoff Game）
file: 06-威佐夫博弈（WythoffGame）.md
source: sources/docx/算法手册1.docx
status: converted
---

# 5.6 威佐夫博弈（Wythoff Game）

## 定义 / 核心思想

算法类型：威佐夫博弈（Wythoff Game）结论 + 整数化判定。

必败态（P-position）的形态：设 $\varphi = \frac{1 + \sqrt{5}}{2}$（黄金分割比），威佐夫博弈的必败态恰为

$$(\lfloor\ k\varphi\rfloor,\lfloor\ k\varphi\rfloor + k),\ k = 0,1,2,\ldots$$

即两堆差为 $k$ 时，较小堆必须恰为 $\lfloor\ k\varphi\rfloor$。先手面对必败态输出 $0$，否则输出 $1$。正确性基于 Beatty 序列定理：$\varphi$ 与 $\varphi^{2} = \varphi + 1$ 的倒数和为 $1$，序列 $\{\lfloor\ k\varphi\rfloor\}$ 与 $\{\lfloor\ k\varphi^{2}\rfloor\} = \{\lfloor\ k\varphi\rfloor + k\}$ 恰好无重复地划分全体正整数——由此可证任何操作都会离开必败态集合，而任何非必败态都能一步回到必败态。

避免浮点误差的整数判定：先令 $a \leq \ b$，记 $k = b - a$。"$a = \lfloor\ k\varphi\rfloor$" 等价于

$$a \leq \ k\varphi < a + 1 \Longleftrightarrow 2a - k \leq \ k\sqrt{5} < 2a + 2 - k \Longleftrightarrow {(2a - k)}^{2} \leq \ 5k^{2} < {(2a + 2 - k)}^{2}$$

三个平方数都用 `long long` 精确计算（$a \leq 10^{9}$ 时 $(2a-k)^2$ 最大约 $4 \times 10^{18}$，$5k^2$ 最大约 $5 \times 10^{18}$，都小于 `long long` 上限 $9.22 \times 10^{18}$），完全规避 $\sqrt{5}$ 的精度问题。满足不等式组即处于必败态，输出 $0$；否则输出 $1$。

## 适用场景

两堆石子，每次可从一堆取任意多枚、或从两堆同时取相同枚数的公平组合游戏。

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
    LL a, b;
    cin >> a >> b;

    if (a > b) std::swap(a, b);

    LL k = b - a;
    LL l = (a * 2 - k) * (a * 2 - k);
    LL m = 5 * k * k;
    LL r = ((a + 1) * 2 - k) * ((a + 1) * 2 - k);
    if (l <= m && m < r) cout << 0 << endl;
    else cout << 1 << endl;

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

## 复杂度分析

- 时间复杂度：$O(1)$。
- 空间复杂度：$O(1)$。

## 易错点 / 注意事项

> [!WARNING]
> 必败态形态是 $(\lfloor\ k\varphi\rfloor,\lfloor\ k\varphi\rfloor + k)$，其中 $\varphi = \frac{1 + \sqrt{5}}{2}$；先令 $a \leq \ b$、$k = b - a$ 再判定。

> [!WARNING]
> 不要用浮点算 $k\varphi$：$a$ 可达 $10^{9}$，浮点误差会判错。用整数不等式 ${(2a - k)}^{2} \leq \ 5k^{2} < {(2a + 2 - k)}^{2}$ 精确比较。

> [!WARNING]
> $a \leq 10^{9}$ 时 ${(2a - k)}^{2}$ 最大约 $4 \times 10^{18}$，$5k^2$ 最大约 $5 \times 10^{18}$，都必须开 `long long`。
