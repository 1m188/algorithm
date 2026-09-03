#
# @lc app=leetcode.cn id=1373 lang=python3
# @lcpr version=30204
#
# [1373] 二叉搜索子树的最大键值和
#
# https://leetcode.cn/problems/maximum-sum-bst-in-binary-tree/description/
#
# algorithms
# Hard (50.02%)
# Likes:    236
# Dislikes: 0
# Total Accepted:    40.9K
# Total Submissions: 81.8K
# Testcase Example:  '[1,4,3,2,4,2,5,null,null,null,null,null,null,4,6]'
#
# 给你一棵以 root 为根的 二叉树 ，请你返回 任意 二叉搜索子树的最大键值和。
#
# 二叉搜索树的定义如下：
#
#
# 任意节点的左子树中的键值都 小于 此节点的键值。
# 任意节点的右子树中的键值都 大于 此节点的键值。
# 任意节点的左子树和右子树都是二叉搜索树。
#
#
#
#
# 示例 1：
#
#
#
# 输入：root = [1,4,3,2,4,2,5,null,null,null,null,null,null,4,6]
# 输出：20
# 解释：键值为 3 的子树是和最大的二叉搜索树。
#
#
# 示例 2：
#
#
#
# 输入：root = [4,3,null,1,2]
# 输出：2
# 解释：键值为 2 的单节点子树是和最大的二叉搜索树。
#
#
# 示例 3：
#
# 输入：root = [-4,-2,-5]
# 输出：0
# 解释：所有节点键值都为负数，和最大的二叉搜索树为空。
#
#
# 示例 4：
#
# 输入：root = [2,1,3]
# 输出：6
#
#
# 示例 5：
#
# 输入：root = [5,4,8,3,null,6,3]
# 输出：7
#
#
#
#
# 提示：
#
#
# 每棵树有 1 到 40000 个节点。
# 每个节点的键值在 [-4 * 10^4 , 4 * 10^4] 之间。
#
#
#


# @lcpr-template-start
from typing import Optional


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


# @lcpr-template-end
# @lc code=start
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def maxSumBST(self, root: Optional[TreeNode]) -> int:
        ans = 0

        def dfs(node: Optional[TreeNode]):
            nonlocal ans
            if not node:
                return True, 0, float("inf"), float("-inf")

            left_bst, left_sum, left_min, left_max = dfs(node.left)
            right_bst, right_sum, right_min, right_max = dfs(node.right)

            if left_bst and right_bst and left_max < node.val < right_min:
                cur_sum = left_sum + node.val + right_sum
                ans = max(ans, cur_sum)
                cur_min = min(left_min, node.val)
                cur_max = max(right_max, node.val)
                return True, cur_sum, cur_min, cur_max
            else:
                return False, 0, 0, 0

        dfs(root)
        return ans


# @lc code=end


#
# @lcpr case=start
# [1,4,3,2,4,2,5,null,null,null,null,null,null,4,6]\n
# @lcpr case=end

# @lcpr case=start
# [4,3,null,1,2]\n
# @lcpr case=end

# @lcpr case=start
# [-4,-2,-5]\n
# @lcpr case=end

# @lcpr case=start
# [2,1,3]\n
# @lcpr case=end

# @lcpr case=start
# [5,4,8,3,null,6,3]\n
# @lcpr case=end

#
