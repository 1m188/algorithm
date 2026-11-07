#
# @lc app=leetcode.cn id=1354 lang=python3
# @lcpr version=30204
#
# [1354] 多次求和构造目标数组
#
# https://leetcode.cn/problems/construct-target-array-with-multiple-sums/description/
#
# algorithms
# Hard (32.36%)
# Likes:    122
# Dislikes: 0
# Total Accepted:    8.8K
# Total Submissions: 27K
# Testcase Example:  '[9,3,5]'
#
# 给你一个整数数组 target 。一开始，你有一个数组 A ，它的所有元素均为 1 ，你可以执行以下操作：
#
#
# 令 x 为你数组里所有元素的和
# 选择满足 0 <= i < target.size 的任意下标 i ，并让 A 数组里下标为 i 处的值为 x 。
# 你可以重复该过程任意次
#
#
# 如果能从 A 开始构造出目标数组 target ，请你返回 True ，否则返回 False 。
#
#
#
# 示例 1：
#
# 输入：target = [9,3,5]
# 输出：true
# 解释：从 [1, 1, 1] 开始
# [1, 1, 1], 和为 3 ，选择下标 1
# [1, 3, 1], 和为 5， 选择下标 2
# [1, 3, 5], 和为 9， 选择下标 0
# [9, 3, 5] 完成
#
#
# 示例 2：
#
# 输入：target = [1,1,1,2]
# 输出：false
# 解释：不可能从 [1,1,1,1] 出发构造目标数组。
#
#
# 示例 3：
#
# 输入：target = [8,5]
# 输出：true
#
#
#
#
# 提示：
#
#
# N == target.length
# 1 <= target.length <= 5 * 10^4
# 1 <= target[i] <= 10^9
#
#
#


# @lcpr-template-start
import heapq
from typing import List


# @lcpr-template-end
# @lc code=start
class Solution:
    def isPossible(self, target: List[int]) -> bool:
        """
        逆向思维：从目标数组 target 出发，逆向回退到全1数组。

        正向操作：选择下标 i，将 A[i] 替换为当前数组的总和。
        逆向操作：当前数组中最大的元素一定是上一轮被替换的那个（因为替换值 = 上一轮总和，必然最大）。
                 设最大值为 max_val，其余元素之和为 rest_sum，则该位置上一步的值 = max_val - rest_sum。

        当某一元素远大于其余元素时，可用取模加速反复回退：
            prev = max_val % rest_sum
            若 prev == 0，则 prev = rest_sum

        终止条件：
            - 若 max_val == 1，说明所有元素均为1，成功。
            - 若 rest_sum == 1，说明除最大元素外均为1，必然成功。
            - 若 max_val <= rest_sum，无法继续回退，失败。
            - 若 rest_sum == 0（仅一个元素且不为1），失败。

        时间复杂度：O(N + log M · log N)，其中 M = max(target)
        空间复杂度：O(N)，用于维护最大堆
        """
        if len(target) == 1:
            return target[0] == 1

        total_sum = sum(target)
        max_heap = [-x for x in target]
        heapq.heapify(max_heap)

        while True:
            max_val = -heapq.heappop(max_heap)
            if max_val == 1:
                return True

            rest_sum = total_sum - max_val

            if rest_sum == 1:
                return True
            if rest_sum == 0 or max_val <= rest_sum:
                return False

            prev = max_val % rest_sum
            if prev == 0:
                prev = rest_sum

            total_sum = rest_sum + prev
            heapq.heappush(max_heap, -prev)


# @lc code=end


#
# @lcpr case=start
# [9,3,5]\n
# @lcpr case=end

# @lcpr case=start
# [1,1,1,2]\n
# @lcpr case=end

# @lcpr case=start
# [8,5]\n
# @lcpr case=end

#
