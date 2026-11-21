# 批次 E8 摘要

处理 `_files.txt` 中的 11 篇题解，产出 7 个候选。7 个候选均为可独立编译的模板（`g++ -std=c++17 -fsyntax-only` 全部通过），无 `fail` / `not-applicable`。跳过 4 篇，原因见下表。

| ID | 标题 | 类型 | 目标 | 来源 | 编译 | 推荐 |
|---|---|---|---|---|---|---|
| ot-inv-01 | 线性逆元表与调和数前缀 | new | new（同余与逆元） | solutions/atcoder/agc_028B_solution.md | pass | 强烈推荐 |
| ot-scan-01 | 区间最大重叠（扫描线 + 小根堆） | new | new（扫描线） | solutions/greedy_tuition/1_solution.md | pass | 强烈推荐 |
| ot-huffman-01 | 双队列线性哈夫曼合并 | variant | 3.7 | solutions/greedy_tuition/3_solution.md | pass | 可替代 |
| ot-greedy-01 | 邻项交换排序：拼接最大数比较器 | new | new（贪心） | solutions/greedy_tuition/5_solution.md | pass | 可替代 |
| ot-trie-01 | 0-1 Trie 求最大异或对 | addition | 6.2 | solutions/leetcode/leetcode421_solution.md | pass | 强烈推荐 |
| ot-kmp-01 | 任意整数序列上的 KMP（匹配后显式回退） | addition | 6.1 | solutions/leetcode/leetcode572_solution.md | pass | 可替代 |
| ot-seg-01 | 区间赋值 + 区间最大值线段树 | addition | 3.10 | solutions/leetcode/leetcode699_solution.md | pass | 可替代 |

## 跳过

| 文件 | 原因 |
|---|---|
| greedy_tuition/2_solution.md | 堆版哈夫曼合并；`docs/3.7` 已有 `priority_queue` 建树模板，线性变体已收为 `ot-huffman-01`，避免同一算法重复。 |
| greedy_tuition/4_solution.md | “知识竞赛”按 A、B 差值的绝对值排序 + 前缀最大值的配对贪心，依赖题目对 `min((A_i+A_j)/2, (B_i+B_j)/2)` 的定义，难以脱离原题。 |
| greedy_tuition/6_solution.md | 国王游戏按 `a_i * b_i` 升序；排序准则可复用，但原题答案需要高精度，题解用 `long long` 简化，作为板子会误导；邻项交换思想已由 `ot-greedy-01` 代表。 |
| greedy_tuition/7_solution.md | 学生分组的缺口/盈余配对与可行性判定是题目特定写法，没有通用模板价值。 |

## 说明

- `atcoder/agc_028B`：笛卡尔树只用于推导“收益 = 值 × 高度”，参考代码实际没有建树，故不单独出笛卡尔树候选（3.14 已有）；真正可复用的是线性逆元表与调和数前缀。
- `leetcode/leetcode699`：端点收集 + 二分映射与 1.3 离散化重复，只保留“区间赋值 + 区间最大值”线段树。
- `leetcode/leetcode572`：KMP 主体与 6.1 重复，只保留整数序列版、匹配后显式回退（`j = nxt[j]`）以及树的先序哨兵序列化用法。
- 同一算法未保留超过 2 个变体：哈夫曼只保留线性双队列版；邻项交换只保留拼接最大数比较器；Trie、KMP、线段树各 1 个。
