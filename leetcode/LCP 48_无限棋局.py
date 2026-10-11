#
# @lc app=leetcode.cn id=LCP 48 lang=python3
# @lcpr version=30204
#
# [LCP 48] 无限棋局
#
# https://leetcode.cn/problems/fsa7oZ/description/
#
# algorithms
# Hard (28.92%)
# Likes:    12
# Dislikes: 0
# Total Accepted:    1.4K
# Total Submissions: 4.9K
# Testcase Example:  '[[0,0,1],[1,1,1],[2,2,0]]'
#
# 小力正在通过残局练习来备战「力扣挑战赛」中的「五子棋」项目，他想请你能帮他预测当前残局的输赢情况。棋盘中的棋子分布信息记录于二维数组 `pieces`
# 中，其中 `pieces[i] = [x,y,color]` 表示第 `i` 枚棋子的横坐标为 `x`，纵坐标为 `y`，棋子颜色为
# `color`(`0` 表示黑棋，`1` 表示白棋)。假如黑棋先行，并且黑棋和白棋都按最优策略落子，请你求出当前棋局在三步（按 **黑、白、黑**
# 的落子顺序）之内的输赢情况（三步之内先构成同行、列或对角线连续同颜色的至少 5 颗即为获胜）：
# - 黑棋胜, 请返回 `"Black"`
# - 白棋胜, 请返回 `"White"`
# - 仍无胜者, 请返回 `"None"`
#
# **注意：**
# - 和传统的五子棋项目不同，「力扣挑战赛」中的「五子棋」项目 **不存在边界限制**，即可在 **任意位置** 落子；
# - 黑棋和白棋均按 3 步内的输赢情况进行最优策略的选择
# - 测试数据保证所给棋局目前无胜者；
# - 测试数据保证不会存在坐标一样的棋子。
#
# **示例 1：**
# > 输入：
# > `pieces = [[0,0,1],[1,1,1],[2,2,0]]`
# >
# > 输出：`"None"`
# >
# > 解释：无论黑、白棋以何种方式落子，三步以内都不会产生胜者。
#
# **示例 2：**
# > 输入：
# > `pieces =
# [[1,2,1],[1,4,1],[1,5,1],[2,1,0],[2,3,0],[2,4,0],[3,2,1],[3,4,0],[4,2,1],[5,2,1]]`
# >
# > 输出：`"Black"`
# >
# > 解释：三步之内黑棋必胜，以下是一种可能的落子情况：
#
# >![902b87df29998b1c181146c8fdb3a4b6.gif](https://pic.leetcode.cn/1629800639-KabOfY-902b87df29998b1c181146c8fdb3a4b6.gif){:width="300px"}
#
#
#
# **提示：**
# - `0 <= pieces.length <= 1000`
# - `pieces[i].length = 3`
# - `-10^9 <= pieces[i][0], pieces[i][1] <=10^9`
# - `0 <= pieces[i][2] <=1`
#
#


# @lcpr-template-start
from typing import List


# @lcpr-template-end
# @lc code=start
class Solution:
    def gobang(self, pieces: List[List[int]]) -> str:
        """
        预测三步之内（黑、白、黑）五子棋残局的输赢情况。

        算法思路：
        棋局无边界，仅有三步，利用「一子双杀」和「直接获胜」分析胜负：
        1. 若黑棋存在一步直接连五的落子点 → 黑胜。
        2. 若黑棋存在一步落子后形成至少两处独立杀点（且白棋无法在下一步直接获胜）
           → 黑棋第三步必胜 → 黑胜。
        3. 若以上皆不成立，检查白棋在原棋局中是否已有至少两处独立杀点，
           若是则无论黑棋第一步如何走，白棋均可在第二步获胜 → 白胜。
        4. 否则无胜者。
        """

        # 方向向量：水平、垂直、主对角线、反对角线
        DIRECTIONS = [(1, 0), (0, 1), (1, 1), (1, -1)]

        # 存储黑棋(0)和白棋(1)的坐标集合
        black_set = {(x, y) for x, y, c in pieces if c == 0}
        white_set = {(x, y) for x, y, c in pieces if c == 1}

        # ------------------------------------------------------------------
        # 辅助函数：获取一方在给定棋盘状态下的所有获胜位置
        # （即放置一枚该方棋子即可形成五连的空位）
        # ------------------------------------------------------------------
        def get_all_winning_positions(
            my_set: set[tuple[int, int]], other_set: set[tuple[int, int]]
        ) -> set[tuple[int, int]]:
            winners: set[tuple[int, int]] = set()
            for x, y in my_set:
                for dx, dy in DIRECTIONS:
                    # 枚举包含 (x,y) 的长度为 5 的所有可能窗口
                    for start in range(-4, 1):
                        my_cnt = 0
                        other_cnt = 0
                        empty_pos = None
                        for k in range(5):
                            px = x + dx * (start + k)
                            py = y + dy * (start + k)
                            if (px, py) in my_set:
                                my_cnt += 1
                            elif (px, py) in other_set:
                                other_cnt += 1
                                break  # 被对手棋子阻挡，该窗口无效
                            else:
                                if empty_pos is not None:
                                    # 存在两个及以上空位，无法一步获胜
                                    other_cnt = 1
                                    break
                                empty_pos = (px, py)
                        else:
                            if my_cnt == 4 and other_cnt == 0 and empty_pos is not None:
                                winners.add(empty_pos)
            return winners

        # ------------------------------------------------------------------
        # 辅助函数：获取在 pos 处落子后新增的获胜位置
        # my_set / other_set 为落子前的集合，pos 为刚落下的棋子
        # ------------------------------------------------------------------
        def get_new_winning_positions(
            pos: tuple[int, int],
            my_set: set[tuple[int, int]],
            other_set: set[tuple[int, int]],
        ) -> set[tuple[int, int]]:
            x, y = pos
            winners: set[tuple[int, int]] = set()
            for dx, dy in DIRECTIONS:
                for start in range(-4, 1):
                    my_cnt = 0
                    other_cnt = 0
                    empty_pos = None
                    for k in range(5):
                        px = x + dx * (start + k)
                        py = y + dy * (start + k)
                        # 将 pos 视为己方棋子
                        if (px, py) in my_set or (px, py) == pos:
                            my_cnt += 1
                        elif (px, py) in other_set:
                            other_cnt += 1
                            break
                        else:
                            if empty_pos is not None:
                                other_cnt = 1
                                break
                            empty_pos = (px, py)
                    else:
                        if my_cnt == 4 and other_cnt == 0 and empty_pos is not None:
                            winners.add(empty_pos)
            return winners

        # ------------------------------------------------------------------
        # 预计算原棋局中黑白双方的获胜位置
        # ------------------------------------------------------------------
        black_winners = get_all_winning_positions(black_set, white_set)
        white_winners = get_all_winning_positions(white_set, black_set)

        # 第一步：检查黑棋是否可直接获胜
        if black_winners:
            return "Black"

        # ------------------------------------------------------------------
        # 生成候选落子位置：所有与已有棋子距离不超过 4 的空位
        # ------------------------------------------------------------------
        candidates: set[tuple[int, int]] = set()
        for x, y in black_set | white_set:
            for dx, dy in DIRECTIONS:
                for k in range(-4, 5):
                    nx, ny = x + dx * k, y + dy * k
                    if (nx, ny) not in black_set and (nx, ny) not in white_set:
                        candidates.add((nx, ny))

        # 第二步：检查黑棋是否可在第三步获胜（一子双杀）
        for p1 in candidates:
            # 若黑棋下在 p1 后白棋有直接获胜点，则该落子对黑棋不利
            if white_winners - {p1}:
                continue

            # 获取黑棋在 p1 落子后新增的获胜位置
            new_black = get_new_winning_positions(p1, black_set, white_set)
            # 原获胜位置中被 p1 占据的需移除（此处 black_winners 为空，但保留完整性）
            existing = black_winners - {p1}
            total_black = existing | new_black

            if len(total_black) >= 2:
                return "Black"

        # 第三步：检查白棋是否可在第二步直接获胜
        # 白棋在原棋局中至少有两处独立获胜点，黑棋一步无法全部阻挡
        if len(white_winners) >= 2:
            return "White"

        return "None"


# @lc code=end


#
# @lcpr case=start
# [[0,0,1],[1,1,1],[2,2,0]]`>\n
# @lcpr case=end

# @lcpr case=start
# [[1,2,1],[1,4,1],[1,5,1],[2,1,0],[2,3,0],[2,4,0],[3,2,1],[3,4,0],[4,2,1],[5,2,1]]`>\n
# @lcpr case=end

#
