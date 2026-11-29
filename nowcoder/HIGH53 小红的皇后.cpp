/*
**题目名称**：小红的皇后

**描述**

给定一个 \(n \times m\) 的棋盘，部分格子为障碍物（`*`），其余为空格（`.`）。小红控制一枚皇后，初始位于左上角 \((1,1)\)，目标是移动到右下角 \((n,m)\)。皇后一次移动可以选择下列三种方式之一，并沿选定方向前进任意正整数步：

- 向右：\((x,y) \rightarrow (x,y+k)\)
- 向下：\((x,y) \rightarrow (x+k,y)\)
- 向右下：\((x,y) \rightarrow (x+k,y+k)\)

其中 \(k \ge 1\)，并且移动路径上不得出现障碍物。

求皇后从左上角移动到右下角需要的最少步数；若无法到达，输出 \(-1\)。

**输入描述**

第一行输入两个整数 \(n, m \ (1 \le n, m \le 2000)\)。

接下来 \(n\) 行，每行一个长度为 \(m\) 的字符串，字符集为 `'.'` 与 `'*'`，描述棋盘；保证左上角与右下角均为 `'.'`。

**输出描述**

若无法到达，输出 `-1`；否则输出最少步数。

**示例1**

输入：
```
3 3
...
.**
.*.
```
输出：
```
-1
```

**示例2**

输入：
```
3 4
....
**.*
....
```
输出：
```
2
```
*/

#include <iostream>
#include <queue>
#include <string>
#include <vector>
using namespace std;

int main() {
    ios_base::sync_with_stdio(false);
    cin.tie(NULL);

    int n, m;
    cin >> n >> m;
    vector<string> g(n);
    for (auto &row : g)
        cin >> row;

    // vis：BFS 已访问标记；dv：格子沿三个方向是否已被扫描过（去重关键）
    vector<char> vis((size_t)n * m, 0);
    vector<char> dv((size_t)n * m * 3, 0);
    const int dx[3] = {0, 1, 1};
    const int dy[3] = {1, 0, 1};

    queue<int> q;
    q.push(0);
    vis[0] = 1;
    int step = 0;
    while (!q.empty()) {
        int sz = (int)q.size();
        while (sz--) {
            int cur = q.front();
            q.pop();
            if (cur == n * m - 1) {
                cout << step << '\n';
                return 0;
            }
            int x = cur / m, y = cur % m;
            for (int d = 0; d < 3; d++) {
                // 该方向已扫描过则跳过：更远处必已被覆盖
                if (dv[cur * 3 + d])
                    continue;
                dv[cur * 3 + d] = 1;
                int nx = x + dx[d], ny = y + dy[d];
                while (nx < n && ny < m && g[nx][ny] == '.') {
                    int nid = nx * m + ny;
                    if (dv[nid * 3 + d]) {
                        break; // 后续格子已被更早的扩展覆盖
                    }
                    dv[nid * 3 + d] = 1;
                    if (!vis[nid]) {
                        vis[nid] = 1;
                        q.push(nid);
                    }
                    nx += dx[d];
                    ny += dy[d];
                }
            }
        }
        step++;
    }
    cout << -1 << '\n';
    return 0;
}
