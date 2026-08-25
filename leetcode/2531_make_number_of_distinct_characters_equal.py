#
# @lc app=leetcode.cn id=2531 lang=python3
# @lcpr version=30204
#
# [2531] 使字符串中不同字符的数目相等
#
# https://leetcode.cn/problems/make-number-of-distinct-characters-equal/description/
#
# algorithms
# Medium (30.76%)
# Likes:    33
# Dislikes: 0
# Total Accepted:    7.1K
# Total Submissions: 23K
# Testcase Example:  '"ac"\n"b"'
#
# 给你两个下标从 0 开始的字符串 word1 和 word2 。
#
# 一次 移动 由以下两个步骤组成：
#
#
# 选中两个下标 i 和 j ，分别满足 0 <= i < word1.length 和 0 <= j < word2.length ，
# 交换 word1[i] 和 word2[j] 。
#
#
# 如果可以通过 恰好一次 移动，使 word1 和 word2 中不同字符的数目相等，则返回 true ；否则，返回 false 。
#
#
#
# 示例 1：
#
# 输入：word1 = "ac", word2 = "b"
# 输出：false
# 解释：交换任何一组下标都会导致第一个字符串中有 2 个不同的字符，而在第二个字符串中只有 1 个不同字符。
#
#
# 示例 2：
#
# 输入：word1 = "abcc", word2 = "aab"
# 输出：true
# 解释：交换第一个字符串的下标 2 和第二个字符串的下标 0 。之后得到 word1 = "abac" 和 word2 = "cab" ，各有 3
# 个不同字符。
#
#
# 示例 3：
#
# 输入：word1 = "abcde", word2 = "fghij"
# 输出：true
# 解释：无论交换哪一组下标，两个字符串中都会有 5 个不同字符。
#
#
#
# 提示：
#
#
# 1 <= word1.length, word2.length <= 10^5
# word1 和 word2 仅由小写英文字母组成。
#
#
#


# @lcpr-template-start


# @lcpr-template-end
# @lc code=start
class Solution:
    def isItPossible(self, word1: str, word2: str) -> bool:
        # 统计两个字符串中各字符的频率
        cnt1 = [0] * 26
        cnt2 = [0] * 26
        for ch in word1:
            cnt1[ord(ch) - 97] += 1
        for ch in word2:
            cnt2[ord(ch) - 97] += 1

        # 初始不同字符数
        d1 = sum(1 for v in cnt1 if v > 0)
        d2 = sum(1 for v in cnt2 if v > 0)

        # 枚举所有可能的交换字符对 (a in word1, b in word2)
        for a in range(26):
            if cnt1[a] == 0:
                continue
            for b in range(26):
                if cnt2[b] == 0:
                    continue

                if a == b:
                    # 交换相同字符，distinct count 不变
                    if d1 == d2:
                        return True
                else:
                    # word1 失去 a，获得 b
                    delta1 = (cnt1[b] == 0) - (cnt1[a] == 1)
                    # word2 失去 b，获得 a
                    delta2 = (cnt2[a] == 0) - (cnt2[b] == 1)
                    if d1 + delta1 == d2 + delta2:
                        return True

        return False


# @lc code=end


#
# @lcpr case=start
# "ac"\n"b"\n
# @lcpr case=end

# @lcpr case=start
# "abcc"\n"aab"\n
# @lcpr case=end

# @lcpr case=start
# "abcde"\n"fghij"\n
# @lcpr case=end

#
