"""
# HIGH94 食物链计数
较难  通过率：35.86%  时间限制：1秒    空间限制：256M

给定一张包含n个生物、m条捕食关系的食物网，可形式化为一张有向无环图（DAG）。每条有向边由一对整数u,v表示：生物v捕食生物u（有向边u→v）。

在生物学意义上，一条食物链被定义为：
- 起点是生产者——不会捕食其它生物（即出度为0）；
- 终点是顶级消费者——不会被其它生物捕食（即入度为0）；
- 从生产者到顶级消费者，需要沿捕食方向（即有向边方向）依次连接。

请计算图中这样的食物链共有多少条。题目保证答案不超过10^9。

## 输入描述
第一行输入两个整数n,m (1≤n≤10^5, 0≤m≤10^5)——生物数量与捕食关系数量。
接下来m行，每行输入两个整数u,v (1≤u,v≤n)，表示生物v捕食生物u（有向边u→v）。

## 输出描述
输出一个整数，表示满足定义的食物链数量。

## 示例1
输入：
10 16
1 2
1 4
1 10
2 3
2 5
4 3
4 5
4 8
6 5
7 6
7 9
8 5
9 8
10 6
10 7
10 9

输出：
9

说明：
所有出度为0的顶点为生产者{3,5,8}，所有入度为0的顶点为顶级消费者{1}。沿有向边统计可得共9条满足要求的路径。
"""

import sys
from collections import deque


def solve() -> None:
    data = sys.stdin.read().strip().split()
    if not data:
        return
    it = iter(data)
    n = int(next(it))
    m = int(next(it))

    adj = [[] for _ in range(n + 1)]
    indeg = [0] * (n + 1)
    outdeg = [0] * (n + 1)

    for _ in range(m):
        u = int(next(it))
        v = int(next(it))
        adj[u].append(v)
        outdeg[u] += 1
        indeg[v] += 1

    # 拓扑排序 + DP
    q = deque()
    dp = [0] * (n + 1)

    # 入度为 0 的节点作为起点
    for i in range(1, n + 1):
        if indeg[i] == 0:
            dp[i] = 1
            q.append(i)

    # 复制一份入度用于拓扑排序（原 indeg 后续还需要判断孤立点）
    indeg_tmp = indeg[:]

    while q:
        u = q.popleft()
        for v in adj[u]:
            dp[v] += dp[u]
            indeg_tmp[v] -= 1
            if indeg_tmp[v] == 0:
                q.append(v)

    ans = 0
    for i in range(1, n + 1):
        if outdeg[i] == 0:
            # 排除孤立节点（既无入边也无出边），因为它们不能形成“沿边连接”的食物链
            if not (indeg[i] == 0 and outdeg[i] == 0):
                ans += dp[i]

    print(ans)


if __name__ == "__main__":
    solve()
