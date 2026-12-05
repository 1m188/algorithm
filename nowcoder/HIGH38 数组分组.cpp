/*
**题目名称**：数组分组

**描述**

对于给定的 n 个整数 a₁, a₂, …, aₙ，将其分为 a, b 两个数组，满足：

- 所有 5 的倍数元素均在 a 数组中；
- 所有 3 的倍数元素（不包括 5 的倍数）均在 b 数组中；
- 其他元素可以任意分配。

求解是否存在一种分配方案，使得 a 数组中各个元素之和等于 b 数组中各个元素之和。每一个元素要么在 a 数组中，要么在 b 数组中；数组可以为空，此时和为 0。如果存在这样的方案，输出 `true`，否则输出 `false`。

**输入描述**

第一行输入一个整数 n（1 ≤ n ≤ 30）代表给定的整数个数。

第二行输入 n 个整数 a₁, a₂, …, aₙ（−500 ≤ aᵢ ≤ 500）。

保证数据随机生成。

**输出描述**

如果存在满足条件的分配方案，输出 `true`，否则输出 `false`。

**示例1**

输入：
```
4
1 5 -5 1
```
输出：
```
true
```

**示例2**

输入：
```
3
3 5 8
```
输出：
```
false
```

**通过率**：26.33%

**时间限制**：1秒

**空间限制**：32M
*/

#include <bitset>
#include <iostream>
#include <vector>
using namespace std;

int main() {
    ios_base::sync_with_stdio(false);
    cin.tie(NULL);

    int n;
    cin >> n;
    int sum5 = 0; // 5 的倍数（必进 a 组）
    int sum3 = 0; // 3 的倍数且非 5 的倍数（必进 b 组）
    int free_total = 0;
    vector<int> free_list; // 可任意分配的元素
    for (int i = 0; i < n; i++) {
        int v;
        cin >> v;
        if (v % 5 == 0)
            sum5 += v;
        else if (v % 3 == 0)
            sum3 += v;
        else {
            free_total += v;
            free_list.push_back(v);
        }
    }

    // 设自由元素中分给 a 组的和为 S，则要求
    // sum5 + S == sum3 + (free_total - S)，即 2S = sum3 + free_total - sum5
    int diff = sum3 + free_total - sum5;
    if (diff % 2 != 0) {
        cout << "false\n";
        return 0;
    }
    int target = diff / 2;

    // 子集和判断：自由元素能否凑出 target（可正可负）
    // 总和不超过 ±15000，用 bitset 表示可达和（偏移 15000）
    const int OFF = 15000;
    bitset<30001> dp;
    dp[OFF] = 1; // 和为 0 可达
    for (int x : free_list) {
        if (x >= 0)
            dp |= dp << x;
        else
            dp |= dp >> (-x);
    }
    if (target >= -OFF && target <= OFF && dp[target + OFF])
        cout << "true\n";
    else
        cout << "false\n";
    return 0;
}
