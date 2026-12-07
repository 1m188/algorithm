/*
**题目名称**：子数列求积

**描述**

给定一个长度为 \(n\) 的正整数序列 \(\{a_1, a_2, \dots, a_n\}\)。接下来有 \(q\) 次独立查询，第 \(j\) 次查询给出一对下标 \(l_j, r_j\)，请你计算区间乘积 \(\prod_{i=l_j}^{r_j} a_i\) 并对模数 \(10^9+7\) 取模后的结果。

**输入描述**

第一行输入两个整数 \(n, q\)（\(1 \leq n, q \leq 10^5\)），分别表示序列长度与查询数量。

第二行输入 \(n\) 个整数 \(a_1, a_2, \dots, a_n\)（\(1 \leq a_i < 10^9+7\)），表示序列元素。

此后 \(q\) 行，第 \(j\) 行输入两个整数 \(l_j, r_j\)（\(1 \leq l_j \leq r_j \leq n\)），表示一次查询的左右端点。

**输出描述**

输出一行 \(q\) 个用空格隔开的整数，第 \(j\) 个整数为第 \(j\) 次查询的答案。

**示例1**

输入：
```
5 3
1 2 3 4 5
1 2
1 3
2 5
```

输出：
```
2 6 120
```

**说明**

区间 \([1,2]\) 的乘积为 \(1 \times 2 = 2\)；区间 \([1,3]\) 的乘积为 \(1 \times 2 \times 3 = 6\)；区间 \([2,5]\) 的乘积为 \(2 \times 3 \times 4 \times 5 = 120\)。

**通过率**：35.33%

**时间限制**：1秒

**空间限制**：256M
*/

#include <iostream>
#include <vector>
using namespace std;

const long long MOD = 1000000007LL;

// 快速幂求 base^exp mod MOD
long long mod_pow(long long base, long long exp) {
    long long r = 1;
    while (exp > 0) {
        if (exp & 1)
            r = r * base % MOD;
        base = base * base % MOD;
        exp >>= 1;
    }
    return r;
}

int main() {
    ios_base::sync_with_stdio(false);
    cin.tie(NULL);

    int n, q;
    cin >> n >> q;
    // 前缀积（模 MOD）
    vector<long long> pref(n + 1, 1);
    for (int i = 1; i <= n; i++) {
        long long x;
        cin >> x;
        pref[i] = pref[i - 1] * (x % MOD) % MOD;
    }

    for (int j = 0; j < q; j++) {
        int l, r;
        cin >> l >> r;
        // 区间乘积 = pref[r] / pref[l-1]，用费马小定理求逆元
        long long inv = mod_pow(pref[l - 1], MOD - 2);
        long long ans = pref[r] * inv % MOD;
        if (j > 0)
            cout << ' ';
        cout << ans;
    }
    cout << '\n';
    return 0;
}
