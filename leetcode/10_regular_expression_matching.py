#
# @lc app=leetcode.cn id=10 lang=python3
# @lcpr version=30204
#
# [10] 正则表达式匹配
#
# https://leetcode.cn/problems/regular-expression-matching/description/
#
# algorithms
# Hard (31.28%)
# Likes:    4227
# Dislikes: 0
# Total Accepted:    505.9K
# Total Submissions: 1.6M
# Testcase Example:  '"aa"\n"a"'
#
# 给你一个字符串 s 和一个字符规律 p，请你来实现一个支持 '.' 和 '*' 的正则表达式匹配。
#
#
# '.' 匹配任意单个字符
# '*' 匹配零个或多个前面的那一个元素
#
#
# 返回一个布尔值，表示匹配是否覆盖整个输入字符串（而非部分）。
#
#
# 示例 1：
#
# 输入：s = "aa", p = "a"
# 输出：false
# 解释："a" 无法匹配 "aa" 整个字符串。
#
#
# 示例 2:
#
# 输入：s = "aa", p = "a*"
# 输出：true
# 解释：因为 '*' 代表可以匹配零个或多个前面的那一个元素, 在这里前面的元素就是 'a'。因此，字符串 "aa" 可被视为 'a' 重复了一次。
#
#
# 示例 3：
#
# 输入：s = "ab", p = ".*"
# 输出：true
# 解释：".*" 表示可匹配零个或多个（'*'）任意字符（'.'）。
#
#
#
#
# 提示：
#
#
# 1 <= s.length <= 20
# 1 <= p.length <= 20
# s 只包含从 a-z 的小写字母。
# p 只包含从 a-z 的小写字母，以及字符 . 和 *。
# 保证每次出现字符 * 时，前面都匹配到有效的字符
#
#
#


# @lcpr-template-start


# @lcpr-template-end
# @lc code=start
class Solution:
    def isMatch(self, s: str, p: str) -> bool:
        m, n = len(s), len(p)
        # dp[i][j] 表示 s 的前 i 个字符与 p 的前 j 个字符能否完全匹配
        dp = [[False] * (n + 1) for _ in range(m + 1)]
        dp[0][0] = True

        for i in range(m + 1):
            for j in range(1, n + 1):
                if p[j - 1] == "*":
                    # '*' 匹配零个前面的字符（丢弃 "x*"），
                    # 或匹配一个前面的字符并继续（要求 s[i-1] 与 p[j-2] 匹配）
                    dp[i][j] = dp[i][j - 2] or (
                        i > 0
                        and dp[i - 1][j]
                        and (s[i - 1] == p[j - 2] or p[j - 2] == ".")
                    )
                elif i > 0 and (s[i - 1] == p[j - 1] or p[j - 1] == "."):
                    # 普通字符或 '.'：逐字符消耗 s 与 p
                    dp[i][j] = dp[i - 1][j - 1]

        return dp[m][n]


# @lc code=end


#
# @lcpr case=start
# "aa"\n"a"\n
# @lcpr case=end

# @lcpr case=start
# "aa"\n"a*"\n
# @lcpr case=end

# @lcpr case=start
# "ab"\n".*"\n
# @lcpr case=end

#
