---
part: 7
section: '7.1'
title: 必胜 / 必败态与 Bash
file: 01-必胜必败态与Bash.md
source: docs/part7-博弈论/博弈论学习路线.md
status: revised
---

# 7.1 必胜 / 必败态与 Bash

## 定义 / 核心思想

能走到必败态（P 态）的非终态是必胜态（N 态）；所有后继都是 N 态的非终态是 P 态。先定义终态：正常规则下无路可走者输，反常规则下最后取石者输，因此无路可走者赢。

## 适用场景

Bash 有一堆 $n$ 枚石子，每次取 $1$ 到 $m$ 枚，$m\ge1$。正常规则下 $n\bmod(m+1)=0$ 是必败态；反常规则下，$n>0$ 且 $n\bmod(m+1)=1$ 是必败态。首步走到相应余数后，对手取 $t$ 枚就回取 $m+1-t$ 枚，反常规则下最终把最后一枚留给对手。

## 模板代码

接在 [1.1 默认代码模板](../part1-基础模板与常用技巧/01-默认代码模板.md)的 `solve()` 前。`misere = false` 为正常规则，`true` 为反常规则；`bash_win` 判胜，`bash_winning_take` 返回首步可取的枚数。

```cpp
// n >= 0，m >= 1；返回 0 表示没有可执行的必胜操作
LL bash_winning_take(LL n, LL m, bool misere) {
    if (n == 0) return 0;

    ULL period = ULL(m) + 1;  // m = LLONG_MAX 时也不会溢出
    LL rest = n - (misere ? 1 : 0);
    return LL(ULL(rest) % period);
}

bool bash_win(LL n, LL m, bool misere) {
    if (n == 0) return misere;
    return bash_winning_take(n, m, misere) != 0;
}
```

例如 `bash_win(8, 3, false)` 为 `false`，反常规则下 `bash_winning_take(8, 3, true)` 返回 `3`。

## 复杂度分析

- **时间**：判定和构造均为 $O(1)$。
- **空间**：$O(1)$。

## 易错点 / 注意事项

> [!WARNING]
> 反常规则下空堆是胜态但没有可执行的操作，不能仅凭 `bash_winning_take` 返回 `0` 判输。

> [!WARNING]
> 先把 `m` 转成 `ULL`，再加 `1`；写成 `ULL(m + 1)` 仍会先做有符号加法。合法取法若改为任意集合，应枚举后继，不能沿用余数公式。

可枚举 $n=0\ldots30$，用不同终态初值的胜负 DP 检查两种规则。
