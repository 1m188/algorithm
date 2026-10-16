/*
 * 试题C：基因配对
 *
 * 【题目描述】
 *   生物的基因由 4 种碱基构成，用 A、T、G、C 表示。碱基之间可以配对构成碱基对，
 *   配对时只能 A 和 T 配对，G 和 C 配对。
 *
 *   表示一个基因只需使用一侧的碱基序列即可。例如用 AGTC 表示一个基因片段时，
 *   可知其对应的另一侧基因片段是 TCAG。
 *
 *   现在给定一段较长的基因片段 L 和一段较短的基因片段 S，问 S 能否和 L 中的
 *   某一段正好配对。所谓配对，是指这段基因中的每个碱基和另一段中对应位置的
 *   碱基配对。因碱基具有方向性，因此在配对时不能倒序。
 *
 *   例如 L = ATCAAATCG，S = TTTAG，则 S 能和 L 中的一段正好配对，
 *   配对的段为 AAATC，它是从 L 的第 4 个位置开始的。
 *
 * 【输入格式】
 *   第一行一个字符串，表示 L。
 *   第二行一个字符串，表示 S。
 *   L 和 S 都只包含 A、T、G、C 四种字符，S 的长度不超过 L 的长度。
 *
 * 【输出格式】
 *   如果能配对，输出最早的配对的位置；如果不能配对，输出 0。
 *
 * 【数据范围】
 *   70% 的评测用例：L 和 S 的长度均不超过 1000；
 *   所有评测用例：L 和 S 的长度均不超过 10^6。
 *
 * 【样例】
 *   输入：                输出：
 *     ATCAAATCG             4
 *     TTTAG
 *
 * 【求解思路】
 *   1) 互补转换：把 S 逐位换成其互补碱基，得到 T（A<->T，G<->C）。
 *      例如 S = TTTAG 变为 T = AAATC。
 *      于是「S 与 L 的某段逐位互补」等价于「T 与 L 的该段完全相同」，
 *      问题转化为在 L 中查找 T 的最左出现位置。
 *
 *   2) 字符串匹配：长度上限 10^6，用 KMP 算法保证 O(|L| + |S|) 的线性复杂度。
 *      先用 T 求出前缀函数（next 数组），再在 L 上扫描；
 *      首次匹配成功时，匹配段结束于下标 i（0 起始），
 *      该段起始下标为 i - |T| + 1，换成 1 起始即 i - |T| + 2。
 *
 *   3) 特判：若 |S| > |L|（题面保证不会出现，仍做防御）或 S 为空，直接输出 0；
 *      扫描结束仍未匹配成功，输出 0。
 *
 *   复杂度：时间 O(|L| + |S|)，空间 O(|S|)（前缀函数数组）。
 */

#include <iostream>
#include <string>
#include <vector>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    string L, S;
    if (!(cin >> L)) return 0;
    if (!(cin >> S)) return 0;

    int n = (int)L.size();
    int m = (int)S.size();
    // 防御：S 为空或比 L 长时不可能配对
    if (m == 0 || m > n) {
        cout << 0 << '\n';
        return 0;
    }

    // 1) 求 S 的互补串 T：A<->T，G<->C
    string T(m, 'A');
    for (int i = 0; i < m; i++) {
        switch (S[i]) {
            case 'A': T[i] = 'T'; break;
            case 'T': T[i] = 'A'; break;
            case 'G': T[i] = 'C'; break;
            case 'C': T[i] = 'G'; break;
            default: T[i] = S[i]; break; // 题面保证只有四种碱基，此处仅作兜底
        }
    }

    // 2) KMP：先求 T 的前缀函数 next
    vector<int> nxt(m, 0);
    for (int i = 1; i < m; i++) {
        int j = nxt[i - 1];
        while (j > 0 && T[i] != T[j]) j = nxt[j - 1];
        if (T[i] == T[j]) j++;
        nxt[i] = j;
    }

    // 3) 在 L 中查找 T 的最左出现
    int j = 0;
    for (int i = 0; i < n; i++) {
        while (j > 0 && L[i] != T[j]) j = nxt[j - 1];
        if (L[i] == T[j]) j++;
        if (j == m) {
            // 匹配段为 L[i-m+1 .. i]（0 起始），转成 1 起始的起始位置
            cout << (i - m + 2) << '\n';
            return 0;
        }
    }

    // 未找到任何可配对的片段
    cout << 0 << '\n';
    return 0;
}
