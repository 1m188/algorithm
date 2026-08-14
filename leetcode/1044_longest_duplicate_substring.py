#
# @lc app=leetcode.cn id=1044 lang=python3
# @lcpr version=30204
#
# [1044] 最长重复子串
#
# https://leetcode.cn/problems/longest-duplicate-substring/description/
#
# algorithms
# Hard (35.33%)
# Likes:    442
# Dislikes: 0
# Total Accepted:    37.3K
# Total Submissions: 105.7K
# Testcase Example:  '"banana"'
#
# 给你一个字符串 s ，考虑其所有 重复子串 ：即 s 的（连续）子串，在 s 中出现 2 次或更多次。这些出现之间可能存在重叠。
#
# 返回 任意一个 可能具有最长长度的重复子串。如果 s 不含重复子串，那么答案为 "" 。
#
#
#
# 示例 1：
#
# 输入：s = "banana"
# 输出："ana"
#
#
# 示例 2：
#
# 输入：s = "abcd"
# 输出：""
#
#
#
#
# 提示：
#
#
# 2 <= s.length <= 3 * 10^4
# s 由小写英文字母组成
#
#
#


# @lcpr-template-start


# @lcpr-template-end
# @lc code=start
class Solution:
    def longestDupSubstring(self, s: str) -> str:
        n = len(s)
        base = 131
        mod = (1 << 61) - 1  # Mersenne 素数，约 2.3e18

        # 预处理 base 的幂
        pow_base = [1] * (n + 1)
        for i in range(1, n + 1):
            pow_base[i] = (pow_base[i - 1] * base) % mod

        # 预处理前缀哈希
        prefix = [0] * (n + 1)
        for i in range(n):
            prefix[i + 1] = (prefix[i] * base + ord(s[i])) % mod

        def get_hash(l: int, r: int) -> int:
            """返回 s[l:r] 的哈希值（0-indexed，r 为开区间）"""
            return (prefix[r] - prefix[l] * pow_base[r - l]) % mod

        def has_dup(length: int) -> int:
            """检查是否存在长度为 length 的重复子串，返回起始下标，否则返回 -1"""
            seen = {}
            for i in range(n - length + 1):
                h = get_hash(i, i + length)
                if h in seen:
                    # 验证以避免哈希碰撞
                    j = seen[h]
                    if s[j : j + length] == s[i : i + length]:
                        return i
                else:
                    seen[h] = i
            return -1

        lo, hi = 1, n - 1
        best_start = -1
        best_len = 0

        while lo <= hi:
            mid = (lo + hi) // 2
            start = has_dup(mid)
            if start != -1:
                best_start = start
                best_len = mid
                lo = mid + 1  # 尝试更长
            else:
                hi = mid - 1

        return s[best_start : best_start + best_len] if best_len > 0 else ""


# @lc code=end


#
# @lcpr case=start
# "banana"\n
# @lcpr case=end

# @lcpr case=start
# "abcd"\n
# @lcpr case=end

#
