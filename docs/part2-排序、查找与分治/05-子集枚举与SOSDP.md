---
part: 2
section: '2.5'
title: 子集枚举与 SOS DP
file: 05-子集枚举与SOSDP.md
source: sources/docx/算法手册1.docx
status: converted
---

# 2.5 子集枚举与 SOS DP

## 定义 / 核心思想

这一节定位成“优化向小技巧”。暴力枚举所有 (S, T) 子集关系通常是 $O(3^{n})$；而 SOS DP（Sum Over Subsets DP）可以把部分「对子集求和」的问题优化下来，核心思想是把「对子集求和」转换为按位转移，不直接枚举每个子集。

## 适用场景

常用于 DP、容斥计数、子集和、位运算优化相关问题。

## 模板代码

### 朴素枚举子集

```cpp
// 朴素枚举子集
for (int S = 0; S < (1 << n); S++) {
    f[S] = 0;
    for (int T = S; ; T = (T - 1) & S) {
        f[S] += g[T];
        if (T == 0) break;
    }
}
```

### SOS DP 模板

```cpp
const int MAXN = 20;          // n 最大值（集合元素数量）
int n;                        // 集合大小
long long arr[1 << MAXN];     // 原数组 g[S]
long long f[1 << MAXN];       // 子集和 f[S]

void solve() {
    int size = 1 << n;

    for (int S = 0; S < size; S++) cin >> arr[S];

    for (int S = 0; S < size; S++) f[S] = arr[S];

    // SOS DP: f[S] = sum_{T ⊆ S} g[T]
    for (int k = 0; k < n; k++) {
        for (int S = 0; S < size; S++) {
            if ((S >> k) & 1) f[S] += f[S ^ (1 << k)];
        }
    }
}
```

## 复杂度分析

- 朴素子集枚举：总复杂度为 $O(3^{n})$。
- SOS DP：$O(n\  \cdot \ 2^{n})$。

## 易错点 / 注意事项

> [!WARNING]
> SOS DP 的按位转移必须在外层枚举位、内层枚举集合，顺序写反会重复累加。

> [!WARNING]
> 转移方向决定求的是子集和还是超集和，写之前先想清楚要哪一种。
