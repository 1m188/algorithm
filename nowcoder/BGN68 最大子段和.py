"""
描述
给定一个长度为
n
n 的整数数组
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
 }。请你从中选取一个非空子数组，使得其元素之和最大。求出该最大和。

【名词解释】
∙

∙ 子数组：从原数组中连续选取一段元素（可以全部选取，也可以只选取一个元素）得到的新数组。
输入描述：
输入共两行。
第一行输入一个整数
n
(
1
≦
n
≦
2
×
1
0
5
)
n(1≦n≦2×10
5
 )，代表数组的长度。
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
−
1
0
5
≦
a
i
≦
1
0
5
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
 (−10
5
 ≦a
i
​
 ≦10
5
 )，代表数组元素。
输出描述：
在一行上输出一个整数，代表所能得到的最大子数组元素和。
示例1
输入：
4
2 2 -3 2
复制
输出：
4
复制
说明：
在该样例中，可选取的最优子数组为
{
2
,
2
}
{2,2}，其元素和为
2
+
2
=
4
2+2=4。
示例2
输入：
4
2 -1 3 -1
复制
输出：
4

"""

import sys


def max_subarray_sum(arr):
    if not arr:
        raise ValueError("数组不能为空")
    max_sum = arr[0]
    current_sum = arr[0]
    for i in range(1, len(arr)):
        current_sum = max(arr[i], current_sum + arr[i])
        max_sum = max(max_sum, current_sum)
    return max_sum


def solve():
    input_data = sys.stdin.read().split()
    n = int(input_data[0])
    arr = list(map(int, input_data[1 : n + 1]))
    print(max_subarray_sum(arr))


# ==================== 测试用例 ====================


def run_tests():
    # ---- 主流功能测试 ----
    # 示例1: 正数后接负数，最优子数组为前两个正数
    assert max_subarray_sum([2, 2, -3, 2]) == 4, "示例1失败"

    # 示例2: 混合正负数，最优子数组跨越负数
    assert max_subarray_sum([2, -1, 3, -1]) == 4, "示例2失败"

    # 全正数，整个数组即为最优
    assert max_subarray_sum([1, 2, 3, 4]) == 10, "全正数失败"

    # 正负交替，中间段最优
    assert max_subarray_sum([1, -2, 3, -4, 5]) == 5, "交替正负失败"

    # 整个数组之和即为最优
    assert max_subarray_sum([1, -1, 2, -1, 3]) == 4, "整个数组最优失败"

    # 单个元素即为最优（中间的正数）
    assert max_subarray_sum([-1, 5, -2]) == 5, "单元素最优失败"

    # 正-负-正模式，跨越负数更优
    assert max_subarray_sum([10, -5, 10]) == 15, "正负正模式失败"

    # Kadane重置：当前和被负数拖累后重新开始
    assert max_subarray_sum([1, -3, 2, 1, -1, 3]) == 5, "Kadane重置失败"

    # ---- 边界条件测试 ----
    # 单个正数元素
    assert max_subarray_sum([5]) == 5, "单正数失败"

    # 单个负数元素
    assert max_subarray_sum([-7]) == -7, "单负数失败"

    # 全负数，取最大的那个
    assert max_subarray_sum([-3, -1, -5, -2]) == -1, "全负数失败"

    # 两个正数
    assert max_subarray_sum([3, 7]) == 10, "两正数失败"

    # 两个负数
    assert max_subarray_sum([-5, -3]) == -3, "两负数失败"

    # 一正一负
    assert max_subarray_sum([-3, 5]) == 5, "一正一负失败"

    # 一负一正
    assert max_subarray_sum([5, -3]) == 5, "一负一正失败"

    # 包含0的数组
    assert max_subarray_sum([0, -1, 2]) == 2, "含0失败"

    # 全0数组
    assert max_subarray_sum([0, 0, 0]) == 0, "全0失败"

    # 边界值：最大/最小元素值
    assert max_subarray_sum([100000]) == 100000, "最大边界值失败"
    assert max_subarray_sum([-100000]) == -100000, "最小边界值失败"

    # 大负数后接正数序列
    assert max_subarray_sum([-100, 1, 2, 3]) == 6, "大负数前缀失败"

    # 丢弃负数前缀
    assert max_subarray_sum([-1, -2, 3, 4]) == 7, "丢弃负前缀失败"

    # ---- 特殊输入测试 ----
    # 长交替序列
    arr = [(-1) ** i * i for i in range(1, 101)]
    result = max_subarray_sum(arr)
    assert isinstance(result, int), "长交替序列结果类型错误"

    # 所有元素相同（正）
    assert max_subarray_sum([3, 3, 3, 3]) == 12, "全相同正数失败"

    # 所有元素相同（负）
    assert max_subarray_sum([-2, -2, -2]) == -2, "全相同负数失败"

    # 最优子数组在末尾
    assert max_subarray_sum([-1, -2, 3, 4, 5]) == 12, "末尾最优失败"

    # 最优子数组在开头
    assert max_subarray_sum([5, 4, -10, 1, 2]) == 9, "开头最优失败"

    # 大量正数后接大量负数
    assert max_subarray_sum([1, 2, 3, 4, 5, -1, -2, -3]) == 15, "正后负失败"

    # 0夹在正数之间
    assert max_subarray_sum([1, 0, 2]) == 3, "0夹正数失败"

    # ---- 错误处理测试 ----
    try:
        max_subarray_sum([])
        assert False, "空数组应抛出异常"
    except ValueError:
        pass

    print("所有测试用例通过！")


if __name__ == "__main__":
    if sys.stdin.isatty():
        run_tests()
    else:
        solve()
