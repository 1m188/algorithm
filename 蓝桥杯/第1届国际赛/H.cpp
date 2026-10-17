/*
 * 蓝桥杯 第1届国际赛 试题H：材料切割
 * =====================================================================
 *
 * 【题意】
 *   平面上依次给出 n 条切割线段（每条由两个整数端点确定）。
 *   把材料看作整个平面，沿这些线段切开后，只有被切割线完全围住、
 *   与"外部材料"不再连通的部分才会掉下来、才算被切割下来。
 *   求所有被切割下来部分的面积总和，保留两位小数。
 *
 *   样例：5 条线段
 *       (9,5)-(2,3)  (4,6)-(3,3)  (2,5)-(2,9)  (4,3)-(2,8)  (3,0)-(1,7)
 *   其中 (4,6)-(3,3)、(4,3)-(2,8)、(9,5)-(2,3) 两两相交，围出一个
 *   小三角形，面积 = 5329/16302 ≈ 0.3269 → 输出 0.33。
 *
 * 【分析】
 *   "被完全切断而掉落的部分" 恰好是这 n 条线段构成的平面布置
 *   (arrangement) 中的所有 **有界面**：
 *     - 单独一条线段、一个 X 形交叉、一个不封闭的缺口，都围不出
 *       任何有界面 → 什么也掉不下来（对应题面"有的切割指令切割完
 *       后不会使得切割的部分从材料中掉下来"）；
 *     - 只要若干线段围出一个封闭区域（三角形、多边形，甚至大区域
 *       套小区域形成的"回"字形环带），该有界面就与无界面不再连通，
 *       材料就会从这里掉落。
 *   所以 答案 = 平面图中所有有界面的面积之和。
 *
 *   标准做法：
 *     1. 精确求交。每对线段求交点（含"端点落在对方线段上"与
 *        "共线重叠"两类退化情形），全部用整数 / 有理数精确判定，
 *        绝不用浮点数做判交；交点坐标存成既约分数 (X/D, Y/D)，
 *        其中 D 是两线段方向向量的叉积，|D| ≤ 2*10^6。
 *     2. 剖分建图。把每条线段按"落在它上面的所有点"（自身两个
 *        端点 + 各个交点）沿線段方向排序、去重，相邻两点连一条边，
 *        得到平面图 G=(V,E)。重复的边（共线重叠造成）用集合去重。
 *     3. 面遍历。在每个顶点处把出边按极角逆时针排序，约定
 *           next(u→v) = 在 v 的出边中按逆时针位于 reverse(u→v)
 *                       之前的那一条，
 *        这样每条有向边都唯一确定"它左侧的面"，半边集合被划分成
 *        若干个圈，每个圈是一次面边界游走。有界面沿逆时针方向被
 *        游走（鞋带面积为正），无界面沿顺时针方向（面积为负）。
 *        又因为每条边正、反各被游走一次，所有面的带符号面积之和
 *        恰好为 0，所以只需把面积 > 0 的面累加起来。
 *        （度为 1 的悬挂边会在同一次游走里正反各走一遍，贡献为 0，
 *          不影响结果；多个连通分量也各自正确。）
 *     4. 输出面积和，保留两位小数。
 *
 * 【复杂度】
 *   n ≤ 300 → 交点至多 C(300,2) = 44850 个；
 *   边数 E ≤ n + 2*44850 ≈ 9*10^4，半边数 ≤ 1.8*10^5。
 *   建图 O(n^2 + E log E)，面遍历 O(E)，总共远小于 1s。
 *
 * 【精度】
 *   交点用既约分数精确存储，沿線段排序、极角排序、共线/在线段上
 *   判定全部用 long long / __int128 精确完成；
 *   只有最后的鞋带公式求和使用 __float128（113 位有效数字，单项
 *   相对误差 < 10^-30），即使某个有界面面积极小（理论上限
 *   1/(2*(2*10^6)^2) ≈ 10^-13）也不会被误差淹没或误判符号。
 */
#include <cstdio>
#include <cstdlib>
#include <algorithm>
#include <vector>
#include <map>
#include <set>
#include <utility>
using namespace std;

typedef long long ll;
typedef __int128 lll;

/* ---------- 精确有理点：坐标为 (x/d, y/d)，约定 d > 0 且已约分 ---------- */
struct Pt {
    ll x, y, d;
};
inline bool operator<(const Pt &a, const Pt &b) {
    if (a.x != b.x) return a.x < b.x;
    if (a.y != b.y) return a.y < b.y;
    return a.d < b.d;
}
inline bool operator==(const Pt &a, const Pt &b) {
    return a.x == b.x && a.y == b.y && a.d == b.d;
}

static ll gcdll(ll a, ll b) {
    if (a < 0) a = -a;
    if (b < 0) b = -b;
    while (b) { ll t = a % b; a = b; b = t; }
    return a;
}
/* 把 (x/d, y/d) 化成符号规范（d>0）且约分后的唯一表示，保证去重可靠 */
static Pt normPt(ll x, ll y, ll d) {
    if (d < 0) { x = -x; y = -y; d = -d; }
    ll g = gcdll(gcdll(x, y), d);      // g == 0 仅当 x=y=0，此时 g=d
    if (g > 1) { x /= g; y /= g; d /= g; }
    return Pt{x, y, d};
}

/* 点 P 是否落在线段 (ax,ay)-(bx,by) 上：先用叉积判共线，再看包围盒。
 * P.y - ay*P.d ≤ 4e9 + 2e9，乘 |ux| ≤ 1e3 后约 6e12，long long 足够，
 * 这里统一用 __int128 更稳妥。 */
static bool onSeg(const Pt &P, ll ax, ll ay, ll bx, ll by) {
    ll ux = bx - ax, uy = by - ay;
    lll cr = (lll)ux * ((lll)P.y - (lll)ay * P.d)
           - (lll)uy * ((lll)P.x - (lll)ax * P.d);
    if (cr != 0) return false;
    ll lox = min(ax, bx) * P.d, hix = max(ax, bx) * P.d;
    ll loy = min(ay, by) * P.d, hiy = max(ay, by) * P.d;
    return P.x >= lox && P.x <= hix && P.y >= loy && P.y <= hiy;
}

static int n;
static ll X1[305], Y1[305], X2[305], Y2[305];

int main() {
    if (scanf("%d", &n) != 1) return 0;
    int m = 0;
    for (int i = 0; i < n; i++) {
        ll a, b, c, d;
        if (scanf("%lld %lld %lld %lld", &a, &b, &c, &d) != 4) return 0;
        if (a == c && b == d) continue;          // 零长度线段切不出任何东西
        X1[m] = a; Y1[m] = b; X2[m] = c; Y2[m] = d; m++;
    }
    n = m;
    if (n == 0) { printf("0.00\n"); return 0; }

    /* ---------- 第 1 步：精确求出落在每条线段上的所有点 ---------- */
    vector< vector<Pt> > pts(n);
    for (int i = 0; i < n; i++) {
        pts[i].push_back(Pt{X1[i], Y1[i], 1});   // 自身端点，d = 1
        pts[i].push_back(Pt{X2[i], Y2[i], 1});
    }
    for (int i = 0; i < n; i++)
        for (int j = i + 1; j < n; j++) {
            /* 直线 i：a1*x + b1*y = c1，其中 a1=Δy, b1=-Δx（保证是整数系数） */
            ll a1 = Y2[i] - Y1[i], b1 = X1[i] - X2[i], c1 = a1 * X1[i] + b1 * Y1[i];
            ll a2 = Y2[j] - Y1[j], b2 = X1[j] - X2[j], c2 = a2 * X1[j] + b2 * Y1[j];
            ll det = a1 * b2 - a2 * b1;          // |det| ≤ 2*10^6
            if (det != 0) {
                /* 克莱姆法则：x=(c1*b2-c2*b1)/det, y=(a1*c2-a2*c1)/det
                 * 分子 |·| ≤ 2*(2e6)*(1e3) = 4e9，long long 足够 */
                Pt p = normPt(c1 * b2 - c2 * b1, a1 * c2 - a2 * c1, det);
                if (onSeg(p, X1[i], Y1[i], X2[i], Y2[i]) &&
                    onSeg(p, X1[j], Y1[j], X2[j], Y2[j])) {
                    pts[i].push_back(p);          // 同时记录到两条线段上
                    pts[j].push_back(p);
                }
            } else {
                /* 平行 / 共线：只需检查"对方的端点是否落在我上面"。
                 * 共线重叠时这样处理正好得到并集的正确剖分；平行不共线时
                 * 任何端点都不会落在对方上，自然什么都不加。 */
                Pt e;
                e = Pt{X1[i], Y1[i], 1};
                if (onSeg(e, X1[j], Y1[j], X2[j], Y2[j])) pts[j].push_back(e);
                e = Pt{X2[i], Y2[i], 1};
                if (onSeg(e, X1[j], Y1[j], X2[j], Y2[j])) pts[j].push_back(e);
                e = Pt{X1[j], Y1[j], 1};
                if (onSeg(e, X1[i], Y1[i], X2[i], Y2[i])) pts[i].push_back(e);
                e = Pt{X2[j], Y2[j], 1};
                if (onSeg(e, X1[i], Y1[i], X2[i], Y2[i])) pts[i].push_back(e);
            }
        }

    /* ---------- 第 2 步：每条线段内部排序剖分，得到平面图的边 ---------- */
    map<Pt, int> idmap;                            // 点 → 顶点编号
    vector<Pt> vp;                                 // 顶点坐标表
    set< pair<int,int> > edges;                    // 无向边（自动去重）
    for (int i = 0; i < n; i++) {
        ll ax = X1[i], ay = Y1[i];
        ll dx = X2[i] - X1[i], dy = Y2[i] - Y1[i];
        vector<Pt> &v = pts[i];
        /* 沿線段方向排序：参数 t ∝ (P-A)·d / |d|^2，
         * 分子 Ap = ((Px-Ax)*dx + (Py-Ay)*dy) * d（d>0），比较 Ap*q.d 与 Aq*p.d。
         * |Ap| ≤ (4e9+2e9)*1e3*2 ≈ 1.2e13，乘 d ≤ 2e6 后 2.4e19，__int128 足够 */
        sort(v.begin(), v.end(), [&](const Pt &p, const Pt &q) {
            lll Ap = (lll)(p.x - ax * p.d) * dx + (lll)(p.y - ay * p.d) * dy;
            lll Aq = (lll)(q.x - ax * q.d) * dx + (lll)(q.y - ay * q.d) * dy;
            return Ap * (lll)q.d < Aq * (lll)p.d;
        });
        vector<Pt> u;                              // 去掉重复点（同一交点可能来自多对线段）
        for (size_t k = 0; k < v.size(); k++)
            if (u.empty() || !(u.back() == v[k])) u.push_back(v[k]);
        for (size_t k = 0; k + 1 < u.size(); k++) {
            int a, b;
            map<Pt,int>::iterator it = idmap.find(u[k]);
            if (it == idmap.end()) { a = (int)vp.size(); idmap[u[k]] = a; vp.push_back(u[k]); }
            else a = it->second;
            it = idmap.find(u[k+1]);
            if (it == idmap.end()) { b = (int)vp.size(); idmap[u[k+1]] = b; vp.push_back(u[k+1]); }
            else b = it->second;
            if (a == b) continue;
            if (a > b) swap(a, b);
            edges.insert(make_pair(a, b));         // 共线重叠会产生重复边，去重
        }
    }

    int V = (int)vp.size();
    vector< vector<int> > adj(V);
    for (set< pair<int,int> >::iterator it = edges.begin(); it != edges.end(); ++it) {
        adj[it->first].push_back(it->second);
        adj[it->second].push_back(it->first);
    }

    /* ---------- 第 3 步：每个顶点的出边按极角逆时针排序 ----------
     * 方向向量取整：由 o 指向 p 的方向 ∝ (px*od-ox*pd, py*od-oy*pd)，
     * |·| ≤ 4e9*2e6*2 = 1.6e16，叉积用 __int128。 */
    for (int i = 0; i < V; i++) {
        vector<int> &A = adj[i];
        const Pt &o = vp[i];
        sort(A.begin(), A.end(), [&](int p, int q) {
            lll ax1 = (lll)vp[p].x * o.d - (lll)o.x * vp[p].d;
            lll ay1 = (lll)vp[p].y * o.d - (lll)o.y * vp[p].d;
            lll ax2 = (lll)vp[q].x * o.d - (lll)o.x * vp[q].d;
            lll ay2 = (lll)vp[q].y * o.d - (lll)o.y * vp[q].d;
            int h1 = (ay1 > 0 || (ay1 == 0 && ax1 > 0)) ? 0 : 1;  // 上半平面(含 x 正半轴)在前
            int h2 = (ay2 > 0 || (ay2 == 0 && ax2 > 0)) ? 0 : 1;
            if (h1 != h2) return h1 < h2;
            return ax1 * ay2 - ay1 * ax2 > 0;      // 同半平面内叉积>0 ⇒ 极角更小
        });
    }

    /* 建半边：adjH[i][k] = 出边 i→adj[i][k] 的半边编号 */
    vector<int> hf, ht;
    vector< vector<int> > adjH(V);
    for (int i = 0; i < V; i++)
        for (size_t k = 0; k < adj[i].size(); k++) {
            adjH[i].push_back((int)hf.size());
            hf.push_back(i);
            ht.push_back(adj[i][k]);
        }

    /* ---------- 第 4 步：面遍历，累加有界面（带符号面积 > 0）的面积 ---------- */
    int H = (int)hf.size();
    vector<char> vis(H, 0);
    __float128 ans = 0;
    for (int h = 0; h < H; h++) {
        if (vis[h]) continue;
        __float128 s = 0;
        int cur = h;
        do {
            vis[cur] = 1;
            int uu = hf[cur], vv = ht[cur];
            const Pt &pu = vp[uu], &pv = vp[vv];
            lll N = (lll)pu.x * pv.y - (lll)pv.x * pu.y;   // 鞋带叉积（精确）
            lll M = (lll)pu.d * pv.d;                      // ≤ 4e12
            s += (__float128)N / (__float128)M;
            /* next(u→v)：在 v 的出边里取 reverse(v→u) 逆时针方向的前一条 */
            int pos = -1, deg = (int)adj[vv].size();
            for (int k = 0; k < deg; k++)
                if (adj[vv][k] == uu) { pos = k; break; }
            cur = adjH[vv][(pos - 1 + deg) % deg];
        } while (cur != h);
        __float128 area = s / 2;
        if (area > 0) ans += area;                 // 有界面逆时针 ⇒ 面积为正
    }

    /* 保留两位小数。内部已是高精度值，转 double 后按标准 %.2f 输出。 */
    printf("%.2f\n", (double)ans);
    return 0;
}
