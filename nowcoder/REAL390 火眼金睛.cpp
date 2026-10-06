/*
# REAL390 火眼金睛
- 核心知识点：图论、环检测、连通性传播
- 时间限制：1秒
- 空间限制：256M

## 题目核心要求
给定问答社区的问题与回答数据，根据两条作弊判定规则，找出所有作弊的用户ID，统计总数并按升序输出。

## 作弊判定规则
1.  **双向互答作弊**：若用户A回答了B的问题，同时B也回答了A的问题，则A、B均判定为作弊。
2.  **关联传播作弊**：若两个已判定为作弊的用户A和B，同时回答了用户C的问题，则C也判定为作弊。

## 输入输出说明
### 输入
- 第一行：总问题数 N（N ≤ 200000）
- 接下来 N 行，每行描述一个问题：第一个数为提问人ID，第二个数为回答人数，后续为所有回答人的ID。
- 用户ID为 0 ~ 1000000 范围内的整数。

### 输出
- 第一行：作弊ID的总数量
- 后续按从小到大的顺序，每行输出一个作弊ID

## 示例
| 输入 | 输出 |
|------|------|
| 3<br>1 1 2<br>2 1 1<br>3 2 1 2 | 3<br>1<br>2<br>3 |
*/

#include <iostream>
#include <queue>
#include <unordered_set>
#include <vector>
using namespace std;

const int MAX_ID = 1000000;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int N;

    // 复用数据结构避免多次分配大数组
    vector<vector<int>> outgoing(MAX_ID + 1);
    unordered_set<long long> edgeSet;
    vector<bool> isCheater(MAX_ID + 1, false);
    vector<int> cheaterCnt(MAX_ID + 1, 0);
    queue<int> q;
    vector<int> touched; // 记录当前用例中出现的用户 ID，用于快速重置

    // 将一条回答边 (from, to) 加入图，同时检测双向互答
    auto addEdge = [&](int from, int to) {
        // 回答者回答自己的问题（自环）不构成有效答题关系，直接跳过
        if (from == to) return;

        long long key = ((long long)from << 32) | (long long)to;
        if (edgeSet.count(key)) return; // 重复边跳过
        edgeSet.insert(key);
        outgoing[from].push_back(to);

        // 规则一：检测双向互答
        long long revKey = ((long long)to << 32) | (long long)from;
        if (edgeSet.count(revKey)) {
            if (!isCheater[from]) {
                isCheater[from] = true;
                q.push(from);
            }
            if (!isCheater[to]) {
                isCheater[to] = true;
                q.push(to);
            }
        }
    };

    // 处理多组测试用例
    while (cin >> N) {
        // 读入当前用例的所有问题
        for (int i = 0; i < N; i++) {
            int asker, k;
            cin >> asker >> k;
            touched.push_back(asker);
            for (int j = 0; j < k; j++) {
                int answerer;
                cin >> answerer;
                touched.push_back(answerer);
                addEdge(answerer, asker); // 回答者 → 提问者
            }
        }

        // 规则二传播：作弊者回答过的提问者被作弊计数 +1
        // 当某个提问者被 ≥2 个不同的作弊者回答时，其也变为作弊者
        while (!q.empty()) {
            int u = q.front();
            q.pop();

            for (int v : outgoing[u]) {
                cheaterCnt[v]++;
                if (cheaterCnt[v] == 2 && !isCheater[v]) {
                    isCheater[v] = true;
                    q.push(v);
                }
            }
        }

        // 收集所有作弊者 ID 并排序
        vector<int> result;
        for (int i = 0; i <= MAX_ID; i++) {
            if (isCheater[i]) result.push_back(i);
        }

        // 输出：第一行为作弊总数，第二行为空格分隔的作弊 ID
        cout << result.size() << "\n";
        if (!result.empty()) {
            for (size_t i = 0; i < result.size(); i++) {
                if (i > 0) cout << " ";
                cout << result[i];
            }
            cout << "\n";
        }

        // 重置数据结构，为下一组测试用例做准备
        edgeSet.clear();
        while (!q.empty())
            q.pop();
        for (int id : touched) {
            outgoing[id].clear();
            isCheater[id] = false;
            cheaterCnt[id] = 0;
        }
        touched.clear();
    }

    return 0;
}
