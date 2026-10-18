#
# @lc app=leetcode.cn id=1808 lang=python3
# @lcpr version=30204
#
# [1808] 好因子的最大数目
#
# https://leetcode.cn/problems/maximize-number-of-nice-divisors/description/
#
# algorithms
# Hard (30.82%)
# Likes:    48
# Dislikes: 0
# Total Accepted:    4.4K
# Total Submissions: 14.1K
# Testcase Example:  '5'
#
# 给你一个正整数 primeFactors 。你需要构造一个正整数 n ，它满足以下条件：
#
#
# n 质因数（质因数需要考虑重复的情况）的数目 不超过 primeFactors 个。
# n 好因子的数目最大化。如果 n 的一个因子可以被 n 的每一个质因数整除，我们称这个因子是 好因子 。比方说，如果 n = 12 ，那么它的质因数为
# [2,2,3] ，那么 6 和 12 是好因子，但 3 和 4 不是。
#
#
# 请你返回 n 的好因子的数目。由于答案可能会很大，请返回答案对 10^9 + 7 取余 的结果。
#
# 请注意，一个质数的定义是大于 1 ，且不能被分解为两个小于该数的自然数相乘。一个数 n 的质因子是将 n 分解为若干个质因子，且它们的乘积为 n
# 。
#
#
#
# 示例 1：
#
# 输入：primeFactors = 5
# 输出：6
# 解释：200 是一个可行的 n 。
# 它有 5 个质因子：[2,2,2,5,5] ，且有 6 个好因子：[10,20,40,50,100,200] 。
# 不存在别的 n 有至多 5 个质因子，且同时有更多的好因子。
#
#
# 示例 2：
#
# 输入：primeFactors = 8
# 输出：18
#
#
#
#
# 提示：
#
#
# 1 <= primeFactors <= 10^9
#
#
#


# @lcpr-template-start


# @lcpr-template-end
# @lc code=start
MOD = 10**9 + 7


class Solution:
    def maxNiceDivisors(self, primeFactors: int) -> int:
        """
        构造正整数 n，使其质因子总数（可重复）不超过 primeFactors，
        同时最大化 n 的"好因子"数量。

        整体思路：
        设 n 有 m 个不同的质因子，第 i 个质因子的指数为 e_i（e_i ≥ 1）。
        好因子定义：能被 n 的每一个质因子整除的因子，即对每个质因子至少包含一次。
        好因子个数 = ∏ e_i（每个质因子的指数可从 1 到 e_i 任选）。

        问题转化为：将 primeFactors 拆分为若干个正整数 e_i 之和，
        使得它们的乘积最大。这是经典的"整数拆分"问题。

        最优策略：尽可能多地使用 3（因为 3 是最优的"乘积单元"），
        根据余数调整：
        - 余 0：全部拆为 3，结果为 3^(n/3)
        - 余 1：将 3+1 合并为 4（因为 4 > 3×1），结果为 4 × 3^((n-4)/3)
        - 余 2：保留一个 2，结果为 2 × 3^((n-2)/3)

        特殊情况：n ≤ 3 时直接返回 n。

        时间复杂度：O(log primeFactors)（快速幂）
        空间复杂度：O(1)
        """
        if primeFactors <= 3:
            return primeFactors

        if primeFactors % 3 == 0:
            return pow(3, primeFactors // 3, MOD)
        elif primeFactors % 3 == 1:
            return (4 * pow(3, (primeFactors - 4) // 3, MOD)) % MOD
        else:  # primeFactors % 3 == 2
            return (2 * pow(3, (primeFactors - 2) // 3, MOD)) % MOD


# @lc code=end


#
# @lcpr case=start
# 5\n
# @lcpr case=end

# @lcpr case=start
# 8\n
# @lcpr case=end

#
