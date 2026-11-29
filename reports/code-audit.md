# P1 代码块编译检查

- 代码块：76
- 完整程序：19，通过 19，失败 0
- 片段：57，默认模板下可独立通过 43，需要上下文 14

## 完整程序失败

无。

## 片段需要上下文（不一定是错误）

### docs\part2-排序、查找与分治\02-寻找第k小的数.md:53

```text
C:\Users\13368\Desktop\AlgorithmTextsEdit\.tmp\code_audit\02-寻找第k小的数_2.cpp:8:9: error: 'kth_1' was not declared in this scope
    8 | int x = kth_1(a, 2);   // 第 2 小，答案是 2
      |         ^~~~~
C:\Users\13368\Desktop\AlgorithmTextsEdit\.tmp\code_audit\02-寻找第k小的数_2.cpp:9:9: error: 'kth_0' was not declared in this scope
    9 | int y = kth_0(a, 1);   // 下标 1，也就是第 2 小，答案同样是 2
      |         ^~~~~
```

### docs\part2-排序、查找与分治\02-寻找第k小的数.md:62

```text
C:\Users\13368\Desktop\AlgorithmTextsEdit\.tmp\code_audit\02-寻找第k小的数_3.cpp:7:17: error: expected constructor, destructor, or type conversion before '(' token
    7 | std::nth_element(a.begin(), a.begin() + k, a.end());
      |                 ^
C:\Users\13368\Desktop\AlgorithmTextsEdit\.tmp\code_audit\02-寻找第k小的数_3.cpp:8:10: error: expected constructor, destructor, or type conversion before '(' token
    8 | std::sort(a.begin(), a.begin() + k);
      |          ^
```

### docs\part2-排序、查找与分治\02-寻找第k小的数.md:71

```text
C:\Users\13368\Desktop\AlgorithmTextsEdit\.tmp\code_audit\02-寻找第k小的数_4.cpp:6:17: error: expected constructor, destructor, or type conversion before '(' token
    6 | std::nth_element(a.begin(), a.begin() + k, a.end(),
      |                 ^
C:\Users\13368\Desktop\AlgorithmTextsEdit\.tmp\code_audit\02-寻找第k小的数_4.cpp:7:52: error: expected unqualified-id before ')' token
    7 |                  [](int x, int y) { return x > y; });
      |                                                    ^
```

### docs\part2-排序、查找与分治\04-二分答案-分数规划.md:28

```text
C:\Users\13368\Desktop\AlgorithmTextsEdit\.tmp\code_audit\04-二分答案-分数规划_1.cpp:8:16: error: 'n' was not declared in this scope
    8 | int l = 1, r = n, ans = -1;
      |                ^
C:\Users\13368\Desktop\AlgorithmTextsEdit\.tmp\code_audit\04-二分答案-分数规划_1.cpp:9:1: error: expected unqualified-id before 'while'
    9 | while (l <= r) {
      | ^~~~~
```

### docs\part2-排序、查找与分治\04-二分答案-分数规划.md:46

```text
C:\Users\13368\Desktop\AlgorithmTextsEdit\.tmp\code_audit\04-二分答案-分数规划_2.cpp:8:16: error: 'n' was not declared in this scope
    8 | int l = 1, r = n, ans = -1;
      |                ^
C:\Users\13368\Desktop\AlgorithmTextsEdit\.tmp\code_audit\04-二分答案-分数规划_2.cpp:9:1: error: expected unqualified-id before 'while'
    9 | while (l <= r) {
      | ^~~~~
```

### docs\part2-排序、查找与分治\04-二分答案-分数规划.md:64

```text
C:\Users\13368\Desktop\AlgorithmTextsEdit\.tmp\code_audit\04-二分答案-分数规划_3.cpp:9:1: error: expected unqualified-id before 'while'
    9 | while (r - l > EPS) {
      | ^~~~~
C:\Users\13368\Desktop\AlgorithmTextsEdit\.tmp\code_audit\04-二分答案-分数规划_3.cpp:19:1: error: expected unqualified-id before 'for'
   19 | for (int iter = 0; iter < 100; iter++) {
      | ^~~
```

### docs\part2-排序、查找与分治\05-子集枚举与SOSDP.md:48

```text
C:\Users\13368\Desktop\AlgorithmTextsEdit\.tmp\code_audit\05-子集枚举与SOSDP_1.cpp:6:1: error: expected unqualified-id before 'for'
    6 | for (int k = 0; k < n; k++) {
      | ^~~
C:\Users\13368\Desktop\AlgorithmTextsEdit\.tmp\code_audit\05-子集枚举与SOSDP_1.cpp:6:17: error: 'k' does not name a type
    6 | for (int k = 0; k < n; k++) {
      |                 ^
```

### docs\part2-排序、查找与分治\05-子集枚举与SOSDP.md:77

```text
C:\Users\13368\Desktop\AlgorithmTextsEdit\.tmp\code_audit\05-子集枚举与SOSDP_2.cpp:7:1: error: expected unqualified-id before 'for'
    7 | for (int S = 0; S < (1 << n); S++) {
      | ^~~
C:\Users\13368\Desktop\AlgorithmTextsEdit\.tmp\code_audit\05-子集枚举与SOSDP_2.cpp:7:17: error: 'S' does not name a type
    7 | for (int S = 0; S < (1 << n); S++) {
      |                 ^
```

### docs\part2-排序、查找与分治\05-子集枚举与SOSDP.md:126

```text
C:\Users\13368\Desktop\AlgorithmTextsEdit\.tmp\code_audit\05-子集枚举与SOSDP_4.cpp:6:1: error: expected unqualified-id before 'for'
    6 | for (int S = 0; S < size; S++) f[S] = g[S];
      | ^~~
C:\Users\13368\Desktop\AlgorithmTextsEdit\.tmp\code_audit\05-子集枚举与SOSDP_4.cpp:6:17: error: 'S' does not name a type
    6 | for (int S = 0; S < size; S++) f[S] = g[S];
      |                 ^
```

### docs\part4-图论与进阶算法\01-单源最短路径.md:26

```text
C:\Users\13368\Desktop\AlgorithmTextsEdit\.tmp\code_audit\01-单源最短路径_1.cpp:6:30: error: 'MAXL' was not declared in this scope
    6 | vector<std::pair<int, LL>> G[MAXL];
      |                              ^~~~
C:\Users\13368\Desktop\AlgorithmTextsEdit\.tmp\code_audit\01-单源最短路径_1.cpp: In function 'void solve()':
C:\Users\13368\Desktop\AlgorithmTextsEdit\.tmp\code_audit\01-单源最短路径_1.cpp:12:28: error: 'INF_LL' was not declared in this scope
   12 |     vector<LL> dist(N + 1, INF_LL);
```

### docs\part4-图论与进阶算法\01-单源最短路径.md:74

```text
C:\Users\13368\Desktop\AlgorithmTextsEdit\.tmp\code_audit\01-单源最短路径_2.cpp:6:30: error: 'MAXL' was not declared in this scope
    6 | vector<std::pair<int, LL>> G[MAXL];
      |                              ^~~~
C:\Users\13368\Desktop\AlgorithmTextsEdit\.tmp\code_audit\01-单源最短路径_2.cpp: In function 'bool solve()':
C:\Users\13368\Desktop\AlgorithmTextsEdit\.tmp\code_audit\01-单源最短路径_2.cpp:15:28: error: 'INF_LL' was not declared in this scope
   15 |     vector<LL> dist(N + 1, INF_LL);
```

### docs\part4-图论与进阶算法\02-最小生成树.md:24

```text
C:\Users\13368\Desktop\AlgorithmTextsEdit\.tmp\code_audit\02-最小生成树_1.cpp:7:8: error: 'MAXL' was not declared in this scope
    7 | int fa[MAXL];
      |        ^~~~
C:\Users\13368\Desktop\AlgorithmTextsEdit\.tmp\code_audit\02-最小生成树_1.cpp: In function 'int get(int)':
C:\Users\13368\Desktop\AlgorithmTextsEdit\.tmp\code_audit\02-最小生成树_1.cpp:17:14: error: 'fa' was not declared in this scope; did you mean 'fma'?
   17 |     if (x == fa[x]) return x;
```

### docs\part4-图论与进阶算法\02-最小生成树.md:79

```text
C:\Users\13368\Desktop\AlgorithmTextsEdit\.tmp\code_audit\02-最小生成树_2.cpp: In function 'void solve()':
C:\Users\13368\Desktop\AlgorithmTextsEdit\.tmp\code_audit\02-最小生成树_2.cpp:11:58: error: 'INF_INT' was not declared in this scope
   11 |     vector<vector<int>> matrix(N + 1, vector<int>(N + 1, INF_INT));
      |                                                          ^~~~~~~
```

### docs\part6-字符串\01-前缀函数与KMP算法.md:44

```text
C:\Users\13368\Desktop\AlgorithmTextsEdit\.tmp\code_audit\01-前缀函数与KMP算法_2.cpp: In function 'std::vector<int> find_occurrences(std::string, std::string)':
C:\Users\13368\Desktop\AlgorithmTextsEdit\.tmp\code_audit\01-前缀函数与KMP算法_2.cpp:10:23: error: 'prefix_function' was not declared in this scope
   10 |     vector<int> lps = prefix_function(cur);
      |                       ^~~~~~~~~~~~~~~
```
