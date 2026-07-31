/*
 * @lc app=leetcode.cn id=LCP 60 lang=golang
 * @lcpr version=30204
 *
 * [LCP 60] 力扣泡泡龙
 *
 * https://leetcode.cn/problems/WInSav/description/
 *
 * algorithms
 * Hard (20.56%)
 * Likes:    16
 * Dislikes: 0
 * Total Accepted:    1.5K
 * Total Submissions: 7.5K
 * Testcase Example:  '[6,0,3,null,8]'
 *
 * 欢迎各位勇者来到力扣城，本次试炼主题为「力扣泡泡龙」。
 *
 * 游戏初始状态的泡泡形如二叉树 `root`，每个节点值对应了该泡泡的分值。勇者最多可以击破一个节点泡泡，要求满足：
 * - 被击破的节点泡泡 **至多** 只有一个子节点泡泡
 * - 当被击破的节点泡泡有子节点泡泡时，则子节点泡泡将取代被击破泡泡的位置
 * ⁠   > 注：即整棵子树泡泡上移
 *
 * 请问在击破一个节点泡泡操作或无击破操作后，二叉泡泡树的最大「层和」是多少。
 *
 * **注意：**
 * - 「层和」为同一高度的所有节点的分值之和
 *
 * **示例 1：**
 * > 输入：`root = [6,0,3,null,8]`
 * >
 * > 输出：`11`
 * >
 * > 解释：勇者的最佳方案如图所示
 *
 * >![image.png](https://pic.leetcode.cn/1648180809-XSWPLu-image.png){:height="100px"}
 *
 *
 *
 * **示例 2：**
 * > 输入：`root = [5,6,2,4,null,null,1,3,5]`
 * >
 * > 输出：`9`
 * >
 * > 解释：勇者击破 6 节点，此时「层和」最大为 3+5+1 = 9
 *
 * >![image.png](https://pic.leetcode.cn/1648180769-TLpYop-image.png){:height="200px"}
 *
 *
 *
 * **示例 3：**
 * > 输入：`root = [-5,1,7]`
 * >
 * > 输出：`8`
 * >
 * > 解释：勇者不击破节点，「层和」最大为 1+7 = 8
 *
 *
 * **提示**：
 * - `2 <= 树中节点个数 <= 10^5`
 * - `-10000 <= 树中节点的值 <= 10000`
 *
 */

// @lcpr-template-start
package main

import "math"

type TreeNode struct {
	Val   int
	Left  *TreeNode
	Right *TreeNode
}

// @lcpr-template-end
// @lc code=start
/**
 * Definition for a binary tree node.
 * type TreeNode struct {
 *     Val int
 *     Left *TreeNode
 *     Right *TreeNode
 * }
 */

// getMaxLayerSum 计算击破至多一个节点后二叉树的最大层和。
//
// 整体解题思路：
// 击破候选节点 v（至多一个子节点）后，其唯一子节点的整棵子树上移一层。
// 记 S[k] 为原树第 k 层（根为第 0 层）的层和，sub(k) 为子树 v 在第 k 层的
// 分值之和，则操作后各层的新层和为：
//
//	new[k] = S[k] - sub(k) + sub(k+1)   （sub 超出子树范围时为 0）
//
// 若某层操作后为空层（原层全部移出且无下层移入），则该层不存在，不计入比较。
//
// 实现分三步：
//  1. 迭代后序遍历构建每层信息：每层节点按 DFS 先序排列，记录前缀和 preSum
//     与每个节点在下一层的后代区间 [left, right]，区间求和用前缀和差 O(1)
//     完成；同时收集所有候选节点（至多一个子节点）；
//  2. 不击破任何节点时的答案 = 所有非空层的最大层和；
//  3. 枚举候选节点逐层模拟上移：维护当前层子树区间 [left, right] 与子树贡献，
//     用前缀和计算新层和并更新答案。区间覆盖整层时更深各层的新层和均等于
//     原层和，直接终止；区间与先前处理过的区间相同（finishID 标记）时新层和
//     必然相同，也直接终止。同层各子树的区间互斥或嵌套（层状结构），
//     去重后总处理量 O(n)。
//
// 注意点：
//   - n ≤ 10^5，必须使用迭代遍历避免递归栈溢出；
//   - 每层数组下标 0 为哨兵（preSum=0），简化前缀和边界处理；
//   - 层和可能为负，答案初始化为最小整数值；
//   - 数值范围 [-10000, 10000]，层和与中间量均在 int 范围内。
func getMaxLayerSum(root *TreeNode) int {
	// 每层节点的元信息
	type levelInfo struct {
		preSum   int // 该层前缀和（含本节点）
		left     int // 下一层中本节点后代区间的起始位置
		right    int // 下一层中本节点后代区间的结束位置（回访时确定）
		finishID int // 去重标记：最后一次处理该区间端点的任务编号
	}
	// 候选击破目标
	type job struct {
		level  int // 候选节点所在层
		nodeID int // 候选节点在该层的位置
	}

	// ---- 迭代后序遍历：构建每层信息并收集候选节点 ----
	levelInfos := make([][]levelInfo, 0, 8)
	levelInfos = append(levelInfos, []levelInfo{{preSum: 0, left: -1, right: -1, finishID: -1}})
	jobs := make([]job, 0)

	type frame struct {
		node     *TreeNode
		level    int
		visited  bool // false=首次访问需登记，true=子节点已处理完毕
		hasLeft  bool
		hasRight bool
	}
	stack := []frame{{node: root}}
	for len(stack) > 0 {
		top := &stack[len(stack)-1]
		cur := top.node
		if !top.visited {
			// 确保 level 与 level+1 的层数组均存在
			for len(levelInfos) <= top.level+1 {
				levelInfos = append(levelInfos, []levelInfo{{preSum: 0, left: -1, right: -1, finishID: -1}})
			}
			lvl := levelInfos[top.level]
			levelInfos[top.level] = append(lvl, levelInfo{
				preSum:   lvl[len(lvl)-1].preSum + cur.Val,
				left:     len(levelInfos[top.level+1]),
				right:    -1,
				finishID: -1,
			})
			top.visited = true
			top.hasLeft = cur.Left != nil
			top.hasRight = cur.Right != nil
			// 先压右子节点再压左子节点，保证左子树先被处理
			if top.hasRight {
				stack = append(stack, frame{node: cur.Right, level: top.level + 1})
			}
			if top.hasLeft {
				stack = append(stack, frame{node: cur.Left, level: top.level + 1})
			}
		} else {
			// 回访：整棵子树处理完毕，登记候选资格与下一层后代区间的右端点
			nodeID := len(levelInfos[top.level]) - 1
			if !top.hasLeft || !top.hasRight {
				jobs = append(jobs, job{level: top.level, nodeID: nodeID})
			}
			levelInfos[top.level][nodeID].right = len(levelInfos[top.level+1]) - 1
			stack = stack[:len(stack)-1]
		}
	}

	// ---- 不击破任何节点时的最大层和（仅考虑非空层） ----
	ans := math.MinInt
	for _, lvl := range levelInfos {
		if len(lvl) > 1 {
			if s := lvl[len(lvl)-1].preSum; s > ans {
				ans = s
			}
		}
	}

	// ---- 枚举候选节点，逐层模拟整棵子树上移 ----
	for jobID, j := range jobs {
		level, left, right := j.level, j.nodeID, j.nodeID
		curSum := levelInfos[level][left].preSum - levelInfos[level][left-1].preSum
		for level < len(levelInfos) {
			if left > right { // 子树在更下层无节点
				break
			}
			lvl := levelInfos[level]
			li, ri := lvl[left], lvl[right]
			nextLeft, nextRight := li.left, ri.right
			curAll := lvl[len(lvl)-1].preSum // 整层总分值
			nextSum := 0
			if nextLeft <= nextRight {
				nl := levelInfos[level+1]
				nextSum = nl[nextRight].preSum - nl[nextLeft-1].preSum
			}
			// 新层和 = 原层和 - 移出的子树部分 + 从下层移入的子树部分；
			// 原层全部移出且无下层移入时该层为空，不计入比较
			if !(curAll == curSum && nextSum == 0) {
				if v := curAll - curSum + nextSum; v > ans {
					ans = v
				}
			}
			// 子树覆盖整层：更深各层的新层和均等于原层和，无需继续
			if right-left+1 == len(lvl)-1 {
				break
			}
			// 相同区间此前已被处理过：新层和必然相同，直接终止
			if li.finishID != -1 && li.finishID == ri.finishID {
				break
			}
			lvl[left].finishID = jobID
			lvl[right].finishID = jobID
			left, right = nextLeft, nextRight
			curSum = nextSum
			level++
		}
	}
	return ans
}

// @lc code=end

/*
// @lcpr case=start
// [6,0,3,null,8]`>\n
// @lcpr case=end

// @lcpr case=start
// [5,6,2,4,null,null,1,3,5]`>\n
// @lcpr case=end

// @lcpr case=start
// [-5,1,7]`>\n
// @lcpr case=end

*/
