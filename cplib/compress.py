"""座標圧縮と転倒数（本にない追加分）"""


def compress(a):
    """座標圧縮。値を 0 始まりの順位に置き換えたリストと、順位→元の値の表を返す"""
    vals = sorted(set(a))
    rank = {v: i for i, v in enumerate(vals)}
    return [rank[x] for x in a], vals


def inversion_count(a):
    """転倒数：i < j かつ a[i] > a[j] となる組の数。値は大きくてもよい（中で圧縮する）"""
    vals = sorted(set(a))
    rank = {v: i + 1 for i, v in enumerate(vals)}
    m = len(vals)
    bit = [0] * (m + 1)
    res = 0
    for j, x in enumerate(a):
        r = rank[x]
        i, s = r, 0                    # これまでに出た x 以下の個数
        while i > 0:
            s += bit[i]
            i -= i & -i
        res += j - s
        i = r
        while i <= m:
            bit[i] += 1
            i += i & -i
    return res
