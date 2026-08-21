#
# @lc app=leetcode.cn id=3213 lang=python3
# @lcpr version=30204
#
# [3213] 最小代价构造字符串
#
# https://leetcode.cn/problems/construct-string-with-minimum-cost/description/
#
# algorithms
# Hard (24.96%)
# Likes:    22
# Dislikes: 0
# Total Accepted:    5.3K
# Total Submissions: 21.1K
# Testcase Example:  '"abcdef"\n["abdef","abc","d","def","ef"]\n[100,1,1,10,5]'
#
# 给你一个字符串 target、一个字符串数组 words 以及一个整数数组 costs，这两个数组长度相同。
#
# 设想一个空字符串 s。
#
# 你可以执行以下操作任意次数（包括 零 次）：
#
#
# 选择一个在范围  [0, words.length - 1] 的索引 i。
# 将 words[i] 追加到 s。
# 该操作的成本是 costs[i]。
#
#
# 返回使 s 等于 target 的 最小 成本。如果不可能，返回 -1。
#
#
#
# 示例 1：
#
#
# 输入： target = "abcdef", words = ["abdef","abc","d","def","ef"], costs =
# [100,1,1,10,5]
#
# 输出： 7
#
# 解释：
#
#
# 选择索引 1 并以成本 1 将 "abc" 追加到 s，得到 s = "abc"。
# 选择索引 2 并以成本 1 将 "d" 追加到 s，得到 s = "abcd"。
# 选择索引 4 并以成本 5 将 "ef" 追加到 s，得到 s = "abcdef"。
#
#
#
# 示例 2：
#
#
# 输入： target = "aaaa", words = ["z","zz","zzz"], costs = [1,10,100]
#
# 输出： -1
#
# 解释：
#
# 无法使 s 等于 target，因此返回 -1。
#
#
#
#
# 提示：
#
#
# 1 <= target.length <= 5 * 10^4
# 1 <= words.length == costs.length <= 5 * 10^4
# 1 <= words[i].length <= target.length
# 所有 words[i].length 的总和小于或等于 5 * 10^4
# target 和 words[i] 仅由小写英文字母组成。
# 1 <= costs[i] <= 10^4
#
#
#


# @lcpr-template-start
from typing import List


# @lcpr-template-end
# @lc code=start
class Solution:
    def minimumCost(self, target: str, words: List[str], costs: List[int]) -> int:
        INF = 10**18

        # ---------- 1. 构建 Trie（数组存储，26 个孩子） ----------
        nxt: list[list[int]] = [[-1] * 26]  # nxt[node][c] = 子节点编号
        word_cost: list[int] = [INF]  # 该节点结尾单词的最小代价
        word_len: list[int] = [0]  # 该节点结尾单词的长度

        for w, c in zip(words, costs):
            node = 0
            for ch in w:
                ci = ord(ch) - 97
                child = nxt[node][ci]
                if child == -1:
                    child = len(nxt)
                    nxt.append([-1] * 26)
                    word_cost.append(INF)
                    word_len.append(0)
                    nxt[node][ci] = child
                node = child
            if c < word_cost[node]:
                word_cost[node] = c
                word_len[node] = len(w)

        # ---------- 2. 构建 fail 指针、Trie 图 & next_term ----------
        from collections import deque

        fail = [0] * len(nxt)
        next_term = [0] * len(nxt)  # 跳过非终态的 fail 祖先
        q: deque[int] = deque()

        for c in range(26):
            child = nxt[0][c]
            if child != -1:
                fail[child] = 0
                # next_term[child] = 0（默认，root 不是终态）
                q.append(child)
            else:
                nxt[0][c] = 0  # 根节点的缺失边指向自身

        while q:
            node = q.popleft()
            for c in range(26):
                child = nxt[node][c]
                if child != -1:
                    f = nxt[fail[node]][c]
                    fail[child] = f
                    # 按 BFS 深度顺序计算 next_term，保证 next_term[f] 已就绪
                    if word_cost[f] != INF:
                        next_term[child] = f
                    else:
                        next_term[child] = next_term[f]
                    q.append(child)
                else:
                    nxt[node][c] = nxt[fail[node]][c]

        # ---------- 4. DP 扫描 target ----------
        n = len(target)
        dp = [INF] * (n + 1)
        dp[0] = 0

        state = 0
        for i, ch in enumerate(target):
            state = nxt[state][ord(ch) - 97]

            # 检查当前 state 及其所有终态 fail 祖先
            cur = state
            while cur != 0:
                cost = word_cost[cur]
                if cost != INF:
                    length = word_len[cur]
                    prev = dp[i + 1 - length]
                    if prev != INF:
                        new_cost = prev + cost
                        if new_cost < dp[i + 1]:
                            dp[i + 1] = new_cost
                cur = next_term[cur]

        return dp[n] if dp[n] != INF else -1


# @lc code=end


#
# @lcpr case=start
# "abcdef"\n["abdef","abc","d","def","ef"]\n[100,1,1,10,5]\n
# @lcpr case=end

# @lcpr case=start
# "aaaa"\n["z","zz","zzz"]\n[1,10,100]\n
# @lcpr case=end

#
