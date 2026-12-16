"""区間：和集合、点被覆、区間木（本の5章）

各関数は他のモジュールに依存しないので、コンテストではこのファイルから必要な部分だけコピーして使える。
"""


def union_intervals(intervals):
    """半開区間 [l, r) のリストを、重ならない区間の和集合にまとめる"""
    res = []
    for l, r in sorted(intervals):
        if res and l <= res[-1][1]:
            res[-1][1] = max(res[-1][1], r)
        else:
            res.append([l, r])
    return [tuple(x) for x in res]

def point_cover(intervals):
    """閉区間 [l, r] すべてに1点以上入る最小の点集合（右端ソートの貪欲）"""
    points = []
    for l, r in sorted(intervals, key=lambda iv: iv[1]):
        if not points or points[-1] < l:
            points.append(r)
    return points


class IntervalTree:
    """半開区間 [l, h) を保存し、点 p を含む区間をすべて返す。
    構築 O(n log n)、質問 O(log n + 答えの数)"""
    def __init__(self, intervals):
        self.root = self._build(sorted(intervals))

    def _build(self, ivs):
        if not ivs:
            return None
        ends = sorted(x for iv in ivs for x in iv)
        center = ends[len(ends) // 2]
        left = [iv for iv in ivs if iv[1] <= center]
        right = [iv for iv in ivs if iv[0] > center]
        mid = [iv for iv in ivs if iv[0] <= center < iv[1]]
        if not mid and (not left or not right):    # 偏りすぎたら中心の取り方を変える
            center = ivs[len(ivs) // 2][0]
            left = [iv for iv in ivs if iv[1] <= center]
            right = [iv for iv in ivs if iv[0] > center]
            mid = [iv for iv in ivs if iv[0] <= center < iv[1]]
        by_low = sorted(mid)
        by_high = sorted(mid, key=lambda iv: -iv[1])
        return (center, by_low, by_high, self._build(left), self._build(right))

    def query(self, p):
        res, node = [], self.root
        while node:
            center, by_low, by_high, left, right = node
            if p < center:                     # 中心を含む区間のうち左端が p 以下のもの
                for iv in by_low:
                    if iv[0] > p:
                        break
                    res.append(iv)
                node = left
            else:                              # 中心を含む区間のうち右端が p より大きいもの
                for iv in by_high:
                    if iv[1] <= p:
                        break
                    res.append(iv)
                node = right
        return res


def max_disjoint_intervals(intervals):
    """重ならない（半開）区間を最大個数選ぶ：右端の早い順の貪欲"""
    chosen, end = [], float("-inf")
    for l, r in sorted(intervals, key=lambda iv: iv[1]):
        if l >= end:
            chosen.append((l, r))
            end = r
    return chosen
