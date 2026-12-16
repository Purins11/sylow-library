"""基本：高速入力、Union-Find、二分探索、ビット集合（本の1章）

各関数は他のモジュールに依存しないので、コンテストではこのファイルから必要な部分だけコピーして使える。
"""
import sys


def read_ints():
    """標準入力の整数を一括で読んでリストにする"""
    data = sys.stdin.buffer.read().split()
    return list(map(int, data))

class UnionFind:
    """Union-Find：経路圧縮とサイズ併合で1回あたりほぼ定数"""
    def __init__(self, n):
        self.parent = list(range(n))
        self.size = [1] * n
    def find(self, x):
        root = x
        while self.parent[root] != root:
            root = self.parent[root]
        while self.parent[x] != root:          # 経路圧縮
            self.parent[x], x = root, self.parent[x]
        return root
    def union(self, a, b):
        a, b = self.find(a), self.find(b)
        if a == b:
            return False
        if self.size[a] < self.size[b]:        # 小さい木を大きい木の下へ
            a, b = b, a
        self.parent[b] = a
        self.size[a] += self.size[b]
        return True

def first_true(lo, hi, ok):
    """ok が単調（False…False True…True）なとき、最初の True の位置。なければ hi"""
    while lo < hi:
        mid = (lo + hi) // 2
        if ok(mid):
            hi = mid
        else:
            lo = mid + 1
    return lo

def subsets(mask):
    """mask の部分集合をすべて列挙（空集合も含む）"""
    sub = mask
    while True:
        yield sub
        if sub == 0:
            return
        sub = (sub - 1) & mask


def input_tokens():
    """入力をトークンの列として1回で読み、next() で1つずつ取り出すイテレータを返す
    例: it = input_tokens(); n = int(next(it))"""
    return iter(sys.stdin.buffer.read().split())


def float_bisect(lo, hi, ok, iters=100):
    """実数の二分探索。ok(x) が lo 側 False、hi 側 True になる境界を返す"""
    for _ in range(iters):
        mid = (lo + hi) / 2
        if ok(mid):
            hi = mid
        else:
            lo = mid
    return hi
