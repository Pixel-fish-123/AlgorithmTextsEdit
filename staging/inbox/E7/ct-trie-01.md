---
id: ct-trie-01
title: 整数序列 Trie（差分序列 + 分隔符编码）
kind: variant
target: '6.2'
tags: [Trie, 差分, 哈希]
source: solutions/nowcoder/nowcoder_pt1_solution.md
source_commit: eb29d10
complexity: O(C·(Σ|a|+Σ|b|))，C 为单个差值的编码长度；空间 O(C·Σ|a|)
status: pending
compile: pass
recommendation: 可替代
batch: E7
base_hash: ""
summary: 把整数序列的相邻差分编码成 12 字符集后建 Trie，统计有多少序列以给定序列的差分为前缀。
---

## 用途

统计“序列前缀”类问题：给定若干序列 `a`，对每个查询序列 `b`，求有多少个 `a` 的相邻差分序列以 `b` 的相邻差分序列为前缀。

适用条件：

- 比较的是相邻两项的差值，而不是元素本身；
- 元素值可以很大或为负，无法直接当字符下标；
- 需要带重数统计（相同的序列分别计数）。

手册 6.2 的 Trie 只处理小写字母字符串。本模板保留同样的 `pass` 计数思想，但先把每个差值用 `to_string` 转成十进制文本，末尾补分隔符 `#`，再把数字、负号、`#` 映射到固定的 12 个字符类。这样任意整数序列都能逐字符插入 Trie，不必离散化，也不会出现编码歧义。

依赖：`<vector>`、`<array>`、`<string>`。

## 代码

```cpp
struct DiffTrie {
    static constexpr int SIGMA = 12;  // '0'..'9'、'-'、'#'
    std::vector<std::array<int, SIGMA>> nxt;
    std::vector<int> pass;  // 经过该节点的序列条数

    DiffTrie() {
        nxt.push_back({});
        pass.push_back(0);
    }

    static int id(char c) {
        if (c >= '0' && c <= '9') return c - '0';
        if (c == '-') return 10;
        return 11;  // 分隔符 '#'
    }

    // 插入序列 a 的相邻差分序列
    void insert(const std::vector<long long>& a) {
        int p = 0;
        ++pass[p];
        for (int i = 0; i + 1 < (int)a.size(); ++i) {
            std::string s = std::to_string(a[i + 1] - a[i]);
            s += '#';
            for (char c : s) {
                int x = id(c);
                if (!nxt[p][x]) {
                    nxt[p][x] = (int)nxt.size();
                    nxt.push_back({});
                    pass.push_back(0);
                }
                p = nxt[p][x];
                ++pass[p];
            }
        }
    }

    // 已插入序列中，有多少条的差分序列以 b 的差分序列为前缀
    int prefixCount(const std::vector<long long>& b) const {
        int p = 0;
        for (int i = 0; i + 1 < (int)b.size(); ++i) {
            std::string s = std::to_string(b[i + 1] - b[i]);
            s += '#';
            for (char c : s) {
                int x = id(c);
                if (!nxt[p][x]) return 0;
                p = nxt[p][x];
            }
        }
        return pass[p];
    }
};
```

## 调用示例

```cpp
DiffTrie trie;
for (const auto& a : A) trie.insert(a);

std::vector<int> ans;
for (const auto& b : B) {
    ans.push_back(trie.prefixCount(b));
}
// ans[i] = A 中有多少个序列与 B[i] 的差分前缀一致
```

## 与现有版本的差异

- 6.2 的 `Trie` 以 `char - 'a'` 为边，节点存 `cnt`（完整串数量）和 `pass`（前缀经过次数）。本模板只保留 `pass`，因为问题只问“有多少序列以给定差分为前缀”。
- 新增“整数差值的字符串化”：`to_string(diff) + '#'`。分隔符保证不同差值序列不会拼接成同一个字符串，例如 `[1, 23]` 与 `[12, 3]` 不会混淆。
- 字符集固定为 12，节点用 `std::array<int, 12>`，转移是数组下标访问，不需要哈希表。
- 不是替换 6.2，而是建议作为 6.2 的一个子模板“序列/差分 Trie”。

## 坑点

- 分隔符 `#` 不能省；只把差值文本首尾相接会产生编码歧义。
- `id` 必须覆盖所有可能字符：数字、负号、`#`。`to_string` 不会产生 `+`，但若自己拼接正数请确认。
- 差值用 `long long` 计算，避免 `int` 溢出；字符集只有 12 个，不代表单个差值只能有 12 个字符，路径长度可以任意增长。
- 长度 1 的序列差分为空，查询会停在根，返回 `pass[0]`，即所有已插入序列的条数；这正好符合“空前缀”的定义。
- 节点数等于所有编码字符数之和加 1；数据量大时先 `reserve`，否则 `vector` 扩容会反复搬移 `array`。
- 多组数据建议直接重建 `DiffTrie`；若手工清空，必须把每个节点的 12 个儿子都置 0，只清 `pass` 会残留旧边。
