/*
 * 蓝桥杯 第2届国际赛 试题F：资源运输
 * =====================================================================
 *
 * 【题意】
 *   有 n 个星球、m 条双向路线，第 i 条路线连接 a_i 与 b_i，重要程度为 c_i。
 *   要从中选出**恰好 n-1 条**路线，使得 n 个星球连通——也就是选出一棵
 *   **生成树**。某种选法 P 的"优秀程度"定义为
 *        V_P = ∏_{e ∈ P} W_e      （树中每条边重要程度的乘积）
 *   求所有生成树选法优秀程度的**平均值** Ans（有理数 p/q），
 *   输出满足 0 <= s < 998244353 且 s*q ≡ p (mod 998244353) 的整数 s。
 *
 *   样例1：n=3, m=2，边 1-3(5)、2-1(6)。m = n-1 只有唯一选法，
 *          优秀程度 = 5*6 = 30 → 输出 30。
 *   样例2：n=7, m=7（一棵树 + 一条额外边，构成一个三角形 1-2-3），
 *          共 3 棵生成树，输出 63511277。
 *
 * 【算法：矩阵树定理（Matrix-Tree Theorem）】
 *   记生成树集合为 T，生成树个数为 τ = |T|，则
 *        Ans = ( Σ_{T} ∏_{e∈T} W_e ) / τ  (mod p)     p = 998244353
 *
 *   分子与分母都可以用矩阵树定理一次算出：
 *
 *   1) **分子（加权生成树和）**：构造加权 Laplacian 矩阵 L_W（n×n）：
 *          L_W[i][i] = Σ_{e 关联 i} W_e
 *          L_W[i][j] = -Σ_{e 连接 i,j} W_e      (i != j)
 *      则 L_W 的**任意** (n-1) 阶主子式的行列式都等于 Σ_T ∏_{e∈T} W_e。
 *      （这就是加权版本的矩阵树定理。）
 *
 *   2) **分母（生成树计数）**：把所有权重换成 1，得到计数 Laplacian L_1：
 *          L_1[i][i] = deg(i)，L_1[i][j] = -（i,j 之间的边数）
 *      其任意 (n-1) 阶主子式行列式 = τ。
 *
 *   于是 Ans = det(L_W 去掉第 n 行第 n 列) * det(L_1 去掉第 n 行第 n 列)^{-1}。
 *   两者都是 (n-1)×(n-1) 的行列式，用模 p 高斯消元 O(n^3) 求出。
 *
 * 【细节】
 *   · p = 998244353 是质数，除法用费马小定理求逆元（快速幂）。
 *   · 高斯消元时主元可能为 0，需要向下找一行非零行交换；整行都零则行列式为 0。
 *   · **自环**（a == b）不能进入任何生成树，直接忽略，不要计入 Laplacian。
 *   · 重边：题面说不会有两个星球间多于一条路线，但代码按"累加"处理，
 *     即使有重边也正确（Laplacian 中对应位置叠加）。
 *   · 若图不连通，则 τ = 0（分母为 0）。此时不存在任何合法选法，
 *     按题目语义输出 0。（题面明说"不保证能连接所有 n 个星球"，故必须处理。）
 *   · n == 1 时（题面保证 n>=2，防御性处理）：空树乘积为 1、个数为 1，输出 1。
 *
 * 【复杂度】
 *   两次 (n-1) 阶行列式，每次 O(n^3)。n <= 300 → 约 2*(300^3/3) ≈ 1.8e7 次
 *   乘加，实际运行几十毫秒；空间 O(n^2)。
 *
 * 【验证】
 *   与"枚举全部 (n-1) 元子集 + 并查集判连通"的暴力在小数据上逐一对拍
 *   （见测试记录），并核对两个样例。
 */
#include <cstdio>
#include <vector>
using namespace std;

typedef long long ll;
static const ll MOD = 998244353;

/* 快速幂：求 base^e mod MOD */
static ll power(ll base, ll e) {
    ll r = 1 % MOD;
    base %= MOD;
    if (base < 0) base += MOD;
    while (e > 0) {
        if (e & 1) r = r * base % MOD;
        base = base * base % MOD;
        e >>= 1;
    }
    return r;
}

/* 模 MOD 求逆元（MOD 为质数，费马小定理） */
static ll modInv(ll a) {
    return power(a, MOD - 2);
}

/*
 * 求矩阵 a（n×n，元素已在 [0,MOD)）的行列式 mod MOD。
 * 高斯消元 + 行交换（交换变号），主元为 0 则向下找非零行。
 * 传入的 a 会被破坏（按值传入由调用方决定是否复制）。
 */
static ll determinant(vector<vector<ll>> a, int n) {
    ll det = 1;
    for (int i = 0; i < n; i++) {
        /* 找第 i 列上从第 i 行起第一个非零主元 */
        int piv = -1;
        for (int r = i; r < n; r++) {
            if (a[r][i] % MOD != 0) { piv = r; break; }
        }
        if (piv < 0) return 0;                  /* 该列全零 → 行列式为 0 */
        if (piv != i) {
            for (int c = i; c < n; c++) {
                ll tmp = a[i][c]; a[i][c] = a[piv][c]; a[piv][c] = tmp;
            }
            det = (MOD - det) % MOD;            /* 交换两行，行列式变号 */
        }
        det = det * a[i][i] % MOD;
        ll inv = modInv(a[i][i]);
        /* 用第 i 行消去下面各行的第 i 列 */
        for (int r = i + 1; r < n; r++) {
            if (a[r][i] == 0) continue;
            ll factor = a[r][i] * inv % MOD;
            for (int c = i; c < n; c++) {
                a[r][c] = (a[r][c] - factor * a[i][c]) % MOD;
                if (a[r][c] < 0) a[r][c] += MOD;
            }
        }
    }
    return det % MOD;
}

int main() {
    int n, m;
    if (scanf("%d %d", &n, &m) != 2) return 0;

    if (n <= 1) {                   /* 防御：只有一个星球，空树即唯一方案 */
        printf("1\n");
        return 0;
    }

    /* 两张 Laplacian：加权（分子）/ 计数（分母），规模 n×n */
    vector<vector<ll>> lw(n, vector<ll>(n, 0));   /* weighted */
    vector<vector<ll>> l1(n, vector<ll>(n, 0));   /* counting */

    for (int i = 0; i < m; i++) {
        int a, b;
        ll c;
        if (scanf("%d %d %lld", &a, &b, &c) != 3) break;
        a--; b--;
        c %= MOD;
        if (c < 0) c += MOD;
        if (a == b) continue;                     /* 自环不影响生成树，忽略 */

        /* 加权 Laplacian */
        lw[a][a] = (lw[a][a] + c) % MOD;
        lw[b][b] = (lw[b][b] + c) % MOD;
        lw[a][b] = (lw[a][b] - c) % MOD;
        lw[b][a] = (lw[b][a] - c) % MOD;

        /* 计数 Laplacian（权重 1） */
        l1[a][a] = (l1[a][a] + 1) % MOD;
        l1[b][b] = (l1[b][b] + 1) % MOD;
        l1[a][b] = (l1[a][b] - 1) % MOD;
        l1[b][a] = (l1[b][a] - 1) % MOD;
    }

    /* 取 (n-1) 阶主子式：删去最后一行、最后一列 */
    int k = n - 1;
    vector<vector<ll>> mw(k, vector<ll>(k));
    vector<vector<ll>> m1(k, vector<ll>(k));
    for (int i = 0; i < k; i++)
        for (int j = 0; j < k; j++) {
            mw[i][j] = ((lw[i][j] % MOD) + MOD) % MOD;
            m1[i][j] = ((l1[i][j] % MOD) + MOD) % MOD;
        }

    ll num = determinant(mw, k);   /* Σ_T ∏ W_e */
    ll den = determinant(m1, k);   /* τ = 生成树个数 */

    if (den == 0) {
        /* 图不连通（或 τ 恰为 p 的倍数）：不存在合法选法，输出 0 */
        printf("0\n");
        return 0;
    }

    ll ans = num * modInv(den) % MOD;
    printf("%lld\n", ans);
    return 0;
}
