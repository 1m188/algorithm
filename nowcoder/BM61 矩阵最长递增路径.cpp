/*
# BM61 矩阵最长递增路径
- **难度**：中等
- **通过率**：32.60%
- **时间限制**：3秒
- **空间限制**：256M

## 题目核心要求
给定一个 n 行 m 列的非负整数矩阵，在矩阵中查找元素严格递增的最长路径，输出该路径的长度。

## 路径规则
1.  仅可向**上、下、左、右**四个方向移动，禁止对角线移动，不可越出矩阵边界。
2.  不可重复经过同一单元格，每个格子最多只能走一次。

## 数据范围与复杂度要求
- **数据范围**：$1 \le n,m \le 1000$，矩阵元素满足 $0 \le matrix[i][j] \le 1000$
- **进阶要求**：空间复杂度 $O(nm)$，时间复杂度 $O(nm)$

## 示例
| 输入 | 输出 | 说明 |
|------|------|------|
| [[1,2,3],[4,5,6],[7,8,9]] | 5 | 例如路径 1->2->3->6->9，最长递增路径长度为5 |
| [[1,2],[4,3]] | 4 | 路径 1->2->3->4，长度为4 |
*/

#include <vector>
using namespace std;

class Solution {
public:
    /**
     * 代码中的类名、方法名、参数名已经指定，请勿修改，直接返回方法规定的值即可
     *
     * 递增路径的最大长度
     * @param matrix int整型vector<vector<>> 描述矩阵的每个数
     * @return int整型
     */
    int solve(vector<vector<int>> &matrix) {
        int n = (int)matrix.size();
        int m = (int)matrix[0].size();

        // dp[i][j] 记录从 (i,j) 出发的最长递增路径长度，0 表示尚未计算
        vector<vector<int>> dp(n, vector<int>(m, 0));
        int ans = 0;

        // 四个移动方向：右、左、下、上
        const int dirs[4][2] = {{0, 1}, {0, -1}, {1, 0}, {-1, 0}};

        // 记忆化 DFS：返回从 (i,j) 出发的最长递增路径长度
        auto dfs = [&](auto &&self, int i, int j) -> int {
            if (dp[i][j] != 0) return dp[i][j];

            int cur = 1; // 至少包含当前格子
            for (auto &d : dirs) {
                int ni = i + d[0], nj = j + d[1];
                // 邻格在矩阵范围内且值严格大于当前格
                if (ni >= 0 && ni < n && nj >= 0 && nj < m && matrix[ni][nj] > matrix[i][j]) {
                    cur = max(cur, 1 + self(self, ni, nj));
                }
            }

            dp[i][j] = cur;
            if (cur > ans) ans = cur;
            return cur;
        };

        // 遍历每个格子作为起点，计算最长递增路径
        for (int i = 0; i < n; i++) {
            for (int j = 0; j < m; j++) {
                dfs(dfs, i, j);
            }
        }

        return ans;
    }
};
