---
part: 5
section: '5.2'
title: Eratosthenes 筛法
file: 02-Eratosthenes筛法.md
source: sources/docx/算法手册1.docx
status: converted
---

# 5.2 Eratosthenes 筛法

## 定义 / 核心思想

埃氏筛：从小到大遍历每个数，如果它是素数，就把它的倍数全部标记为合数。

## 适用场景

求 1 到 n 之间的全部素数，n 在 $10^{7}$ 量级以内时简单好用。

## 模板代码

```cpp
void primes(int n){
    memset(v, 0, sizeof(v));
    for(int i = 2; i <= n; i++){
        if(v[i]) continue;
        for(int j = i; j <= n / i; j++) v[i * j] = 1;
    }
}
```

## 复杂度分析

时间复杂度约为 $O(n\ \log\ \log\ n)$。

## 易错点 / 注意事项

> [!WARNING]
> 内层循环可以从 `i * i` 开始，因为小于 `i * i` 的 `i` 的倍数已经被更小的素数筛过了。

> [!WARNING]
> `i * i` 可能溢出，`n` 较大时要开 `long long` 或改写循环条件。

> [!WARNING]
> 同一个合数会被多个素因子重复筛到，这是埃氏筛复杂度高于线性筛的原因。

> [!WARNING]
> 1 既不是素数也不是合数，需要特判。
