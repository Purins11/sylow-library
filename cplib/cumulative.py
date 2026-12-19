"""2次元累積和といもす法（本にない追加分）"""


class PrefixSum2D:
    """2次元累積和：長方形 [r1, r2) × [c1, c2) の和を O(1) で答える。構築 O(HW)"""
    def __init__(self, grid):
        h = len(grid)
        w = len(grid[0]) if h else 0
        s = [[0] * (w + 1) for _ in range(h + 1)]
        for i in range(h):
            row, prev, cur = grid[i], s[i], s[i + 1]
            acc = 0
            for j in range(w):
                acc += row[j]
                cur[j + 1] = prev[j + 1] + acc
        self.s = s

    def sum(self, r1, c1, r2, c2):              # 行 [r1, r2)、列 [c1, c2)
        s = self.s
        return s[r2][c2] - s[r1][c2] - s[r2][c1] + s[r1][c1]


def imos_1d(n, adds):
    """いもす法：adds = [(l, r, v), ...] の各区間 [l, r) に v を足したあとの長さ n の配列"""
    d = [0] * (n + 1)
    for l, r, v in adds:
        d[l] += v
        d[r] -= v
    res = [0] * n
    acc = 0
    for i in range(n):
        acc += d[i]
        res[i] = acc
    return res


def imos_2d(h, w, adds):
    """2次元いもす法：adds = [(r1, c1, r2, c2, v), ...] の長方形 [r1, r2) × [c1, c2) に v を足したあとの h × w の表"""
    d = [[0] * (w + 1) for _ in range(h + 1)]
    for r1, c1, r2, c2, v in adds:
        d[r1][c1] += v
        d[r1][c2] -= v
        d[r2][c1] -= v
        d[r2][c2] += v
    for row in d:                               # 横に足す
        for j in range(1, w + 1):
            row[j] += row[j - 1]
    for i in range(1, h + 1):                   # 縦に足す
        prev, row = d[i - 1], d[i]
        for j in range(w + 1):
            row[j] += prev[j]
    return [row[:w] for row in d[:h]]
