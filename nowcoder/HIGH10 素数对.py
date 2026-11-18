r"""
**题目名称**：素数三元组

**描述**

给定一个正整数 \(N\)，我们称有序三元组 \((A,B,C)\) 为素数三元组，当且仅当满足下述两条：

- \(A, B, C\) 均为素数；
- \(A + B = C^2\)。

请你计算，不超过 \(N\) 的素数中，一共有多少个不同的素数三元组 \((A,B,C)\) 满足上式。

**输入描述**

在一行上输入一个整数 \(N \ (1 \leq N \leq 5 \times 10^5)\)。

**输出描述**

输出一个整数，代表满足条件的三元组数量。

**示例1**

输入：
```
8
```
输出：
```
3
```


**示例2**

输入：
```
5
```
输出：
```
1
```

"""

import math
import sys


def sieve(limit: int) -> list:
    """欧拉筛（线性筛），返回 0..limit 是否为素数的布尔数组。"""
    is_prime = [True] * (limit + 1)
    is_prime[0] = is_prime[1] = False
    primes = []
    for i in range(2, limit + 1):
        if is_prime[i]:
            primes.append(i)
        for p in primes:
            v = p * i
            if v > limit:
                break
            is_prime[v] = False
            if i % p == 0:
                break
    return is_prime


def solve():
    n = int(sys.stdin.buffer.read())
    if n < 2:
        sys.stdout.write("0\n")
        return
    is_prime = sieve(n)
    # 三元组 (2, 2, 2)：2 + 2 = 2^2
    ans = 1
    # C 为奇素数时 C^2 为奇数，A、B 一奇一偶，唯一偶素数为 2，
    # 故 {A, B} = {2, C^2 - 2}，需 C^2 - 2 为素数且不超过 N
    for c in range(3, math.isqrt(n + 2) + 1):
        if is_prime[c] and is_prime[c * c - 2]:
            ans += 2  # 有序对 (2, C^2-2) 与 (C^2-2, 2)
    sys.stdout.write(str(ans) + "\n")


if __name__ == "__main__":
    solve()
