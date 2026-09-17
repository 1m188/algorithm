#
# @lc app=leetcode.cn id=3256 lang=python3
# @lcpr version=30204
#
# [3256] 放三个车的价值之和最大 I
#
# https://leetcode.cn/problems/maximum-value-sum-by-placing-three-rooks-i/description/
#
# algorithms
# Hard (26.32%)
# Likes:    3
# Dislikes: 0
# Total Accepted:    1.9K
# Total Submissions: 7.2K
# Testcase Example:  '[[-3,1,1,1],[-3,1,-3,1],[-3,2,1,1]]'
#
# 给你一个 m x n 的二维整数数组 board ，它表示一个国际象棋棋盘，其中 board[i][j] 表示格子 (i, j) 的 价值 。
#
# 处于 同一行 或者 同一列 车会互相 攻击 。你需要在棋盘上放三个车，确保它们两两之间都 无法互相攻击 。
#
# 请你返回满足上述条件下，三个车所在格子 值 之和 最大 为多少。
#
#
#
# 示例 1：
#
#
# 输入：board = [[-3,1,1,1],[-3,1,-3,1],[-3,2,1,1]]
#
# 输出：4
#
# 解释：
#
#
#
# 我们可以将车分别放在格子 (0, 2) ，(1, 3) 和 (2, 1) 处，价值之和为 1 + 1 + 2 = 4 。
#
#
# 示例 2：
#
#
# 输入：board = [[1,2,3],[4,5,6],[7,8,9]]
#
# 输出：15
#
# 解释：
#
# 我们可以将车分别放在格子 (0, 0) ，(1, 1) 和 (2, 2) 处，价值之和为 1 + 5 + 9 = 15 。
#
#
# 示例 3：
#
#
# 输入：board = [[1,1,1],[1,1,1],[1,1,1]]
#
# 输出：3
#
# 解释：
#
# 我们可以将车分别放在格子 (0, 2) ，(1, 1) 和 (2, 0) 处，价值之和为 1 + 1 + 1 = 3 。
#
#
#
#
# 提示：
#
#
# 3 <= m == board.length <= 100
# 3 <= n == board[i].length <= 100
# -10^9 <= board[i][j] <= 10^9
#
#
#


# @lcpr-template-start
from typing import List


# @lcpr-template-end
# @lc code=start
class Solution:
    def maximumValueSum(self, board: List[List[int]]) -> int:
        """
        放三个车的价值之和最大 I

        思路：
        1. 三个车需要位于不同行、不同列，因此等价于在棋盘上选取三个两两不同行
           且两两不同列的格子，最大化价值之和。
        2. 对于任意一行，最优方案中该行选中的格子必定是该行价值前三大的格子之一。
           证明：若选中了前三大之外的格子，则存在三个更好的同列候选，但仅有另外
           两个车可能占据其中两列，至少余下一列可替换成更大价值，矛盾。
        3. 因此对每行仅需保留价值最大的三个格子（含列号）。
        4. 枚举所有 C(m,3) 种行组合，对每组三行枚举其保留格子的 27 种搭配，
           检查列互异，取最大值即可。

        时间复杂度：O(m·n + m³)，由于 m,n ≤ 100，完全可行
        空间复杂度：O(m)
        """
        m, n = len(board), len(board[0])

        # 对每行保留价值最大的三个格子：(价值, 列号)，按价值降序排列
        top3 = []
        for i in range(m):
            # 收集该行所有格子的 (价值, 列号)
            row_vals = [(board[i][j], j) for j in range(n)]
            # 按价值降序排序，仅保留前三个
            row_vals.sort(key=lambda x: x[0], reverse=True)
            top3.append(row_vals[:3])

        ans = -(10**18)  # 足够小的初始值（最小值可达 -3·10^9）

        # 枚举所有三行组合 (i, j, k)
        for i in range(m):
            for j in range(i + 1, m):
                for k in range(j + 1, m):
                    # 枚举三行各自保留格子（至多 3×3×3 = 27 种）
                    for v1, c1 in top3[i]:
                        for v2, c2 in top3[j]:
                            if c1 == c2:
                                continue
                            for v3, c3 in top3[k]:
                                if c1 == c3 or c2 == c3:
                                    continue
                                total = v1 + v2 + v3
                                if total > ans:
                                    ans = total

        return ans


# @lc code=end


#
# @lcpr case=start
# [[-3,1,1,1],[-3,1,-3,1],[-3,2,1,1]]\n
# @lcpr case=end

# @lcpr case=start
# [[1,2,3],[4,5,6],[7,8,9]]\n
# @lcpr case=end

# @lcpr case=start
# [[1,1,1],[1,1,1],[1,1,1]]\n
# @lcpr case=end

#
