/*
**题目名称**：放苹果

**描述**

我们需要将 \(m\) 个相同的苹果放入 \(n\) 个相同的盘子中，允许有的盘子空着不放。求解有多少种不同的分法。

**输入描述**

输入两个整数 \(m, n\)（\(0 \leq m \leq 10;\ 1 \leq n \leq 10\)）代表苹果数、盘子数。

**输出描述**

输出一个整数，代表不同的分法数量。

**示例1**

输入：
```
3 2
```
输出：
```
2
```

**示例2**

输入：
```
7 3
```
输出：
```
8
```

**说明**

注意，由于苹果和盘子都是相同的，所以 \(3,0\) 和 \(0,3\) 是同一种分法。
*/

#include <cstring>
#include <iostream>
using namespace std;

int dp[11][11];

// f(m, n)：m 个相同苹果放入至多 n 个相同盘子的分法数
int ways(int m, int n) {
    if (m == 0)
        return 1; // 所有盘子空着，1 种
    if (n == 0)
        return 0; // 有苹果但没有盘子
    if (dp[m][n] != -1)
        return dp[m][n];
    if (m < n)
        return dp[m][n] = ways(m, m); // 多余的盘子必然空着
    // 要么存在空盘，要么每个盘子至少 1 个苹果（各去掉 1 个）
    return dp[m][n] = ways(m, n - 1) + ways(m - n, n);
}

int main() {
    ios_base::sync_with_stdio(false);
    cin.tie(NULL);

    int m, n;
    cin >> m >> n;
    memset(dp, -1, sizeof(dp));
    cout << ways(m, n) << '\n';
    return 0;
}
