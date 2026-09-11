/*
# BM90 最小覆盖子串
- **难度**：较难
- **通过率**：26.96%
- **时间限制**：1秒
- **空间限制**：256M
- **核心知识点**：字符串、双指针、哈希

## 题目核心要求
给定两个仅包含大小写英文字母的字符串 `s` 和 `t`，在 `s` 中找出**最短的、包含 `t` 中所有字符的连续子串**。

## 约束与说明
1.  **数据范围**：$0 \le |S|,|T| \le 10000$
2.  **进阶要求**：实现空间复杂度 $O(n)$、时间复杂度 $O(n)$ 的解法
3.  **边界情况**：若 `s` 中不存在包含 `t` 所有字符的子串，返回空字符串 `""`
4.  **唯一性保证**：题目保证满足条件的最短子串唯一

## 示例
| 输入 | 输出 |
|------|------|
| "XDOYEZODEYXNZ","XYZ" | "YXNZ" |
| "abcAbA","AA" | "AbA" |
*/

#include <string>
using namespace std;

class Solution {
public:
    /**
     * 代码中的类名、方法名、参数名已经指定，请勿修改，直接返回方法规定的值即可
     *
     *
     * @param S string字符串
     * @param T string字符串
     * @return string字符串
     */
    string minWindow(string S, string T) {
        // 若 S 或 T 为空，或 S 长度小于 T，不可能包含所有字符
        if (S.empty() || T.empty() || S.length() < T.length()) {
            return "";
        }

        // 仅包含大小写英文字母，ASCII 128 足够覆盖
        const int ALPHABET = 128;
        int need[ALPHABET] = {0}; // 记录 T 中每个字符的需求量
        int have[ALPHABET] = {0}; // 记录当前窗口中每个字符的已有量
        int uniqueCnt = 0;        // T 中不同字符的种类数

        // 统计 T 中每个字符的出现次数
        for (char c : T) {
            if (need[c] == 0) {
                ++uniqueCnt; // 第一次出现该字符，种类数 +1
            }
            ++need[c];
        }

        int left = 0;                // 滑动窗口左边界
        int matched = 0;             // 已满足需求的字符种类数
        int minStart = 0;            // 最短子串的起始位置
        int minLen = S.length() + 1; // 最短子串的长度，初始化为不可能的大值

        // 滑动窗口右边界逐步扩展
        for (int right = 0; right < S.length(); ++right) {
            char c = S[right];
            ++have[c];

            // 当窗口中某字符的计数刚好达到需求量时，该字符种类匹配完成
            if (need[c] > 0 && have[c] == need[c]) {
                ++matched;
            }

            // 当所有字符种类都已满足时，尝试收缩左边界以寻找更短的合法窗口
            while (matched == uniqueCnt) {
                int curLen = right - left + 1;
                if (curLen < minLen) {
                    minLen = curLen;
                    minStart = left;
                }

                // 窗口左边界右移，移出左侧字符
                char leftChar = S[left];
                --have[leftChar];

                // 若移出后该字符不再满足需求，匹配种类数减 1
                if (need[leftChar] > 0 && have[leftChar] < need[leftChar]) {
                    --matched;
                }
                ++left;
            }
        }

        // 若 minLen 未被更新过，说明不存在满足条件的子串
        if (minLen > S.length()) {
            return "";
        }
        return S.substr(minStart, minLen);
    }
};
