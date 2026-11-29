---
part: 6
section: '6.1'
title: 前缀函数与 KMP 算法
file: 01-前缀函数与KMP算法.md
source: sources/docx/算法手册1.docx
status: converted
---

# 6.1 前缀函数与 KMP 算法

## 定义 / 核心思想

KMP 解决单模式串匹配：在主串中找出模式串的全部出现位置。

**前缀函数**：$\pi[i]$ 是子串 $s[0..i]$ 最长的相等**真**前缀与真后缀的长度（真 = 不取整串；代码中的数组名是 `pi`）。

## 适用场景

单模式串匹配（在主串中查找模式串的全部出现位置）、求字符串的最小循环节、求字符串的 border、配合失配树做多模式串问题等。

## 模板代码

### 前缀函数模板代码

```cpp
vector<int> prefix_function(std::string s) {
    int n = s.size();
    vector<int> pi(n);
    for (int i = 1; i < n; i++) {
        int j = pi[i - 1];
        while (j > 0 && s[i] != s[j]) j = pi[j - 1];
        if (s[i] == s[j]) j++;
        pi[i] = j;
    }
    return pi;
}
```

### KMP 模板代码

本块依赖上面的 `prefix_function`；单独复制时要一并复制，或把前缀函数内联进来。

把两串拼成 `pattern + '#' + text`（`'#'` 是两串中都不出现的分隔符），对拼接串跑一遍前缀函数：分隔符挡住了跨界的匹配，`lps[i] == m` 当且仅当 `text` 在 `i - 2m` 处完成一次完整匹配。

```cpp
//text是原字符串，pattern是需要配对的模式串
vector<int> find_occurrences(std::string text, std::string pattern) { 
    std::string cur = pattern + '#' + text;
    int sz1 = text.size(), sz2 = pattern.size();
    vector<int> pos; // 对应位置
    vector<int> lps = prefix_function(cur);
    for (int i = sz2 + 1; i <= sz1 + sz2; i++) {
        if (lps[i] == sz2) pos.push_back(i - 2 * sz2);
    }
    return pos;
}
```

## 复杂度分析

- **时间**：$O(n + m)$，$n$ 为主串长、$m$ 为模式串长。均摊论证：`j` 在每个位置至多加 1，`while` 回跳的总量不超过总增量，两串各扫一遍。
- **空间**：$O(n + m)$，拼接串与 `lps` 数组。

## 易错点 / 注意事项

> [!WARNING]
> `pi` 的下标从 0 开始，`pi[0] = 0`；循环里的 `j` 表示「当前已匹配上的前缀长度」，同时正好是下一个待比较的前缀下标。

> [!WARNING]
> 失配时用 `while (j > 0 && s[i] != s[j]) j = pi[j - 1];` 不断回跳，回跳到 0 就停下，不要写成死循环。

> [!WARNING]
> `find_occurrences` 用 `'#'` 作分隔符，因此 `'#'` 不能出现在原串或模式串中；若字符集可能包含，换一个未出现的哨兵，或改写不拼接的 KMP。

> [!WARNING]
> 前缀函数取的是「真」前后缀，不能是整串，因此 `pi[i] <= i` 恒成立。

> [!WARNING]
> KMP 的主串指针不回退、只有模式串指针回跳，这是线性的关键。

> [!WARNING]
> 串 `s` 的最短循环节长度是 `n - pi[n-1]`（`n` 为串长）；`n % (n - pi[n-1]) == 0` 时它是整周期，否则循环节只覆盖一个前缀。P4391 的答案正是这个长度。

## 完整提交代码

> 以下为独立提交程序，自带完整头文件，可直接复制提交；不要拼接进 1.1 模板。注意完整提交用 `next[1..n]`（`next[0] = -1` 的失配数组风格），与模板的 `pi` 差一个位移——`next[i]` 对应 $\pi[i-1]$。

### 洛谷 P4391 [BalticOI 2009] Radio Transmission

> [!TIP]
> **题意**：`s` 是无限重复串 `w·w·…` 的前 `n` 个字符，问最短的 `w` 是什么。
>
> **做法**：输出 `n - next[n]`，一行解决。
>
> **原理**：`next[n]` 是整串的最长真 border。`s` 有周期 `p`，当且仅当长度为 `n - p` 的前缀是整串的 border——所以最短周期对应最长 border。例：`s = abcab` 时最长 border 是 `ab`，答案是 `abc`。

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
#include <array>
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
    int n;
    cin >> n;

    std::string s;
    cin >> s;

    auto Get_Next = [&](std::string &s) -> vector<int> {
        vector<int> next(n + 1);
        if (n == 0) return next;   // 空串边界
        next[0] = -1;
        next[1] = 0;

        int i = 2, back = 0;
        while (i <= n) {
            if (s[i - 1] == s[back]) {
                next[i ++] = ++ back;
            }
            else if (back) {
                back = next[back];
            }
            else {
                next[i ++] = 0;
            }
        }

        return next;
    };

    vector<int> next = Get_Next(s);

    cout << n - next[n] << endl;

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

### 洛谷 P4824 [USACO15FEB] Censoring S

> [!TIP]
> **题意**：文本中每出现敏感词就删除，删除后左右两段拼接、可能又拼出新的敏感词，求最终剩下的串。
>
> **做法**：逐字符压栈，栈里每个位置存「到此为止敏感词已匹配的长度 −1」。新字符从栈顶记录的长度继续匹配：不中就沿失配指针回跳（第 249–263 行），匹配满就把栈顶弹出 `m` 个字符，完成一次删除。
>
> **删除后为什么不用重头匹配**：弹栈后新栈顶存的长度就是拼接处的匹配状态，下一个字符直接接着比。
>
> **复杂度**：每个字符进栈一次、至多弹出一次，回跳量被均摊，$O(n + m)$。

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
#include <array>
// 支持lcm函数
#define LL long long
#define ULL unsigned long long
#define pair_int std::pair<int, int>
#define pair_LL std::pair<LL, LL>
const int INF_INT = 0x3f3f3f3f;
const LL INF_LL = 1e18;
const LL mod = 998244353;
const int MAXL = 1e6 + 5;
using std::cin;
using std::cout;
using std::endl;
using std::vector;
#define endl '\n' // 交互题记得去掉

int stk1[MAXL];
char stk2[MAXL];
int top1;
void solve()
{
    // std::cout << std::fixed << std::setprecision(2);
    // std::cout.unsetf(std::ios::fixed);
    std::string s1, s2;
    cin >> s1 >> s2;

    auto Get_Next = [&](std::string &s) -> vector<int> {
        int n = s.size();
        vector<int> next(n + 1);
        next[0] = -1;
        next[1] = 0;
        int i = 2, back = 0;
        while (i <= n) {
            if (s[i - 1] == s[back]) {
                next[i ++] = ++ back;
            }
            else if (back) {
                back = next[back];
            }
            else {
                next[i ++] = 0;
            }
        }

        return next;
    };

    vector<int> next = Get_Next(s2);

    int x = 0, y = 0;
    int n = s1.size(), m = s2.size();

    while (x < n) {
        if (top1) {
            y = stk1[top1 - 1] + 1;
            while (y && s1[x] != s2[y]) {
                y = next[y];
            }
            if (s1[x] != s2[y]) y = -1;
            stk2[top1] = s1[x];
            stk1[top1 ++] = y;
        }
        else {
            y = 0;
            if (s1[x] != s2[y]) y = -1;
            stk2[top1] = s1[x];
            stk1[top1 ++] = y;
        }

        if (y >= m - 1) {
            top1 -= m;
        }
        x ++;
    }

    std::string ans;

    while (top1) {
        ans.push_back(stk2[-- top1]);
    }

    //cout << ans << endl;

    for (int i = (int)ans.size() - 1; i >= 0; i --) {
        cout << ans[i];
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
    for (int i = 0; i < _; i ++)
    {
        solve();
    }
    return 0;
}
```
