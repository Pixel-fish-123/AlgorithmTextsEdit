---
id: ot-kmp-01
title: 任意整数序列上的 KMP（匹配后显式回退）
kind: addition
target: '6.1'
tags: [KMP, DFS]
source: solutions/leetcode/leetcode572_solution.md
source_commit: eb29d10
complexity: O(n + m)
status: pending
compile: pass
recommendation: 可替代
batch: E8
base_hash: ""
summary: 把 KMP 写成 vector<T> 版本，匹配成功后显式回退，并可用于树的先序哨兵序列做子树匹配。
---

## 用途

- 在任意支持 `==` 的序列（`vector<int>`、`vector<long long>` 等）中查找模式串的全部出现位置，支持重叠匹配。
- 相比 6.1 的 `pattern + '#' + text` 前缀函数写法，这个版本不需要拼接、不复制主串，适合整数序列和树编码。
- 典型应用：对树做“先序 + 空节点哨兵”编码，把“B 是否为 A 的子树”转化为“B 的编码是否为 A 的编码的连续子串”，再用 KMP 在 `O(|A| + |B|)` 内判定。
- 与 6.1 的关系：新增“整数序列版”和“匹配后显式回退”两个细节，不替换现有的字符串模板。
- 依赖：元素类型可比较；树编码的哨兵必须取在节点值域之外。

## 代码

```cpp
template <class T>
vector<int> build_next(const vector<T>& p) {
    int m = (int)p.size();
    vector<int> nxt(m + 1, 0);
    if (m == 0) return nxt;
    nxt[0] = -1;
    nxt[1] = 0;
    int i = 2, j = 0;
    while (i <= m) {
        if (p[i - 1] == p[j]) {
            nxt[i++] = ++j;
        } else if (j > 0) {
            j = nxt[j];
        } else {
            nxt[i++] = 0;
        }
    }
    return nxt;
}

template <class T>
vector<int> kmp_find(const vector<T>& s, const vector<T>& p) {
    int n = (int)s.size(), m = (int)p.size();
    vector<int> pos;
    if (m == 0) return pos;
    vector<int> nxt = build_next(p);
    int i = 0, j = 0;
    while (i < n) {
        if (s[i] == p[j]) {
            i++;
            j++;
        } else if (j == 0) {
            i++;
        } else {
            j = nxt[j];
        }
        if (j == m) {
            pos.push_back(i - m);
            j = nxt[j];             // 必须显式回退，见坑点
        }
    }
    return pos;
}
```

## 调用示例

```cpp
vector<int> text = {1, 2, 1, 2, 1, 2, 3};
vector<int> pat  = {1, 2, 1, 2};
for (int p : kmp_find(text, pat)) cout << p << ' ';  // 0 2

// 树：先序 + 空节点哨兵
struct Node { int val; Node *l, *r; };
const int SENT = INT_MIN;
void encode(Node* u, vector<int>& out) {
    if (!u) { out.push_back(SENT); return; }
    out.push_back(u->val);
    encode(u->l, out);
    encode(u->r, out);
}
// vector<int> A, B; encode(root, A); encode(sub, B);
// bool ok = !kmp_find(A, B).empty();
```

## 与现有版本的差异

- 6.1 用 `pattern + '#' + text` 求前缀函数，写法短，但会拼接出一个长度为 `n + m + 1` 的新串；本模板直接在原序列上匹配，额外空间只有 `next` 数组和结果。
- 关键修正在匹配成功之后：显式写 `j = nxt[j]`。若省略，下一轮循环会访问 `p[m]`；对 `vector` 来说下标等于 `size()` 是越界 UB（对 `string` 恰好能读到 `'\0'`，所以原模板题里不容易暴露）。
- 建议作为 6.1 的“整数序列/树序列 KMP”子模板；树的编码部分也可单独放进“树的序列化”小节。

## 坑点

- `nxt` 的长度是 `m + 1`，`nxt[0] = -1`、`nxt[1] = 0`；`m == 0` 时直接返回空结果。
- 匹配成功后必须 `j = nxt[j]`，不能依赖下一轮失配；否则会访问 `p[m]`，是越界。
- `build_next` 中 `p[i - 1] == p[j]` 的 `j` 始终小于 `m`；`i` 从 2 开始，`nxt[1]` 已初始化。
- 树编码必须把空孩子/空节点也输出为哨兵，否则“只有左儿子”和“只有右儿子”会编码成同一个序列。
- 哨兵要选在节点值域之外（如 `INT_MIN`）；若节点值可能等于哨兵，改用 `long long` 或先离散化。
- 该实现返回所有匹配起点，包含重叠匹配。若题目只要不重叠的匹配，在匹配成功后令 `j = 0` 即可。
