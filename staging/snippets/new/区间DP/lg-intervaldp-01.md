---
id: lg-intervaldp-01
title: 区间 DP：最少插入次数构造回文串
kind: new
target: new
target_title: 区间 DP
tags: [区间DP, 字符串]
source: solutions/luogu/P1435_solution.md
source_commit: eb29d10
complexity: O(n^2) 时间，O(n^2) 空间
status: pending
compile: pass
recommendation: 强烈推荐
batch: E5
base_hash: ""
summary: 按区间长度从小到大 DP，求把字符串变成回文串的最少插入字符数，兼可求最长回文子序列。
---

## 用途

求最少插入多少个字符，能使字符串 `s` 变成回文串。设 `dp[l][r]` 为把 `s[l..r]` 变成回文串的最少插入数：

- `s[l] == s[r]`：`dp[l][r] = dp[l+1][r-1]`；
- 否则：`dp[l][r] = min(dp[l+1][r], dp[l][r-1]) + 1`。

按区间长度递增枚举。该 DP 与“最长回文子序列（LPS）”等价：最少插入数 `= n - LPS`。手册目前没有区间 DP 章节，建议新增到 Part 2（与 `2.5 子集枚举与 SOS DP` 并列）或独立的 DP 部分。

## 代码

```cpp
#include <algorithm>
#include <string>
#include <vector>

// 最少插入多少字符，使 s 变成回文串。
int min_insertions_to_palindrome(const std::string& s) {
    int n = static_cast<int>(s.size());
    if (n < 2) return 0;

    std::vector<std::vector<int>> dp(n, std::vector<int>(n, 0));

    for (int len = 2; len <= n; ++len) {
        for (int l = 0; l + len - 1 < n; ++l) {
            int r = l + len - 1;
            if (s[l] == s[r]) {
                dp[l][r] = dp[l + 1][r - 1];
            } else {
                dp[l][r] = std::min(dp[l + 1][r], dp[l][r - 1]) + 1;
            }
        }
    }
    return dp[0][n - 1];
}

// 最长回文子序列长度；与上面的答案满足 lps = n - 最少插入数。
int longest_palindromic_subsequence(const std::string& s) {
    int n = static_cast<int>(s.size());
    if (n < 2) return n;

    std::vector<std::vector<int>> dp(n, std::vector<int>(n, 0));
    for (int i = 0; i < n; ++i) dp[i][i] = 1;

    for (int len = 2; len <= n; ++len) {
        for (int l = 0; l + len - 1 < n; ++l) {
            int r = l + len - 1;
            if (s[l] == s[r]) {
                dp[l][r] = (len == 2 ? 0 : dp[l + 1][r - 1]) + 2;
            } else {
                dp[l][r] = std::max(dp[l + 1][r], dp[l][r - 1]);
            }
        }
    }
    return dp[0][n - 1];
}
```

## 调用示例

```cpp
std::string s;
std::cin >> s;
int need = min_insertions_to_palindrome(s);   // 例：ab -> 1
int lps = longest_palindromic_subsequence(s); // 例：ab -> 1
// need == (int)s.size() - lps
```

## 与现有版本的差异

- 原题解直接写二维 `vector` 并在 `solve()` 中读入输出；这里抽成纯函数，去掉 I/O。
- 原代码只求最少插入数；这里补充等价的 LPS 版本，二者可互相校验，便于按题目需要选用。
- 手册无区间 DP 小节，属于新增内容。

## 坑点

- 区间必须按长度从小到大枚举；按左端点或右端点外层循环会用到尚未计算的更短区间。
- `len == 2` 且两端相同时，`dp[l+1][r-1]` 是空区间，数组默认 0，不能误加 1。
- 空串返回 0，长度为 1 返回 0（LPS 版本返回 1）。
- O(n^2) 内存：n = 5000 时约 100 MB，n 更大时需要滚动数组或改为只求长度的一维写法。
- 下标用 0 开始，`r = l + len - 1`，不要与 1 开始的区间 DP 写法混用。
