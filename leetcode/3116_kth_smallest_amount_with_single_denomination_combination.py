#
# @lc app=leetcode.cn id=3116 lang=python3
# @lcpr version=30204
#
# [3116] 单面值组合的第 K 小金额
#
# https://leetcode.cn/problems/kth-smallest-amount-with-single-denomination-combination/description/
#
# algorithms
# Hard (25.57%)
# Likes:    20
# Dislikes: 0
# Total Accepted:    4.5K
# Total Submissions: 17.7K
# Testcase Example:  '[3,6,9]\n3'
#
# 给你一个整数数组 coins 表示不同面额的硬币，另给你一个整数 k 。
#
# 你有无限量的每种面额的硬币。但是，你 不能 组合使用不同面额的硬币。
#
# 返回使用这些硬币能制造的 第 k^th 小 金额。
#
#
#
# 示例 1：
#
#
# 输入： coins = [3,6,9], k = 3
#
# 输出： 9
#
# 解释：给定的硬币可以制造以下金额：
# 3元硬币产生3的倍数：3, 6, 9, 12, 15等。
# 6元硬币产生6的倍数：6, 12, 18, 24等。
# 9元硬币产生9的倍数：9, 18, 27, 36等。
# 所有硬币合起来可以产生：3, 6, 9, 12, 15等。
#
#
# 示例 2：
#
#
# 输入：coins = [5,2], k = 7
#
# 输出：12
#
# 解释：给定的硬币可以制造以下金额：
# 5元硬币产生5的倍数：5, 10, 15, 20等。
# 2元硬币产生2的倍数：2, 4, 6, 8, 10, 12等。
# 所有硬币合起来可以产生：2, 4, 5, 6, 8, 10, 12, 14, 15等。
#
#
#
#
# 提示：
#
#
# 1 <= coins.length <= 15
# 1 <= coins[i] <= 25
# 1 <= k <= 2 * 10^9
# coins 包含两两不同的整数。
#
#
#


# @lcpr-template-start
from typing import List
from math import gcd


# @lcpr-template-end
# @lc code=start
class Solution:
    def findKthSmallest(self, coins: List[int], k: int) -> int:

        # 预处理：若 coin A 整除 coin B，则 B 的倍数全是 A 的倍数，移除 B
        coins.sort()
        filtered = []
        for c in coins:
            if not any(c % f == 0 for f in filtered):
                filtered.append(c)
        coins = filtered
        n = len(coins)

        def count_leq(mid: int) -> int:
            """容斥原理：计算 <= mid 的不同金额数量"""
            result = 0
            for mask in range(1, 1 << n):
                lcm_val = 1
                bits = 0
                for i in range(n):
                    if mask & (1 << i):
                        bits += 1
                        lcm_val = lcm_val * coins[i] // gcd(lcm_val, coins[i])
                        if lcm_val > mid:
                            break
                if lcm_val <= mid:
                    if bits & 1:
                        result += mid // lcm_val
                    else:
                        result -= mid // lcm_val
            return result

        # 二分答案：上界为最小面额 * k（仅用最小面额就能产生 k 个金额）
        lo, hi = 1, min(coins) * k
        while lo < hi:
            mid = (lo + hi) >> 1
            if count_leq(mid) >= k:
                hi = mid
            else:
                lo = mid + 1
        return lo


# @lc code=end


#
# @lcpr case=start
# [3,6,9]\n3\n
# @lcpr case=end

# @lcpr case=start
# [5,2]\n7\n
# @lcpr case=end

#
