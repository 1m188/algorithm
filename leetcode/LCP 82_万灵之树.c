/*
 * @lc app=leetcode.cn id=LCP 82 lang=c
 * @lcpr version=30204
 *
 * [LCP 82] 万灵之树
 *
 * https://leetcode.cn/problems/cnHoX6/description/
 *
 * algorithms
 * Hard (15.26%)
 * Likes:    19
 * Dislikes: 0
 * Total Accepted:    1.7K
 * Total Submissions: 10.8K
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
#include <stdlib.h>
#include <string.h>

// @lcpr-template-end
// @lc code=start

// 状态对：b = 子树记录数字对 p 取模的余数，cnt = 达到该余数的方案数
typedef struct {
    int b;
    int cnt;
} Entry;

static int n;
static int modp;
static int tgt;
static int dgt[9];    // 各宝石的十进制位数
static int leaf_b[9]; // 单叶树（"1" + 值 + "9"）的余数
static int pow10tab[256];
static int sumd[512];  // 子集的位数和
static int a_val[512]; // a[mask] = 10^(字符串长度) mod p
static int inv_a[512]; // a_val[mask] 的逆元
static int inv10;
static Entry *dpp[512]; // 每个 mask 的（已排序去重）余数分布
static int dn[512];
static Entry tmp[30240];

static int cmp_entry(const void *x, const void *y) {
    int a = ((const Entry *)x)->b, b = ((const Entry *)y)->b;
    return (a > b) - (a < b);
}

static int lookup(const Entry *arr, int len, int b) {
    int lo = 0, hi = len - 1;
    while (lo <= hi) {
        int mid = (lo + hi) >> 1;
        if (arr[mid].b < b)
            lo = mid + 1;
        else if (arr[mid].b > b)
            hi = mid - 1;
        else
            return arr[mid].cnt;
    }
    return 0;
}

static int mod_pow(long long base, int exp) {
    long long r = 1;
    while (exp > 0) {
        if (exp & 1)
            r = r * base % modp;
        base = base * base % modp;
        exp >>= 1;
    }
    return (int)r;
}

static long long count_b(int mask, int need);

// 统计宝石集合 mask 的所有组装方案中余数恰为 need 的方案数。
// 大小 <= 6 的集合直接查表；大小 7/8 遍历有序划分，
// 迭代已存储的一侧，另一侧通过二分或递归求解。
static long long count_b(int mask, int need) {
    int sz = __builtin_popcount(mask);
    if (sz <= 6)
        return lookup(dpp[mask], dn[mask], need);

    long long total = 0;
    for (int sub = (mask - 1) & mask; sub > 0; sub = (sub - 1) & mask) {
        int other = mask ^ sub;
        int szs = __builtin_popcount(sub);
        int szo = sz - szs;
        // 合并公式：b = C + coeff * bL + 10 * bR (mod p)
        long long C =
            ((10LL * a_val[sub] % modp) * a_val[other] % modp + 9) % modp;
        long long coeff = 10LL * a_val[other] % modp;

        if (szs <= 6 && (szo > 6 || dn[sub] <= dn[other])) {
            // 迭代 sub 侧，other 侧二分（已存）或递归
            for (int i = 0; i < dn[sub]; i++) {
                long long need2 =
                    ((long long)need - C - coeff * dpp[sub][i].b) % modp;
                if (need2 < 0)
                    need2 += modp;
                need2 = need2 * inv10 % modp;
                long long cnt2 = (szo <= 6)
                                     ? lookup(dpp[other], dn[other], (int)need2)
                                     : count_b(other, (int)need2);
                total += (long long)dpp[sub][i].cnt * cnt2;
            }
        } else {
            // 迭代 other 侧，sub 侧二分（已存）或递归
            int inv_coeff = (int)((long long)inv10 * inv_a[other] % modp);
            for (int j = 0; j < dn[other]; j++) {
                long long need2 =
                    ((long long)need - C - 10LL * dpp[other][j].b) % modp;
                if (need2 < 0)
                    need2 += modp;
                need2 = need2 * inv_coeff % modp;
                long long cnt1 = (szs <= 6)
                                     ? lookup(dpp[sub], dn[sub], (int)need2)
                                     : count_b(sub, (int)need2);
                total += (long long)dpp[other][j].cnt * cnt1;
            }
        }
    }
    return total;
}

int treeOfInfiniteSouls(int *gem, int gemSize, int p, int target) {
    n = gemSize;
    modp = p;
    tgt = target;
    for (int i = 0; i < 512; i++) {
        dn[i] = 0;
        dpp[i] = NULL;
    }

    // 各宝石的十进制位数（0 记为 1 位）
    for (int i = 0; i < n; i++) {
        int g = gem[i];
        int d = 1;
        for (long long x = g; x >= 10; x /= 10)
            d++;
        dgt[i] = d;
    }

    // p = 2 或 5 时 10 ≡ 0 (mod p)，数字串只有最低位（固定为 9）有效，
    // 所有方案的余数恒为 9 % p，答案为总方案数或 0。
    if (p == 2 || p == 5) {
        static const int catalan[9] = {1, 1, 2, 5, 14, 42, 132, 429, 1430};
        static const int fact[10] = {1, 1, 2, 6, 24, 120, 720, 5040, 40320,
                                     362880};
        return (target == 9 % p) ? catalan[n - 1] * fact[n] : 0;
    }

    // 预计算 10 的幂
    pow10tab[0] = 1;
    for (int k = 1; k < 256; k++)
        pow10tab[k] = (int)((long long)pow10tab[k - 1] * 10 % p);

    // 单叶树："1" + 值 + "9" 共 d+2 位
    for (int i = 0; i < n; i++) {
        long long g = gem[i] % p;
        leaf_b[i] = (int)(((long long)pow10tab[dgt[i] + 1] + 10 * g + 9) % p);
    }

    // 每个 mask 的位数和与 a 值（字符串长度只依赖宝石集合）
    int full = (1 << n) - 1;
    for (int mask = 1; mask <= full; mask++) {
        int lsb = mask & -mask;
        sumd[mask] = sumd[mask ^ lsb] + dgt[__builtin_ctz(lsb)];
    }
    for (int mask = 1; mask <= full; mask++) {
        int len = 4 * __builtin_popcount(mask) - 2 + sumd[mask];
        a_val[mask] = pow10tab[len];
        inv_a[mask] = mod_pow(a_val[mask], p - 2);
    }
    inv10 = mod_pow(10, p - 2);

    // 叶子集合的分布
    for (int i = 0; i < n; i++) {
        int mask = 1 << i;
        dpp[mask] = (Entry *)malloc(sizeof(Entry));
        dpp[mask][0].b = leaf_b[i];
        dpp[mask][0].cnt = 1;
        dn[mask] = 1;
    }

    // 自底向上合并（仅存储大小 <= 6 的集合，大小 7/8 由 count_b 按需计算）
    int max_store = n < 6 ? n : 6;
    for (int sz = 2; sz <= max_store; sz++) {
        for (int mask = 1; mask <= full; mask++) {
            if (__builtin_popcount(mask) != sz)
                continue;
            int tn = 0;
            // 遍历根的有序划分，两两合并
            for (int sub = (mask - 1) & mask; sub > 0;
                 sub = (sub - 1) & mask) {
                int other = mask ^ sub;
                long long C = ((10LL * a_val[sub] % p) * a_val[other] % p +
                               9) %
                              p;
                long long coeff = 10LL * a_val[other] % p;
                const Entry *dl = dpp[sub];
                const Entry *dr = dpp[other];
                for (int i = 0; i < dn[sub]; i++)
                    for (int j = 0; j < dn[other]; j++) {
                        tmp[tn].b =
                            (int)((C + coeff * dl[i].b + 10LL * dr[j].b) % p);
                        tmp[tn].cnt = dl[i].cnt * dr[j].cnt;
                        tn++;
                    }
            }
            // 排序去重，相同余数的方案数合并
            qsort(tmp, (size_t)tn, sizeof(Entry), cmp_entry);
            int un = 0;
            for (int i = 0; i < tn; i++) {
                if (un > 0 && tmp[un - 1].b == tmp[i].b)
                    tmp[un - 1].cnt += tmp[i].cnt;
                else
                    tmp[un++] = tmp[i];
            }
            dpp[mask] = (Entry *)malloc((size_t)un * sizeof(Entry));
            memcpy(dpp[mask], tmp, (size_t)un * sizeof(Entry));
            dn[mask] = un;
        }
    }

    long long ans;
    if (n <= max_store)
        ans = lookup(dpp[full], dn[full], tgt);
    else
        ans = count_b(full, tgt);

    for (int mask = 1; mask <= full; mask++)
        free(dpp[mask]);
    return (int)ans;
}
// @lc code=end

/*
// @lcpr case=start
// [2\n11391299`>\n
// @lcpr case=end

// @lcpr case=start
// [3,21\n5`>\n
// @lcpr case=end

 */
