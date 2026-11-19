"""
**题目名称**：最大学分

**描述**

在大学选课系统中，共有 N 门课程。第 i 门课程具有：

- 学分 s_i；
- 至多一门直接先修课 k_i（若 k_i = 0 代表无先修课）。

若课程 a 是课程 b 的先修课，只有在修完 a 之后才能学习 b。换言之，选修一门课程必须同时选修其所有祖先课程。

现在需要从这 N 门课程中选出恰好 M 门，使得选课集合满足先修课约束且获得的总学分最大。请计算该最大学分。

**输入描述**

第一行输入两个整数 N, M（1 ≤ N ≤ 300, 1 ≤ M ≤ 300）——课程总数与需选课程数。

接下来 N 行，第 i 行输入两个整数 k_i, s_i（0 ≤ k_i ≤ N, 1 ≤ s_i ≤ 20）：

- k_i 为第 i 门课程的直接先修课编号；
- s_i 为学分数；

当 k_i = 0 时表示该课程无先修课。

**输出描述**

输出一个整数，表示在遵守先修课规则的前提下选修 M 门课程能取得的最大学分。

**示例1**

输入：
```
7 4
2 2
0 1
0 4
2 1
7 1
7 6
2 2
```
输出：
```
13
```

**说明**

一种最优方案为：选课程 ，对应学分 ，且先修关系满足要求。（说明文字在页面中不完整，但示例输入输出已明确）
"""

import sys

sys.setrecursionlimit(10000)


def solve():
    data = sys.stdin.buffer.read().split()
    n, m = int(data[0]), int(data[1])

    # 每门课至多一门直接先修课，构成森林；引入虚拟根 0 变成一棵树
    children = [[] for _ in range(n + 1)]
    score = [0] * (n + 1)
    for i in range(1, n + 1):
        k, s = int(data[2 * i]), int(data[2 * i + 1])
        score[i] = s
        children[k].append(i)

    # dp[j]：以 u 为根的子树中恰好选 j 门课的最大学分，
    # 其中 j >= 1 时强制包含 u 本身，dp[0] = 0 表示一棵课也不选
    def dfs(u):
        dp = [-1] * (m + 1)
        dp[0] = 0
        dp[1] = score[u]
        for v in children[u]:
            sub = dfs(v)
            # 树上分组背包：枚举在子树 v 中选 k 门课并入当前方案
            ndp = dp[:]
            for j in range(1, m + 1):
                if dp[j] < 0:
                    continue
                for k in range(m - j + 1):
                    if sub[k] >= 0:
                        ndp[j + k] = max(ndp[j + k], dp[j] + sub[k])
            dp = ndp
        return dp

    # 虚拟根 0 不是课程，不占选课名额，直接合并其所有孩子的结果
    ans = [0] * (m + 1)
    for v in children[0]:
        sub = dfs(v)
        nxt = ans[:]
        for j in range(m + 1):
            if ans[j] < 0:
                continue
            for k in range(m - j + 1):
                if sub[k] >= 0:
                    nxt[j + k] = max(nxt[j + k], ans[j] + sub[k])
        ans = nxt

    sys.stdout.write(str(ans[m]) + "\n")


if __name__ == "__main__":
    solve()
