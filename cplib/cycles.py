"""閉路：オイラー閉路、巡回セールスマン、最小平均閉路（本の7章）

各関数は他のモジュールに依存しないので、コンテストではこのファイルから必要な部分だけコピーして使える。
"""


def euler_circuit(n, edges):
    """有向グラフのオイラー閉路（存在を仮定）。Hierholzer"""
    adj = [[] for _ in range(n)]
    for u, v in edges:
        adj[u].append(v)
    stack, path = [edges[0][0]], []
    while stack:
        u = stack[-1]
        if adj[u]:
            stack.append(adj[u].pop())
        else:
            path.append(stack.pop())
    return path[::-1]

def tsp(dist):
    """頂点 0 から出て全頂点を回って戻る最短距離（bit DP）"""
    n = len(dist)
    INF = float("inf")
    dp = [[INF] * n for _ in range(1 << n)]
    dp[1][0] = 0
    for S in range(1 << n):
        for u in range(n):
            d = dp[S][u]
            if d == INF or not (S >> u) & 1:
                continue
            for v in range(n):
                if not (S >> v) & 1:
                    T = S | (1 << v)
                    if d + dist[u][v] < dp[T][v]:
                        dp[T][v] = d + dist[u][v]
    full = (1 << n) - 1
    return min(dp[full][u] + dist[u][0] for u in range(n))


def min_mean_cycle(n, edges):
    """Karp：有向グラフの閉路のうち (重み和 / 辺数) の最小値。閉路がなければ None。O(VE)"""
    INF = float("inf")
    # d[k][v] = 仮想始点（全頂点に重み0）からちょうど k 本の辺で v に着く最短距離
    d = [[0] * n] + [[INF] * n for _ in range(n)]
    for k in range(1, n + 1):
        prev, cur = d[k - 1], d[k]
        for u, v, w in edges:
            if prev[u] + w < cur[v]:
                cur[v] = prev[u] + w
    best = None
    for v in range(n):
        if d[n][v] == INF:
            continue
        worst = max((d[n][v] - d[k][v]) / (n - k) for k in range(n) if d[k][v] < INF)
        if best is None or worst < best:
            best = worst
    return best


def has_cycle_directed(graph):
    """有向グラフに閉路があるか（色付き DFS、非再帰）"""
    color = [0] * len(graph)                   # 0 未訪問、1 探索中、2 完了
    for s in range(len(graph)):
        if color[s]:
            continue
        color[s] = 1
        stack = [(s, iter(graph[s]))]
        while stack:
            u, it = stack[-1]
            v = next(it, None)
            if v is None:
                color[u] = 2; stack.pop()
            elif color[v] == 1:
                return True
            elif color[v] == 0:
                color[v] = 1; stack.append((v, iter(graph[v])))
    return False
