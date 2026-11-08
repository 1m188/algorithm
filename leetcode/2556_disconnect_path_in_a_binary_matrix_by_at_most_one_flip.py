#
# @lc app=leetcode.cn id=2556 lang=python3
# @lcpr version=30204
#
# [2556] 二进制矩阵中翻转最多一次使路径不连通
#
# https://leetcode.cn/problems/disconnect-path-in-a-binary-matrix-by-at-most-one-flip/description/
#
# algorithms
# Medium (32.59%)
# Likes:    40
# Dislikes: 0
# Total Accepted:    4.5K
# Total Submissions: 13.7K
# Testcase Example:  '[[1,1,1],[1,0,0],[1,1,1]]'
#
# 给你一个下标从 0 开始的 m x n 二进制 矩阵 grid 。你可以从一个格子 (row, col) 移动到格子 (row + 1, col) 或者
# (row, col + 1) ，前提是前往的格子值为 1 。如果从 (0, 0) 到 (m - 1, n - 1) 没有任何路径，我们称该矩阵是 不连通
# 的。
#
# 你可以翻转 最多一个 格子的值（也可以不翻转）。你 不能翻转 格子 (0, 0) 和 (m - 1, n - 1) 。
#
# 如果可以使矩阵不连通，请你返回 true ，否则返回 false 。
#
# 注意 ，翻转一个格子的值，可以使它的值从 0 变 1 ，或从 1 变 0 。
#
#
#
# 示例 1：
#
#
#
# 输入：grid = [[1,1,1],[1,0,0],[1,1,1]]
# 输出：true
# 解释：按照上图所示我们翻转蓝色格子里的值，翻转后从 (0, 0) 到 (2, 2) 没有路径。
#
#
# 示例 2：
#
#
#
# 输入：grid = [[1,1,1],[1,0,1],[1,1,1]]
# 输出：false
# 解释：无法翻转至多一个格子，使 (0, 0) 到 (2, 2) 没有路径。
#
#
#
#
# 提示：
#
#
# m == grid.length
# n == grid[i].length
# 1 <= m, n <= 1000
# 1 <= m * n <= 10^5
# grid[0][0] == grid[m - 1][n - 1] == 1
#
#
#


# @lcpr-template-start
from collections import deque
from typing import List


# @lcpr-template-end
# @lc code=start
class Solution:
    def isPossibleToCutPath(self, grid: List[List[int]]) -> bool:
        """
        判断是否可以通过翻转至多一个格子（不能翻转起点和终点）使矩阵不连通。

        核心思路：由于只能向右或向下移动，每条从起点到终点的路径都会恰好经过每条「对角线」
        （i+j 为常数的单元格集合）上的一个格子。因此，如果存在某一对角线 d（排除起点和
        终点所在对角线）上只有一个格子位于任意一条完整路径上，则翻转该格子即可切断所有路径。

        实现步骤：
            1. BFS 从起点 (0,0) 出发，标记所有可达格子。
            2. 若终点不可达，返回 True（已经不通）。
            3. BFS 从终点 (m-1,n-1) 反向出发（只能向上或向左），标记所有能到达终点的格子。
            4. 对每条中间对角线 d（1 <= d <= m+n-3），统计同时满足「从起点可达」和「能到达
               终点」的格子数量。若某条对角线只有一个这样的格子，返回 True。
            5. 否则返回 False。

        时间复杂度：O(m*n)
        空间复杂度：O(m*n)
        """
        m, n = len(grid), len(grid[0])

        # 正向 BFS：从起点出发，只能向右/向下
        forward = set()
        q = deque([(0, 0)])
        forward.add((0, 0))
        while q:
            i, j = q.popleft()
            for ni, nj in ((i + 1, j), (i, j + 1)):
                if ni < m and nj < n and grid[ni][nj] == 1 and (ni, nj) not in forward:
                    forward.add((ni, nj))
                    q.append((ni, nj))

        # 若终点本身不可达，已经是不连通状态
        if (m - 1, n - 1) not in forward:
            return True

        # 反向 BFS：从终点出发，只能向上/向左
        backward = set()
        q = deque([(m - 1, n - 1)])
        backward.add((m - 1, n - 1))
        while q:
            i, j = q.popleft()
            for ni, nj in ((i - 1, j), (i, j - 1)):
                if (
                    ni >= 0
                    and nj >= 0
                    and grid[ni][nj] == 1
                    and (ni, nj) not in backward
                ):
                    backward.add((ni, nj))
                    q.append((ni, nj))

        # 遍历每条中间对角线，统计关键格子数量
        for d in range(1, m + n - 2):
            count = 0
            # i 的范围：[max(0, d-n+1), min(m-1, d)]
            for i in range(max(0, d - n + 1), min(m - 1, d) + 1):
                j = d - i
                if (i, j) in forward and (i, j) in backward:
                    count += 1
                    if count > 1:
                        break
            if count == 1:
                return True

        return False


# @lc code=end


#
# @lcpr case=start
# [[1,1,1],[1,0,0],[1,1,1]]\n
# @lcpr case=end

# @lcpr case=start
# [[1,1,1],[1,0,1],[1,1,1]]\n
# @lcpr case=end

#
