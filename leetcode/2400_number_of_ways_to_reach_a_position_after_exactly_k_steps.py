#
# @lc app=leetcode.cn id=2400 lang=python3
# @lcpr version=30204
#
# [2400] 恰好移动 k 步到达某一位置的方法数目
#
# https://leetcode.cn/problems/number-of-ways-to-reach-a-position-after-exactly-k-steps/description/
#
# algorithms
# Medium (35.97%)
# Likes:    75
# Dislikes: 0
# Total Accepted:    16K
# Total Submissions: 44.5K
# Testcase Example:  '1\n2\n3'
#
# 给你两个 正 整数 startPos 和 endPos 。最初，你站在 无限 数轴上位置 startPos
# 处。在一步移动中，你可以向左或者向右移动一个位置。
#
# 给你一个正整数 k ，返回从 startPos 出发、恰好 移动 k 步并到达 endPos 的 不同 方法数目。由于答案可能会很大，返回对 10^9 +
# 7 取余 的结果。
#
# 如果所执行移动的顺序不完全相同，则认为两种方法不同。
#
# 注意：数轴包含负整数。
#
#
#
# 示例 1：
#
# 输入：startPos = 1, endPos = 2, k = 3
# 输出：3
# 解释：存在 3 种从 1 到 2 且恰好移动 3 步的方法：
# - 1 -> 2 -> 3 -> 2.
# - 1 -> 2 -> 1 -> 2.
# - 1 -> 0 -> 1 -> 2.
# 可以证明不存在其他方法，所以返回 3 。
#
# 示例 2：
#
# 输入：startPos = 2, endPos = 5, k = 10
# 输出：0
# 解释：不存在从 2 到 5 且恰好移动 10 步的方法。
#
#
#
# 提示：
#
#
# 1 <= startPos, endPos, k <= 1000
#
#
#


# @lcpr-template-start


# @lcpr-template-end
# @lc code=start
from math import comb


class Solution:
    def numberOfWays(self, startPos: int, endPos: int, k: int) -> int:
        """
        解题思路：
            将问题转化为组合数学问题。设 d = |endPos - startPos| 为目标距离，
            每次移动可向左 (-1) 或向右 (+1)。在恰好 k 步中，设向右走 a 步，向左走 b 步，
            则满足：
                a + b = k          (总步数为 k)
                a - b = d          (净位移为 d，不妨设 endPos >= startPos)

            解得：a = (k + d) / 2,  b = (k - d) / 2

            有解的条件：
                1. k >= d（步数必须至少等于距离）
                2. (k - d) 为偶数（多余步数必须成对出现，左右互相抵消）

            若满足条件，答案即为 C(k, a)：从 k 步中选出 a 步向右的走法数。
            使用 math.comb 计算组合数并对 10^9+7 取模。由于 k ≤ 1000，
            组合数在 Python 大整数范围内，可以直接计算后再取模。
        """
        MOD = 10**9 + 7
        d = abs(endPos - startPos)
        if k < d or (k - d) % 2 != 0:
            return 0
        return comb(k, (k + d) // 2) % MOD


# @lc code=end


#
# @lcpr case=start
# 1\n2\n3\n
# @lcpr case=end

# @lcpr case=start
# 2\n5\n10\n
# @lcpr case=end

#
