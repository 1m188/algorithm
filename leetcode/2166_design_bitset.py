#
# @lc app=leetcode.cn id=2166 lang=python3
# @lcpr version=30204
#
# [2166] 设计位集
#
# https://leetcode.cn/problems/design-bitset/description/
#
# algorithms
# Medium (35.04%)
# Likes:    46
# Dislikes: 0
# Total Accepted:    10.7K
# Total Submissions: 30.5K
# Testcase Example:  '["Bitset","fix","fix","flip","all","unfix","flip","one","unfix","count","toString"]\n' +
#  '[[5],[3],[1],[],[],[0],[],[],[0],[],[]]'
#
# 位集 Bitset 是一种能以紧凑形式存储位的数据结构。
#
# 请你实现 Bitset 类。
#
#
# Bitset(int size) 用 size 个位初始化 Bitset ，所有位都是 0 。
# void fix(int idx) 将下标为 idx 的位上的值更新为 1 。如果值已经是 1 ，则不会发生任何改变。
# void unfix(int idx) 将下标为 idx 的位上的值更新为 0 。如果值已经是 0 ，则不会发生任何改变。
# void flip() 翻转 Bitset 中每一位上的值。换句话说，所有值为 0 的位将会变成 1 ，反之亦然。
# boolean all() 检查 Bitset 中 每一位 的值是否都是 1 。如果满足此条件，返回 true ；否则，返回 false 。
# boolean one() 检查 Bitset 中 是否 至少一位 的值是 1 。如果满足此条件，返回 true ；否则，返回 false 。
# int count() 返回 Bitset 中值为 1 的位的 总数 。
# String toString() 返回 Bitset 的当前组成情况。注意，在结果字符串中，第 i 个下标处的字符应该与 Bitset 中的第 i
# 位一致。
#
#
#
#
# 示例：
#
# 输入
# ["Bitset", "fix", "fix", "flip", "all", "unfix", "flip", "one", "unfix",
# "count", "toString"]
# [[5], [3], [1], [], [], [0], [], [], [0], [], []]
# 输出
# [null, null, null, null, false, null, null, true, null, 2, "01010"]
#
# 解释
# Bitset bs = new Bitset(5); // bitset = "00000".
# bs.fix(3);     // 将 idx = 3 处的值更新为 1 ，此时 bitset = "00010" 。
# bs.fix(1);     // 将 idx = 1 处的值更新为 1 ，此时 bitset = "01010" 。
# bs.flip();     // 翻转每一位上的值，此时 bitset = "10101" 。
# bs.all();      // 返回 False ，bitset 中的值不全为 1 。
# bs.unfix(0);   // 将 idx = 0 处的值更新为 0 ，此时 bitset = "00101" 。
# bs.flip();     // 翻转每一位上的值，此时 bitset = "11010" 。
# bs.one();      // 返回 True ，至少存在一位的值为 1 。
# bs.unfix(0);   // 将 idx = 0 处的值更新为 0 ，此时 bitset = "01010" 。
# bs.count();    // 返回 2 ，当前有 2 位的值为 1 。
# bs.toString(); // 返回 "01010" ，即 bitset 的当前组成情况。
#
#
#
#
# 提示：
#
#
# 1 <= size <= 10^5
# 0 <= idx <= size - 1
# 至多调用 fix、unfix、flip、all、one、count 和 toString 方法 总共 10^5 次
# 至少调用 all、one、count 或 toString 方法一次
# 至多调用 toString 方法 5 次
#
#
#


# @lcpr-template-start


# @lcpr-template-end
# @lc code=start
class Bitset:
    """
    设计位集

    采用"懒翻转"策略避免 O(n) 的全局翻转：
    - bits 数组存储"原始"位值（0 或 1）
    - flipped 标记表示当前是否处于翻转状态
    - 实际位值 = bits[i] ^ flipped
    - ones 记录当前实际为 1 的位数

    flip() 仅切换 flipped 标志并反转 ones 数值，O(1)
    fix/unfix 仅修改单个位并更新 ones，O(1)
    all/one/count 均 O(1)
    toString 需拼接整个字符串，O(n)，但题目保证至多调用 5 次
    """

    def __init__(self, size: int):
        """用 size 个位初始化 Bitset，所有位都是 0"""
        self.size = size
        self.bits = [0] * size  # 原始位值（未考虑翻转）
        self.flipped = 0  # 翻转标记（0 表示未翻转，1 表示已翻转）
        self.ones = 0  # 当前实际为 1 的位数

    def fix(self, idx: int) -> None:
        """将下标为 idx 的位更新为 1"""
        # 计算实际位值：bits[idx] XOR flipped
        actual = self.bits[idx] ^ self.flipped
        if actual == 0:
            # 实际值为 0，需要改为 1
            # 将原始位设为与 flipped 相反的值，使得 XOR 后为 1
            self.bits[idx] = 1 ^ self.flipped
            self.ones += 1

    def unfix(self, idx: int) -> None:
        """将下标为 idx 的位更新为 0"""
        actual = self.bits[idx] ^ self.flipped
        if actual == 1:
            # 实际值为 1，需要改为 0
            self.bits[idx] = self.flipped  # XOR 后为 0
            self.ones -= 1

    def flip(self) -> None:
        """翻转每一位上的值（0 变 1，1 变 0）"""
        self.flipped ^= 1
        self.ones = self.size - self.ones

    def all(self) -> bool:
        """检查每一位是否都是 1"""
        return self.ones == self.size

    def one(self) -> bool:
        """检查是否至少存在一位为 1"""
        return self.ones > 0

    def count(self) -> int:
        """返回值为 1 的位的总数"""
        return self.ones

    def toString(self) -> str:
        """返回当前位集的字符串表示"""
        return "".join(str(self.bits[i] ^ self.flipped) for i in range(self.size))


# Your Bitset object will be instantiated and called as such:
# obj = Bitset(size)
# obj.fix(idx)
# obj.unfix(idx)
# obj.flip()
# param_4 = obj.all()
# param_5 = obj.one()
# param_6 = obj.count()
# param_7 = obj.toString()
# @lc code=end
