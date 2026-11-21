#
# @lc app=leetcode.cn id=1140 lang=python3
# @lcpr version=30204
#
# [1140] 石子游戏 II
#
# https://leetcode.cn/problems/stone-game-ii/description/
#
# algorithms
# Medium (70.22%)
# Likes:    336
# Dislikes: 0
# Total Accepted:    33.6K
# Total Submissions: 47.4K
# Testcase Example:  '[2,7,9,4,4]'
#
# Alice 和 Bob 继续他们的石子游戏。许多堆石子 排成一行，每堆都有正整数颗石子 piles[i]。游戏以谁手中的石子最多来决出胜负。
#
# Alice 和 Bob 轮流进行，Alice 先开始。最初，M = 1。
#
# 在每个玩家的回合中，该玩家可以拿走剩下的 前 X 堆的所有石子，其中 1 <= X <= 2M。然后，令 M = max(M, X)。
#
# 游戏一直持续到所有石子都被拿走。
#
# 假设 Alice 和 Bob 都发挥出最佳水平，返回 Alice 可以得到的最大数量的石头。
#
#
#
# 示例 1：
#
# 输入：piles = [2,7,9,4,4]
# 输出：10
# 解释：如果一开始 Alice 取了一堆，Bob 取了两堆，然后 Alice 再取两堆。Alice 可以得到 2 + 4 + 4 = 10 堆。
# 如果 Alice 一开始拿走了两堆，那么 Bob 可以拿走剩下的三堆。在这种情况下，Alice 得到 2 + 7 = 9 堆。返回 10，因为它更大。
#
#
# 示例 2:
#
# 输入：piles = [1,2,3,4,5,100]
# 输出：104
#
#
#
#
# 提示：
#
#
# 1 <= piles.length <= 100
# 1 <= piles[i] <= 10^4
#
#
#


# @lcpr-template-start
from typing import List


# @lcpr-template-end
# @lc code=start
from functools import cache


class Solution:
    def stoneGameII(self, piles: List[int]) -> int:
        n = len(piles)

        # suffix[i] 表示 piles[i:] 的石子总数
        suffix = [0] * (n + 1)
        for i in range(n - 1, -1, -1):
            suffix[i] = suffix[i + 1] + piles[i]

        @cache
        def dfs(i: int, m: int) -> int:
            """从第 i 堆开始取、当前 M = m 时，当前行动玩家能获得的最大石子数。"""
            # 剩余石子不足 2m 堆时，可直接全部拿走
            if 2 * m >= n - i:
                return suffix[i]
            # 枚举本次拿走的堆数 x（1 <= x <= 2m）：
            # 拿完后剩余 suffix[i+x] 由对手以 M = max(m, x) 开始最优地取，
            # 当前玩家得到 suffix[i] - dfs(i + x, max(m, x))，取其中的最大值
            return max(suffix[i] - dfs(i + x, max(m, x)) for x in range(1, 2 * m + 1))

        # Alice 先手，初始 M = 1
        return dfs(0, 1)


# @lc code=end


#
# @lcpr case=start
# [2,7,9,4,4]\n
# @lcpr case=end

# @lcpr case=start
# [1,2,3,4,5,100]\n
# @lcpr case=end

#
