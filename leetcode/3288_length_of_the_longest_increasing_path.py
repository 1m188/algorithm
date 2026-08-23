#
# @lc app=leetcode.cn id=3288 lang=python3
# @lcpr version=30204
#
# [3288] 最长上升路径的长度
#
# https://leetcode.cn/problems/length-of-the-longest-increasing-path/description/
#
# algorithms
# Hard (25.14%)
# Likes:    12
# Dislikes: 0
# Total Accepted:    2.1K
# Total Submissions: 8.2K
# Testcase Example:  '[[3,1],[2,2],[4,1],[0,0],[5,3]]\n1'
#
# 给你一个长度为 n 的二维整数数组 coordinates 和一个整数 k ，其中 0 <= k < n 。
#
# coordinates[i] = [xi, yi] 表示二维平面里一个点 (xi, yi) 。
#
# 如果一个点序列 (x1, y1), (x2, y2), (x3, y3), ..., (xm, ym) 满足以下条件，那么我们称它是一个长度为 m 的
# 上升序列 ：
#
#
# 对于所有满足 1 <= i < m 的 i 都有 xi < xi + 1 且 yi < yi + 1 。
# 对于所有 1 <= i <= m 的 i 对应的点 (xi, yi) 都在给定的坐标数组里。
#
#
# 请你返回包含坐标 coordinates[k] 的 最长上升路径 的长度。
#
#
#
# 示例 1：
#
#
# 输入：coordinates = [[3,1],[2,2],[4,1],[0,0],[5,3]], k = 1
#
# 输出：3
#
# 解释：
#
# (0, 0) ，(2, 2) ，(5, 3) 是包含坐标 (2, 2) 的最长上升路径。
#
#
# 示例 2：
#
#
# 输入：coordinates = [[2,1],[7,0],[5,6]], k = 2
#
# 输出：2
#
# 解释：
#
# (2, 1) ，(5, 6) 是包含坐标 (5, 6) 的最长上升路径。
#
#
#
#
# 提示：
#
#
# 1 <= n == coordinates.length <= 10^5
# coordinates[i].length == 2
# 0 <= coordinates[i][0], coordinates[i][1] <= 10^9
# coordinates 中的元素 互不相同 。
# 0 <= k <= n - 1
#
#
#


# @lcpr-template-start
from typing import List


# @lcpr-template-end
# @lc code=start
class Solution:
    def maxPathLength(self, coordinates: List[List[int]], k: int) -> int:
        from bisect import bisect_left

        xk, yk = coordinates[k]

        # 收集可放在 coordinates[k] 前面的点：x 和 y 都严格小于 k 点
        left = [(x, y) for x, y in coordinates if x < xk and y < yk]
        # 收集可放在 coordinates[k] 后面的点：x 和 y 都严格大于 k 点
        right = [(x, y) for x, y in coordinates if x > xk and y > yk]

        def lis_len(points):
            """二维 LIS：按 x 升序、y 降序排序后，对 y 序列求 LIS"""
            points.sort(key=lambda p: (p[0], -p[1]))
            tails = []
            for _, y in points:
                idx = bisect_left(tails, y)
                if idx == len(tails):
                    tails.append(y)
                else:
                    tails[idx] = y
            return len(tails)

        return lis_len(left) + 1 + lis_len(right)


# @lc code=end


#
# @lcpr case=start
# [[3,1],[2,2],[4,1],[0,0],[5,3]]\n1\n
# @lcpr case=end

# @lcpr case=start
# [[2,1],[7,0],[5,6]]\n2\n
# @lcpr case=end

#
