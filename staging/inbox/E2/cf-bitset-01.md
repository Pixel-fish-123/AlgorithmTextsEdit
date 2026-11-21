---
id: cf-bitset-01
title: bitset 0/1 背包与最近可达和
kind: new
target: new
target_title: bitset 优化背包
tags: [位运算, 背包DP, 枚举]
source: solutions/codeforces/gym103577L_solution.md
source_commit: eb29d10
complexity: 加入 O(MAXS / 64)，nextGE O(MAXS)，单次查询 O(1)
status: pending
compile: pass
recommendation: 可替代
batch: E2
base_hash: ""
summary: 用 bitset 的 dp |= dp << v 做 0/1 子集和，并预处理不小于 i 的最小可达和。
---

## 用途

给定一组物品，判断哪些子集和可达；进一步预处理 `nxt[i]` 表示“不小于 `i` 的最小可达和”，用于“每个位置需要至少补到某个值，补的量必须是一个子集和”的贪心/DP。`std::bitset` 的移位是整字并行，`MAXS = 1e6` 时比 `bool` 数组快约 64 倍。现有手册没有背包 DP 小节，建议作为新子模板。

## 代码

```cpp
template <int MAXS>
struct SubsetSum {
    bitset<MAXS + 1> dp;
    int sum = 0;

    void init() {
        dp.reset();
        dp[0] = 1;
        sum = 0;
    }

    // 要求 sum + v <= MAXS
    void add(int v) {
        dp |= (dp << v);
        sum += v;
    }

    // nxt[i] = 不小于 i 的最小可达和；-1 表示不存在
    vector<int> nextGE() const {
        vector<int> nxt(sum + 1, -1);
        int last = -1;
        for (int i = sum; i >= 0; --i) {
            if (dp[i]) last = i;
            nxt[i] = last;
        }
        return nxt;
    }
};
```

## 调用示例

```cpp
SubsetSum<1000000> ss;
ss.init();
for (int x : {3, 5, 7}) ss.add(x);

vector<int> nxt = ss.nextGE();
int need = 6;
int add = (need <= ss.sum ? nxt[need] : -1);  // 7
```

## 与现有版本的差异

- `docs/` 没有背包 DP 小节；Part 2 的 2.5 是子集枚举与 SOS DP，和这里的“子集和可达性”相邻但不同。
- 建议新增 Part 7 动态规划，放在“背包 DP”小节；若暂不新增 Part，也可作为 Part 2 2.5 的附录。
- 与 `cf-bitlcs-01` 都用 bitset，但这里是计数可达性，那里是 LCS 差分 DP，不重复。
- `nextGE` 是这份代码的可复用部分；如果只需要“能否凑出 S”，删掉它即可。

## 坑点

- `MAXS` 必须是编译期常量，且不小于所有物品之和；开小了会越界。
- `add(v)` 前保证 `sum + v <= MAXS`，否则 `nextGE` 访问 `dp[i]` 时越界。
- `nextGE()` 返回长度 `sum + 1`；查询 `need > sum` 时要单独返回 `-1`，不能直接下标访问。
- `dp << v` 在 `v > MAXS` 时结果为 0，不会报错，容易掩盖“总和超限”的错误。
- 只支持 0/1 背包；完全背包不能只做一次 `dp |= dp << v`，需要另写循环或二进制拆分。
- `bitset` 的移位复杂度是 `O(MAXS/64)`，物品多、`MAXS` 大时要估算总时间。
