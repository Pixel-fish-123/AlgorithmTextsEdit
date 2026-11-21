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

KMP 算法通过利用前缀函数的特性，来快速从字符串中寻找对应的子串进行配对，简单理解就是在另一个字符串上找到一个指定的字符串的算法。

前缀函数：简单理解就是，$f(i)$ 为子串 $s\lbrack 0\ \ldots\ i\rbrack$ 最长的相等的真前缀与真后缀的长度。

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

```cpp
vector<int> find_occurrences(std::string text, std::string pattern) { //text是原字符串，pattern是需要配对的模式串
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

时间复杂度 $O(n\  + \ m)$，其中 $n$ 为主串长度、$m$ 为模式串长度。

## 易错点 / 注意事项

> [!WARNING]
> 前缀函数的下标从 0 开始，`f[0] = 0`，循环里的 `j` 表示「当前已经匹配上的前缀长度」，同时正好是下一个待比较的前缀下标。

> [!WARNING]
> 失配时用 `while (j > 0 && s[i] != s[j]) j = f[j - 1];` 不断回跳，回跳到 0 就停下，不要写成死循环。

> [!WARNING]
> 前缀函数的定义是「真前缀」与「真后缀」，也就是不能取整个串本身，因此 `f[i] < i + 1` 恒成立。

> [!WARNING]
> KMP 匹配时主串指针 `i` 不回退，只有模式串指针 `j` 回退，这是 KMP 线性的关键。

## 完整提交代码

下面是本题的完整可提交代码，主函数与输入输出框架都已写好，可直接复制提交。

### 洛谷 P4391 [BalticOI 2009] Radio Transmission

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

    for (int i = ans.size() - 1; i >= 0; i --) {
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
