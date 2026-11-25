#
# @lc app=leetcode.cn id=2508 lang=python3
# @lcpr version=30204
#
# [2508] 添加边使所有节点度数都为偶数
#
# https://leetcode.cn/problems/add-edges-to-make-degrees-of-all-nodes-even/description/
#
# algorithms
# Hard (32.83%)
# Likes:    28
# Dislikes: 0
# Total Accepted:    5.1K
# Total Submissions: 15.5K
# Testcase Example:  '5\n[[1,2],[2,3],[3,4],[4,2],[1,4],[2,5]]'
#
# 给你一个有 n 个节点的 无向 图，节点编号为 1 到 n 。再给你整数 n 和一个二维整数数组 edges ，其中 edges[i] = [ai,
# bi] 表示节点 ai 和 bi 之间有一条边。图不一定连通。
#
# 你可以给图中添加 至多 两条额外的边（也可以一条边都不添加），使得图中没有重边也没有自环。
#
# 如果添加额外的边后，可以使得图中所有点的度数都是偶数，返回 true ，否则返回 false 。
#
# 点的度数是连接一个点的边的数目。
#
#
#
# 示例 1：
#
#
#
# 输入：n = 5, edges = [[1,2],[2,3],[3,4],[4,2],[1,4],[2,5]]
# 输出：true
# 解释：上图展示了添加一条边的合法方案。
# 最终图中每个节点都连接偶数条边。
#
#
# 示例 2：
#
#
#
# 输入：n = 4, edges = [[1,2],[3,4]]
# 输出：true
# 解释：上图展示了添加两条边的合法方案。
#
# 示例 3：
#
#
#
# 输入：n = 4, edges = [[1,2],[1,3],[1,4]]
# 输出：false
# 解释：无法添加至多 2 条边得到一个符合要求的图。
#
#
#
# 提示：
#
#
# 3 <= n <= 10^5
# 2 <= edges.length <= 10^5
# edges[i].length == 2
# 1 <= ai, bi <= n
# ai != bi
# 图中不会有重边
#
#
#


# @lcpr-template-start
from typing import List


# @lcpr-template-end
# @lc code=start
class Solution:
    def isPossible(self, n: int, edges: List[List[int]]) -> bool:
        # 邻接表，set 便于 O(1) 判断边是否存在
        adj = [set() for _ in range(n + 1)]
        for u, v in edges:
            adj[u].add(v)
            adj[v].add(u)

        # 加一条边 (u, v) 会翻转 u、v 两点的度数奇偶性，
        # 因此只需处理初始度数为奇数的点
        odd = [i for i in range(1, n + 1) if len(adj[i]) % 2 == 1]

        if len(odd) == 0:
            return True
        if len(odd) == 2:
            a, b = odd
            # 一条边直接连 a、b 即可修复
            if b not in adj[a]:
                return True
            # (a, b) 已存在，改为加 (a, x) 和 (b, x)：a、b 各翻转一次，
            # x 翻转两次保持偶数度，要求 x 与 a、b 均无边
            for x in range(1, n + 1):
                if x != a and x != b and x not in adj[a] and x not in adj[b]:
                    return True
            return False
        if len(odd) == 4:
            a, b, c, d = odd
            # 两条边把四个奇度点分成两对，三种配对方式，
            # 任一配对的两条边都尚未存在即可
            return (
                (b not in adj[a] and d not in adj[c])
                or (c not in adj[a] and d not in adj[b])
                or (d not in adj[a] and c not in adj[b])
            )
        # 奇数个奇度点不可能（握手定理），多于 4 个则 2 条边不够
        return False


# @lc code=end


#
# @lcpr case=start
# 5\n[[1,2],[2,3],[3,4],[4,2],[1,4],[2,5]]\n
# @lcpr case=end

# @lcpr case=start
# 4\n[[1,2],[3,4]]\n
# @lcpr case=end

# @lcpr case=start
# 4\n[[1,2],[1,3],[1,4]]\n
# @lcpr case=end

#
