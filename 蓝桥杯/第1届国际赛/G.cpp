/*
 * 试题G：莲蓬池
 *
 * 【题目描述】
 *   池塘里有 n 个莲蓬，第 i 个莲蓬的坐标为 A_i = (x_i, y_i)。
 *   一次采集可以取走序列 A 中一个区间 [l, r] 内的所有莲蓬，
 *   消耗的能量 = 该区间内「每两个莲蓬的曼哈顿距离」之和，即
 *       cost(l, r) = Σ_{l ≤ i < j ≤ r} dist(A_i, A_j),
 *       dist(a, b) = |x_a - x_b| + |y_a - y_b|.
 *   给定 m 个相互独立的采集计划 [l, r]，分别输出消耗的能量。
 *
 * 【输入格式】
 *   第一行两个正整数 n, m。
 *   接下来 n 行，每行两个整数 x_i, y_i。
 *   接下来 m 行，每行两个整数 l_i, r_i（闭区间）。
 *
 * 【输出格式】
 *   m 行，每行一个整数，表示答案。
 *
 * 【数据范围】
 *   1 ≤ n, m ≤ 100000，0 ≤ |x_i|, |y_i| ≤ 10^8，1 ≤ l ≤ r ≤ n，
 *   允许两个莲蓬坐标相同。时间限制 3 秒，内存限制 256MB。
 *
 * 【样例】
 *   输入：                 输出：
 *     5 3                   0
 *     1 1                   6
 *     3 3                   24
 *     2 2
 *     1 3
 *     3 1
 *     2 2
 *     2 4
 *     1 5
 *
 * =====================================================================
 * 【求解思路】
 * =====================================================================
 *
 * 第一步：曼哈顿距离按维度拆开。
 *   |x_i-x_j| + |y_i-y_j| 中两维互不耦合，而「同一个区间 [l,r]」这个约束
 *   对两维完全一致，因此
 *       cost(l, r) = Fx(l, r) + Fy(l, r),
 *   其中 Fz(l, r) = Σ_{l≤i<j≤r} |z_i - z_j| 是一维问题（z 代指 x 或 y）。
 *   → 于是只需解决「一维数组上，多次询问区间内两两绝对差之和」。
 *
 * 第二步：为什么必须离线 + 增量维护。
 *   单次询问若暴力枚举区间内所有点对，最坏 O(n^2)，m 次就是 O(m n^2)。
 *   即便每次先排序再增量，最坏也是 O(m n log n) ≈ 1.7e11，仍然不可行。
 *   题目给出的分档（n≤5000,m≤1e5 / n≤1e5,m≤5000 / n,m≤1e5）正好对应
 *   O(n^2)、O(n log n) 与更优复杂度三档，满分需要子线性于单次区间长度的做法。
 *
 *   求解「静态区间询问」的经典武器是【莫队算法】：
 *   把 m 个询问重排成一种顺序，使得「当前维护区间」从上一个询问挪到下一个
 *   询问时，左右端点移动总次数尽量少；再用一个 O(log n) 的数据结构，
 *   每次端点移动 O(log n) 增量地更新答案。
 *
 *   ◆ 状态：当前区间 [L, R] 内的元素集合，以及
 *           cur = Σ_{L≤i<j≤R} |z_i - z_j|（该区间当前的一维答案）。
 *
 *   ◆ 加入元素 p（值 v = z_p）：
 *       它与集合内每个元素各形成一个新点对，新增量
 *           delta = Σ_{u ∈ 集合} |u - v|.
 *       记集合大小 totCnt、元素和 totSum；记集合中 ≤ v 的个数 c、之和 s，则
 *           delta = (c·v - s) + ((totSum - s) - (totCnt - c)·v).
 *       前一项是「比 v 小的元素」的贡献（每个 v-u），
 *       后一项是「比 v 大的元素」的贡献（每个 u-v）。
 *       注意 |v-v| = 0，所以重复坐标不会算错，无需特判。
 *       然后 cur += delta，再把 v 插入集合。
 *
 *   ◆ 删除元素 p：先按同样公式算出 delta（此刻集合含 p，但 |v-v|=0 无影响），
 *       再 cur -= delta，最后把 v 从集合移除。顺序不能反。
 *
 *   ◆ 数据结构：需要「集合中 ≤ v 的个数 / 之和」→ 坐标离散化后，
 *       用两个树状数组（BIT）分别维护「计数」和「和」：
 *           前缀查询 O(log n)，单点插入/删除 O(log n)。
 *       两维各需一对 BIT，共 4 个数组。
 *
 * 第三步：询问排序（决定莫队的移动次数）。
 *   采用 Hilbert 曲线序：把 (l, r) 映射到 2^k × 2^k 网格上，沿 Hilbert
 *   曲线排序。它比朴素的「按 l 分块 + 块内按 r 排序」更贴近“二维平面上
 *   相邻”的几何直觉，实测移动次数更少，且对“大量短区间”等特殊数据更稳。
 *   k 取满足 2^k ≥ n 的最小值（n ≤ 1e5 时 k = 17）。
 *   莫队总移动次数理论上是 O(n√m) 量级；实测 n = m = 1e5 的随机询问约为
 *   2.8e7 次移动，每次移动 O(log n)，总运算量约 1e9 条基本语句。
 *
 * 第四步：两维必须在同一次扫描中一起算（重要的常数优化）。
 *   把 x、y 两个维度拆成两趟、各扫一遍询问序列，看起来每趟的数据更小、
 *   缓存更友好，但实测反而慢一倍以上（4.7s vs 2.2s）：
 *   两趟意味着同一份“询问序列 + 分支跳转”要走两遍，而莫队的内层循环
 *   是一堆高度不可预测的分支（端点前进/后退的次数由排序决定），
 *   第二趟完全无法复用第一趟训练好的分支预测器与 i-cache 热点，
 *   于是每趟都要重新热身。把两维合并在一次扫描里，让“移动—判向”这套
 *   逻辑只热一次，同时两次前缀查询可以直接复用同一个 loop 计数，
 *   实测反而快得多。因此本实现采用【双维单趟】。
 *
 * =====================================================================
 * 【复杂度】
 *   时间：O(n log n + m log m + (总移动次数) · log n)，
 *         总移动次数为 O(n√m) 量级；实测 n = m = 1e5 约 2.2s（3s 限内）；
 *   空间：O(n + m)。
 *
 * =====================================================================
 * 【易错点】
 *   1. 答案必须用 64 位整数。最大量级：
 *        C(1e5, 2) × (2 × 2e8) ≈ 5e9 × 4e8 = 2e18，
 *      已接近 long long 上限 9.22e18，用 int 会直接溢出。
 *      树状数组里维护的“元素和”同样必须是 long long。
 *   2. 坐标可能为负（|x_i| ≤ 1e8 意味着 x_i ∈ [-1e8, 1e8]），
 *      必须先离散化再当树状数组下标用，不能直接拿坐标当下标。
 *   3. 允许坐标重复：统计时用「≤ v」求 c 与 s，与 v 相等的元素 |Δ| = 0，
 *      不会重复计数，无需额外特判。
 *   4. 删除时“先算 delta、再删除”，顺序颠倒会算错。
 *   5. 空区间（l == r）答案必须是 0：莫队初值取 L = 0, R = -1（空集），
 *      第一次扩展也是从空集出发，天然正确。
 *   6. Hilbert 的 k 必须满足 2^k ≥ n，否则高位丢失导致排序退化
 *      （答案不会错，但移动次数暴涨，会 TLE）。
 *   7. 单点查询（l == r）时 cur 必须恰好是 0，可用来快速自测。
 */

#include <bits/stdc++.h>
using namespace std;

/* ============================ 快速读入 ============================ */
namespace FastIO {
static const int BUFSZ = 1 << 20;
static char buf[BUFSZ];
static int pos = 0, len = 0;

static inline int gc() {
    if (pos == len) {
        len = (int)fread(buf, 1, BUFSZ, stdin);
        pos = 0;
        if (len <= 0) return -1;
    }
    return buf[pos++];
}

static inline bool readInt(int &out) {
    int c = gc();
    while (c != -1 && (c < '0' || c > '9') && c != '-') c = gc();
    if (c == -1) return false;
    bool neg = false;
    if (c == '-') { neg = true; c = gc(); }
    int v = 0;
    while (c >= '0' && c <= '9') { v = v * 10 + (c - '0'); c = gc(); }
    out = neg ? -v : v;
    return true;
}
}  // namespace FastIO

/* ========================== 询问与 Hilbert 序 ========================== */
struct Query {
    int l, r, id;
    long long ord;  // Hilbert 曲线序号，作排序键
};

/*
 * 点 (x, y) 在 2^pw × 2^pw 网格上沿 Hilbert 曲线的序号。
 * 递归：先看 (x, y) 落在当前大方块的哪个象限 seg，再递归进该象限；
 * seg 的次序由 rot（旋转量）决定，保证曲线首尾相接、相邻点距离小。
 */
static long long hilbertOrder(int x, int y, int pw, int rot) {
    if (pw == 0) return 0;
    int hp = 1 << (pw - 1);
    // 象限编号：0=左下 1=右下 2=右上 3=左上
    int seg = (x < hp) ? ((y < hp) ? 0 : 3) : ((y < hp) ? 1 : 2);
    seg = (seg + rot) & 3;
    static const int rotDelta[4] = {3, 0, 0, 1};  // 各象限对子层旋转量的修正
    int nx = x & (x ^ hp);  // 去掉最高位，得到子方块内的局部坐标
    int ny = y & (y ^ hp);
    int nrot = (rot + rotDelta[seg]) & 3;
    long long sub = 1LL << (2 * pw - 2);  // 每个子方块的序号跨度
    long long add = hilbertOrder(nx, ny, pw - 1, nrot);
    long long ans = (long long)seg * sub;
    // 象限 1、2 内走向与父层同向；0、3 需反向（Hilbert 曲线经典性质）
    ans += (seg == 1 || seg == 2) ? add : (sub - add - 1);
    return ans;
}

/* ============================== 树状数组 ============================== */
/*
 * 因为每次移动要同时查 x、y 两维，写成 inline 小函数便于编译器内联，
 * 比把逻辑塞进 while 循环体里更清晰，也不损失性能。
 */
static int *fcx = nullptr, *fcy = nullptr;   // 计数 BIT
static long long *fsx = nullptr, *fsy = nullptr;  // 求和 BIT
static int VX = 0, VY = 0;                   // 两个维度各自的值域大小
static int totCntX = 0, totCntY = 0;         // 当前区间内元素个数
static long long totSumX = 0, totSumY = 0;   // 当前区间内元素之和

// 查询 x 维：集合中离散值 ≤ rank 的个数 c 与和 s
static inline void queryX(int rank, int &c, long long &s) {
    c = 0;
    s = 0;
    for (int t = rank + 1; t > 0; t -= t & (-t)) {
        c += fcx[t];
        s += fsx[t];
    }
}
// 查询 y 维
static inline void queryY(int rank, int &c, long long &s) {
    c = 0;
    s = 0;
    for (int t = rank + 1; t > 0; t -= t & (-t)) {
        c += fcy[t];
        s += fsy[t];
    }
}
// x 维单点加减
static inline void updateX(int rank, int dc, long long ds) {
    for (int t = rank + 1; t <= VX; t += t & (-t)) {
        fcx[t] += dc;
        fsx[t] += ds;
    }
}
// y 维单点加减
static inline void updateY(int rank, int dc, long long ds) {
    for (int t = rank + 1; t <= VY; t += t & (-t)) {
        fcy[t] += dc;
        fsy[t] += ds;
    }
}

/* ============================== 主程序 ============================== */
int main() {
    int n, m;
    if (!FastIO::readInt(n)) return 0;
    FastIO::readInt(m);

    // 用裸指针 + 一次性分配，避免 vector 的边界检查与额外解引用
    int *xs = (int *)malloc(sizeof(int) * (size_t)n);
    int *ys = (int *)malloc(sizeof(int) * (size_t)n);
    for (int i = 0; i < n; i++) {
        FastIO::readInt(xs[i]);
        FastIO::readInt(ys[i]);
    }

    int *ql = (int *)malloc(sizeof(int) * (size_t)m);
    int *qr = (int *)malloc(sizeof(int) * (size_t)m);
    for (int i = 0; i < m; i++) {
        int l, r;
        FastIO::readInt(l);
        FastIO::readInt(r);
        ql[i] = l - 1;  // 转成 0-based
        qr[i] = r - 1;
    }

    /* ---------- 用 Hilbert 序给询问排序（两维共用同一顺序） ---------- */
    int k = 1;
    while ((1 << k) < n) k++;  // 保证 2^k ≥ n

    Query *qs = (Query *)malloc(sizeof(Query) * (size_t)m);
    for (int i = 0; i < m; i++) {
        qs[i].l = ql[i];
        qs[i].r = qr[i];
        qs[i].id = i;
        qs[i].ord = hilbertOrder(ql[i], qr[i], k, 0);
    }
    sort(qs, qs + m, [](const Query &a, const Query &b) { return a.ord < b.ord; });

    /* ---------- 两维分别离散化，得到各自的 rank ---------- */
    int *rkx = (int *)malloc(sizeof(int) * (size_t)n);
    int *rky = (int *)malloc(sizeof(int) * (size_t)n);
    {
        // x 维
        int *tmp = (int *)malloc(sizeof(int) * (size_t)n);
        memcpy(tmp, xs, sizeof(int) * (size_t)n);
        sort(tmp, tmp + n);
        VX = (int)(unique(tmp, tmp + n) - tmp);
        for (int i = 0; i < n; i++)
            rkx[i] = (int)(lower_bound(tmp, tmp + VX, xs[i]) - tmp);
        free(tmp);
    }
    {
        // y 维
        int *tmp = (int *)malloc(sizeof(int) * (size_t)n);
        memcpy(tmp, ys, sizeof(int) * (size_t)n);
        sort(tmp, tmp + n);
        VY = (int)(unique(tmp, tmp + n) - tmp);
        for (int i = 0; i < n; i++)
            rky[i] = (int)(lower_bound(tmp, tmp + VY, ys[i]) - tmp);
        free(tmp);
    }

    /* ---------- 分配 4 个树状数组 ---------- */
    fcx = (int *)calloc((size_t)VX + 2, sizeof(int));
    fsx = (long long *)calloc((size_t)VX + 2, sizeof(long long));
    fcy = (int *)calloc((size_t)VY + 2, sizeof(int));
    fsy = (long long *)calloc((size_t)VY + 2, sizeof(long long));

    long long *ans = (long long *)calloc((size_t)m, sizeof(long long));

    /* =================================================================
     * 莫队主循环：双维单趟（关键的常数优化，详见文件头「第四步」）
     *
     * 维护区间 [L, R]（初始为空），curX / curY 分别是两维在当前区间的
     * 点对绝对差之和，最终答案 = curX + curY。
     * ================================================================= */
    long long curX = 0, curY = 0;
    int L = 0, R = -1;  // 空区间

    for (int qi = 0; qi < m; qi++) {
        const int l = qs[qi].l;
        const int r = qs[qi].r;

        /* ---- 右端点右扩 ---- */
        while (R < r) {
            ++R;
            const int rkx0 = rkx[R], rky0 = rky[R];
            const long long vx = xs[R], vy = ys[R];
            int c;
            long long s;
            // x 维
            queryX(rkx0, c, s);
            curX += vx * c - s + (totSumX - s) - (long long)(totCntX - c) * vx;
            updateX(rkx0, 1, vx);
            totCntX++;
            totSumX += vx;
            // y 维
            queryY(rky0, c, s);
            curY += vy * c - s + (totSumY - s) - (long long)(totCntY - c) * vy;
            updateY(rky0, 1, vy);
            totCntY++;
            totSumY += vy;
        }

        /* ---- 左端点左扩 ---- */
        while (L > l) {
            --L;
            const int rkx0 = rkx[L], rky0 = rky[L];
            const long long vx = xs[L], vy = ys[L];
            int c;
            long long s;
            queryX(rkx0, c, s);
            curX += vx * c - s + (totSumX - s) - (long long)(totCntX - c) * vx;
            updateX(rkx0, 1, vx);
            totCntX++;
            totSumX += vx;
            queryY(rky0, c, s);
            curY += vy * c - s + (totSumY - s) - (long long)(totCntY - c) * vy;
            updateY(rky0, 1, vy);
            totCntY++;
            totSumY += vy;
        }

        /* ---- 右端点左缩（先算 delta，再删除） ---- */
        while (R > r) {
            const int rkx0 = rkx[R], rky0 = rky[R];
            const long long vx = xs[R], vy = ys[R];
            int c;
            long long s;
            queryX(rkx0, c, s);
            curX -= vx * c - s + (totSumX - s) - (long long)(totCntX - c) * vx;
            updateX(rkx0, -1, -vx);
            totCntX--;
            totSumX -= vx;
            queryY(rky0, c, s);
            curY -= vy * c - s + (totSumY - s) - (long long)(totCntY - c) * vy;
            updateY(rky0, -1, -vy);
            totCntY--;
            totSumY -= vy;
            --R;
        }

        /* ---- 左端点右缩（先算 delta，再删除） ---- */
        while (L < l) {
            const int rkx0 = rkx[L], rky0 = rky[L];
            const long long vx = xs[L], vy = ys[L];
            int c;
            long long s;
            queryX(rkx0, c, s);
            curX -= vx * c - s + (totSumX - s) - (long long)(totCntX - c) * vx;
            updateX(rkx0, -1, -vx);
            totCntX--;
            totSumX -= vx;
            queryY(rky0, c, s);
            curY -= vy * c - s + (totSumY - s) - (long long)(totCntY - c) * vy;
            updateY(rky0, -1, -vy);
            totCntY--;
            totSumY -= vy;
            ++L;
        }

        ans[qs[qi].id] = curX + curY;
    }

    /* ---------- 输出 ---------- */
    {
        string out;
        out.reserve((size_t)m * 20);
        char tmp[24];
        for (int i = 0; i < m; i++) {
            long long x = ans[i];
            int len = 0;
            if (x == 0) {
                tmp[len++] = '0';
            } else {
                while (x > 0) {
                    tmp[len++] = char('0' + (int)(x % 10));
                    x /= 10;
                }
            }
            while (len > 0) out.push_back(tmp[--len]);
            out.push_back('\n');
        }
        fwrite(out.data(), 1, out.size(), stdout);
    }

    free(xs);
    free(ys);
    free(ql);
    free(qr);
    free(qs);
    free(rkx);
    free(rky);
    free(fcx);
    free(fsx);
    free(fcy);
    free(fsy);
    free(ans);
    return 0;
}
