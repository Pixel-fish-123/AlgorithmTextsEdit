---
part: 1
section: '1.6'
title: 双指针求静态数组 mex
file: 06-双指针求静态数组mex.md
source: sources/docx/算法手册1.docx
status: converted
---

# 1.6 双指针求静态数组 mex

## 定义 / 核心思想

mex 指的是最小的未出现非负整数。这里通过原地交换，把值尽量放到对应位置上，从而在线性时间内求出 mex。

## 适用场景

适用于静态数组、允许改动原数组、且希望在线性时间求 mex 的情况。

## 模板代码

### mex 从 1 开始（适用 0-index 数组）

```cpp
// Ps: 下标从 0 开始，或者调整算法匹配 1-index

int mex(vector<int>& arr) {
    int n = arr.size();
    int l = 0, r = n; // 左右指针

    while (l != r) {
        if (arr[l] == l + 1) {
            l++; // 当前元素已经在正确位置，跳过
        }
        else if (arr[l] <= l) {
            std::swap(arr[l], arr[--r]); // 元素过小，放到右边空位
        }
        else if (arr[l] > r) {
            std::swap(arr[l], arr[--r]); // 元素过大，放到右边空位
        }
        else if (arr[arr[l] - 1] == arr[l]) {
            std::swap(arr[l], arr[--r]); // 重复元素，放到右边空位
        }
        else {
            std::swap(arr[l], arr[arr[l] - 1]); // 放到正确位置
        }
    }
    return l + 1; // MEX
}
```

### mex 从 0 开始（适用 0-index 数组）

```cpp
// MEX 从 0 开始：值 x 应放在位置 x，返回 l
int mex(vector<int>& arr) {
    int n = arr.size();
    int l = 0, r = n;

    while (l != r) {
        if (arr[l] == l) {
            l++; // 已在正确位置
        }
        else if (arr[l] < l) {
            std::swap(arr[l], arr[--r]); // 值过小，丢弃到右侧
        }
        else if (arr[l] >= r) {
            std::swap(arr[l], arr[--r]); // 值过大，丢弃到右侧
        }
        else if (arr[arr[l]] == arr[l]) {
            std::swap(arr[l], arr[--r]); // 重复元素，丢弃到右侧
        }
        else {
            std::swap(arr[l], arr[arr[l]]); // 放到正确位置 arr[l]
        }
    }
    return l; // 0-indexed MEX
}
```

## 复杂度分析

时间复杂度 $O(n)$，额外空间复杂度 $O(1)$。

## 易错点 / 注意事项

> [!WARNING]
> 两个版本的判定条件不同 —— mex 从 1 开始时正确的落位是 `arr[l] == l + 1`，从 0 开始时是 `arr[l] == l`，不要混用。

> [!WARNING]
> 该写法会破坏原数组，如果需要保留原数组要先复制一份。

> [!WARNING]
> 数组中存在负数时，负数会被归到「过小」分支丢弃到右侧，逻辑仍然成立。
