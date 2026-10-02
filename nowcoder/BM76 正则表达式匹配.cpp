/*
# BM76 正则表达式匹配
- 核心知识点：字符串、递归、动态规划
- 时间限制：1秒
- 空间限制：256M

## 题目核心要求
实现一个函数，判断包含 `.` 和 `*` 两种特殊字符的正则模式，能否完整匹配整个输入字符串。匹配要求字符串的所有字符对应整个模式，而非部分匹配。

## 匹配规则
1.  模式中的字符 `.` 表示匹配任意一个字符
2.  模式中的字符 `*` 表示它前面的字符可以出现任意次（包含 0 次）

## 数据范围
1.  字符串 `str` 仅包含 a-z 的小写字母
2.  模式 `pattern` 仅包含 a-z 小写字母、`.` 和 `*`，不存在连续的 `*`
3.  $0 \le str.length \le 26$
4.  $0 \le pattern.length \le 26$

## 示例
| 输入 | 输出 | 说明 |
|------|------|------|
| "aaa","a*a" | true | `*`可使中间的a出现1次，整体匹配 |
| "aad","c*a*d" | true | c出现0次，a出现1次，d出现1次，可匹配 |
| "a",".*" | true | `.*`可匹配零个或多个任意字符 |
| "aaab","a*a*a*c" | false | 模式末尾为c，字符串末尾为b，无法匹配 |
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
     * @param str string字符串
     * @param pattern string字符串
     * @return bool布尔型
     */
    bool match(string str, string pattern) {
        int n = (int)str.size(), m = (int)pattern.size();

        // dp[i][j] 表示 str 的前 i 个字符与 pattern 的前 j 个字符是否匹配
        vector<vector<bool>> dp(n + 1, vector<bool>(m + 1, false));
        dp[0][0] = true; // 空串匹配空模式

        // 初始化：处理 pattern 以 * 开头时（实际是 a*、a*b* 等）匹配空串的情况
        // * 使其前一个字符出现 0 次，相当于消去前两个模式字符
        for (int j = 2; j <= m; j++) {
            if (pattern[j - 1] == '*') {
                dp[0][j] = dp[0][j - 2];
            }
        }

        for (int i = 1; i <= n; i++) {
            for (int j = 1; j <= m; j++) {
                if (pattern[j - 1] == '*') {
                    // * 匹配零次：跳过 pattern[j-2] 和 pattern[j-1]
                    dp[i][j] = dp[i][j - 2];
                    // * 匹配一次或多次：pattern[j-2] 必须与 str[i-1] 匹配
                    if (pattern[j - 2] == str[i - 1] || pattern[j - 2] == '.') {
                        dp[i][j] = dp[i][j] || dp[i - 1][j];
                    }
                } else {
                    // 普通字符或 '.'：需要当前字符匹配
                    if (pattern[j - 1] == str[i - 1] || pattern[j - 1] == '.') {
                        dp[i][j] = dp[i - 1][j - 1];
                    }
                }
            }
        }

        return dp[n][m];
    }
};
