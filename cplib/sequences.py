"""系列の DP：編集距離、LCS、LIS、二人ゲーム（本の3章）

各関数は他のモジュールに依存しないので、コンテストではこのファイルから必要な部分だけコピーして使える。
"""
from bisect import bisect_left, bisect_right


def edit_distance(x, y):
    """編集距離（挿入・削除・置換の最少回数）O(nm)"""
    n, m = len(x), len(y)
    prev = list(range(m + 1))
    for i in range(1, n + 1):
        cur = [i] + [0] * m
        for j in range(1, m + 1):
            cur[j] = min(prev[j] + 1,                    # 削除
                         cur[j - 1] + 1,                 # 挿入
                         prev[j - 1] + (x[i-1] != y[j-1]))  # 置換 or 一致
        prev = cur
    return prev[m]

def lcs(x, y):
    """最長共通部分列そのもの（リスト）O(nm)"""
    n, m = len(x), len(y)
    dp = [[0] * (m + 1) for _ in range(n + 1)]
    for i in range(n):
        for j in range(m):
            dp[i+1][j+1] = dp[i][j] + 1 if x[i] == y[j] else max(dp[i][j+1], dp[i+1][j])
    out, i, j = [], n, m                      # 表を逆にたどって復元
    while i and j:
        if x[i-1] == y[j-1]:
            out.append(x[i-1]); i -= 1; j -= 1
        elif dp[i-1][j] >= dp[i][j-1]:
            i -= 1
        else:
            j -= 1
    return out[::-1]

def lis_length(a, strict=True):
    """最長増加部分列の長さ O(n log n)。strict=False で広義増加"""
    tails = []                                # tails[k] = 長さ k+1 の増加列の末尾の最小値
    for v in a:
        k = bisect_left(tails, v) if strict else bisect_right(tails, v)
        if k == len(tails):
            tails.append(v)
        else:
            tails[k] = v
    return len(tails)

def first_player_wins(n, moves):
    """石が n 個、1手で moves のどれかの個数を取る。取れなくなった方の負け"""
    win = [False] * (n + 1)
    for k in range(1, n + 1):
        win[k] = any(m <= k and not win[k - m] for m in moves)
    return win[n]


def lis_sequence(a):
    """狭義の最長増加部分列そのものを返す O(n log n)"""
    tails, tails_idx = [], []                  # 長さごとの末尾の値と、その位置
    prev = [-1] * len(a)
    for i, v in enumerate(a):
        k = bisect_left(tails, v)
        if k == len(tails):
            tails.append(v); tails_idx.append(i)
        else:
            tails[k] = v; tails_idx[k] = i
        prev[i] = tails_idx[k - 1] if k > 0 else -1
    out, i = [], tails_idx[-1] if tails_idx else -1
    while i != -1:
        out.append(a[i]); i = prev[i]
    return out[::-1]


def grid_max_path(grid):
    """右か下にだけ動いて左上から右下へ行くときの重み和の最大"""
    n, m = len(grid), len(grid[0])
    dp = [[0] * m for _ in range(n)]
    for i in range(n):
        for j in range(m):
            best = max(dp[i - 1][j] if i else float("-inf"), dp[i][j - 1] if j else float("-inf"))
            dp[i][j] = grid[i][j] + (best if (i or j) else 0)
    return dp[n - 1][m - 1]
