#
# @lc app=leetcode.cn id=LCP 37 lang=python3
# @lcpr version=30204
#
# [LCP 37] 最小矩形面积
#
# https://leetcode.cn/problems/zui-xiao-ju-xing-mian-ji/description/
#
# algorithms
# Hard (24.97%)
# Likes:    27
# Dislikes: 0
# Total Accepted:    2.2K
# Total Submissions: 9K
# Testcase Example:  '[[2,3],[3,0],[4,1]]'
#
# 二维平面上有 $N$ 条直线，形式为 `y = kx + b`，其中 `k`、`b`为整数 且 `k > 0`。所有直线以 `[k,b]`
# 的形式存于二维数组 `lines` 中，不存在重合的两条直线。两两直线之间可能存在一个交点，最多会有 $C_N^2$
# 个交点。我们用一个平行于坐标轴的矩形覆盖所有的交点，请问这个矩形最小面积是多少。若直线之间无交点、仅有一个交点或所有交点均在同一条平行坐标轴的直线上，则返回0。
#
# 注意：返回结果是浮点数，与标准答案 **绝对误差或相对误差** 在 10^-4 以内的结果都被视为正确结果
#
#
# **示例 1：**
# > 输入：`lines = [[2,3],[3,0],[4,1]]`
# >
# > 输出：`48.00000`
# >
# > 解释：三条直线的三个交点为 (3, 9) (1, 5) 和 (-1, -3)。最小覆盖矩形左下角为 (-1, -3) 右上角为 (3,9)，面积为
# 48
#
#
# **示例 2：**
# > 输入：`lines = [[1,1],[2,3]]`
# >
# > 输出：`0.00000`
# >
# > 解释：仅有一个交点 (-2，-1）
#
#
# **限制：**
# + `1 <= lines.length <= 10^5 且 lines[i].length == 2`
# + `1 <= lines[0] <= 10000`
# + `-10000 <= lines[1] <= 10000`
# + `与标准答案绝对误差或相对误差在 10^-4 以内的结果都被视为正确结果`
#


# @lcpr-template-start
from typing import List


# @lcpr-template-end
# @lc code=start
class Solution:
    def minRecSize(self, lines: List[List[int]]) -> float:
        # 1. 按 k 分组，每组只保留 b 的最小值和最大值
        #    对于相同的 k（平行线），只有 b 极值可能产生边界交点
        groups: dict[int, list[int]] = {}
        for k, b in lines:
            if k not in groups:
                groups[k] = [b, b]  # [min_b, max_b]
            else:
                if b < groups[k][0]:
                    groups[k][0] = b
                if b > groups[k][1]:
                    groups[k][1] = b

        # 2. 提取所有不同的 k 并排序
        sorted_k = sorted(groups.keys())
        m = len(sorted_k)
        if m < 2:
            # 不足两条不同斜率的直线，无法形成足够交点
            return 0.0

        # 3. 遍历相邻 k 对，计算交点极值
        x_min = float("inf")
        x_max = float("-inf")
        y_min = float("inf")
        y_max = float("-inf")

        for idx in range(m - 1):
            k_i = sorted_k[idx]
            k_j = sorted_k[idx + 1]
            min_b_i, max_b_i = groups[k_i]
            min_b_j, max_b_j = groups[k_j]

            # 候选交点：(min_b_i, max_b_j) 和 (max_b_i, min_b_j)
            # 两对 b 值差异最大的组合，产生最极端的 x 和 y
            for b_i, b_j in ((min_b_i, max_b_j), (max_b_i, min_b_j)):
                dk = k_i - k_j  # 非零，因为 ki != kj
                dx = b_j - b_i
                x = dx / dk
                y = (k_i * b_j - k_j * b_i) / dk

                if x < x_min:
                    x_min = x
                if x > x_max:
                    x_max = x
                if y < y_min:
                    y_min = y
                if y > y_max:
                    y_max = y

        # 4. 检查退化情况：所有交点共线（x 或 y 坐标为常数）
        if x_min >= x_max or y_min >= y_max:
            return 0.0

        return (x_max - x_min) * (y_max - y_min)


# @lc code=end


#
# @lcpr case=start
# [[2,3],[3,0],[4,1]]`>\n
# @lcpr case=end

# @lcpr case=start
# [[1,1],[2,3]]`>\n
# @lcpr case=end

#
