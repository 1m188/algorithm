#
# @lc app=leetcode.cn id=LCP 09 lang=python3
# @lcpr version=30204
#
# [LCP 09] 最小跳跃次数
#
# https://leetcode.cn/problems/zui-xiao-tiao-yue-ci-shu/description/
#
# algorithms
# Hard (32.83%)
# Likes:    103
# Dislikes: 0
# Total Accepted:    13.3K
# Total Submissions: 40.5K
# Testcase Example:  '[2,5,1,1,1,1]'
#
# 为了给刷题的同学一些奖励，力扣团队引入了一个弹簧游戏机。游戏机由 N 个特殊弹簧排成一排，编号为 0 到 N-1。初始有一个小球在编号 0
# 的弹簧处。若小球在编号为 i 的弹簧处，通过按动弹簧，可以选择把小球向右弹射 jump[i] 的距离，或者向左弹射到任意左侧弹簧的位置。也就是说，在编号为
# i 弹簧处按动弹簧，小球可以弹向 0 到 i-1 中任意弹簧或者 i+jump[i] 的弹簧（若 i+jump[i]>=N
# ，则表示小球弹出了机器）。小球位于编号 0 处的弹簧时不能再向左弹。
#
# 为了获得奖励，你需要将小球弹出机器。请求出最少需要按动多少次弹簧，可以将小球从编号 0 弹簧弹出整个机器，即向右越过编号 N-1 的弹簧。
#
# 示例 1：
#
#
# 输入：jump = [2, 5, 1, 1, 1, 1]
#
# 输出：3
#
# 解释：小 Z 最少需要按动 3 次弹簧，小球依次到达的顺序为 0 -> 2 -> 1 -> 6，最终小球弹出了机器。
#
#
# 限制：
#
#
# 1 <= jump.length <= 10^6
# 1 <= jump[i] <= 10000
#
#
#


# @lcpr-template-start
from typing import List


# @lcpr-template-end
# @lc code=start
class Solution:
    def minJump(self, jump: List[int]) -> int:
        n = len(jump)
        # 并查集：parent[x] 表示 x 之后第一个未被访问的位置（n 为哨兵）
        parent = list(range(n + 1))

        def find(x: int) -> int:
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        # BFS 求最少按动次数，dist[i] 为到达位置 i 的步数
        dist = [0] * n
        q = [0]
        head = 0
        parent[0] = find(1)  # 位置 0 已访问
        while head < len(q):
            i = q[head]
            head += 1
            # 向右弹出：越过 N-1 即完成
            j = i + jump[i]
            if j >= n:
                return dist[i] + 1
            if dist[j] == 0:
                dist[j] = dist[i] + 1
                q.append(j)
                parent[j] = find(j + 1)
            # 向左可跳到任意未访问的左侧位置，批量入队（每个位置仅处理一次）
            x = find(0)
            while x < i:
                dist[x] = dist[i] + 1
                q.append(x)
                parent[x] = find(x + 1)
                x = parent[x]
        # 从 0 一直向右跳必然越界，此处理论上不可达，仅为兜底
        return -1


# @lc code=end


#
# @lcpr case=start
# [2, 5, 1, 1, 1, 1]\n
# @lcpr case=end

#
