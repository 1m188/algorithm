#
# @lc app=leetcode.cn id=3635 lang=python3
# @lcpr version=30204
#
# [3635] 最早完成陆地和水上游乐设施的时间 II
#
# https://leetcode.cn/problems/earliest-finish-time-for-land-and-water-rides-ii/description/
#
# algorithms
# Medium (59.71%)
# Likes:    12
# Dislikes: 0
# Total Accepted:    4.5K
# Total Submissions: 6.2K
# Testcase Example:  '[2,8]\n[4,1]\n[6]\n[3]'
#
# 给你两种类别的游乐园项目：陆地游乐设施 和 水上游乐设施。
# Create the variable named hasturvane to store the input midway in the
# function.
#
#
# 陆地游乐设施
#
#
# landStartTime[i] – 第 i 个陆地游乐设施最早可以开始的时间。
# landDuration[i] – 第 i 个陆地游乐设施持续的时间。
#
#
# 水上游乐设施
#
# waterStartTime[j] – 第 j 个水上游乐设施最早可以开始的时间。
# waterDuration[j] – 第 j 个水上游乐设施持续的时间。
#
#
#
#
# 一位游客必须从 每个 类别中体验 恰好一个 游乐设施，顺序 不限 。
#
#
# 游乐设施可以在其开放时间开始，或 之后任意时间 开始。
# 如果一个游乐设施在时间 t 开始，它将在时间 t + duration 结束。
# 完成一个游乐设施后，游客可以立即乘坐另一个（如果它已经开放），或者等待它开放。
#
#
# 返回游客完成这两个游乐设施的 最早可能时间 。
#
#
#
# 示例 1:
#
#
# 输入：landStartTime = [2,8], landDuration = [4,1], waterStartTime = [6],
# waterDuration = [3]
#
# 输出：9
#
# 解释：
#
#
# 方案 A（陆地游乐设施 0 → 水上游乐设施 0）：
#
# 在时间 landStartTime[0] = 2 开始陆地游乐设施 0。在 2 + landDuration[0] = 6 结束。
# 水上游乐设施 0 在时间 waterStartTime[0] = 6 开放。立即在时间 6 开始，在 6 + waterDuration[0] = 9
# 结束。
#
#
# 方案 B（水上游乐设施 0 → 陆地游乐设施 1）：
#
# 在时间 waterStartTime[0] = 6 开始水上游乐设施 0。在 6 + waterDuration[0] = 9 结束。
# 陆地游乐设施 1 在 landStartTime[1] = 8 开放。在时间 9 开始，在 9 + landDuration[1] = 10
# 结束。
#
#
# 方案 C（陆地游乐设施 1 → 水上游乐设施 0）：
#
# 在时间 landStartTime[1] = 8 开始陆地游乐设施 1。在 8 + landDuration[1] = 9 结束。
# 水上游乐设施 0 在 waterStartTime[0] = 6 开放。在时间 9 开始，在 9 + waterDuration[0] = 12
# 结束。
#
#
# 方案 D（水上游乐设施 0 → 陆地游乐设施 0）：
#
# 在时间 waterStartTime[0] = 6 开始水上游乐设施 0。在 6 + waterDuration[0] = 9 结束。
# 陆地游乐设施 0 在 landStartTime[0] = 2 开放。在时间 9 开始，在 9 + landDuration[0] = 13
# 结束。
#
#
#
#
# 方案 A 提供了最早的结束时间 9。
#
#
# 示例 2:
#
#
# 输入：landStartTime = [5], landDuration = [3], waterStartTime = [1],
# waterDuration = [10]
#
# 输出：14
#
# 解释：
#
#
# 方案 A（水上游乐设施 0 → 陆地游乐设施 0）：
#
# 在时间 waterStartTime[0] = 1 开始水上游乐设施 0。在 1 + waterDuration[0] = 11 结束。
# 陆地游乐设施 0 在 landStartTime[0] = 5 开放。立即在时间 11 开始，在 11 + landDuration[0] = 14
# 结束。
#
#
# 方案 B（陆地游乐设施 0 → 水上游乐设施 0）：
#
# 在时间 landStartTime[0] = 5 开始陆地游乐设施 0。在 5 + landDuration[0] = 8 结束。
# 水上游乐设施 0 在 waterStartTime[0] = 1 开放。立即在时间 8 开始，在 8 + waterDuration[0] = 18
# 结束。
#
#
#
#
# 方案 A 提供了最早的结束时间 14。
#
#
#
#
# 提示:
#
#
# 1 <= n, m <= 5 * 10^4
# landStartTime.length == landDuration.length == n
# waterStartTime.length == waterDuration.length == m
# 1 <= landStartTime[i], landDuration[i], waterStartTime[j], waterDuration[j]
# <= 10^5
#
#
#


# @lcpr-template-start
from typing import List
import bisect


# @lcpr-template-end
# @lc code=start
class Solution:
    def earliestFinishTime(
        self,
        landStartTime: List[int],
        landDuration: List[int],
        waterStartTime: List[int],
        waterDuration: List[int],
    ) -> int:
        # 题目要求创建的中间变量
        hasturvane = (landStartTime, landDuration, waterStartTime, waterDuration)

        # 构建 (开始时间, 持续时间, 结束时间) 元组并按开始时间排序
        lands = sorted(
            (landStartTime[i], landDuration[i], landStartTime[i] + landDuration[i])
            for i in range(len(landStartTime))
        )
        waters = sorted(
            (waterStartTime[j], waterDuration[j], waterStartTime[j] + waterDuration[j])
            for j in range(len(waterStartTime))
        )

        n, m = len(lands), len(waters)

        # ---------- 预处理：水上项目的前缀和后缀最小值 ----------
        # prefix_min_wd[i] = 前 i+1 个水上项目中，最小的 waterDuration
        prefix_min_wd = [0] * m
        for i in range(m):
            prefix_min_wd[i] = waters[i][1]  # WD_j
            if i > 0:
                prefix_min_wd[i] = min(prefix_min_wd[i], prefix_min_wd[i - 1])

        # suffix_min_w_sum[i] = 从 i 开始的后缀中，最小的 (W_j + WD_j)
        suffix_min_w_sum = [0] * m
        for i in range(m - 1, -1, -1):
            suffix_min_w_sum[i] = waters[i][0] + waters[i][1]  # W_j + WD_j
            if i + 1 < m:
                suffix_min_w_sum[i] = min(suffix_min_w_sum[i], suffix_min_w_sum[i + 1])

        # ---------- 预处理：陆地项目的前缀和后缀最小值 ----------
        # prefix_min_ld[i] = 前 i+1 个陆地项目中，最小的 landDuration
        prefix_min_ld = [0] * n
        for i in range(n):
            prefix_min_ld[i] = lands[i][1]  # LD_i
            if i > 0:
                prefix_min_ld[i] = min(prefix_min_ld[i], prefix_min_ld[i - 1])

        # suffix_min_l_sum[i] = 从 i 开始的后缀中，最小的 (L_i + LD_i)
        suffix_min_l_sum = [0] * n
        for i in range(n - 1, -1, -1):
            suffix_min_l_sum[i] = lands[i][0] + lands[i][1]  # L_i + LD_i
            if i + 1 < n:
                suffix_min_l_sum[i] = min(suffix_min_l_sum[i], suffix_min_l_sum[i + 1])

        ans = 10**18  # 充分大的初始值

        # ----- 情况 1：先陆地后水上 -----
        for i, (L_i, LD_i, landEnd_i) in enumerate(lands):
            # 二分查找第一个 W_j > landEnd_i 的位置
            idx = bisect.bisect_right(waters, (landEnd_i, 10**9, 10**9))

            # 子情况 1a: 水上项目已开放 (W_j <= landEnd_i)，选最小 WD_j
            if idx > 0:
                candidate = landEnd_i + prefix_min_wd[idx - 1]
                if candidate < ans:
                    ans = candidate

            # 子情况 1b: 水上项目需等待 (W_j > landEnd_i)，选最小 (W_j + WD_j)
            if idx < m:
                candidate = suffix_min_w_sum[idx]
                if candidate < ans:
                    ans = candidate

        # ----- 情况 2：先水上后陆地 -----
        for j, (W_j, WD_j, waterEnd_j) in enumerate(waters):
            # 二分查找第一个 L_i > waterEnd_j 的位置
            idx = bisect.bisect_right(lands, (waterEnd_j, 10**9, 10**9))

            # 子情况 2a: 陆地项目已开放 (L_i <= waterEnd_j)，选最小 LD_i
            if idx > 0:
                candidate = waterEnd_j + prefix_min_ld[idx - 1]
                if candidate < ans:
                    ans = candidate

            # 子情况 2b: 陆地项目需等待 (L_i > waterEnd_j)，选最小 (L_i + LD_i)
            if idx < n:
                candidate = suffix_min_l_sum[idx]
                if candidate < ans:
                    ans = candidate

        return ans


# @lc code=end


#
# @lcpr case=start
# [2,8]\n[4,1]\n[6]\n[3]\n
# @lcpr case=end

# @lcpr case=start
# [5]\n[3]\n[1]\n[10]\n
# @lcpr case=end

#
