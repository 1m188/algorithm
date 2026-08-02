"""
描述
一条单向单车道的道路上有
n
n 辆车，第
i
i 辆车位于
x
i
x
i
​
  ，速度大小为
v
i
v
i
​
  。

显然，如果车辆保持此速度行驶下去，在大多数情况下都会发生碰撞。

现在牛牛想知道，至少需要移除几辆车，才能让这些车不发生碰撞？
输入描述：
第一行一个整数
n
(
1
≤
n
≤
1
0
5
)
n(1≤n≤10
5
 ) ，表示车的数量。

接下来
n
n 行，每行两个整数
x
i
,
v
i
(
∣
x
i
∣
,
∣
v
i
∣
≤
1
0
9
)
x
i
​
 ,v
i
​
 (∣x
i
​
 ∣,∣v
i
​
 ∣≤10
9
 ) ，表示车的位置和速度的大小。

数据保证
x
i
x
i
​
  互不相同。
输出描述：
输出一行一个整数，表示需要移除车的数量。
示例1
输入：
3
-1 -1
0 0
1 1
复制
输出：
0
复制
示例2
输入：
3
-1 1
0 0
1 -1
复制
输出：
2
"""

import bisect
import sys


def solve(input_data: str) -> int:
    lines = input_data.strip().split("\n")
    n = int(lines[0])
    cars = []
    for i in range(1, n + 1):
        x, v = map(int, lines[i].split())
        cars.append((x, v))

    cars.sort()

    speeds = [car[1] for car in cars]

    tails = []
    for v in speeds:
        idx = bisect.bisect_right(tails, v)
        if idx == len(tails):
            tails.append(v)
        else:
            tails[idx] = v

    return n - len(tails)


def main():
    data = sys.stdin.read()
    print(solve(data))


if __name__ == "__main__":
    main()
