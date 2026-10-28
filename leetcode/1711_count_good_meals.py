#
# @lc app=leetcode.cn id=1711 lang=python3
# @lcpr version=30204
#
# [1711] 大餐计数
#
# https://leetcode.cn/problems/count-good-meals/description/
#
# algorithms
# Medium (36.50%)
# Likes:    154
# Dislikes: 0
# Total Accepted:    35.9K
# Total Submissions: 98.2K
# Testcase Example:  '[1,3,5,7,9]'
#
# 大餐 是指 恰好包含两道不同餐品 的一餐，其美味程度之和等于 2 的幂。
#
# 你可以搭配 任意 两道餐品做一顿大餐。
#
# 给你一个整数数组 deliciousness ，其中 deliciousness[i] 是第 i^​​​​​​​​​​​​​​
# 道餐品的美味程度，返回你可以用数组中的餐品做出的不同 大餐 的数量。结果需要对 10^9 + 7 取余。
#
# 注意，只要餐品下标不同，就可以认为是不同的餐品，即便它们的美味程度相同。
#
#
#
# 示例 1：
#
# 输入：deliciousness = [1,3,5,7,9]
# 输出：4
# 解释：大餐的美味程度组合为 (1,3) 、(1,7) 、(3,5) 和 (7,9) 。
# 它们各自的美味程度之和分别为 4 、8 、8 和 16 ，都是 2 的幂。
#
#
# 示例 2：
#
# 输入：deliciousness = [1,1,1,3,3,3,7]
# 输出：15
# 解释：大餐的美味程度组合为 3 种 (1,1) ，9 种 (1,3) ，和 3 种 (1,7) 。
#
#
#
# 提示：
#
#
# 1 <= deliciousness.length <= 10^5
# 0 <= deliciousness[i] <= 2^20
#
#
#


# @lcpr-template-start
from typing import List

# @lcpr-template-end
# @lc code=start
from collections import Counter


class Solution:
    def countPairs(self, deliciousness: List[int]) -> int:
        """
        解题思路：
            题目要求找出所有美味程度之和为 2 的幂的餐品对 (i, j)，其中 i ≠ j。
            由于数组长度可达 10^5，无法使用 O(n^2) 暴力枚举。

            注意到 0 <= deliciousness[i] <= 2^20，因此两数之和最大为 2^21。
            幂次候选仅有 22 个：1, 2, 4, ..., 2^21。

            使用哈希表统计每个值的出现次数，然后对于每个唯一值 x：
                - 枚举每个 2 的幂 target，计算 y = target - x
                - 为避免重复计数，仅当 y >= x 且 y 存在于哈希表中时才累计：
                    - 若 x == y：该值内部配对，贡献 C(cnt, 2) = cnt * (cnt - 1) // 2
                    - 若 x != y：不同值配对，贡献 cnt_x * cnt_y
        """
        MOD = 10**9 + 7
        freq = Counter(deliciousness)

        ans = 0
        for x, cnt in freq.items():
            for target in (1 << i for i in range(22)):  # 1, 2, 4, ..., 2^21
                y = target - x
                if y < x:
                    continue
                if y in freq:
                    if x == y:
                        ans = (ans + cnt * (cnt - 1) // 2) % MOD
                    else:
                        ans = (ans + cnt * freq[y]) % MOD

        return ans


# @lc code=end


#
# @lcpr case=start
# [1,3,5,7,9]\n
# @lcpr case=end

# @lcpr case=start
# [1,1,1,3,3,3,7]\n
# @lcpr case=end

#
