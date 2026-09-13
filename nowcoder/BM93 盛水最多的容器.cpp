/*
# BM93 盛水最多的容器
- **难度**：中等
- **通过率**：41.21%
- **时间限制**：1秒
- **空间限制**：256M
- **核心知识点**：数组、双指针

## 题目核心要求
给定数组`height`，其中每个元素代表坐标轴上对应点的高度。从中选择两个点，与x轴共同组成容器，计算该容器**最多能容纳的水量**。

## 约束与说明
1.  **容器规则**：不能倾斜容器
2.  **边界情况**：当数组长度`n < 2`时，无法形成容器，返回`0`
3.  **数据范围**：
    - 数组长度：$0 \le height.length \le 10^5$
    - 元素高度：$0 \le height[i] \le 10^4$
4.  **结果保证**：最多容纳的水量不会超过整数范围，即不超过$2^{31}-1$

## 示例
| 输入 | 输出 |
|------|------|
| [1,7,3,2,4,5,8,2,7] | 49 |
| [2,2] | 2 |
| [5,4,3,2,1,5] | 25 |
*/

#include <vector>
using namespace std;

class Solution {
public:
    /**
     * 代码中的类名、方法名、参数名已经指定，请勿修改，直接返回方法规定的值即可
     *
     *
     * @param height int整型vector
     * @return int整型
     */
    int maxArea(vector<int> &height) {
        int n = height.size();
        // 数组长度不足 2 时无法形成容器
        if (n < 2) {
            return 0;
        }

        int left = 0;      // 左指针
        int right = n - 1; // 右指针
        int maxWater = 0;  // 最大容量

        // 双指针从两端向中间收敛，每次移动高度较小的一侧
        while (left < right) {
            int width = right - left;                 // 容器宽度
            int h = min(height[left], height[right]); // 容器高度由较短的板决定
            int area = width * h;                     // 当前容量
            if (area > maxWater) {
                maxWater = area; // 更新最大值
            }

            // 移动较短一侧的指针：保留较高的板，才有可能获得更大容量
            if (height[left] < height[right]) {
                ++left;
            } else {
                --right;
            }
        }

        return maxWater;
    }
};
