#
# @lc app=leetcode.cn id=220 lang=python3
# @lcpr version=30204
#
# [220] 存在重复元素 III
#
# https://leetcode.cn/problems/contains-duplicate-iii/description/
#
# algorithms
# Hard (31.93%)
# Likes:    796
# Dislikes: 0
# Total Accepted:    118.2K
# Total Submissions: 370K
# Testcase Example:  '[1,2,3,1]\n3\n0'
#
# 给你一个整数数组 nums 和两个整数 indexDiff 和 valueDiff 。
#
# 找出满足下述条件的下标对 (i, j)：
#
#
# i != j,
# abs(i - j) <= indexDiff
# abs(nums[i] - nums[j]) <= valueDiff
#
#
# 如果存在，返回 true ；否则，返回 false 。
#
#
#
# 示例 1：
#
# 输入：nums = [1,2,3,1], indexDiff = 3, valueDiff = 0
# 输出：true
# 解释：可以找出 (i, j) = (0, 3) 。
# 满足下述 3 个条件：
# i != j --> 0 != 3
# abs(i - j) <= indexDiff --> abs(0 - 3) <= 3
# abs(nums[i] - nums[j]) <= valueDiff --> abs(1 - 1) <= 0
#
#
# 示例 2：
#
# 输入：nums = [1,5,9,1,5,9], indexDiff = 2, valueDiff = 3
# 输出：false
# 解释：尝试所有可能的下标对 (i, j) ，均无法满足这 3 个条件，因此返回 false 。
#
#
#
#
# 提示：
#
#
# 2 <= nums.length <= 10^5
# -10^9 <= nums[i] <= 10^9
# 1 <= indexDiff <= nums.length
# 0 <= valueDiff <= 10^9
#
#
#


# @lcpr-template-start
from typing import List


# @lcpr-template-end
# @lc code=start
class Solution:
    def containsNearbyAlmostDuplicate(
        self, nums: List[int], indexDiff: int, valueDiff: int
    ) -> bool:
        # 滑动窗口 + 分桶：
        # 窗口内维护最近 indexDiff 个元素，桶宽取 valueDiff + 1，
        # 同一桶内任意两元素差值必然 <= valueDiff；
        # 与当前元素满足差值条件的元素只可能位于同桶或相邻桶，故每步仅需检查 3 个桶。
        buckets: dict[int, int] = {}
        width = valueDiff + 1

        for i, x in enumerate(nums):
            # 向下取整除保证同一桶覆盖区间为 [b*width, (b+1)*width)，负数同样成立
            b = x // width
            if b in buckets:
                return True
            # 相邻桶中的元素需实际计算差值确认
            if b - 1 in buckets and abs(x - buckets[b - 1]) <= valueDiff:
                return True
            if b + 1 in buckets and abs(x - buckets[b + 1]) <= valueDiff:
                return True
            # 同桶元素若存在早已返回，故每桶只需保存一个值
            buckets[b] = x
            # 维护窗口大小：使窗口最多包含 nums[i-indexDiff .. i]
            if i >= indexDiff:
                left = nums[i - indexDiff]
                left_b = left // width
                # 该桶可能已被窗口内其他元素覆盖，比较值以避免误删
                if buckets.get(left_b) == left:
                    del buckets[left_b]

        return False


# @lc code=end


#
# @lcpr case=start
# [1,2,3,1]\n3\n0\n
# @lcpr case=end

# @lcpr case=start
# [1,5,9,1,5,9]\n2\n3\n
# @lcpr case=end

#
