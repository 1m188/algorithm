#
# @lc app=leetcode.cn id=2183 lang=python3
# @lcpr version=30204
#
# [2183] 统计可以被 K 整除的下标对数目
#
# https://leetcode.cn/problems/count-array-pairs-divisible-by-k/description/
#
# algorithms
# Hard (31.71%)
# Likes:    72
# Dislikes: 0
# Total Accepted:    7.1K
# Total Submissions: 22.4K
# Testcase Example:  '[1,2,3,4,5]\n2'
#
# 给你一个下标从 0 开始、长度为 n 的整数数组 nums 和一个整数 k ，返回满足下述条件的下标对 (i, j) 的数目：
#
#
# 0 <= i < j <= n - 1 且
# nums[i] * nums[j] 能被 k 整除。
#
#
#
#
# 示例 1：
#
# 输入：nums = [1,2,3,4,5], k = 2
# 输出：7
# 解释：
# 共有 7 对下标的对应积可以被 2 整除：
# (0, 1)、(0, 3)、(1, 2)、(1, 3)、(1, 4)、(2, 3) 和 (3, 4)
# 它们的积分别是 2、4、6、8、10、12 和 20 。
# 其他下标对，例如 (0, 2) 和 (2, 4) 的乘积分别是 3 和 15 ，都无法被 2 整除。
#
#
# 示例 2：
#
# 输入：nums = [1,2,3,4], k = 5
# 输出：0
# 解释：不存在对应积可以被 5 整除的下标对。
#
#
#
#
# 提示：
#
#
# 1 <= nums.length <= 10^5
# 1 <= nums[i], k <= 10^5
#
#
#


# @lcpr-template-start
from typing import List

# @lcpr-template-end
# @lc code=start
import math


class Solution:
    def countPairs(self, nums: List[int], k: int) -> int:
        """
        统计满足 nums[i] * nums[j] % k == 0 的下标对 (i, j) 数量（i < j）。

        整体思路：数论 + 频率筛法
        对于元素 x = nums[i]，令 g = gcd(x, k)，则 x * y 能被 k 整除当且仅当
        (k / g) 整除 y。记 need = k / g。

        1. 统计每个值在 nums 中的出现频次 freq
        2. 对每个除数 d（1..max_val），预处理 divisible_by[d] = 能被 d 整除的元素个数
           （复杂度 O(max_val * log max_val)）
        3. 对每个元素 nums[i]：need = k // gcd(nums[i], k)
           - 结果累计 divisible_by[need]（所有满足条件的 y 的个数）
           - 若 nums[i] 自身也能被 need 整除，则减去自身（i == j 的情况）
        4. 最终每个有序对 (i, j) 被重复计算了一次，结果除以 2 得到 i < j 的对数

        时间复杂度：O(n + max_val * log max_val)
        空间复杂度：O(max_val)
        """
        max_val = max(nums) if nums else 0
        # 频次统计
        freq = [0] * (max_val + 1)
        for x in nums:
            freq[x] += 1

        # 预处理：divisible_by[d] = 能被 d 整除的元素总数
        divisible_by = [0] * (max_val + 1)
        for d in range(1, max_val + 1):
            s = 0
            for m in range(d, max_val + 1, d):
                s += freq[m]
            divisible_by[d] = s

        total = 0
        for x in nums:
            need = k // math.gcd(x, k)
            if need <= max_val:
                total += divisible_by[need]
                # 排除自身与自身配对的情况
                if x % need == 0:
                    total -= 1

        return total // 2


# @lc code=end


#
# @lcpr case=start
# [1,2,3,4,5]\n2\n
# @lcpr case=end

# @lcpr case=start
# [1,2,3,4]\n5\n
# @lcpr case=end

#
