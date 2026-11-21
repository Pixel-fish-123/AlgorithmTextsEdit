---
id: cf-bitlcs-01
title: 位并行 LCS（多字 bitset 优化）
kind: new
target: new
target_title: 位并行 LCS
tags: [位运算, 字符串, 线性DP]
source: solutions/codeforces/gym102307C_solution.md
source_commit: eb29d10
complexity: O(n * ceil(m / 64)) 时间，O(sigma * ceil(m / 64)) 空间
status: pending
compile: pass
recommendation: 强烈推荐
batch: E2
base_hash: ""
summary: 把 LCS 的一行 DP 压成二进制差分向量，用三行位运算做到 O(nm/64)，支持长度超过 64 的串。
---

## 用途

求两个序列的最长公共子序列长度，`n, m` 可以到 `1e5`，只要 `n * m / 64` 在可接受范围内。它把朴素 `O(nm)` DP 的一整行压进 `uint64_t` 数组，利用

```text
X = V | M_c
S = (V << 1) | 1
V' = X & ~(X - S)
```

逐字符更新差分位向量 `V`，最后 `popcount(V)` 就是 LCS 长度。`M_c` 是字符 `c` 在 `B` 中所有出现位置的掩码。适合字符集较小（如 DNA、小写字母）的字符串题。现有手册 6.1 只有 KMP，没有 LCS，建议新增到 Part 6 字符串。

## 代码

```cpp
// 位并行 LCS：A、B 为字符编号序列，编号范围 [0, sigma)
int bitLCS(const vector<int>& A, const vector<int>& B, int sigma) {
    int n = (int)A.size(), m = (int)B.size();
    if (n == 0 || m == 0) return 0;

    const int W = 64;
    int cnt = (m + W - 1) / W;

    vector<vector<uint64_t>> mask(sigma, vector<uint64_t>(cnt, 0));
    for (int i = 0; i < m; ++i) {
        mask[B[i]][i / W] |= 1ULL << (i % W);
    }

    vector<uint64_t> V(cnt, 0), S(cnt, 0);

    for (int c : A) {
        const vector<uint64_t>& M = mask[c];

        uint64_t carry = 1;
        for (int i = 0; i < cnt; ++i) {
            S[i] = (V[i] << 1) | carry;
            carry = V[i] >> 63;
        }

        uint64_t borrow = 0;
        for (int i = 0; i < cnt; ++i) {
            uint64_t X = V[i] | M[i];
            uint64_t Y = X - S[i] - borrow;
            borrow = borrow ? (X <= S[i]) : (X < S[i]);
            V[i] = X & ~Y;
        }
    }

    if (m % W) V[cnt - 1] &= (1ULL << (m % W)) - 1;

    int ans = 0;
    for (uint64_t v : V) ans += __builtin_popcountll(v);
    return ans;
}
```

## 调用示例

```cpp
string a = "ACGTACGT", b = "AGCTACGT";
auto id = [](char c) {
    if (c == 'A') return 0;
    if (c == 'C') return 1;
    if (c == 'G') return 2;
    return 3;
};

vector<int> A, B;
for (char c : a) A.push_back(id(c));
for (char c : b) B.push_back(id(c));
int len = bitLCS(A, B, 4);   // 4 是字符集大小
```

## 与现有版本的差异

- `docs/` 的 6.1 是 KMP（子串匹配），不是 LCS；6.2 是 Trie。手册没有 LCS 小节，也没有位并行 DP。
- 朴素 LCS 是 `O(nm)`；本模板是 `O(nm/64)`，在 `n = m = 1e5` 时约 `1.6e8` 次字运算，4 秒内可过。
- 建议放在 Part 6 字符串，6.1 KMP 之后；也可作为 Part 2 “位运算优化 DP”的子模板。
- 与 `cf-bitset-01` 同属 bitset 优化，但一个优化计数 DP，一个优化 LCS 的差分 DP，不重复。

## 坑点

- `sigma` 必须大于最大字符编号，否则 `mask[B[i]]` 越界；DNA 用 4，小写字母用 26。
- 字符集大时 `mask` 的内存是 `sigma * ceil(m/64)`，必要时先离散化字符集。
- 最后一块必须清掉超出 `m` 的高位，否则 `popcount` 会把无效位算进去。
- 位掩码必须写 `1ULL << (i % 64)`，用 `1` 会在 32 位或移位超过 31 时出错。
- `borrow` 的更新在 `Y` 计算之后；`borrow` 为 1 时用 `X <= S[i]`，为 0 时用 `X < S[i]`，不要写反。
- `__builtin_popcountll` 是 GCC/Clang 内建；MSVC 需换成 `_popcnt64` 或 `std::bitset::count`。
- `A` 的长度只影响时间，`B` 的长度决定块数；两串可以不等长。
