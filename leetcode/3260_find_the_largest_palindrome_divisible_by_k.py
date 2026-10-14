#
# @lc app=leetcode.cn id=3260 lang=python3
# @lcpr version=30204
#
# [3260] 找出最大的 N 位 K 回文数
#
# https://leetcode.cn/problems/find-the-largest-palindrome-divisible-by-k/description/
#
# algorithms
# Hard (30.06%)
# Likes:    12
# Dislikes: 0
# Total Accepted:    2.8K
# Total Submissions: 9.4K
# Testcase Example:  '3\n5'
#
# 给你两个 正整数 n 和 k。
#
# 如果整数 x 满足以下全部条件，则该整数是一个 k 回文数：
#
#
# x 是一个 回文数。
# x 可以被 k 整除。
#
#
# 以字符串形式返回 最大的  n 位 k 回文数。
#
# 注意，该整数 不 含前导零。
#
#
#
# 示例 1：
#
#
# 输入： n = 3, k = 5
#
# 输出： "595"
#
# 解释：
#
# 595 是最大的 3 位 k 回文数。
#
#
# 示例 2：
#
#
# 输入： n = 1, k = 4
#
# 输出： "8"
#
# 解释：
#
# 1 位 k 回文数只有 4 和 8。
#
#
# 示例 3：
#
#
# 输入： n = 5, k = 6
#
# 输出： "89898"
#
#
#
#
# 提示：
#
#
# 1 <= n <= 10^5
# 1 <= k <= 9
#
#
#


# @lcpr-template-start


# @lcpr-template-end
# @lc code=start
class Solution:
    def largestPalindrome(self, n: int, k: int) -> str:
        """
        找出最大的 n 位回文数且能被 k 整除。

        思路：
        回文数由前半部分唯一确定（h = ceil(n/2) 位）。
        将问题转化为：为前半部分每一位分配数字 0~9（首位非 0），
        使得最终数值对 k 取模为 0，且字典序最大。

        每位 i 对总数值取模的贡献权重：
          - 若 n 为偶数或 i 非中间位：w[i] = (10^{n-1-i} + 10^i) mod k
          - 若 n 为奇数且 i 为中间位：w[i] = 10^i mod k

        由于 k ≤ 9，采用按位 DP + 位掩码：
        dp[i] 表示从第 i 位到末尾能凑出的所有余数集合（位掩码）。
        构建时从右向左递推；构造答案时从左向右贪心选最大数字。
        """

        h = (n + 1) // 2  # 前半部分（含可能的中间位）的长度

        # ---------- 计算 10 的幂次对 k 取模 ----------
        pow10 = [1] * n
        for i in range(1, n):
            pow10[i] = (pow10[i - 1] * 10) % k

        # ---------- 计算每一位的模贡献权重 ----------
        w = [0] * h
        for i in range(h):
            if n % 2 == 0 or i < h - 1:
                # 成对位置
                w[i] = (pow10[n - 1 - i] + pow10[i]) % k
            else:
                # 奇数长度时的中间位
                w[i] = pow10[i] % k

        # ---------- 从右向左 DP ----------
        full_mask = (1 << k) - 1
        dp = [0] * (h + 1)
        dp[h] = 1  # 空后缀只可能余数为 0

        for i in range(h - 1, -1, -1):
            mask = 0
            weight = w[i]
            for d in range(10):
                shift = (d * weight) % k
                # 将 dp[i+1] 的位掩码循环左移 shift 位
                if shift == 0:
                    mask |= dp[i + 1]
                else:
                    mask |= (
                        (dp[i + 1] << shift) | (dp[i + 1] >> (k - shift))
                    ) & full_mask
            dp[i] = mask

        # ---------- 从左向右贪心构造 ----------
        current_rem = 0  # 前半部分已选数字需要让总余数为 0
        half_digits: list[str] = []

        for i in range(h):
            weight = w[i]
            for d in range(9, -1, -1):
                if i == 0 and d == 0:
                    continue  # 首位不能为 0
                shift = (d * weight) % k
                needed = (current_rem - shift) % k
                if dp[i + 1] & (1 << needed):
                    half_digits.append(str(d))
                    current_rem = needed
                    break

        # ---------- 镜像拼接为完整回文 ----------
        if n % 2 == 0:
            full_str = "".join(half_digits) + "".join(reversed(half_digits))
        else:
            full_str = "".join(half_digits) + "".join(reversed(half_digits[:-1]))

        return full_str


# @lc code=end


#
# @lcpr case=start
# 3\n5\n
# @lcpr case=end

# @lcpr case=start
# 1\n4\n
# @lcpr case=end

# @lcpr case=start
# 5\n6\n
# @lcpr case=end

#
