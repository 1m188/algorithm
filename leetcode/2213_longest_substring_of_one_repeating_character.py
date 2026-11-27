#
# @lc app=leetcode.cn id=2213 lang=python3
# @lcpr version=30204
#
# [2213] 由单个字符重复的最长子字符串
#
# https://leetcode.cn/problems/longest-substring-of-one-repeating-character/description/
#
# algorithms
# Hard (44.46%)
# Likes:    51
# Dislikes: 0
# Total Accepted:    6.9K
# Total Submissions: 13.8K
# Testcase Example:  '"babacc"\n"bcb"\n[1,3,3]'
#
# 给你一个下标从 0 开始的字符串 s 。另给你一个下标从 0 开始、长度为 k 的字符串 queryCharacters ，一个下标从 0 开始、长度也是
# k 的整数 下标 数组 queryIndices ，这两个都用来描述 k 个查询。
#
# 第 i 个查询会将 s 中位于下标 queryIndices[i] 的字符更新为 queryCharacters[i] 。
#
# 返回一个长度为 k 的数组 lengths ，其中 lengths[i] 是在执行第 i 个查询 之后 s 中仅由 单个字符重复 组成的 最长子字符串 的
# 长度 。
#
#
#
# 示例 1：
#
# 输入：s = "babacc", queryCharacters = "bcb", queryIndices = [1,3,3]
# 输出：[3,3,4]
# 解释：
# - 第 1 次查询更新后 s = "bbbacc" 。由单个字符重复组成的最长子字符串是 "bbb" ，长度为 3 。
# - 第 2 次查询更新后 s = "bbbccc" 。由单个字符重复组成的最长子字符串是 "bbb" 或 "ccc"，长度为 3 。
# - 第 3 次查询更新后 s = "bbbbcc" 。由单个字符重复组成的最长子字符串是 "bbbb" ，长度为 4 。
# 因此，返回 [3,3,4] 。
#
# 示例 2：
#
# 输入：s = "abyzz", queryCharacters = "aa", queryIndices = [2,1]
# 输出：[2,3]
# 解释：
# - 第 1 次查询更新后 s = "abazz" 。由单个字符重复组成的最长子字符串是 "zz" ，长度为 2 。
# - 第 2 次查询更新后 s = "aaazz" 。由单个字符重复组成的最长子字符串是 "aaa" ，长度为 3 。
# 因此，返回 [2,3] 。
#
#
#
#
# 提示：
#
#
# 1 <= s.length <= 10^5
# s 由小写英文字母组成
# k == queryCharacters.length == queryIndices.length
# 1 <= k <= 10^5
# queryCharacters 由小写英文字母组成
# 0 <= queryIndices[i] < s.length
#
#
#

from typing import List


# @lc code=start
class Solution:
    def longestRepeating(
        self, s: str, queryCharacters: str, queryIndices: List[int]
    ) -> List[int]:
        n = len(s)
        # 迭代式线段树：每个节点维护区间左/右端字符、从左/右端起的最长连续
        # 相同字符长度、区间内最长连续长度，以及区间的有效长度
        size = 1
        while size < n:
            size <<= 1
        lch = [""] * (2 * size)
        rch = [""] * (2 * size)
        lmax = [0] * (2 * size)
        rmax = [0] * (2 * size)
        best = [0] * (2 * size)
        length = [0] * (2 * size)

        # 叶子初始化（size 的末尾空闲部分视为空区间）
        for i, ch in enumerate(s):
            p = size + i
            lch[p] = rch[p] = ch
            lmax[p] = rmax[p] = best[p] = length[p] = 1

        # 用左右孩子合并当前节点
        def pull(p: int) -> None:
            l, r = p * 2, p * 2 + 1
            if length[l] == 0:
                lch[p], rch[p] = lch[r], rch[r]
                lmax[p], rmax[p], best[p] = lmax[r], rmax[r], best[r]
            elif length[r] == 0:
                lch[p], rch[p] = lch[l], rch[l]
                lmax[p], rmax[p], best[p] = lmax[l], rmax[l], best[l]
            else:
                lch[p], rch[p] = lch[l], rch[r]
                connect = rch[l] == lch[r]
                # 左区间整体相同且与右区间左端字符一致时，左连续可向右延伸
                lmax[p] = lmax[l] + (lmax[l] == length[l] and connect) * lmax[r]
                rmax[p] = rmax[r] + (rmax[r] == length[r] and connect) * rmax[l]
                best[p] = max(best[l], best[r], connect * (rmax[l] + lmax[r]))

        for p in range(size - 1, 0, -1):
            length[p] = length[p * 2] + length[p * 2 + 1]
            pull(p)

        ans = []
        for ch, idx in zip(queryCharacters, queryIndices):
            # 单点修改后沿路径向上合并
            p = size + idx
            lch[p] = rch[p] = ch
            p >>= 1
            while p:
                pull(p)
                p >>= 1
            ans.append(best[1])
        return ans


# @lc code=end


#
# @lcpr case=start
# "babacc"\n"bcb"\n[1,3,3]\n
# @lcpr case=end

# @lcpr case=start
# "abyzz"\n"aa"\n[2,1]\n
# @lcpr case=end

#
