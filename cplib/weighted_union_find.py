"""重み付き Union-Find（本にない追加分）"""


class WeightedUnionFind:
    """重み付き Union-Find：「値[y] - 値[x] = w」をつないでいき、差を答えたり矛盾を見つけたりする"""
    def __init__(self, n):
        self.par = list(range(n))
        self.size = [1] * n
        self.w = [0] * n                        # w[x] = 値[x] - 値[親]

    def find(self, x):
        path = []
        while self.par[x] != x:
            path.append(x)
            x = self.par[x]
        for v in reversed(path):                # 根に近い方から、根との差に直す
            p = self.par[v]
            if p != x:
                self.w[v] += self.w[p]
            self.par[v] = x
        return x

    def merge(self, x, y, w):                   # 値[y] - 値[x] = w を足す。矛盾したら False
        rx, ry = self.find(x), self.find(y)
        w += self.w[x] - self.w[y]              # 値[ry] - 値[rx] = w
        if rx == ry:
            return w == 0
        if self.size[rx] < self.size[ry]:
            rx, ry, w = ry, rx, -w
        self.par[ry] = rx
        self.w[ry] = w
        self.size[rx] += self.size[ry]
        return True

    def same(self, x, y):
        return self.find(x) == self.find(y)

    def diff(self, x, y):                       # 値[y] - 値[x]。つながっていなければ None
        if self.find(x) != self.find(y):
            return None
        return self.w[y] - self.w[x]
