#
# @lc app=leetcode.cn id=1923 lang=python3
# @lcpr version=30204
#
# [1923] 最长公共子路径
#
# https://leetcode.cn/problems/longest-common-subpath/description/
#
# algorithms
# Hard (29.10%)
# Likes:    53
# Dislikes: 0
# Total Accepted:    3.9K
# Total Submissions: 13.4K
# Testcase Example:  '5\n[[0,1,2,3,4],[2,3,4],[4,0,1,2,3]]'
#
# 一个国家由 n 个编号为 0 到 n - 1 的城市组成。在这个国家里，每两个 城市之间都有一条道路连接。
#
# 总共有 m 个编号为 0 到 m - 1
# 的朋友想在这个国家旅游。他们每一个人的路径都会包含一些城市。每条路径都由一个整数数组表示，每个整数数组表示一个朋友按顺序访问过的城市序列。同一个城市在一条路径中可能
# 重复 出现，但同一个城市在一条路径中不会连续出现。
#
# 给你一个整数 n 和二维数组 paths ，其中 paths[i] 是一个整数数组，表示第 i 个朋友走过的路径，请你返回 每一个 朋友都走过的
# 最长公共子路径 的长度，如果不存在公共子路径，请你返回 0 。
#
# 一个 子路径 指的是一条路径中连续的城市序列。
#
#
#
# 示例 1：
#
# 输入：n = 5, paths = [[0,1,2,3,4],
# ⁠                    [2,3,4],
# ⁠                    [4,0,1,2,3]]
# 输出：2
# 解释：最长公共子路径为 [2,3] 。
#
#
# 示例 2：
#
# 输入：n = 3, paths = [[0],[1],[2]]
# 输出：0
# 解释：三条路径没有公共子路径。
#
#
# 示例 3：
#
# 输入：n = 5, paths = [[0,1,2,3,4],
# ⁠                    [4,3,2,1,0]]
# 输出：1
# 解释：最长公共子路径为 [0]，[1]，[2]，[3] 和 [4] 。它们长度都为 1 。
#
#
#
# 提示：
#
#
# 1 <= n <= 10^5
# m == paths.length
# 2 <= m <= 10^5
# sum(paths[i].length) <= 10^5
# 0 <= paths[i][j] < n
# paths[i] 中同一个城市不会连续重复出现。
#
#
#


# @lcpr-template-start
from typing import List


# @lcpr-template-end
# @lc code=start
class Solution:
    def longestCommonSubpath(self, n: int, paths: List[List[int]]) -> int:
        """
        返回所有朋友路径的最长公共子路径的长度

        思路：
          总路径长度之和 ≤ 10^5，采用二分答案 + 滚动哈希：
          1. 二分搜索公共子路径的长度 L
          2. 对给定的 L，用双模滚动哈希检查是否存在公共子路径
          3. 单调性：若长度为 L 的公共子路径存在，则更短的也存在
        """
        # 模数，两个大质数降低碰撞概率
        MOD1 = 1_000_000_007
        MOD2 = 1_000_000_009
        # 基数，需大于城市编号范围（0..n-1）
        BASE = 100003

        # 计算所有路径的最小长度作为二分上界
        min_len = min(len(p) for p in paths)
        if min_len == 0:
            return 0

        def check(length: int) -> bool:
            """检查是否存在长度为 length 的公共子路径"""
            # 以第一条路径的子路径哈希为初始集合
            common = self._path_hashes(paths[0], length, BASE, MOD1, MOD2)
            if not common:
                return False
            # 与其余路径的哈希集合取交集
            for i in range(1, len(paths)):
                cur = self._path_hashes(paths[i], length, BASE, MOD1, MOD2)
                common &= cur
                if not common:
                    return False
            return True

        # 二分搜索最大可行的 L
        lo, hi = 1, min_len
        ans = 0
        while lo <= hi:
            mid = (lo + hi) // 2
            if check(mid):
                ans = mid
                lo = mid + 1
            else:
                hi = mid - 1
        return ans

    def _path_hashes(
        self, path: List[int], length: int, base: int, mod1: int, mod2: int
    ) -> set:
        """返回 path 中所有长度为 length 的子数组的（双模）哈希值集合"""
        if len(path) < length:
            return set()

        hashes = set()
        # 记录基数幂 base^(length-1) 对两个模数的值，用于滚动更新
        pow1 = pow(base, length - 1, mod1)
        pow2 = pow(base, length - 1, mod2)

        # 计算第一个窗口的哈希值（字母值 +1 处理城市编号 0）
        h1 = h2 = 0
        for i in range(length):
            val = path[i] + 1  # 偏移 1，避免前导 0 导致不同子路径哈希相同
            h1 = (h1 * base + val) % mod1
            h2 = (h2 * base + val) % mod2
        hashes.add((h1, h2))

        # 滚动窗口
        for i in range(length, len(path)):
            left_val = path[i - length] + 1
            right_val = path[i] + 1
            # 移除最左侧元素
            h1 = (h1 - left_val * pow1) % mod1
            h2 = (h2 - left_val * pow2) % mod2
            # 加入最右侧元素
            h1 = (h1 * base + right_val) % mod1
            h2 = (h2 * base + right_val) % mod2
            hashes.add((h1, h2))

        return hashes


# @lc code=end


#
# @lcpr case=start
# 5\n[[0,1,2,3,4],[2,3,4],[4,0,1,2,3]]\n
# @lcpr case=end

# @lcpr case=start
# 3\n[[0],[1],[2]]\n
# @lcpr case=end

# @lcpr case=start
# 5\n[[0,1,2,3,4],[4,3,2,1,0]]\n
# @lcpr case=end

#
