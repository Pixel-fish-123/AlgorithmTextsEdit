---
id: cf-matrix-01
title: 矩阵快速幂（vector 版）
kind: new
target: new
target_title: 矩阵快速幂
tags: [矩阵快速幂, 数论]
source: solutions/codeforces/gym105109D_solution.md
source_commit: eb29d10
complexity: O(n^3 log e)，空间 O(n^2)
status: pending
compile: pass
recommendation: 强烈推荐
batch: E3
base_hash: ""
summary: 方阵乘法与快速幂，支持任意模数，用于常系数线性递推和路径计数。
---

## 用途

给定一个 $n \times n$ 的方阵 $A$ 和指数 $e$，求 $A^e \bmod p$。典型用途：

- $n$ 阶常系数线性递推的第 $k$ 项（伴随矩阵）；
- 图上长度为 $k$ 的路径 / 方案数；
- 矩阵加速的线性 DP。

接口只有两个函数：`matMul(A, B, mod)` 返回 $A B \bmod p$，`matPow(A, e, mod)` 返回 $A^e \bmod p$。矩阵用 `vector<vector<long long>>`，阶数在运行时决定，适合 $n \le 100$ 的场合。

## 代码

```cpp
#include <vector>

using LL = long long;

// 矩阵乘法 C = A * B (mod)
std::vector<std::vector<LL>> matMul(const std::vector<std::vector<LL>>& A,
                                    const std::vector<std::vector<LL>>& B,
                                    LL mod) {
    int n = (int)A.size();
    std::vector<std::vector<LL>> C(n, std::vector<LL>(n, 0));
    for (int i = 0; i < n; i++) {
        for (int k = 0; k < n; k++) {
            if (A[i][k] == 0) continue;
            LL a = A[i][k];
            for (int j = 0; j < n; j++) {
                C[i][j] = (C[i][j] + a * B[k][j]) % mod;
            }
        }
    }
    return C;
}

// 矩阵快速幂 A^e (mod)，A 为 n x n
std::vector<std::vector<LL>> matPow(std::vector<std::vector<LL>> A, LL e, LL mod) {
    int n = (int)A.size();
    std::vector<std::vector<LL>> R(n, std::vector<LL>(n, 0));
    for (int i = 0; i < n; i++) R[i][i] = 1;
    for (; e; e >>= 1) {
        if (e & 1) R = matMul(R, A, mod);
        A = matMul(A, A, mod);
    }
    return R;
}
```

## 调用示例

```cpp
// Fibonacci：f(0)=0, f(1)=1，求 f(k) mod 1e9+7
const LL MOD = 1000000007;
std::vector<std::vector<LL>> A = {{1, 1}, {1, 0}};
auto P = matPow(A, k, MOD);
LL fk = P[0][1];              // 或 P[1][0]

// n 阶递推 a[x] = c1*a[x-1] + ... + cn*a[x-n]
// A[0][j] = c[j+1]；A[j][j-1] = 1（j >= 1）
```

## 与现有版本的差异

- `docs/` 目前没有矩阵快速幂小节；`assets/tags.yml` 中「矩阵快速幂」的目标也是 `new`。
- 建议放在 Part 5「数论与数值计算」末尾，新增「矩阵快速幂」一节。
- 与固定大小二维数组写法相比，`vector` 版按运行时阶数构造，适合 $n$ 由输入决定、且 $n$ 不大的题；乘法采用 `i-k-j` 顺序并跳过零元，常数比朴素 `i-j-k` 小。

## 坑点

- `matMul` 只支持同阶方阵；非方阵需要改循环边界。
- 模数不要求是质数，因为只用乘法；但 `a * B[k][j]` 必须在 `long long` 内。模数接近 $10^9$ 时约 $10^{18}$，安全；模数到 $10^{18}$ 会溢出，需 `__int128`。
- 指数 `e = 0` 返回单位矩阵；`e` 用 `long long`，不要传负指数。
- 若用矩阵幂计算递推指数、再按费马小定理降幂，矩阵元素要对 $p-1$ 取模；最后被取幂的底数不能是 $p$ 的倍数，否则降幂不成立。
- $n$ 较大（如 $n > 200$）时 `vector` 开销明显，改为一位数组或固定大小数组。

