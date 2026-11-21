---
id: ot-greedy-01
title: 邻项交换排序：拼接最大数比较器
kind: new
target: new
target_title: 贪心
tags: [贪心, 排序]
source: solutions/greedy_tuition/5_solution.md
source_commit: eb29d10
complexity: O(n log n · L)，L 为数字串长度
status: pending
compile: pass
recommendation: 可替代
batch: E8
base_hash: ""
summary: 按 a+b > b+a 排序，把若干数字串拼成数值最大的整数。
---

## 用途

- 给定 `n` 个正整数（以字符串给出），重排后首尾相接，求能组成的最大的整数。
- 核心是邻项交换：对相邻的 `x, y`，只需比较 `xy` 与 `yx`；若 `yx > xy`，则 `y` 应排在 `x` 前面。
- 适合数字很长、超出 `long long` 必须用字符串的场景；也比较适合任意“可拼接且比较满足传递性”的对象。
- 与现有手册的关系：`docs/` 没有贪心小节。建议新增“贪心”章节，本模板作为“邻项交换法”的第一个例子；也可暂放在 Part 2 排序之后。
- 依赖：输入为非负整数字符串；若允许 `0`，需要额外处理前导零。

## 代码

```cpp
// 把若干非负整数字符串拼成最大的数
string largest_concatenation(vector<string> a) {
    sort(a.begin(), a.end(), [](const string& x, const string& y) {
        return x + y > y + x;
    });
    string res;
    for (const string& s : a) res += s;
    if (!res.empty() && res[0] == '0') return "0";
    return res;
}
```

## 调用示例

```cpp
vector<string> a = {"3", "30", "34", "5", "9"};
cout << largest_concatenation(a) << '\n';  // 9534330

vector<string> b = {"0", "0"};
cout << largest_concatenation(b) << '\n';  // 0
```

## 与现有版本的差异

- 手册的排序章节讲的是快排、归并等“如何排序”，没有讲“按什么偏序排序”。本模板补的是邻项交换得到的自定义比较器。
- 与 P1080 国王游戏的 `a_i * b_i` 升序同属邻项交换，但那个比较器依赖“最小化最大前缀比值”的题目结构，且原题答案需要高精度，不宜直接作为通用板子；邻项交换的思想由本条目代表。
- 建议放在新增“贪心”小节的“邻项交换法”下，与后面的“反悔贪心”“区间贪心”并列。

## 坑点

- 比较器必须是严格弱序：写 `x + y > y + x`，不能写 `>=`，否则 `std::sort` 可能越界或死循环。
- 每次比较都要拼接两个字符串，总代价 `O(n log n · L)`；`n` 和 `L` 都很大时可用 `string_view` 或预先比较拼接后的字符，但通常不必。
- 结果全为 `"0"` 时要返回单个 `"0"`；否则会输出前导零。
- 输入用字符串读，避免 `long long` 溢出；若数字带前导零，比较会失真，应在读入后先去掉。
- 不要改成“按字典序降序”：`"9"` 与 `"90"` 的字典序比较和拼接比较结果不同。
