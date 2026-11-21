---
id: cf-threshold-01
title: 二分阈值求前 k 大之和
kind: new
target: new
target_title: 二分阈值（第 k 大 / 前 k 大之和）
tags: [二分, 贪心, 数学]
source: solutions/codeforces/gym106733F_solution.md
source_commit: eb29d10
complexity: O(log V * (T_count + T_sum))，V 为值域
status: pending
compile: pass
recommendation: 强烈推荐
batch: E4
base_hash: ""
summary: 通过二分第 k 大的值，把“取前 k 大之和”转化为 count_ge 与 sum_ge 两次查询。
---

## 用途

当可取值集合很大（甚至无法显式枚举），但能快速回答下面两个问题时，可以用二分求出“最大的 k 个值之和”：

- `count_ge(x)`：有多少个值 `>= x`；
- `sum_ge(x)`：所有 `>= x` 的值之和。

典型场景：若干条边际收益递减的序列，要从中取总共 k 个最大值；或者 k 个有序数组取前 k 大。原题是每天喝咖啡的边际收益，收益函数为凹函数，因此“分配 m 杯”等价于“取所有边际收益中最大的 m 个”。

设 `x` 为最大的满足 `count_ge(x) >= k` 的整数。所有严格大于 `x` 的值一定不足 k 个，把它们全部取走，剩余名额都用 `x` 补足即可。

与 `docs/` 的 2.4 二分答案不同：那里二分的是可行答案，这里二分的是第 k 大的“值”，再用计数与求和还原答案。建议放在 Part 2 的“寻找第 k 小的数”之后，作为其值域版推广。

## 代码

```cpp
#include <algorithm>
#include <string>
#include <vector>

// 返回所有值中最大的 k 个之和。
// count_ge(x): 值 >= x 的个数；sum_ge(x): 值 >= x 的和。
// 要求 0 <= k <= count_ge(lo)，且两个函数都关于 x 单调不增。
// T 用 long long 或 __int128，按答案范围选择。
template <class T, class CountFn, class SumFn>
T top_k_sum(long long k, long long lo, long long hi,
            CountFn count_ge, SumFn sum_ge) {
    if (k <= 0) return T(0);

    // 最大的 x，使 count_ge(x) >= k
    long long l = lo, r = hi, x = lo - 1;
    while (l <= r) {
        long long mid = l + (r - l) / 2;
        if (count_ge(mid) >= k) {
            x = mid;
            l = mid + 1;
        } else {
            r = mid - 1;
        }
    }

    if (x < lo) return (T)sum_ge(lo);  // k 超过总个数时的兜底

    // 严格大于 x 的值全部取走，剩下 k - cnt 个都等于 x
    T big_sum = (x < hi) ? (T)sum_ge(x + 1) : T(0);
    long long big_cnt = (x < hi) ? (long long)count_ge(x + 1) : 0;
    return big_sum + (T)(k - big_cnt) * (T)x;
}

// __int128 输出，答案超过 64 位时使用
std::string to_string_i128(__int128 x) {
    if (x == 0) return "0";
    bool neg = x < 0;
    if (neg) x = -x;
    std::string s;
    while (x > 0) {
        s.push_back(char('0' + (int)(x % 10)));
        x /= 10;
    }
    if (neg) s.push_back('-');
    std::reverse(s.begin(), s.end());
    return s;
}
```

## 调用示例

```cpp
// 已有一个降序数组 a 及其前缀和 pre，演示取前 k 大之和
std::vector<long long> a = {5, 3, 3, 2, 1};
std::vector<long long> pre(a.size() + 1, 0);
for (size_t i = 0; i < a.size(); ++i) pre[i + 1] = pre[i] + a[i];

auto count_ge = [&](long long x) -> long long {
    return std::upper_bound(a.begin(), a.end(), x,
                            std::greater<long long>()) - a.begin();
};
auto sum_ge = [&](long long x) -> __int128 {
    return (__int128)pre[count_ge(x)];
};

__int128 ans = top_k_sum<__int128>(3, 0, 5, count_ge, sum_ge); // 5 + 3 + 3
```

## 与现有版本的差异

- 现有 2.2 只求单个第 k 小，2.4 是二分可行性；本模板解决“前 k 大之和”，并允许 k 很大、值域很大。
- 关键是只依赖 `count_ge` / `sum_ge` 两个黑盒，不需要真正生成全部值。原题中这两个函数由凹函数的求根公式与闭式求和实现，复杂度为 O(1)。

## 坑点

- `k` 必须不超过值的总个数；超过时模板只会退化为“全部之和”，调用前最好判断。
- `x == hi` 时不要调用 `sum_ge(hi + 1)`，代码里已单独处理。
- 求和必须用 `__int128`：`k * x` 和中间前缀和都可能超过 `long long`。
- `count_ge` / `sum_ge` 必须关于阈值单调；如果值域是浮点数，这个写法不适用。
- 二分出的是最大的可行阈值，不是“第 k 大”的位置，最后要用 `k - count_ge(x + 1)` 补足重复值。
