#
# @lc app=leetcode.cn id=3187 lang=python3
# @lcpr version=30204
#
# [3187] 数组中的峰值
#
# https://leetcode.cn/problems/peaks-in-array/description/
#
# algorithms
# Hard (31.03%)
# Likes:    19
# Dislikes: 0
# Total Accepted:    5K
# Total Submissions: 16K
# Testcase Example:  '[3,1,4,2,5]\n[[2,3,4],[1,0,4]]'
#
# 数组 arr 中 大于 前面和后面相邻元素的元素被称为 峰值 元素。
#
# 给你一个整数数组 nums 和一个二维整数数组 queries 。
#
# 你需要处理以下两种类型的操作：
#
#
# queries[i] = [1, li, ri] ，求出子数组 nums[li..ri] 中 峰值 元素的数目。
# queries[i] = [2, indexi, vali] ，将 nums[indexi] 变为 vali 。
#
#
# 请你返回一个数组 answer ，它依次包含每一个第一种操作的答案。
#
# 注意：
#
#
# 子数组中 第一个 和 最后一个 元素都 不是 峰值元素。
#
#
#
#
# 示例 1：
#
#
# 输入：nums = [3,1,4,2,5], queries = [[2,3,4],[1,0,4]]
#
# 输出：[0]
#
# 解释：
#
# 第一个操作：我们将 nums[3] 变为 4 ，nums 变为 [3,1,4,4,5] 。
#
# 第二个操作：[3,1,4,4,5] 中峰值元素的数目为 0 。
#
#
# 示例 2：
#
#
# 输入：nums = [4,1,4,2,1,5], queries = [[2,2,4],[1,0,2],[1,0,4]]
#
# 输出：[0,1]
#
# 解释：
#
# 第一个操作：nums[2] 变为 4 ，它已经是 4 了，所以保持不变。
#
# 第二个操作：[4,1,4] 中峰值元素的数目为 0 。
#
# 第三个操作：第二个 4 是 [4,1,4,2,1] 中的峰值元素。
#
#
#
#
# 提示：
#
#
# 3 <= nums.length <= 10^5
# 1 <= nums[i] <= 10^5
# 1 <= queries.length <= 10^5
# queries[i][0] == 1 或者 queries[i][0] == 2
# 对于所有的 i ，都有：
#
# queries[i][0] == 1 ：0 <= queries[i][1] <= queries[i][2] <= nums.length -
# 1
# queries[i][0] == 2 ：0 <= queries[i][1] <= nums.length - 1, 1 <= queries[i][2]
# <= 10^5
#
#
#
#
#


# @lcpr-template-start
from typing import List


# @lcpr-template-end
# @lc code=start
class BIT:
    """树状数组（Fenwick Tree），支持单点修改和区间求和"""

    def __init__(self, n: int) -> None:
        self.n = n
        self.tree = [0] * (n + 1)

    def add(self, idx: int, delta: int) -> None:
        """在位置 idx 增加 delta（idx 为 0-based，内部转为 1-based）"""
        i = idx + 1
        while i <= self.n:
            self.tree[i] += delta
            i += i & -i

    def query(self, idx: int) -> int:
        """查询前缀和 [0, idx]（idx 为 0-based）"""
        i = idx + 1
        s = 0
        while i > 0:
            s += self.tree[i]
            i -= i & -i
        return s

    def range_query(self, l: int, r: int) -> int:
        """查询区间和 [l, r]"""
        if l > r:
            return 0
        return self.query(r) - self.query(l - 1)


class Solution:
    def countOfPeaks(self, nums: List[int], queries: List[List[int]]) -> List[int]:
        """
        支持两种操作：
        - 类型 1：查询子数组 nums[l..r] 中峰值元素的数量
        - 类型 2：将 nums[index] 更新为 val

        整体思路：
        使用树状数组维护"峰值标记数组" is_peak。
        is_peak[i] = 1 当 nums[i] > nums[i-1] 且 nums[i] > nums[i+1]（i 为峰值）。
        单点更新时，仅影响 index-1、index、index+1 三个位置的峰值状态，
        对每个受影响位置重新计算并更新树状数组。
        区间查询时，答案 = 树状数组在 (l+1, r-1) 范围内的区间和（首尾元素不可能是峰值）。

        时间复杂度：O((n + q) log n)，其中 n 为数组长度，q 为查询数
        空间复杂度：O(n)
        """
        n = len(nums)
        # 峰值标记数组：is_peak[i] = 1 表示 nums[i] 是峰值，否则为 0
        # 注意：首尾元素不可能是峰值（没有两侧邻居），初始化为 0
        is_peak = [0] * n

        def is_peak_at(i: int) -> int:
            """判断位置 i 是否为峰值，是则返回 1，否则返回 0"""
            if i <= 0 or i >= n - 1:
                return 0
            return 1 if nums[i] > nums[i - 1] and nums[i] > nums[i + 1] else 0

        # 初始化峰值标记和树状数组
        bit = BIT(n)
        for i in range(1, n - 1):
            is_peak[i] = is_peak_at(i)
            if is_peak[i]:
                bit.add(i, 1)

        answer = []
        for q in queries:
            if q[0] == 1:
                # 查询子数组 [l, r] 中的峰值数量
                l, r = q[1], q[2]
                # 子数组的第一个和最后一个元素不是峰值，因此范围是 (l, r) 内部
                if r - l <= 1:
                    answer.append(0)
                else:
                    answer.append(bit.range_query(l + 1, r - 1))
            else:
                # 更新 nums[index] = val
                idx, val = q[1], q[2]
                nums[idx] = val

                # 更新受影响的位置：idx-1, idx, idx+1
                for pos in (idx - 1, idx, idx + 1):
                    if 0 <= pos < n:
                        new_peak = is_peak_at(pos)
                        if is_peak[pos] != new_peak:
                            bit.add(pos, new_peak - is_peak[pos])
                            is_peak[pos] = new_peak

        return answer


# @lc code=end


#
# @lcpr case=start
# [3,1,4,2,5]\n[[2,3,4],[1,0,4]]\n
# @lcpr case=end

# @lcpr case=start
# [4,1,4,2,1,5]\n[[2,2,4],[1,0,2],[1,0,4]]\n
# @lcpr case=end

#
