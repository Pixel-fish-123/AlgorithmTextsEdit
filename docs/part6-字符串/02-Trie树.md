---
part: 6
section: '6.2'
title: Trie 树
file: 02-Trie树.md
source: sources/docx/算法手册1.docx
status: converted
---

# 6.2 Trie 树

## 定义 / 核心思想

Trie 树，也叫字典树，像字典一样的树，可以插入字符串，查询字符串，查询前缀。核心是把字符串的每个字符映射到树的一条边上，从根走到某个节点就对应一个前缀。

## 适用场景

字符串前缀查询、字符串计数、异或极值（01-Trie）、AC 自动机的基础结构、需要按前缀分组的题目。

## 模板代码

```cpp
//已经封装好的，支持上述操作
struct Trie {
    std::vector<std::array<int, 26>> nxt;
    std::vector<int> cnt;
    std::vector<int> pass;

    Trie() {
        nxt.emplace_back();
        cnt.push_back(0);
        pass.push_back(0);
    }

    void insert(const std::string &s) {
        int p = 0;
        pass[p]++;
        for (char c : s) {
            int id = c - 'a';
            if (!nxt[p][id]) {
                nxt[p][id] = nxt.size();
                nxt.emplace_back();
                cnt.push_back(0);
                pass.push_back(0);
            }
            p = nxt[p][id];
            pass[p]++;
        }
        cnt[p]++;
    }

    int query(const std::string &s) const {
        int p = 0;
        for (char c : s) {
            int id = c - 'a';
            if (!nxt[p][id]) return 0;
            p = nxt[p][id];
        }
        return cnt[p];
    }

    bool exists(const std::string &s) const {
        return query(s) > 0;
    }

    int prefixCount(const std::string &pre) const {
        int p = 0;
        for (char c : pre) {
            int id = c - 'a';
            if (!nxt[p][id]) return 0;
            p = nxt[p][id];
        }
        return pass[p];
    }
}
```

## 复杂度分析

单次插入或查询的时间复杂度为 $O(L)$，其中 $L$ 为字符串长度；与树中已有的字符串数量无关。

## 易错点 / 注意事项

> [!WARNING]
> 每个节点要用一个数组（如 `son[u][26]`）或 `map` 存儿子，节点总数上限是「所有字符串长度之和」，开数组时按这个上限算。

> [!WARNING]
> 插入结束时要标记 `cnt[u]++` 或 `is_end[u] = true`，否则无法区分「存在这个字符串」和「只是某个字符串的前缀」。

> [!WARNING]
> 查询前缀和查询完整字符串是两件事，前者走到最后一个字符即可返回，后者还要检查结束标记。

> [!WARNING]
> 多组数据时要把 `tot` 和所有节点的儿子数组清空，只清 `tot` 会残留上一组数据。
