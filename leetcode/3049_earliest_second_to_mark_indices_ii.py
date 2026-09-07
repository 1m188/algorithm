#
# @lc app=leetcode.cn id=3049 lang=python3
# @lcpr version=30204
#
# [3049] 标记所有下标的最早秒数 II
#
# https://leetcode.cn/problems/earliest-second-to-mark-indices-ii/description/
#
# algorithms
# Hard (26.60%)
# Likes:    24
# Dislikes: 0
# Total Accepted:    2.1K
# Total Submissions: 7.9K
# Testcase Example:  '[3,2,3]\n[1,3,2,2,2,2,3]'
#
# 给你两个下标从 1 开始的整数数组 nums 和 changeIndices ，数组的长度分别为 n 和 m 。
#
# 一开始，nums 中所有下标都是未标记的，你的任务是标记 nums 中 所有 下标。
#
# 从第 1 秒到第 m 秒（包括 第 m 秒），对于每一秒 s ，你可以执行以下操作 之一 ：
#
#
# 选择范围 [1, n] 中的一个下标 i ，并且将 nums[i] 减少 1 。
# 将 nums[changeIndices[s]] 设置成任意的 非负 整数。
# 选择范围 [1, n] 中的一个下标 i ， 满足 nums[i] 等于 0, 并 标记 下标 i 。
# 什么也不做。
#
#
# 请你返回范围 [1, m] 中的一个整数，表示最优操作下，标记 nums 中 所有 下标的 最早秒数 ，如果无法标记所有下标，返回 -1 。
#
#
#
# 示例 1：
#
# 输入：nums = [3,2,3], changeIndices = [1,3,2,2,2,2,3]
# 输出：6
# 解释：这个例子中，我们总共有 7 秒。按照以下操作标记所有下标：
# 第 1 秒：将 nums[changeIndices[1]] 变为 0 。nums 变为 [0,2,3] 。
# 第 2 秒：将 nums[changeIndices[2]] 变为 0 。nums 变为 [0,2,0] 。
# 第 3 秒：将 nums[changeIndices[3]] 变为 0 。nums 变为 [0,0,0] 。
# 第 4 秒：标记下标 1 ，因为 nums[1] 等于 0 。
# 第 5 秒：标记下标 2 ，因为 nums[2] 等于 0 。
# 第 6 秒：标记下标 3 ，因为 nums[3] 等于 0 。
# 现在所有下标已被标记。
# 最早可以在第 6 秒标记所有下标。
# 所以答案是 6 。
#
#
# 示例 2：
#
# 输入：nums = [0,0,1,2], changeIndices = [1,2,1,2,1,2,1,2]
# 输出：7
# 解释：这个例子中，我们总共有 8 秒。按照以下操作标记所有下标：
# 第 1 秒：标记下标 1 ，因为 nums[1] 等于 0 。
# 第 2 秒：标记下标 2 ，因为 nums[2] 等于 0 。
# 第 3 秒：将 nums[4] 减少 1 。nums 变为 [0,0,1,1] 。
# 第 4 秒：将 nums[4] 减少 1 。nums 变为 [0,0,1,0] 。
# 第 5 秒：将 nums[3] 减少 1 。nums 变为 [0,0,0,0] 。
# 第 6 秒：标记下标 3 ，因为 nums[3] 等于 0 。
# 第 7 秒：标记下标 4 ，因为 nums[4] 等于 0 。
# 现在所有下标已被标记。
# 最早可以在第 7 秒标记所有下标。
# 所以答案是 7 。
#
#
# 示例 3：
#
# 输入：nums = [1,2,3], changeIndices = [1,2,3]
# 输出：-1
# 解释：这个例子中，无法标记所有下标，因为我们没有足够的秒数。
# 所以答案是 -1 。
#
#
#
#
# 提示：
#
#
# 1 <= n == nums.length <= 5000
# 0 <= nums[i] <= 10^9
# 1 <= m == changeIndices.length <= 5000
# 1 <= changeIndices[i] <= n
#
#
#


# @lcpr-template-start
from typing import List

# @lcpr-template-end
# @lc code=start
import heapq


class Solution:
    def earliestSecondToMarkIndices(
        self, nums: List[int], changeIndices: List[int]
    ) -> int:
        n = len(nums)
        m = len(changeIndices)

        # 如果全部通过递减操作完成，所需的总秒数
        tot = sum(nums) + n

        # first[t] 标记 changeIndices[t] 是否是第一次出现且对应 nums 值 > 1
        # 只有 nums[i] > 1 时才值得考虑「置零」操作（因为置零+标记=2秒，递减+标记=nums[i]+1秒）
        first = [False] * m
        seen = set()
        for t in range(m):
            idx = changeIndices[t] - 1
            if nums[idx] > 1 and idx not in seen:
                first[t] = True
                seen.add(idx)

        def check(limit: int) -> bool:
            need = tot  # 还需完成的操作数
            cnt = 0  # 可用的空闲秒数
            pq = []  # 小顶堆，存储已选择「置零」的 nums 值

            for t in range(limit - 1, -1, -1):
                if need <= limit:
                    return True
                if not first[t]:
                    cnt += 1
                    continue

                idx = changeIndices[t] - 1
                val = nums[idx]
                heapq.heappush(pq, val)
                need -= val - 1  # 置零相比递减节省 val-1 秒

                if len(pq) > cnt:
                    # 空闲秒不够，反悔：撤销最便宜的置零操作
                    smallest = heapq.heappop(pq)
                    need += smallest - 1
                    cnt += 1

            return need <= limit

        # 二分查找最早秒数
        l, r = n, m + 1
        while l < r:
            mid = (l + r) // 2
            if check(mid):
                r = mid
            else:
                l = mid + 1

        return l if l <= m else -1


# @lc code=end


#
# @lcpr case=start
# [3,2,3]\n[1,3,2,2,2,2,3]\n
# @lcpr case=end

# @lcpr case=start
# [0,0,1,2]\n[1,2,1,2,1,2,1,2]\n
# @lcpr case=end

# @lcpr case=start
# [1,2,3]\n[1,2,3]\n
# @lcpr case=end

#
