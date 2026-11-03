#
# @lc app=leetcode.cn id=LCP 42 lang=python3
# @lcpr version=30204
#
# [LCP 42] 玩具套圈
#
# https://leetcode.cn/problems/vFjcfV/description/
#
# algorithms
# Hard (30.15%)
# Likes:    18
# Dislikes: 0
# Total Accepted:    3.2K
# Total Submissions: 10.7K
# Testcase Example:  '[[1,3,2],[4,3,1]]\n[[1,0],[3,3],[0,0],[3,4]]\n4'
#
# 「力扣挑战赛」场地外，小力组织了一个套玩具的游戏。所有的玩具摆在平地上，`toys[i]` 以 `[xi,yi,ri]` 的形式记录了第 `i`
# 个玩具的坐标 `(xi,yi)` 和半径 `ri`。小扣试玩了一下，他扔了若干个半径均为 `r` 的圈，`circles[j]` 记录了第 `j`
# 个圈的坐标 `(xj,yj)`。套圈的规则如下：
# - 若一个玩具被某个圈完整覆盖了（即玩具的任意部分均在圈内或者圈上），则该玩具被套中。
# - 若一个玩具被多个圈同时套中，最终仅计算为套中一个玩具
#
# 请帮助小扣计算，他成功套中了多少玩具。
#
# **注意：**
# - 输入数据保证任意两个玩具的圆心不会重合，但玩具之间可能存在重叠。
#
#
# **示例 1：**
#
# > 输入：`toys = [[3,3,1],[3,2,1]], circles = [[4,3]], r = 2`
# >
# > 输出：`1`
# >
# > 解释： 如图所示，仅套中一个玩具
# ![image.png](https://pic.leetcode.cn/1629194140-ydKiGF-image.png)
#
#
# **示例 2：**
#
# > 输入：`toys = [[1,3,2],[4,3,1],[7,1,2]], circles = [[1,0],[3,3]], r = 4`
# >
# > 输出：`2`
# >
# > 解释： 如图所示，套中两个玩具
#
# ![image.png](https://pic.leetcode.cn/1629194157-RiOAuy-image.png){:width="400px"}
#
#
#
# **提示：**
# - `1 <= toys.length <= 10^4`
# - `0 <= toys[i][0], toys[i][1] <= 10^9`
# - `1 <= circles.length <= 10^4`
# - `0 <= circles[i][0], circles[i][1] <= 10^9`
# - `1 <= toys[i][2], r <= 10`
#
#


# @lcpr-template-start
from typing import List


# @lcpr-template-end
# @lc code=start
class Solution:
    def circleGame(self, toys: List[List[int]], circles: List[List[int]], r: int) -> int:
        """
        解题思路：
            玩具被圈套中的条件：圆心距离 + 玩具半径 <= 圈半径 r。
            即玩具圆心 (xt, yt) 距离圈圆心 (xc, yc) 不超过 d = r - rt。

            关键观察：r 和 rt 均 ≤ 10，故有效距离 d ≤ 9，搜索邻域极小。

            算法：
                1. 将所有圈圆心存入哈希集合 O(C)。
                2. 预计算每种 d (0 ~ r) 下的整数偏移列表 offsets[d]，
                   即所有满足 dx^2 + dy^2 <= d^2 的整数对 (dx, dy)。
                3. 对每个玩具，若 r >= rt，枚举 offsets[r - rt] 中所有偏移，
                   检查 (xt + dx, yt + dy) 是否在圈集合中。
                   若存在则计数并跳出。
        """
        circle_set = {(x, y) for x, y in circles}

        # 预计算偏移量：offsets[d] 包含所有满足 dx^2 + dy^2 <= d^2 的整数 (dx, dy)
        offsets = [[] for _ in range(r + 1)]
        for d in range(r + 1):
            d2 = d * d
            cur = []
            for dx in range(-d, d + 1):
                for dy in range(-d, d + 1):
                    if dx * dx + dy * dy <= d2:
                        cur.append((dx, dy))
            offsets[d] = cur

        ans = 0
        for xt, yt, rt in toys:
            d = r - rt
            if d < 0:
                continue
            for dx, dy in offsets[d]:
                if (xt + dx, yt + dy) in circle_set:
                    ans += 1
                    break

        return ans


# @lc code=end


#
# @lcpr case=start
# [[3,3,1],[3,2,1]]\n[[4,3]]\n2`>\n
# @lcpr case=end

# @lcpr case=start
# [[1,3,2],[4,3,1],[7,1,2]]\n[[1,0],[3,3]]\n4`>\n
# @lcpr case=end

#
