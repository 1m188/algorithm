#
# @lc app=leetcode.cn id=2945 lang=python3
# @lcpr version=30204
#
# [2945] 找到最大非递减数组的长度
#
# https://leetcode.cn/problems/find-maximum-non-decreasing-array-length/description/
#
# algorithms
# Hard (27.04%)
# Likes:    25
# Dislikes: 0
# Total Accepted:    1.8K
# Total Submissions: 6.6K
# Testcase Example:  '[5,2,2]'
#
# 给你一个下标从 0 开始的整数数组 nums 。
#
# 你可以执行任意次操作。每次操作中，你需要选择一个 子数组 ，并将这个子数组用它所包含元素的 和 替换。比方说，给定数组是 [1,3,5,6]
# ，你可以选择子数组 [3,5] ，用子数组的和 8 替换掉子数组，然后数组会变为 [1,8,6] 。
#
# 请你返回执行任意次操作以后，可以得到的 最长非递减 数组的长度。
#
# 子数组 指的是一个数组中一段连续 非空 的元素序列。
#
#
#
# 示例 1：
#
# 输入：nums = [5,2,2]
# 输出：1
# 解释：这个长度为 3 的数组不是非递减的。
# 我们有 2 种方案使数组长度为 2 。
# 第一种，选择子数组 [2,2] ，对数组执行操作后得到 [5,4] 。
# 第二种，选择子数组 [5,2] ，对数组执行操作后得到 [7,2] 。
# 这两种方案中，数组最后都不是 非递减 的，所以不是可行的答案。
# 如果我们选择子数组 [5,2,2] ，并将它替换为 [9] ，数组变成非递减的。
# 所以答案为 1 。
#
#
# 示例 2：
#
# 输入：nums = [1,2,3,4]
# 输出：4
# 解释：数组已经是非递减的。所以答案为 4 。
#
#
# 示例 3：
#
# 输入：nums = [4,3,2,6]
# 输出：3
# 解释：将 [3,2] 替换为 [5] ，得到数组 [4,5,6] ，它是非递减的。
# 最大可能的答案为 3 。
#
#
#
# 提示：
#
#
# 1 <= nums.length <= 10^5
# 1 <= nums[i] <= 10^5
#
#
#


# @lcpr-template-start
from typing import List


# @lcpr-template-end
# @lc code=start
class Solution:
    def findMaximumLength(self, nums: List[int]) -> int:
        n = len(nums)
        # 前缀和，P[i] = sum(nums[0..i-1])
        P = [0] * (n + 1)
        for i in range(n):
            P[i + 1] = P[i] + nums[i]

        dp = [0] * n  # dp[i] = 以 i 结尾的最大段数
        last = [0] * n  # last[i] = 取得 dp[i] 时最后一段的最小和
        # 单调队列：存储 (T[k], k)，其中 T[k] = P[k+1] + last[k]，T 严格递增
        dq = []

        for i in range(n):
            # 二分查找满足 T[k] <= P[i+1] 的最右侧元素
            lo, hi = 0, len(dq) - 1
            best = -1
            while lo <= hi:
                mid = (lo + hi) // 2
                if dq[mid][0] <= P[i + 1]:
                    best = mid
                    lo = mid + 1
                else:
                    hi = mid - 1

            if best == -1:
                # 没有可行分割，整个前缀为一段
                dp[i] = 1
                last[i] = P[i + 1]
            else:
                k = dq[best][1]  # 上一段的结束位置
                dp[i] = dp[k] + 1
                last[i] = P[i + 1] - P[k + 1]  # 当前段 [k+1..i] 的和

            # 将当前位置 i 插入单调队列
            # 若队尾 T 值 >= 当前 T 值，则队尾被支配（索引更小且更难满足），弹出
            T_i = P[i + 1] + last[i]
            while dq and dq[-1][0] >= T_i:
                dq.pop()
            dq.append((T_i, i))

        return dp[-1]


# @lc code=end


#
# @lcpr case=start
# [5,2,2]\n
# @lcpr case=end

# @lcpr case=start
# [1,2,3,4]\n
# @lcpr case=end

# @lcpr case=start
# [4,3,2,6]\n
# @lcpr case=end

#
