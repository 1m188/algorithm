#
# @lc app=leetcode.cn id=2156 lang=python3
# @lcpr version=30204
#
# [2156] 查找给定哈希值的子串
#
# https://leetcode.cn/problems/find-substring-with-given-hash-value/description/
#
# algorithms
# Hard (31.51%)
# Likes:    91
# Dislikes: 0
# Total Accepted:    13.6K
# Total Submissions: 43.3K
# Testcase Example:  '"leetcode"\n7\n20\n2\n0'
#
# 给定整数 p 和 m ，一个长度为 k 且下标从 0 开始的字符串 s 的哈希值按照如下函数计算：
#
#
# hash(s, p, m) = (val(s[0]) * p^0 + val(s[1]) * p^1 + ... + val(s[k-1]) *
# p^k-1) mod m.
#
#
# 其中 val(s[i]) 表示 s[i] 在字母表中的下标，从 val('a') = 1 到 val('z') = 26 。
#
# 给你一个字符串 s 和整数 power，modulo，k 和 hashValue 。请你返回 s 中 第一个 长度为 k 的 子串 sub ，满足
# hash(sub, power, modulo) == hashValue 。
#
# 测试数据保证一定 存在 至少一个这样的子串。
#
# 子串 定义为一个字符串中连续非空字符组成的序列。
#
#
#
# 示例 1：
#
# 输入：s = "leetcode", power = 7, modulo = 20, k = 2, hashValue = 0
# 输出："ee"
# 解释："ee" 的哈希值为 hash("ee", 7, 20) = (5 * 1 + 5 * 7) mod 20 = 40 mod 20 = 0 。
# "ee" 是长度为 2 的第一个哈希值为 0 的子串，所以我们返回 "ee" 。
#
#
# 示例 2：
#
# 输入：s = "fbxzaad", power = 31, modulo = 100, k = 3, hashValue = 32
# 输出："fbx"
# 解释："fbx" 的哈希值为 hash("fbx", 31, 100) = (6 * 1 + 2 * 31 + 24 * 31^2) mod 100 =
# 23132 mod 100 = 32 。
# "bxz" 的哈希值为 hash("bxz", 31, 100) = (2 * 1 + 24 * 31 + 26 * 31^2) mod 100 =
# 25732 mod 100 = 32 。
# "fbx" 是长度为 3 的第一个哈希值为 32 的子串，所以我们返回 "fbx" 。
# 注意，"bxz" 的哈希值也为 32 ，但是它在字符串中比 "fbx" 更晚出现。
#
#
#
#
# 提示：
#
#
# 1 <= k <= s.length <= 2 * 10^4
# 1 <= power, modulo <= 10^9
# 0 <= hashValue < modulo
# s 只包含小写英文字母。
# 测试数据保证一定 存在 满足条件的子串。
#
#
#


# @lcpr-template-start


# @lcpr-template-end
# @lc code=start
class Solution:
    def subStrHash(
        self, s: str, power: int, modulo: int, k: int, hashValue: int
    ) -> str:
        n = len(s)

        def val(i: int) -> int:
            """字符 s[i] 的字母表下标（'a' -> 1，'z' -> 26）。"""
            return ord(s[i]) - 96

        # 窗口哈希递推时需要减去被移出窗口字符的 p^k 倍贡献
        pow_pk = pow(power, k, modulo)

        # 从右往左构建最右窗口 s[n-k..n-1] 的正向哈希：
        # 新字符放最左边（幂次 0），已有字符整体幂次 +1，即 h = p * h + val
        h = 0
        for i in range(n - 1, n - k - 1, -1):
            h = (h * power + val(i)) % modulo

        # 从右往左滑动窗口，h(l) = val(l) + p*h(l+1) - p^k*val(l+k)
        # 靠左的窗口后扫描到，后覆盖的匹配位置即为最靠左的答案
        ans = 0
        for l in range(n - k, -1, -1):
            if h == hashValue:
                ans = l
            if l > 0:
                h = (val(l - 1) + power * h - pow_pk * val(l + k - 1)) % modulo

        return s[ans : ans + k]


# @lc code=end


#
# @lcpr case=start
# "leetcode"\n7\n20\n2\n0\n
# @lcpr case=end

# @lcpr case=start
# "fbxzaad"\n31\n100\n3\n32\n
# @lcpr case=end

#
