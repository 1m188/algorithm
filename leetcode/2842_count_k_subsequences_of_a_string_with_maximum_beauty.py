#
# @lc app=leetcode.cn id=2842 lang=python3
# @lcpr version=30204
#
# [2842] 统计一个字符串的 k 子序列美丽值最大的数目
#
# https://leetcode.cn/problems/count-k-subsequences-of-a-string-with-maximum-beauty/description/
#
# algorithms
# Hard (32.33%)
# Likes:    12
# Dislikes: 0
# Total Accepted:    3.7K
# Total Submissions: 11.5K
# Testcase Example:  '"bcca"\n2'
#
# 给你一个字符串 s 和一个整数 k 。
#
# k 子序列指的是 s 的一个长度为 k 的 子序列 ，且所有字符都是 唯一 的，也就是说每个字符在子序列里只出现过一次。
#
# 定义 f(c) 为字符 c 在 s 中出现的次数。
#
# k 子序列的 美丽值 定义为这个子序列中每一个字符 c 的 f(c) 之 和 。
#
# 比方说，s = "abbbdd" 和 k = 2 ，我们有：
#
#
# f('a') = 1, f('b') = 3, f('d') = 2
# s 的部分 k 子序列为：
#
# "abbbdd" -> "ab" ，美丽值为 f('a') + f('b') = 4
# "abbbdd" -> "ad" ，美丽值为 f('a') + f('d') = 3
# "abbbdd" -> "bd" ，美丽值为 f('b') + f('d') = 5
#
#
#
#
# 请你返回一个整数，表示所有 k 子序列 里面 美丽值 是 最大值 的子序列数目。由于答案可能很大，将结果对 10^9 + 7 取余后返回。
#
# 一个字符串的子序列指的是从原字符串里面删除一些字符（也可能一个字符也不删除），不改变剩下字符顺序连接得到的新字符串。
#
# 注意：
#
#
# f(c) 指的是字符 c 在字符串 s 的出现次数，不是在 k 子序列里的出现次数。
# 两个 k 子序列如果有任何一个字符在原字符串中的下标不同，则它们是两个不同的子序列。所以两个不同的 k 子序列可能产生相同的字符串。
#
#
#
#
# 示例 1：
#
# 输入：s = "bcca", k = 2
# 输出：4
# 解释：s 中我们有 f('a') = 1 ，f('b') = 1 和 f('c') = 2 。
# s 的 k 子序列为：
# bcca ，美丽值为 f('b') + f('c') = 3
# bcca ，美丽值为 f('b') + f('c') = 3
# bcca ，美丽值为 f('b') + f('a') = 2
# bcca ，美丽值为 f('c') + f('a') = 3
# bcca ，美丽值为 f('c') + f('a') = 3
# 总共有 4 个 k 子序列美丽值为最大值 3 。
# 所以答案为 4 。
#
#
# 示例 2：
#
# 输入：s = "abbcd", k = 4
# 输出：2
# 解释：s 中我们有 f('a') = 1 ，f('b') = 2 ，f('c') = 1 和 f('d') = 1 。
# s 的 k 子序列为：
# abbcd ，美丽值为 f('a') + f('b') + f('c') + f('d') = 5
# abbcd ，美丽值为 f('a') + f('b') + f('c') + f('d') = 5
# 总共有 2 个 k 子序列美丽值为最大值 5 。
# 所以答案为 2 。
#
#
#
#
# 提示：
#
#
# 1 <= s.length <= 2 * 10^5
# 1 <= k <= s.length
# s 只包含小写英文字母。
#
#
#


# @lcpr-template-start


# @lcpr-template-end
# @lc code=start
class Solution:
    def countKSubsequencesWithMaxBeauty(self, s: str, k: int) -> int:
        """返回美丽值最大的 k 子序列的数目，结果对 10^9+7 取余。

        整体思路：
        美丽值 = 所选字符在原始串中的频率之和。要使美丽值最大，应优先选择频率最高的字符。
        因此只需按频率降序，取前 k 个即可获得最大美丽值。

        关键问题在于频率相同的字符可能形成"边界"：第 k 个字符的频率为阈值 x，
        频率严格大于 x 的字符必须全选，频率等于 x 的字符中选择一部分以凑足 k 个。

        设：
          greater = 频率 > x 的字符数（必须全选）
          equal   = 频率 == x 的字符数（候选池）
          need    = k - greater（需要从候选池中选择的个数）

        对于选定的字符集合 S，合法子序列数为 ∏_{c∈S} f(c)：
          高频字符部分贡献：∏_{f(c) > x} f(c)
          阈值字符部分贡献：x^need × C(equal, need)

        最终答案 = (高频乘积) × x^need × C(equal, need) mod MOD。
        若不同字符总数 < k，则无法构成任何 k 子序列，返回 0。
        """
        MOD = 10**9 + 7

        # 统计各字符出现频率（仅小写字母）
        freq = [0] * 26
        for ch in s:
            freq[ord(ch) - 97] += 1

        # 收集非零频率并降序排列
        nums = [v for v in freq if v > 0]
        if len(nums) < k:
            return 0
        nums.sort(reverse=True)

        # 确定阈值频率
        x = nums[k - 1]
        greater = 0  # 频率严格大于 x 的字符数
        equal = 0  # 频率等于 x 的字符数
        for v in nums:
            if v > x:
                greater += 1
            elif v == x:
                equal += 1

        need = k - greater

        # 高频字符的乘积
        prod = 1
        for v in nums:
            if v > x:
                prod = (prod * v) % MOD

        # x^need
        pow_val = pow(x, need, MOD)

        # 组合数 C(equal, need)
        comb = self._nCr(equal, need, MOD)

        return (prod * pow_val % MOD) * comb % MOD

    @staticmethod
    def _nCr(n: int, r: int, mod: int) -> int:
        """计算二项式系数 C(n, r) % mod，使用乘法逆元。"""
        if r < 0 or r > n:
            return 0
        if r == 0 or r == n:
            return 1
        r = min(r, n - r)
        num = 1
        den = 1
        for i in range(r):
            num = (num * (n - i)) % mod
            den = (den * (i + 1)) % mod
        # Fermat 小定理求逆元：mod 为质数 (10^9+7)
        return (num * pow(den, mod - 2, mod)) % mod


# @lc code=end


#
# @lcpr case=start
# "bcca"\n2\n
# @lcpr case=end

# @lcpr case=start
# "abbcd"\n4\n
# @lcpr case=end

#
