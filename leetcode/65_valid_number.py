#
# @lc app=leetcode.cn id=65 lang=python3
# @lcpr version=30204
#
# [65] 有效数字
#
# https://leetcode.cn/problems/valid-number/description/
#
# algorithms
# Hard (28.27%)
# Likes:    418
# Dislikes: 0
# Total Accepted:    86.7K
# Total Submissions: 306.4K
# Testcase Example:  '"0"'
#
# 给定一个字符串 s ，返回 s 是否是一个 有效数字。
#
# 例如，下面的都是有效数字："2", "0089", "-0.1", "+3.14", "4.", "-.9", "2e10", "-90E3",
# "3e+7", "+6e-1", "53.5e93", "-123.456e789"，而接下来的不是："abc", "1a", "1e", "e3",
# "99e2.5", "--6", "-+3", "95a54e53"。
#
# 一般的，一个 有效数字 可以用以下的规则之一定义：
#
#
# 一个 整数 后面跟着一个 可选指数。
# 一个 十进制数 后面跟着一个 可选指数。
#
#
# 一个 整数 定义为一个 可选符号 '-' 或 '+' 后面跟着 数字。
#
# 一个 十进制数 定义为一个 可选符号 '-' 或 '+' 后面跟着下述规则：
#
#
# 数字 后跟着一个 小数点 .。
# 数字 后跟着一个 小数点 . 再跟着 数位。
# 一个 小数点 . 后跟着 数位。
#
#
# 指数 定义为指数符号 'e' 或 'E'，后面跟着一个 整数。
#
# 数字 定义为一个或多个数位。
#
#
#
# 示例 1：
#
#
# 输入：s = "0"
#
# 输出：true
#
#
# 示例 2：
#
#
# 输入：s = "e"
#
# 输出：false
#
#
# 示例 3：
#
#
# 输入：s = "."
#
# 输出：false
#
#
#
#
# 提示：
#
#
# 1 <= s.length <= 20
# s 仅含英文字母（大写和小写），数字（0-9），加号 '+' ，减号 '-' ，或者点 '.' 。
#
#
#


# @lcpr-template-start


# @lcpr-template-end
# @lc code=start
class Solution:
    def isNumber(self, s: str) -> bool:
        """
        判断字符串 s 是否表示一个有效数字。

        使用确定性有限自动机（DFA），状态定义如下：
          0 — 起始状态：等待符号、数字或小数点
          1 — 已读取符号：等待数字或小数点
          2 — 已读取整数数字：等待数字、小数点或指数符号
          3 — 已读取小数点（前面无数字）：等待数字
          4 — 已读取整数数字和小数点：等待数字或指数符号
          5 — 已读取小数部分数字：等待数字或指数符号
          6 — 已读取指数符号 'e'/'E'：等待符号或数字
          7 — 已读取指数部分符号：等待数字
          8 — 已读取指数部分数字：等待数字

        接受状态: {2, 4, 5, 8} — 必须有至少一位数字，且不能停在指数符号处。
        """

        # 状态转移表，键为当前状态，值为「字符类型 → 下一状态」的映射
        transition = {
            0: {"sign": 1, "digit": 2, "dot": 3},
            1: {"digit": 2, "dot": 3},
            2: {"digit": 2, "dot": 4, "exp": 6},
            3: {"digit": 5},
            4: {"digit": 5, "exp": 6},
            5: {"digit": 5, "exp": 6},
            6: {"sign": 7, "digit": 8},
            7: {"digit": 8},
            8: {"digit": 8},
        }

        # 接受状态：只有在这些状态结束时字符串才被认为有效
        accepting = {2, 4, 5, 8}

        # 根据字符返回其类型
        def char_type(ch: str) -> str:
            if ch in "+-":
                return "sign"
            if "0" <= ch <= "9":
                return "digit"
            if ch == ".":
                return "dot"
            if ch in "eE":
                return "exp"
            return ""

        state = 0
        for ch in s:
            typ = char_type(ch)
            # 若当前字符类型无法从当前状态转移，则不是有效数字
            if typ not in transition[state]:
                return False
            state = transition[state][typ]

        return state in accepting


# @lc code=end


#
# @lcpr case=start
# "0"\n
# @lcpr case=end

# @lcpr case=start
# "e"\n
# @lcpr case=end

# @lcpr case=start
# "."\n
# @lcpr case=end

#
