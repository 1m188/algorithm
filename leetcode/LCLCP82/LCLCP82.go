/*
 * @lc app=leetcode.cn id=LCP 82 lang=golang
 * @lcpr version=30204
 *
 * [LCP 82] 万灵之树
 *
 * https://leetcode.cn/problems/cnHoX6/description/
 *
 * algorithms
 * Hard (14.82%)
 * Likes:    19
 * Dislikes: 0
 * Total Accepted:    1.6K
 * Total Submissions: 10.6K
 * Testcase Example:  '[2,3]\n100000007\n11391299'
 *
 * 探险家小扣终于来到了万灵之树前，挑战最后的谜题。
 * 已知小扣拥有足够数量的链接节点和 `n` 颗幻境宝石，`gem[i]` 表示第 `i`
 * 颗宝石的数值。现在小扣需要使用这些链接节点和宝石组合成一颗二叉树，其组装规则为：
 * - 链接节点将作为二叉树中的非叶子节点，且每个链接节点必须拥有 `2` 个子节点；
 * - 幻境宝石将作为二叉树中的叶子节点，所有的幻境宝石都必须被使用。
 *
 * 能量首先进入根节点，而后将按如下规则进行移动和记录：
 * - 若能量首次到达该节点时：
 * ⁠   - 记录数字 `1`；
 * ⁠   - 若该节点为叶节点，将额外记录该叶节点的数值；
 * - 若存在未到达的子节点，则选取未到达的一个子节点（优先选取左子节点）进入；
 * - 若无子节点或所有子节点均到达过，此时记录 `9`，并回到当前节点的父节点（若存在）。
 *
 * 如果最终记下的数依序连接成一个整数 `num`，满足 $num \mod~p=target$，则视为解开谜题。
 * 请问有多少种二叉树的组装方案，可以使得最终记录下的数字可以解开谜题
 *
 * **注意：**
 * - 两棵结构不同的二叉树，作为不同的组装方案
 * - 两棵结构相同的二叉树且存在某个相同位置处的宝石编号不同，也作为不同的组装方案
 * - 可能存在数值相同的两颗宝石
 *
 * **示例 1：**
 * > 输入：`gem = [2,3]`
 * > `p = 100000007`
 * > `target = 11391299`
 * >
 * > 输出：`1`
 * >
 * > 解释：
 * > 包含 `2` 个叶节点的结构只有一种。
 * > 假设 B、C 节点的值分别为 3、2，对应 target 为 11391299，如下图所示。
 * > 11391299 % 100000007 = 11391299，满足条件;
 * > 假设 B、C 节点的值分别为 2、3，对应 target 为 11291399;
 * > 11291399 % 100000007 = 11291399，不满足条件；
 * > 因此只存在 1 种方案，返回 1
 * ![万灵
 * (1).gif](https://pic.leetcode.cn/1682397079-evMssw-%E4%B8%87%E7%81%B5%20\(1\).gif){:height=300px}
 *
 *
 * **示例 2：**
 * > 输入：`gem = [3,21,3]`
 * > `p = 7`
 * > `target = 5`
 * >
 * > 输出：`4`
 * >
 * > 解释：
 * 包含 `3` 个叶节点树结构有两种，列举如下：
 * 满足条件的组合有四种情况：
 * > 当结构为下图（1）时：叶子节点的值为 [3,3,21] 或 [3,3,21]，得到的整数为 `11139139912199`。
 * > 当结构为下图（2）时：叶子节点的值为 [21,3,3] 或 [21,3,3]，得到的整数为 `11219113913999`。
 *
 * ![image.png](https://pic.leetcode.cn/1682322894-vfqJIV-image.png){:width=500px}
 *
 *
 * **提示：**
 * - `1 <= gem.length <= 9`
 * - `0 <= gem[i] <= 10^9`
 * - `1 <= p <= 10^9`，保证 $p$ 为素数。
 * - `0 <= target < p`
 * - 存在 2 组 `gem.length == 9` 的用例
 */

// @lcpr-template-start
package main

import (
	"math/bits"
	"sort"
)

// @lcpr-template-end
// @lc code=start

// treeOfInfiniteSouls 统计满足 num % p == target 的二叉树组装方案数。
//
// 整体解题思路：
// 满二叉树（每个链接节点恰有 2 个子节点）以 n 颗宝石作为叶子节点，深度优先遍历
// 生成的编码串满足：
//   - 叶子节点："1" + 宝石数值 + "9"
//   - 内部节点："1" + 左子树编码 + 右子树编码 + "9"
//
// 任取叶子集合 S 的子树，其编码串长度只取决于宝石的十进制位数：
// len(S) = Σdigits(i) + 4|S| - 2（每个叶子贡献 2+digits，每个内部节点贡献 2）。
// 记 b(S) 为子树编码对应的整数模 p，左、右子树分别为 L、R，则：
//
//	b(S) = (10^(lenL+lenR+1) + b(L)*10^(lenR+1) + b(R)*10 + 9) mod p
//
// n ≤ 9，采用子集 DP + meet-in-the-middle：
//  1. 对大小 ≤ 6 的所有子集，枚举有序划分（左子树/右子树）全量构建
//     (模值 -> 方案数) 排序列表 dp[mask]；
//  2. 大小 7、8 的子集不落表，递归函数 countB 按需计算：拆分后只迭代已落表的
//     一侧，另一侧通过 10 的模逆元反解所需模值后查表/递归，递归深度至多 2 层；
//  3. 全集合同样按有序划分累加各拆分方案数。
//
// 特判：p=2 或 p=5 时 10 无模逆元；但编码串恒以根节点的 "9" 结尾，
// 故 num % 2 = 1、num % 5 = 4，所有方案同余，答案要么是总方案数
// Catalan(n-1)*n!，要么是 0。
//
// 注意点：
//   - 左右子树有序，枚举 mask 的全部非空真子集作为左子树即覆盖所有树结构；
//   - 不同拆分可能得到相同模值，需按模值排序后合并方案数；
//   - 相减结果可能为负，须先规范到 [0, p) 再乘模逆元；
//   - 宝石数值可为 0（位数为 1），数值相同的不同宝石仍按编号区分；
//   - 答案最大为 Catalan(8)*9! = 518918400，int 即可容纳；
//   - p 为素数且 p≠2,5 时 gcd(10,p)=1，10 的逆元由费马小定理求得。
func treeOfInfiniteSouls(gem []int, p int, target int) int {
	n := len(gem)

	// 特判：p=2 或 p=5 时所有编码的末位数字恒为 9（根节点的退出记录），
	// 因此 num % 2 = 1、num % 5 = 4，与宝石数值和树结构无关。
	if p == 2 || p == 5 {
		catalan := [9]int{1, 1, 2, 5, 14, 42, 132, 429, 1430}
		fact := [10]int{1, 1, 2, 6, 24, 120, 720, 5040, 40320, 362880}
		if target == 9%p {
			return catalan[n-1] * fact[n]
		}
		return 0
	}

	// 每颗宝石的十进制位数（0 视为 1 位）
	digit := make([]int, n)
	totalDigits := 0
	for i, v := range gem {
		d := 1
		for v >= 10 {
			v /= 10
			d++
		}
		digit[i] = d
		totalDigits += d
	}

	// pow10[i] = 10^i mod p，编码串最大长度为 totalDigits + 4n - 2
	maxLen := totalDigits + 4*n - 2
	pow10 := make([]int, maxLen+1)
	pow10[0] = 1
	for i := 1; i <= maxLen; i++ {
		pow10[i] = pow10[i-1] * 10 % p
	}

	totalMasks := 1 << n

	// 每个子集的宝石位数总和、宝石个数、编码串长度以及 10^len 模 p
	sumDigits := make([]int, totalMasks)
	popcnt := make([]int, totalMasks)
	lenMask := make([]int, totalMasks)
	aVal := make([]int, totalMasks)
	for mask := 1; mask < totalMasks; mask++ {
		lsb := mask & -mask
		i := bits.TrailingZeros(uint(lsb))
		prev := mask ^ lsb
		sumDigits[mask] = sumDigits[prev] + digit[i]
		popcnt[mask] = popcnt[prev] + 1
		lenMask[mask] = sumDigits[mask] + 4*popcnt[mask] - 2
		aVal[mask] = pow10[lenMask[mask]]
	}

	// 快速幂取模，用于计算模逆元（费马小定理：a^(p-2) 即 a 的逆元）
	modPow := func(base, exp int) int {
		res := 1
		for ; exp > 0; exp >>= 1 {
			if exp&1 == 1 {
				res = res * base % p
			}
			base = base * base % p
		}
		return res
	}

	inv10 := modPow(10, p-2)
	invA := make([]int, totalMasks)
	for mask := 1; mask < totalMasks; mask++ {
		invA[mask] = modPow(aVal[mask], p-2)
	}

	// (模值, 方案数) 排序列表
	type entry struct {
		b   int
		cnt int
	}

	// 按子集大小分组，便于从小到大递推构建 dp
	masksBySize := make([][]int, n+1)
	for mask := 1; mask < totalMasks; mask++ {
		masksBySize[popcnt[mask]] = append(masksBySize[popcnt[mask]], mask)
	}

	// dp[mask] 仅对大小 ≤ maxStore 的子集全量构建；更大的子集按需递归计算
	maxStore := min(6, n)
	dp := make([][]entry, totalMasks)
	for i, v := range gem {
		mask := 1 << i
		b := (pow10[digit[i]+1] + v*10 + 9) % p
		dp[mask] = []entry{{b, 1}}
	}
	for sz := 2; sz <= maxStore; sz++ {
		for _, mask := range masksBySize[sz] {
			// 先统计原始条目数，一次性分配避免多次扩容
			capCnt := 0
			for sub := (mask - 1) & mask; sub > 0; sub = (sub - 1) & mask {
				capCnt += len(dp[sub]) * len(dp[mask^sub])
			}
			entries := make([]entry, 0, capCnt)
			for sub := (mask - 1) & mask; sub > 0; sub = (sub - 1) & mask {
				other := mask ^ sub
				// b = (10*aL*aR + 9) + bL*(10*aR) + bR*10 (mod p)
				coef := 10 * aVal[other] % p
				base := (10*aVal[sub]%p*aVal[other] + 9) % p
				for _, e := range dp[sub] {
					term := (base + coef*e.b) % p
					for _, f := range dp[other] {
						entries = append(entries, entry{(term + 10*f.b) % p, e.cnt * f.cnt})
					}
				}
			}
			// 按模值排序后合并相同模值的方案数
			sort.Slice(entries, func(i, j int) bool { return entries[i].b < entries[j].b })
			merged := entries[:0]
			for _, e := range entries {
				if k := len(merged); k > 0 && merged[k-1].b == e.b {
					merged[k-1].cnt += e.cnt
				} else {
					merged = append(merged, e)
				}
			}
			dp[mask] = merged
		}
	}

	// 在排序列表中二分查找模值 b 对应的方案数
	lookup := func(vec []entry, b int) int {
		i := sort.Search(len(vec), func(i int) bool { return vec[i].b >= b })
		if i < len(vec) && vec[i].b == b {
			return vec[i].cnt
		}
		return 0
	}

	// 将任意整数规范到 [0, p)
	mod := func(x int) int {
		x %= p
		if x < 0 {
			x += p
		}
		return x
	}

	// countB 统计子树 mask 上产生模值 need 的方案数：
	// 大小 ≤ maxStore 直接查表；更大的子集枚举有序拆分，只迭代已落表的一侧，
	// 另一侧按公式反解所需模值（乘 10 的逆元）后查表或递归。
	var countB func(mask, need int) int
	countB = func(mask, need int) int {
		if popcnt[mask] <= maxStore {
			return lookup(dp[mask], need)
		}
		total := 0
		for sub := (mask - 1) & mask; sub > 0; sub = (sub - 1) & mask {
			other := mask ^ sub
			coef := 10 * aVal[other] % p
			base := (10*aVal[sub]%p*aVal[other] + 9) % p
			if popcnt[sub] <= maxStore &&
				(popcnt[other] > maxStore || len(dp[sub]) <= len(dp[other])) {
				// 迭代左侧 dp[sub]，右侧反解后递归/查表
				for _, e := range dp[sub] {
					needOther := mod(need-base-coef*e.b) * inv10 % p
					cntOther := lookup(dp[other], needOther)
					if popcnt[other] > maxStore {
						cntOther = countB(other, needOther)
					}
					total += e.cnt * cntOther
				}
			} else {
				// 迭代右侧 dp[other]（该侧必已落表），左侧反解后递归/查表
				invCoef := inv10 * invA[other] % p
				for _, e := range dp[other] {
					needSub := mod(need-base-10*e.b) * invCoef % p
					cntSub := lookup(dp[sub], needSub)
					if popcnt[sub] > maxStore {
						cntSub = countB(sub, needSub)
					}
					total += e.cnt * cntSub
				}
			}
		}
		return total
	}

	full := totalMasks - 1
	if n <= maxStore {
		return lookup(dp[full], target)
	}

	// 全集：枚举有序拆分（L 为左子树、R 为右子树），累加各拆分方案数
	ans := 0
	for L := 1; L < full; L++ {
		R := full ^ L
		coef := 10 * aVal[R] % p
		base := (10*aVal[L]%p*aVal[R] + 9) % p
		if popcnt[L] <= maxStore && popcnt[R] <= maxStore {
			// 两侧均已落表：迭代较小的一侧，另一侧二分反查
			if len(dp[L]) <= len(dp[R]) {
				for _, e := range dp[L] {
					ans += e.cnt * lookup(dp[R], mod(target-base-coef*e.b)*inv10%p)
				}
			} else {
				invCoef := inv10 * invA[R] % p
				for _, e := range dp[R] {
					ans += e.cnt * lookup(dp[L], mod(target-base-10*e.b)*invCoef%p)
				}
			}
		} else if popcnt[L] <= popcnt[R] {
			// 左侧为已落表的小子树，右侧（7 或 8）递归计数
			for _, e := range dp[L] {
				ans += e.cnt * countB(R, mod(target-base-coef*e.b)*inv10%p)
			}
		} else {
			// 右侧为已落表的小子树，左侧（7 或 8）递归计数
			invCoef := inv10 * invA[R] % p
			for _, e := range dp[R] {
				ans += e.cnt * countB(L, mod(target-base-10*e.b)*invCoef%p)
			}
		}
	}
	return ans
}

// @lc code=end

// @lc code=end

/*
// @lcpr case=start
// [2\n11391299`>\n
// @lcpr case=end

// @lcpr case=start
// [3,21\n5`>\n
// @lcpr case=end

*/
