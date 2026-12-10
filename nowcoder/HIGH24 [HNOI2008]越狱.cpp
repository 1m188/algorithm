/*
**题目名称**：[HNOI2008]越狱

**描述**

监狱共有按顺序编号 1∼N 的 N 个房间，每个房间关押一名犯人。已知存在 M 种宗教，每名犯人恰好信仰其中一种。若存在相邻房间 (i,i+1) 的两名犯人信仰相同宗教，则可能发生越狱。请计算可能发生越狱的分配方案数量，对 P=100003 取模。

**输入描述**

在一行上输入两个整数 M,N，满足：

- 1 ≤ M ≤ 10^8
- 1 ≤ N ≤ 10^12

**输出描述**

输出一个整数，表示可能发生越狱的方案数量模 P 的值。

**示例1**

输入：
```
2 3
```
输出：
```
6
```
*/

#include <iostream>
using namespace std;

const long long MOD = 100003;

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

    long long m, n;
    cin >> m >> n;
    // 总数 - 安全方案数（相邻房间信仰不同）
    // 安全：第一间 m 种，其后每间 m-1 种，即 m * (m-1)^(n-1)
    long long total = mod_pow(m, n);
    long long safe = mod_pow(m - 1, n - 1) * (m % MOD) % MOD;
    cout << (total - safe + MOD) % MOD << '\n';
    return 0;
}
