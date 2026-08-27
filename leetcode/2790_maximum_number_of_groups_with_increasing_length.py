#
# @lc app=leetcode.cn id=2790 lang=python3
# @lcpr version=30204
#
# [2790] 长度递增组的最大数目
#
# https://leetcode.cn/problems/maximum-number-of-groups-with-increasing-length/description/
#
# algorithms
# Hard (24.53%)
# Likes:    42
# Dislikes: 0
# Total Accepted:    3.8K
# Total Submissions: 15.3K
# Testcase Example:  '[1,2,5]'
#
# 给你一个下标从 0 开始、长度为 n 的数组 usageLimits 。
#
# 你的任务是使用从 0 到 n - 1 的数字创建若干组，并确保每个数字 i 在 所有组 中使用的次数总共不超过 usageLimits[i]
# 次。此外，还必须满足以下条件：
#
#
# 每个组必须由 不同 的数字组成，也就是说，单个组内不能存在重复的数字。
# 每个组（除了第一个）的长度必须 严格大于 前一个组。
#
#
# 在满足所有条件的情况下，以整数形式返回可以创建的最大组数。
#
#
#
# 示例 1：
#
# 输入：usageLimits = [1,2,5]
# 输出：3
# 解释：在这个示例中，我们可以使用 0 至多一次，使用 1 至多 2 次，使用 2 至多 5 次。
# 一种既能满足所有条件，又能创建最多组的方式是：
# 组 1 包含数字 [2] 。
# 组 2 包含数字 [1,2] 。
# 组 3 包含数字 [0,1,2] 。
# 可以证明能够创建的最大组数是 3 。
# 所以，输出是 3 。
#
# 示例 2：
#
# 输入：usageLimits = [2,1,2]
# 输出：2
# 解释：在这个示例中，我们可以使用 0 至多 2 次，使用 1 至多 1 次，使用 2 至多 2 次。
# 一种既能满足所有条件，又能创建最多组的方式是：
# 组 1 包含数字 [0] 。
# 组 2 包含数字 [1,2] 。
# 可以证明能够创建的最大组数是 2 。
# 所以，输出是 2 。
#
#
# 示例 3：
#
# 输入：usageLimits = [1,1]
# 输出：1
# 解释：在这个示例中，我们可以使用 0 和 1 至多 1 次。
# 一种既能满足所有条件，又能创建最多组的方式是：
# 组 1 包含数字 [0] 。
# 可以证明能够创建的最大组数是 1 。
# 所以，输出是 1 。
#
#
#
#
# 提示：
#
#
# 1 <= usageLimits.length <= 10^5
# 1 <= usageLimits[i] <= 10^9
#
#
#


# @lcpr-template-start
from typing import List


# @lcpr-template-end
# @lc code=start
class Solution:
    def maxIncreasingGroups(self, usageLimits: List[int]) -> int:
        """
        解法：Hall 定理 — 直接公式 O(n)

        要形成 k 个严格递增组（大小 1,2,...,k），由 Hall 定理，
        充要条件是对所有 t = 1..k：
            sum_i min(usageLimits[i], t) >= t * (2k - t + 1) / 2
        （右侧是最大的 t 个组所需的槽位数）

        令 S_t = sum_i min(usageLimits[i], t)，则约束等价于：
            k <= (2*S_t + t^2 - t) / (2t)
        对所有 t 成立。故 k_max = min_t ⌊ (2*S_t + t² - t) / (2t) ⌋。

        计算 S_t：cnt_ge[t] = 有多少个 usageLimits[i] ≥ t，
        则 S_t = S_{t-1} + cnt_ge[t]（S_0 = 0）。

        由于 usageLimits[i] 上限 10^9 但 k ≤ n ≤ 10^5，将 > n 的值
        截断到 n 不影响结果。

        时间复杂度 O(n)，空间复杂度 O(n)。
        """
        n = len(usageLimits)

        # cnt_ge[t]: 有多少个元素的 usageLimits ≥ t（t = 1..n）
        # 用频率数组 + 后缀和计算
        cnt_ge = [0] * (n + 2)  # 下标 1..n
        for x in usageLimits:
            if x > n:
                x = n
            cnt_ge[x] += 1

        # 后缀和：cnt_ge[t] = cnt_ge[t] + cnt_ge[t+1]
        for t in range(n, 0, -1):
            cnt_ge[t] += cnt_ge[t + 1]

        k_max = 0
        S = 0  # S_t 的累计值
        for t in range(1, n + 1):
            S += cnt_ge[t]
            # 约束: k <= (2*S + t^2 - t) / (2t)
            bound = (2 * S + t * t - t) // (2 * t)
            if t == 1:
                k_max = bound
            elif bound < k_max:
                k_max = bound

        return k_max


# @lc code=end


#
# @lcpr case=start
# [1,2,5]\n
# @lcpr case=end

# @lcpr case=start
# [2,1,2]\n
# @lcpr case=end

# @lcpr case=start
# [1,1]\n
# @lcpr case=end

#
