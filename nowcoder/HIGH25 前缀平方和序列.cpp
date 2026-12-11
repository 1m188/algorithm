/*
**题目名称**：前缀平方和序列

**描述**

设正整数序列 \(\{a_1, a_2, \dots, a_n\}\) 的前缀和为 \(s_i = \sum_{j=1}^{i} a_j\)。若对于所有 \(1 \le i \le n\)，\(s_i\) 都是完全平方数，则称该序列为一条**前缀平方序列**。

给定两个正整数 \(n\) 与 \(x\)，请你计算满足以下条件的前缀平方序列数量：

*   序列长度为 \(n\)；
*   对任意前缀和 \(s_i\) 均有 \(1 \le s_i \le x\)。

结果对 \(P = 1\,000\,000\,007\) 取模。

**输入描述**

在一行上输入两个整数 \(n, x\)（\(1 \le n \le 10^3,\ 1 \le x \le 10^6\)）。

**输出描述**

输出一个整数，表示满足条件的序列数量模 \(P\) 的值。

**示例1**

输入：
```
4 26
```
输出：
```
5
```
*/

#include <iostream>
#include <vector>
using namespace std;

const long long MOD = 1000000007LL;

int main() {
    ios_base::sync_with_stdio(false);
    cin.tie(NULL);

    int n, x;
    cin >> n >> x;
    // 所有不超过 x 的完全平方数（前缀和的候选值）
    vector<long long> sq;
    for (long long k = 1; k * k <= x; k++)
        sq.push_back(k * k);
    int sz = (int)sq.size();
    if (n > sz) { // 长度超过可用平方数个数，无解
        cout << 0 << '\n';
        return 0;
    }

    // dp[j]：当前长度下，最后一个前缀和为 sq[j] 的序列数
    // 长度 1：每个平方数都可作为唯一一个前缀和
    vector<long long> dp(sz, 1);
    for (int i = 2; i <= n; i++) {
        // 新前缀和必须严格大于上一个且均为平方数：
        // dp 新[j] = sum(dp 旧[t])，t < j，用前缀和 O(sz) 转移
        vector<long long> pref(sz + 1, 0);
        for (int j = 0; j < sz; j++)
            pref[j + 1] = (pref[j] + dp[j]) % MOD;
        for (int j = 0; j < sz; j++)
            dp[j] = pref[j];
    }

    long long ans = 0;
    for (long long v : dp)
        ans = (ans + v) % MOD;
    cout << ans << '\n';
    return 0;
}
