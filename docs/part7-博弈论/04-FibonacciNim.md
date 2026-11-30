---
part: 7
section: '7.4'
title: Fibonacci Nim（斐波那契博弈）
file: 04-FibonacciNim.md
source: docs/part7-博弈论/博弈论学习路线.md
status: revised
---

# 7.4 Fibonacci Nim（斐波那契博弈）

## 定义 / 核心思想

单堆、正常规则。若上一手取了 $x$ 枚，则下一手的取石上限为 $\min(n,2x)$，其中 $n$ 是剩余石子数。将 $n>0$ 贪心拆为互不相邻的 Fibonacci 数之和（从 $1,2,3,5,\ldots$ 开始），记最小项为 $z(n)$。当前上限 $r<z(n)$ 时必败，否则可以取 $z(n)$ 枚制胜。[Larsson 与 Rubinstein-Salzedo 的定理 2.2](https://arxiv.org/pdf/1410.0332)

## 适用场景

先按题面确定首步上限。首步不能取完时，上限为 $N-1$，正好在 $N$ 为 Fibonacci 数时必败；若首步允许取完，则正数局面可直接取完；若给定首步上限 $R$，比较 $\min(N,R)$ 与 $z(N)$。[练习（P6487）](https://www.luogu.com.cn/problem/P6487)

## 模板代码

整块接在 [1.1 默认代码模板](../part1-基础模板与常用技巧/01-默认代码模板.md)的 `solve()` 前。`min_fib_term(n)` 求正整数分解的最小项；`fibonacci_nim_win(n, r)` 依赖它，`r` 是当前取石上限。

```cpp
// n >= 1；从大到小贪心，最后减掉的数就是最小项
LL min_fib_term(LL n) {
    if (n == 1) return 1;

    vector<LL> fib{1, 2};
    while (true) {
        LL a = fib[fib.size() - 2], b = fib.back();
        if (a > n - b) break;
        fib.push_back(a + b);
    }

    LL ans = 0;
    for (int i = (int)fib.size() - 1; i >= 0; i--) {
        if (n < fib[i]) continue;
        n -= fib[i];
        ans = fib[i];
        if (n == 0) break;
    }
    return ans;
}

bool fibonacci_nim_win(LL n, LL r) {
    if (n <= 0) return false;
    return r >= min_fib_term(n);
}
```

## 复杂度分析

- **时间**：$O(\log(n+1))$，建表后从大到小扫描一次。
- **空间**：$O(\log(n+1))$。

## 易错点 / 注意事项

> [!WARNING]
> $n=0$ 是正常终态，直接判负；`min_fib_term` 的输入须为正。$z(n)$ 只有在当前上限允许时才是合法走法。$10=8+2$，上限为 $1$ 时必败，上限为 $2$ 时可取 $2$ 枚。

> [!WARNING]
> 建表时先用 `a > n - b` 检查，再计算 `a + b`。实现逐步推演时也要避免 `2 * x` 溢出。
