#
# @lc app=leetcode.cn id=3447 lang=python3
# @lcpr version=30204
#
# [3447] 将元素分配给有约束条件的组
#
# https://leetcode.cn/problems/assign-elements-to-groups-with-constraints/description/
#
# algorithms
# Medium (36.52%)
# Likes:    8
# Dislikes: 0
# Total Accepted:    3.3K
# Total Submissions: 8.9K
# Testcase Example:  '[8,4,3,2,4]\n[4,2]'
#
# 给你一个整数数组 groups，其中 groups[i] 表示第 i 组的大小。另给你一个整数数组 elements。
#
# 请你根据以下规则为每个组分配 一个 元素：
#
#
# 如果 groups[i] 能被 elements[j] 整除，则下标为 j 的元素可以分配给组 i。
# 如果有多个元素满足条件，则分配 最小的下标 j 的元素。
# 如果没有元素满足条件，则分配 -1 。
#
#
# 返回一个整数数组 assigned，其中 assigned[i] 是分配给组 i 的元素的索引，若无合适的元素，则为 -1。
#
# 注意：一个元素可以分配给多个组。
#
#
#
# 示例 1：
#
#
# 输入： groups = [8,4,3,2,4], elements = [4,2]
#
# 输出： [0,0,-1,1,0]
#
# 解释：
#
#
# elements[0] = 4 被分配给组 0、1 和 4。
# elements[1] = 2 被分配给组 3。
# 无法为组 2 分配任何元素，分配 -1 。
#
#
#
# 示例 2：
#
#
# 输入： groups = [2,3,5,7], elements = [5,3,3]
#
# 输出： [-1,1,0,-1]
#
# 解释：
#
#
# elements[1] = 3 被分配给组 1。
# elements[0] = 5 被分配给组 2。
# 无法为组 0 和组 3 分配任何元素，分配 -1 。
#
#
#
# 示例 3：
#
#
# 输入： groups = [10,21,30,41], elements = [2,1]
#
# 输出： [0,1,0,1]
#
# 解释：
#
# elements[0] = 2 被分配给所有偶数值的组，而 elements[1] = 1 被分配给所有奇数值的组。
#
#
#
#
# 提示：
#
#
# 1 <= groups.length <= 10^5
# 1 <= elements.length <= 10^5
# 1 <= groups[i] <= 10^5
# 1 <= elements[i] <= 10^5
#
#
#


# @lcpr-template-start
from typing import List


# @lcpr-template-end
# @lc code=start
class Solution:
    def assignElements(self, groups: List[int], elements: List[int]) -> List[int]:
        """
        解题思路：
            对于每个组 groups[i]，需要找到最小的 j 使得 elements[j] 整除 groups[i]。
            由于 n, m 均可达到 10^5，暴力 O(n*m) 会超时。

            注意到所有值的范围均为 [1, 10^5]，可以使用筛法预处理：
                1. 记录每个元素值第一次出现的最小下标。
                2. 对于每个存在于 elements 中的值 d，将其下标"传播"到
                   d 的所有倍数上：对于 d 的每个倍数 m，若当前最佳下标
                   best[m] 大于 d 的下标，则更新为更小的值。
                3. 这个筛法过程类似埃氏筛，时间复杂度 O(V log V)，其中 V = 10^5。

            最终对于每个组 g，答案即为 best[g]（若未被更新则返回 -1）。
        """
        max_val = max(max(groups), max(elements))

        # 记录每个元素值第一次出现的最小下标
        first = {}
        for j, val in enumerate(elements):
            if val not in first:
                first[val] = j

        # 筛法：将每个因数的下标传播到其所有倍数
        INF = 10**9
        best = [INF] * (max_val + 1)
        for d, idx in first.items():
            for m in range(d, max_val + 1, d):
                if idx < best[m]:
                    best[m] = idx

        return [best[g] if best[g] != INF else -1 for g in groups]


# @lc code=end


#
# @lcpr case=start
# [8,4,3,2,4]\n[4,2]\n
# @lcpr case=end

# @lcpr case=start
# [2,3,5,7]\n[5,3,3]\n
# @lcpr case=end

# @lcpr case=start
# [10,21,30,41]\n[2,1]\n
# @lcpr case=end

#
