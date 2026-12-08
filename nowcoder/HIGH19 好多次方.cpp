/*
**题目名称**：好多次方

**描述**

给定三个正整数 \(a, b, c\)，请计算以下表达式的值：

\[
a^{b^{c}} \bmod (10^9+7)
\]

即先求 \(b^{c}\) 的值 \(pow\)，再以该结果为指数计算 \(a^{pow}\) 的值，最后对模数 \(10^9+7\) 取模。

**输入描述**

第一行输入一个整数 \(T\)（\(1 \leq T \leq 10^4\)）表示测试用例数量。

接下来 \(T\) 行，每行输入三个整数 \(a, b, c\)（\(1 \leq a, b, c \leq 10^9\)）。

**输出描述**

对于每个测试用例，输出一行一个整数，表示 \(a^{b^{c}} \bmod (10^9+7)\) 的值。

**示例1**

输入：
```
1
2 2 2
```

输出：
```
16
```

**通过率**：39.53%

**时间限制**：1秒

**空间限制**：256M
*/

#include <iostream>
using namespace std;

const long long MOD = 1000000007LL;
const long long MOD1 = MOD - 1; // 1e9+6

// 快速幂求 base^exp mod mod
long long mod_pow(long long base, long long exp, long long mod) {
    long long r = 1;
    base %= mod;
    while (exp > 0) {
        if (exp & 1)
            r = r * base % mod;
        base = base * base % mod;
        exp >>= 1;
    }
    return r;
}

int main() {
    ios_base::sync_with_stdio(false);
    cin.tie(NULL);

    int T;
    cin >> T;
    while (T--) {
        long long a, b, c;
        cin >> a >> b >> c;
        // 指数 b^c 巨大；a 与素数 MOD 互质（a < MOD），
        // 由费马小定理可将指数对 MOD-1 化简
        long long e = mod_pow(b, c, MOD1); // b^c mod (MOD-1)
        cout << mod_pow(a, e, MOD) << '\n';
    }
    return 0;
}
