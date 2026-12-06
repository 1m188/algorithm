/*
**题目名称**：模板——分数取模

**描述**

在算法竞赛中，计算分数在模意义下的值十分常见。设质数 \(P = 1000000007\)。给定 \(t\) 组数据，每组给出两个整数 \(a, b\)，请你计算下述表达式的值：

\[
\frac{a}{b} \bmod P
\]

**输入描述**

第一行输入一个整数 \(t\ (1 \le t \le 10^4)\) 表示测试组数。

随后 \(t\) 行，每行输入两个整数 \(a, b\)，满足：

- \(-10^9 \le a \le 10^9\)；
- \(1 \le b \le 10^9\)。

**输出描述**

对每组数据，在一行上输出 \(\frac{a}{b} \bmod P\) 的值（保证为 \([0, P-1]\) 之间的整数）。

**示例1**

输入：
```
3
1 2
3 4
10 5
```
输出：
```
500000004
750000006
2
```

**示例2**

输入：
```
1
-114514 1919810
```
输出：
```
101224601
```

**通过率**：58.64%

**时间限制**：1秒

**空间限制**：256M
*/

#include <iostream>
using namespace std;

const long long MOD = 1000000007LL;

// 快速幂求 base^exp mod MOD
long long mod_pow(long long base, long long exp) {
    long long r = 1;
    base %= MOD;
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

    int t;
    cin >> t;
    while (t--) {
        long long a, b;
        cin >> a >> b;
        // a / b = a * b^(P-2) (mod P)（费马小定理，P 为素数）
        long long aa = ((a % MOD) + MOD) % MOD; // a 可能为负，取为正
        cout << aa * mod_pow(b, MOD - 2) % MOD << '\n';
    }
    return 0;
}
