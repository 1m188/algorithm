/*
# REAL411 马戏团（最高罗汉塔）
- **核心知识点**：排序 + 最长非递减子序列

## 解题思路（基于 AC 代码）
关键发现：排序时体重升序、同体重身高降序；LIS 使用非严格递增（>=）。
- 身高降序排列同体重者：确保同一体重的多人不会被错误计入（较矮的在后面，非严格 LIS 不会向前追溯）
- 非严格 LIS：允许不同体重的人身高相等时叠加

1. 按体重升序，同体重按身高降序排列
2. 在身高序列上求最长非递减子序列（upper_bound）
3. 支持多组测试用例
O(N log N)
*/

#include <algorithm>
#include <iostream>
#include <vector>

using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n;
    while (cin >> n) {
        vector<pair<int, int>> members(n);
        for (int i = 0; i < n; ++i) {
            int id, w, h;
            cin >> id >> w >> h;
            members[i] = {w, h};
        }

        // 体重升序，同体重身高降序
        sort(members.begin(), members.end(),
             [](const auto &a, const auto &b) {
                 if (a.first != b.first) return a.first < b.first;
                 return a.second > b.second;
             });

        // 非严格递增 LIS（允许相等身高）
        vector<int> tails;
        for (const auto &[w, h] : members) {
            auto it = upper_bound(tails.begin(), tails.end(), h);
            if (it == tails.end())
                tails.push_back(h);
            else
                *it = h;
        }

        cout << tails.size() << "\n";
    }
    return 0;
}
