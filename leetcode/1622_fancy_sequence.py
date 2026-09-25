#
# @lc app=leetcode.cn id=1622 lang=python3
# @lcpr version=30204
#
# [1622] 奇妙序列
#
# https://leetcode.cn/problems/fancy-sequence/description/
#
# algorithms
# Hard (29.58%)
# Likes:    117
# Dislikes: 0
# Total Accepted:    14.5K
# Total Submissions: 49.1K
# Testcase Example:  '["Fancy","append","addAll","append","multAll","getIndex","addAll","append","multAll","getIndex","getIndex","getIndex"]\n' +
#  '[[],[2],[3],[7],[2],[0],[3],[10],[2],[0],[1],[2]]'
#
# 请你实现三个 API append，addAll 和 multAll 来实现奇妙序列。
#
# 请实现 Fancy 类 ：
#
#
# Fancy() 初始化一个空序列对象。
# void append(val) 将整数 val 添加在序列末尾。
# void addAll(inc) 将所有序列中的现有数值都增加 inc 。
# void multAll(m) 将序列中的所有现有数值都乘以整数 m 。
# int getIndex(idx) 得到下标为 idx 处的数值（下标从 0 开始），并将结果对 10^9 + 7
# 取余。如果下标大于等于序列的长度，请返回 -1 。
#
#
#
#
# 示例：
#
# 输入：
# ["Fancy", "append", "addAll", "append", "multAll", "getIndex", "addAll",
# "append", "multAll", "getIndex", "getIndex", "getIndex"]
# [[], [2], [3], [7], [2], [0], [3], [10], [2], [0], [1], [2]]
# 输出：
# [null, null, null, null, null, 10, null, null, null, 26, 34, 20]
#
# 解释：
# Fancy fancy = new Fancy();
# fancy.append(2);   // 奇妙序列：[2]
# fancy.addAll(3);   // 奇妙序列：[2+3] -> [5]
# fancy.append(7);   // 奇妙序列：[5, 7]
# fancy.multAll(2);  // 奇妙序列：[5*2, 7*2] -> [10, 14]
# fancy.getIndex(0); // 返回 10
# fancy.addAll(3);   // 奇妙序列：[10+3, 14+3] -> [13, 17]
# fancy.append(10);  // 奇妙序列：[13, 17, 10]
# fancy.multAll(2);  // 奇妙序列：[13*2, 17*2, 10*2] -> [26, 34, 20]
# fancy.getIndex(0); // 返回 26
# fancy.getIndex(1); // 返回 34
# fancy.getIndex(2); // 返回 20
#
#
#
#
# 提示：
#
#
# 1 <= val, inc, m <= 100
# 0 <= idx <= 10^5
# 总共最多会有 10^5 次对 append，addAll，multAll 和 getIndex 的调用。
#
#
#


# @lcpr-template-start


# @lcpr-template-end
# @lc code=start
MOD = 10**9 + 7


class Fancy:
    """
    惰性仿射变换：维护累积变换 f(x) = a·x + b (mod MOD)。
    新追加的元素以「反变换」形式存储，查询时重新应用当前变换即可得到正确值。

    操作映射：
        addAll(inc)  →  b = (b + inc) % MOD
        multAll(m)   →  a = a * m % MOD,  b = b * m % MOD
        append(val)  →  存 v = (val - b) * a^{-1} (mod MOD)
        getIndex(i)  →  返回 (a * v[i] + b) % MOD
    """

    def __init__(self):
        self.a = 1  # 累积乘因子
        self.b = 0  # 累积加量
        self.inv_a = 1  # a 的模逆，仅 append 时使用
        self.data = []  # 存储反变换后的值

        # 预计算 1..100 的模逆（乘数 m <= 100）
        self.inv = [0] * 101
        for i in range(1, 101):
            self.inv[i] = pow(i, MOD - 2, MOD)

    def append(self, val: int) -> None:
        """将 val 追加到序列末尾，以反变换形式存储"""
        # v = (val - b) / a ≡ (val - b) * inv_a (mod MOD)
        v = (val - self.b) % MOD
        v = (v * self.inv_a) % MOD
        self.data.append(v)

    def addAll(self, inc: int) -> None:
        """全体加 inc"""
        self.b = (self.b + inc) % MOD

    def multAll(self, m: int) -> None:
        """全体乘 m"""
        self.a = (self.a * m) % MOD
        self.b = (self.b * m) % MOD
        self.inv_a = (self.inv_a * self.inv[m]) % MOD

    def getIndex(self, idx: int) -> int:
        """返回下标 idx 处的当前值（模 MOD），若越界返回 -1"""
        if idx < 0 or idx >= len(self.data):
            return -1
        v = self.data[idx]
        # 应用当前累积变换
        return (self.a * v + self.b) % MOD


# Your Fancy object will be instantiated and called as such:
# obj = Fancy()
# obj.append(val)
# obj.addAll(inc)
# obj.multAll(m)
# param_4 = obj.getIndex(idx)
# @lc code=end


#
# @lcpr case=start
# ["Fancy", "append", "addAll", "append", "multAll", "getIndex", "addAll", "append", "multAll", "getIndex", "getIndex","getIndex"][[], [2], [3], [7], [2], [0], [3], [10], [2], [0], [1], [2]]\n
# @lcpr case=end

#
