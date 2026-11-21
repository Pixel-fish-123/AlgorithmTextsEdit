# 批次 E1 摘要

处理 `codeforces/` 下 18 篇题解，产出 5 个候选。整体以近期 CF 低难度题为主，多数是题目特定的博弈/构造结论，可复用模板集中在笛卡尔树、反悔贪心、质因数分解和两个位运算技巧。

| ID | 标题 | 类型 | 目标 | 来源 | 编译 | 推荐 |
|---|---|---|---|---|---|---|
| cf-cart-01 | 笛卡尔树单调栈建树（最左极值 / 支持重复值） | variant | 3.14 | solutions/codeforces/cf1748E_solution.md | pass | 仅参考 |
| cf-greedy-01 | Moore–Hodgson 反悔贪心（截止时间调度） | new | new: 贪心 | solutions/codeforces/gym101047F_solution.md | pass | 强烈推荐 |
| cf-prime-01 | 试除法求不同质因子 | addition | 5.1 | solutions/codeforces/cf2267C_solution.md | pass | 强烈推荐 |
| cf-bit-01 | 区间按位或的 O(1) 闭式 | new | new: 位运算技巧 | solutions/codeforces/cf2261B_solution.md | pass | 强烈推荐 |
| cf-bit-02 | 不超过 x 的最大 s 子掩码 | new | new: 位运算技巧 | solutions/codeforces/cf2260C_solution.md | pass | 仅参考 |

## 说明

- `cf-cart-01` 与 3.14 现有模板同源，保留原因是补充「大根 / 最左最大值」以及重复值的 tie-break 说明；若只维护一份模板，可以只把 tie-break 段落并入 3.14。
- `cf-bit-01` 与 `cf-bit-02` 是两种不同的位运算操作（区间 OR / 子掩码上界），不构成重复；建议一起放进 Part 1 新增的 1.8「位运算技巧」。
- 编译检查：5 个候选均抽出纯函数写入 `.tmp/E1_check_*.cpp`，`g++ -std=c++17 -fsyntax-only` 全部通过，并额外编译运行了断言/暴力对拍，全部通过（临时文件已删除）。

## 跳过

| 文件 | 原因 |
|---|---|
| codeforces/cf2261A_solution.md | 纯博弈分类讨论（按 1 的个数分 k=1/2/≥3），题目特定，无可复用代码 |
| codeforces/cf2261C_solution.md | 奇偶博弈分类结论，题目特定，仅统计奇偶数，无模板价值 |
| codeforces/cf2261D_solution.md | 输出区间构造方案，依赖题目下界证明，题目特定 |
| codeforces/cf2266A_solution.md | 一行结论 `n - min(a)`，无模板结构 |
| codeforces/cf2266B_solution.md | 三堆博弈闭式，题目特定，无复用价值 |
| codeforces/cf2266C_solution.md | 01 串前缀操作 + 枚举分界点，贪心细节只对该题成立 |
| codeforces/cf2266D_solution.md | 依赖不变量 `a_i - i` 的构造，set 找连续整数过于简单且题目特定 |
| codeforces/cf2267A_solution.md | 回文配对贪心，题目特定，无模板结构 |
| codeforces/cf2267B_solution.md | 众数前缀和构造，证明和实现都依赖题目定义 |
| codeforces/cf2267D_solution.md | 山丘构造的两端放置判定，题目特定 |
| codeforces/gym100947C_solution.md | 倍长数组枚举旋转的 O(n²) 暴力，属于题目做法而非模板 |
| codeforces/gym101047D_solution.md | 反向 Dijkstra 已由 4.1 覆盖；期望方程与排序枚举分界点均为题目特定 |
| codeforces/gym101047M_solution.md | 棋子翻面连锁构造，题目特定 |
