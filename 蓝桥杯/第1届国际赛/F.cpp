/*
 * 试题F：平面染色
 *
 * 【题目描述】
 *   小C 在一张无限大的白纸上用 n 条直线画出图案，这些直线把白纸分割成若干区域。
 *   他想用黑白两种颜色填充每个区域：若两个区域有公共边则称它们相邻，
 *   要求相邻区域颜色不同（否则“十分不美观”）；
 *   并且原点所在区域必须保留白色。
 *
 *   现在给定这 n 条直线与 m 个询问点，请给出一种美观的染色方案，
 *   回答每个询问点的颜色（0 表示黑，1 表示白）。若不存在这样的方案输出 -1。
 *
 * 【输入格式】
 *   第一行两个整数 n, m。
 *   接下来 n 行，每行 4 个整数 x1 y1 x2 y2，表示过点 (x1,y1) 与 (x2,y2) 的直线。
 *   接下来 m 行，每行 2 个整数 qx qy，表示询问点。
 *
 * 【输出格式】
 *   m 行，每行一个 0 或 1；不存在方案则输出 -1。
 *
 * 【数据范围】
 *   30%：1 ≤ n,m ≤ 1000 且所有直线均与坐标轴平行；
 *   50%：1 ≤ n,m ≤ 10^5 且所有直线均与坐标轴平行；
 *   另外 20%：1 ≤ n,m ≤ 1000（直线可任意）；
 *   所有用例：1 ≤ n,m ≤ 10^5，0 ≤ |xi|,|yi|,|qx|,|qy| ≤ 10^8；
 *   保证直线两两不同，询问点不在任何直线上，原点也不在任何直线上。
 *
 * 【样例】
 *   输入：                      输出：
 *     3 3                        1
 *     -1 -1 1 2                  0
 *     1 2 2 0                    1
 *     2 0 -1 -1
 *     0 0
 *     2 -1
 *     1 3
 *
 * 【求解思路】
 *   关键观察：定义
 *       f(P) = 「P 与原点分别位于其两侧的直线条数」的奇偶性
 *   则 f(原点) = 0（对应白色）。任意两个有公共边的区域，跨越这条公共边时
 *   恰好穿过 1 条直线（公共边落在某条直线上，而边内部不与其他直线相交），
 *   因此两侧区域的 f 值奇偶性必然相反 —— 相邻区域颜色必定不同。
 *
 *   于是「相邻异色 + 原点为白」的染色方案恒存在，且（直线构型的区域邻接图
 *   连通）唯一，故 -1 实际上永远不会输出。
 *
 *   求 f(P) 只需数出有多少条直线把 P 与原点“隔开”：
 *     - 一般直线 (x1,y1)-(x2,y2)：令 d=(x2-x1, y2-y1)，
 *       叉积 s(P) = dx*(Py-y1) - dy*(Px-x1) 的符号即 P 所在的一侧；
 *       s(P) 与 s(原点) 异号即被隔开。全程整数运算，最大约 8×10^16，long long 可容纳。
 *     - 竖直线 x = c：与原点分居两侧 ⇔ c 落在 0 与 qx 之间（开区间）。
 *     - 水平线 y = c：同理 ⇔ c 落在 0 与 qy 之间。
 *
 *   复杂度：
 *     轴线情形把 c 的正/负值分别排序，每个询问用二分统计落在 (0,q) 内的个数，
 *     单次 O(log n)，整体 O(n log n + m log n)，可胜任 n,m ≤ 10^5；
 *     一般直线数量在本题数据中 ≤ 1000（另外 20% 的用例），直接逐条判定即可。
 */

#include <algorithm>
#include <iostream>
#include <vector>
using namespace std;

typedef long long ll;

// 一般位置直线：保存起点与方向，以及原点所在的一侧
struct GenLine {
    ll x1, y1, dx, dy;
    bool s0pos; // 原点处叉积是否为正
};

// 统计排序数组里落在 0 与 q 之间（不含端点）的元素个数
// 用于竖直线 x=c 或水平线 y=c：只有落在这个开区间内的直线才把该点与原点隔开
static inline ll countBetween(const vector<ll> &pos, const vector<ll> &neg, ll q) {
    if (q > 0) {
        // 需要 0 < c < q，即正值中严格小于 q 的个数
        return (ll)(lower_bound(pos.begin(), pos.end(), q) - pos.begin());
    }
    if (q < 0) {
        // 需要 q < c < 0，即负值中严格大于 q 的个数
        return (ll)(neg.end() - upper_bound(neg.begin(), neg.end(), q));
    }
    return 0; // q == 0：该轴向上与原点同侧，不会有直线隔开
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n, m;
    if (!(cin >> n >> m)) return 0;

    // 竖直线 x=c 与水平线 y=c 按正负分别收集（c 不可能为 0：否则直线过原点）
    vector<ll> vpos, vneg, hpos, hneg;
    vector<GenLine> gen;

    for (int i = 0; i < n; i++) {
        ll x1, y1, x2, y2;
        cin >> x1 >> y1 >> x2 >> y2;
        if (x1 == x2) {
            // 竖直线 x = x1
            (x1 > 0 ? vpos : vneg).push_back(x1);
        } else if (y1 == y2) {
            // 水平线 y = y1
            (y1 > 0 ? hpos : hneg).push_back(y1);
        } else {
            GenLine g;
            g.x1 = x1;
            g.y1 = y1;
            g.dx = x2 - x1;
            g.dy = y2 - y1;
            // 原点侧叉积：dx*(0-y1) - dy*(0-x1)
            g.s0pos = (g.dx * (-y1) - g.dy * (-x1)) > 0;
            gen.push_back(g);
        }
    }
    sort(vpos.begin(), vpos.end());
    sort(vneg.begin(), vneg.end());
    sort(hpos.begin(), hpos.end());
    sort(hneg.begin(), hneg.end());

    for (int k = 0; k < m; k++) {
        ll qx, qy;
        cin >> qx >> qy;

        // 统计把该点与原点隔开的直线条数
        ll cnt = 0;
        cnt += countBetween(vpos, vneg, qx); // 竖直线
        cnt += countBetween(hpos, hneg, qy); // 水平线
        for (const GenLine &g : gen) {
            ll s = g.dx * (qy - g.y1) - g.dy * (qx - g.x1);
            if ((s > 0) != g.s0pos) cnt++;
        }

        // 奇数条隔开 -> 与原点异色（黑 0）；偶数条 -> 同色（白 1）
        cout << (cnt & 1 ? 0 : 1) << '\n';
    }
    return 0;
}
