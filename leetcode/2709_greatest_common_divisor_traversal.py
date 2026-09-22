#
# @lc app=leetcode.cn id=2709 lang=python3
# @lcpr version=30204
#
# [2709] 最大公约数遍历
#
# https://leetcode.cn/problems/greatest-common-divisor-traversal/description/
#
# algorithms
# Hard (29.16%)
# Likes:    42
# Dislikes: 0
# Total Accepted:    5.3K
# Total Submissions: 18.2K
# Testcase Example:  '[2,3,6]'
#
# 给你一个下标从 0 开始的整数数组 nums ，你可以在一些下标之间遍历。对于两个下标 i 和 j（i != j），当且仅当 gcd(nums[i],
# nums[j]) > 1 时，我们可以在两个下标之间通行，其中 gcd 是两个数的 最大公约数 。
#
# 你需要判断 nums 数组中 任意 两个满足 i < j 的下标 i 和 j ，是否存在若干次通行可以从 i 遍历到 j 。
#
# 如果任意满足条件的下标对都可以遍历，那么返回 true ，否则返回 false 。
#
#
#
# 示例 1：
#
# 输入：nums = [2,3,6]
# 输出：true
# 解释：这个例子中，总共有 3 个下标对：(0, 1) ，(0, 2) 和 (1, 2) 。
# 从下标 0 到下标 1 ，我们可以遍历 0 -> 2 -> 1 ，我们可以从下标 0 到 2 是因为 gcd(nums[0], nums[2]) =
# gcd(2, 6) = 2 > 1 ，从下标 2 到 1 是因为 gcd(nums[2], nums[1]) = gcd(6, 3) = 3 > 1 。
# 从下标 0 到下标 2 ，我们可以直接遍历，因为 gcd(nums[0], nums[2]) = gcd(2, 6) = 2 > 1
# 。同理，我们也可以从下标 1 到 2 因为 gcd(nums[1], nums[2]) = gcd(3, 6) = 3 > 1 。
#
#
# 示例 2：
#
# 输入：nums = [3,9,5]
# 输出：false
# 解释：我们没法从下标 0 到 2 ，所以返回 false 。
#
#
# 示例 3：
#
# 输入：nums = [4,3,12,8]
# 输出：true
# 解释：总共有 6 个下标对：(0, 1) ，(0, 2) ，(0, 3) ，(1, 2) ，(1, 3) 和 (2, 3)
# 。所有下标对之间都存在可行的遍历，所以返回 true 。
#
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
    def canTraverseAllPairs(self, nums: List[int]) -> bool:
        """
        判断是否可以从任意下标遍历到任意其他下标

        两个下标 i 和 j 之间可通行当且仅当 gcd(nums[i], nums[j]) > 1。
        即两数共享至少一个质因子。

        思路：并查集 + 质因子分解。
        将每个下标与其所有质因子连通，通过质因子间接连接不同下标。
        """
        n = len(nums)
        # 单个元素无需遍历
        if n == 1:
            return True

        # 存在 1 且数组长度 > 1，1 与其他任何数的 gcd 均为 1，无法连通
        if any(x == 1 for x in nums):
            return False

        max_val = max(nums)
        # 预处理最小质因子（SPF），用于快速分解
        spf = self._build_spf(max_val)

        # 并查集：节点 0..n-1 为下标，节点 n..n+max_val 为质数
        dsu_size = n + max_val + 1
        parent = list(range(dsu_size))

        def find(x: int) -> int:
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        def union(a: int, b: int) -> None:
            ra, rb = find(a), find(b)
            if ra != rb:
                parent[ra] = rb

        # 将每个下标与其质因子连通
        for i, x in enumerate(nums):
            # 分解 x 的所有不同质因子
            while x > 1:
                p = spf[x]
                union(i, n + p)
                # 跳过重复的质因子
                while x % p == 0:
                    x //= p

        # 检查所有下标是否属于同一连通分量
        root = find(0)
        for i in range(1, n):
            if find(i) != root:
                return False
        return True

    @staticmethod
    def _build_spf(limit: int) -> list:
        """构建 [0..limit] 的最小质因子（SPF）数组"""
        spf = list(range(limit + 1))
        # 偶数特殊处理
        for i in range(4, limit + 1, 2):
            spf[i] = 2
        # 奇数
        p = 3
        while p * p <= limit:
            if spf[p] == p:  # p 是质数
                for mult in range(p * p, limit + 1, p * 2):
                    if spf[mult] == mult:
                        spf[mult] = p
            p += 2
        return spf


# @lc code=end


#
# @lcpr case=start
# [2,3,6]\n
# @lcpr case=end

# @lcpr case=start
# [3,9,5]\n
# @lcpr case=end

# @lcpr case=start
# [4,3,12,8]\n
# @lcpr case=end

#
