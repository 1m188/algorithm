/*
# REAL457 斐波拉契加强版
- 时间限制：1秒
- 空间限制：256M
- 核心知识点：动态规划、矩阵快速幂、快速倍增

## 题目描述
对于经典斐波拉契问题，我们可以通过递推公式 `F(n) = F(n - 1) + F(n - 2)` 在线性时间内求出第n项的值。本题为斐波拉契的加强版，输入的n为int范围内的非负整数，请设计高效算法计算对应项的值。

数列定义：首个斐波拉契数为 `F(0) = 1`，当 `n ≥ 2` 时，满足递推关系 `F(n) = F(n-1) + F(n-2)`。
给定一个非负整数n，请返回斐波拉契数列的第n项（数列第n项等价于 `F(n-1)`），为防止数值溢出，请将结果对 `1000000007` 取模。

## 测试样例
输入：
```
3
```
返回值：
```
2
```
说明：输入n=3对应数列第3项，即 `F(2) = F(1)+F(0) = 1+1 = 2`。
*/

#include <utility>
using namespace std;

class Fibonacci {
public:
    int getNthNumber(int n) {
        // 题目定义的数列 F：F(0)=1, F(1)=1, F(n)=F(n-1)+F(n-2)
        // 等价于标准斐波那契数列的后一项：F(n) = fib(n+1)，其中 fib(0)=0, fib(1)=1
        // 因此计算 fib(n+1) 即可
        if (n < 0) return 0;

        const long long MOD = 1000000007LL;

        // 快速倍增法：返回 {fib(k), fib(k+1)}
        auto fibPair = [&](auto &&self, long long k) -> pair<long long, long long> {
            if (k == 0) return {0LL, 1LL};

            auto [a, b] = self(self, k >> 1); // a = fib(m), b = fib(m+1)，其中 m = k>>1

            // 快速倍增公式
            // fib(2m)   = fib(m) * (2*fib(m+1) - fib(m))
            // fib(2m+1) = fib(m+1)^2 + fib(m)^2
            long long c = (a * ((2 * b - a + MOD) % MOD)) % MOD; // fib(2m)
            long long d = (a * a + b * b) % MOD;                 // fib(2m+1)

            if (k & 1) {
                // k 为奇数：fib(k) = fib(2m+1), fib(k+1) = fib(2m+2) = fib(2m) + fib(2m+1)
                return {d, (c + d) % MOD};
            } else {
                // k 为偶数：fib(k) = fib(2m), fib(k+1) = fib(2m+1)
                return {c, d};
            }
        };

        return (int)fibPair(fibPair, (long long)n + 1).first;
    }
};
