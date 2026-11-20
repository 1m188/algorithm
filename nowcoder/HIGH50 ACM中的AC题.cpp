/*
**题目名称**：ACM中的AC题

**描述**

众所周知，出题人没玩过《双人成行》，于是给出了如下经典二人协作版迷宫问题。孤岛被划分为 \(n \times m\) 个方格，按行从上到下、列从左到右编号为 \((1,1)\) 至 \((n,m)\)。地图上的地形分为三种：

- 平地（`.`）——可以自由经过；
- 陷阱（`#`）——踩上去立即死亡；
- 传送门（`@`）——一旦进入便会立刻离开孤岛。

你与来自平行时空的另一个"你"最初同时位于坐标 \((x,y)\) 的同一块平地。两人每次必须同时行动，且朝相反方向各移动一步，即：

- 如果你选择向上，则另一个你必须向下；
- 如果你选择向左，则另一个你必须向右，依此类推。

在任何时刻，若有人走出边界或踏入陷阱，游戏立即失败；若有人到达传送门，则他会立刻离开并不再返回，之后剩下的那个人可以单独自由移动（不再受"相反方向"限制）。

请判断是否存在一条合法的移动序列，使得两个人都能成功离开孤岛；若存在，请输出最短所需步数，否则输出 \(-1\)。

**输入描述**

输入包含 \(n+1\) 行：

- 第一行输入四个整数 \(n, m, x, y \ (1 \leq n, m \leq 2 \times 10^3; \ 1 \leq x \leq n; \ 1 \leq y \leq m)\)；
- 接下来 \(n\) 行，第 \(i\) 行输入一个长度为 \(m\) 的字符串，仅由 `.`、`#`、`@` 组成，描述第 \(i\) 行的地形。保证起点 \((x,y)\) 处为平地。

**输出描述**

若存在可行方案，输出最短移动步数；否则输出 \(-1\)。

**示例1**

输入：
```
3 3 2 2
@.@
#..
@.@
```
输出：
```
2
```

说明：你可以先往上后往左到达 \((1,1)\) 传送门，另外一个时空的你会先下后右到达 \((3,3)\) 传送门。

**示例2**

输入：
```
1 3 1 2
..@
```
输出：
```
3
```

**示例3**

输入：
```
3 1 2 1
#
.
@
```
输出：
```
-1
```

说明：显然，谁都不想走到陷阱那……
*/

/* 算法思路（两次 BFS）
1. 多源 BFS：从所有传送门出发，计算每个格子到最近传送门的单人最短距离
   dist[i][j]（陷阱与不可达格为 -1），用于计算"剩下一人单独移动"的代价。
2. 同步 BFS：两人每次朝相反方向移动，故两人坐标之和恒等于起点坐标之和
   （中心对称），第二人位置由主角位置唯一确定：
   (x2, y2) = (2*sx - x1, 2*sy - y1)，因此双人状态只需记录主角位置。
   主角移动到传送门（或第二人移动到传送门）时，得到候选答案
   同步步数 + 1 + dist[另一人的位置]，全程取最小值。
3. 正确性要点：答案包含剩余单人距离，不能按"首次找到即最优"提前终止；
   同步 BFS 队列按距离递增，当取出状态的 step + 1 >= 当前最优 ans 时，
   后续所有状态的候选答案都不小于 step + 1，可整体终止。

时间复杂度：O(nm)，空间复杂度：O(nm)
*/

#include <cstdio>
#include <cstring>
#include <queue>
using namespace std;

const int MAXN = 2005;

int n, m, sx, sy;
char grid[MAXN][MAXN];
int dist[MAXN][MAXN];      // 到最近传送门的单人最短距离，-1 表示不可达
int sync_dist[MAXN][MAXN]; // 同步 BFS 中主角位置的最短步数，-1 表示未访问
const int dx[4] = {-1, 1, 0, 0};
const int dy[4] = {0, 0, -1, 1};

int main() {
    if (scanf("%d %d %d %d", &n, &m, &sx, &sy) != 4) return 0;
    --sx;
    --sy;
    for (int i = 0; i < n; i++) {
        if (scanf("%s", grid[i]) != 1) return 0;
    }

    // 多源 BFS：计算每个格子到最近传送门的单人最短距离
    queue<pair<int, int>> q;
    memset(dist, -1, sizeof(dist));
    for (int i = 0; i < n; i++) {
        for (int j = 0; j < m; j++) {
            if (grid[i][j] == '@') {
                dist[i][j] = 0;
                q.push({i, j});
            }
        }
    }
    while (!q.empty()) {
        auto [x, y] = q.front();
        q.pop();
        for (int k = 0; k < 4; k++) {
            int nx = x + dx[k], ny = y + dy[k];
            if (nx < 0 || nx >= n || ny < 0 || ny >= m) continue;
            if (grid[nx][ny] == '#' || dist[nx][ny] != -1) continue;
            dist[nx][ny] = dist[x][y] + 1;
            q.push({nx, ny});
        }
    }

    // 起点处两人均无法到达传送门，直接判定无解
    if (dist[sx][sy] == -1) {
        puts("-1");
        return 0;
    }

    // 同步 BFS：两人坐标和恒定（中心对称），状态只记录主角位置
    queue<pair<int, int>> q2;
    memset(sync_dist, -1, sizeof(sync_dist));
    sync_dist[sx][sy] = 0;
    q2.push({sx, sy});
    int ans = -1;
    while (!q2.empty()) {
        auto [x1, y1] = q2.front();
        q2.pop();
        int x2 = 2 * sx - x1, y2 = 2 * sy - y1;
        int step = sync_dist[x1][y1];
        // 上界剪枝：后续状态步数不小于 step，候选答案不小于 step+1，
        // 已不可能优于 ans（答案含剩余单人距离，故不能首次找到即终止）
        if (ans >= 0 && step + 1 >= ans) break;
        for (int k = 0; k < 4; k++) {
            int nx1 = x1 + dx[k], ny1 = y1 + dy[k];
            int nx2 = x2 - dx[k], ny2 = y2 - dy[k];
            if (nx1 < 0 || nx1 >= n || ny1 < 0 || ny1 >= m) continue;
            if (nx2 < 0 || nx2 >= n || ny2 < 0 || ny2 >= m) continue;
            if (grid[nx1][ny1] == '#' || grid[nx2][ny2] == '#') continue;
            if (grid[nx1][ny1] == '@') { // 主角进传送门，第二人单独自由移动
                if (dist[nx2][ny2] != -1) {
                    int v = step + 1 + dist[nx2][ny2];
                    if (ans == -1 || v < ans) ans = v;
                }
                continue;
            }
            if (grid[nx2][ny2] == '@') { // 第二人进传送门，主角单独自由移动
                if (dist[nx1][ny1] != -1) {
                    int v = step + 1 + dist[nx1][ny1];
                    if (ans == -1 || v < ans) ans = v;
                }
                continue;
            }
            if (sync_dist[nx1][ny1] == -1) {
                sync_dist[nx1][ny1] = step + 1;
                q2.push({nx1, ny1});
            }
        }
    }

    printf("%d\n", ans);
    return 0;
}
