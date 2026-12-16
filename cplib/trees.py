"""木：Huffman、LCA、直径、Kruskal（本の10章）

各関数は他のモジュールに依存しないので、コンテストではこのファイルから必要な部分だけコピーして使える。
"""
import heapq


def huffman_cost(freq):
    """Huffman 符号の総ビット数 Σ freq × 符号長"""
    h = list(freq)
    heapq.heapify(h)
    total = 0
    while len(h) > 1:
        a = heapq.heappop(h); b = heapq.heappop(h)
        total += a + b
        heapq.heappush(h, a + b)
    return total

class LCA:
    """最小共通祖先（ダブリング）。query(a, b) と dist(a, b)"""
    def __init__(self, tree, root=0):
        n = len(tree)
        self.LOG = max(1, n.bit_length())
        self.depth = [0] * n
        up = [[root] * n for _ in range(self.LOG)]
        seen = [False] * n; seen[root] = True
        stack = [root]
        while stack:
            u = stack.pop()
            for v in tree[u]:
                if not seen[v]:
                    seen[v] = True
                    up[0][v] = u
                    self.depth[v] = self.depth[u] + 1
                    stack.append(v)
        for k in range(1, self.LOG):           # up[k][v] = v の 2^k 個上の祖先
            prev = up[k - 1]
            up[k] = [prev[prev[v]] for v in range(n)]
        self.up = up
    def query(self, a, b):
        if self.depth[a] < self.depth[b]:
            a, b = b, a
        diff = self.depth[a] - self.depth[b]
        for k in range(self.LOG):              # 深さをそろえる
            if diff >> k & 1:
                a = self.up[k][a]
        if a == b:
            return a
        for k in reversed(range(self.LOG)):    # 祖先が違う間だけ両方上げる
            if self.up[k][a] != self.up[k][b]:
                a, b = self.up[k][a], self.up[k][b]
        return self.up[0][a]
    def dist(self, a, b):
        return self.depth[a] + self.depth[b] - 2 * self.depth[self.query(a, b)]

def tree_diameter(tree):
    """重みなし木の直径：(長さ, 端点a, 端点b)"""
    def farthest(s):
        dist = [-1] * len(tree); dist[s] = 0
        stack = [s]
        while stack:
            u = stack.pop()
            for v in tree[u]:
                if dist[v] < 0:
                    dist[v] = dist[u] + 1; stack.append(v)
        far = max(range(len(tree)), key=dist.__getitem__)
        return far, dist[far]
    a, _ = farthest(0)
    b, d = farthest(a)
    return d, a, b

def kruskal(n, edges):
    """edges = [(w, u, v)]。最小全域木の重みと辺"""
    parent = list(range(n))
    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x
    total, used = 0, []
    for w, u, v in sorted(edges):
        ru, rv = find(u), find(v)
        if ru != rv:                           # 閉路を作らないなら採用
            parent[ru] = rv
            total += w; used.append((u, v, w))
    return total, used


def huffman_codes(freq):
    """{記号: 頻度} から {記号: 符号のビット列}"""
    if len(freq) == 1:
        return {next(iter(freq)): "0"}
    heap = [(f, i, sym) for i, (sym, f) in enumerate(freq.items())]
    heapq.heapify(heap)
    counter = len(heap)
    while len(heap) > 1:
        f1, _, a = heapq.heappop(heap)
        f2, _, b = heapq.heappop(heap)
        heapq.heappush(heap, (f1 + f2, counter, (a, b)))   # 内部節点はタプル
        counter += 1
    codes = {}
    stack = [(heap[0][2], "")]
    while stack:
        node, code = stack.pop()
        if isinstance(node, tuple):
            stack.append((node[0], code + "0"))
            stack.append((node[1], code + "1"))
        else:
            codes[node] = code
    return codes


def weighted_tree_diameter(tree):
    """重み付き木 tree[u] = [(v, w)]（w >= 0）の直径"""
    def farthest(s):
        dist = [-1] * len(tree); dist[s] = 0
        stack = [s]
        while stack:
            u = stack.pop()
            for v, w in tree[u]:
                if dist[v] < 0:
                    dist[v] = dist[u] + w; stack.append(v)
        far = max(range(len(tree)), key=dist.__getitem__)
        return far, dist[far]
    a, _ = farthest(0)
    return farthest(a)[1]
