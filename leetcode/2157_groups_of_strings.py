#
# @lc app=leetcode.cn id=2157 lang=python3
# @lcpr version=30204
#
# [2157] 字符串分组
#
# https://leetcode.cn/problems/groups-of-strings/description/
#
# algorithms
# Hard (32.96%)
# Likes:    54
# Dislikes: 0
# Total Accepted:    4.7K
# Total Submissions: 14.4K
# Testcase Example:  '["a","b","ab","cde"]'
#
# 给你一个下标从 0 开始的字符串数组 words 。每个字符串都只包含 小写英文字母 。words 中任意一个子串中，每个字母都至多只出现一次。
#
# 如果通过以下操作之一，我们可以从 s1 的字母集合得到 s2 的字母集合，那么我们称这两个字符串为 关联的 ：
#
#
# 往 s1 的字母集合中添加一个字母。
# 从 s1 的字母集合中删去一个字母。
# 将 s1 中的一个字母替换成另外任意一个字母（也可以替换为这个字母本身）。
#
#
# 数组 words 可以分为一个或者多个无交集的 组 。如果一个字符串与另一个字符串关联，那么它们应当属于同一个组。
#
# 注意，你需要确保分好组后，一个组内的任一字符串与其他组的字符串都不关联。可以证明在这个条件下，分组方案是唯一的。
#
# 请你返回一个长度为 2 的数组 ans ：
#
#
# ans[0] 是 words 分组后的 总组数 。
# ans[1] 是字符串数目最多的组所包含的字符串数目。
#
#
#
#
# 示例 1：
#
# 输入：words = ["a","b","ab","cde"]
# 输出：[2,3]
# 解释：
# - words[0] 可以得到 words[1] （将 'a' 替换为 'b'）和 words[2] （添加 'b'）。所以 words[0] 与
# words[1] 和 words[2] 关联。
# - words[1] 可以得到 words[0] （将 'b' 替换为 'a'）和 words[2] （添加 'a'）。所以 words[1] 与
# words[0] 和 words[2] 关联。
# - words[2] 可以得到 words[0] （删去 'b'）和 words[1] （删去 'a'）。所以 words[2] 与 words[0] 和
# words[1] 关联。
# - words[3] 与 words 中其他字符串都不关联。
# 所以，words 可以分成 2 个组 ["a","b","ab"] 和 ["cde"] 。最大的组大小为 3 。
#
#
# 示例 2：
#
# 输入：words = ["a","ab","abc"]
# 输出：[1,3]
# 解释：
# - words[0] 与 words[1] 关联。
# - words[1] 与 words[0] 和 words[2] 关联。
# - words[2] 与 words[1] 关联。
# 由于所有字符串与其他字符串都关联，所以它们全部在同一个组内。
# 所以最大的组大小为 3 。
#
#
#
#
# 提示：
#
#
# 1 <= words.length <= 2 * 10^4
# 1 <= words[i].length <= 26
# words[i] 只包含小写英文字母。
# words[i] 中每个字母最多只出现一次。
#
#
#


# @lcpr-template-start
from typing import List
from collections import Counter

# @lcpr-template-end
# @lc code=start


class Solution:
    def groupStrings(self, words: List[str]) -> List[int]:
        # 每个单词编码为 26 位掩码，cnt 统计各掩码出现次数（重复单词计入组大小）
        cnt = Counter(sum(1 << (ord(c) - 97) for c in w) for w in words)
        masks = list(cnt)

        # 并查集：size 累计组内单词总数（含重复）
        parent = list(range(len(masks)))
        size = list(cnt.values())

        def find(x: int) -> int:
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        def union(a: int, b: int) -> None:
            ra, rb = find(a), find(b)
            if ra != rb:
                if size[ra] < size[rb]:
                    ra, rb = rb, ra
                parent[rb] = ra
                size[ra] += size[rb]

        idx = {m: i for i, m in enumerate(masks)}

        # 对每个掩码枚举所有"一次操作"可达的邻居，存在则合并
        for i, m in enumerate(masks):
            # 添加一个字母
            for b in range(26):
                nb = m | (1 << b)
                if nb != m and nb in idx:
                    union(i, idx[nb])
            # 删除一个字母
            for b in range(26):
                if m & (1 << b):
                    nb = m ^ (1 << b)
                    if nb in idx:
                        union(i, idx[nb])
            # 替换一个字母：先删 x 再加 y
            for x in range(26):
                if m & (1 << x):
                    m2 = m ^ (1 << x)
                    for y in range(26):
                        if not (m2 & (1 << y)):
                            nb = m2 | (1 << y)
                            if nb in idx:
                                union(i, idx[nb])

        roots = {find(i) for i in range(len(masks))}
        return [len(roots), max(size[r] for r in roots)]


# @lc code=end


#
# @lcpr case=start
# ["a","b","ab","cde"]\n
# @lcpr case=end

# @lcpr case=start
# ["a","ab","abc"]\n
# @lcpr case=end

#
