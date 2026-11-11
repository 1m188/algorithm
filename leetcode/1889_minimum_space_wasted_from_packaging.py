#
# @lc app=leetcode.cn id=1889 lang=python3
# @lcpr version=30204
#
# [1889] 装包裹的最小浪费空间
#
# https://leetcode.cn/problems/minimum-space-wasted-from-packaging/description/
#
# algorithms
# Hard (32.78%)
# Likes:    49
# Dislikes: 0
# Total Accepted:    5.5K
# Total Submissions: 16.8K
# Testcase Example:  '[2,3,5]\n[[4,8],[2,8]]'
#
# 给你 n 个包裹，你需要把它们装在箱子里，每个箱子装一个包裹。总共有 m 个供应商提供 不同尺寸 的箱子（每个规格都有无数个箱子）。如果一个包裹的尺寸
# 小于等于 一个箱子的尺寸，那么这个包裹就可以放入这个箱子之中。
#
# 包裹的尺寸用一个整数数组 packages 表示，其中 packages[i] 是第 i 个包裹的尺寸。供应商用二维数组 boxes 表示，其中
# boxes[j] 是第 j 个供应商提供的所有箱子尺寸的数组。
#
# 你想要选择 一个供应商 并只使用该供应商提供的箱子，使得 总浪费空间最小 。对于每个装了包裹的箱子，我们定义 浪费的 空间等于 箱子的尺寸 - 包裹的尺寸
# 。总浪费空间 为 所有 箱子中浪费空间的总和。
#
#
# 比方说，如果你想要用尺寸数组为 [4,8] 的箱子装下尺寸为 [2,3,5] 的包裹，你可以将尺寸为 2 和 3 的两个包裹装入两个尺寸为 4
# 的箱子中，同时把尺寸为 5 的包裹装入尺寸为 8 的箱子中。总浪费空间为 (4-2) + (4-3) + (8-5) = 6 。
#
#
# 请你选择 最优 箱子供应商，使得 总浪费空间最小 。如果 无法 将所有包裹放入箱子中，请你返回 -1 。由于答案可能会 很大 ，请返回它对 10^9 +
# 7 取余 的结果。
#
#
#
# 示例 1：
#
# 输入：packages = [2,3,5], boxes = [[4,8],[2,8]]
# 输出：6
# 解释：选择第一个供应商最优，用两个尺寸为 4 的箱子和一个尺寸为 8 的箱子。
# 总浪费空间为 (4-2) + (4-3) + (8-5) = 6 。
#
#
# 示例 2：
#
# 输入：packages = [2,3,5], boxes = [[1,4],[2,3],[3,4]]
# 输出：-1
# 解释：没有箱子能装下尺寸为 5 的包裹。
#
#
# 示例 3：
#
# 输入：packages = [3,5,8,10,11,12], boxes = [[12],[11,9],[10,5,14]]
# 输出：9
# 解释：选择第三个供应商最优，用两个尺寸为 5 的箱子，两个尺寸为 10 的箱子和两个尺寸为 14 的箱子。
# 总浪费空间为 (5-3) + (5-5) + (10-8) + (10-10) + (14-11) + (14-12) = 9 。
#
#
#
#
# 提示：
#
#
# n == packages.length
# m == boxes.length
# 1 <= n <= 10^5
# 1 <= m <= 10^5
# 1 <= packages[i] <= 10^5
# 1 <= boxes[j].length <= 10^5
# 1 <= boxes[j][k] <= 10^5
# sum(boxes[j].length) <= 10^5
# boxes[j] 中的元素 互不相同 。
#
#
#


# @lcpr-template-start
from typing import List


# @lcpr-template-end
# @lc code=start
class Solution:
    def minWastedSpace(self, packages: List[int], boxes: List[List[int]]) -> int:
        """
        装包裹的最小浪费空间

        【整体思路】
        对每位供应商，将包裹按尺寸匹配到最小的可用箱子中。
        利用排序+前缀和+二分查找，对每个箱子批量计算其覆盖的包裹范围的浪费总和。

        【算法步骤】
        1. 将包裹数组排序并计算前缀和，便于 O(1) 区间求和
        2. 遍历每位供应商：
           a. 将供应商的箱子尺寸排序
           b. 若最大箱子 < 最大包裹 → 该供应商不可用，跳过
           c. 遍历每个箱子尺寸，用二分查找确定该箱子能覆盖的包裹范围
           d. 批量计算该范围内的浪费：count * box_size - sum_of_packages
        3. 取所有供应商中的最小浪费值，对 10^9+7 取模返回

        【复杂度】
        时间：O(n log n + Σ(k_i log n))，其中 n = len(packages)，
              k_i 为各供应商箱子数，总和 ≤ 10^5
        空间：O(n) 用于前缀和数组
        """
        MOD = 10**9 + 7

        packages.sort()
        n = len(packages)

        # 前缀和：prefix[i] = packages[0..i-1] 之和
        prefix = [0] * (n + 1)
        for i in range(n):
            prefix[i + 1] = prefix[i] + packages[i]

        import bisect

        ans = float("inf")

        for supplier_boxes in boxes:
            supplier_boxes.sort()
            if supplier_boxes[-1] < packages[-1]:
                continue

            waste = 0
            prev = 0  # 已分配的包裹数

            for box in supplier_boxes:
                if prev == n:
                    break
                # 找到当前箱子能装下的最大包裹索引
                idx = bisect.bisect_right(packages, box, lo=prev)
                if idx > prev:
                    cnt = idx - prev
                    waste += cnt * box - (prefix[idx] - prefix[prev])
                    prev = idx

            if waste < ans:
                ans = waste

        return -1 if ans == float("inf") else ans % MOD


# @lc code=end


#
# @lcpr case=start
# [2,3,5]\n[[4,8],[2,8]]\n
# @lcpr case=end

# @lcpr case=start
# [2,3,5]\n[[1,4],[2,3],[3,4]]\n
# @lcpr case=end

# @lcpr case=start
# [3,5,8,10,11,12]\n[[12],[11,9],[10,5,14]]\n
# @lcpr case=end

#
