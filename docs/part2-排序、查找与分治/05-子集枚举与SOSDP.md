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

这一节处理的是「对每个集合，统计它所有子集的信息」这一类问题。最直接的写法是枚举每个集合 `S`，再枚举 `S` 的所有子集 `T`；但这样总复杂度是 $O(3^n)$。SOS DP（Sum Over Subsets DP）把「枚举子集」换成「按位转移」，把复杂度降到 $O(n2^n)$。

## 常见场景与公式推导

给定长度为 $2^n$ 的数组 `g[S]`，其中 `S` 是一个 $n$ 位二进制掩码，要求

$$
f[S] = \sum_{T \subseteq S} g[T].
$$

也就是说，`f[S]` 是 `S` 的所有子集的权值和。

### 朴素枚举为什么是 $O(3^n)$

对每个 `S`，枚举它的所有子集 `T`。大小为 `k` 的集合有 $\binom{n}{k}$ 个，每个集合有 $2^k$ 个子集，因此总枚举次数为

$$
\sum_{k=0}^{n} \binom{n}{k} 2^k = (1+2)^n = 3^n.
$$

### SOS DP 的按位转移

定义 `dp[S]` 为当前已经处理过的若干位上的子集和。外层依次处理第 `k = 0, 1, ..., n-1` 位：

- 如果 `S` 的第 `k` 位是 `0`，那么 `S` 的子集在这一位也只能是 `0`，`dp[S]` 不变；
- 如果 `S` 的第 `k` 位是 `1`，那么子集 `T` 在这一位可以取 `0` 或 `1`，于是
  $$
  dp[S] \leftarrow dp[S] + dp[S \oplus 2^k].
  $$

把每一位都处理完，`dp[S]` 就正好等于 $\sum_{T\subseteq S} g[T]$。

写成原地转移：

```cpp
for (int k = 0; k < n; k++) {
    for (int S = 0; S < (1 << n); S++) {
        if ((S >> k) & 1) {
            f[S] += f[S ^ (1 << k)];
        }
    }
}
```

复杂度：每一位枚举 $2^n$ 个集合，共 $n$ 位，因此是 $O(n2^n)$。

### 小例子

取 $n=2$，`g[0]=1, g[1]=2, g[2]=3, g[3]=4`：

| `S` | 子集 `T` | `f[S]` |
|---|---|---|
| `00` | `{00}` | 1 |
| `01` | `{00, 01}` | 1 + 2 = 3 |
| `10` | `{00, 10}` | 1 + 3 = 4 |
| `11` | `{00, 01, 10, 11}` | 1 + 2 + 3 + 4 = 10 |

## 模板代码

### 朴素枚举子集

`for (int T = S; ; T = (T - 1) & S)` 会按降序枚举 `S` 的所有非空子集，最后用 `T == 0` 结束。这个写法适合子集数量很少、或者只需要对单个 `S` 枚举子集的情况。

```cpp
// 对每个 S，枚举它的所有子集 T，累加 g[T]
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
const int MAXN = 20;          // n 的最大值；1 << 20 = 1048576
int n;                        // 集合大小
long long g[1 << MAXN];       // 原数组
long long f[1 << MAXN];       // f[S] = sum_{T ⊆ S} g[T]

void solve() {
    cin >> n;                       // 先读入集合大小
    if (n < 0 || n > MAXN) return;  // 防止 1 << n 或数组越界
    int size = 1 << n;

    for (int S = 0; S < size; S++) cin >> g[S];

    for (int S = 0; S < size; S++) f[S] = g[S];

    // SOS DP：f[S] = sum_{T ⊆ S} g[T]
    for (int k = 0; k < n; k++) {
        for (int S = 0; S < size; S++) {
            if ((S >> k) & 1) {
                f[S] += f[S ^ (1 << k)];
            }
        }
    }
}
```

### 超集和

如果要求

$$
f[S] = \sum_{S \subseteq T} g[T],
$$

把转移方向反过来即可：当 `S` 的第 `k` 位是 `0` 时，累加 `S | (1 << k)` 的答案。

```cpp
for (int S = 0; S < size; S++) f[S] = g[S];

for (int k = 0; k < n; k++) {
    for (int S = 0; S < size; S++) {
        if (((S >> k) & 1) == 0) {
            f[S] += f[S | (1 << k)];
        }
    }
}
```

## 复杂度分析

- 朴素子集枚举：$O(3^n)$。
- SOS DP：$O(n2^n)$，空间 $O(2^n)$。
- `MAXN = 20` 时，两个 `long long` 数组约 16 MB；`MAXN` 再大要考虑内存。

## 易错点 / 注意事项

> [!WARNING]
> SOS DP 必须外层枚举位、内层枚举集合。顺序写反会重复累加，得到错误答案。

> [!WARNING]
> 转移方向决定求的是子集和还是超集和：子集和看 `S` 的 1 位，超集和看 `S` 的 0 位。

> [!WARNING]
> `1 << n` 在 `n >= 31` 时会溢出 `int`；本模板数组按 `n <= MAXN = 20` 开，`n > 20` 还会越界。代码里已经用 `if (n > MAXN) return;` 兜底，但更大的 `n` 需要换算法或状态压缩方式。

> [!WARNING]
> 朴素枚举中的 `T = (T - 1) & S` 在 `T == 0` 后会变成 `S`，必须用 `if (T == 0) break;` 终止，不能写成 `while (T)` 之后还继续取子集。
