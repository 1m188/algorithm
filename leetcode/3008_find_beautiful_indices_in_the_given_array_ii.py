#
# @lc app=leetcode.cn id=3008 lang=python3
# @lcpr version=30204
#
# [3008] 找出数组中的美丽下标 II
#
# https://leetcode.cn/problems/find-beautiful-indices-in-the-given-array-ii/description/
#
# algorithms
# Hard (31.62%)
# Likes:    13
# Dislikes: 0
# Total Accepted:    4.9K
# Total Submissions: 15.6K
# Testcase Example:  '"isawsquirrelnearmysquirrelhouseohmy"\n"my"\n"squirrel"\n15'
#
# 给你一个下标从 0 开始的字符串 s 、字符串 a 、字符串 b 和一个整数 k 。
#
# 如果下标 i 满足以下条件，则认为它是一个 美丽下标 ：
#
#
# 0 <= i <= s.length - a.length
# s[i..(i + a.length - 1)] == a
# 存在下标 j 使得：
#
# 0 <= j <= s.length - b.length
# s[j..(j + b.length - 1)] == b
# |j - i| <= k
#
#
#
#
# 以数组形式按 从小到大排序 返回美丽下标。
#
#
#
# 示例 1：
#
# 输入：s = "isawsquirrelnearmysquirrelhouseohmy", a = "my", b = "squirrel", k =
# 15
# 输出：[16,33]
# 解释：存在 2 个美丽下标：[16,33]。
# - 下标 16 是美丽下标，因为 s[16..17] == "my" ，且存在下标 4 ，满足 s[4..11] == "squirrel" 且 |16
# - 4| <= 15 。
# - 下标 33 是美丽下标，因为 s[33..34] == "my" ，且存在下标 18 ，满足 s[18..25] == "squirrel" 且
# |33 - 18| <= 15 。
# 因此返回 [16,33] 作为结果。
#
# 示例 2：
#
# 输入：s = "abcd", a = "a", b = "a", k = 4
# 输出：[0]
# 解释：存在 1 个美丽下标：[0]。
# - 下标 0 是美丽下标，因为 s[0..0] == "a" ，且存在下标 0 ，满足 s[0..0] == "a" 且 |0 - 0| <= 4 。
# 因此返回 [0] 作为结果。
#
#
#
# 提示：
#
#
# 1 <= k <= s.length <= 5 * 10^5
# 1 <= a.length, b.length <= 5 * 10^5
# s、a、和 b 只包含小写英文字母。
#
#
#


# @lcpr-template-start
from typing import List


# @lcpr-template-end
# @lc code=start
class Solution:
    def beautifulIndices(self, s: str, a: str, b: str, k: int) -> List[int]:
        """
        找出所有满足条件的"美丽下标"：s 中以 i 开头的子串匹配 a，且存在以 j 开头的子串
        匹配 b 使得 |i - j| <= k。

        整体思路：KMP + 双指针
        1. 使用 KMP 算法分别找出 a 和 b 在 s 中的所有出现位置 pos_a、pos_b
        2. 对每个 pos_a[i]，使用双指针在 pos_b 中寻找距离 ≤ k 的匹配：
           维护指针 ptr 指向 pos_b 中第一个 ≥ pos_a[i]-k 的位置，
           检查该位置是否 ≤ pos_a[i]+k，若是则 i 为美丽下标。

        时间复杂度：O(|s| + |a| + |b|)（KMP 搜索 + 双指针遍历）
        空间复杂度：O(|a| + |b| + 结果规模)
        """

        def kmp_search(text: str, pattern: str) -> List[int]:
            """KMP 算法，返回 pattern 在 text 中所有出现的位置"""
            if not pattern:
                return []
            m = len(pattern)

            # 构建 LPS（最长公共前后缀）数组
            lps = [0] * m
            length = 0
            i = 1
            while i < m:
                if pattern[i] == pattern[length]:
                    length += 1
                    lps[i] = length
                    i += 1
                elif length != 0:
                    length = lps[length - 1]
                else:
                    lps[i] = 0
                    i += 1

            # 在 text 中搜索 pattern
            result = []
            i = 0
            j = 0
            n = len(text)
            while i < n:
                if text[i] == pattern[j]:
                    i += 1
                    j += 1
                    if j == m:
                        result.append(i - j)
                        j = lps[j - 1]
                elif j != 0:
                    j = lps[j - 1]
                else:
                    i += 1
            return result

        pos_a = kmp_search(s, a)
        pos_b = kmp_search(s, b)

        if not pos_a or not pos_b:
            return []

        result = []
        ptr = 0
        len_b = len(pos_b)

        for i in pos_a:
            # 跳过所有在 i - k 之前的 b 出现位置
            while ptr < len_b and pos_b[ptr] < i - k:
                ptr += 1
            # 检查最近的 b 出现位置是否在范围内
            if ptr < len_b and pos_b[ptr] <= i + k:
                result.append(i)

        return result


# @lc code=end


#
# @lcpr case=start
# "isawsquirrelnearmysquirrelhouseohmy"\n"my"\n"squirrel"\n15\n
# @lcpr case=end

# @lcpr case=start
# "abcd"\n"a"\n"a"\n4\n
# @lcpr case=end

#
