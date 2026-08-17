#
# @lc app=leetcode.cn id=3300 lang=python3
# @lcpr version=30204
#
# [3300] 替换为数位和以后的最小元素
#
# https://leetcode.cn/problems/minimum-element-after-replacement-with-digit-sum/description/
#
# algorithms
# Easy (84.70%)
# Likes:    6
# Dislikes: 0
# Total Accepted:    7.4K
# Total Submissions: 8.5K
# Testcase Example:  '[10,12,13,14]'
#
# 给你一个整数数组 nums 。
#
# 请你将 nums 中每一个元素都替换为它的各个数位之 和 。
#
# 请你返回替换所有元素以后 nums 中的 最小 元素。
#
#
#
# 示例 1：
#
#
# 输入：nums = [10,12,13,14]
#
# 输出：1
#
# 解释：
#
# nums 替换后变为 [1, 3, 4, 5] ，最小元素为 1 。
#
#
# 示例 2：
#
#
# 输入：nums = [1,2,3,4]
#
# 输出：1
#
# 解释：
#
# nums 替换后变为 [1, 2, 3, 4] ，最小元素为 1 。
#
#
# 示例 3：
#
#
# 输入：nums = [999,19,199]
#
# 输出：10
#
# 解释：
#
# nums 替换后变为 [27, 10, 19] ，最小元素为 10 。
#
#
#
#
# 提示：
#
#
# 1 <= nums.length <= 100
# 1 <= nums[i] <= 10^4
#
#
#


# @lcpr-template-start
from typing import List


# @lcpr-template-end
# @lc code=start
class Solution:
    def minElement(self, nums: List[int]) -> int:
        return min(sum(int(d) for d in str(x)) for x in nums)


# @lc code=end


#
# @lcpr case=start
# [10,12,13,14]\n
# @lcpr case=end

# @lcpr case=start
# [1,2,3,4]\n
# @lcpr case=end

# @lcpr case=start
# [999,19,199]\n
# @lcpr case=end

#
