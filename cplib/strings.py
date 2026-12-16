"""文字列：アナグラム、トライ、KMP、Rabin–Karp、Manacher（本の2章）

各関数は他のモジュールに依存しないので、コンテストではこのファイルから必要な部分だけコピーして使える。
"""


def borders(s):
    """r[i] = s[:i+1] の真の境界（接頭辞かつ接尾辞）の最大長"""
    r = [0] * len(s)
    k = 0
    for i in range(1, len(s)):
        while k > 0 and s[i] != s[k]:
            k = r[k - 1]
        if s[i] == s[k]:
            k += 1
        r[i] = k
    return r

def kmp_find_all(t, s):
    """t の中の s の出現開始位置をすべて返す"""
    r = borders(s)
    res, k = [], 0
    for i, c in enumerate(t):
        while k > 0 and c != s[k]:
            k = r[k - 1]
        if c == s[k]:
            k += 1
        if k == len(s):
            res.append(i - len(s) + 1)
            k = r[k - 1]
    return res

def min_period(s):
    """s を同じ塊の繰り返しで書くときの塊の最小の長さ"""
    p = len(s) - borders(s)[-1]
    return p if len(s) % p == 0 else len(s)

def rabin_karp(t, s, base=257, mod=(1 << 61) - 1):
    """t の中の s の出現位置（ローリングハッシュ、期待 O(n+m)）"""
    n, m = len(t), len(s)
    if m > n:
        return []
    hs = ht = 0
    for i in range(m):
        hs = (hs * base + ord(s[i])) % mod
        ht = (ht * base + ord(t[i])) % mod
    top = pow(base, m - 1, mod)
    res = []
    for i in range(n - m + 1):
        if hs == ht and t[i:i + m] == s:       # 一致したら必ず実比較
            res.append(i)
        if i + m < n:
            ht = ((ht - ord(t[i]) * top) * base + ord(t[i + m])) % mod
    return res

def manacher(s):
    """最長回文部分文字列を返す"""
    t = "^#" + "#".join(s) + "#$"
    p = [0] * len(t)
    center = right = 0
    for i in range(1, len(t) - 1):
        if i < right:
            p[i] = min(right - i, p[2 * center - i])
        while t[i + p[i] + 1] == t[i - p[i] - 1]:
            p[i] += 1
        if i + p[i] > right:
            center, right = i, i + p[i]
    length, c = max((v, i) for i, v in enumerate(p))
    start = (c - length) // 2
    return s[start:start + length]

class Trie:
    """トライ木（辞書の木）。add と contains"""
    def __init__(self):
        self.root = {}
    def add(self, word):
        node = self.root
        for c in word:
            node = node.setdefault(c, {})
        node["$"] = True
    def contains(self, word):
        node = self.root
        for c in word:
            if c not in node:
                return False
            node = node[c]
        return "$" in node

def group_anagrams(words):
    """互いにアナグラムな単語のグループ（2語以上のもの）"""
    groups = {}
    for w in words:
        groups.setdefault("".join(sorted(w)), []).append(w)
    return [g for g in groups.values() if len(g) > 1]


def is_rotation(s, t):
    """t が s の回転（s を途中で切って前後を入れ替えたもの）か"""
    return len(s) == len(t) and bool(kmp_find_all(s + s, t)) if t else len(s) == 0


def longest_common_substring(s, t):
    """最長共通部分文字列の長さ：長さを二分探索し、各長さはハッシュの集合で判定 O(n log n) 期待"""
    base, mod = 911382323, (1 << 61) - 1
    def hashes(u, L):
        h, top, res = 0, pow(base, L, mod), set()
        for i, c in enumerate(u):
            h = (h * base + ord(c)) % mod
            if i >= L:
                h = (h - ord(u[i - L]) * top) % mod
            if i >= L - 1:
                res.add(h)
        return res
    lo, hi = 0, min(len(s), len(t))
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if hashes(s, mid) & hashes(t, mid):
            lo = mid
        else:
            hi = mid - 1
    return lo
