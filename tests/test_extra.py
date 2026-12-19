import sys, pathlib, random, itertools, math
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from cplib.basics import *
from cplib.strings import *
from cplib.sequences import *
from cplib.arrays import *
from cplib.intervals import *
from cplib.graphs import *
from cplib.cycles import *
from cplib.shortest_paths import *
from cplib.flows import *
from cplib.trees import *
from cplib.knapsack import *
from cplib.geometry import *
from cplib.rectangles import *
from cplib.numbers import *
from cplib.search import *
from cplib.run_length import *
from cplib.sparse_table import *
from cplib.compress import *
from cplib.cumulative import *
from cplib.sliding_window import *
from cplib.divisors import *
from cplib.weighted_union_find import *
from cplib.rerooting import *
from collections import deque as _dq
from fractions import Fraction
R = random.Random(1)

# run_length（本にない追加分）
assert run_length_encode("") == [] and run_length_decode([]) == ""
assert run_length_encode("aaabccdd") == [("a", 3), ("b", 1), ("c", 2), ("d", 2)]
assert run_length_encode([1, 1, 2]) == [(1, 2), (2, 1)]
for _ in range(300):
    s = "".join(R.choice("abc") for _ in range(R.randint(0, 15)))
    enc = run_length_encode(s)
    assert run_length_decode(enc) == s
    assert all(c > 0 for _, c in enc) and all(x != y for (x, _), (y, _) in zip(enc, enc[1:]))
# sparse_table（本にない追加分）
for _ in range(200):
    n = R.randint(1, 30); a = [R.randint(-50, 50) for _ in range(n)]; st = SparseTable(a)
    for l in range(n):
        for r in range(l + 1, n + 1):
            assert st.query(l, r) == min(a[l:r])
# compress（本にない追加分）
assert compress([]) == ([], []) and inversion_count([]) == 0
assert compress([100, 5, 100, 7]) == ([2, 0, 2, 1], [5, 7, 100])
for _ in range(300):
    a = [R.randint(-10**9, 10**9) if R.random() < 0.3 else R.randint(0, 5) for _ in range(R.randint(1, 25))]
    c, vals = compress(a)
    assert [vals[i] for i in c] == a and vals == sorted(set(a))
    assert all((c[i] < c[j]) == (a[i] < a[j]) for i in range(len(a)) for j in range(len(a)))
    assert inversion_count(a) == sum(1 for i in range(len(a)) for j in range(i + 1, len(a)) if a[i] > a[j])
# cumulative（本にない追加分）
assert PrefixSum2D([]).sum(0, 0, 0, 0) == 0 and imos_1d(0, []) == [] and imos_2d(0, 0, []) == []
for _ in range(100):
    h, w = R.randint(1, 7), R.randint(1, 7)
    g = [[R.randint(-9, 9) for _ in range(w)] for _ in range(h)]
    ps = PrefixSum2D(g)
    for r1 in range(h + 1):
        for r2 in range(r1, h + 1):
            for c1 in range(w + 1):
                for c2 in range(c1, w + 1):
                    assert ps.sum(r1, c1, r2, c2) == sum(g[i][j] for i in range(r1, r2) for j in range(c1, c2))
    n = R.randint(1, 12); adds = []
    for _ in range(R.randint(0, 8)):
        l = R.randint(0, n); r = R.randint(l, n); adds.append((l, r, R.randint(-5, 5)))
    assert imos_1d(n, adds) == [sum(v for l, r, v in adds if l <= i < r) for i in range(n)]
    adds2 = []
    for _ in range(R.randint(0, 8)):
        r1 = R.randint(0, h); r2 = R.randint(r1, h); c1 = R.randint(0, w); c2 = R.randint(c1, w)
        adds2.append((r1, c1, r2, c2, R.randint(-5, 5)))
    assert imos_2d(h, w, adds2) == [[sum(v for r1, c1, r2, c2, v in adds2 if r1 <= i < r2 and c1 <= j < c2) for j in range(w)] for i in range(h)]
# sliding_window（本にない追加分）
for _ in range(300):
    a = [R.randint(-9, 9) for _ in range(R.randint(1, 20))]; k = R.randint(1, len(a))
    assert sliding_min(a, k) == [min(a[i:i + k]) for i in range(len(a) - k + 1)]
    assert sliding_max(a, k) == [max(a[i:i + k]) for i in range(len(a) - k + 1)]
# divisors（本にない追加分）
assert divisors(1) == [1] and divisors(36) == [1, 2, 3, 4, 6, 9, 12, 18, 36] and divisors(97) == [1, 97]
tbl = divisors_table(300)
assert tbl[0] == []
for x in range(1, 301):
    assert divisors(x) == [d for d in range(1, x + 1) if x % d == 0] == tbl[x]
assert len(divisors(735134400)) == 1344
# weighted_union_find（本にない追加分）：中身を書き換えるだけの素朴な版と比べる
for _ in range(200):
    n = R.randint(1, 10); wu = WeightedUnionFind(n); comp = list(range(n)); pot = [0] * n
    for _ in range(30):
        x, y = R.randint(0, n - 1), R.randint(0, n - 1)
        if R.random() < 0.6:
            if comp[x] == comp[y]:
                w = pot[y] - pot[x] + (0 if R.random() < 0.5 else R.choice([-1, 1]))
                assert wu.merge(x, y, w) == (w == pot[y] - pot[x])
            else:
                w = R.randint(-5, 5); assert wu.merge(x, y, w)
                cy, shift = comp[y], pot[x] + w - pot[y]
                for z in range(n):
                    if comp[z] == cy: comp[z] = comp[x]; pot[z] += shift
        else:
            assert wu.same(x, y) == (comp[x] == comp[y])
            assert wu.diff(x, y) == (pot[y] - pot[x] if comp[x] == comp[y] else None)
# rerooting（本にない追加分）：各頂点から BFS した結果と比べる
assert rerooting([], max, -1, lambda x, v: x + 1) == []
assert rerooting([[]], max, -1, lambda x, v: x + 1) == [0]
for _ in range(200):
    n = R.randint(1, 15); tree = [[] for _ in range(n)]
    for v in range(1, n):
        p = R.randint(0, v - 1); tree[p].append(v); tree[v].append(p)
    perm = list(range(n)); R.shuffle(perm)                 # 頂点の番号を混ぜる
    t2 = [[] for _ in range(n)]
    for v in range(n):
        for u in tree[v]: t2[perm[v]].append(perm[u])
    def bfs_dist(s):
        d = [-1] * n; d[s] = 0; q = _dq([s])
        while q:
            v = q.popleft()
            for u in t2[v]:
                if d[u] < 0: d[u] = d[v] + 1; q.append(u)
        return d
    far = rerooting(t2, max, -1, lambda x, v: x + 1)
    tot = rerooting(t2, lambda a, b: (a[0] + b[0], a[1] + b[1]), (0, 0), lambda x, v: (x[0] + 1, x[1] + x[0]))
    for s in range(n):
        d = bfs_dist(s)
        assert far[s] == max(d) and tot[s][1] == sum(d)
# basics
assert abs(float_bisect(0, 2, lambda x: x * x >= 2) - math.sqrt(2)) < 1e-9
# strings
assert is_rotation("abcde", "cdeab") and not is_rotation("abcde", "abced") and is_rotation("", "")
for _ in range(200):
    s = "".join(R.choice("ab") for _ in range(R.randint(1, 12)))
    t = "".join(R.choice("ab") for _ in range(R.randint(1, 12)))
    bf = max((L for L in range(min(len(s), len(t)) + 1) if any(s[i:i+L] in t for i in range(len(s) - L + 1))), default=0)
    assert longest_common_substring(s, t) == bf
# sequences
for _ in range(200):
    a = [R.randint(0, 9) for _ in range(R.randint(1, 10))]
    seq = lis_sequence(a)
    assert len(seq) == lis_length(a) and all(x < y for x, y in zip(seq, seq[1:]))
    it = iter(a); assert all(x in it for x in seq)
assert grid_max_path([[1, 2, 3], [4, 5, 6]]) == 16
# arrays
for _ in range(100):
    n = R.randint(1, 20); a = [R.randint(-9, 9) for _ in range(n)]; st = LazySegTreeAddMin(a)
    for _ in range(20):
        l = R.randint(0, n - 1); r = R.randint(l + 1, n)
        if R.random() < .5:
            v = R.randint(-5, 5); st.add(l, r, v)
            for i in range(l, r): a[i] += v
        else:
            assert st.query(l, r) == min(a[l:r])
for _ in range(100):
    t = [R.randint(0, 5) for _ in range(R.randint(1, 15))]
    qs = [(i, j) for i in range(len(t)) for j in range(i + 1, len(t) + 1)]
    assert has_duplicate_queries(t, qs) == [len(set(t[i:j])) < j - i for i, j in qs]
# intervals
for _ in range(200):
    ivs = []
    for _ in range(R.randint(0, 15)):
        l = R.randint(0, 20); ivs.append((l, l + R.randint(1, 8)))
    T = IntervalTree(ivs)
    for p in range(-1, 30):
        assert sorted(T.query(p)) == sorted(iv for iv in ivs if iv[0] <= p < iv[1])
    ch = max_disjoint_intervals(ivs)
    best = 0
    for k in range(len(ivs), 0, -1):
        if len(ivs) > 10: break
        if any(all(a[1] <= b[0] for a, b in zip(c, c[1:])) for c in itertools.combinations(sorted(ivs, key=lambda x: x[1]), k)):
            best = k; break
    if len(ivs) <= 10: assert len(ch) == best
# graphs
comp, c = connected_components(5, [(0, 1), (3, 4)]); assert c == 3 and comp[0] == comp[1] and comp[3] == comp[4]
g = ["S.#", ".##", "..."]; d = grid_bfs(g, (0, 0)); assert d[2][2] == 4 and d[0][2] == -1
# cycles
for _ in range(100):
    n = R.randint(1, 5)
    E = [(R.randrange(n), R.randrange(n), R.randint(-5, 5)) for _ in range(R.randint(0, 7))]
    # brute force over simple cycles
    best = None
    G = {}
    for u, v, w in E: G.setdefault(u, []).append((v, w))
    def dfs(start, u, visited, tot, ln):
        global best
        for v, w in G.get(u, []):
            if v == start:
                m = Fraction(tot + w, ln + 1)
                if best is None or m < best: best = m
            elif v not in visited and v > start:
                dfs(start, v, visited | {v}, tot + w, ln + 1)
    for s in range(n): dfs(s, s, {s}, 0, 0)
    r = min_mean_cycle(n, E)
    if best is None: assert r is None
    else: assert abs(r - float(best)) < 1e-9, (n, E, r, best)
    graph = [[] for _ in range(n)]
    for u, v, w in E: graph[u].append(v)
    assert has_cycle_directed(graph) == (best is not None)
# shortest paths
for _ in range(100):
    n = R.randint(1, 7)
    gr = [[(R.randrange(n), R.randint(0, 9)) for _ in range(R.randint(0, 3))] for _ in range(n)]
    s, t = R.randrange(n), R.randrange(n)
    d, path = dijkstra_with_path(gr, s, t)
    assert d == dijkstra(gr, s)[t]
    if path:
        assert path[0] == s and path[-1] == t
        assert sum(min(w for v, w in gr[a] if v == b) for a, b in zip(path, path[1:])) == d
    # DAG
    E = [(u, v, R.randint(-5, 5)) for u in range(n) for v in range(u + 1, n) if R.random() < .4]
    assert dag_shortest(n, E, 0) == bellman_ford(n, E, 0)
    # bottleneck vs brute (minimise max over paths) via thresholds
    bn = bottleneck_path(gr, s)
    for v in range(n):
        if v == s: continue
        ws = sorted({w for u in range(n) for _, w in gr[u]})
        ans = float("inf")
        for th in ws:
            sub = [[x for x, w in gr[u] if w <= th] for u in range(n)]
            if bfs(sub, s)[0][v] != -1: ans = th; break
        assert bn[v] == ans
# flows
for _ in range(100):
    n = R.randint(1, 7)
    order = list(range(n)); R.shuffle(order)
    rel = {(a, b) for a in range(n) for b in range(n) if a != b and R.random() < .3 and order.index(a) < order.index(b)}
    changed = True                               # transitive closure
    while changed:
        changed = False
        for (a, b) in list(rel):
            for (c, d) in list(rel):
                if b == c and (a, d) not in rel: rel.add((a, d)); changed = True
    anti = max(len(S) for k in range(n + 1) for S in itertools.combinations(range(n), k)
               if all((a, b) not in rel and (b, a) not in rel for a in S for b in S if a != b))
    assert min_chain_cover(n, rel) == anti
assert edge_disjoint_paths(4, [(0, 1), (0, 2), (1, 3), (2, 3), (1, 2)], 0, 3) == 2
# trees
for _ in range(100):
    freq = {chr(97 + i): R.randint(1, 20) for i in range(R.randint(1, 8))}
    codes = huffman_codes(freq)
    cs = list(codes.values())
    assert all(not b.startswith(a) for a in cs for b in cs if a != b)
    if len(freq) > 1: assert sum(freq[k] * len(v) for k, v in codes.items()) == huffman_cost(list(freq.values()))
wt = [[(1, 3), (2, 1)], [(0, 3), (3, 4)], [(0, 1)], [(1, 4)]]
assert weighted_tree_diameter(wt) == 8
# knapsack
assert count_change([1, 2, 5], 5) == 4
for _ in range(30):
    a, b, c, d = ([R.randint(-5, 5) for _ in range(R.randint(1, 5))] for _ in range(4))
    assert four_sum_zero_count(a, b, c, d) == sum(1 for w in a for x in b for y in c for z in d if w + x + y + z == 0)
# geometry
sq = [(0, 0), (4, 0), (4, 4), (0, 4)]
assert point_in_polygon((2, 2), sq) == 1 and point_in_polygon((4, 2), sq) == 0 and point_in_polygon((5, 2), sq) == -1
poly = [(0, 0), (6, 0), (6, 6), (3, 2), (0, 6)]
for x in range(-1, 8):
    for y in range(-1, 8):
        r = point_in_polygon((x, y), poly)
        assert r == point_in_polygon((x, y), poly[::-1])
I, B = lattice_points(poly)
assert sum(point_in_polygon((x, y), poly) == 1 for x in range(7) for y in range(7)) == I
assert sum(point_in_polygon((x, y), poly) == 0 for x in range(7) for y in range(7)) == B
assert segments_intersect((0, 0), (2, 2), (0, 2), (2, 0)) and not segments_intersect((0, 0), (1, 1), (2, 2), (3, 3))
assert segments_intersect((0, 0), (2, 2), (1, 1), (3, 3)) and segments_intersect((0, 0), (2, 0), (2, 0), (2, 5))
# rectangles
assert count_rectangles([(0, 0), (1, 0), (0, 1), (1, 1)]) == 1
assert count_rectangles([(0, 0), (1, 1), (2, 0), (1, -1)]) == 1
pts = [(x, y) for x in range(3) for y in range(3)]
def bf_rect(P):
    cnt = 0
    # direct check: 4 points form a rectangle iff some pairing gives equal-midpoint equal-length diagonals
    for q in itertools.combinations(P, 4):
        ok = False
        for (p1, p2), (p3, p4) in [((q[0], q[1]), (q[2], q[3])), ((q[0], q[2]), (q[1], q[3])), ((q[0], q[3]), (q[1], q[2]))]:
            if p1[0]+p2[0]==p3[0]+p4[0] and p1[1]+p2[1]==p3[1]+p4[1] and (p1[0]-p2[0])**2+(p1[1]-p2[1])**2==(p3[0]-p4[0])**2+(p3[1]-p4[1])**2:
                ok = True
        cnt += ok
    return cnt
assert count_rectangles(pts) == bf_rect(pts) == 10
# numbers
small_primes = set(sieve(10000))
assert all(is_prime(n) == (n in small_primes) for n in range(10000))
assert is_prime(1_000_000_007) and not is_prime(1_000_000_007 * 998_244_353) and is_prime(2**61 - 1)
for n in [1, 2, 12, 97, 360, 999_999_937 * 2]:
    f = factorize(n); assert math.prod(p ** e for p, e in f.items()) == n and all(is_prime(p) for p in f)
for _ in range(200):
    m1, m2 = R.randint(1, 30), R.randint(1, 30); r1, r2 = R.randrange(m1), R.randrange(m2)
    res = crt(r1, m1, r2, m2)
    sols = [x for x in range(m1 * m2) if x % m1 == r1 and x % m2 == r2]
    if res is None: assert not sols
    else: assert res[0] == sols[0] and res[1] == math.lcm(m1, m2)
assert all(binomial_small(n, k) == math.comb(n, k) for n in range(15) for k in range(n + 1))
# search
assert [n_queens_count(n) for n in range(1, 9)] == [1, 0, 0, 2, 10, 4, 40, 92]
v = reachable_values([1, 2, 3]); assert {1, 5, 6, 7, 9} <= v and 0 not in v
assert reachable_values([4, 5]) == {4, 5, 9, 20, 1}
print("ok")
