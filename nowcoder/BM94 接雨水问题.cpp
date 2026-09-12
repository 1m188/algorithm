/*
# BM94 接雨水问题
- **核心知识点**：动态规划、双指针、单调栈
- **时间限制**：1秒
- **空间限制**：256M

## 题目核心要求
给定一个所有值均为非负的整数数组`arr`，将其视为柱子高度图，计算按此排列的柱子在下雨之后能承接的雨水总量。**数组以外的区域高度视为0**。

## 约束与要求
1.  **数据范围**：数组长度 $0 \le n \le 2\times10^5$，数组中每个元素值 $0 \le val \le 10^9$，保证返回结果在合理范围内
2.  **算法要求**：必须实现**时间复杂度为O(n)** 的解法

## 示例
| 输入 | 输出 | 说明 |
|------|------|------|
| [3,1,2,5,2,4] | 5 | 该柱子高度图可以承接5个单位的雨水 |
| [4,5,1,3,2] | 2 | 该柱子高度图可以承接2个单位的雨水 |
*/

#include <vector>
using namespace std;

class Solution {
public:
    /**
     * 代码中的类名、方法名、参数名已经指定，请勿修改，直接返回方法规定的值即可
     *
     * max water
     * @param arr int整型vector the array
     * @return long长整型
     */
    long long maxWater(vector<int> &arr) {
        int n = arr.size();
        // 空数组或长度不足 3（无法形成凹槽），直接返回 0
        if (n < 3) {
            return 0;
        }

        int left = 0;        // 左指针
        int right = n - 1;   // 右指针
        int leftMax = 0;     // 左侧已扫描区域的最大高度
        int rightMax = 0;    // 右侧已扫描区域的最大高度
        long long water = 0; // 雨水总量，使用 long long 防止溢出

        // 双指针向中间收缩，两端夹逼计算每一列的接水量
        while (left < right) {
            // 左侧高度较低，左侧的接水量由 leftMax 决定
            if (arr[left] < arr[right]) {
                if (arr[left] >= leftMax) {
                    leftMax = arr[left]; // 更新左侧最大高度（此位置无法接水）
                } else {
                    water += leftMax - arr[left]; // 计算当前位置的接水量
                }
                ++left;
            }
            // 右侧高度较低或相等，右侧的接水量由 rightMax 决定
            else {
                if (arr[right] >= rightMax) {
                    rightMax = arr[right]; // 更新右侧最大高度（此位置无法接水）
                } else {
                    water += rightMax - arr[right]; // 计算当前位置的接水量
                }
                --right;
            }
        }

        return water;
    }
};
