"""計算幾何：外積、凸包、多角形の面積、Pick の定理、最近点対（本の12章）

各関数は他のモジュールに依存しないので、コンテストではこのファイルから必要な部分だけコピーして使える。
"""
from math import gcd


def cross(o, a, b):
    """> 0 なら o→a→b は左回り、< 0 なら右回り、0 なら一直線"""
    return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])

def convex_hull(points):
    """Andrew のモノトーンチェーン。反時計回り、一直線上の点は除く"""
    pts = sorted(set(points))
    if len(pts) <= 2:
        return pts
    def chain(seq):
        h = []
        for p in seq:
            while len(h) >= 2 and cross(h[-2], h[-1], p) <= 0:
                h.pop()
            h.append(p)
        return h
    lower, upper = chain(pts), chain(reversed(pts))
    return lower[:-1] + upper[:-1]

def polygon_area2(poly):
    """面積の2倍（靴ひも公式）。反時計回りなら正"""
    return sum(poly[i][0] * poly[i - 1][1] - poly[i - 1][0] * poly[i][1]
               for i in range(len(poly))) * -1

def lattice_points(poly):
    """Pick の定理：(内部の格子点数, 境界の格子点数)"""
    A2 = abs(polygon_area2(poly))
    B = sum(gcd(abs(poly[i][0] - poly[i - 1][0]), abs(poly[i][1] - poly[i - 1][1]))
            for i in range(len(poly)))
    I = (A2 - B + 2) // 2
    return I, B

def closest_pair(points):
    """分割統治 O(n log n)。最小距離の2乗を返す"""
    pts = sorted(points)
    def rec(p):                                # p は x でソート済み。y でソートした列も返す
        n = len(p)
        if n <= 3:
            best = min(((a[0]-b[0])**2 + (a[1]-b[1])**2
                        for i, a in enumerate(p) for b in p[i+1:]), default=float("inf"))
            return best, sorted(p, key=lambda q: q[1])
        mid = n // 2
        mx = p[mid][0]
        dl, yl = rec(p[:mid]); dr, yr = rec(p[mid:])
        d = min(dl, dr)
        ys = sorted(yl + yr, key=lambda q: q[1])
        strip = [q for q in ys if (q[0] - mx) ** 2 < d]
        for i, a in enumerate(strip):          # 帯の中は y 方向に近い数点だけ見ればよい
            for b in strip[i + 1:i + 8]:
                if (b[1] - a[1]) ** 2 >= d:
                    break
                d = min(d, (a[0]-b[0])**2 + (a[1]-b[1])**2)
        return d, ys
    return rec(pts)[0]


def point_in_polygon(p, poly):
    """点 p が多角形の 1 = 内部、0 = 境界上、-1 = 外部（整数座標、交差数による判定）"""
    inside = False
    n = len(poly)
    for i in range(n):
        a, b = poly[i], poly[(i + 1) % n]
        if cross(a, b, p) == 0 and min(a[0], b[0]) <= p[0] <= max(a[0], b[0]) \
                and min(a[1], b[1]) <= p[1] <= max(a[1], b[1]):
            return 0
        if (a[1] > p[1]) != (b[1] > p[1]):     # 水平線が辺をまたぐ
            # p から右へ伸ばした半直線と交差するか（x 座標の比較を掛け算で）
            lhs = (p[0] - a[0]) * (b[1] - a[1])
            rhs = (b[0] - a[0]) * (p[1] - a[1])
            if (b[1] > a[1] and lhs < rhs) or (b[1] < a[1] and lhs > rhs):
                inside = not inside
    return 1 if inside else -1


def segments_intersect(p1, p2, q1, q2):
    """線分 p1p2 と q1q2 が交わるか（端点の接触も含む）"""
    def on_segment(a, b, c):
        return min(a[0], b[0]) <= c[0] <= max(a[0], b[0]) and min(a[1], b[1]) <= c[1] <= max(a[1], b[1])
    d1, d2 = cross(q1, q2, p1), cross(q1, q2, p2)
    d3, d4 = cross(p1, p2, q1), cross(p1, p2, q2)
    if ((d1 > 0) != (d2 > 0)) and d1 and d2 and ((d3 > 0) != (d4 > 0)) and d3 and d4:
        return True
    return (d1 == 0 and on_segment(q1, q2, p1)) or (d2 == 0 and on_segment(q1, q2, p2)) or \
           (d3 == 0 and on_segment(p1, p2, q1)) or (d4 == 0 and on_segment(p1, p2, q2))
