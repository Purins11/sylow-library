"""約数の列挙（本にない追加分）"""


def divisors(n):
    """n の約数を小さい順にすべて返す。O(√n)"""
    small, large = [], []
    i = 1
    while i * i <= n:
        if n % i == 0:
            small.append(i)
            if i != n // i:
                large.append(n // i)
        i += 1
    return small + large[::-1]


def divisors_table(n):
    """0..n の約数の表：d[x] が x の約数（小さい順）。d[0] は空。O(n log n)"""
    d = [[] for _ in range(n + 1)]
    for i in range(1, n + 1):
        for j in range(i, n + 1, i):
            d[j].append(i)
    return d
