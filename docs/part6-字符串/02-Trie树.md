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

Trie（字典树）把字符串的每个字符映射到树的一条边上：从根到某个节点的路径恰好对应一个前缀。插入字符串、查完整串、统计前缀都是沿这条路径走一遍。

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
        pass[p]++;   // 根也计数：pass[0] 是已插入的总串数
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
        // 空串时 p 仍为根：cnt[0] +1，query("") 会变 true；题目不允许空串时读入后先跳过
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
};
```

接口：

- `insert(s)`：插入。
- `query(s)`：返回以 `s` 结尾的串数；`exists(s)` 即 `query(s) > 0`。
- `prefixCount(pre)`：返回以 `pre` 为前缀的串数。
- `cnt[p]`：以节点 `p` 结尾的串数；`pass[p]`：经过节点 `p` 的串数。根的 `pass` 就是插入过的总串数。

## 复杂度分析

- **时间**：单次插入或查询 $O(L)$，$L$ 为串长，与已插入的串数无关。
- **空间**：$O(26 \times \text{节点数})$。节点数不超过插入的总字符数 $+ 1$，每个节点一个 `array<int, 26>`（约 104 字节），内存放大是 Trie 最主要的开销。

## 易错点 / 注意事项

> [!WARNING]
> 模板按小写字母 `a..z` 建树，`nxt` 的第二维是 26，映射是 `c - 'a'`。字符集更大（大写、数字、01-Trie 按位）时相应扩大第二维或改用 `map`。

> [!WARNING]
> 节点编号从 1 开始，`nxt[p][id] == 0` 表示「没有这条边」。根节点占编号 0，但它不会被任何 `nxt` 指向，所以 0 能安全地当空边标记用。

> [!WARNING]
> 查完整串用 `cnt`、查前缀用 `pass`，两者别混用（语义见上方接口说明）。

> [!WARNING]
> 插入空串会在根节点增加 `cnt[0]` 和 `pass[0]`；题目不允许空串时读入后先判断。

> [!WARNING]
> 多组数据时直接重新构造一个 `Trie` 对象最省事；复用对象要清空 `nxt`、`cnt`、`pass` 后重新初始化根节点。
