"""数と行列：拡張ユークリッド、逆元、二項係数、行列累乗、篩、式の評価、ガウス消去、行列連鎖（本の14章）

各関数は他のモジュールに依存しないので、コンテストではこのファイルから必要な部分だけコピーして使える。
"""
import re


def ext_gcd(a, b):
    """(g, x, y) で a*x + b*y = g = gcd(a, b)"""
    if b == 0:
        return a, 1, 0
    g, x, y = ext_gcd(b, a % b)
    return g, y, x - (a // b) * y

def mod_inverse(a, m):
    """a の mod m での逆元（gcd(a, m) = 1 のとき）"""
    g, x, _ = ext_gcd(a, m)
    if g != 1:
        raise ValueError("逆元なし")
    return x % m          # Python 3.8 以降は pow(a, -1, m) でもよい

def make_comb(N, p):
    """n ≤ N の C(n, k) mod p（p は素数）を O(1) で返す関数を作る"""
    fact = [1] * (N + 1)
    for i in range(1, N + 1):
        fact[i] = fact[i - 1] * i % p
    inv = [1] * (N + 1)
    inv[N] = pow(fact[N], p - 2, p)            # フェルマーの小定理
    for i in range(N, 0, -1):
        inv[i - 1] = inv[i] * i % p
    def comb(n, k):
        if k < 0 or k > n:
            return 0
        return fact[n] * inv[k] % p * inv[n - k] % p
    return comb

def mat_mul(A, B, mod):
    """行列の積 mod mod"""
    return [[sum(a * b for a, b in zip(row, col)) % mod for col in zip(*B)] for row in A]

def mat_pow(A, e, mod):
    """行列の e 乗 mod mod（二乗の繰り返し）"""
    n = len(A)
    R = [[int(i == j) for j in range(n)] for i in range(n)]
    while e:
        if e & 1:
            R = mat_mul(R, A, mod)
        A = mat_mul(A, A, mod)
        e >>= 1
    return R

def fib(n, mod=10**9 + 7):
    """フィボナッチ数 F(n) mod mod（行列累乗で O(log n)）"""
    return mat_pow([[1, 1], [1, 0]], n, mod)[0][1]

def sieve(n):
    """n 未満の素数"""
    is_p = bytearray([1]) * n
    is_p[:2] = b"\x00\x00"[:min(2, n)]
    for i in range(2, int(n ** 0.5) + 1):
        if is_p[i]:
            is_p[i*i::i] = bytearray(len(range(i*i, n, i)))
    return [i for i in range(n) if is_p[i]]

def evaluate(expr):
    """+ - * / と括弧の整数式（/ は切り捨て）を 2 本のスタックで評価"""
    tokens = re.findall(r"\d+|[-+*/()]", expr)
    prec = {"+": 1, "-": 1, "*": 2, "/": 2}
    vals, ops = [], []
    def apply():
        op = ops.pop(); b = vals.pop(); a = vals.pop()
        vals.append(a + b if op == "+" else a - b if op == "-" else a * b if op == "*" else a // b)
    prev = None
    for tok in tokens:
        if tok.isdigit():
            vals.append(int(tok))
        elif tok == "(":
            ops.append(tok)
        elif tok == ")":
            while ops[-1] != "(":
                apply()
            ops.pop()
        else:
            if tok == "-" and (prev is None or prev in prec or prev == "("):
                vals.append(0)                 # 単項マイナスは 0 - x として扱う
            while ops and ops[-1] != "(" and prec[ops[-1]] >= prec[tok]:
                apply()
            ops.append(tok)
        prev = tok
    while ops:
        apply()
    return vals[0]

def gauss_jordan(A, b, eps=1e-9):
    """Ax = b を解く。解なしは None、不定なら一つの解"""
    n, m = len(A), len(A[0])
    M = [list(map(float, A[i])) + [float(b[i])] for i in range(n)]
    where = [-1] * m
    row = 0
    for col in range(m):
        piv = max(range(row, n), key=lambda r: abs(M[r][col]), default=None)
        if piv is None or abs(M[piv][col]) < eps:
            continue
        M[row], M[piv] = M[piv], M[row]        # 絶対値最大の行をピボットに
        where[col] = row
        for r in range(n):
            if r != row:
                f = M[r][col] / M[row][col]
                M[r] = [x - f * y for x, y in zip(M[r], M[row])]
        row += 1
        if row == n:
            break
    x = [M[where[c]][m] / M[where[c]][c] if where[c] != -1 else 0.0 for c in range(m)]
    for r in range(n):
        if abs(sum(M[r][c] * x[c] for c in range(m)) - M[r][m]) > 1e-6:
            return None
    return x

def matrix_chain(dims):
    """行列 i のサイズ dims[i] × dims[i+1]。最小の掛け算回数（区間 DP）"""
    n = len(dims) - 1
    dp = [[0] * n for _ in range(n)]
    for length in range(2, n + 1):
        for i in range(n - length + 1):
            j = i + length - 1
            dp[i][j] = min(dp[i][k] + dp[k+1][j] + dims[i] * dims[k+1] * dims[j+1]
                           for k in range(i, j))
    return dp[0][n - 1]


def is_prime(n):
    """Miller–Rabin（2^64 未満で決定的）"""
    if n < 2:
        return False
    small = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37)
    for p in small:
        if n % p == 0:
            return n == p
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2; s += 1
    for a in small:
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def factorize(n):
    """試し割りによる素因数分解 {素数: 指数}。n ≤ 10^12 程度まで"""
    res, p = {}, 2
    while p * p <= n:
        while n % p == 0:
            res[p] = res.get(p, 0) + 1
            n //= p
        p += 1 if p == 2 else 2
    if n > 1:
        res[n] = res.get(n, 0) + 1
    return res


def crt(r1, m1, r2, m2):
    """x ≡ r1 (mod m1)、x ≡ r2 (mod m2) を満たす (x, lcm)。解なしは None"""
    g, p, _ = ext_gcd(m1, m2)
    if (r2 - r1) % g:
        return None
    lcm = m1 // g * m2
    x = (r1 + (r2 - r1) // g * p % (m2 // g) * m1) % lcm
    return x, lcm


def binomial_small(n, k):
    """mod なしの二項係数（パスカルの三角形の1行分）"""
    row = [1] * (k + 1)
    for i in range(1, k + 1):
        row[i] = row[i - 1] * (n - i + 1) // i
    return row[k] if 0 <= k <= n else 0
