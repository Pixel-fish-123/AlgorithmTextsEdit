---
id: ot-trie-01
title: 0-1 Trie 求最大异或对
kind: addition
target: '6.2'
tags: [Trie, 0-1Trie, 位运算, 贪心]
source: solutions/leetcode/leetcode421_solution.md
source_commit: eb29d10
complexity: O(nB)，B 为二进制位数（int 取 31）
status: pending
compile: pass
recommendation: 强烈推荐
batch: E8
base_hash: ""
summary: 把非负整数按二进制插入 0-1 Trie，从高位到低位贪心寻找与 x 异或最大的数。
---

## 用途

- 给定数组，求 `max_{i<=j} (a[i] ^ a[j])`；也支持动态插入后查询“与 `x` 异或最大的已插入数”。
- 按位贪心：从最高位开始，若与当前位相反的分支存在，就走相反分支，这一位贡献 `1`；否则走相同分支。
- 适用非负 `int`（`B = 31`，覆盖 `0..2^31-1`）。若处理 `long long`，把 `B` 改成 63，并把 `res |= (1 << j)` 改成 `1LL << j`。
- 与 6.2 现有模板的关系：现有 Trie 用 `array<int, 26>` 存字符；本模板用 `array<int, 2>` 存二进制位，是 6.2 下的新增子模板。
- 依赖：所有值必须在 `[0, 2^B)` 内；查询前树中至少有一个数。

## 代码

```cpp
struct BinaryTrie {
    int B;                          // 位数，处理 [0, 2^B) 内的非负整数
    vector<array<int, 2>> ch;       // -1 表示空

    explicit BinaryTrie(int bits = 31) : B(bits) {
        ch.push_back({-1, -1});     // 0 号节点为根
    }

    void insert(int x) {
        int p = 0;
        for (int j = B - 1; j >= 0; j--) {
            int b = (x >> j) & 1;
            if (ch[p][b] == -1) {
                ch[p][b] = (int)ch.size();
                ch.push_back({-1, -1});
            }
            p = ch[p][b];
        }
    }

    // 返回与 x 异或的最大值（调用前树必须非空）
    int maxXor(int x) const {
        int p = 0, res = 0;
        for (int j = B - 1; j >= 0; j--) {
            int b = (x >> j) & 1;
            int want = b ^ 1;
            if (ch[p][want] != -1) {
                res |= (1 << j);
                p = ch[p][want];
            } else {
                p = ch[p][b];
            }
        }
        return res;
    }
};
```

## 调用示例

```cpp
vector<int> a = {3, 10, 5, 25, 2, 8};
BinaryTrie t(31);
for (int x : a) t.insert(x);

int ans = 0;
for (int x : a) ans = max(ans, t.maxXor(x));
cout << ans << '\n';  // 28 = 5 ^ 25
```

## 与现有版本的差异

- 6.2 的字符 Trie 每个节点 26 条边；0-1 Trie 每个节点只有两条边，但插入/查询都要走满 `B` 层。
- 原题解用 `vector<vector<int>>` 存儿子，每个节点多一层容器开销；这里改成 `vector<array<int, 2>>`，节点数上限为 `1 + nB`，`n = 2e5`、`B = 31` 时约 620 万节点、50MB。
- 6.2 的“适用场景”已经提到 01-Trie，但没有代码；本模板补上该子节。

## 坑点

- `B = 31` 时最高位是第 30 位，`1 << 30` 安全；不要把 `B` 设成 32，`1 << 31` 是有符号溢出（UB）。
- 只支持非负整数。负数的右移是实现定义行为，且符号位会干扰按位贪心。
- 节点数上限是 `1 + nB`，`vector` 会反复扩容；数据量大时先 `ch.reserve(1 + n * B)`。
- 查询前必须至少插入一个数，否则可能走进 `-1` 空节点。
- 若题目要求 `i < j`，`n == 1` 时没有合法数对，需要按题意特判；允许 `i == j` 时答案至少为 0。
