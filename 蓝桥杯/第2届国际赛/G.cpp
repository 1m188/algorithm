/*
 * 蓝桥杯 第2届国际赛 试题G：星际争霸 2
 * =====================================================================
 *
 * 【题意】
 *   开局一无所有。每个时间单位可以二选一：
 *     (1) 建造一个工厂；
 *     (2) 让**每个已有工厂**各建造一艘战舰（有 k 个工厂就得到 k 艘）。
 *   对手在第 t 个时间单位**结尾**发动一波进攻，派出 x 艘战舰：
 *     · 若我方战舰数 < x，则战败；
 *     · 否则我方战舰数减少 x，即"成功守住"这一波。
 *   给定 n 波进攻 (t_i, x_i)（输入不保证按时间顺序，保证 t_i 互不相同），
 *   问：
 *     · 若所有进攻都能守住 → 输出 "Victory" 和 "Max warship:ans1"，
 *       ans1 为**最后一波进攻之后**最多能剩下多少战舰；
 *     · 若守不住 → 输出 "Defeat" 和 "Max level:ans2"，
 *       ans2 为**最多能抵挡多少波**进攻。
 *
 *   样例（2 组数据）：
 *     3 波：(3,2) (5,3) (10,15) → Victory / Max warship:1
 *     3 波：(4,3) (8,10) (9,12) → Defeat  / Max level:2
 *
 * 【算法：按时间推进的"工厂数 → 最多战舰数"DP】
 *   关键观察：在同一时刻、**工厂数相同**时，战舰数越多越好——因为
 *   以后每一波只要战舰够就能守住，且剩余战舰数不影响后续转移
 *   （后续每单位时间能造的战舰只取决于工厂数）。所以状态只需记：
 *
 *        f[k] = 当前时刻结束时，恰有 k 个工厂，所能拥有的**最多**战舰数
 *               （不可达记为 -1）
 *
 *   初始：时刻 0，f[0] = 0（0 个工厂、0 艘战舰），其余 f[k] = -1。
 *
 *   每推进一个时间单位，从 f 转移到 g：
 *        · 建厂：        g[k+1] = max(g[k+1], f[k])
 *        · 生产：        g[k]   = max(g[k],   f[k] + k)      （k 个工厂造 k 艘）
 *   若该时刻结束有进攻 (t, x)，则对每个 k：
 *        · 若 g[k] >= x：g[k] -= x        （守住）
 *        · 否则：        g[k] = -1        （该状态战败，丢弃）
 *   若这一波之后**所有** g[k] 都变成 -1，说明无论怎么调度都守不住，
 *   此时"已守住的次数"就是第二问的答案 Max level；否则继续推进。
 *
 *   全部推进完毕后，若没有战败，第一问答案 = max_k f[k]。
 *
 * 【正确性】
 *   任何一个可行调度都可以按时间顺序唯一对应到本 DP 中一条状态转移
 *   链（每步选建厂或生产），且每步都取"同工厂数下的最大战舰数"，由
 *   归纳法可知 f[k] 时刻保持为该状态下可达的最大战舰数。因此：
 *     · 若所有波次后仍有可达状态，则存在完整可行方案，且 max f[k]
 *       正是最终剩余战舰的最大值；
 *     · 若某一波后状态全空，则该波必定无法守住，崩溃前已守住的波数
 *       由之前的波次累加得到，且 DP 保留全部可能方案，故这是最大可
 *       守住的波数。
 *   注意：战舰数只会因为"进攻"减少、因为"生产"增加，且生产量只与
 *   工厂数有关，所以"保留最大值"不会丢失更优解——这正是本题可以
 *   用一维状态 DP 而不必记录战舰数的原因。
 *
 * 【复杂度】
 *   设最大时刻为 Tm（<= 5000）。每单位时间遍历 k = 0..t 共 O(t) 个状态，
 *   总时间 O(Tm^2 / 2) ≈ 1.25e7；空间 O(Tm)。战舰数最大约
 *   Tm^2/4 ≈ 6.3e6 量级，用 long long 保存绰绰有余。
 *
 * 【实现要点】
 *   · 输入不保证按时间顺序 → 先按 t 排序，并把同一时刻的进攻合并
 *     （题面保证 t_i 互不相同，这里仍做防御性累加）；
 *   · 只推进到最后一个进攻时刻即可，之后的单位时间没有意义；
 *   · 若某波之后全部状态不可达，立即输出 Defeat 并结束该组；
 *   · 输出格式严格按题面：第一行 "Victory"/"Defeat"，第二行
 *     "Max warship:ans" 或 "Max level:ans"。
 */
#include <cstdio>
#include <vector>
#include <algorithm>
using namespace std;

typedef long long ll;

int main() {
    int T;
    if (scanf("%d", &T) != 1) return 0;

    while (T-- > 0) {
        int n;
        if (scanf("%d", &n) != 1) return 0;

        vector<pair<ll, ll>> atk(n);          /* (时刻, 数量) */
        for (int i = 0; i < n; i++) {
            if (scanf("%lld %lld", &atk[i].first, &atk[i].second) != 2) return 0;
        }
        sort(atk.begin(), atk.end());          /* 输入顺序不定，先按时间排序 */

        ll Tm = atk.back().first;              /* 最后一个进攻时刻 */
        /* 把同一时刻的进攻合并（防御性处理；题面保证 t 互不相同） */
        vector<pair<ll, ll>> ev;
        for (int i = 0; i < n; i++) {
            if (!ev.empty() && ev.back().first == atk[i].first)
                ev.back().second += atk[i].second;
            else
                ev.push_back(atk[i]);
        }

        /* f[k]：k 个工厂时的最多战舰数，-1 表示不可达 */
        vector<ll> f(Tm + 2, -1), g(Tm + 2, -1);
        f[0] = 0;

        ll survived = 0;                       /* 已守住的波数 */
        int ei = 0;                            /* 下一个待处理的进攻下标 */
        bool dead = false;

        for (ll t = 1; t <= Tm && !dead; t++) {
            /* 这一单位时间：从 f 转移到 g */
            for (ll k = 0; k <= t; k++) g[k] = -1;
            for (ll k = 0; k <= t - 1; k++) {
                if (f[k] < 0) continue;
                /* 选 1：建厂 → k+1 个工厂，战舰不变 */
                if (f[k] > g[k + 1]) g[k + 1] = f[k];
                /* 选 2：生产 → k 个工厂，战舰 += k */
                ll v = f[k] + k;
                if (v > g[k]) g[k] = v;
            }

            /* 若本时刻结束有进攻，结算 */
            if (ei < (int)ev.size() && ev[ei].first == t) {
                ll x = ev[ei].second;
                bool any = false;
                for (ll k = 0; k <= t; k++) {
                    if (g[k] < 0) continue;
                    if (g[k] >= x) { g[k] -= x; any = true; }
                    else g[k] = -1;
                }
                ei++;
                if (!any) { dead = true; break; }   /* 这波守不住，战败 */
                survived++;
            }

            f.swap(g);
        }

        if (dead) {
            /* 最多抵挡的波数 = 战败前已守住的波数 */
            printf("Defeat\n");
            printf("Max level:%lld\n", survived);
        } else {
            ll best = -1;
            for (ll k = 0; k <= Tm; k++)
                if (f[k] > best) best = f[k];
            if (best < 0) best = 0;
            printf("Victory\n");
            printf("Max warship:%lld\n", best);
        }
    }
    return 0;
}
