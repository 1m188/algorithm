/*
**题目名称**：太阳系DISCO

**描述**

在一个平行世界的太阳系中，所有行星恰好构成一个长度为 n 的环，按顺时针依次编号为 1,2,…,n。相邻两颗行星间距离相等，且保证 n 为偶数。

你位于编号为 a 的行星，目标是到达编号为 b 的行星。你可以执行以下三种操作，每次操作均消耗 1 个单位时间：

- 顺时针移动 x 颗行星；
- 逆时针移动 y 颗行星；
- 发动一次传送技能（最多可使用 k 次），将你顺时针移动 n/2 颗行星，即跳到正对面的那颗行星。

请你计算，从 a 行星移动到 b 行星的最少时间；若无论如何都无法到达，则输出 -1。

**输入描述**

在一行上输入 6 个整数 n, k, a, b, x, y，含义分别为：

- n (2 ≤ n ≤ 2×10⁵)——行星数量，且 n 为偶数；
- k (0 ≤ k ≤ 2×10⁵)——技能可使用的最大次数；
- a, b (1 ≤ a, b ≤ n)——起点与终点的编号；
- x, y (1 ≤ x, y ≤ n)——每次普通移动的距离。

**输出描述**

输出一个整数，表示最少所需时间；若无法到达，则输出 -1。

**示例1**

输入：
```
4 0 1 2 2 1
```
输出：
```
2
```

**示例2**

输入：
```
4 114514 1 3 1 1
```
输出：
```
1
```

**示例3**

输入：
```
4 114514 1 2 2 2
```
输出：
```
-1
```
*/

#include <iostream>
#include <queue>
#include <vector>
using namespace std;

int main() {
    ios_base::sync_with_stdio(false);
    cin.tie(NULL);

    int n, k, a, b, x, y;
    cin >> n >> k >> a >> b >> x >> y;
    --a;
    --b; // 转为 0-based

    // BFS：从 s 出发，仅用顺时针 +x 与逆时针 -y 两种移动的最短路
    auto bfs = [&](int s) {
        vector<int> dist(n, -1);
        queue<int> q;
        dist[s] = 0;
        q.push(s);
        while (!q.empty()) {
            int u = q.front();
            q.pop();
            int v = (u + x) % n;
            if (dist[v] == -1) {
                dist[v] = dist[u] + 1;
                q.push(v);
            }
            v = (u - y + n) % n;
            if (dist[v] == -1) {
                dist[v] = dist[u] + 1;
                q.push(v);
            }
        }
        return dist;
    };

    // 传送两次相互抵消，故最优方案至多使用 1 次传送：
    // 方案一：不用传送；方案二（k >= 1）：先传送一次到达正对面再走。
    int ans = -1;
    vector<int> d = bfs(a);
    if (d[b] != -1)
        ans = d[b];
    if (k >= 1) {
        d = bfs((a + n / 2) % n);
        if (d[b] != -1 && (ans == -1 || d[b] + 1 < ans))
            ans = d[b] + 1;
    }
    cout << ans << '\n';
    return 0;
}
