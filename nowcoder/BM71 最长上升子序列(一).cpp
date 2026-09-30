/*
# BM71 最长上升子序列(一)
- 核心知识点：动态规划
- 时间限制：1秒
- 空间限制：256M

## 题目核心要求
给定一个长度为 n 的数组 `arr`，计算该数组的**最长严格上升子序列**的长度。

## 相关定义
1.  **子序列**：对原数组删除若干元素（也可以不删除）后，保持元素原有相对顺序形成的新数组。
2.  **严格上升**：序列中不存在两个下标 `i < j` 满足 `arr_i ≥ arr_j`。

## 数据范围与复杂度要求
- **数据范围**：$0 \le n \le 1000$
- **要求**：时间复杂度 $O(n^2)$，空间复杂度 $O(n)$

## 示例
| 输入 | 输出 | 说明 |
|------|------|------|
| [6,3,1,5,2,3,7] | 4 | 最长上升子序列为 [1,2,3,7]，长度为4 |
*/

#include <vector>
using namespace std;

class Solution {
public:
    /**
     * 代码中的类名、方法名、参数名已经指定，请勿修改，直接返回方法规定的值即可
     *
     * 给定数组的最长严格上升子序列的长度。
     * @param arr int整型vector 给定的数组
     * @return int整型
     */
    int LIS(vector<int> &arr) {
        int n = (int)arr.size();
        if (n == 0) return 0;

        // dp[i] 表示以 arr[i] 结尾的最长严格上升子序列长度
        vector<int> dp(n, 1);
        int ans = 1;

        for (int i = 1; i < n; i++) {
            // 遍历 i 之前的所有元素，寻找可以接在后面的更小元素
            for (int j = 0; j < i; j++) {
                if (arr[j] < arr[i]) {
                    // 将 arr[i] 接在以 arr[j] 结尾的上升子序列之后
                    dp[i] = max(dp[i], dp[j] + 1);
                }
            }
            if (dp[i] > ans) ans = dp[i];
        }

        return ans;
    }
};
