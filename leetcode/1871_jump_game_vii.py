#
# @lc app=leetcode.cn id=1871 lang=python3
# @lcpr version=30204
#
# [1871] 跳跃游戏 VII
#
# https://leetcode.cn/problems/jump-game-vii/description/
#
# algorithms
# Medium (30.55%)
# Likes:    118
# Dislikes: 0
# Total Accepted:    15.7K
# Total Submissions: 49.5K
# Testcase Example:  '"011010"\n2\n3'
#
# 给你一个下标从 0 开始的二进制字符串 s 和两个整数 minJump 和 maxJump 。一开始，你在下标 0 处，且该位置的值一定为 '0'
# 。当同时满足如下条件时，你可以从下标 i 移动到下标 j 处：
#
#
# i + minJump <= j <= min(i + maxJump, s.length - 1) 且
# s[j] == '0'.
#
#
# 如果你可以到达 s 的下标 s.length - 1 处，请你返回 true ，否则返回 false 。
#
#
#
# 示例 1：
#
# 输入：s = "011010", minJump = 2, maxJump = 3
# 输出：true
# 解释：
# 第一步，从下标 0 移动到下标 3 。
# 第二步，从下标 3 移动到下标 5 。
#
#
# 示例 2：
#
# 输入：s = "01101110", minJump = 2, maxJump = 3
# 输出：false
#
#
#
#
# 提示：
#
#
# 2 <= s.length <= 10^5
# s[i] 要么是 '0' ，要么是 '1'
# s[0] == '0'
# 1 <= minJump <= maxJump < s.length
#
#
#


# @lcpr-template-start


# @lcpr-template-end
# @lc code=start
class Solution:
    def canReach(self, s: str, minJump: int, maxJump: int) -> bool:
        n = len(s)
        if s[-1] == "1":
            return False

        dp = [False] * n
        dp[0] = True
        cnt = 0  # 窗口 [j-maxJump, j-minJump] 内可达位置数

        for j in range(1, n):
            # 窗口右边界扩展：j-minJump 进入窗口
            if j >= minJump and dp[j - minJump]:
                cnt += 1
            # 窗口左边界收缩：j-maxJump-1 离开窗口
            if j > maxJump and dp[j - maxJump - 1]:
                cnt -= 1
            # 当前位置为 '0' 且窗口内有可达位置
            if s[j] == "0" and cnt > 0:
                dp[j] = True

        return dp[-1]


# @lc code=end


#
# @lcpr case=start
# "011010"\n2\n3\n
# @lcpr case=end

# @lcpr case=start
# "01101110"\n2\n3\n
# @lcpr case=end

#
