/*
**题目名称**：取数游戏

**描述**

一个 N×M 的由非负整数构成的数字矩阵，你需要在其中取出若干个数字，使得取出的任意两个数字不相邻（若一个数字在另外一个数字相邻的8个格子中的一个即认为这两个数字相邻），求取出数字和最大是多少。

**输入描述**

第一行有一个正整数 T（1≤T≤20），表示了有 T 组数据。对于每一组数据，第一行有两个正整数 N, M（1≤N,M≤6），表示了数字矩阵为 N 行 M 列。接下来 N 行，每行 M 个非负整数，描述了这个数字矩阵，满足 1≤ai,j≤10^5。

**输出描述**

输出共 T 行，每行一个非负整数，输出所求得的答案。

**示例1**

输入：
```
1
3 3
1 1 1
1 1 1
1 1 1
```
输出：
```
4
```
*/

#include <iostream>
#include <vector>
using namespace std;

int main() {
    ios_base::sync_with_stdio(false);
    cin.tie(NULL);

    int T;
    cin >> T;
    while (T--) {
        int n, m;
        cin >> n >> m;
        vector<vector<int>> a(n, vector<int>(m));
        for (auto &row : a)
            for (auto &v : row)
                cin >> v;

        int states = 1 << m;
        // 每行按状态 mask 选取的和
        vector<vector<long long>> rowsum(n, vector<long long>(states, 0));
        for (int i = 0; i < n; i++)
            for (int mask = 0; mask < states; mask++)
                for (int j = 0; j < m; j++)
                    if (mask >> j & 1)
                        rowsum[i][mask] += a[i][j];

        // 行内合法：同一行左右两格不能同时选
        auto valid = [](int mask) { return (mask & (mask << 1)) == 0; };
        // 相邻两行兼容：上下相邻与两条对角线均不允许同时选
        auto compatible = [](int x, int y) {
            return (x & y) == 0 && ((x << 1) & y) == 0 && ((x >> 1) & y) == 0;
        };

        // dp[i][mask]：前 i 行取完且第 i 行状态为 mask 的最大和
        vector<vector<long long>> dp(n, vector<long long>(states, -1));
        for (int mask = 0; mask < states; mask++)
            if (valid(mask))
                dp[0][mask] = rowsum[0][mask];
        for (int i = 1; i < n; i++)
            for (int mask = 0; mask < states; mask++) {
                if (!valid(mask))
                    continue;
                long long best = -1;
                for (int prev = 0; prev < states; prev++)
                    if (dp[i - 1][prev] >= 0 && compatible(prev, mask))
                        best = max(best, dp[i - 1][prev]);
                if (best >= 0)
                    dp[i][mask] = best + rowsum[i][mask];
            }

        long long ans = 0;
        for (int mask = 0; mask < states; mask++)
            ans = max(ans, dp[n - 1][mask]);
        cout << ans << '\n';
    }
    return 0;
}
