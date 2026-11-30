---
part: 7
section: '7.3'
title: 威佐夫博弈（Wythoff Game）
file: 03-威佐夫博弈（WythoffGame）.md
source: sources/docx/算法手册1.docx
status: revised
---

# 7.3 威佐夫博弈（Wythoff Game）

## 定义 / 核心思想

令 $a\le b$、$k=b-a$、$\varphi=(1+\sqrt5)/2$。必败态恰为 $(\lfloor k\varphi\rfloor,\lfloor k\varphi\rfloor+k)$。Beatty 序列 $\lfloor k\varphi\rfloor$ 与 $\lfloor k\varphi^2\rfloor$（$k\ge1$）互补且覆盖正整数：从一个必败态不能走到另一个必败态，其他局面都能走到必败态。[Larsson 的 Wythoff Nim 论文集](https://publications.lib.chalmers.se/records/fulltext/101771.pdf)

## 适用场景

正常规则，两堆可任选一堆取任意正数枚，也可从两堆取同样多的正数枚。两堆应作为一个局面处理。[例题（P2252）](https://www.luogu.com.cn/problem/P2252)

## 模板代码

接在 [1.1 默认代码模板](../part1-基础模板与常用技巧/01-默认代码模板.md)的 `solve()` 前。`wythoff_win(a, b)` 返回 `true` 表示当前行动者必胜，输入顺序不限。

用 $a\le k\varphi<a+1$ 判定。比较 $2t-k$ 和 $k\sqrt5$ 时，先判断前者是否非正，再平方比较。

```cpp
// 0 <= a, b <= 10^18
bool wythoff_win(LL a, LL b) {
    if (a > b) swap(a, b);

    using I128 = __int128;
    I128 k = b - a;
    I128 rhs = 5 * k * k;

    auto le_k_phi = [&](I128 t) {
        I128 d = 2 * t - k;
        if (d <= 0) return true;
        return d * d <= rhs;
    };

    bool lose = le_k_phi(a) && !le_k_phi(I128(a) + 1);
    return !lose;
}
```

## 复杂度分析

- **时间**：$O(1)$。
- **空间**：$O(1)$。

## 易错点 / 注意事项

> [!WARNING]
> 平方前先用 GNU `__int128`，并单独处理 `d <= 0`。直接用浮点乘黄金分割比并取整，可能在整数边界误判。

$(0,0),(1,2),(3,5),(4,7)$ 都必败，$(2,2)$ 必胜。可用三种合法方向枚举 $0\le a,b\le30$ 对拍。
