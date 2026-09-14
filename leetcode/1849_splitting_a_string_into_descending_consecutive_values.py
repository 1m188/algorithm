#
# @lc app=leetcode.cn id=1849 lang=python3
# @lcpr version=30204
#
# [1849] 将字符串拆分为递减的连续值
#
# https://leetcode.cn/problems/splitting-a-string-into-descending-consecutive-values/description/
#
# algorithms
# Medium (34.99%)
# Likes:    55
# Dislikes: 0
# Total Accepted:    11.2K
# Total Submissions: 31.9K
# Testcase Example:  '"1234"'
#
# 给你一个仅由数字组成的字符串 s 。
#
# 请你判断能否将 s 拆分成两个或者多个 非空子字符串 ，使子字符串的 数值 按 降序 排列，且每两个 相邻子字符串 的数值之 差 等于 1 。
#
#
# 例如，字符串 s = "0090089" 可以拆分成 ["0090", "089"] ，数值为 [90,89] 。这些数值满足按降序排列，且相邻值相差 1
# ，这种拆分方法可行。
# 另一个例子中，字符串 s = "001" 可以拆分成 ["0", "01"]、["00", "1"] 或 ["0", "0", "1"]
# 。然而，所有这些拆分方法都不可行，因为对应数值分别是 [0,1]、[0,1] 和 [0,0,1] ，都不满足按降序排列的要求。
#
#
# 如果可以按要求拆分 s ，返回 true ；否则，返回 false 。
#
# 子字符串 是字符串中的一个连续字符序列。
#
#
#
# 示例 1：
#
# 输入：s = "1234"
# 输出：false
# 解释：不存在拆分 s 的可行方法。
#
#
# 示例 2：
#
# 输入：s = "050043"
# 输出：true
# 解释：s 可以拆分为 ["05", "004", "3"] ，对应数值为 [5,4,3] 。
# 满足按降序排列，且相邻值相差 1 。
#
#
# 示例 3：
#
# 输入：s = "9080701"
# 输出：false
# 解释：不存在拆分 s 的可行方法。
#
#
# 示例 4：
#
# 输入：s = "10009998"
# 输出：true
# 解释：s 可以拆分为 ["100", "099", "98"] ，对应数值为 [100,99,98] 。
# 满足按降序排列，且相邻值相差 1 。
#
#
#
# 提示：
#
#
# 1 <= s.length <= 20
# s 仅由数字组成
#
#
#


# @lcpr-template-start


# @lcpr-template-end
# @lc code=start
class Solution:
    def splitString(self, s: str) -> bool:
        """
        将字符串拆分为递减的连续值

        思路：
        1. 字符串长度 n ≤ 20，可以枚举第一个子串的长度（1 到 n-1），再用 DFS
           回溯尝试匹配剩余的递减序列。
        2. 设第一个子串的数值为 first，则后续子串数值必须依次为 first-1, first-2, ...
        3. DFS 从当前位置 start 出发，期望匹配数值 expected：
           - 尝试从 start 开始的每一个可能的结束位置 end，若 int(s[start:end]) == expected，
             则递归到 end 位置继续匹配 expected-1。
           - 若 start 已到达字符串末尾，说明成功匹配完整个序列，返回 True。
        4. 注意前导零由 int() 自然处理（如 "05" → 5，"004" → 4）。
        5. 题目要求至少拆分为 2 段，因此第一个子串的结束位置 < n 已保证这一点。

        时间复杂度：O(n·2^n)，但 n ≤ 20 完全可行
        空间复杂度：O(n)，递归栈深度
        """
        n = len(s)

        def dfs(start: int, expected: int) -> bool:
            """
            从字符串位置 start 开始，期望匹配一个数值等于 expected 的子串，
            并递归处理剩余的字符串。
            """
            # 已耗尽所有字符，成功完成拆分
            if start == n:
                return True

            # 期望值不可能为负数，提前剪枝
            if expected < 0:
                return False

            # 尝试从 start 开始取每一个可能的结束位置
            for end in range(start + 1, n + 1):
                if int(s[start:end]) == expected:
                    if dfs(end, expected - 1):
                        return True

            return False

        # 枚举第一个子串的长度（至少留一个字符给后续子串）
        for first_end in range(1, n):
            first_val = int(s[:first_end])
            if dfs(first_end, first_val - 1):
                return True

        return False


# @lc code=end


#
# @lcpr case=start
# "1234"\n
# @lcpr case=end

# @lcpr case=start
# "050043"\n
# @lcpr case=end

# @lcpr case=start
# "9080701"\n
# @lcpr case=end

# @lcpr case=start
# "10009998"\n
# @lcpr case=end

#
