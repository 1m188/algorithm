/*
# BM77 最长的括号子串
- **难度**：较难
- **通过率**：25.27%
- **时间限制**：1秒
- **空间限制**：256M
- **核心知识点**：字符串、栈、动态规划

## 题目核心要求
给定一个仅由字符 `'('` 和 `')'` 组成的字符串，计算其中长度最长的、格式正确的有效括号子串的长度。

## 数据范围与复杂度要求
- **数据范围**：字符串长度 $0 \le n \le 5\times10^5$
- **要求**：时间复杂度 $O(n)$，空间复杂度 $O(n)$

## 示例
| 输入 | 输出 | 说明 |
|------|------|------|
| "(()" | 2 | 最长有效括号子串为 "()"，长度为2 |
| "(())" | 4 | 整体为合法匹配的括号，长度为4 |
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
     * @param s string字符串
     * @return int整型
     */
    int longestValidParentheses(string s) {
        int n = (int)s.size();
        if (n < 2) return 0;

        int ans = 0;

        // 栈中存放索引，栈底始终保持最后一个未被匹配的右括号位置
        // 初始压入 -1 作为虚拟起点
        vector<int> stk;
        stk.push_back(-1);

        for (int i = 0; i < n; i++) {
            if (s[i] == '(') {
                // 左括号直接入栈，等待后续匹配
                stk.push_back(i);
            } else {
                // 右括号：弹出栈顶（与之匹配的左括号或上一个无效位置）
                stk.pop_back();
                if (stk.empty()) {
                    // 栈为空说明当前右括号无法匹配，将其位置作为新的起点
                    stk.push_back(i);
                } else {
                    // 栈非空，当前有效括号长度为 i - 栈顶索引
                    ans = max(ans, i - stk.back());
                }
            }
        }

        return ans;
    }
};
