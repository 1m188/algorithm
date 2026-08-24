#
# @lc app=leetcode.cn id=LCP 59 lang=python3
# @lcpr version=30204
#
# [LCP 59] 搭桥过河
#
# https://leetcode.cn/problems/NfY1m5/description/
#
# algorithms
# Hard (28.07%)
# Likes:    14
# Dislikes: 0
# Total Accepted:    669
# Total Submissions: 2.4K
# Testcase Example:  '10\n[[1,2],[4,7],[8,9]]'
#
# 欢迎各位勇者来到力扣城，本次试炼主题为「搭桥过河」。
#
# 勇者面前有一段长度为 `num` 的河流，河流可以划分为若干河道。每条河道上恰有一块浮木，`wood[i]` 记录了第 `i`
# 条河道上的浮木初始的覆盖范围。
#
# - 当且仅当浮木与相邻河道的浮木覆盖范围有重叠时，勇者才可以在两条浮木间移动
# - 勇者 **仅能在岸上** 通过花费一点「自然之力」，使任意一条浮木沿着河流移动一个单位距离
#
# 请问勇者跨越这条河流，最少需要花费多少「自然之力」。
#
#
# **示例 1：**
# > 输入： `num = 10, wood = [[1,2],[4,7],[8,9]]`
# > 输出： `3`
# > 解释：如下图所示，
# > 将 [1,2] 浮木移动至 [3,4]，花费 2「自然之力」，
# > 将 [8,9] 浮木移动至 [7,8]，花费 1「自然之力」，
# > 此时勇者可以顺着 [3,4]->[4,7]->[7,8] 跨越河流，
# > 因此，勇者最少需要花费 3 点「自然之力」跨越这条河流
# ![wood
# (2).gif](https://pic.leetcode.cn/1648196478-ophADL-wood%20\(2\).gif){:width=650px}
#
#
# **示例 2：**
# > 输入： `num = 10, wood = [[1,5],[1,1],[10,10],[6,7],[7,8]]`
# > 输出： `10`
# > 解释：
# > 将 [1,5] 浮木移动至 [2,6]，花费 1「自然之力」，
# > 将 [1,1] 浮木移动至 [6,6]，花费 5「自然之力」，
# > 将 [10,10] 浮木移动至 [6,6]，花费 4「自然之力」，
# > 此时勇者可以顺着 [2,6]->[6,6]->[6,6]->[6,7]->[7,8] 跨越河流，
# > 因此，勇者最少需要花费 10 点「自然之力」跨越这条河流
#
#
# **示例 3：**
# > 输入： `num = 5, wood = [[1,2],[2,4]]`
# > 输出： `0`
# > 解释：勇者不需要移动浮木，仍可以跨越这条河流
#
# **提示:**
# - `1 <= num <= 10^9`
# - `1 <= wood.length <= 10^5`
# - `wood[i].length == 2`
# - `1 <= wood[i][0] <= wood[i][1] <= num`
#
#
#


# @lcpr-template-start
from typing import List


# @lcpr-template-end
# @lc code=start
class Solution:
    def buildBridge(self, num: int, wood: List[List[int]]) -> int:
        import heapq

        n = len(wood)
        # L: 大根堆，通过存入负值用 Python 小根堆模拟
        # R: 小根堆
        L: list[int] = []  # 存储 -(x - add_L)
        R: list[int] = []  # 存储  (x - add_R)
        add_L = 0
        add_R = 0
        ans = 0

        # 加入 |x_0|：第一块浮木移动的代价
        heapq.heappush(L, 0)  # -(0 - 0)
        heapq.heappush(R, 0)  # (0 - 0)

        for i in range(n - 1):
            l1, r1 = wood[i]
            l2, r2 = wood[i + 1]
            # 约束: a <= x_i - x_{i+1} <= b
            a = l2 - r1  # 下界
            b = r2 - l1  # 上界

            # 操作1: 施加区间最小值约束 g(x) = min_{y ∈ [x+a, x+b]} f(y)
            add_L -= b
            add_R -= a

            # 操作2: 加入 |x_{i+1}| 的代价
            heapq.heappush(L, add_L)  # -(0 - add_L) = add_L
            heapq.heappush(R, -add_R)  # (0 - add_R) = -add_R

            # 重平衡: 确保 L 最大实际值 <= R 最小实际值
            while L and (-L[0] + add_L) > (R[0] + add_R):
                l_actual = -heapq.heappop(L) + add_L
                r_actual = heapq.heappop(R) + add_R
                ans += l_actual - r_actual
                heapq.heappush(L, -(r_actual - add_L))
                heapq.heappush(R, l_actual - add_R)

        return ans


# @lc code=end


#
# @lcpr case=start
# 10\n[[1,2],[4,7],[8,9]]`\n
# @lcpr case=end

# @lcpr case=start
# 10\n[[1,5],[1,1],[10,10],[6,7],[7,8]]`\n
# @lcpr case=end

# @lcpr case=start
# 5\n[[1,2],[2,4]]`\n
# @lcpr case=end

#
