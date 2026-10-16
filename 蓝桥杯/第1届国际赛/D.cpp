/*
 * 试题D：捕鱼达人
 *
 * 【题目描述】
 *   平面上有 n 条鱼，第 i 条鱼的坐标为 (x_i, y_i)。
 *   每个时刻，小明可以选择一条还在平面中的鱼，向这个位置撒一张网，
 *   这条鱼将被捕到网中，同时与这条鱼距离（欧氏距离）不超过 R 的所有鱼
 *   都被捕到网中。被捕的鱼被收走，从平面中消失。
 *   注意：小明只能选择一条在平面中的鱼（未被收走的）撒网。
 *   问他最少撒几次网能捕到所有的鱼。
 *
 * 【输入格式】
 *   第一行两个整数 n, R，表示鱼的条数和网的捕鱼距离。
 *   接下来 n 行，每行两个整数，表示一条鱼的坐标。
 *
 * 【输出格式】
 *   一行一个整数，表示最少的撒网次数。
 *
 * 【数据范围】
 *   1 ≤ n ≤ 8  (20%)；1 ≤ n ≤ 12 (40%)；1 ≤ n ≤ 25 (60%)；
 *   另 40%：1 ≤ n ≤ 50，且鱼的位置随机均匀分布；
 *   |x_i|, |y_i| ≤ 1000，R ≤ 2000。
 *
 * 【样例】
 *   输入：           输出：
 *     3 4              2
 *     0 0
 *     2 3
 *    -5 -3
 *
 * 【求解思路】
 *   这是经典的「最小集合覆盖」问题（NP-hard）：以第 i 条鱼为中心能捕到的
 *   鱼构成集合 mask[i]，要用最少的集合覆盖全部 n 条鱼。
 *
 *   1) 距离判定全部用整数运算：dx*dx + dy*dy ≤ R*R，避免浮点误差。
 *      集合统一用 64 位无符号整数的位掩码表示（n ≤ 50 < 64）。
 *
 *   2) 用 IDA*（迭代加深 + 剪枝）逐层尝试答案 d = 1, 2, 3, …
 *      搜索状态只记录「已被捕走的鱼集」covered。
 *
 *   3) 三个关键剪枝：
 *      (a) 必捕点分支：取一个尚未被捕的鱼 p，则下一步必然要用某个能覆盖 p 的
 *          中心撒网；因此只枚举「满足 p ∈ mask[c] 且 c 尚未被捕」的 c，
 *          而不是枚举所有网。非候选分支被整体砍掉。
 *      (b) 未捕才能撒网：题目限定网的中心必须是还在平面里的鱼，故 c ∉ covered
 *          才可选用（这也是搜索正确性的前提）。
 *      (c) 下界剪枝：设剩余未捕鱼数为 remCnt、单次撒网在剩余鱼中最多的覆盖数
 *          为 mx，则还需至少 ceil(remCnt / mx) 次；超过剩余深度即可回溯。
 *
 *      注意：这里不能使用「mask 包含关系」的支配剪枝。虽然 mask[c1] ⊆ mask[c2]
 *      看似 c1 更差，但本题限制「网心必须是尚未被捕的鱼」，一旦 c2 在后续被别
 *      的网捕走就不能再作为中心，而 c1 仍可用，包含关系不再意味着单调支配。
 *      实测加上该剪枝会漏解（随机对拍出现 IDA 结果偏大），故必须不做此剪枝。
 *
 *   4) 结合 MRV 启发式：优先选取「可选中心最少」的未捕鱼作为必捕点 p，
 *      使分支更窄、搜索更快。
 *
 *   复杂度：最坏为指数级，但配合上述剪枝，在 n ≤ 50（尤其随机均匀分布）的
 *   数据规模下能在时限内完成；每个网至少能捕到中心鱼自身，故答案 ≤ n。
 */

#include <climits>
#include <cstdio>
using namespace std;

static int n;
static long long px[55], py[55];
static unsigned long long masks[55]; // masks[i]：以第 i 条鱼为中心撒网能捕到的鱼集
static unsigned long long FULL;      // 全部鱼的集合

static inline int pc(unsigned long long v) { return __builtin_popcountll(v); }

// covered：已捕走的鱼集；depth：还剩几次撒网机会
static bool dfs(unsigned long long covered, int depth) {
    if (covered == FULL) return true; // 已捕完
    if (depth == 0) return false;     // 没机会了

    unsigned long long rem = FULL & ~covered; // 尚未捕到的鱼
    int remCnt = pc(rem);

    // (d) 下界剪枝：单次最多覆盖 mx 条剩余鱼（中心必须是未捕的鱼）
    int mx = 0;
    for (int i = 0; i < n; i++) {
        if ((covered >> i) & 1ULL) continue;
        int c = pc(masks[i] & rem);
        if (c > mx) mx = c;
    }
    if (mx == 0) return false;
    if ((remCnt + mx - 1) / mx > depth) return false; // ceil(remCnt/mx) > depth

    // MRV：选「可选中心最少」的未捕鱼作为必捕点，让分支最窄
    int pick = -1, bestCnt = INT_MAX;
    unsigned long long t = rem;
    while (t) {
        int p = __builtin_ctzll(t);
        t &= t - 1;
        int cnt = 0;
        for (int i = 0; i < n; i++)
            if (!((covered >> i) & 1ULL) && ((masks[i] >> p) & 1ULL)) cnt++;
        if (cnt < bestCnt) {
            bestCnt = cnt;
            pick = p;
            if (cnt == 1) break; // 只有自己可选，已是最优
        }
    }
    if (pick < 0) return false;

    // (a)(b) 枚举能覆盖 pick 的未捕鱼作为中心
    // （注意：此处不做 mask 包含关系的支配剪枝，原因见文件头说明）
    for (int i = 0; i < n; i++) {
        if ((covered >> i) & 1ULL) continue;        // (b) 已捕走的鱼不能作中心
        if (!((masks[i] >> pick) & 1ULL)) continue; // (a) 必须能覆盖 pick
        if (dfs(covered | masks[i], depth - 1)) return true;
    }
    return false;
}

int main() {
    long long R;
    if (scanf("%d %lld", &n, &R) != 2) return 0;
    if (n <= 0) {
        printf("0\n");
        return 0;
    }
    for (int i = 0; i < n; i++) {
        if (scanf("%lld %lld", &px[i], &py[i]) != 2) return 0;
    }

    long long R2 = R * R; // 用平方比较，全程整数运算
    for (int i = 0; i < n; i++) {
        unsigned long long msk = 0;
        for (int j = 0; j < n; j++) {
            long long dx = px[i] - px[j], dy = py[i] - py[j];
            if (dx * dx + dy * dy <= R2) msk |= 1ULL << j;
        }
        masks[i] = msk;
    }
    FULL = (1ULL << n) - 1; // n ≤ 50 < 64

    // 迭代加深：答案最多为 n（每次至少捕到中心鱼自身）
    for (int d = 1; d <= n; d++) {
        if (dfs(0ULL, d)) {
            printf("%d\n", d);
            return 0;
        }
    }
    printf("%d\n", n);
    return 0;
}
