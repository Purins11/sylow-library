"""全方位木 DP（本にない追加分）"""


def rerooting(tree, merge, e, add_root):
    """全方位木 DP：すべての頂点について、そこを根にしたときの答えを返す。O(n)

    tree: 隣接リスト（重みなし）
    merge(a, b): 子の部分木の値をまとめる。結合的・可換で、e が単位元
    add_root(x, v): 子をまとめた値 x から「v を根とする部分木」の値を作る
    例（各頂点から一番遠い頂点までの距離）：merge=max, e=-1, add_root=lambda x, v: x + 1
    """
    n = len(tree)
    if n == 0:
        return []
    parent = [-1] * n
    order = []
    seen = [False] * n
    seen[0] = True
    stack = [0]
    while stack:
        v = stack.pop()
        order.append(v)
        for u in tree[v]:
            if not seen[u]:
                seen[u] = True
                parent[u] = v
                stack.append(u)
    down = [e] * n                              # 頂点 0 を根としたときの、v の部分木の値
    for v in reversed(order):
        acc = e
        for u in tree[v]:
            if u != parent[v]:
                acc = merge(acc, down[u])
        down[v] = add_root(acc, v)
    up = [e] * n                                # v から見た親の側の部分木の値
    ans = [e] * n
    for v in order:
        ch = [u for u in tree[v] if u != parent[v]]
        vals = [down[u] for u in ch]
        if parent[v] != -1:
            vals.append(up[v])
        k = len(vals)
        pre = [e] * (k + 1)
        for i in range(k):
            pre[i + 1] = merge(pre[i], vals[i])
        suf = [e] * (k + 1)
        for i in range(k - 1, -1, -1):
            suf[i] = merge(vals[i], suf[i + 1])
        ans[v] = add_root(pre[k], v)
        for i, u in enumerate(ch):              # u から見た親側 = v から u を除いた木
            up[u] = add_root(merge(pre[i], suf[i + 1]), v)
    return ans
