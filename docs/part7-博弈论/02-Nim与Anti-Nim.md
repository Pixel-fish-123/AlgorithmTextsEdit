---
part: 7
section: '7.2'
title: Nim 与 Anti-Nim
file: 02-Nim与Anti-Nim.md
source: sources/docx/算法手册1.docx
status: revised
---

# 7.2 Nim 与 Anti-Nim

## 定义 / 核心思想

每步只能选一堆，取走任意正数枚。正常 Nim 的异或和 $S=0$ 时必败：任意一步都会改变异或和；若 $S\ne0$，取含 $S$ 最高置位的一堆，把它从 $a$ 减到 $a\oplus S<a$，即可把异或和变为 $0$。

Anti-Nim 中最后取石的人输。至少有一堆大于 $1$ 时仍按 $S\ne0$ 判胜；否则，大小为 $1$ 的堆数为偶数时必胜。恰有一堆大堆时，把它减到 $0$ 或 $1$，留下奇数个单石堆；至少有两堆大堆时按正常 Nim 构造。[Bouton 原文](https://www.jstor.org/stable/1967631)

## 适用场景

多堆石子可独立选择，每次操作只改变一堆。例题：[普通 Nim（P2197）](https://www.luogu.com.cn/problem/P2197)、[小约翰的游戏（P4279）](https://www.luogu.com.cn/problem/P4279)。

## 模板代码

两个判定函数都可单独接到 [1.1 默认代码模板](../part1-基础模板与常用技巧/01-默认代码模板.md)的 `solve()` 前。`a` 存每堆石子数，返回 `true` 表示当前行动者必胜，输出按题面处理。

### 普通 Nim

```cpp
bool nim_win(const vector<LL>& a) {
    LL s = 0;
    for (LL x : a) s ^= x;
    return s != 0;
}
```

### Anti-Nim

```cpp
bool anti_nim_win(const vector<LL>& a) {
    LL s = 0;
    bool has_big = false;

    for (LL x : a) {
        s ^= x;
        if (x > 1) has_big = true;
    }

    if (!has_big) return s == 0;  // 此时 s 是单石堆数的奇偶性
    return s != 0;
}
```

## 复杂度分析

- **时间**：$k$ 堆的判定和寻找必胜操作均为 $O(k)$。
- **空间**：$O(1)$。

## 易错点 / 注意事项

> [!WARNING]
> 堆大小非负，空堆不计作单石堆；全空时普通 Nim 判负，Anti-Nim 按反常终态判胜。

> [!WARNING]
> 构造普通 Nim 的操作时，当前堆大小为 `x`、总异或为 `s`，写成 `(x ^ s) < x`，不要漏括号。

用 `[1,1]`、`[1,1,1]`、`[2,1]`、`[2,2]` 比较两种规则。
