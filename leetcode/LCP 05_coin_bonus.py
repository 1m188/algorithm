#
# @lc app=leetcode.cn id=LCP 05 lang=python3
# @lcpr version=30204
#
# [LCP 05] 发 LeetCoin
#
# https://leetcode.cn/problems/coin-bonus/description/
#
# algorithms
# Hard (24.21%)
# Likes:    74
# Dislikes: 0
# Total Accepted:    3.9K
# Total Submissions: 15.9K
# Testcase Example:  '6\n' +
#  '[[1, 2], [1, 6], [2, 3], [2, 5], [1, 4]]\n' +
#  '[[1, 1, 500], [2, 2, 50], [3, 1], [2, 6, 15], [3, 1]]'
#
# 力扣决定给一个刷题团队发LeetCoin作为奖励。同时，为了监控给大家发了多少LeetCoin，力扣有时候也会进行查询。
#
#
#
# 该刷题团队的管理模式可以用一棵树表示：
#
#
# 团队只有一个负责人，编号为1。除了该负责人外，每个人有且仅有一个领导（负责人没有领导）；
# 不存在循环管理的情况，如A管理B，B管理C，C管理A。
#
#
#
#
# 力扣想进行的操作有以下三种：
#
#
# 给团队的一个成员（也可以是负责人）发一定数量的LeetCoin；
# 给团队的一个成员（也可以是负责人），以及他/她管理的所有人（即他/她的下属、他/她下属的下属，……），发一定数量的LeetCoin；
# 查询某一个成员（也可以是负责人），以及他/她管理的所有人被发到的LeetCoin之和。
#
#
#
#
# 输入：
#
#
# N表示团队成员的个数（编号为1～N，负责人为1）；
# leadership是大小为(N - 1) * 2的二维数组，其中每个元素[a, b]代表b是a的下属；
# operations是一个长度为Q的二维数组，代表以时间排序的操作，格式如下：
#
# operations[i][0] = 1:
# 代表第一种操作，operations[i][1]代表成员的编号，operations[i][2]代表LeetCoin的数量；
# operations[i][0] = 2:
# 代表第二种操作，operations[i][1]代表成员的编号，operations[i][2]代表LeetCoin的数量；
# operations[i][0] = 3: 代表第三种操作，operations[i][1]代表成员的编号；
#
#
#
#
# 输出：
#
# 返回一个数组，数组里是每次查询的返回值（发LeetCoin的操作不需要任何返回值）。由于发的LeetCoin很多，请把每次查询的结果模1e9+7
# (1000000007)。
#
#
#
# 示例 1：
#
# 输入：N = 6, leadership = [[1, 2], [1, 6], [2, 3], [2, 5], [1, 4]], operations =
# [[1, 1, 500], [2, 2, 50], [3, 1], [2, 6, 15], [3, 1]]
# 输出：[650, 665]
# 解释：团队的管理关系见下图。
# 第一次查询时，每个成员得到的LeetCoin的数量分别为（按编号顺序）：500, 50, 50, 0, 50, 0;
# 第二次查询时，每个成员得到的LeetCoin的数量分别为（按编号顺序）：500, 50, 50, 0, 50, 15.
#
#
#
#
#
# 限制：
#
#
# 1 <= N <= 50000
# 1 <= Q <= 50000
# operations[i][0] != 3 时，1 <= operations[i][2] <= 5000
#
#
#


# @lcpr-template-start
from typing import List


# @lcpr-template-end
# @lc code=start
class BIT:
    """树状数组，用于维护差分信息"""

    def __init__(self, n: int):
        self.n = n
        self.t = [0] * (n + 2)

    def add(self, i: int, v: int) -> None:
        n, t = self.n, self.t
        while i <= n:
            t[i] += v
            i += i & -i

    def sum(self, i: int) -> int:
        res = 0
        t = self.t
        while i > 0:
            res += t[i]
            i -= i & -i
        return res


class Solution:
    def bonus(
        self, n: int, leadership: List[List[int]], operations: List[List[int]]
    ) -> List[int]:
        MOD = 1_000_000_007

        # 建图
        g = [[] for _ in range(n + 1)]
        for a, b in leadership:
            g[a].append(b)

        # 欧拉序（DFS 序），子树映射为 [tin, tout] 区间
        tin = [0] * (n + 1)
        tout = [0] * (n + 1)
        timer = 0
        stack = [1]
        while stack:
            v = stack.pop()
            if v > 0:
                timer += 1
                tin[v] = timer
                stack.append(~v)  # 退出标记
                for c in g[v]:
                    stack.append(c)
            else:
                tout[~v] = timer

        # 两个 BIT 实现区间加 + 区间和
        bit1 = BIT(n)
        bit2 = BIT(n)

        def range_add(l: int, r: int, v: int) -> None:
            bit1.add(l, v)
            bit1.add(r + 1, -v)
            bit2.add(l, v * l)
            bit2.add(r + 1, -v * (r + 1))

        def pref_sum(x: int) -> int:
            return (x + 1) * bit1.sum(x) - bit2.sum(x)

        def range_sum(l: int, r: int) -> int:
            return pref_sum(r) - pref_sum(l - 1)

        ans = []
        for op in operations:
            node = op[1]
            l = tin[node]
            if op[0] == 1:
                range_add(l, l, op[2])
            elif op[0] == 2:
                range_add(l, tout[node], op[2])
            else:
                ans.append(range_sum(l, tout[node]) % MOD)

        return ans


# @lc code=end


#
# @lcpr case=start
# 3: 代表第三种操作，operations[i][1]代表成员的编号；\n
# @lcpr case=end

# @lcpr case=start
# 6\n[[1, 2], [1, 6], [2, 3], [2, 5], [1, 4]]\n[[1, 1, 500], [2, 2, 50], [3, 1], [2, 6,15], [3, 1]]\n
# @lcpr case=end

#
