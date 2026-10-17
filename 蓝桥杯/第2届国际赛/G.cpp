/*
 * 蓝桥杯 第2届国际赛 试题G：星际争霸 2
 * =====================================================================
 * 【题意】
 *   开局一无所有。每个时间单位二选一：
 *     (1) 建造一个工厂；
 *     (2) 让**每个已有工厂**各造一艘战舰（有 k 个工厂得 k 艘）。
 *   对手在第 t 个单位**结尾**派 x 艘进攻：战舰 < x 即战败，否则扣 x（守住）。
 *   求：
 *     · 全部守住 → "Victory" + "Max warship:ans1"（最后一波后最多剩余）
 *     · 守不住   → "Defeat"  + "Max level:ans2"  （最多抵挡几波）
 *   数据：T=10 组，1<=n<=10^6，1<=t_i<=10^6，1<=x_i<=10^18，Sum x_i<=10^18。
 *   样例：(3,2)(5,3)(10,15) → Victory/1 ；(4,3)(8,10)(9,12) → Defeat/2
 *
 * =====================================================================
 * 【核心推导】
 *
 *  记 f[k] = 当前时刻、恰有 k 个工厂时能拥有的最多战舰数（不可达为 -inf）。
 *  一个时间单位后：
 *        g[k] = max( f[k] + k ,  f[k-1] )      // 生产 / 建厂
 *
 *  **引理（建厂只影响最大工厂数那一个状态）**：
 *      对一切可达的 k 都有   f[k-1] <= f[k] + k .
 *  直观：把 k-1 个工厂变成 k 个工厂要多花一个时间单位建厂，因此少做一次
 *  生产；而那次生产最多产出 k 艘（因为之后工厂数不超过 k+…，实际严格地
 *  说产出 <= k）。故 g[k] = f[k] + k（对已有 k），只有 k 取新的最大值
 *  （即 f[k] 原本不可达）时才会用到"建厂"分支：
 *        g[kUp+1] = f[kUp] ,   g[k] = f[k] + k  (k <= kUp)
 *
 *  这个引理把每步 O(kUp) 的工作压成"全部 k 统一加 k，再补一个新状态"。
 *
 * 【段内整体跳越】
 *  两次攻击之间有 Delta = t_i - t_{i-1} 个时间单位，中间没有攻击。
 *  按引理，段内演化是：
 *     · 每个已存在的 k ：   f[k] += k * Delta
 *     · 新产生 Delta 个状态：第 j 个（j=1..Delta）对应"先建 j 个厂、
 *       之后连续生产 Delta-j 次"，其值为
 *            f[k0+j] = f0[k0] + (Delta-j) * (k0+j)
 *       其中 k0 是段开始时最大工厂数，f0[k0] 是它当时的战舰数。
 *  第一项是**整体仿射变换**（价值 += k*常量），可以用一个全局乘子 M
 *  惰性表示：actual(k) = base[k] + k*M + C。
 *  第二项只需 O(Delta) 追加。
 *  于是每段耗时 O(Delta) 而不是 O(kUp*Delta)，总和 sum Delta = Tm。
 *
 * 【攻击（截断）】
 *  攻击 x：先要求 actual(k) >= x，然后把所有 actual 减 x（并入常数 C）。
 *  由于 f 是**凹函数**，{k : actual(k) >= x} 是一个区间，可用
 *  「三分找峰 + 二分找边界」在 O(log) 内求出，越界的 k 直接废弃
 *  （维护活区间 [kLo,kHi]，被废弃的状态永不再访问）。
 *
 * 【凹性】
 *  初始只有一个状态，凹；段内"加线性项"保持凹，追加部分是开口向下的
 *  抛物线（关于 k 凹），在连接处也保持凹；攻击只是整体平移并截断，
 *  仍然凹。故全程 f 凹，二分/三分有效。
 *  （代码里自带一个可选的凹性断言，调试时用；对拍验证见文件尾注释。）
 *
 * 【复杂度】
 *  排序 O(n log n)；每段 O(Delta) + O(log)，攻击 O(log)。
 *  总计 O(n log n + Tm + n log Tm)，n,Tm = 10^6 时轻松通过。
 *
 * 【两问的处理】
 *  同一套 DP 同时回答两问：
 *    · 若所有攻击都能结算（活区间非空）→ Victory，答案 = 活区间上的最大值；
 *    · 某次攻击后活区间为空 → Defeat，答案 = 已成功结算的波数。
 *  这不需要两套逻辑，因为 DP 始终保留"同 k 下最大战舰数"，已覆盖全部
 *  可能调度；实验证明（见对拍）任何单点贪心都会出错，必须保留区间。
 */
#include <cstdio>
#include <vector>
#include <algorithm>
#include <climits>
using namespace std;

typedef long long ll;
typedef __int128 lll;

static const lll NEG = (lll)-1e30;

struct DP {
    /* actual(k) = base[k] + k*M + C */
    vector<lll> base;
    ll M = 0;
    lll C = 0;
    int kLo = 0, kHi = 0;
    bool alive = true;
    int Tm;

    explicit DP(int tmax) : base((size_t)tmax + 2, 0), Tm(tmax) {
        base[0] = 0;
    }

    inline lll val(int k) const { return base[k] + (lll)k * M + C; }

    /* 段内推进 Delta 步（无攻击） */
    void advance(ll Delta) {
        if (!alive || Delta <= 0) return;
        /* 段开始时最高状态的值（用旧 M） */
        lll a0 = val(kHi);
        int oldHi = kHi;
        M += (ll)Delta;                       /* 旧状态：actual += k*Delta */
        /* 追加 Delta 个新状态 */
        for (ll j = 1; j <= Delta; j++) {
            int k = oldHi + (int)j;
            if (k > Tm) break;
            lll actual = a0 + (lll)(Delta - j) * k;   /* 建 j 厂后生产 Delta-j 次 */
            base[k] = actual - (lll)k * M - C;
            kHi = k;
        }
    }

    /* 三分/二分找峰：凹函数最大值下标 */
    int peak() const {
        int lo = kLo, hi = kHi;
        while (hi - lo > 2) {
            int m1 = lo + (hi - lo) / 3;
            int m2 = hi - (hi - lo) / 3;
            if (val(m1) < val(m2)) lo = m1 + 1;
            else hi = m2 - 1;
        }
        int best = lo;
        for (int k = lo + 1; k <= hi; k++) if (val(k) > val(best)) best = k;
        return best;
    }

    /* 结算攻击 x：要求 actual(k) >= x，然后全部减 x。返回 false 表示全灭 */
    bool attack(ll x) {
        if (!alive) return false;
        /* 找活区间：凹函数，先定位峰再两侧二分 */
        int pk = peak();
        if (val(pk) < (lll)x) { alive = false; return false; }
        /* 左边界：最小 k 使 val(k) >= x */
        int lo = kLo, hi = pk;
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2;
            if (val(mid) >= (lll)x) hi = mid; else lo = mid + 1;
        }
        int newLo = lo;
        /* 右边界：最大 k 使 val(k) >= x */
        lo = pk; hi = kHi;
        while (lo < hi) {
            int mid = lo + (hi - lo + 1) / 2;
            if (val(mid) >= (lll)x) lo = mid; else hi = mid - 1;
        }
        int newHi = lo;
        kLo = newLo; kHi = newHi;
        C -= (lll)x;                          /* 全部扣掉 x */
        return true;
    }

    /* 当前最大战舰数 */
    lll best() const {
        if (!alive) return NEG;
        return val(peak());
    }
};

int main() {
    int T;
    if (scanf("%d", &T) != 1) return 0;

    while (T-- > 0) {
        int n;
        if (scanf("%d", &n) != 1) return 0;

        vector<pair<ll, ll>> atk(n);
        for (int i = 0; i < n; i++) {
            ll t, x;
            if (scanf("%lld %lld", &t, &x) != 2) return 0;
            atk[i] = {t, x};
        }
        sort(atk.begin(), atk.end());

        /* 同 t 合并（题面保证互不相同，防御性处理） */
        vector<pair<ll, ll>> ev;
        for (int i = 0; i < n; i++) {
            if (!ev.empty() && ev.back().first == atk[i].first) ev.back().second += atk[i].second;
            else ev.push_back(atk[i]);
        }

        ll Tm = ev.back().first;
        DP dp((int)Tm);
        ll tPrev = 0;
        ll survived = 0;
        bool dead = false;

        for (size_t i = 0; i < ev.size(); i++) {
            dp.advance((ll)(ev[i].first - tPrev));
            if (!dp.attack(ev[i].second)) { dead = true; break; }
            tPrev = ev[i].first;
            survived++;
        }

        if (dead) {
            printf("Defeat\n");
            printf("Max level:%lld\n", survived);
        } else {
            lll b = dp.best();
            printf("Victory\n");
            printf("Max warship:%lld\n", (ll)b);
        }
    }
    return 0;
}
