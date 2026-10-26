/*
描述
亮亮深吸一口气，打开了地图，地图上写着(X:12,Y:?)，这可让亮亮犯了愁，这个问号代表了什么意思呢？ 亮亮绞尽脑汁也想不出什么思路，忽然他在地图背面发现了一串数字，数字下面写着一段话"这只是一个1~n的混乱排列，不用在意第i个值"，亮亮眼前一亮，"这个混乱排列中第i个一定是Y的值！"于是，亮亮开始恢复这个混乱排列。
输入描述：
每组数据第一行一个整数n(0<n≤25)，第二行即现在纸上的数字串
输出描述：
一行n个空格隔开的整数，为小明写下的排列。
示例1
输入：
4
2413
复制
输出：
2 4 1 3

## 解题思路
将数字串分割为 n 个 1~n 的不重复整数，每个数取 1 位或 2 位。
使用 DFS 回溯：在当前位置尝试取 1 位或 2 位，检查数值是否在 [1,n] 且未被使用，
递归直到全部位置处理完毕。n≤25 时搜索空间可控。
*/

#include <iostream>
#include <string>
#include <vector>

using namespace std;

bool dfs(const string &s, int pos, int n, vector<bool> &used, vector<int> &result) {
    if (pos == (int)s.size()) {
        // 检查是否用完了 1..n 的所有数字
        for (int i = 1; i <= n; ++i)
            if (!used[i]) return false;
        return true;
    }
    if (s[pos] == '0') return false;

    // 尝试取 1 位
    int num1 = s[pos] - '0';
    if (num1 >= 1 && num1 <= n && !used[num1]) {
        used[num1] = true;
        result.push_back(num1);
        if (dfs(s, pos + 1, n, used, result)) return true;
        result.pop_back();
        used[num1] = false;
    }

    // 尝试取 2 位
    if (pos + 1 < (int)s.size()) {
        int num2 = (s[pos] - '0') * 10 + (s[pos + 1] - '0');
        if (num2 >= 1 && num2 <= n && !used[num2]) {
            used[num2] = true;
            result.push_back(num2);
            if (dfs(s, pos + 2, n, used, result)) return true;
            result.pop_back();
            used[num2] = false;
        }
    }

    return false;
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n;
    while (cin >> n) {
        string s;
        cin >> s;

        vector<bool> used(n + 1, false);
        vector<int> result;

        dfs(s, 0, n, used, result);

        for (int i = 0; i < n; ++i) {
            if (i > 0) cout << " ";
            cout << result[i];
        }
        cout << "\n";
    }
    return 0;
}
