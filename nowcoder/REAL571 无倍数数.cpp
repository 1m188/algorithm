/*
# REAL571 无倍数数
中等  通过率：2.44%  时间限制：1秒    空间限制：64M
知识点：穷举

校招时部分企业笔试将禁止编程题跳出页面，为提前适应，练习时请使用在线自测，而非本地IDE。

## 描述
小M得到了n个互不相同的正整数a_i，在这n个数中，某个数称为无倍数数当且仅当其他的数都不是它的倍数。请你帮小M找出这n个数中所有的无倍数数，并以升序输出。

## 输入描述
第一行包含一个整数n。1≤n≤10^5
第二行包含n个互不相同的正整数A_i。1≤A_i≤10^7

## 输出描述
按升序输出所有的无倍数数，以空格分隔。

## 示例1
输入：
```
3
8 4 12
```
输出：
```
8 12
```

## 分析
 * 对于每个数 x，若存在另一个数 y（y ≠ x）使得 y % x == 0，则 x 不是无倍数数。
 * 即：检查 x 的倍数 2x, 3x, ... ≤ max_A 是否在集合中出现。
 *
 * 算法：
 *  1. 排序输入，同时找到最大值 max_A。
 *  2. 用布尔数组标记每个数是否在集合中（present）。
 *  3. 遍历排序后的每个数 x：
 *     - 遍历 x 的倍数 mult = 2x, 3x, ... ≤ max_A
 *     - 若 present[mult] 为真，则 x 不是无倍数数，终止内层循环
 *     - 若所有倍数均不在集合中，则 x 是无倍数数
 *  4. 输出所有无倍数数（已按升序排列）。
 *
 *  虽然内层循环看似 O(max_A / x)，但一旦找到第一个倍数即终止，
 *  实际运行效率很高。对于 n=10^5 且值域达 10^7 的数据可在一秒内完成。
 */

#include <algorithm>
#include <cstdio>
#include <vector>

using namespace std;

int main() {
    int n;
    (void)!scanf("%d", &n);

    vector<int> a(n);
    int max_val = 0;
    for (int i = 0; i < n; i++) {
        (void)!scanf("%d", &a[i]);
        if (a[i] > max_val) max_val = a[i];
    }

    // 标记每个数是否在集合中
    vector<char> present(max_val + 1, 0);
    for (int x : a) {
        present[x] = 1;
    }

    sort(a.begin(), a.end());

    vector<int> ans;

    for (int x : a) {
        bool has_multiple = false;
        // 检查 x 的所有倍数是否在集合中，找到第一个即终止
        for (long long mult = 2LL * x; mult <= max_val; mult += x) {
            if (present[mult]) {
                has_multiple = true;
                break;
            }
        }
        if (!has_multiple) {
            ans.push_back(x);
        }
    }

    for (int i = 0; i < (int)ans.size(); i++) {
        if (i > 0) printf(" ");
        printf("%d", ans[i]);
    }
    printf("\n");

    return 0;
}
