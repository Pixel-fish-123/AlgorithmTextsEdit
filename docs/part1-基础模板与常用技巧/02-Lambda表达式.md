---
part: 1
section: '1.2'
title: Lambda 表达式
file: 02-Lambda表达式.md
source: sources/docx/算法手册1.docx
status: converted
---

# 1.2 Lambda 表达式

## 定义 / 核心思想

Lambda 表达式会在 C++ 中生成一个可调用的闭包对象，即匿名函数对象。下面是个简单的 Lambda 表达式例子：

```cpp
void demo() {
    auto add = [](int a, int b) {
        return a + b;
    };
    cout << add(2, 3); // 5
}
```

这里的 `[](int a, int b) { return a + b; }`，就是一个简单的 Lambda 表达式，被描述为在使用位置就地定义并传递的一种匿名函数对象。

## 适用场景

- 用于就地定义行为：有些逻辑如果只在局部使用，可以把 Lambda 表达式作为一个行为，直接放在需要它的地方。
- 非常灵活的调用：在 STL 算法中可以作为一个“可调用对象”传入各种函数中。
- 递归 Lambda：需要在 Lambda 内部调用自身时，用 `auto self` 把自身作为参数传入，是树上 DFS 的常用写法。
- 捕获外部状态：需要修改外层变量时用引用捕获 `[&]`。

```cpp
void demo_sort() {
    vector<int> a = {3, -1, 4, -2};
    sort(a.begin(), a.end(), [](int x, int y) {
        return abs(x) < abs(y);
    });
}
```

## 模板代码

### 递归 Lambda（以 dfs 判定二分图为例）

```cpp
vector<vector<int>> Gmap;   // 1-index 邻接表
vector<int> vis;            // 0=未访问，1/2=两种颜色
int flag;

// 判定整张图是否二分图；图可以不连通
bool is_bipartite(int n) {
    vis.assign(n + 1, 0);
    flag = 0;

    auto dfs = [&](auto self, int u, int color) -> void {
        vis[u] = color;
        for (int v : Gmap[u]) {
            if (vis[v] == 0) {
                self(self, v, 3 - color);
            }
            else if (vis[v] == color) {
                flag = 1;
                return;
            }
        }
    };

    for (int i = 1; i <= n; i++) {
        if (!vis[i]) dfs(dfs, i, 1);
    }
    return flag == 0;
}
```

使用前把 `Gmap` 建成 1-index 邻接表；`is_bipartite(n)` 会重新初始化 `vis`，因此多测可以直接复用。

### 捕获列表写法速查

```text
[x]      // 按值捕获 x
[&x]     // 按引用捕获 x
[=]      // 按值捕获用到的外部变量
[&]      // 按引用捕获用到的外部变量
[=, &x]  // 默认按值，但 x 按引用
[&, x]   // 默认按引用，但 x 按值
```

## 复杂度分析

Lambda 表达式本身不引入额外的时间复杂度，构造闭包对象是 $O(1)$ 的（捕获的变量越多，闭包对象越大，但仍然在栈上分配）。

`is_bipartite` 的时间复杂度是 $O(n + m)$；但递归 Lambda 的递归深度等于 DFS 深度。链状图/深树在 $n$ 约 $10^5$ 时会爆栈，实测 100000 个点的链会栈溢出。大数据请改成显式栈的迭代 DFS，或把规模控制在 $10^4$ 左右。

## 易错点 / 注意事项

> [!WARNING]
> 递归 Lambda 必须把自身作为第一个参数传入（`auto self`），否则无法在函数体内调用自己。

> [!WARNING]
> 默认按值捕获 `[=]` 无法修改外部变量，需要修改时必须用 `[&]` 或 `[&, x]` 这类引用捕获。

> [!WARNING]
> 引用捕获的变量如果在 Lambda 执行前就离开了作用域，会产生悬垂引用。

> [!WARNING]
> 递归 Lambda 的递归深度等于 DFS 深度。链状图/深树在 $n$ 约 $10^5$ 时会爆栈；不要把它当成不会溢出的“普通函数”。大数据请改成显式栈迭代，或控制递归规模。

> [!WARNING]
> 返回类型可以省略由编译器推导；但分支返回类型不一致时会推导失败，此时必须显式写出 `-> return_type`。

## 语法分析

Lambda 表达式的语法结构如下：

```text
[capture](params) -> return_type {
    body
}
```

其中 `capture` 表示捕获列表，`(params)` 跟普通函数的参数列表一样，这里不重复；`-> return_type {}` 用于指定返回类型，即函数返回什么类型的值。
