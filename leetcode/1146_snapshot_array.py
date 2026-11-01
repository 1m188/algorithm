#
# @lc app=leetcode.cn id=1146 lang=python3
# @lcpr version=30204
#
# [1146] 快照数组
#
# https://leetcode.cn/problems/snapshot-array/description/
#
# algorithms
# Medium (38.84%)
# Likes:    237
# Dislikes: 0
# Total Accepted:    35.7K
# Total Submissions: 91.8K
# Testcase Example:  '["SnapshotArray","set","snap","set","get"]\n[[3],[0,5],[],[0,6],[0,0]]'
#
# 实现支持下列接口的「快照数组」- SnapshotArray：
#
#
# SnapshotArray(int length) - 初始化一个与指定长度相等的 类数组 的数据结构。初始时，每个元素都等于 0。
# void set(index, val) - 会将指定索引 index 处的元素设置为 val。
# int snap() - 获取该数组的快照，并返回快照的编号 snap_id（快照号是调用 snap() 的总次数减去 1）。
# int get(index, snap_id) - 根据指定的 snap_id 选择快照，并返回该快照指定索引 index 的值。
#
#
#
#
# 示例：
#
# 输入：["SnapshotArray","set","snap","set","get"]
# ⁠    [[3],[0,5],[],[0,6],[0,0]]
# 输出：[null,null,0,null,5]
# 解释：
# SnapshotArray snapshotArr = new SnapshotArray(3); // 初始化一个长度为 3 的快照数组
# snapshotArr.set(0,5);  // 令 array[0] = 5
# snapshotArr.snap();  // 获取快照，返回 snap_id = 0
# snapshotArr.set(0,6);
# snapshotArr.get(0,0);  // 获取 snap_id = 0 的快照中 array[0] 的值，返回 5
#
#
#
# 提示：
#
#
# 1 <= length <= 50000
# 题目最多进行50000 次set，snap，和 get的调用 。
# 0 <= index < length
# 0 <= snap_id < 我们调用 snap() 的总次数
# 0 <= val <= 10^9
#
#
#


# @lcpr-template-start


# @lcpr-template-end
# @lc code=start
class SnapshotArray:
    """
    解题思路：
        朴素做法是每次 snap 复制整个数组，但 O(n * snaps) 会超时。

        优化：为每个下标维护一个修改历史列表，仅在值被修改时追加记录。
        每个记录形如 (snap_id, val)，表示从 snap_id 开始该下标的值变为 val。
        snap_id 为当时已完成的快照次数（即下一次 snap 将返回的编号）。

        set(index, val):
            - 若最后一条记录的 snap_id 等于当前的 snap_id（即同一个快照时代内），
              则直接覆盖值（多次 set 只保留最后一次）。
            - 否则追加新记录。

        snap():
            - 递增 snap_id 计数器并返回旧值。

        get(index, snap_id):
            - 在历史列表中二分查找 snap_id <= 目标 snap_id 的最后一条记录，
              返回其值。若历史列表为空（不会发生，初始初始化为 [(0, 0)]），
              则返回 0。
    """

    def __init__(self, length: int):
        self.snap_id = 0  # 下一个 snap 的编号
        # 每个下标的修改历史，初始值为 0
        self.history = [[(0, 0)] for _ in range(length)]

    def set(self, index: int, val: int) -> None:
        cur = self.history[index]
        if cur[-1][0] == self.snap_id:
            cur[-1] = (self.snap_id, val)
        else:
            cur.append((self.snap_id, val))

    def snap(self) -> int:
        self.snap_id += 1
        return self.snap_id - 1

    def get(self, index: int, snap_id: int) -> int:
        cur = self.history[index]
        # 二分查找最后一个 snap_id <= target_snap 的记录
        lo, hi = 0, len(cur) - 1
        while lo < hi:
            mid = (lo + hi + 1) // 2
            if cur[mid][0] <= snap_id:
                lo = mid
            else:
                hi = mid - 1
        return cur[lo][1]


# Your SnapshotArray object will be instantiated and called as such:
# obj = SnapshotArray(length)
# obj.set(index,val)
# param_2 = obj.snap()
# param_3 = obj.get(index,snap_id)
# @lc code=end


#
# @lcpr case=start
# ["SnapshotArray","set","snap","set","get"][[3],[0,5],[],[0,6],[0,0]]\n
# @lcpr case=end

#
