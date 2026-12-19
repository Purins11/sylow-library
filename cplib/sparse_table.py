"""スパーステーブル。区間min/maxをO(1)で答える。"""


class SparseTable:
    """区間最小クエリ用スパーステーブル。構築O(n log n)、クエリO(1)。"""

    def __init__(self, a):
        n = len(a)
        self.log = [0] * (n + 1)
        for i in range(2, n + 1):
            self.log[i] = self.log[i // 2] + 1
        k = self.log[n] + 1
        self.st = [list(a)]
        j = 1
        while (1 << j) <= n:
            prev = self.st[-1]
            size = 1 << (j - 1)
            self.st.append([min(prev[i], prev[i + size]) for i in range(n - (1 << j) + 1)])
            j += 1

    def query(self, l, r):
        """半開区間 [l, r) の最小値を返す。"""
        j = self.log[r - l]
        return min(self.st[j][l], self.st[j][r - (1 << j)])
