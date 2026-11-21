# 批次 E5 摘要

处理 17 篇题解，产出 6 个候选；`compile`：pass 6、fail 0、not-applicable 0；跳过 11 篇。

| ID | 标题 | 类型 | 目标 | 来源 | 编译 | 推荐 |
|---|---|---|---|---|---|---|
| lg-cdq-01 | CDQ 分治 + 树状数组（动态逆序对 / 三维偏序） | new | new（CDQ 分治） | solutions/luogu/P3157_solution.md | pass | 强烈推荐 |
| lg-dsu-01 | 扩展域并查集（敌人并查集 / 二染色约束） | new | new（并查集） | solutions/luogu/P1525_solution.md | pass | 强烈推荐 |
| lg-intervaldp-01 | 区间 DP：最少插入次数构造回文串 | new | new（区间 DP） | solutions/luogu/P1435_solution.md | pass | 强烈推荐 |
| lg-kadane-01 | 最大子段和（Kadane 线性扫描） | new | new（最大子段和） | solutions/luogu/P1115_solution.md | pass | 仅参考 |
| lg-lca-01 | 最近公共祖先（Tarjan 离线 + 并查集） | variant | 3.12 | solutions/luogu/P3379(tarjan)_solution.md | pass | 可替代 |
| lg-treecenter-01 | 树的重心（含到所有点的距离和） | new | new（树的重心） | solutions/luogu/P1395_solution.md | pass | 强烈推荐 |

## 说明

- 编译检查统一使用 `g++ -std=c++17 -fsyntax-only`；另对 CDQ、Tarjan LCA、树的重心、区间 DP、Kadane 做了随机小数据对拍（分别对暴力动态逆序对、朴素爬链 LCA、删点求最大连通块、枚举子序列求 LPS、枚举子段），均通过。
- 同一算法去重：Nim、威佐夫博弈、KMP、倍增 LCA、树链剖分、SPFA 负环六篇与 `docs/` 现有模板逐行相同，未重复收录。
- `P1525` 的“二分答案 + 二分图染色”写法未单独收录：源题解已明确指出该实现未覆盖答案为 0 的边界（整图本身可二分时会误输出最小边权），扩展域并查集写法更稳，故只保留后者。
- `P1377` 的单调栈建树与 `3.14` 笛卡尔树模板重复；其中 `val[key] = time` 的对调属于本题 BST 建模，不抽为通用板子。

## 跳过

| 文件 | 原因 |
|---|---|
| luogu/P1126_solution.md | 障碍格四角化的处理、五种指令与每格转向计数都绑定机器人题意；BFS 状态搜索外壳不足以独立成板。 |
| luogu/P11768_solution.md | 每次跳跃单轴 ±l、每轴两个候选点与跳跃预算分配只对该模型成立，属题目特定贪心/枚举。 |
| luogu/P11769_solution.md | 按“练习层数”拆成后缀、配合后缀最小值与后缀和求收益，依赖题目单调不降约束，属题目特定建模。 |
| luogu/P1377_solution.md | 与 `3.14` 笛卡尔树单调栈建树模板重复；`val[x] = i` 是本题“键值—插入时间”对调的建模，不是通用写法。 |
| luogu/P17333_solution.md | 二分上界 `f(m)` 的推导与从后往前的逆序贪心分配均为本题构造专属。 |
| luogu/P2197_solution.md | 与 `5.5` Nim 博弈模板完全一致，无改进。 |
| luogu/P2252_solution.md | 与 `5.6` 威佐夫博弈模板完全一致，整数平方判定已收录在正文。 |
| luogu/P3375_solution.md | 与 `6.1` KMP 的前缀函数/匹配模板重复；“匹配成功后显式回退”已由该节 P4824 代码体现。 |
| luogu/P3379_solution.md | 与 `3.12` 倍增 LCA 模板逐行相同。 |
| luogu/P3384_solution.md | 与 `3.13` 树链剖分模板逐行相同。 |
| luogu/P3385_solution.md | 与 `4.5` SPFA 负环模板逐行相同。 |
