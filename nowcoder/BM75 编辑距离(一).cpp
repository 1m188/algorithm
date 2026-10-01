/*
# BM75 编辑距离(一)
- **难度**：较难
- **通过率**：43.85%
- **时间限制**：1秒
- **空间限制**：256M
- **核心知识点**：字符串、动态规划

## 题目核心要求
给定两个仅由小写英文字母组成的字符串 `str1` 和 `str2`，计算将 `str1` 转换为 `str2` 所需的最少操作次数。

## 允许的操作
1.  插入一个字符
2.  删除一个字符
3.  修改一个字符

## 数据范围
字符串长度满足 $1 \le n \le 1000$

## 示例
| 输入 | 输出 | 说明 |
|------|------|------|
| "nowcoder","new" | 6 | 将'o'替换为'e'（1次修改），删除"coder"（5次删除），总计6次操作 |
| "intention","execution" | 5 | 两字符串后缀"tion"完全一致，仅需修改前缀的5个字符 |
| "now","nowcoder" | 5 | 插入"coder"共5个字符，总计5次操作 |
*/

#include <string>
#include <vector>
using namespace std;

class Solution {
public:
    /**
     * 代码中的类名、方法名、参数名已经指定，请勿修改，直接返回方法规定的值即可
     *
     *
     * @param str1 string字符串
     * @param str2 string字符串
     * @return int整型
     */
    int editDistance(string str1, string str2) {
        int n = (int)str1.size(), m = (int)str2.size();

        // dp[i][j] 表示将 str1 的前 i 个字符转换为 str2 的前 j 个字符所需的最少操作数
        vector<vector<int>> dp(n + 1, vector<int>(m + 1, 0));

        // 边界：将 str1 的前 i 个字符转换为空串需要 i 次删除
        for (int i = 0; i <= n; i++)
            dp[i][0] = i;
        // 边界：将空串转换为 str2 的前 j 个字符需要 j 次插入
        for (int j = 0; j <= m; j++)
            dp[0][j] = j;

        for (int i = 1; i <= n; i++) {
            for (int j = 1; j <= m; j++) {
                if (str1[i - 1] == str2[j - 1]) {
                    // 末尾字符相同，无需操作，继承左上角的值
                    dp[i][j] = dp[i - 1][j - 1];
                } else {
                    // 三种操作取最小：删除、插入、替换
                    dp[i][j] = 1 + min(min(dp[i - 1][j],  // 删除 str1[i-1]
                                           dp[i][j - 1]), // 插入 str2[j-1]
                                       dp[i - 1][j - 1]); // 替换 str1[i-1] 为 str2[j-1]
                }
            }
        }

        return dp[n][m];
    }
};
