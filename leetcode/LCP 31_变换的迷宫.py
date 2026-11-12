#
# @lc app=leetcode.cn id=LCP 31 lang=python3
# @lcpr version=30204
#
# [LCP 31] 变换的迷宫
#
# https://leetcode.cn/problems/Db3wC1/description/
#
# algorithms
# Hard (31.07%)
# Likes:    39
# Dislikes: 0
# Total Accepted:    3.7K
# Total Submissions: 11.8K
# Testcase Example:  '[[".#.","#.."],["...",".#."],[".##",".#."],["..#",".#."]]'
#
# 某解密游戏中，有一个 N\*M 的迷宫，迷宫地形会随时间变化而改变，迷宫出口一直位于 `(n-1,m-1)` 位置。迷宫变化规律记录于 `maze`
# 中，`maze[i]` 表示 `i` 时刻迷宫的地形状态，`"."` 表示可通行空地，`"#"` 表示陷阱。
#
# 地形图初始状态记作 `maze[0]`，此时小力位于起点 `(0,0)`。此后每一时刻可选择往上、下、左、右其一方向走一步，或者停留在原地。
#
# 小力背包有以下两个魔法卷轴（卷轴使用一次后消失）：
# + 临时消除术：将指定位置在下一个时刻变为空地；
# + 永久消除术：将指定位置永久变为空地。
#
# 请判断在迷宫变化结束前（含最后时刻），小力能否在不经过任意陷阱的情况下到达迷宫出口呢？
#
# **注意： 输入数据保证起点和终点在所有时刻均为空地。**
#
# **示例 1：**
# >输入：`maze = [[".#.","#.."],["...",".#."],[".##",".#."],["..#",".#."]]`
# >
# >输出：`true`
# >
# >解释：
# ![maze.gif](https://pic.leetcode.cn/1615892239-SCIjyf-maze.gif)
#
#
# **示例 2：**
# >输入：`maze = [[".#.","..."],["...","..."]]`
# >
# >输出：`false`
# >
# >解释：由于时间不够，小力无法到达终点逃出迷宫。
#
# **示例 3：**
# >输入：`maze =
# [["...","...","..."],[".##","###","##."],[".##","###","##."],[".##","###","##."],[".##","###","##."],[".##","###","##."],[".##","###","##."]]`
# >
# >输出：`false`
# >
# >解释：由于道路不通，小力无法到达终点逃出迷宫。
#
# **提示：**
# - `1 <= maze.length <= 100`
# - `1 <= maze[i].length, maze[i][j].length <= 50`
# - `maze[i][j]` 仅包含 `"."`、`"#"`
#


# @lcpr-template-start
from collections import deque
from typing import List


# @lcpr-template-end
# @lc code=start
class Solution:
    def escapeMaze(self, maze: List[List[str]]) -> bool:
        # 整体思路：
        # 问题是一个"时空图"上的可达性问题，状态为 (时刻 t, 坐标 (x, y),
        # 两个卷轴的使用情况)。地形随时间变化，BFS 每层推进一个时刻，
        # 每一步可以移动一格或者停留，目标是任意时刻到达终点。
        #
        # 状态压缩的关键：临时消除术只影响"下一时刻"的指定位置，而小力
        # 每个时刻只会位于一个位置，因此卷轴必然作用于"下一时刻要进入的
        # 位置"，只需记录"是否已使用"。永久消除术则让被消除的位置从此
        # 之后一直为空地，似乎需要记录被消除的位置。但注意如下剪枝：
        # 如果一条可行路径在进入被永久消除的位置 p 后，又绕路回到 p，
        # 那么可以把两段之间的绕路替换为"停留在 p 等待"，停留期间 p 因
        # 被永久消除而始终为空地，路径依旧可行。反复应用该剪枝后，最优
        # 路径中 p 只会形成一段"连续停留区间"，离开后不再返回。因此在
        # 状态中只需要一个比特位记录"当前位置是否就是被永久消除的位置"，
        # 离开该位置后该比特位清零即可，无需记录 p 的具体坐标。
        #
        # 状态编码 s（低到高位）：
        #   bit0: 当前位置是否为被永久消除的位置（仅用永久卷轴进入时为 1）
        #   bit1: 永久卷轴是否已使用
        #   bit2: 临时卷轴是否已使用
        time_cnt = len(maze)
        rows, cols = len(maze[0]), len(maze[0][0])

        # visited[t][x][y][s] 使用一维 bytearray 压缩，索引为
        # ((x * cols + y) * 8 + s)，共 2^3 = 8 种卷轴状态
        visited = [bytearray(rows * cols * 8) for _ in range(time_cnt)]
        queue = deque()
        queue.append((0, 0, 0, 0))
        visited[0][0] = 1

        # 四个移动方向 + 停留
        dirs = ((1, 0), (-1, 0), (0, 1), (0, -1), (0, 0))

        while queue:
            t, x, y, s = queue.popleft()
            # 任意时刻到达终点即成功（迷宫变化结束前含最后时刻）
            if x == rows - 1 and y == cols - 1:
                return True
            if t == time_cnt - 1:
                continue

            temp_used = s >> 2
            perm_used = (s >> 1) & 1
            on_removed = s & 1
            nt = t + 1
            for dx, dy in dirs:
                nx, ny = x + dx, y + dy
                if not (0 <= nx < rows and 0 <= ny < cols):
                    continue
                if maze[nt][nx][ny] == ".":
                    # 下一时刻目标为空地：直接进入；只有停留时才会
                    # 保留"位于被永久消除位置"的标志，移动后清空
                    n_on_removed = 1 if (on_removed and dx == 0 and dy == 0) else 0
                    ns = n_on_removed | (perm_used << 1) | (temp_used << 2)
                elif dx == 0 and dy == 0 and on_removed:
                    # 目标是陷阱，但当前位置已被永久消除，可以原地停留
                    ns = s
                else:
                    # 目标是陷阱，可分别尝试消耗临时或永久卷轴
                    if temp_used == 0:
                        # 临时消除术：下一时刻该位置变为空地，此后恢复原状
                        ns = (perm_used << 1) | (1 << 2)
                        idx = (nx * cols + ny) * 8 + ns
                        if not visited[nt][idx]:
                            visited[nt][idx] = 1
                            queue.append((nt, nx, ny, ns))
                    if perm_used == 0:
                        # 永久消除术：该位置此后一直为空地
                        ns = 1 | (1 << 1) | (temp_used << 2)
                        idx = (nx * cols + ny) * 8 + ns
                        if not visited[nt][idx]:
                            visited[nt][idx] = 1
                            queue.append((nt, nx, ny, ns))
                    continue
                idx = (nx * cols + ny) * 8 + ns
                if not visited[nt][idx]:
                    visited[nt][idx] = 1
                    queue.append((nt, nx, ny, ns))
        return False


# @lc code=end


#
# @lcpr case=start
# [[".#.","#.."],["...",".#."],[".##",".#."],["..#",".#."]]`>\n
# @lcpr case=end

# @lcpr case=start
# [[".#.","..."],["...","..."]]`>\n
# @lcpr case=end

# @lcpr case=start
# [["...","...","..."],[".##","###","##."],[".##","###","##."],[".##","###","##."],[".##","###","##."],[".##","###","##."],[".##","###","##."]]`>\n
# @lcpr case=end

#
