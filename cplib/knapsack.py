"""集合：ナップサック、両替、部分和、半分全列挙、3-sum（本の11章）

各関数は他のモジュールに依存しないので、コンテストではこのファイルから必要な部分だけコピーして使える。
"""
from bisect import bisect_left


def knapsack01(items, C):
    """items = [(重さ, 価値)]。容量 C 以内の最大価値"""
    dp = [0] * (C + 1)
    for w, v in items:
        for c in range(C, w - 1, -1):          # 大きい方から（同じ品物を2回使わない）
            dp[c] = max(dp[c], dp[c - w] + v)
    return dp[C]

def min_coins(coins, R):
    """金額 R を作る最少枚数（各硬貨は何枚でも）。作れなければ -1"""
    INF = float("inf")
    dp = [0] + [INF] * R
    for c in coins:
        for x in range(c, R + 1):              # 小さい方から（何枚でも使える）
            dp[x] = min(dp[x], dp[x - c] + 1)
    return dp[R] if dp[R] < INF else -1

def subset_sum(a, R):
    """部分集合の和をちょうど R にできるか（整数をビット列として使う）"""
    reach = 1                                  # ビット x が立つ = 和 x が作れる
    mask = (1 << (R + 1)) - 1
    for v in a:
        reach = (reach | (reach << v)) & mask
    return bool(reach >> R & 1)

def subset_sum_mitm(a, R):
    """半分全列挙。n ≤ 40 程度、値が大きくても使える"""
    def all_sums(part):
        sums = [0]
        for v in part:
            sums += [s + v for s in sums]
        return sums
    left = all_sums(a[:len(a) // 2])
    right = sorted(all_sums(a[len(a) // 2:]))
    for s in left:
        i = bisect_left(right, R - s)
        if i < len(right) and right[i] == R - s:
            return True
    return False

def three_sum_zero(a):
    """和が 0 になる3要素を1組返す（なければ None）O(n^2)"""
    a = sorted(a)
    n = len(a)
    for i in range(n):
        lo, hi = i + 1, n - 1
        while lo < hi:                         # 二つのポインタ
            s = a[i] + a[lo] + a[hi]
            if s == 0:
                return a[i], a[lo], a[hi]
            if s < 0:
                lo += 1
            else:
                hi -= 1
    return None


def count_change(coins, R, mod=None):
    """金額 R を作る硬貨の組み合わせの数（順番は区別しない）"""
    dp = [1] + [0] * R
    for c in coins:
        for x in range(c, R + 1):
            dp[x] += dp[x - c]
            if mod:
                dp[x] %= mod
    return dp[R]


def four_sum_zero_count(a, b, c, d):
    """a, b, c, d から1つずつ選んで和が0になる組の数 O(n^2)（半分ずつの和を突き合わせる）"""
    from collections import Counter
    left = Counter(x + y for x in a for y in b)
    return sum(left[-(x + y)] for x in c for y in d)
