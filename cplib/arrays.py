"""配列：累積和、最大部分配列和、BIT、セグメント木、尺取り（本の4章）

各関数は他のモジュールに依存しないので、コンテストではこのファイルから必要な部分だけコピーして使える。
"""
import heapq
from collections import Counter


def merge_k(lists):
    """k 本のソート済み列を1本にまとめる O(n log k)"""
    return list(heapq.merge(*lists))

def prefix_sums(a):
    """累積和。[i, j) の和は s[j] - s[i]"""
    s = [0]
    for v in a:
        s.append(s[-1] + v)
    return s                                  # [i, j) の和 = s[j] - s[i]

def max_subarray(a):
    """和が最大の連続部分配列の和 O(n)（Kadane）"""
    best = cur = a[0]
    for v in a[1:]:
        cur = max(v, cur + v)
        best = max(best, cur)
    return best

class Fenwick:                                # 1-indexed
    """Fenwick 木（BIT）：1点加算と区間和を O(log n)。添字は1始まり"""
    def __init__(self, n):
        self.n = n
        self.t = [0] * (n + 1)
    def add(self, i, v):
        while i <= self.n:
            self.t[i] += v
            i += i & -i
    def prefix(self, i):                      # a[1] + ... + a[i]
        s = 0
        while i > 0:
            s += self.t[i]
            i -= i & -i
        return s
    def range_sum(self, l, r):                # a[l] + ... + a[r]
        return self.prefix(r) - self.prefix(l - 1)

class SegTreeMin:
    """セグメント木：1点更新と区間最小を O(log n)"""
    def __init__(self, a):
        self.size = 1
        while self.size < len(a):
            self.size *= 2
        self.t = [float("inf")] * (2 * self.size)
        self.t[self.size:self.size + len(a)] = a
        for i in range(self.size - 1, 0, -1):
            self.t[i] = min(self.t[2*i], self.t[2*i+1])
    def update(self, i, v):
        i += self.size
        self.t[i] = v
        while i > 1:
            i //= 2
            self.t[i] = min(self.t[2*i], self.t[2*i+1])
    def query(self, l, r):                    # [l, r) の最小
        res = float("inf")
        l += self.size; r += self.size
        while l < r:
            if l & 1:
                res = min(res, self.t[l]); l += 1
            if r & 1:
                r -= 1; res = min(res, self.t[r])
            l //= 2; r //= 2
        return res

def windows_k_distinct(x, k):
    """ちょうど k 種類を含む極大な区間 [i, j) をすべて返す"""
    res, cnt, i = [], Counter(), 0
    n = len(x)
    for j in range(n):
        cnt[x[j]] += 1
        while len(cnt) > k:                   # 種類が多すぎたら左端を縮める
            cnt[x[i]] -= 1
            if cnt[x[i]] == 0:
                del cnt[x[i]]
            i += 1
        if len(cnt) == k and (j + 1 == n or (x[j+1] not in cnt)):
            res.append((i, j + 1))
    return res


class LazySegTreeAddMin:
    """区間に一様に加算、区間の最小値を取得。どちらも O(log n)"""
    def __init__(self, a):
        self.n = len(a)
        self.size = 1
        while self.size < self.n:
            self.size *= 2
        self.mn = [float("inf")] * (2 * self.size)
        self.lazy = [0] * (2 * self.size)      # 子にまだ配っていない加算量
        self.mn[self.size:self.size + self.n] = a
        for i in range(self.size - 1, 0, -1):
            self.mn[i] = min(self.mn[2 * i], self.mn[2 * i + 1])

    def _add(self, node, lo, hi, l, r, v):
        if r <= lo or hi <= l:
            return
        if l <= lo and hi <= r:
            self.mn[node] += v
            self.lazy[node] += v
            return
        mid = (lo + hi) // 2
        self._add(2 * node, lo, mid, l, r, v)
        self._add(2 * node + 1, mid, hi, l, r, v)
        self.mn[node] = min(self.mn[2 * node], self.mn[2 * node + 1]) + self.lazy[node]

    def _min(self, node, lo, hi, l, r):
        if r <= lo or hi <= l:
            return float("inf")
        if l <= lo and hi <= r:
            return self.mn[node]
        mid = (lo + hi) // 2
        return min(self._min(2 * node, lo, mid, l, r),
                   self._min(2 * node + 1, mid, hi, l, r)) + self.lazy[node]

    def add(self, l, r, v):                    # [l, r) に v を加える
        self._add(1, 0, self.size, l, r, v)

    def query(self, l, r):                     # [l, r) の最小
        return self._min(1, 0, self.size, l, r)


def has_duplicate_queries(t, queries):
    """各質問 [i, j) に同じ値が2回以上あるか。前処理 O(n)、質問 O(1)"""
    last, q, best = {}, [], -1
    for j, x in enumerate(t):
        best = max(best, last.get(x, -1))      # 区間の右端が j のとき、重複の左端の最大
        last[x] = j
        q.append(best)
    return [j > i and q[j - 1] >= i for i, j in queries]
