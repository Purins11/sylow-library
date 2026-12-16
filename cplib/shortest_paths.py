"""最短路：0-1 BFS、Dijkstra、Bellman–Ford、Floyd–Warshall（本の8章）

各関数は他のモジュールに依存しないので、コンテストではこのファイルから必要な部分だけコピーして使える。
"""
import heapq
from collections import deque


def bfs01(graph, s):
    """graph[u] = [(v, w)]、w は 0 か 1"""
    INF = float("inf")
    dist = [INF] * len(graph)
    dist[s] = 0
    dq = deque([s])
    while dq:
        u = dq.popleft()
        for v, w in graph[u]:
            if dist[u] + w < dist[v]:
                dist[v] = dist[u] + w
                if w == 0:
                    dq.appendleft(v)
                else:
                    dq.append(v)
    return dist

def dijkstra(graph, s):
    """graph[u] = [(v, w)]、w >= 0"""
    INF = float("inf")
    dist = [INF] * len(graph)
    dist[s] = 0
    pq = [(0, s)]
    while pq:
        d, u = heapq.heappop(pq)
        if d > dist[u]:                       # 古い情報は読み飛ばす
            continue
        for v, w in graph[u]:
            if d + w < dist[v]:
                dist[v] = d + w
                heapq.heappush(pq, (dist[v], v))
    return dist

def bellman_ford(n, edges, s):
    """edges = [(u, v, w)]。負閉路に到達できるなら None"""
    INF = float("inf")
    dist = [INF] * n
    dist[s] = 0
    for i in range(n):
        changed = False
        for u, v, w in edges:
            if dist[u] != INF and dist[u] + w < dist[v]:
                dist[v] = dist[u] + w
                changed = True
        if not changed:
            return dist
    return None                               # n 回目も更新 = 負閉路

def floyd_warshall(w):
    """w[i][j] = 辺の重み（なければ inf、w[i][i] = 0）。その場で更新"""
    n = len(w)
    for k in range(n):
        wk = w[k]
        for i in range(n):
            wik = w[i][k]
            wi = w[i]
            for j in range(n):
                if wik + wk[j] < wi[j]:
                    wi[j] = wik + wk[j]
    return w   # ある i で w[i][i] < 0 なら負閉路


def dijkstra_with_path(graph, s, t):
    """Dijkstra で s から t への最短距離と経路。届かなければ (inf, [])"""
    INF = float("inf")
    dist = [INF] * len(graph)
    parent = [-1] * len(graph)
    dist[s] = 0
    pq = [(0, s)]
    while pq:
        d, u = heapq.heappop(pq)
        if d > dist[u]:
            continue
        for v, w in graph[u]:
            if d + w < dist[v]:
                dist[v] = d + w
                parent[v] = u
                heapq.heappush(pq, (dist[v], v))
    if dist[t] == INF:
        return INF, []
    path = [t]
    while path[-1] != s:
        path.append(parent[path[-1]])
    return dist[t], path[::-1]


def dag_shortest(n, edges, s):
    """DAG の最短距離（負の重みも可）：トポロジカル順に緩和 O(V+E)"""
    INF = float("inf")
    graph = [[] for _ in range(n)]
    indeg = [0] * n
    for u, v, w in edges:
        graph[u].append((v, w)); indeg[v] += 1
    order = [u for u in range(n) if indeg[u] == 0]
    for u in order:                            # リストを伸ばしながら回すと Kahn になる
        for v, _ in graph[u]:
            indeg[v] -= 1
            if indeg[v] == 0:
                order.append(v)
    dist = [INF] * n
    dist[s] = 0
    for u in order:
        if dist[u] == INF:
            continue
        for v, w in graph[u]:
            dist[v] = min(dist[v], dist[u] + w)
    return dist


def bottleneck_path(graph, s):
    """経路上の最大の辺重みを最小にしたときの値（ミニマックス経路）。max を使う Dijkstra"""
    INF = float("inf")
    best = [INF] * len(graph)
    best[s] = float("-inf")
    pq = [(best[s], s)]
    while pq:
        b, u = heapq.heappop(pq)
        if b > best[u]:
            continue
        for v, w in graph[u]:
            nb = max(b, w)
            if nb < best[v]:
                best[v] = nb
                heapq.heappush(pq, (nb, v))
    return best
