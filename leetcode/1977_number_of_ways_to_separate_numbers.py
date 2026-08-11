#
# @lc app=leetcode.cn id=1977 lang=python3
# @lcpr version=30204
#
# [1977] 划分数字的方案数
#
# https://leetcode.cn/problems/number-of-ways-to-separate-numbers/description/
#
# algorithms
# Hard (24.37%)
# Likes:    48
# Dislikes: 0
# Total Accepted:    2.8K
# Total Submissions: 11.6K
# Testcase Example:  '"327"'
#
# 你写下了若干 正整数 ，并将它们连接成了一个字符串 num 。但是你忘记给这些数字之间加逗号了。你只记得这一列数字是 非递减 的且 没有 任何数字有前导
# 0 。
#
# 请你返回有多少种可能的 正整数数组 可以得到字符串 num 。由于答案可能很大，将结果对 10^9 + 7 取余 后返回。
#
#
#
# 示例 1：
#
# 输入：num = "327"
# 输出：2
# 解释：以下为可能的方案：
# 3, 27
# 327
#
#
# 示例 2：
#
# 输入：num = "094"
# 输出：0
# 解释：不能有数字有前导 0 ，且所有数字均为正数。
#
#
# 示例 3：
#
# 输入：num = "0"
# 输出：0
# 解释：不能有数字有前导 0 ，且所有数字均为正数。
#
# 示例 4：
#
# 输入：num = "9999999999999"
# 输出：101
#
#
#
#
# 提示：
#
#
# 1 <= num.length <= 3500
# num 只含有数字 '0' 到 '9' 。
#
#
#


# @lcpr-template-start


# @lcpr-template-end
# @lc code=start
from array import array


class Solution:
    def numberOfCombinations(self, num: str) -> int:
        n = len(num)
        if num[0] == "0":
            return 0
        MOD = 1_000_000_007

        # Detect all-same-character case for O(1) LCP lookups
        uniform = num == num[0] * n

        if not uniform:
            stride = n + 1
            lcp = array("H", [0]) * (stride * stride)
            for i in range(n - 1, -1, -1):
                base_i = i * stride
                base_nxt = (i + 1) * stride
                ch_i = num[i]
                for j in range(n - 1, -1, -1):
                    if ch_i == num[j]:
                        lcp[base_i + j] = 1 + lcp[base_nxt + j + 1]

        def cmp_prev_le(k: int, i: int, length: int) -> bool:
            """Check num[k..i-1] <= num[i..i+length-1], lengths equal."""
            if uniform:
                # lcp[k][i] = n - i  (since i > k)
                return (n - i) >= length
            l = lcp[k * stride + i]
            return l >= length or num[k + l] < num[i + l]

        # dp_cols[j][i] = ways for num[0..j] ending with num[i..j]
        dp_cols = [array("I", [0]) * (j + 1) for j in range(n)]

        for i in range(n):
            if num[i] == "0":
                continue

            if i == 0:
                for j in range(n):
                    dp_cols[j][0] = 1
                continue

            prev = dp_cols[i - 1]
            run = 0  # sum of dp[i-1][k] where len_prev < len_cur

            for j in range(i, n):
                # Expand "short previous" range: newly eligible k = 2i - j
                if j > i:
                    new_k = 2 * i - j
                    if 0 <= new_k < i:
                        run += prev[new_k]
                        if run >= MOD:
                            run -= MOD

                val = run

                # Single "equal length" previous: k = 2i - j - 1
                k = 2 * i - j - 1
                if 0 <= k < i:
                    dp_val = prev[k]
                    if dp_val and cmp_prev_le(k, i, i - k):
                        val += dp_val
                        if val >= MOD:
                            val -= MOD

                dp_cols[j][i] = val

        last = dp_cols[n - 1]
        ans = 0
        for v in last:
            ans += v
            if ans >= MOD:
                ans -= MOD
        return ans


# @lc code=end


#
# @lcpr case=start
# "327"\n
# @lcpr case=end

# @lcpr case=start
# "094"\n
# @lcpr case=end

# @lcpr case=start
# "0"\n
# @lcpr case=end

# @lcpr case=start
# "9999999999999"\n
# @lcpr case=end

#
