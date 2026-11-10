#
# @lc app=leetcode.cn id=564 lang=python3
# @lcpr version=30204
#
# [564] 寻找最近的回文数
#
# https://leetcode.cn/problems/find-the-closest-palindrome/description/
#
# algorithms
# Hard (30.50%)
# Likes:    298
# Dislikes: 0
# Total Accepted:    27.9K
# Total Submissions: 91.4K
# Testcase Example:  '"123"'
#
# 给定一个表示整数的字符串 n ，返回与它最近的回文整数（不包括自身）。如果不止一个，返回较小的那个。
#
# “最近的”定义为两个整数差的绝对值最小。
#
#
#
# 示例 1:
#
# 输入: n = "123"
# 输出: "121"
#
#
# 示例 2:
#
# 输入: n = "1"
# 输出: "0"
# 解释: 0 和 2是最近的回文，但我们返回最小的，也就是 0。
#
#
#
#
# 提示:
#
#
# 1 <= n.length <= 18
# n 只由数字组成
# n 不含前导 0
# n 代表在 [1, 10^18 - 1] 范围内的整数
#
#
#


# @lcpr-template-start


# @lcpr-template-end
# @lc code=start
class Solution:
    def nearestPalindromic(self, n: str) -> str:
        """
        寻找离给定整数最近的回文数（不包括自身）。

        算法思路：
        候选回文数仅可能来源于以下五种情况：
        1. 直接镜像：取 n 前 (len+1)//2 位作为前缀，镜像拼接构造回文
        2. 前缀 +1 后镜像：前缀加 1 后再镜像
        3. 前缀 -1 后镜像：前缀减 1 后再镜像
        4. 上边界：10^len + 1（形如 100...001）
        5. 下边界：10^(len-1) - 1（形如 99...9）

        注意点：
        - 当前缀加减 1 后位数变化时，生成的候选回文数位数会相应变化，自然覆盖
          了位數变化的边界情况（但仍需 boundary 候选覆盖极端情况）
        - 使用 set 去重，避免 delta 和 boundary 产生重复候选
        - 排除原数自身后，按 (差值, 数值) 取最小，保证平局时返回较小值
        - n 的长度最大为 18，对应数值可达 10^18-1，Python int 足够表示
        """
        length = len(n)
        num = int(n)

        # 使用 set 收集所有候选回文数，自动去重
        candidates = set()

        # 边界候选：比原数多一位的最小回文（100...001）和少一位的最大回文（99...9）
        # 处理如 n="999" → 候选含 "1001"，n="1000" → 候选含 "999" 的情况
        candidates.add(10**length + 1)
        candidates.add(10 ** (length - 1) - 1)

        # 取前 (length+1)//2 位作为前缀（ceil 除法，奇数长度取中间位）
        prefix = int(n[: (length + 1) // 2])

        # 对前缀分别进行 -1/不变/+1 操作，镜像构造回文
        for delta in (-1, 0, 1):
            p = str(prefix + delta)
            if length % 2 == 0:
                # 偶数长度：完整镜像前缀（如前缀 "12" → "1221"）
                candidate = int(p + p[::-1])
            else:
                # 奇数长度：镜像时去掉中间位（如前缀 "12" → "121"）
                candidate = int(p + p[:-1][::-1])
            candidates.add(candidate)

        # 排除自身
        candidates.discard(num)

        # 选取距离最近的回文，距离相同时取数值较小的
        ans = min(candidates, key=lambda x: (abs(x - num), x))
        return str(ans)


# @lc code=end


#
# @lcpr case=start
# "123"\n
# @lcpr case=end

# @lcpr case=start
# "1"\n
# @lcpr case=end

#
