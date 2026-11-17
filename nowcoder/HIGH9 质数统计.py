"""
**题目名称**：质数统计

**描述**

给定 n 次询问，每次询问一个闭区间 [l, r]，请你输出该区间内质数（素数）的数量。

**输入描述**

第一行输入一个整数 n（1 ≤ n ≤ 10⁴）表示询问次数。

此后 n 行，第 i 行输入两个整数 l_i, r_i（1 ≤ l_i ≤ r_i ≤ 10⁶）表示第 i 次查询的区间。

**输出描述**

对于每一次查询，在一行上输出一个整数，表示区间 [l_i, r_i] 内质数的数量。

**示例1**

输入：
```
1
1 5
```
输出：
```
3
```

**示例2**

输入：
```
3
2 10
11 11
100 120
```
输出：
```
4
1
5
```

**说明**

区间 [1, 5] 内的质数为 2, 3, 5，数量为 3；区间 [11, 11] 仅包含质数 11，数量为 1；区间 [100, 120] 内的质数为 101, 103, 107, 109, 113，数量为 5。
"""

import sys


def sieve(limit: int) -> list:
    """欧拉筛（线性筛），返回 0..limit 是否为质数的布尔数组。"""
    is_prime = [True] * (limit + 1)
    is_prime[0] = is_prime[1] = False
    primes = []
    for i in range(2, limit + 1):
        if is_prime[i]:
            primes.append(i)
        # 每个合数只被其最小质因子筛掉一次，保证 O(limit)
        for p in primes:
            v = p * i
            if v > limit:
                break
            is_prime[v] = False
            if i % p == 0:
                break
    return is_prime


def solve():
    data = sys.stdin.buffer.read().split()
    q = int(data[0])
    queries = [(int(data[2 * i + 1]), int(data[2 * i + 2])) for i in range(q)]

    # 只需筛到所有询问右端点的最大值
    limit = max(r for _, r in queries)
    is_prime = sieve(limit)

    # 质数前缀和：pre[i] 为 [1, i] 内质数个数
    pre = [0] * (limit + 1)
    cnt = 0
    for i in range(2, limit + 1):
        if is_prime[i]:
            cnt += 1
        pre[i] = cnt

    out = [str(pre[r] - pre[l - 1]) for l, r in queries]
    sys.stdout.write("\n".join(out) + "\n")


if __name__ == "__main__":
    solve()
