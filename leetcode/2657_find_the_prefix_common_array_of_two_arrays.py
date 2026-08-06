#
# @lc app=leetcode.cn id=2657 lang=python3
# @lcpr version=30204
#
# [2657] 找到两个数组的前缀公共数组
#
# https://leetcode.cn/problems/find-the-prefix-common-array-of-two-arrays/description/
#
# algorithms
# Medium (74.71%)
# Likes:    33
# Dislikes: 0
# Total Accepted:    16.9K
# Total Submissions: 21.4K
# Testcase Example:  '[1,3,2,4]\n[3,1,2,4]'
#
# 给你两个下标从 0 开始长度为 n 的整数排列 A 和 B 。
#
# A 和 B 的 前缀公共数组 定义为数组 C ，其中 C[i] 是数组 A 和 B 到下标为 i 之前公共元素的数目。
#
# 请你返回 A 和 B 的 前缀公共数组 。
#
# 如果一个长度为 n 的数组包含 1 到 n 的元素恰好一次，我们称这个数组是一个长度为 n 的 排列 。
#
#
#
# 示例 1：
#
# 输入：A = [1,3,2,4], B = [3,1,2,4]
# 输出：[0,2,3,4]
# 解释：i = 0：没有公共元素，所以 C[0] = 0 。
# i = 1：1 和 3 是两个数组的前缀公共元素，所以 C[1] = 2 。
# i = 2：1，2 和 3 是两个数组的前缀公共元素，所以 C[2] = 3 。
# i = 3：1，2，3 和 4 是两个数组的前缀公共元素，所以 C[3] = 4 。
#
#
# 示例 2：
#
# 输入：A = [2,3,1], B = [3,1,2]
# 输出：[0,1,3]
# 解释：i = 0：没有公共元素，所以 C[0] = 0 。
# i = 1：只有 3 是公共元素，所以 C[1] = 1 。
# i = 2：1，2 和 3 是两个数组的前缀公共元素，所以 C[2] = 3 。
#
#
#
#
# 提示：
#
#
# 1 <= A.length == B.length == n <= 50
# 1 <= A[i], B[i] <= n
# 题目保证 A 和 B 两个数组都是 n 个元素的排列。
#
#
#


# @lcpr-template-start
from typing import List


# @lcpr-template-end
# @lc code=start
class Solution:
    def findThePrefixCommonArray(self, A: List[int], B: List[int]) -> List[int]:
        n = len(A)
        freq = [0] * (n + 1)
        common = 0
        result = [0] * n

        for i in range(n):
            freq[A[i]] += 1
            if freq[A[i]] == 2:
                common += 1

            freq[B[i]] += 1
            if freq[B[i]] == 2:
                common += 1

            result[i] = common

        return result


# @lc code=end


#
# @lcpr case=start
# [1,3,2,4]\n[3,1,2,4]\n
# @lcpr case=end

# @lcpr case=start
# [2,3,1]\n[3,1,2]\n
# @lcpr case=end

#
