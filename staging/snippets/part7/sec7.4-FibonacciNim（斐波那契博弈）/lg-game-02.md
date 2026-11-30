---
id: lg-game-02
title: Fibonacci Nim 与齐肯多夫表示
kind: addition
target: '7.4'
tags: [博弈论, 数论, 斐波那契]
source: solutions/luogu/P6487_solution.md
source_commit: eb29d10
complexity: O(log_φ n)
status: rejected
compile: pass
recommendation: 仅参考
batch: E6
base_hash: ""
summary: 取数上限为上一次两倍的取石子游戏，用齐肯多夫表示的最小项求先手保证获胜的最少首取。
---

## 用途

一堆 $n$ 颗石子，先手第一手不能取完；此后每人每次至少取 1 颗、至多取上一次取数的 2 倍，取走最后一颗者胜。这是 Fibonacci Nim。

结论：必败态恰为斐波那契数；若 $n$ 不是斐波那契数，先手的最优（也是最少）首取是 $n$ 的齐肯多夫表示中**最小**的那一项。齐肯多夫定理说任意正整数都能唯一拆成若干互不相邻的斐波那契数之和，从大到小贪心减即可得到该表示。

## 代码

```cpp
#include <vector>

// Fibonacci Nim：先手保证获胜的最少首取。
// 返回 0 表示没有可用的首取（n = 0 等边界）。
// 注意：若 n 本身是斐波那契数，先手必败，本函数会返回 n；
// 调用方应先判断 n 是否为斐波那契数，或按题目保证处理。
long long fibNimFirstMove(long long n) {
    std::vector<long long> fib;   // 1, 2, 3, 5, 8, ...
    fib.push_back(1);
    fib.push_back(2);
    while (fib.back() <= n) {
        int s = (int)fib.size();
        fib.push_back(fib[s - 1] + fib[s - 2]);
    }

    long long ans = 0;
    for (int i = (int)fib.size() - 1; i >= 0; --i) {
        if (n >= fib[i]) {
            n -= fib[i];
            ans = fib[i];         // 最后减掉的一项就是最小项
        }
    }
    return ans;
}
```

## 调用示例

```cpp
long long take = fibNimFirstMove(4);    // 4 = 3 + 1，返回 1
long long take2 = fibNimFirstMove(10);  // 10 = 8 + 2，返回 2
```

## 与现有版本的差异

- 抽取时，P6487 作为原 Nim 小节的完整提交；本候选将“预处理斐波那契 + 从大到小贪心”提取成函数。
- 现对应 7.4「Fibonacci Nim（斐波那契博弈）」。正式稿按学习路线放在威佐夫之后，区分首步规则和当前上限。
- 源代码把斐波那契表开在全局、只建一次；这里为了函数自包含，每次调用重建，项数只有约 75，代价可忽略；多组数据可把表提到函数外。
- 原候选的 `fib.back() <= n` 没有检查下一项相加是否溢出；不能据此宣称支持任意 `long long n`。

## 坑点

- 斐波那契表从 `1, 2` 开始（不是 `1, 1`），这样齐肯多夫表示才唯一；用 `1, 1` 会产生重复项。
- 贪心必须从大到小减；每减一项后余数严格小于该项，自动保证选出的项互不相邻。
- 最后减掉的那一项才是最小项；`ans` 在循环中不断被覆盖，不能取第一次减掉的项。
- 若 $n$ 本身是斐波那契数，齐肯多夫表示只有一项，函数返回 $n$；但先手第一手不能取完，所以这是必败态，不能把返回值当成合法首取。调用前应判掉，或确认题目保证 $n$ 不是斐波那契数。
- $n$ 可达 $10^{15}$，斐波那契数会超过 `int`，必须用 `long long`。
- 边界 $n=1$：先手不能取完，必败；本函数返回 1，调用方需按必败处理。

## P3 评审

不合并此片段，保留作 P6487 的来源参考。路线模板把最小项和走法合法性分开，并在生成 Fibonacci 数前检查上界；详见 [Part 7 评审记录](../../../../reports/p3-part7-review.md)。
