"""長方形：最大正方形、ヒストグラム最大長方形、長方形の和集合の面積（本の13章）

各関数は他のモジュールに依存しないので、コンテストではこのファイルから必要な部分だけコピーして使える。
"""


def largest_square(grid):
    """grid[i][j] = 1 が白。白だけの最大正方形の一辺"""
    n, m = len(grid), len(grid[0])
    dp = [[0] * (m + 1) for _ in range(n + 1)]
    best = 0
    for i in range(n):
        for j in range(m):
            if grid[i][j]:
                dp[i+1][j+1] = min(dp[i][j+1], dp[i+1][j], dp[i][j]) + 1
                best = max(best, dp[i+1][j+1])
    return best

def largest_rect_histogram(h):
    """ヒストグラムに収まる最大の長方形の面積 O(n)（単調スタック）"""
    stack, best = [], 0                        # stack = (開始位置, 高さ)、高さは単調増加
    for i, x in enumerate(list(h) + [0]):      # 最後に高さ0を置いて全部はき出す
        start = i
        while stack and stack[-1][1] >= x:
            s, y = stack.pop()
            best = max(best, y * (i - s))
            start = s
        stack.append((start, x))
    return best

def largest_rect_grid(grid):
    """1 のマスだけでできる最大の長方形の面積 O(nm)"""
    m = len(grid[0])
    height = [0] * m
    best = 0
    for row in grid:
        height = [height[j] + 1 if row[j] else 0 for j in range(m)]
        best = max(best, largest_rect_histogram(height))
    return best

def union_area(rects):
    """長方形 (x1, y1, x2, y2) の和集合の面積：x でスイープ＋y を座標圧縮したセグメント木"""
    ys = sorted({y for r in rects for y in (r[1], r[3])})
    idx = {y: i for i, y in enumerate(ys)}
    m = len(ys) - 1
    if m <= 0:
        return 0
    cnt = [0] * (4 * m); covered = [0] * (4 * m)
    def update(node, lo, hi, l, r, d):         # 区間 [l, r) の被覆回数を d 増やす
        if r <= lo or hi <= l:
            return
        if l <= lo and hi <= r:
            cnt[node] += d
        else:
            mid = (lo + hi) // 2
            update(2*node, lo, mid, l, r, d); update(2*node+1, mid, hi, l, r, d)
        if cnt[node] > 0:
            covered[node] = ys[hi] - ys[lo]
        elif hi - lo == 1:
            covered[node] = 0
        else:
            covered[node] = covered[2*node] + covered[2*node+1]
    events = []
    for x1, y1, x2, y2 in rects:
        events.append((x1, 1, idx[y1], idx[y2]))
        events.append((x2, -1, idx[y1], idx[y2]))
    events.sort()
    area, prev_x = 0, events[0][0]
    for x, d, l, r in events:
        area += covered[1] * (x - prev_x)
        update(1, 0, m, l, r, d)
        prev_x = x
    return area


def count_rectangles(points):
    """点集合から4隅を選んでできる長方形（傾いていてもよい）の数 O(n^2 + 答え)
    対角線の2点組を「中点（の2倍）と長さの2乗」で分類する"""
    from collections import defaultdict
    groups = defaultdict(int)
    pts = list(points)
    total = 0
    for i in range(len(pts)):
        for j in range(i + 1, len(pts)):
            (x1, y1), (x2, y2) = pts[i], pts[j]
            key = (x1 + x2, y1 + y2, (x1 - x2) ** 2 + (y1 - y2) ** 2)
            total += groups[key]               # 同じキーの既存の組と長方形を作る
            groups[key] += 1
    return total
