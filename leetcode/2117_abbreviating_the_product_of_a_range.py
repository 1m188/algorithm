#
# @lc app=leetcode.cn id=2117 lang=python3
# @lcpr version=30204
#
# [2117] 一个区间内所有数乘积的缩写
#
# https://leetcode.cn/problems/abbreviating-the-product-of-a-range/description/
#
# algorithms
# Hard (30.17%)
# Likes:    12
# Dislikes: 0
# Total Accepted:    2.3K
# Total Submissions: 7.7K
# Testcase Example:  '1\n4'
#
# 给你两个正整数 left 和 right ，满足 left <= right 。请你计算 闭区间 [left, right] 中所有整数的 乘积 。
#
# 由于乘积可能非常大，你需要将它按照以下步骤 缩写 ：
#
#
# 统计乘积中 后缀 0 的数目，并 移除 这些 0 ，将这个数目记为 C 。
#
#
# 比方说，1000 中有 3 个后缀 0 ，546 中没有后缀 0 。
#
#
# 将乘积中剩余数字的位数记为 d 。如果 d > 10 ，那么将乘积表示为 <pre>...<suf> 的形式，其中 <pre> 表示乘积最 开始 的 5
# 个数位，<suf> 表示删除后缀 0 之后 结尾的 5 个数位。如果 d <= 10 ，我们不对它做修改。
#
# 比方说，我们将 1234567654321 表示为 12345...54321 ，但是 1234567 仍然表示为 1234567
# 。
#
#
# 最后，将乘积表示为 字符串 "<pre>...<suf>eC" 。
#
# 比方说，12345678987600000 被表示为 "12345...89876e5" 。
#
#
#
#
# 请你返回一个字符串，表示 闭区间 [left, right] 中所有整数 乘积 的 缩写 。
#
#
#
# 示例 1：
#
# 输入：left = 1, right = 4
# 输出："24e0"
# 解释：
# 乘积为 1 × 2 × 3 × 4 = 24 。
# 由于没有后缀 0 ，所以 24 保持不变，缩写的结尾为 "e0" 。
# 因为乘积的结果是 2 位数，小于 10 ，所欲我们不进一步将它缩写。
# 所以，最终将乘积表示为 "24e0" 。
#
#
# 示例 2：
#
# 输入：left = 2, right = 11
# 输出："399168e2"
# 解释：乘积为 39916800 。
# 有 2 个后缀 0 ，删除后得到 399168 。缩写的结尾为 "e2" 。
# 删除后缀 0 后是 6 位数，不需要进一步缩写。
# 所以，最终将乘积表示为 "399168e2" 。
#
#
# 示例 3：
#
# 输入：left = 371, right = 375
# 输出："7219856259e3"
# 解释：乘积为 7219856259000 。
#
#
#
#
# 提示：
#
#
# 1 <= left <= right <= 10^4
#
#
#


# @lcpr-template-start


# @lcpr-template-end
# @lc code=start
import math


class Solution:
    def abbreviateProduct(self, left: int, right: int) -> str:
        """计算闭区间 [left, right] 所有整数乘积的缩写形式。

        算法思路：
        1. 遍历区间每个数，统计因子 2 和 5 的总次数（后缀零由 2×5 构成）；
        2. 后缀零个数 C = min(因子2总数, 因子5总数)；
        3. 用对数法得到去除后缀零后的位数 d；
        4. 若 d ≤ 10，直接精确计算去除后缀零后的乘积并返回 "<P>e<C>"；
        5. 若 d > 10，返回 "<前五位>...<后五位>e<C>"。

        注意：前五位使用整数高位截断法计算，保留 20 位有效数字以确保精度，
        避免浮点对数累加误差在边界处导致前五位差 1 的错误。
        """
        cnt2 = 0  # 区间内所有数中因子 2 的总个数
        cnt5 = 0  # 区间内所有数中因子 5 的总个数
        log_sum = 0.0  # 区间内所有数的 log10 之和，用于估算位数 d
        stripped = []  # 每个数去除全部因子 2 和 5 之后剩余的部分

        for i in range(left, right + 1):
            log_sum += math.log10(i)

            x = i
            # 统计并去除当前数的因子 2
            c2 = 0
            while x % 2 == 0:
                c2 += 1
                x //= 2
            cnt2 += c2

            # 统计并去除当前数的因子 5
            c5 = 0
            while x % 5 == 0:
                c5 += 1
                x //= 5
            cnt5 += c5

            stripped.append(x)  # x 已不含因子 2 和 5

        # 后缀零个数 = 能配成 2×5 的组数
        C = min(cnt2, cnt5)
        extra_2 = cnt2 - C  # 去除后缀零后剩余的多余因子 2
        extra_5 = cnt5 - C  # 去除后缀零后剩余的多余因子 5

        # 去除后缀零后乘积 P 的对数与位数（用于判断是否需要缩写）
        log_P = log_sum - C
        d = int(log_P) + 1  # P 的十进制位数（浮点估算，接近边界时由后续精确计算兜底）

        # ---- 情况一：位数不超过 10，尝试精确计算 ----
        if d <= 10:
            P = 1
            for r in stripped:
                P *= r
            if extra_2:
                P *= 1 << extra_2  # 2^extra_2
            if extra_5:
                P *= pow(5, extra_5)  # 5^extra_5
            # 浮点估算可能在边界处低估一位，实际大于 10 位时仍走缩写路径
            if P < 10**10:
                return f"{P}e{C}"

        # ---- 情况二：位数超过 10，需要缩写 ----
        MOD = 100000  # 10^5，用于取后五位
        LIMIT = 10**20  # 保持 20 位有效数字计算前五位，避免截断误差

        # 一次遍历同时计算后五位（取模）和前五位（高位截断）
        prod = 1  # 后五位累乘结果
        hi = 1  # 前位高位整数（保持不超过 20 位）
        for r in stripped:
            prod = (prod * r) % MOD
            hi *= r
            while hi >= LIMIT:
                hi //= 10

        # 将剩余因子 2 和 5 同时作用于后五位和前位
        if extra_2:
            prod = (prod * pow(2, extra_2, MOD)) % MOD
            for _ in range(extra_2):
                hi *= 2
                while hi >= LIMIT:
                    hi //= 10
        if extra_5:
            prod = (prod * pow(5, extra_5, MOD)) % MOD
            for _ in range(extra_5):
                hi *= 5
                while hi >= LIMIT:
                    hi //= 10

        last_5 = str(prod).zfill(5)  # 填充前导零至 5 位
        first_5 = int(str(hi)[:5])  # 取高位整数的前 5 位即为答案

        return f"{first_5}...{last_5}e{C}"


# @lc code=end


#
# @lcpr case=start
# 1\n4\n
# @lcpr case=end

# @lcpr case=start
# 2\n11\n
# @lcpr case=end

# @lcpr case=start
# 371\n375\n
# @lcpr case=end

#
