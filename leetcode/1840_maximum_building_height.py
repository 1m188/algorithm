#
# @lc app=leetcode.cn id=1840 lang=python3
# @lcpr version=30204
#
# [1840] 最高建筑高度
#
# https://leetcode.cn/problems/maximum-building-height/description/
#
# algorithms
# Hard (41.91%)
# Likes:    68
# Dislikes: 0
# Total Accepted:    6.1K
# Total Submissions: 12.7K
# Testcase Example:  '5\n[[2,1],[4,1]]'
#
# 在一座城市里，你需要建 n 栋新的建筑。这些新的建筑会从 1 到 n 编号排成一列。
#
# 这座城市对这些新建筑有一些规定：
#
#
# 每栋建筑的高度必须是一个非负整数。
# 第一栋建筑的高度 必须 是 0 。
# 任意两栋相邻建筑的高度差 不能超过  1 。
#
#
# 除此以外，某些建筑还有额外的最高高度限制。这些限制会以二维整数数组 restrictions 的形式给出，其中 restrictions[i] =
# [idi, maxHeighti] ，表示建筑 idi 的高度 不能超过 maxHeighti 。
#
# 题目保证每栋建筑在 restrictions 中 至多出现一次 ，同时建筑 1 不会 出现在 restrictions 中。
#
# 请你返回 最高 建筑能达到的 最高高度 。
#
#
#
# 示例 1：
#
# 输入：n = 5, restrictions = [[2,1],[4,1]]
# 输出：2
# 解释：上图中的绿色区域为每栋建筑被允许的最高高度。
# 我们可以使建筑高度分别为 [0,1,2,1,2] ，最高建筑的高度为 2 。
#
# 示例 2：
#
# 输入：n = 6, restrictions = []
# 输出：5
# 解释：上图中的绿色区域为每栋建筑被允许的最高高度。
# 我们可以使建筑高度分别为 [0,1,2,3,4,5] ，最高建筑的高度为 5 。
#
#
# 示例 3：
#
# 输入：n = 10, restrictions = [[5,3],[2,5],[7,4],[10,3]]
# 输出：5
# 解释：上图中的绿色区域为每栋建筑被允许的最高高度。
# 我们可以使建筑高度分别为 [0,1,2,3,3,4,4,5,4,3] ，最高建筑的高度为 5 。
#
#
#
#
# 提示：
#
#
# 2 <= n <= 10^9
# 0 <= restrictions.length <= min(n - 1, 10^5)
# 2 <= idi <= n
# idi 是 唯一的 。
# 0 <= maxHeighti <= 10^9
#
#
#


# @lcpr-template-start
from typing import List


# @lcpr-template-end
# @lc code=start
class Solution:
    def maxBuilding(self, n: int, restrictions: List[List[int]]) -> int:
        """
        计算在给定约束下最高建筑能达到的最高高度。

        算法思路：
        1. 将建筑 1 的高度限制 0 加入限制列表，并按建筑编号排序。
        2. 从左到右传播：每座受限建筑的高度不能超过左侧受限建筑高度 +
           距离。
        3. 从右到左传播：每座受限建筑的高度不能超过右侧受限建筑高度 +
           距离。
        4. 经过两次传播后，每座受限建筑的高度为其最紧上界。
        5. 对于任意两座相邻受限建筑之间的建筑，其最高可达高度为
           (间距 + 左侧高度 + 右侧高度) // 2。
        6. 同时考虑最后一座受限建筑到第 n 栋建筑之间的上升空间。
        7. 返回全局最大值。
        """
        # 将建筑 1 的隐含限制 [1, 0] 加入列表
        restrictions.append([1, 0])
        # 按建筑编号升序排列
        restrictions.sort(key=lambda x: x[0])

        # 获取受限建筑的数量
        m = len(restrictions)

        # 从左到右传播：第 i 栋受限建筑的高度不能超过
        # 第 i-1 栋受限建筑高度 + 两栋建筑之间的距离
        for i in range(1, m):
            prev_id, prev_h = restrictions[i - 1]
            cur_id = restrictions[i][0]
            cur_h = restrictions[i][1]
            # 从左侧受限建筑以每步 +1 的速度上升所能达到的高度
            restrictions[i][1] = min(cur_h, prev_h + (cur_id - prev_id))

        # 从右到左传播：第 i 栋受限建筑的高度不能超过
        # 第 i+1 栋受限建筑高度 + 两栋建筑之间的距离
        for i in range(m - 2, -1, -1):
            next_id, next_h = restrictions[i + 1]
            cur_id = restrictions[i][0]
            cur_h = restrictions[i][1]
            # 从右侧受限建筑以每步 +1 的速度上升所能达到的高度
            restrictions[i][1] = min(cur_h, next_h + (next_id - cur_id))

        # 计算全局最大高度
        answer = 0

        # 遍历每对相邻受限建筑之间的区间，计算最大可达高度
        for i in range(1, m):
            id_a, h_a = restrictions[i - 1]
            id_b, h_b = restrictions[i]
            distance = id_b - id_a
            # 在两栋受限建筑之间，通过先上后下的方式可以形成的最大高度：
            # 设峰值高度为 H，则上升步数为 (H - h_a)，下降步数为 (H - h_b)，
            # 总步数不超过间距 distance，即 2H - h_a - h_b <= distance，
            # 解得 H <= (distance + h_a + h_b) / 2，取整即为整数除法
            peak = (distance + h_a + h_b) // 2
            answer = max(answer, peak)

        # 考虑最后一座受限建筑到第 n 栋建筑之间的区间
        last_id, last_h = restrictions[-1]
        answer = max(answer, last_h + (n - last_id))

        return answer


# @lc code=end


#
# @lcpr case=start
# 5\n[[2,1],[4,1]]\n
# @lcpr case=end

# @lcpr case=start
# 6\n[]\n
# @lcpr case=end

# @lcpr case=start
# 10\n[[5,3],[2,5],[7,4],[10,3]]\n
# @lcpr case=end

#
