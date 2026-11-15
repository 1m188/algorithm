"""
**题目名称**：数字的情绪

**描述**

给定一个正整数 n，设其十进制表示中出现过的数字集合为 {d₁, d₂, …, dₖ}（当且仅当 n=0 时 k=0）。我们按照下面的规则将 n 划分为三种情绪：

- 若存在某些 dᵢ, dⱼ 使得 dᵢ | n 且 dⱼ ∤ n，则称 n 为**开心数**，记作 **H**；
- 若对所有 dᵢ 均有 dᵢ ∤ n，则称 n 为**沮丧数**，记作 **S**；
- 若对所有 dᵢ 均有 dᵢ | n，则称 n 为**极棒数**，记作 **G**。

特别地，我们认为对任意的正整数 n，均有 0 | n。

**输入描述**

第一行输入一个整数 T（1 ≤ T ≤ 100）表示测试数据组数，每组测试数据描述如下：

- 接下来一行输入一个整数 n（1 ≤ n ≤ 10¹²）表示待判断的数字。

**输出描述**

对于每一组测试数据，在一行上输出对应的情绪类型 **H**、**S** 或 **G**。

**示例1**

输入：
```
3
72
73
12
```

输出：
```
H
S
G
```

**说明**

- 对于 72，其数字集合为 {7, 2}；7 不能整除 72，2 能整除 72，因此输出 H。
- 对于 73，其数字集合为 {7, 3}；7 和 3 都不能整除 73，因此输出 S。
- 对于 12，其数字集合为 {1, 2}；1 和 2 都能整除 12，因此输出 G。
"""

import sys


def solve():
    data = sys.stdin.buffer.read().split()
    t = int(data[0])
    out = []
    for k in range(1, t + 1):
        n = int(data[k])
        # 十进制表示中出现的数字集合（data[k] 为字节串，字符减去 0 的 ASCII 码即数字）
        digits = {b - 48 for b in data[k]}
        # 统计能整除 n 的数字个数：数字 0 按题意恒整除 n
        div_cnt = sum(1 for d in digits if d == 0 or n % d == 0)
        if div_cnt == 0:
            out.append("S")
        elif div_cnt == len(digits):
            out.append("G")
        else:
            out.append("H")
    sys.stdout.write("\n".join(out) + "\n")


if __name__ == "__main__":
    solve()
