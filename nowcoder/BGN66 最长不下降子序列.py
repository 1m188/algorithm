"""
描述
给定一个由
n
n 个正整数组成的数组
{
a
1
,
a
2
,
…
,
a
n
}
{a
1
​
 ,a
2
​
 ,…,a
n
​
 }。请你计算该数组的最长不下降子序列（Longest Non-decreasing Subsequence，简称 LNDS）长度。
对于一条子序列，要求保留原数组中的相对顺序，并满足子序列中的元素依次不小于前一个元素，即
b
1
≦
b
2
≦
⋯
≦
b
k
b
1
​
 ≦b
2
​
 ≦⋯≦b
k
​
 。

【名词解释】
∙

∙子序列：子序列为从原数组中删除任意个（可以为零、可以为全部）元素得到的新数组。
∙

∙单调不降：单调不降是指对于数组
b
b 中从左向右数的第
i
i 个元素
b
i
b
i
​
 ，如果
b
i
+
1
b
i+1
​
  存在，那么
b
i
≦
b
i
+
1
b
i
​
 ≦b
i+1
​
 。
输入描述：
第一行输入一个整数
n
(
1
≦
n
≦
5
×
1
0
3
)
n(1≦n≦5×10
3
 )，代表数组的元素数量。
第二行输入
n
n 个整数
a
1
,
a
2
,
…
,
a
n
(
1
≦
a
i
≦
1
0
6
)
a
1
​
 ,a
2
​
 ,…,a
n
​
 (1≦a
i
​
 ≦10
6
 )，代表数组元素。
输出描述：
在一行上输出一个整数，表示最长不下降子序列的长度。
示例1
输入：
6
1 2 4 2 3 4
复制
输出：
5
复制
说明：
在这个样例中，可以选择子序列
{
1
,
2
,
2
,
3
,
4
}
{1,2,2,3,4}，满足单调不降，长度为
5
5。
示例2
输入：
5
5 4 3 2 1
复制
输出：
1
复制
说明：
在这个样例中，任意两个数都不满足单调不降关系，因此最长不下降子序列只能为任意单个元素，长度为
1
1。
"""

import bisect
import sys


def solve(input_data: str) -> int:
    lines = input_data.strip().split("\n")
    n = int(lines[0])
    a = list(map(int, lines[1].split()))

    tails = []
    for v in a:
        idx = bisect.bisect_right(tails, v)
        if idx == len(tails):
            tails.append(v)
        else:
            tails[idx] = v

    return len(tails)


def main():
    data = sys.stdin.read()
    print(solve(data))


if __name__ == "__main__":
    main()
