/*
# BM65 最长公共子序列(二)
- **难度**：中等
- **通过率**：31.64%
- **时间限制**：3秒
- **空间限制**：256M

## 题目核心要求
给定两个字符串 `str1` 和 `str2`，输出二者的**最长公共子序列**。若最长公共子序列为空，则返回字符串 `"-1"`。题目保证输入数据仅存在一个最长公共子序列。

## 数据范围与复杂度要求
- **数据范围**：$0 \le |str1|,|str2| \le 2000$
- **要求**：空间复杂度 $O(n^2)$，时间复杂度 $O(n^2)$

## 示例
| 输入 | 输出 |
|------|------|
| "1A2C3D4B56","B1D23A456A" | "123456" |
| "abc","def" | "-1" |
| "abc","abc" | "abc" |
| "ab","" | "-1" |
*/

#include <string>
#include <vector>
using namespace std;

class Solution {
public:
    /**
     * 代码中的类名、方法名、参数名已经指定，请勿修改，直接返回方法规定的值即可
     *
     * longest common subsequence
     * @param s1 string字符串 the string
     * @param s2 string字符串 the string
     * @return string字符串
     */
    string LCS(string s1, string s2) {
        int n = (int)s1.size(), m = (int)s2.size();
        if (n == 0 || m == 0) return "-1";

        // dp[i][j] 表示 s1[0..i-1] 与 s2[0..j-1] 的最长公共子序列长度
        vector<vector<int>> dp(n + 1, vector<int>(m + 1, 0));

        // 自底向上构建 DP 表
        for (int i = 1; i <= n; i++) {
            for (int j = 1; j <= m; j++) {
                if (s1[i - 1] == s2[j - 1]) {
                    // 当前字符相等，从左上角继承并加一
                    dp[i][j] = dp[i - 1][j - 1] + 1;
                } else {
                    // 字符不等，取上方或左方的较大值
                    dp[i][j] = max(dp[i - 1][j], dp[i][j - 1]);
                }
            }
        }

        int len = dp[n][m];
        if (len == 0) return "-1";

        // 从 dp[n][m] 回溯，逆向构造最长公共子序列
        string ans(len, ' ');
        int i = n, j = m, idx = len - 1;
        while (i > 0 && j > 0) {
            if (s1[i - 1] == s2[j - 1]) {
                // 字符相等时，该字符属于 LCS
                ans[idx--] = s1[i - 1];
                i--;
                j--;
            } else if (dp[i - 1][j] > dp[i][j - 1]) {
                // 上方的值更大，向上回溯
                i--;
            } else {
                // 左方的值更大或相等，向左回溯
                j--;
            }
        }

        return ans;
    }
};
