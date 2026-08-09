#
# @lc app=leetcode.cn id=3020 lang=python3
# @lcpr version=30204
#
# [3020] 子集中元素的最大数量
#
# https://leetcode.cn/problems/find-the-maximum-number-of-elements-in-subset/description/
#
# algorithms
# Medium (27.69%)
# Likes:    13
# Dislikes: 0
# Total Accepted:    6K
# Total Submissions: 21.7K
# Testcase Example:  '[5,4,1,2,2]'
#
# 给你一个 正整数 数组 nums 。
#
# 你需要从数组中选出一个满足下述条件的子集：
#
#
# 你可以将选中的元素放置在一个下标从 0 开始的数组中，并使其遵循以下模式：[x, x^2, x^4, ..., x^k/2, x^k, x^k/2,
# ..., x^4, x^2, x]（注意，k 可以是任何 非负 的 2 的幂）。例如，[2, 4, 16, 4, 2] 和 [3, 9, 3]
# 都符合这一模式，而 [2, 4, 8, 4, 2] 则不符合。
#
#
# 返回满足这些条件的子集中，元素数量的 最大值 。
#
#
#
# 示例 1：
#
# 输入：nums = [5,4,1,2,2]
# 输出：3
# 解释：选择子集 {4,2,2} ，将其放在数组 [2,4,2] 中，它遵循该模式，且 2^2 == 4 。因此答案是 3 。
#
#
# 示例 2：
#
# 输入：nums = [1,3,2,4]
# 输出：1
# 解释：选择子集 {1}，将其放在数组 [1] 中，它遵循该模式。因此答案是 1 。注意我们也可以选择子集 {2} 、{4} 或 {3}
# ，可能存在多个子集都能得到相同的答案。
#
#
#
#
# 提示：
#
#
# 2 <= nums.length <= 10^5
# 1 <= nums[i] <= 10^9
#
#
#


# @lcpr-template-start
from typing import List


# @lcpr-template-end
# @lc code=start
class Solution:
    def maximumLength(self, nums: List[int]) -> int:
        from collections import Counter

        freq = Counter(nums)
        ans = 0

        # x = 1 特殊处理：任何奇数个 1 都可构成合法模式
        ones = freq.get(1, 0)
        ans = ones if ones % 2 == 1 else ones - 1

        visited = set()

        for x in freq:
            if x == 1 or x in visited:
                continue

            # 构建从 x 开始的平方链: [x, x^2, x^4, ..., x^k]
            chain = []
            cur = x
            while cur in freq:
                chain.append(cur)
                if cur > 10**9 // cur:
                    break
                cur = cur * cur

            # 从长到短尝试，找到最长的合法峰值位置
            for i in range(len(chain) - 1, -1, -1):
                # chain[0..i-1] 需要频率 >= 2，chain[i] 是峰值需要 >= 1
                ok = True
                for j in range(i):
                    if freq[chain[j]] < 2:
                        ok = False
                        break
                if ok and freq[chain[i]] >= 1:
                    length = 2 * i + 1
                    if length > ans:
                        ans = length
                    for j in range(i + 1):
                        visited.add(chain[j])
                    break

        return ans


# @lc code=end


#
# @lcpr case=start
# [5,4,1,2,2]\n
# @lcpr case=end

# @lcpr case=start
# [1,3,2,4]\n
# @lcpr case=end

#
