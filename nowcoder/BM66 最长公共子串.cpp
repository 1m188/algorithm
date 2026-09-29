/*
# BM66 最长公共子串
- **难度**：中等
- **通过率**：31.87%
- **时间限制**：1秒
- **空间限制**：256M

## 题目核心要求
给定两个字符串 `str1` 和 `str2`，输出两个字符串的**最长公共子串**。题目保证最长公共子串存在且唯一。

## 数据范围与复杂度要求
- **数据范围**：$1 \le |str1|,|str2| \le 5000$
- **要求**：空间复杂度 $O(n^2)$，时间复杂度 $O(n^2)$

## 示例
| 输入 | 输出 |
|------|------|
| "1AB2345CD","12345EF" | "2345" |
*/

#include <string>
#include <vector>
using namespace std;

class Solution {
public:
    /**
     * 代码中的类名、方法名、参数名已经指定，请勿修改，直接返回方法规定的值即可
     *
     * longest common substring
     * @param str1 string字符串 the string
     * @param str2 string字符串 the string
     * @return string字符串
     */
    string LCS(string str1, string str2) {
        int n = (int)str1.size(), m = (int)str2.size();

        // dp[j] 表示以 str1[i-1] 和 str2[j-1] 结尾的最长公共后缀长度
        // 仅保留上一行的状态，空间复杂度优化为 O(m)
        vector<int> dp(m + 1, 0);
        int maxLen = 0; // 当前找到的最长公共子串长度
        int endPos = 0; // 最长公共子串在 str1 中的终止位置（索引 +1）

        for (int i = 1; i <= n; i++) {
            // 必须从右向左遍历，保证 dp[j-1] 仍为上一行的值
            for (int j = m; j >= 1; j--) {
                if (str1[i - 1] == str2[j - 1]) {
                    // 字符匹配，从左上角（上一行的前一列）继承并加一
                    dp[j] = dp[j - 1] + 1;
                    if (dp[j] > maxLen) {
                        maxLen = dp[j];
                        endPos = i; // 记录当前 str1 中的终止位置
                    }
                } else {
                    // 字符不匹配，公共后缀长度归零
                    dp[j] = 0;
                }
            }
        }

        // 在 str1 中截取最长公共子串
        return str1.substr(endPos - maxLen, maxLen);
    }
};
