#
# @lc app=leetcode.cn id=3282 lang=python3
# @lcpr version=30204
#
# [3282] 到达数组末尾的最大得分
#
# https://leetcode.cn/problems/reach-end-of-array-with-max-score/description/
#
# algorithms
# Medium (38.40%)
# Likes:    11
# Dislikes: 0
# Total Accepted:    5.1K
# Total Submissions: 13.2K
# Testcase Example:  '[1,3,1,5]'
#
# 给你一个长度为 n 的整数数组 nums 。
#
# 你的目标是从下标 0 出发，到达下标 n - 1 处。每次你只能移动到 更大 的下标处。
#
# 从下标 i 跳到下标 j 的得分为 (j - i) * nums[i] 。
#
# 请你返回你到达最后一个下标处能得到的 最大总得分 。
#
#
#
# 示例 1：
#
#
# 输入：nums = [1,3,1,5]
#
# 输出：7
#
# 解释：
#
# 一开始跳到下标 1 处，然后跳到最后一个下标处。总得分为 1 * 1 + 2 * 3 = 7 。
#
#
# 示例 2：
#
#
# 输入：nums = [4,3,1,3,2]
#
# 输出：16
#
# 解释：
#
# 直接跳到最后一个下标处。总得分为 4 * 4 = 16 。
#
#
#
#
# 提示：
#
#
# 1 <= nums.length <= 10^5
# 1 <= nums[i] <= 10^5
#
#
#


# @lcpr-template-start
from typing import List


# @lcpr-template-end
# @lc code=start
class Solution:
    def findMaximumScore(self, nums: List[int]) -> int:
        """
        解题思路：
            从 i 跳到 j 的得分为 (j - i) * nums[i]，需要最大化总得分到达 n-1。

            关键贪心策略：在路径上的每个位置，使用当前的 nums[i] 作为后续
            单位距离的"权重"。若中途遇到更大的值，就应跳到该位置以"升级"权重。

            可以证明，最优路径是依次跳到每个比当前最大值更大的位置（即单调栈
            中的"下一个更大元素"）。因为插入一个更大值作为中间跳点，总能
            增加后续单位距离的收益。

            实现时维护当前遇到的最大值 cur_max 和上次跳点的位置 prev：
                - 遇到 nums[i] > cur_max 时，从 prev 跳到 i，贡献
                  (i - prev) * cur_max，并更新 cur_max 和 prev。
                - 遍历完后，从 prev 跳到终点 n-1，贡献 (n-1 - prev) * cur_max。
        """
        n = len(nums)
        cur_max = nums[0]
        prev = 0
        ans = 0

        for i in range(1, n):
            if nums[i] > cur_max:
                ans += (i - prev) * cur_max
                cur_max = nums[i]
                prev = i

        # 最后一段：从 prev 到终点 n-1
        ans += (n - 1 - prev) * cur_max
        return ans


# @lc code=end


#
# @lcpr case=start
# [1,3,1,5]\n
# @lcpr case=end

# @lcpr case=start
# [4,3,1,3,2]\n
# @lcpr case=end

#
