"""マッチングとフロー：二部マッチング、ハンガリー法、Gale–Shapley、Dinic、Dilworth（本の9章）

各関数は他のモジュールに依存しないので、コンテストではこのファイルから必要な部分だけコピーして使える。
"""
from collections import deque


def bipartite_matching(adj, n_right):
    """adj[u] = 左頂点 u から行ける右頂点のリスト。最大マッチングの大きさと相手"""
    match_r = [-1] * n_right
    def try_augment(u, seen):
        for v in adj[u]:
            if not seen[v]:
                seen[v] = True
                if match_r[v] == -1 or try_augment(match_r[v], seen):
                    match_r[v] = u
                    return True
        return False
    size = sum(try_augment(u, [False] * n_right) for u in range(len(adj)))
    return size, match_r

def hungarian(cost):
    """n×n のコスト行列で、総コスト最小の割り当て（ポテンシャル法 O(n^3)）"""
    n = len(cost)
    INF = float("inf")
    u = [0] * (n + 1); v = [0] * (n + 1)
    p = [0] * (n + 1)            # p[j] = 列 j に割り当てた行（1-indexed、0 は未割当）
    way = [0] * (n + 1)
    for i in range(1, n + 1):
        p[0] = i
        j0 = 0
        minv = [INF] * (n + 1)
        used = [False] * (n + 1)
        while True:
            used[j0] = True
            i0, delta, j1 = p[j0], INF, 0
            for j in range(1, n + 1):
                if not used[j]:
                    cur = cost[i0 - 1][j - 1] - u[i0] - v[j]
                    if cur < minv[j]:
                        minv[j], way[j] = cur, j0
                    if minv[j] < delta:
                        delta, j1 = minv[j], j
            for j in range(n + 1):          # ラベル（ポテンシャル）の調整
                if used[j]:
                    u[p[j]] += delta; v[j] -= delta
                else:
                    minv[j] -= delta
            j0 = j1
            if p[j0] == 0:
                break
        while j0:                           # 増加路に沿って入れ替え
            j1 = way[j0]; p[j0] = p[j1]; j0 = j1
    assign = [0] * n
    for j in range(1, n + 1):
        assign[p[j] - 1] = j - 1
    return sum(cost[i][assign[i]] for i in range(n)), assign

def gale_shapley(men_pref, women_pref):
    """pref[i] = 好きな順の相手のリスト。男性側から申し込む。wife[m] を返す"""
    n = len(men_pref)
    rank = [[0] * n for _ in range(n)]
    for w in range(n):
        for r, m in enumerate(women_pref[w]):
            rank[w][m] = r
    husband = [-1] * n
    nxt = [0] * n
    free = list(range(n))
    while free:
        m = free.pop()
        w = men_pref[m][nxt[m]]; nxt[m] += 1
        if husband[w] == -1:
            husband[w] = m
        elif rank[w][m] < rank[w][husband[w]]:
            free.append(husband[w]); husband[w] = m
        else:
            free.append(m)
    wife = [0] * n
    for w, m in enumerate(husband):
        wife[m] = w
    return wife

class Dinic:
    """最大流（Dinic）O(V^2 E)。add_edge で辺を足し max_flow(s, t)"""
    def __init__(self, n):
        self.n = n
        self.g = [[] for _ in range(n)]       # 辺 = [行き先, 残り容量, 逆辺の番号]
    def add_edge(self, u, v, cap):
        self.g[u].append([v, cap, len(self.g[v])])
        self.g[v].append([u, 0, len(self.g[u]) - 1])
    def _bfs(self, s, t):
        self.level = [-1] * self.n
        self.level[s] = 0
        q = deque([s])
        while q:
            u = q.popleft()
            for v, cap, _ in self.g[u]:
                if cap > 0 and self.level[v] < 0:
                    self.level[v] = self.level[u] + 1
                    q.append(v)
        return self.level[t] >= 0
    def _dfs(self, u, t, f):
        if u == t:
            return f
        while self.it[u] < len(self.g[u]):
            e = self.g[u][self.it[u]]
            v, cap, r = e
            if cap > 0 and self.level[v] == self.level[u] + 1:
                d = self._dfs(v, t, min(f, cap))
                if d > 0:
                    e[1] -= d
                    self.g[v][r][1] += d
                    return d
            self.it[u] += 1
        return 0
    def max_flow(self, s, t):
        flow = 0
        while self._bfs(s, t):
            self.it = [0] * self.n
            f = self._dfs(s, t, float("inf"))
            while f > 0:
                flow += f
                f = self._dfs(s, t, float("inf"))
        return flow
    def min_cut_side(self, s):
        """最大流のあと、残余グラフで s から届く頂点集合 = 最小カットの s 側"""
        seen = {s}; stack = [s]
        while stack:
            u = stack.pop()
            for v, cap, _ in self.g[u]:
                if cap > 0 and v not in seen:
                    seen.add(v); stack.append(v)
        return seen


def min_chain_cover(n, less):
    """Dilworth：半順序（less = (a, b) で a < b、推移的閉包を含む）を覆う最小の鎖の数
    = 最大反鎖の大きさ = n - 二部グラフの最大マッチング"""
    adj = [[] for _ in range(n)]
    for a, b in less:
        adj[a].append(b)
    size, _ = bipartite_matching(adj, n)
    return n - size


def edge_disjoint_paths(n, edges, s, t):
    """有向グラフで s から t への辺素な経路の最大本数（容量1の最大流）"""
    D = Dinic(n)
    for u, v in edges:
        D.add_edge(u, v, 1)
    return D.max_flow(s, t)
