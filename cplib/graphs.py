"""グラフ：DFS、BFS、二部判定、橋と関節点、トポソ、強連結成分、2-SAT（本の6章）

各関数は他のモジュールに依存しないので、コンテストではこのファイルから必要な部分だけコピーして使える。
"""
from collections import deque


def dfs_order(graph, start):
    """明示的なスタックで書いた DFS（再帰上限を気にしなくてよい）"""
    seen = [False] * len(graph)
    order, stack = [], [start]
    while stack:
        u = stack.pop()
        if seen[u]:
            continue
        seen[u] = True
        order.append(u)
        for v in reversed(graph[u]):
            if not seen[v]:
                stack.append(v)
    return order

def bfs(graph, s):
    """辺数最小の距離と親（経路復元用）。届かない頂点は -1"""
    dist = [-1] * len(graph)
    parent = [-1] * len(graph)
    dist[s] = 0
    q = deque([s])
    while q:
        u = q.popleft()
        for v in graph[u]:
            if dist[v] == -1:
                dist[v] = dist[u] + 1
                parent[v] = u
                q.append(v)
    return dist, parent

def is_bipartite(graph):
    """二部グラフ（2色で塗り分けられる）か"""
    color = [-1] * len(graph)
    for s in range(len(graph)):
        if color[s] != -1:
            continue
        color[s] = 0
        q = deque([s])
        while q:
            u = q.popleft()
            for v in graph[u]:
                if color[v] == -1:
                    color[v] = 1 - color[u]
                    q.append(v)
                elif color[v] == color[u]:
                    return False
    return True

def bridges_and_cut_vertices(graph):
    """無向単純グラフの橋と関節点（low-link を非再帰 DFS で計算）"""
    n = len(graph)
    order = [-1] * n
    low = [0] * n
    bridges, cuts = [], set()
    t = 0
    for root in range(n):
        if order[root] != -1:
            continue
        order[root] = low[root] = t; t += 1
        stack = [(root, -1, iter(graph[root]))]
        root_children = 0
        while stack:
            u, p, it = stack[-1]
            v = next(it, None)
            if v is None:
                stack.pop()
                if p != -1:
                    low[p] = min(low[p], low[u])
                    if low[u] > order[p]:
                        bridges.append((p, u))
                    if low[u] >= order[p] and p != root:
                        cuts.add(p)
                continue
            if v == p:
                continue
            if order[v] == -1:
                order[v] = low[v] = t; t += 1
                if u == root:
                    root_children += 1
                stack.append((v, u, iter(graph[v])))
            else:
                low[u] = min(low[u], order[v])      # 後退辺
        if root_children >= 2:
            cuts.add(root)
    return bridges, cuts

def topological_sort(graph):
    """Kahn の方法。閉路があれば None"""
    n = len(graph)
    indeg = [0] * n
    for u in range(n):
        for v in graph[u]:
            indeg[v] += 1
    q = deque(u for u in range(n) if indeg[u] == 0)
    order = []
    while q:
        u = q.popleft()
        order.append(u)
        for v in graph[u]:
            indeg[v] -= 1
            if indeg[v] == 0:
                q.append(v)
    return order if len(order) == n else None

def scc(graph):
    """Kosaraju。comp[v] = 成分番号（番号はトポロジカル順）"""
    n = len(graph)
    rev = [[] for _ in range(n)]
    for u in range(n):
        for v in graph[u]:
            rev[v].append(u)
    seen, finish = [False] * n, []
    for s in range(n):                        # 1回目：帰りがけ順を記録
        if seen[s]:
            continue
        seen[s] = True
        stack = [(s, iter(graph[s]))]
        while stack:
            u, it = stack[-1]
            v = next(it, None)
            if v is None:
                stack.pop(); finish.append(u)
            elif not seen[v]:
                seen[v] = True
                stack.append((v, iter(graph[v])))
    comp, c = [-1] * n, 0
    for s in reversed(finish):                # 2回目：逆グラフで塗る
        if comp[s] != -1:
            continue
        comp[s] = c
        stack = [s]
        while stack:
            u = stack.pop()
            for v in rev[u]:
                if comp[v] == -1:
                    comp[v] = c
                    stack.append(v)
        c += 1
    return comp

def two_sat(n, clauses):
    """変数 0..n-1。リテラルは (変数, 真偽)。clauses = [((a, va), (b, vb)), ...] は (a==va or b==vb)"""
    node = lambda x, val: 2 * x + (0 if val else 1)
    g = [[] for _ in range(2 * n)]
    for (a, va), (b, vb) in clauses:
        g[node(a, not va)].append(node(b, vb))   # ¬A ⇒ B
        g[node(b, not vb)].append(node(a, va))   # ¬B ⇒ A
    comp = scc(g)
    res = []
    for x in range(n):
        if comp[2 * x] == comp[2 * x + 1]:
            return None
        res.append(comp[2 * x] > comp[2 * x + 1])  # トポロジカル順で後ろ側を真に
    return res


def connected_components(n, edges):
    """無向グラフの連結成分番号 comp[v] と成分数"""
    parent = list(range(n))
    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x
    for u, v in edges:
        parent[find(u)] = find(v)
    label, comp = {}, []
    for v in range(n):
        comp.append(label.setdefault(find(v), len(label)))
    return comp, len(label)


def grid_bfs(grid, start, wall="#"):
    """文字の格子で start=(r, c) から上下左右に動く最短距離（壁は wall）。届かなければ -1"""
    h, w = len(grid), len(grid[0])
    dist = [[-1] * w for _ in range(h)]
    sr, sc = start
    dist[sr][sc] = 0
    q = deque([start])
    while q:
        r, c = q.popleft()
        for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
            if 0 <= nr < h and 0 <= nc < w and grid[nr][nc] != wall and dist[nr][nc] == -1:
                dist[nr][nc] = dist[r][c] + 1
                q.append((nr, nc))
    return dist
