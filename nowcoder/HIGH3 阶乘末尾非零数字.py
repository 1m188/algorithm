r"""
**题目名称**：阶乘末尾非零数字

**描述**

给定一个正整数 \(n\)，记其阶乘为：\(n! = 1 \times 2 \times 3 \times \dots \times n\)。请你输出 \(n!\) 的十进制表示中，从右往左数第一个非零数字的数值。

**输入描述**

在一行上输入一个整数 \(n \ (1 \leq n \leq 10^7)\)。

**输出描述**

输出一个整数，代表 \(n!\) 末尾第一个非零数字。

**示例1**

输入：
```
6
```
输出：
```
2
```

**示例2**

输入：
```
10
```
输出：
```
8
```
"""

import sys


def q_block(x: int) -> int:
    """x 以内奇数且非 5 的倍数的数之积对 10 取模。

    这些数对 10 取模只可能是 1、3、7、9，每 10 个整数为一个周期，
    周期内贡献 1*3*7*9 = 189 ≡ 9 (mod 10)，故只需处理末尾不足一个
    周期的余数部分。
    """
    res = 9 if (x // 10) & 1 else 1
    for i in range((x // 10) * 10 + 1, x + 1):
        if i & 1 and i % 5:
            res = res * i % 10
    return res


def odd_prod(x: int) -> int:
    """x 以内所有奇数剥离全部因子 5 后的乘积对 10 取模。

    奇数 i 若为 5 的倍数，则 i = 5j 且 j 为奇数，剥离后与 j 相同，
    故递归到 x // 5 即可。
    """
    res = 1
    while x:
        res = res * q_block(x) % 10
        x //= 5
    return res


def strip_prod(n: int) -> int:
    """1..n 中每个数剥离全部因子 2、5 后的乘积对 10 取模。

    偶数 i = 2j 剥离全部因子 2、5 后与 j 相同，因此只需乘上所有
    奇数的贡献，再递归到 n // 2 处理剩余的偶数。
    """
    res = 1
    while n:
        res = res * odd_prod(n) % 10
        n //= 2
    return res


def last_nonzero_digit(n: int) -> int:
    """返回 n! 十进制表示末尾第一个非零数字。"""
    # n! 中因子 2 的个数 v2(n!) = n - popcount(n)（Legendre 公式）
    cnt2 = n - bin(n).count("1")
    # n! 中因子 5 的个数 v5(n!) = n//5 + n//25 + ...
    cnt5 = 0
    m = n
    while m:
        m //= 5
        cnt5 += m
    # n! = 2^cnt2 * 5^cnt5 * (剥离全部 2、5 因子后的积)
    # 末尾第一个非零数字 = 2^(cnt2-cnt5) * strip_prod(n) mod 10
    return pow(2, cnt2 - cnt5, 10) * strip_prod(n) % 10


def solve():
    n = int(sys.stdin.buffer.read())
    sys.stdout.write(str(last_nonzero_digit(n)) + "\n")


if __name__ == "__main__":
    solve()
