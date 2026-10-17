/*
 * 蓝桥杯 第2届国际赛 试题D：汉诺塔问题
 * =====================================================================
 *
 * 【题意】
 *   经典三柱汉诺塔：n 个大小不同的盘子按序放在柱 A（下大上小），
 *   要全部移到柱 C，最少需要 2^n - 1 步，且达到最少步数的移动方案
 *   **唯一**。题面给出该唯一方案的形式（n=3 时为
 *       A->C, A->B, C->B, A->C, B->A, B->C, A->C）。
 *   给定 n 与 x, y（1 <= x <= y <= 2^n - 1，且 y <= 10^18），问第 x 步
 *   到第 y 步（含两端）之间：A->B、A->C、B->A、B->C、C->A、C->B
 *   各发生多少次，按此顺序输出 6 个整数。
 *
 *   样例：n=3, x=2, y=6 → 第 2~6 步为 A->B, C->B, A->C, B->A, B->C，
 *   计数 1 1 1 1 0 1，与样例输出一致。
 *
 * 【算法】
 *   n 可达 100、y 可达 10^18，总步数 2^n-1 天文数字，必须**递归计数**
 *   而非模拟。最优方案有标准的唯一递归结构：
 *       solve(n, s, d) = solve(n-1, s, a) ++ [ s->d ] ++ solve(n-1, a, d)
 *   其中 a 是第三根柱子（三根柱编号 0/1/2，a = 3 - s - d）。
 *
 *   定义两个计数工具：
 *     1) full[n][s][d]：把 n 个盘从 s 完整移到 d 的整段序列中，6 种
 *        有向移动各出现多少次。按 n 从小到大递推：
 *            full[n][s][d] = full[n-1][s][a] + (s->d 一次) + full[n-1][a][d]
 *        状态只有 100*6 = 600 个，O(n) 时间即可全部算好。
 *        注意单个类型的次数可达 2^99 量级，必须用 __int128 存储。
 *     2) pref(n, s, d, m)：上述序列的**前 m 步**中各类型次数（m <= 2^n-1）：
 *            若 m <= len(n-1)                → 只落在前半段：
 *                                               pref(n-1, s, a, m)
 *            否则                            → 前半段整段 + 中间 s->d 一步
 *                                               + （若还有剩余）后半段前缀
 *                                               pref(n-1, a, d, m - len(n-1) - 1)
 *        每层递归 n 减 1、至多一个 pref 子调用，深度 <= n，总共 O(n)。
 *
 *   最终答案 = pref(n, A, C, y) - pref(n, A, C, x-1)。
 *   答案中每个计数不超过 y-x+1 <= 10^18，转 long long 输出安全。
 *
 * 【长度截断细节】
 *   len(k) = 2^k - 1 在 k >= 60 时超出 unsigned long long 的有效比较
 *   范围，但由于查询的 m <= 10^18 < 2^60 - 1，把 len(k) 在 k >= 60 时
 *   截断为 4*10^18（仍 > 任何可能的 m）不影响任何比较结果：
 *     · m <= 截断值 ⇔ 真实 len(k) >= m（两者都成立）；
 *     · 若走到 "m > half" 分支，则 half 必为精确值（half < m <= 10^18）。
 *
 * 【复杂度】
 *   预处理 O(n)（600 个状态、每个 O(1) 次数组加法）；
 *   两次前缀查询各 O(n) 层递归。总计微秒级，内存 ~90KB。
 *
 * 【实现细节】
 *   有向移动编号 0..5 依次为 A->B, A->C, B->A, B->C, C->A, C->B，
 *   恰好就是输出要求的顺序。
 *   读入 x, y 用 unsigned long long（y <= 10^18 < 2^63，long long 亦
 *   可，这里统一无符号以免 2^n-1 相关比较出现符号问题）。
 */
#include <cstdio>
#include <array>
using namespace std;

typedef unsigned long long u64;
typedef long long ll;
typedef __int128 i128;
typedef array<i128, 6> Cnt;          /* 6 种有向移动的计数 */

/* 有向移动编号：0:A->B 1:A->C 2:B->A 3:B->C 4:C->A 5:C->B（与输出顺序一致） */
static int mvIdx[3][3];

/* fullCnt[k][s][d]：k 个盘从 s 完整移到 d 的整段序列中各类型移动次数。
 * 次数量级可达 2^99，必须用 __int128。s==d 的位置不用。 */
static Cnt fullCnt[105][3][3];

/* len(k) = 2^k - 1；k >= 60 时截断为 4e18（查询 m <= 1e18，截断不影响比较） */
static inline u64 lenCap(int k) {
    if (k >= 60) return 4000000000000000000ULL;
    return ((u64)1 << k) - 1;
}

/* 前 m 步中各类型移动次数：n 个盘从 s 移到 d 的唯一最优序列的前缀 */
static Cnt pref(int n, int s, int d, u64 m) {
    Cnt res{};
    res.fill(i128(0));
    if (m == 0 || n == 0) return res;
    int a = 3 - s - d;                        /* 第三根柱子 */
    u64 half = lenCap(n - 1);                 /* 前半段 = solve(n-1, s, a) 的长度 */
    if (m <= half)                            /* 整个前缀都落在前半段 */
        return pref(n - 1, s, a, m);
    res = fullCnt[n - 1][s][a];               /* 前半段整段 */
    res[mvIdx[s][d]] += 1;                    /* 中间：第 n 个盘 s->d */
    u64 rest = m - half - 1;                  /* 落入后半段的步数 */
    if (rest > 0) {
        Cnt r = pref(n - 1, a, d, rest);      /* solve(n-1, a, d) 的前缀 */
        for (int k = 0; k < 6; k++) res[k] += r[k];
    }
    return res;
}

int main() {
    mvIdx[0][1] = 0; mvIdx[0][2] = 1;
    mvIdx[1][0] = 2; mvIdx[1][2] = 3;
    mvIdx[2][0] = 4; mvIdx[2][1] = 5;

    int n;
    if (scanf("%d", &n) != 1) return 0;
    u64 x, y;
    if (scanf("%llu %llu", &x, &y) != 2) return 0;

    /* 递推预处理 fullCnt：fullCnt[0][*][*] 已是全 0（全局数组） */
    for (int k = 1; k <= n; k++)
        for (int s = 0; s < 3; s++)
            for (int d = 0; d < 3; d++) {
                if (s == d) continue;
                int a = 3 - s - d;
                Cnt r = fullCnt[k - 1][s][a];
                r[mvIdx[s][d]] += 1;
                Cnt r2 = fullCnt[k - 1][a][d];
                for (int t = 0; t < 6; t++) r[t] += r2[t];
                fullCnt[k][s][d] = r;
            }

    Cnt hi = pref(n, 0, 2, y);        /* A(0) -> C(2)，前 y 步 */
    Cnt lo = pref(n, 0, 2, x - 1);    /* 前 x-1 步 */
    for (int k = 0; k < 6; k++)
        printf("%lld\n", (ll)(hi[k] - lo[k]));
    return 0;
}
