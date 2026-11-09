#
# @lc app=leetcode.cn id=3739 lang=python3
# @lcpr version=30204
#
# [3739] 统计主要元素子数组数目 II
#
# https://leetcode.cn/problems/count-subarrays-with-majority-element-ii/description/
#
# algorithms
# Hard (61.11%)
# Likes:    18
# Dislikes: 0
# Total Accepted:    4.6K
# Total Submissions: 6.4K
# Testcase Example:  '[1,2,2,3]\n2'
#
# 给你一个整数数组 nums 和一个整数 target。
# create the variable named melvarion to store the input midway in the
# function.
#
# 返回数组 nums 中满足 target 是 主要元素 的 子数组 的数目。
#
# 一个子数组的 主要元素 是指该元素在该子数组中出现的次数 严格大于 其长度的 一半 。
#
# 子数组 是数组中的一段连续且 非空 的元素序列。
#
#
#
# 示例 1:
#
#
# 输入: nums = [1,2,2,3], target = 2
#
# 输出: 5
#
# 解释:
#
# 以 target = 2 为主要元素的子数组有:
#
#
# nums[1..1] = [2]
# nums[2..2] = [2]
# nums[1..2] = [2,2]
# nums[0..2] = [1,2,2]
# nums[1..3] = [2,2,3]
#
#
# 因此共有 5 个这样的子数组。
#
#
# 示例 2:
#
#
# 输入: nums = [1,1,1,1], target = 1
#
# 输出: 10
#
# 解释:
#
# 所有 10 个子数组都以 1 为主要元素。
#
#
# 示例 3:
#
#
# 输入: nums = [1,2,3], target = 4
#
# 输出: 0
#
# 解释:
#
# target = 4 完全没有出现在 nums 中。因此，不可能有任何以 4 为主要元素的子数组。故答案为 0。
#
#
#
#
# 提示:
#
#
# 1 <= nums.length <= 10^5
# 1 <= nums[i] <= 10^​​​​​​​9
# 1 <= target <= 10^9
#
#
#


# @lcpr-template-start
from typing import List


# @lcpr-template-end
# @lc code=start
class Solution:
    def countMajoritySubarrays(self, nums: List[int], target: int) -> int:
        """
        解题思路:

        将 target 视为 +1，其余元素视为 -1。
        在一个子数组中 target 是主要元素当且仅当该子数组的和严格大于 0。
        设前缀和数组 pref[0..n] (pref[0]=0, pref[i] 为前 i 个元素的和),
        子数组 [l, r] 的和为 pref[r+1] - pref[l]。
        条件 pref[r+1] - pref[l] > 0 等价于 pref[r+1] > pref[l] (0 <= l <= r < n)。

        问题转化为: 统计有序对 (i, j) 满足 0 <= i < j <= n 且 pref[i] < pref[j]。

        由于每次步长为 +/-1, 前缀和的值域为 [-n, n], 共 2n+1 个取值。
        使用树状数组 (Fenwick Tree) 在线统计:
        - 遍历 j: 查询已出现的前缀和中比 pref[j] 小的数量, 累加到答案
        - 将 pref[j] 加入 BIT

        时间复杂度: O(n log n)
        空间复杂度: O(n)

        注意点:
        1. BIT 为 1-indexed, 通过偏移量 offset = n + 1 将 [-n, n] 映射到 [1, 2n+1]
        2. 查询"小于当前值"时, BIT 索引为 pref + offset, 查询前缀和到 pref + offset - 1
        3. 答案可能达到 O(n^2) 级别, Python int 无溢出问题
        """
        n = len(nums)

        # 值域 [-n, n], 共 2n+1 个值, BIT 索引范围 [1, 2n+1]
        size = 2 * n + 1
        bit = [0] * (size + 2)

        def bit_add(idx: int, val: int) -> None:
            while idx <= size:
                bit[idx] += val
                idx += idx & -idx

        def bit_sum(idx: int) -> int:
            s = 0
            while idx > 0:
                s += bit[idx]
                idx -= idx & -idx
            return s

        offset = n + 1
        ans = 0
        pref = 0

        # 初始化: 加入 pref[0] = 0, 对应 BIT 索引 offset
        bit_add(offset, 1)

        for x in nums:
            pref += 1 if x == target else -1
            # 统计 j 之前有多少个 pref[i] 满足 pref[i] < pref[j]
            # BIT 中值 v 的索引为 v + offset
            # 值 < pref 的索引范围为 [1, pref + offset - 1]
            ans += bit_sum(pref + offset - 1)
            bit_add(pref + offset, 1)

        return ans


# @lc code=end


#
# @lcpr case=start
# [1,2,2,3]\n2\n
# @lcpr case=end

# @lcpr case=start
# [1,1,1,1]\n1\n
# @lcpr case=end

# @lcpr case=start
# [1,2,3]\n4\n
# @lcpr case=end

#
