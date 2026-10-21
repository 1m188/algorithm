#
# @lc app=leetcode.cn id=2281 lang=python3
# @lcpr version=30204
#
# [2281] 巫师的总力量和
#
# https://leetcode.cn/problems/sum-of-total-strength-of-wizards/description/
#
# algorithms
# Hard (31.16%)
# Likes:    139
# Dislikes: 0
# Total Accepted:    6.6K
# Total Submissions: 21.3K
# Testcase Example:  '[1,3,1,2]'
#
# 作为国王的统治者，你有一支巫师军队听你指挥。
#
# 给你一个下标从 0 开始的整数数组 strength ，其中 strength[i] 表示第 i
# 位巫师的力量值。对于连续的一组巫师（也就是这些巫师的力量值是 strength 的 子数组），总力量 定义为以下两个值的 乘积 ：
#
#
# 巫师中 最弱 的能力值。
# 组中所有巫师的个人力量值 之和 。
#
#
# 请你返回 所有 巫师组的 总 力量之和。由于答案可能很大，请将答案对 10^9 + 7 取余 后返回。
#
# 子数组 是一个数组里 非空 连续子序列。
#
#
#
# 示例 1：
#
# 输入：strength = [1,3,1,2]
# 输出：44
# 解释：以下是所有连续巫师组：
# - [1,3,1,2] 中 [1] ，总力量值为 min([1]) * sum([1]) = 1 * 1 = 1
# - [1,3,1,2] 中 [3] ，总力量值为 min([3]) * sum([3]) = 3 * 3 = 9
# - [1,3,1,2] 中 [1] ，总力量值为 min([1]) * sum([1]) = 1 * 1 = 1
# - [1,3,1,2] 中 [2] ，总力量值为 min([2]) * sum([2]) = 2 * 2 = 4
# - [1,3,1,2] 中 [1,3] ，总力量值为 min([1,3]) * sum([1,3]) = 1 * 4 = 4
# - [1,3,1,2] 中 [3,1] ，总力量值为 min([3,1]) * sum([3,1]) = 1 * 4 = 4
# - [1,3,1,2] 中 [1,2] ，总力量值为 min([1,2]) * sum([1,2]) = 1 * 3 = 3
# - [1,3,1,2] 中 [1,3,1] ，总力量值为 min([1,3,1]) * sum([1,3,1]) = 1 * 5 = 5
# - [1,3,1,2] 中 [3,1,2] ，总力量值为 min([3,1,2]) * sum([3,1,2]) = 1 * 6 = 6
# - [1,3,1,2] 中 [1,3,1,2] ，总力量值为 min([1,3,1,2]) * sum([1,3,1,2]) = 1 * 7 = 7
# 所有力量值之和为 1 + 9 + 1 + 4 + 4 + 4 + 3 + 5 + 6 + 7 = 44 。
#
#
# 示例 2：
#
# 输入：strength = [5,4,6]
# 输出：213
# 解释：以下是所有连续巫师组：
# - [5,4,6] 中 [5] ，总力量值为 min([5]) * sum([5]) = 5 * 5 = 25
# - [5,4,6] 中 [4] ，总力量值为 min([4]) * sum([4]) = 4 * 4 = 16
# - [5,4,6] 中 [6] ，总力量值为 min([6]) * sum([6]) = 6 * 6 = 36
# - [5,4,6] 中 [5,4] ，总力量值为 min([5,4]) * sum([5,4]) = 4 * 9 = 36
# - [5,4,6] 中 [4,6] ，总力量值为 min([4,6]) * sum([4,6]) = 4 * 10 = 40
# - [5,4,6] 中 [5,4,6] ，总力量值为 min([5,4,6]) * sum([5,4,6]) = 4 * 15 = 60
# 所有力量值之和为 25 + 16 + 36 + 36 + 40 + 60 = 213 。
#
#
#
#
# 提示：
#
#
# 1 <= strength.length <= 10^5
# 1 <= strength[i] <= 10^9
#
#
#


# @lcpr-template-start
from typing import List

# @lcpr-template-end
# @lc code=start
MOD = 10**9 + 7


class Solution:
    def totalStrength(self, strength: List[int]) -> int:
        """
        计算所有子数组的"最小元素 × 子数组和"之和。

        整体思路：单调栈 + 前缀和的前缀和
        对于每个位置 i，考虑所有以 strength[i] 为最小值的子数组。
        使用单调栈求出左右边界：
        - L[i]：左侧第一个严格小于 strength[i] 的位置（不存在则为 -1）
        - R[i]：右侧第一个小于等于 strength[i] 的位置（不存在则为 n）
        （严格/非严格的区分确保相等元素不重复计数）

        对于边界 [L[i]+1, R[i]-1] 内的每个子数组 [l, r]（其中 l ≤ i ≤ r），
        strength[i] 都是最小值。所有此类子数组的和的总计为：
        (i - L[i]) * Σ_{r=i}^{R[i]-1} prefix[r+1]
        - (R[i] - i) * Σ_{l=L[i]+1}^{i} prefix[l]

        其中 prefix 为原数组前缀和，提前计算前缀和的前缀和即可 O(1) 求任意区间和。

        时间复杂度：O(n)
        空间复杂度：O(n)
        """
        n = len(strength)

        # 左侧第一个严格小于 strength[i] 的位置
        L = [-1] * n
        stack = []
        for i in range(n):
            while stack and strength[stack[-1]] >= strength[i]:
                stack.pop()
            L[i] = stack[-1] if stack else -1
            stack.append(i)

        # 右侧第一个小于等于 strength[i] 的位置
        R = [n] * n
        stack = []
        for i in range(n - 1, -1, -1):
            while stack and strength[stack[-1]] > strength[i]:
                stack.pop()
            R[i] = stack[-1] if stack else n
            stack.append(i)

        # 前缀和数组：ps[i] = strength[0..i-1] 之和
        ps = [0] * (n + 1)
        for i in range(n):
            ps[i + 1] = (ps[i] + strength[i]) % MOD

        # 前缀和的前缀和：pps[i] = ps[0..i-1] 之和
        pps = [0] * (n + 2)
        for i in range(n + 1):
            pps[i + 1] = (pps[i] + ps[i]) % MOD

        total = 0
        for i in range(n):
            left_len = i - L[i]
            right_len = R[i] - i

            # sum_left = Σ_{r=i}^{R[i]-1} ps[r+1] = pps[R[i]+1] - pps[i+1]
            sum_left = (pps[R[i] + 1] - pps[i + 1]) % MOD

            # sum_right = Σ_{l=L[i]+1}^{i} ps[l] = pps[i+1] - pps[L[i]+1]
            sum_right = (pps[i + 1] - pps[L[i] + 1]) % MOD

            term = (left_len * sum_left - right_len * sum_right) % MOD
            total = (total + strength[i] * term) % MOD

        return (total + MOD) % MOD


# @lc code=end


#
# @lcpr case=start
# [1,3,1,2]\n
# @lcpr case=end

# @lcpr case=start
# [5,4,6]\n
# @lcpr case=end

#
