#
# @lc app=leetcode.cn id=2718 lang=python3
# @lcpr version=30204
#
# [2718] 查询后矩阵的和
#
# https://leetcode.cn/problems/sum-of-matrix-after-queries/description/
#
# algorithms
# Medium (37.08%)
# Likes:    53
# Dislikes: 0
# Total Accepted:    7K
# Total Submissions: 18.9K
# Testcase Example:  '3\n[[0,0,1],[1,2,2],[0,2,3],[1,0,4]]'
#
# 给你一个整数 n 和一个下标从 0 开始的 二维数组 queries ，其中 queries[i] = [typei, indexi, vali] 。
#
# 一开始，给你一个下标从 0 开始的 n x n 矩阵，所有元素均为 0 。每一个查询，你需要执行以下操作之一：
#
#
# 如果 typei == 0 ，将第 indexi 行的元素全部修改为 vali ，覆盖任何之前的值。
# 如果 typei == 1 ，将第 indexi 列的元素全部修改为 vali ，覆盖任何之前的值。
#
#
# 请你执行完所有查询以后，返回矩阵中所有整数的和。
#
#
#
# 示例 1：
#
#
#
# 输入：n = 3, queries = [[0,0,1],[1,2,2],[0,2,3],[1,0,4]]
# 输出：23
# 解释：上图展示了每个查询以后矩阵的值。所有操作执行完以后，矩阵元素之和为 23 。
#
#
# 示例 2：
#
#
#
# 输入：n = 3, queries = [[0,0,4],[0,1,2],[1,0,1],[0,2,3],[1,2,1]]
# 输出：17
# 解释：上图展示了每一个查询操作之后的矩阵。所有操作执行完以后，矩阵元素之和为 17 。
#
#
#
#
# 提示：
#
#
# 1 <= n <= 10^4
# 1 <= queries.length <= 5 * 10^4
# queries[i].length == 3
# 0 <= typei <= 1
# 0 <= indexi < n
# 0 <= vali <= 10^5
#
#
#


# @lcpr-template-start
from typing import List


# @lcpr-template-end
# @lc code=start
class Solution:
    def matrixSumQueries(self, n: int, queries: List[List[int]]) -> int:
        """
        解题思路：
            直接模拟矩阵会超时（n^2 可达 10^8，且 queries 最多 5*10^4）。

            注意到后续查询会覆盖前面的结果，因此可以从后向前处理 queries：
                - 当遇到行操作 type=0 时，若该行尚未被处理（即后续没有
                  其他行操作覆盖它），则该行最终贡献为 val * (n - 已处理的列数)。
                - 列操作 type=1 同理，贡献为 val * (n - 已处理的行数)。

            "已处理的列/行数" 表示在逆序处理中已经被赋值的列/行，这些位置
            会被时间线上更靠后的操作覆盖，因此不应重复计数。
        """
        row_seen = set()
        col_seen = set()
        ans = 0

        for type_, idx, val in reversed(queries):
            if type_ == 0:  # 行操作
                if idx not in row_seen:
                    ans += val * (n - len(col_seen))
                    row_seen.add(idx)
            else:  # 列操作
                if idx not in col_seen:
                    ans += val * (n - len(row_seen))
                    col_seen.add(idx)

        return ans


# @lc code=end


#
# @lcpr case=start
# 3\n[[0,0,1],[1,2,2],[0,2,3],[1,0,4]]\n
# @lcpr case=end

# @lcpr case=start
# 3\n[[0,0,4],[0,1,2],[1,0,1],[0,2,3],[1,2,1]]\n
# @lcpr case=end

#
