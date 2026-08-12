#
# @lc app=leetcode.cn id=1191 lang=python3
# @lcpr version=30204
#
# [1191] K 次串联后最大子数组之和
#
# https://leetcode.cn/problems/k-concatenation-maximum-sum/description/
#
# algorithms
# Medium (28.93%)
# Likes:    178
# Dislikes: 0
# Total Accepted:    22K
# Total Submissions: 75.5K
# Testcase Example:  '[1,2]\n3'
#
# 给定一个整数数组 arr 和一个整数 k ，通过重复 k 次来修改数组。
#
# 例如，如果 arr = [1, 2] ， k = 3 ，那么修改后的数组将是 [1, 2, 1, 2, 1, 2] 。
#
# 返回修改后的数组中的最大的子数组之和。注意，子数组长度可以是 0，在这种情况下它的总和也是 0。
#
# 由于 结果可能会很大，需要返回结果对 10^9 + 7 取 模。
#
#
#
# 示例 1：
#
# 输入：arr = [1,2], k = 3
# 输出：9
#
#
# 示例 2：
#
# 输入：arr = [1,-2,1], k = 5
# 输出：2
#
#
# 示例 3：
#
# 输入：arr = [-1,-2], k = 7
# 输出：0
#
#
#
#
# 提示：
#
#
#
# 1 <= arr.length <= 10^5
# 1 <= k <= 10^5
# -10^4 <= arr[i] <= 10^4
#
#
#


# @lcpr-template-start
from typing import List


# @lcpr-template-end
# @lc code=start
class Solution:
    def kConcatenationMaxSum(self, arr: List[int], k: int) -> int:
        MOD = 10**9 + 7
        total = sum(arr)

        # Kadane: max subarray sum within a single copy (>= 0)
        cur = best = 0
        for x in arr:
            cur = max(0, cur + x)
            best = max(best, cur)

        if k == 1:
            return best % MOD

        # max prefix sum (starting at index 0)
        pref = cur = 0
        for x in arr:
            cur += x
            pref = max(pref, cur)

        # max suffix sum (ending at index n-1)
        suff = cur = 0
        for x in reversed(arr):
            cur += x
            suff = max(suff, cur)

        ans = max(best, suff + pref)
        if total > 0:
            span = suff + (k - 2) * total + pref
            ans = max(ans, span)

        return ans % MOD


# @lc code=end


#
# @lcpr case=start
# [1,2]\n3\n
# @lcpr case=end

# @lcpr case=start
# [1,-2,1]\n5\n
# @lcpr case=end

# @lcpr case=start
# [-1,-2]\n7\n
# @lcpr case=end

#
