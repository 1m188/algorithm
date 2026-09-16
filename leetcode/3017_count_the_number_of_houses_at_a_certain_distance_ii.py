#
# @lc app=leetcode.cn id=3017 lang=python3
# @lcpr version=30204
#
# [3017] 按距离统计房屋对数目 II
#
# https://leetcode.cn/problems/count-the-number-of-houses-at-a-certain-distance-ii/description/
#
# algorithms
# Hard (28.09%)
# Likes:    11
# Dislikes: 0
# Total Accepted:    2.2K
# Total Submissions: 7.7K
# Testcase Example:  '3\n1\n3'
#
# 给你三个 正整数 n 、x 和 y 。
#
# 在城市中，存在编号从 1 到 n 的房屋，由 n 条街道相连。对所有 1 <= i < n ，都存在一条街道连接编号为 i 的房屋与编号为 i + 1
# 的房屋。另存在一条街道连接编号为 x 的房屋与编号为 y 的房屋。
#
# 对于每个 k（1 <= k <= n），你需要找出所有满足要求的 房屋对 [house1, house2] ，即从 house1 到 house2
# 需要经过的 最少 街道数为 k 。
#
# 返回一个下标从 1 开始且长度为 n 的数组 result ，其中 result[k] 表示所有满足要求的房屋对的数量，即从一个房屋到另一个房屋需要经过的
# 最少 街道数为 k 。
#
# 注意，x 与 y 可以 相等 。
#
#
#
# 示例 1：
#
# 输入：n = 3, x = 1, y = 3
# 输出：[6,0,0]
# 解释：让我们检视每个房屋对
# - 对于房屋对 (1, 2)，可以直接从房屋 1 到房屋 2。
# - 对于房屋对 (2, 1)，可以直接从房屋 2 到房屋 1。
# - 对于房屋对 (1, 3)，可以直接从房屋 1 到房屋 3。
# - 对于房屋对 (3, 1)，可以直接从房屋 3 到房屋 1。
# - 对于房屋对 (2, 3)，可以直接从房屋 2 到房屋 3。
# - 对于房屋对 (3, 2)，可以直接从房屋 3 到房屋 2。
#
#
# 示例 2：
#
# 输入：n = 5, x = 2, y = 4
# 输出：[10,8,2,0,0]
# 解释：对于每个距离 k ，满足要求的房屋对如下：
# - 对于 k == 1，满足要求的房屋对有 (1, 2), (2, 1), (2, 3), (3, 2), (2, 4), (4, 2), (3, 4),
# (4, 3), (4, 5), 以及 (5, 4)。
# - 对于 k == 2，满足要求的房屋对有 (1, 3), (3, 1), (1, 4), (4, 1), (2, 5), (5, 2), (3, 5),
# 以及 (5, 3)。
# - 对于 k == 3，满足要求的房屋对有 (1, 5)，以及 (5, 1) 。
# - 对于 k == 4 和 k == 5，不存在满足要求的房屋对。
#
#
# 示例 3：
#
# 输入：n = 4, x = 1, y = 1
# 输出：[6,4,2,0]
# 解释：对于每个距离 k ，满足要求的房屋对如下：
# - 对于 k == 1，满足要求的房屋对有 (1, 2), (2, 1), (2, 3), (3, 2), (3, 4), 以及 (4, 3)。
# - 对于 k == 2，满足要求的房屋对有 (1, 3), (3, 1), (2, 4), 以及 (4, 2)。
# - 对于 k == 3，满足要求的房屋对有 (1, 4), 以及 (4, 1)。
# - 对于 k == 4，不存在满足要求的房屋对。
#
#
#
#
# 提示：
#
#
# 2 <= n <= 10^5
# 1 <= x, y <= n
#
#
#


# @lcpr-template-start
from typing import List


# @lcpr-template-end
# @lc code=start
class Solution:
    def countOfPairs(self, n: int, x: int, y: int) -> List[int]:
        # 保证 x <= y，方便后续处理
        if x > y:
            x, y = y, x

        # 差分数组，1-indexed，多开一位防止越界
        diff = [0] * (n + 2)

        def add_range(l: int, r: int, val: int) -> None:
            """在差分数组的 [l, r] 区间（1-indexed，闭区间）加上 val"""
            if l > r:
                return
            diff[l] += val
            diff[r + 1] -= val

        # 特殊情况：x == y，没有额外边，就是一条直线
        if x == y:
            for k in range(1, n):
                add_range(k, k, 2 * (n - k))
        else:
            left = x - 1  # 左侧尾巴长度
            right = n - y  # 右侧尾巴长度
            L = y - x + 1  # 环的长度（节点数 = 边数）

            # ========== 情况 1：两个节点都在左侧尾巴 [1, x-1] ==========
            for d in range(1, left):
                add_range(d, d, 2 * (left - d))

            # ========== 情况 2：两个节点都在右侧尾巴 [y+1, n] ==========
            for d in range(1, right):
                add_range(d, d, 2 * (right - d))

            # ========== 情况 3：两个节点都在环上 [x, y] ==========
            # 环上距离为 min(|i-j|, L - |i-j|)
            for d in range(1, (L - 1) // 2 + 1):
                add_range(d, d, 2 * L)  # 每个节点在该距离有 2 个邻居，共 L 个节点
            if L % 2 == 0:
                add_range(L // 2, L // 2, L)  # 环的对径点，每个节点有 1 个

            # ========== 情况 4：左侧尾巴 ↔ 环上节点 ==========
            if left > 0:
                # 环上节点到 x 的环上距离 cd = min(|j-x|, L - |j-x|)
                for cd in range(0, L // 2 + 1):
                    if cd == 0:
                        cnt = 1  # 只有 j = x 距离为 0
                    elif cd * 2 < L:
                        cnt = 2  # 两侧各一个节点
                    elif cd * 2 == L:
                        cnt = 1  # 对径点
                    else:
                        continue

                    # 距离 = (x - i) + cd，i 从 1 到 left
                    # (x-i) 范围 [1, left]，总距离范围 [1+cd, left+cd]
                    add_range(1 + cd, left + cd, 2 * cnt)

            # ========== 情况 5：环上节点 ↔ 右侧尾巴 ==========
            if right > 0:
                # 对称：环上节点 i 到 y 的环上距离 cd = min(|y-i|, L - |y-i|)
                for cd in range(0, L // 2 + 1):
                    if cd == 0:
                        cnt = 1
                    elif cd * 2 < L:
                        cnt = 2
                    elif cd * 2 == L:
                        cnt = 1
                    else:
                        continue

                    # 距离 = cd + (j - y)，j 从 y+1 到 n
                    add_range(1 + cd, right + cd, 2 * cnt)

            # ========== 情况 6：左侧尾巴 ↔ 右侧尾巴 ==========
            if left > 0 and right > 0:
                # 距离 = (x - i) + 1 + (j - y)
                # 令 a = x-i ∈ [1, left], b = j-y ∈ [1, right]
                # 距离 d = a + 1 + b，即 a + b = d - 1
                # 对于每个 d，计算满足条件的 (a, b) 对数
                for d in range(3, left + right + 2):
                    a_min = max(1, d - 1 - right)
                    a_max = min(left, d - 2)
                    if a_min <= a_max:
                        cnt = a_max - a_min + 1
                        add_range(d, d, 2 * cnt)

        # 由差分数组构建结果
        res = [0] * n
        cur = 0
        for k in range(1, n + 1):
            cur += diff[k]
            res[k - 1] = cur

        return res


# @lc code=end


#
# @lcpr case=start
# 3\n1\n3\n
# @lcpr case=end

# @lcpr case=start
# 5\n2\n4\n
# @lcpr case=end

# @lcpr case=start
# 4\n1\n1\n
# @lcpr case=end

#
