/*
# REAL492 数独
- 核心知识点：回溯、深度优先搜索
- 时间限制：1秒
- 空间限制：256M

## 题目核心要求
数独盘面为 9×9 的大宫格，其中又划分为 9 个 3×3 的小宫格。给定一个存在空缺的数独矩阵，补全所有空格，使得最终矩阵满足：每一行、每一列、每个 3×3 小宫格内，1~9 的数字均恰好出现一次且不重复。题目保证输入合法，且存在唯一解。

## 输入输出说明
### 输入
共 9 行，每行包含 9 个以空格分隔的整数；其中数字 0 代表待填充的空位，其余 1~9 的数字为已确定的初始数字。

### 输出
共 9 行，每行 9 个以空格分隔的整数，代表填充完成后的完整数独矩阵。

## 示例
输入：
```
0 9 0 0 0 0 0 6 0
8 0 1 0 0 0 5 0 9
0 5 0 3 0 4 0 7 0
0 0 8 0 7 0 9 0 0
0 0 0 9 0 8 0 0 0
0 0 6 0 2 0 7 0 0
0 8 0 7 0 5 0 4 0
2 0 5 0 0 0 8 0 7
0 6 0 0 0 0 0 9 0
```
输出：
```
7 9 3 8 5 1 4 6 2
8 4 1 2 6 7 5 3 9
6 5 2 3 9 4 1 7 8
3 2 8 4 7 6 9 1 5
5 7 4 9 1 8 6 2 3
9 1 6 5 2 3 7 8 4
1 8 9 7 3 5 2 4 6
2 3 5 1 4 9 8 6 7
4 6 7 6 8 2 3 9 1
```
*/

#include <iostream>
using namespace std;

// 数独盘面大小
const int N = 9;

// 用于记录每一行、每一列、每一个 3x3 宫格中已使用的数字
// used[0..8][1..9] 分别对应行、列、宫
bool rowUsed[N][N + 1] = {};
bool colUsed[N][N + 1] = {};
bool boxUsed[N][N + 1] = {};

// 棋盘
int board[N][N];

// 获取坐标 (r, c) 所属的 3x3 宫格编号 (0~8)
int boxIdx(int r, int c) { return (r / 3) * 3 + (c / 3); }

// 回溯搜索：从第 pos 个格子开始 (0~80)，尝试填入数字
bool dfs(int pos) {
    // 所有格子均已填充，数独完成
    if (pos == N * N) return true;

    int r = pos / N;
    int c = pos % N;

    // 该位置已预先填好，跳至下一个格子
    if (board[r][c] != 0) return dfs(pos + 1);

    int b = boxIdx(r, c);
    for (int d = 1; d <= N; d++) {
        if (rowUsed[r][d] || colUsed[c][d] || boxUsed[b][d])
            continue;

        // 尝试填入
        board[r][c] = d;
        rowUsed[r][d] = colUsed[c][d] = boxUsed[b][d] = true;

        if (dfs(pos + 1))
            return true; // 找到解，不再继续搜索

        // 回溯
        board[r][c] = 0;
        rowUsed[r][d] = colUsed[c][d] = boxUsed[b][d] = false;
    }

    return false; // 当前分支无解
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    // 读入初始棋盘，初始化约束
    for (int i = 0; i < N; i++) {
        for (int j = 0; j < N; j++) {
            cin >> board[i][j];
            if (board[i][j] != 0) {
                int d = board[i][j];
                int b = boxIdx(i, j);
                rowUsed[i][d] = true;
                colUsed[j][d] = true;
                boxUsed[b][d] = true;
            }
        }
    }

    // 解数独（题目保证有唯一解）
    dfs(0);

    // 输出完整数独
    for (int i = 0; i < N; i++) {
        for (int j = 0; j < N; j++) {
            if (j > 0) cout << " ";
            cout << board[i][j];
        }
        cout << "\n";
    }

    return 0;
}
