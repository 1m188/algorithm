#
# @lc app=leetcode.cn id=2584 lang=python3
# @lcpr version=30204
#
# [2584] 分割数组使乘积互质
#
# https://leetcode.cn/problems/split-the-array-to-make-coprime-products/description/
#
# algorithms
# Hard (28.86%)
# Likes:    46
# Dislikes: 0
# Total Accepted:    7.7K
# Total Submissions: 26.7K
# Testcase Example:  '[4,7,8,15,3,5]'
#
# 给你一个长度为 n 的整数数组 nums ，下标从 0 开始。
#
# 如果在下标 i 处 分割 数组，其中 0 <= i <= n - 2 ，使前 i + 1 个元素的乘积和剩余元素的乘积互质，则认为该分割 有效
# 。
#
#
# 例如，如果 nums = [2, 3, 3] ，那么在下标 i = 0 处的分割有效，因为 2 和 9 互质，而在下标 i = 1 处的分割无效，因为 6
# 和 3 不互质。在下标 i = 2 处的分割也无效，因为 i == n - 1 。
#
#
# 返回可以有效分割数组的最小下标 i ，如果不存在有效分割，则返回 -1 。
#
# 当且仅当 gcd(val1, val2) == 1 成立时，val1 和 val2 这两个值才是互质的，其中 gcd(val1, val2) 表示
# val1 和 val2 的最大公约数。
#
#
#
# 示例 1：
#
#
#
# 输入：nums = [4,7,8,15,3,5]
# 输出：2
# 解释：上表展示了每个下标 i 处的前 i + 1 个元素的乘积、剩余元素的乘积和它们的最大公约数的值。
# 唯一一个有效分割位于下标 2 。
#
# 示例 2：
#
#
#
# 输入：nums = [4,7,15,8,3,5]
# 输出：-1
# 解释：上表展示了每个下标 i 处的前 i + 1 个元素的乘积、剩余元素的乘积和它们的最大公约数的值。
# 不存在有效分割。
#
#
#
#
# 提示：
#
#
# n == nums.length
# 1 <= n <= 10^4
# 1 <= nums[i] <= 10^6
#
#
#


# @lcpr-template-start
from typing import List


# @lcpr-template-end
# @lc code=start
class Solution:
    def findValidSplit(self, nums: List[int]) -> int:
        """
        寻找最小下标 i，使得前缀乘积与后缀乘积互质。

        核心思路：
        两个乘积互质 ⇔ 它们不共享任何公共质因子。
        因此，需要找到一个分割点，使得任何质因子要么只出现在前缀中，
        要么只出现在后缀中。

        算法：
        1. 遍历数组，记录每个质因子在数组中最晚出现的位置。
        2. 从左到右再次扫描，维护当前前缀中出现过的所有质因子的最右位置
           max_right。若在某个下标 i 处 max_right <= i，说明前缀中的
           所有质因子都不会出现在后缀中，该位置即是一个有效分割。
        3. 返回第一个满足条件的下标，若不存在则返回 -1。
        """
        n = len(nums)
        if n < 2:
            return -1

        # 预处理：计算 1000 以内的所有质数（sqrt(10^6) ≈ 1000），
        # 用于后续快速分解质因数
        limit = 1000
        is_prime = [True] * (limit + 1)
        is_prime[0] = is_prime[1] = False
        for i in range(2, int(limit**0.5) + 1):
            if is_prime[i]:
                step = i
                start = i * i
                for j in range(start, limit + 1, step):
                    is_prime[j] = False
        primes = [i for i in range(limit + 1) if is_prime[i]]

        # 获取一个整数的所有不同质因子
        def get_prime_factors(num: int) -> List[int]:
            factors: List[int] = []
            for p in primes:
                if p * p > num:
                    break
                if num % p == 0:
                    factors.append(p)
                    while num % p == 0:
                        num //= p
            if num > 1:
                factors.append(num)
            return factors

        # 第一遍扫描：记录每个质因子在数组中最晚出现的位置
        last_pos: dict[int, int] = {}
        for i, val in enumerate(nums):
            for p in get_prime_factors(val):
                last_pos[p] = i

        # 第二遍扫描：维护前缀质因子的最右位置，寻找最早的有效分割点
        max_right = 0
        for i in range(n - 1):
            for p in get_prime_factors(nums[i]):
                if last_pos[p] > max_right:
                    max_right = last_pos[p]
            # 当前缀中所有质因子都已被包含在前缀范围内时，找到有效分割
            if max_right <= i:
                return i

        return -1


# @lc code=end


#
# @lcpr case=start
# [4,7,8,15,3,5]\n
# @lcpr case=end

# @lcpr case=start
# [4,7,15,8,3,5]\n
# @lcpr case=end

#
