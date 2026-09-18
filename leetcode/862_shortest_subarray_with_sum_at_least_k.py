#
# @lc app=leetcode.cn id=862 lang=python3
# @lcpr version=30204
#
# [862] 和至少为 K 的最短子数组
#
# https://leetcode.cn/problems/shortest-subarray-with-sum-at-least-k/description/
#
# algorithms
# Hard (29.02%)
# Likes:    816
# Dislikes: 0
# Total Accepted:    65.8K
# Total Submissions: 226.6K
# Testcase Example:  '[1]\n1'
#
# 给你一个整数数组 nums 和一个整数 k ，找出 nums 中和至少为 k 的 最短非空子数组 ，并返回该子数组的长度。如果不存在这样的 子数组 ，返回
# -1 。
#
# 子数组 是数组中 连续 的一部分。
#
#
#
#
#
#
# 示例 1：
#
# 输入：nums = [1], k = 1
# 输出：1
#
#
# 示例 2：
#
# 输入：nums = [1,2], k = 4
# 输出：-1
#
#
# 示例 3：
#
# 输入：nums = [2,-1,2], k = 3
# 输出：3
#
#
#
#
# 提示：
#
#
# 1 <= nums.length <= 10^5
# -10^5 <= nums[i] <= 10^5
# 1 <= k <= 10^9
#
#
#

from typing import List


# @lc code=start
class Solution:
    def shortestSubarray(self, nums: List[int], k: int) -> int:
        """
        和至少为 K 的最短子数组

        思路（单调双端队列 + 前缀和）：
        1. 设 prefix[i] 为 nums[0..i-1] 的前缀和（prefix[0] = 0）。
           子数组 [l, r] 的和 = prefix[r+1] - prefix[l]，需要 >= k。
        2. 遍历每个位置 i (0..n)，维护一个递增的单调双端队列 dq，存放前缀和的下标。
        3. 对于当前 prefix[i]：
           - 从队首弹出满足 prefix[i] - prefix[dq[0]] >= k 的下标，这些下标对
             更靠后的 i 已无更短解（因为距离只会越来越大），用 i - dq[0] 更新答案。
           - 从队尾弹出 prefix 值 >= prefix[i] 的下标，因为若后续 j 能满足
             prefix[j] - old_prefix >= k，也必能满足 prefix[j] - prefix[i] >= k，
             且 i 更靠后，能产生更短的子数组。
           - 将当前下标 i 加入队尾。
        4. 若 ans 无更新则返回 -1。

        时间复杂度：O(n)，每个下标入队出队各一次
        空间复杂度：O(n)，前缀和数组与队列
        """
        n = len(nums)
        # 前缀和数组，prefix[i] 为 nums[0..i-1] 的和
        prefix = [0] * (n + 1)
        for i in range(n):
            prefix[i + 1] = prefix[i] + nums[i]

        from collections import deque

        dq = deque()  # 存放前缀和数组的下标，对应 prefix 值递增
        ans = n + 1  # 初始化为不可能达到的大值

        for i in range(n + 1):
            # 弹出队首：满足条件的下标可用来更新答案，之后即可丢弃
            while dq and prefix[i] - prefix[dq[0]] >= k:
                ans = min(ans, i - dq[0])
                dq.popleft()

            # 维护递增性：队尾前缀和 >= 当前前缀和的下标不再有存在价值
            while dq and prefix[dq[-1]] >= prefix[i]:
                dq.pop()

            dq.append(i)

        return ans if ans <= n else -1


# @lc code=end


#
# @lcpr case=start
# [1]\n1\n
# @lcpr case=end

# @lcpr case=start
# [1,2]\n4\n
# @lcpr case=end

# @lcpr case=start
# [2,-1,2]\n3\n
# @lcpr case=end

#
