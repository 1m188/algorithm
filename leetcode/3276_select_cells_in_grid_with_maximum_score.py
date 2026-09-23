#
# @lc app=leetcode.cn id=3276 lang=python3
# @lcpr version=30204
#
# [3276] 选择矩阵中单元格的最大得分
#
# https://leetcode.cn/problems/select-cells-in-grid-with-maximum-score/description/
#
# algorithms
# Hard (27.99%)
# Likes:    20
# Dislikes: 0
# Total Accepted:    3.7K
# Total Submissions: 13.1K
# Testcase Example:  '[[1,2,3],[4,3,2],[1,1,1]]'
#
# 给你一个由正整数构成的二维矩阵 grid。
#
# 你需要从矩阵中选择 一个或多个 单元格，选中的单元格应满足以下条件：
#
#
# 所选单元格中的任意两个单元格都不会处于矩阵的 同一行。
# 所选单元格的值 互不相同。
#
#
# 你的得分为所选单元格值的总和。
#
# 返回你能获得的 最大 得分。
#
#
#
# 示例 1：
#
#
# 输入： grid = [[1,2,3],[4,3,2],[1,1,1]]
#
# 输出： 8
#
# 解释：
#
#
#
# 选择上图中用彩色标记的单元格，对应的值分别为 1、3 和 4 。
#
#
# 示例 2：
#
#
# 输入： grid = [[8,7,6],[8,3,2]]
#
# 输出： 15
#
# 解释：
#
#
#
# 选择上图中用彩色标记的单元格，对应的值分别为 7 和 8 。
#
#
#
#
# 提示：
#
#
# 1 <= grid.length, grid[i].length <= 10
# 1 <= grid[i][j] <= 100
#
#
#


# @lcpr-template-start
from typing import List


# @lcpr-template-end
# @lc code=start
class Solution:
    def maxScore(self, grid: List[List[int]]) -> int:
        """
        动态规划求解：逐值处理，状态为已使用的行集合（位掩码）。
        n <= 10 且值域 1..100，状态空间为 1024 × 101，可行。
        """
        n = len(grid)
        max_val = 100  # 题目给定值域上限

        # 预处理：每个值出现在哪些行中（同一行只记一次）
        rows_of = [[] for _ in range(max_val + 1)]
        for r in range(n):
            seen = [False] * (max_val + 1)  # 行内去重
            for v in grid[r]:
                if not seen[v]:
                    seen[v] = True
                    rows_of[v].append(r)

        size = 1 << n
        # dp[mask]：使用了 mask 这些行时的最大得分
        dp = [-1] * size
        dp[0] = 0

        for v in range(1, max_val + 1):
            if not rows_of[v]:
                continue  # 该值未出现在任何行中
            # 滚动数组：从旧 dp 推导新 dp
            ndp = dp[:]  # 选择不使用当前值 v 的情况
            for mask in range(size):
                if dp[mask] == -1:
                    continue
                for r in rows_of[v]:
                    if (mask >> r) & 1:
                        continue  # 该行已用
                    nmask = mask | (1 << r)
                    cand = dp[mask] + v
                    if cand > ndp[nmask]:
                        ndp[nmask] = cand
            dp = ndp

        return max(dp)


# @lc code=end


#
# @lcpr case=start
# [[1,2,3],[4,3,2],[1,1,1]]\n
# @lcpr case=end

# @lcpr case=start
# [[8,7,6],[8,3,2]]\n
# @lcpr case=end

#
