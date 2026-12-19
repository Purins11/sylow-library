"""スライド最小値・最大値（本にない追加分）"""
from collections import deque


def sliding_min(a, k):
    """長さ k の窓の最小値を、左の窓から順に返す（長さ n - k + 1）。O(n)"""
    res = []
    dq = deque()                                # 添字。値が小さい順に並ぶ
    for i, x in enumerate(a):
        while dq and a[dq[-1]] >= x:
            dq.pop()
        dq.append(i)
        if dq[0] <= i - k:
            dq.popleft()
        if i >= k - 1:
            res.append(a[dq[0]])
    return res


def sliding_max(a, k):
    """長さ k の窓の最大値を、左の窓から順に返す（長さ n - k + 1）。O(n)"""
    res = []
    dq = deque()                                # 添字。値が大きい順に並ぶ
    for i, x in enumerate(a):
        while dq and a[dq[-1]] <= x:
            dq.pop()
        dq.append(i)
        if dq[0] <= i - k:
            dq.popleft()
        if i >= k - 1:
            res.append(a[dq[0]])
    return res
