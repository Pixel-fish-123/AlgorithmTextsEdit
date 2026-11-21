# 批次 E3 摘要

处理文件 18 篇，产出候选 6 个。`compile` 结果：pass 6，fail 0，not-applicable 0；跳过 12 篇。

| ID | 标题 | 类型 | 目标 | 来源 | 编译 | 推荐 |
|---|---|---|---|---|---|---|
| cf-matrix-01 | 矩阵快速幂（vector 版） | new | new: 矩阵快速幂 | codeforces/gym105109D_solution.md | pass | 强烈推荐 |
| cf-comb-01 | 组合数预处理（阶乘 + 阶乘逆元） | new | new: 组合数（阶乘逆元） | codeforces/gym106235A_solution.md | pass | 强烈推荐 |
| cf-bitdp-01 | 状压 DP 统计拓扑序（线性扩展）数量 | new | new: 状压 DP | codeforces/gym106235B_solution.md | pass | 可替代 |
| cf-dijkstra-01 | 最大值 Dijkstra（最大瓶颈路 / 最晚出发时间） | variant | 4.1 | codeforces/gym106728F_solution.md | pass | 可替代 |
| cf-random-01 | 均匀随机整数与三角区域秩映射 | appendix | new: 随机化 | codeforces/gym105122A_solution.md | pass | 仅参考 |
| cf-treexr-01 | 树上异或差分（边覆盖奇偶） | new | new: 树上差分（异或 / 奇偶） | codeforces/gym106353C_solution.md | pass | 仅参考 |

## 跳过

| 文件 | 原因 |
|---|---|
| codeforces/gym105477B_solution.md | 计数 DP 把“历史最大高度”放进状态，属于题目特定建模；滚动数组本身不是可复用板子，未抽出独立接口。 |
| codeforces/gym106356H_solution.md | 按最高有效位分层的 DAG 最长路，依赖“异或后同时大于/小于”的特殊连边条件，不可迁移。 |
| codeforces/gym106565B_solution.md | 整数二分答案与 `docs/` 2.4 已有模板重复，`check` 是题目特定的容量计算，无改进。 |
| codeforces/gym106565D_solution.md | 异或构造强依赖“$A_i \oplus X < A_i$”与海明距离不超过 1 的题目条件。 |
| codeforces/gym106603F_solution.md | 完全背包的有效物品剪枝依赖“输入在 $[1,n]$ 均匀随机”的保证，最坏复杂度不成立，不宜作为通用板子。 |
| codeforces/gym106603H_solution.md | 整数拆分最大乘积只是一个数学公式，代码主体是 `qpow`，单独成板价值低。 |
| codeforces/gym106611H_solution.md | 环形角度区间求交有复用价值，但原码为四段重复逻辑、适用面窄，未达收录标准；需要时可重写后再收。 |
| codeforces/gym106611L_solution.md | 一维扫雷正反双向扫描，题目特定模拟，没有通用接口。 |
| codeforces/gym106646H_solution.md | 堆贪心依赖“T/A 序列 + 截止时间 $2m-1$”的题目转换，直接复用会带入题目特定模型。 |
| codeforces/gym106722D_solution.md | 交互求函数图环，询问策略与题目交互接口绑定。 |
| codeforces/gym106728E_solution.md | 网格重排的模拟与定色，题目特定。 |
| codeforces/gym106732C_solution.md | 按 $x$ 排序的贪心依赖本题的动态评分转移，题目特定。 |

## 备注

- 多篇题解共用同一份默认头文件（`#include` 列表、`#define LL long long`、`MAXL` 等），已忽略，不作为候选。
- `qpow` 在 gym105109D、gym106235A、gym106603H 中重复出现；只作为 `cf-comb-01` 的依赖保留，`cf-matrix-01` 只用矩阵乘法，未单独收快速幂。
- 本批 gym 题以模拟、构造、交互为主，可复用内容集中在数学（矩阵、组合数）、图论（最大值 Dijkstra）和状压 DP；其余题目特定代码已写入上表。
- 所有候选均只写入 `staging/inbox/E3/`，未修改 `docs/`、`sources/`、`assets/` 或题解库。
