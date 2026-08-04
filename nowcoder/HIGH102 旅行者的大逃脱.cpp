/*
# HIGH102 旅行者的大逃脱

## 题目描述
旅行者偷走了芙宁娜最爱的甜点。此时，芙宁娜正在由n行m列方格组成的枫丹国内四处搜捕他。方格以从上到下1,2,…,n行、从左到右1,2,…,m列编号。初始时刻为1，旅行者位于左上角格子(1,1)，他的目标是在大门关闭前到达右下角格子(n,m)从而逃离枫丹国。

旅行者的移动规则如下：
在每一个时刻，他只能沿向下或向右选择一个方向移动，并可以一次前进任意正整数步；移动完成后，时刻加1。

芙宁娜派出了q名检查官，第i名检查官将在时刻t_i占据格子(x_i,y_i)并一直驻守。无论旅行者在时刻τ（τ≥t_i）：
- 到达该格子；
- 经过该格子；
- 离开该格子，
他都会立即被捕获，从而导致逃脱失败。

此外，在时刻k之后大门将被永久关闭，若旅行者到达(n,m)时时刻已经大于k，则同样逃脱失败。

请你帮助旅行者计算：
1. 在所有合法方案中逃离所需的最短时间；
2. 在模998244353意义下，可以逃脱的总方案数量。

## 输入描述
本题包含多组测试数据。第一行输入一个整数T（1≤T≤5）代表数据组数，每组测试数据描述如下：
- 一行四个整数n,m,q,k（2≤n,m≤500；1≤q≤100；1≤k≤100）；
- 此后q行，第i行输入三个整数x_i,y_i,t_i（1≤x_i≤n；1≤y_i≤m；1≤t_i≤k）——第i名检查官的坐标及出现时刻。

此外，数据保证(1,1)和(n,m)两格不会有检查官出现，但是可能会出现很多检察官出现在同一个格子的情况。

## 输出描述
对于每组测试数据：
- 若旅行者无论如何都无法逃脱，输出一行-1；
- 否则输出两个整数，依次为**方案数量**（对998244353取模）与**最短时间**。

## 示例1
### 输入
```
2
2 3 2 5
1 3 1
2 2 3
2 3 2 5
1 3 1
2 2 2
```

### 输出
```
1 2
-1
```

### 说明
约定：我们用T来代表旅行者的位置，数字代表对应时刻会出现的检察官，F代表右下角的大门。

在第一个样例中，最短时间为2，且仅存在一条合法路径（先向下再向右再向右）。

在第二个样例中，旅行者必被捕获，故输出-1。

## 示例2
### 输入
```
1
8 8 11 8
7 4 2
3 1 2
1 8 1
2 1 1
5 4 1
5 8 3
8 5 4
7 1 1
3 6 1
7 2 1
1 7 2
```

### 输出
```
7763 3
```

## 题目限制
- 难度：较难
- 通过率：35.97%
- 时间限制：2秒
- 空间限制：256M

校招时部分企业笔试将禁止编程题跳出页面，为提前适应，练习时请使用在线自测，而非本地IDE。

*/

#include <iostream>
#include <vector>
using namespace std;

const int MOD = 998244353;
const int INF = 1e9;

void solve() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int T;
    cin >> T;

    while (T--) {
        int n, m, q, k;
        cin >> n >> m >> q >> k;

        vector<vector<int>> ban(n + 1, vector<int>(m + 1, INF));
        for (int i = 0; i < q; i++) {
            int x, y, t;
            cin >> x >> y >> t;
            if (t < ban[x][y]) {
                ban[x][y] = t;
            }
        }

        vector<vector<int>> dp_cur(n + 1, vector<int>(m + 1, 0));
        dp_cur[1][1] = 1;

        int total_ways = 0;
        int min_arrival = INF;

        vector<int> col_pref(m + 1, 0);
        vector<int> col_last(m + 1, 0);

        for (int t = 0; t < k; t++) {
            if (dp_cur[n][m] > 0) {
                total_ways = (total_ways + dp_cur[n][m]) % MOD;
                if (min_arrival == INF) {
                    min_arrival = t;
                }
            }

            vector<vector<int>> dp_next(n + 1, vector<int>(m + 1, 0));
            fill(col_pref.begin(), col_pref.end(), 0);
            fill(col_last.begin(), col_last.end(), 0);

            for (int r = 1; r <= n; r++) {
                const auto &ban_row = ban[r];
                const auto &cur_row = dp_cur[r];
                auto &nxt_row = dp_next[r];
                int row_pref = 0;
                int row_last = 0;

                for (int c = 1; c <= m; c++) {
                    int ban_cell = ban_row[c];
                    bool dest_safe = t + 2 < ban_cell;

                    if (dest_safe && row_last < c - 1) {
                        nxt_row[c] = row_pref;
                    }

                    if (ban_cell <= t + 1) {
                        row_last = c;
                        row_pref = 0;
                    } else {
                        row_pref = (row_pref + cur_row[c]) % MOD;
                    }

                    if (dest_safe && col_last[c] < r - 1) {
                        nxt_row[c] = (nxt_row[c] + col_pref[c]) % MOD;
                    }

                    if (ban_cell <= t + 1) {
                        col_last[c] = r;
                        col_pref[c] = 0;
                    } else {
                        col_pref[c] = (col_pref[c] + cur_row[c]) % MOD;
                    }
                }
            }

            dp_cur = std::move(dp_next);
        }

        if (dp_cur[n][m] > 0) {
            total_ways = (total_ways + dp_cur[n][m]) % MOD;
            if (min_arrival == INF) {
                min_arrival = k;
            }
        }

        if (total_ways == 0) {
            cout << "-1\n";
        } else {
            cout << total_ways << " " << min_arrival << "\n";
        }
    }
}

int main() {
    solve();
    return 0;
}
