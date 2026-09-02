#
# @lc app=leetcode.cn id=3245 lang=python3
# @lcpr version=30204
#
# [3245] 交替组 III
#
# https://leetcode.cn/problems/alternating-groups-iii/description/
#
# algorithms
# Hard (26.26%)
# Likes:    14
# Dislikes: 0
# Total Accepted:    1K
# Total Submissions: 4K
# Testcase Example:  '[0,1,1,0,1]\n[[2,1,0],[1,4]]'
#
# 给你一个整数数组 colors 和一个二维整数数组 queries 。colors表示一个由红色和蓝色瓷砖组成的环，第 i 块瓷砖的颜色为
# colors[i] ：
#
#
# colors[i] == 0 表示第 i 块瓷砖的颜色是 红色 。
# colors[i] == 1 表示第 i 块瓷砖的颜色是 蓝色 。
#
#
# 环中连续若干块瓷砖的颜色如果是 交替 颜色（也就是说这组瓷砖中除了第一块和最后一块瓷砖以外，中间瓷砖的颜色与它 左边 和 右边
# 的颜色都不同），那么它被称为一个 交替组。
#
# 你需要处理两种类型的查询：
#
#
# queries[i] = [1, sizei]，确定大小为sizei的 交替组 的数量。
# queries[i] = [2, indexi, colori]，将colors[indexi]更改为colori。
#
#
# 返回数组 answer，数组中按顺序包含第一种类型查询的结果。
#
# 注意 ，由于 colors 表示一个 环 ，第一块 瓷砖和 最后一块 瓷砖是相邻的。
#
#
#
# 示例 1：
#
#
# 输入：colors = [0,1,1,0,1], queries = [[2,1,0],[1,4]]
#
# 输出：[2]
#
# 解释：
#
# 第一次查询：
#
# 将 colors[1] 改为 0。
#
#
#
# 第二次查询：
#
# 统计大小为 4 的交替组的数量：
#
#
#
#
# 示例 2：
#
#
# 输入：colors = [0,0,1,0,1,1], queries = [[1,3],[2,3,0],[1,5]]
#
# 输出：[2,0]
#
# 解释：
#
#
#
# 第一次查询：
#
# 统计大小为 3 的交替组的数量。
#
#
#
# 第二次查询：colors不变。
#
# 第三次查询：不存在大小为 5 的交替组。
#
#
#
#
# 提示：
#
#
# 4 <= colors.length <= 5 * 10^4
# 0 <= colors[i] <= 1
# 1 <= queries.length <= 5 * 10^4
# queries[i][0] == 1 或 queries[i][0] == 2
# 对于所有的i：
#
# queries[i][0] == 1： queries[i].length == 2, 3 <= queries[i][1] <=
# colors.length - 1
# queries[i][0] == 2： queries[i].length == 3, 0 <= queries[i][1] <=
# colors.length - 1, 0 <= queries[i][2] <= 1
#
#
#
#
#


# @lcpr-template-start
from typing import List


# @lcpr-template-end
# @lc code=start
class BIT:
    def __init__(self, n: int):
        self.n = n
        self.tree = [0] * (n + 2)

    def add(self, idx: int, delta: int) -> None:
        i = idx + 1
        limit = self.n + 1
        while i <= limit:
            self.tree[i] += delta
            i += i & -i

    def query(self, idx: int) -> int:
        if idx < 0:
            return 0
        i = idx + 1
        s = 0
        while i > 0:
            s += self.tree[i]
            i -= i & -i
        return s

    def range_query(self, l: int, r: int) -> int:
        if l > r:
            return 0
        return self.query(r) - self.query(l - 1)

    def kth(self, k: int) -> int:
        if k <= 0:
            return -1
        idx = 0
        bit_mask = 1 << (self.n.bit_length())
        limit = self.n + 1
        while bit_mask:
            nxt = idx + bit_mask
            if nxt <= limit and self.tree[nxt] < k:
                k -= self.tree[nxt]
                idx = nxt
            bit_mask >>= 1
        return idx


class Solution:
    def numberOfAlternatingGroups(
        self, colors: List[int], queries: List[List[int]]
    ) -> List[int]:
        n = len(colors)
        good = [0] * n
        for i in range(n):
            good[i] = 1 if colors[i] != colors[(i + 1) % n] else 0

        bit_breaks = BIT(n)
        for i in range(n):
            if good[i] == 0:
                bit_breaks.add(i, 1)

        bit_cnt = BIT(n + 1)
        bit_sum = BIT(n + 1)

        def add_block(length: int) -> None:
            bit_cnt.add(length, 1)
            bit_sum.add(length, length)

        def remove_block(length: int) -> None:
            bit_cnt.add(length, -1)
            bit_sum.add(length, -length)

        breaks = [i for i in range(n) if good[i] == 0]
        m = len(breaks)
        if m == 0:
            add_block(n)
        else:
            for i in range(m):
                cur = breaks[i]
                nxt = breaks[(i + 1) % m]
                length = (nxt - cur - 1) % n
                add_block(length)

        def add_break(p: int) -> None:
            total = bit_breaks.query(n - 1)
            if total == 0:
                remove_block(n)
                add_block(n - 1)
            else:
                cnt_before = bit_breaks.query(p - 1)
                if cnt_before > 0:
                    left = bit_breaks.kth(cnt_before)
                else:
                    left = bit_breaks.kth(total)
                if cnt_before < total:
                    right = bit_breaks.kth(cnt_before + 1)
                else:
                    right = bit_breaks.kth(1)

                old_len = (right - left - 1) % n
                remove_block(old_len)
                len1 = (p - left - 1) % n
                len2 = (right - p - 1) % n
                add_block(len1)
                add_block(len2)

            bit_breaks.add(p, 1)

        def remove_break(p: int) -> None:
            total = bit_breaks.query(n - 1)
            if total == 1:
                remove_block(n - 1)
                add_block(n)
            else:
                cnt = bit_breaks.query(p)
                if cnt > 1:
                    left = bit_breaks.kth(cnt - 1)
                else:
                    left = bit_breaks.kth(total)
                if cnt < total:
                    right = bit_breaks.kth(cnt + 1)
                else:
                    right = bit_breaks.kth(1)

                len1 = (p - left - 1) % n
                len2 = (right - p - 1) % n
                remove_block(len1)
                remove_block(len2)
                new_len = (right - left - 1) % n
                add_block(new_len)

            bit_breaks.add(p, -1)

        result: List[int] = []
        for q in queries:
            if q[0] == 1:
                k = q[1]
                if bit_breaks.query(n - 1) == 0:
                    result.append(n)
                else:
                    threshold = k - 1
                    if threshold > n:
                        result.append(0)
                    else:
                        cnt = bit_cnt.range_query(threshold, n)
                        total_len = bit_sum.range_query(threshold, n)
                        result.append(total_len - (k - 2) * cnt)
            else:
                _, idx, new_color = q
                if colors[idx] == new_color:
                    continue
                colors[idx] = new_color

                for pos in (idx, (idx - 1 + n) % n):
                    new_good = 1 if colors[pos] != colors[(pos + 1) % n] else 0
                    if good[pos] == new_good:
                        continue
                    if good[pos] == 0 and new_good == 1:
                        remove_break(pos)
                    else:
                        add_break(pos)
                    good[pos] = new_good

        return result


# @lc code=end


#
# @lcpr case=start
# [0,1,1,0,1]\n[[2,1,0],[1,4]]\n
# @lcpr case=end

# @lcpr case=start
# [0,0,1,0,1,1]\n[[1,3],[2,3,0],[1,5]]\n
# @lcpr case=end

#
