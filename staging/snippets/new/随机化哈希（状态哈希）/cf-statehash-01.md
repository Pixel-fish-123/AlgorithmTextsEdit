---
id: cf-statehash-01
title: 随机权值哈希维护排列状态
kind: new
target: new
target_title: 随机化哈希（状态哈希）
tags: [哈希, 随机化, 排序, 组合数学]
source: solutions/codeforces/gym106788B_solution.md
source_commit: eb29d10
complexity: O(k + n log n)
status: pending
compile: pass
recommendation: 可替代
batch: E4
base_hash: ""
summary: 给每个位置随机赋 64 位权值，用 sum w[i]*p[i] 表示排列状态，交换两元素时 O(1) 增量更新。
---

## 用途

需要在大量“排列状态”之间判重，但状态本身太大、无法直接存下来时，可以用随机权值把状态压成一个 64 位整数：

- 排列 `p[1..n]` 的哈希定义为 `H(p) = Σ w[i] * p[i] (mod 2^64)`，其中 `w[i]` 是每个位置独立的随机权值；
- 交换 `p[a]`、`p[b]` 时，只有两项发生变化，`ΔH = (w[a] - w[b]) * (p[b] - p[a])`，可以 O(1) 更新；
- 把每个前缀状态的哈希收集起来排序，连续相同的一段长度为 `c`，就贡献 `C(c,2)` 个相同状态对。

典型应用：统计有多少个区间操作段是“冗余”的（执行与不执行结果相同），即统计前缀状态相同的下标对数；或者判断多次交换后是否回到原状态。

这是 Monte Carlo 做法，哈希冲突会带来错误，但 64 位随机权值在常规规模下碰撞概率极低。`docs/` 暂无随机化哈希小节，建议放在 Part 6 字符串哈希之后，或单独开“随机化”小节。

## 代码

```cpp
#include <algorithm>
#include <cstddef>
#include <utility>
#include <vector>

// splitmix64：快速、可复现的 64 位随机数生成器
struct SplitMix64 {
    unsigned long long state;
    explicit SplitMix64(unsigned long long seed) : state(seed) {}

    unsigned long long next() {
        unsigned long long z = (state += 0x9E3779B97F4A7C15ULL);
        z = (z ^ (z >> 30)) * 0xBF58476D1CE4E5B9ULL;
        z = (z ^ (z >> 27)) * 0x94D049BB133111EBULL;
        return z ^ (z >> 31);
    }
};

// 维护排列 p[1..n] 的随机权值哈希 H = sum w[i] * p[i] (mod 2^64)
struct PermHash {
    int n;
    std::vector<unsigned long long> w;
    unsigned long long h = 0;
    SplitMix64 rng;

    PermHash(int n_, unsigned long long seed)
        : n(n_), w(n_ + 1), rng(seed) {
        for (int i = 1; i <= n; ++i) {
            w[i] = rng.next();
            h += w[i] * (unsigned long long)i;  // 初始为恒等排列
        }
    }

    unsigned long long value() const { return h; }

    // 交换 p[a] 与 p[b]，同时 O(1) 更新哈希
    void swap_pos(int a, int b, std::vector<int>& p) {
        int d = p[b] - p[a];
        h += (w[a] - w[b]) * (unsigned long long)(long long)d;
        std::swap(p[a], p[b]);
    }
};

// 统计 n 个数中相等的无序对个数
long long count_equal_pairs(std::vector<unsigned long long> v) {
    std::sort(v.begin(), v.end());
    long long ans = 0;
    for (std::size_t i = 0; i < v.size();) {
        std::size_t j = i;
        while (j < v.size() && v[j] == v[i]) ++j;
        long long c = (long long)(j - i);
        ans += c * (c - 1) / 2;
        i = j;
    }
    return ans;
}
```

## 调用示例

```cpp
int n = 5;
std::vector<int> p(n + 1);
for (int i = 1; i <= n; ++i) p[i] = i;

PermHash ph(n, 0x123456789ABCDEFULL);  // 比赛中可用 chrono 时间作种子
std::vector<unsigned long long> states;
states.push_back(ph.value());

// 依次执行交换，记录每个前缀状态的哈希
ph.swap_pos(1, 3, p); states.push_back(ph.value());
ph.swap_pos(1, 3, p); states.push_back(ph.value());  // 回到初始状态
ph.swap_pos(2, 4, p); states.push_back(ph.value());

long long same_pairs = count_equal_pairs(states);  // 1
```

## 与现有版本的差异

- `docs/` 目前只有字符串哈希的零散内容，没有“给序列/排列状态做随机权值哈希”的通用写法。
- 与直接存整个排列相比，空间从 O(n) 降到 O(1)/状态，交换更新从 O(n) 降到 O(1)；代价是概率性正确。
- 与普通双模哈希相比，这里利用 `unsigned long long` 自然溢出，省去取模，速度更快。

## 坑点

- 这是随机化算法，不是确定性判等；对拍或构造数据时不要用固定种子，比赛里建议用 `chrono::steady_clock::now().time_since_epoch().count()` 作种子。
- 差分公式是 `(w[a] - w[b]) * (p[b] - p[a])`，不要漏掉负号；无符号减法会自动按模 `2^64` 回绕，结果仍正确。
- 初始哈希必须对应初始排列。若初始不是恒等排列，要按实际 `p[i]` 重新计算 `Σ w[i]*p[i]`。
- `count_equal_pairs` 会复制并排序传入的 vector；如果不想复制，传引用并在调用后排序也可。
- 只适用于“状态由每个位置上的值决定”的排列/序列；若还需要记录位置以外的信息，要扩展哈希定义。
