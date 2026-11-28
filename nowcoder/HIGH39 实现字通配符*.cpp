/*
**题目名称**：实现字通配符*

**描述**

在 Linux Shell 中，通配符 `*` 代表任意长度（可为 0）的字符串。给定：

- 一条模式串 `p`（仅包含可见字符及通配符 `*`，无其他元字符）；
- 一条目标串 `s`（仅包含除通配符 `*` 以外的可见字符）；

请输出 `s` 中所有与 `p` 匹配的子串的起始位置（从 0 开始计）及长度。若不存在匹配，输出 `-1 0`。多组匹配按"起始位置升序，长度升序"排序输出。`*` 可匹配空串；匹配不要求整个 `s`，只需匹配其任一连续子串。

**输入描述**

第一行：模式串 `p`（长度不超过 20）
第二行：目标串 `s`（长度不超过 10³）

**输出描述**

对每一个匹配子串输出 `匹配起始位置 匹配的长度`（空格分隔）一行；若无匹配输出 `-1 0`。

**示例1**

输入：
```
shopee*.com
shopeemobile.com
```
输出：
```
0 16
```
说明：0 起始位置，16 长度

**示例2**

输入：
```
*.com
shopeemobile.com
```
输出：
```
0 16
1 15
2 14
3 13
4 12
5 11
6 10
7 9
8 8
9 7
10 6
11 5
12 4
```


**示例3**

输入：
```
o*m
shopeemobile.com
```
输出：
```
2 5
2 14
7 9
14 2
```


**备注**

本题已于下方时间节点更新，请注意题解时效性：2025-12-25 原数据范围有误，已修正为 ，同时重造了数据；时间限制拓展为 2s，空间限制拓展为 256MB。
*/

#include <iostream>
#include <string>
#include <vector>
using namespace std;

int main() {
    ios_base::sync_with_stdio(false);
    cin.tie(NULL);

    string p, s;
    cin >> p >> s;
    int n = (int)s.size();
    int m = (int)p.size();

    bool found = false;
    // 对每个起点 l 做通配符匹配 DP：
    // dp[j] 表示模式串 p 的前 i 个字符能否匹配 s[l..l+j) 的前 j 个字符
    vector<char> dp(n + 1, 0), ndp(n + 1, 0);
    for (int l = 0; l < n; l++) {
        fill(dp.begin(), dp.end(), 0);
        dp[0] = 1; // 空前缀匹配空串
        for (int i = 1; i <= m; i++) {
            fill(ndp.begin(), ndp.end(), 0);
            if (p[i - 1] == '*') {
                // '*' 匹配空串，或匹配一个字符后继续匹配
                for (int j = 0; j <= n - l; j++)
                    ndp[j] = dp[j] || (j > 0 && ndp[j - 1]);
            } else {
                for (int j = 1; j <= n - l; j++)
                    if (p[i - 1] == s[l + j - 1])
                        ndp[j] = dp[j - 1];
            }
            dp.swap(ndp);
        }
        // 长度 j >= 1 的匹配子串（起始升序、长度升序输出）
        for (int j = 1; j <= n - l; j++) {
            if (dp[j]) {
                cout << l << ' ' << j << '\n';
                found = true;
            }
        }
    }
    if (!found)
        cout << "-1 0\n";
    return 0;
}
