"""全探索：Algorithm X（完全被覆）、数独、次の順列（本の15章）

各関数は他のモジュールに依存しないので、コンテストではこのファイルから必要な部分だけコピーして使える。
"""


def exact_cover(universe, sets):
    """Knuth の Algorithm X（Dancing Links の代わりに辞書と集合で表現）
    sets = {名前: 要素の集合}。解を1つずつ yield する"""
    cols = {x: set() for x in universe}        # 要素 x を含む集合の名前
    for name, s in sets.items():
        for x in s:
            cols[x].add(name)
    def cover(name):
        removed = []
        for x in sets[name]:
            for other in cols[x]:
                for y in sets[other]:
                    if y != x:
                        cols[y].discard(other)
            removed.append((x, cols.pop(x)))
        return removed
    def uncover(removed):                      # 外したときの逆順で戻す
        for x, col in reversed(removed):
            cols[x] = col
            for other in col:
                for y in sets[other]:
                    if y != x:
                        cols[y].add(other)
    def search(solution):
        if not cols:
            yield list(solution)
            return
        x = min(cols, key=lambda c: len(cols[c]))   # 選択肢が最も少ない列から
        for name in list(cols[x]):
            solution.append(name)
            removed = cover(name)
            yield from search(solution)
            uncover(removed)
            solution.pop()
    yield from search([])

def solve_sudoku(grid):
    """grid は 9×9、空欄は 0。完全被覆に変換して解く"""
    universe = ([("cell", r, c) for r in range(9) for c in range(9)] +
                [("row", r, d) for r in range(9) for d in range(1, 10)] +
                [("col", c, d) for c in range(9) for d in range(1, 10)] +
                [("box", b, d) for b in range(9) for d in range(1, 10)])
    sets = {}
    for r in range(9):
        for c in range(9):
            for d in range(1, 10):
                if grid[r][c] in (0, d):
                    sets[(r, c, d)] = {("cell", r, c), ("row", r, d), ("col", c, d),
                                       ("box", r // 3 * 3 + c // 3, d)}
    for sol in exact_cover(universe, sets):
        out = [[0] * 9 for _ in range(9)]
        for r, c, d in sol:
            out[r][c] = d
        return out
    return None

def next_permutation(a):
    """a を辞書順で次の順列にその場で変える。最後の順列なら False"""
    i = len(a) - 2
    while i >= 0 and a[i] >= a[i + 1]:         # 右から見て初めて下がる位置
        i -= 1
    if i < 0:
        return False
    j = len(a) - 1
    while a[j] <= a[i]:
        j -= 1
    a[i], a[j] = a[j], a[i]
    a[i + 1:] = reversed(a[i + 1:])
    return True


def n_queens_count(n):
    """N クイーンの解の個数（ビット演算のバックトラック）"""
    full = (1 << n) - 1
    def rec(cols, d1, d2):
        if cols == full:
            return 1
        total = 0
        free = full & ~(cols | d1 | d2)
        while free:
            bit = free & -free                 # 置ける一番下の位置
            free ^= bit
            total += rec(cols | bit, ((d1 | bit) << 1) & full, (d2 | bit) >> 1)
        return total
    return rec(0, 0, 0)


def reachable_values(nums):
    """与えられた数を全部 or 一部使って + - * /（割り切れるときのみ）で作れる値の集合
    途中の値は正の整数に限る（引き算は大きい方から）。部分集合ごとに作れる値を DP で求める
    （Le Compte est Bon 型）。数は6個程度まで"""
    n = len(nums)
    vals = [set() for _ in range(1 << n)]
    for i, x in enumerate(nums):
        vals[1 << i].add(x)
    for S in range(1, 1 << n):
        sub = (S - 1) & S
        while sub:
            other = S ^ sub
            if sub < other:                    # 同じ分け方を2回数えない
                for a in vals[sub]:
                    for b in vals[other]:
                        vals[S].update((a + b, a * b))
                        if a > b:
                            vals[S].add(a - b)
                        elif b > a:
                            vals[S].add(b - a)
                        if b and a % b == 0:
                            vals[S].add(a // b)
                        if a and b % a == 0:
                            vals[S].add(b // a)
            sub = (sub - 1) & S
    out = set()
    for v in vals:
        out |= v
    return out
