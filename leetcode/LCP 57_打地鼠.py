#
# @lc app=leetcode.cn id=LCP 57 lang=python3
# @lcpr version=30204
#
# [LCP 57] 打地鼠
#
# https://leetcode.cn/problems/ZbAuEH/description/
#
# algorithms
# Hard (29.49%)
# Likes:    14
# Dislikes: 0
# Total Accepted:    2.9K
# Total Submissions: 9.9K
# Testcase Example:  '[[1,1,0],[2,0,1],[4,2,2]]'
#
# 欢迎各位勇者来到力扣城，本次试炼主题为「打地鼠」。
#
# ![middle_img_v2_d5d09656-0616-4a80-845e-ece461c5ba9g.png](https://pic.leetcode.cn/1650273183-nZIijm-middle_img_v2_d5d09656-0616-4a80-845e-ece461c5ba9g.png){:height="200px"}
# 勇者面前有一个大小为 `3*3` 的打地鼠游戏机，地鼠将随机出现在各个位置，`moles[i] = [t,x,y]` 表示在第 `t` 秒会有地鼠出现在
# `(x,y)` 位置上，并于第 `t+1` 秒该地鼠消失。
#
# 勇者有一把可敲打地鼠的锤子，初始时刻（即第 `0` 秒）锤子位于正中间的格子 `(1,1)`，锤子的使用规则如下：
# - 锤子每经过 `1` 秒可以往上、下、左、右中的一个方向移动一格，也可以不移动
# - 锤子只可敲击所在格子的地鼠，**敲击不耗时**
#
# 请返回勇者**最多**能够敲击多少只地鼠。
#
# **注意：**
# - 输入用例保证在相同时间相同位置最多仅有一只地鼠
#
#
# **示例 1：**
# >输入： `moles = [[1,1,0],[2,0,1],[4,2,2]]`
# >
# >输出： `2`
# >
# >解释：
# >第 0 秒，锤子位于 (1,1)
# >第 1 秒，锤子移动至 (1,0) 并敲击地鼠
# >第 2 秒，锤子移动至 (2,0)
# >第 3 秒，锤子移动至 (2,1)
# >第 4 秒，锤子移动至 (2,2) 并敲击地鼠
# >因此勇者最多可敲击 2 只地鼠
#
#
# **示例 2：**
# >输入：`moles = [[2,0,2],[5,2,0],[4,1,0],[1,2,1],[3,0,2]]`
# >
# >输出：`3`
# >
# >解释：
# >第 0 秒，锤子位于 (1,1)
# >第 1 秒，锤子移动至 (2,1) 并敲击地鼠
# >第 2 秒，锤子移动至 (1,1)
# >第 3 秒，锤子移动至 (1,0)
# >第 4 秒，锤子在 (1,0) 不移动并敲击地鼠
# >第 5 秒，锤子移动至 (2,0) 并敲击地鼠
# >因此勇者最多可敲击 3 只地鼠
#
#
# **示例 3：**
# >输入：`moles = [[0,1,0],[0,0,1]]`
# >
# >输出：`0`
# >
# >解释：
# >第 0 秒，锤子初始位于 (1,1)，此时并不能敲击 (1,0)、(0,1) 位置处的地鼠
#
#
# **提示：**
# + `1 <= moles.length <= 10^5`
# + `moles[i].length == 3`
# + `0 <= moles[i][0] <= 10^9`
# + `0 <= moles[i][1], moles[i][2] < 3`
#
#


# @lcpr-template-start
from typing import List


# @lcpr-template-end
# @lc code=start
class Solution:
    def getMaximumNumber(self, moles: List[List[int]]) -> int:
        """
        计算在 3×3 打地鼠游戏机上最多能敲击的地鼠数量。

        棋盘仅 3×3=9 个格子，锤子每秒可向上下左右移动一格或不动，敲击不耗时。
        地鼠在 t 秒出现于 (x,y)，于 t+1 秒消失。

        算法思路（动态规划）：
        - 按时间顺序处理所有地鼠出现的时间点。
        - dp[pos] 表示在当前时间点锤子位于 pos 时已敲击的最大地鼠数。
        - 相邻时间点之间的间隔 dt 决定了锤子可达的位置范围：
          若 dt >= 4（曼哈顿距离上限），则任意两格均可互达；
          若 dt < 4，则仅曼哈顿距离不超过 dt 的格子可达。
        - 初始时刻锤子位于 (1,1)，dp 初值为 0，其余不可达置为 -inf。
        """

        # 将坐标 (x, y) 编码为 0~8 的索引
        def encode(x: int, y: int) -> int:
            return x * 3 + y

        # 预计算 9 个格子两两之间的曼哈顿距离
        dist = [[0] * 9 for _ in range(9)]
        for i in range(9):
            x1, y1 = divmod(i, 3)
            for j in range(9):
                x2, y2 = divmod(j, 3)
                dist[i][j] = abs(x1 - x2) + abs(y1 - y2)

        # 按时间聚合地鼠出现位置（同一时间同一位置至多一只）
        moles_by_time: dict[int, set[int]] = {}
        for t, x, y in moles:
            pos = encode(x, y)
            if t not in moles_by_time:
                moles_by_time[t] = set()
            moles_by_time[t].add(pos)

        # 按时间升序处理
        sorted_times = sorted(moles_by_time.keys())

        # dp[p] = 当前时刻锤子位于 p 时已敲击的最大地鼠数
        NEG_INF = -(10**9)  # 足够小的值表示不可达
        dp = [NEG_INF] * 9
        dp[encode(1, 1)] = 0  # 第 0 秒锤子初始位置

        prev_time = 0

        for t in sorted_times:
            dt = t - prev_time
            mole_set = moles_by_time[t]

            if dt >= 4:
                # 间隔足够大，可从任意前一位置到达任意当前位置
                best = max(dp)
                if best == NEG_INF:
                    new_dp = [NEG_INF] * 9
                else:
                    new_dp = [best + (1 if p in mole_set else 0) for p in range(9)]
            else:
                new_dp = [NEG_INF] * 9
                for p in range(9):
                    best_prev = NEG_INF
                    for prev in range(9):
                        if dist[prev][p] <= dt and dp[prev] > best_prev:
                            best_prev = dp[prev]
                    if best_prev != NEG_INF:
                        new_dp[p] = best_prev + (1 if p in mole_set else 0)

            dp = new_dp
            prev_time = t

        return max(dp)


# @lc code=end


#
# @lcpr case=start
# [[1,1,0],[2,0,1],[4,2,2]]`>\n
# @lcpr case=end

# @lcpr case=start
# [[2,0,2],[5,2,0],[4,1,0],[1,2,1],[3,0,2]]`>\n
# @lcpr case=end

# @lcpr case=start
# [[0,1,0],[0,0,1]]`>\n
# @lcpr case=end

#
