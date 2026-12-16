import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from cplib.basics import *; from cplib.strings import *; from cplib.sequences import *; from cplib.arrays import *
import random
uf=UnionFind(5); uf.union(0,1); uf.union(3,4); assert uf.find(1)==uf.find(0) and uf.find(2)!=uf.find(3)
assert first_true(0,100,lambda x:x*x>=50)==8
assert sorted(subsets(0b101))==[0,1,4,5]
assert borders("abacaba")==[0,0,1,0,1,2,3]
assert kmp_find_all("abababa","aba")==[0,2,4]
assert rabin_karp("abababa","aba")==[0,2,4]
assert min_period("abcabcabc")==3 and min_period("abcab")==5
assert manacher("forgeeksskeegfor")=="geeksskeeg" and manacher("abacd")=="aba"
tr=Trie(); tr.add("cat"); assert tr.contains("cat") and not tr.contains("ca")
assert group_anagrams(["listen","silent","abc","enlist"])==[["listen","silent","enlist"]]
assert edit_distance("kitten","sitting")==3
assert "".join(lcs("ABCBDAB","BDCABA")) in ("BCBA","BDAB","BCAB")
assert lis_length([10,9,2,5,3,7,101,18])==4 and lis_length([1,1,1],strict=False)==3
assert first_player_wins(4,[1,2,3])==False and first_player_wins(5,[1,2,3])
assert merge_k([[1,4],[2,3],[0]])==[0,1,2,3,4]
s=prefix_sums([1,2,3,4]); assert s[3]-s[1]==5
assert max_subarray([-2,1,-3,4,-1,2,1,-5,4])==6
for _ in range(50):
    a=[random.randint(-9,9) for _ in range(20)]
    f=Fenwick(20); [f.add(i+1,v) for i,v in enumerate(a)]
    st=SegTreeMin(a)
    l=random.randint(0,19); r=random.randint(l+1,20)
    assert f.range_sum(l+1,r)==sum(a[l:r]); assert st.query(l,r)==min(a[l:r])
    i=random.randint(0,19); v=random.randint(-9,9); st.update(i,v); a[i]=v; assert st.query(0,20)==min(a)
assert windows_k_distinct([1,2,1,3,3,2,1,2,3],2)==[(0,3),(2,5),(3,6),(5,8),(7,9)], windows_k_distinct([1,2,1,3,3,2,1,2,3],2)

from cplib.intervals import *; from cplib.graphs import *; from cplib.cycles import *; from cplib.shortest_paths import *
import random, itertools
INF=float("inf")
assert union_intervals([(1,3),(2,5),(7,8),(8,9)])==[(1,5),(7,9)]
assert point_cover([(1,3),(2,5),(6,8),(4,4)])==[3,4,8]
g=[[1,2],[3],[3],[]]
assert dfs_order(g,0)==[0,1,3,2]
assert bfs(g,0)[0]==[0,1,1,2]
assert is_bipartite([[1],[0,2],[1]]) and not is_bipartite([[1,2],[0,2],[0,1]])
# bridges: 0-1-2-0 triangle, 2-3, 3-4
G=[[1,2],[0,2],[0,1,3],[2,4],[3]]
b,c=bridges_and_cut_vertices(G)
assert sorted(tuple(sorted(e)) for e in b)==[(2,3),(3,4)] and c=={2,3}, (b,c)
# brute-force check bridges on random graphs
def conn_count(n,E):
    uf=list(range(n))
    def f(x):
        while uf[x]!=x: x=uf[x]
        return x
    for u,v in E: uf[f(u)]=f(v)
    return len({f(i) for i in range(n)})
for _ in range(200):
    n=random.randint(1,8); E=set()
    for u in range(n):
        for v in range(u+1,n):
            if random.random()<0.3: E.add((u,v))
    E=list(E); G=[[] for _ in range(n)]
    for u,v in E: G[u].append(v); G[v].append(u)
    b,c=bridges_and_cut_vertices(G); base=conn_count(n,E)
    eb={e for e in E if conn_count(n,[x for x in E if x!=e])>base}
    assert {tuple(sorted(e)) for e in b}==eb
    ec=set()
    for x in range(n):
        idx={v:i for i,v in enumerate([y for y in range(n) if y!=x])}
        EE=[(idx[u],idx[v]) for u,v in E if x not in (u,v)]
        if n>1 and conn_count(n-1,EE)>base-(1 if not G[x] else 0) and G[x]: ec.add(x)
    assert c==ec,(n,E,c,ec)
assert topological_sort([[1],[2],[]])==[0,1,2] and topological_sort([[1],[0]]) is None
comp=scc([[1],[2],[0,3],[]]); assert comp[0]==comp[1]==comp[2]!=comp[3]
# 2-SAT brute force
for _ in range(200):
    n=random.randint(1,5); cl=[((random.randrange(n),random.random()<.5),(random.randrange(n),random.random()<.5)) for _ in range(random.randint(1,8))]
    r=two_sat(n,cl)
    sat=any(all(a[x[0]]==x[1] or a[y[0]]==y[1] for x,y in cl) for a in itertools.product([False,True],repeat=n))
    assert (r is not None)==sat
    if r: assert all(r[x[0]]==x[1] or r[y[0]]==y[1] for x,y in cl)
p=euler_circuit(3,[(0,1),(1,2),(2,0),(0,2),(2,0)]); assert len(p)==6 and p[0]==p[-1]==0
d=[[0,10,15,20],[10,0,35,25],[15,35,0,30],[20,25,30,0]]; assert tsp(d)==80
assert bfs01([[(1,0),(2,1)],[(2,0)],[]],0)==[0,0,0]
gw=[[(1,4),(2,1)],[(3,1)],[(1,2),(3,5)],[]]; assert dijkstra(gw,0)==[0,3,1,4]
assert bellman_ford(3,[(0,1,4),(0,2,5),(1,2,-3)],0)==[0,4,1]
assert bellman_ford(3,[(0,1,1),(1,2,-1),(2,1,-1)],0) is None
W=[[0,3,INF],[INF,0,1],[2,INF,0]]; floyd_warshall(W); assert W[0][2]==4 and W[2][1]==5

from cplib.flows import *; from cplib.trees import *; from cplib.knapsack import *; from cplib.geometry import *; from cplib.rectangles import *; from cplib.numbers import *; from cplib.search import *
import random, itertools
from math import isclose
# matching vs brute
for _ in range(100):
    nl,nr=random.randint(1,5),random.randint(1,5)
    adj=[[v for v in range(nr) if random.random()<.4] for _ in range(nl)]
    s,_=bipartite_matching(adj,nr)
    best=0
    for k in range(min(nl,nr),-1,-1):
        for L in itertools.combinations(range(nl),k):
            for R in itertools.permutations(range(nr),k):
                if all(R[i] in adj[L[i]] for i in range(k)): best=k;break
            if best==k and k: break
        if best: break
    assert s==best
for _ in range(100):
    n=random.randint(1,6); C=[[random.randint(0,20) for _ in range(n)] for _ in range(n)]
    c,a=hungarian(C); assert c==min(sum(C[i][p[i]] for i in range(n)) for p in itertools.permutations(range(n)))
    assert sorted(a)==list(range(n))
for _ in range(50):
    n=random.randint(1,6)
    mp=[random.sample(range(n),n) for _ in range(n)]; wp=[random.sample(range(n),n) for _ in range(n)]
    wife=gale_shapley(mp,wp); hus={w:m for m,w in enumerate(wife)}
    for m in range(n):
        for w in mp[m][:mp[m].index(wife[m])]:
            assert wp[w].index(hus[w])<wp[w].index(m)
D=Dinic(4); D.add_edge(0,1,3);D.add_edge(0,2,2);D.add_edge(1,2,5);D.add_edge(1,3,2);D.add_edge(2,3,3)
assert D.max_flow(0,3)==5 and D.min_cut_side(0)=={0}
assert huffman_cost([5,9,12,13,16,45])==224
T=[[1,2],[0,3,4],[0],[1],[1,5],[4]]
L=LCA(T); assert L.query(3,5)==1 and L.query(2,5)==0 and L.dist(3,5)==3
assert tree_diameter(T)[0]==4
assert kruskal(4,[(1,0,1),(2,1,2),(3,0,2),(4,2,3)])[0]==7
assert knapsack01([(1,1),(3,4),(4,5),(5,7)],7)==9
assert min_coins([1,3,4],6)==2 and min_coins([2],3)==-1
for _ in range(100):
    a=[random.randint(1,30) for _ in range(random.randint(1,10))]; R=random.randint(0,100)
    bf=any(sum(c)==R for k in range(len(a)+1) for c in itertools.combinations(a,k))
    assert subset_sum(a,R)==bf==subset_sum_mitm(a,R)
assert sum(three_sum_zero([-1,0,1,2,-1,-4]))==0 and three_sum_zero([1,2,3]) is None
h=convex_hull([(0,0),(2,0),(1,1),(2,2),(0,2),(1,0)]); assert h==[(0,0),(2,0),(2,2),(0,2)],h
assert polygon_area2([(0,0),(2,0),(2,2),(0,2)])==8
assert lattice_points([(0,0),(2,0),(2,2),(0,2)])==(1,8)
for _ in range(100):
    P=[(random.randint(0,50),random.randint(0,50)) for _ in range(random.randint(2,40))]
    bf=min((a[0]-b[0])**2+(a[1]-b[1])**2 for i,a in enumerate(P) for b in P[i+1:])
    assert closest_pair(P)==bf
G=[[1,1,0,1],[1,1,1,1],[1,1,1,1],[0,1,1,0]]
assert largest_square(G)==2 and largest_rect_grid(G)==8
assert largest_rect_histogram([2,1,5,6,2,3])==10
for _ in range(100):
    R=[]
    for _ in range(random.randint(1,6)):
        x1,x2=sorted(random.sample(range(12),2)); y1,y2=sorted(random.sample(range(12),2)); R.append((x1,y1,x2,y2))
    bf=sum(1 for x in range(12) for y in range(12) if any(a<=x<c and b<=y<d for a,b,c,d in R))
    assert union_area(R)==bf
g,x,y=ext_gcd(240,46); assert g==2 and 240*x+46*y==2
assert mod_inverse(3,11)==4
comb=make_comb(100,10**9+7); assert comb(10,3)==120
assert fib(10)==55 and fib(1)==1
assert sieve(30)==[2,3,5,7,11,13,17,19,23,29] and sieve(2)==[] and sieve(1)==[]
assert evaluate("2*(3+4)-10/3")==11 and evaluate("-3+5")==2 and evaluate("2*(-3)")==-6
x=gauss_jordan([[2,1],[1,3]],[3,5]); assert isclose(x[0],0.8) and isclose(x[1],1.4)
assert gauss_jordan([[1,1],[1,1]],[1,2]) is None
assert matrix_chain([10,30,5,60])==4500
sols=list(exact_cover({1,2,3,4},{"A":{1,2},"B":{3,4},"C":{1,3},"D":{2,4},"E":{1}}))
assert sorted(map(sorted,sols))==[["A","B"],["C","D"]]
puzzle=[[5,3,0,0,7,0,0,0,0],[6,0,0,1,9,5,0,0,0],[0,9,8,0,0,0,0,6,0],[8,0,0,0,6,0,0,0,3],[4,0,0,8,0,3,0,0,1],[7,0,0,0,2,0,0,0,6],[0,6,0,0,0,0,2,8,0],[0,0,0,4,1,9,0,0,5],[0,0,0,0,8,0,0,7,9]]
s=solve_sudoku(puzzle)
assert all(sorted(r)==list(range(1,10)) for r in s) and all(sorted(c)==list(range(1,10)) for c in zip(*s))
assert all(s[r][c]==puzzle[r][c] for r in range(9) for c in range(9) if puzzle[r][c])
a=[1,2,3]; out=[a[:]]
while next_permutation(a): out.append(a[:])
assert out==[list(p) for p in itertools.permutations([1,2,3])]

