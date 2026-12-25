# cplib：競技プログラミング用 Python アルゴリズム集

Dürr & Vie『Competitive Programming in Python』（2020）の章立てを参考にして、競プロでよく使うアルゴリズムを分野ごとにまとめたライブラリ。コードは本のものを写したのではなく、すべて独自に書いた実装。本や公式の `tryalgo` パッケージとは関係ない。

- 関数とクラスは全部で 117 個、モジュールは 23 個（本の章に沿った 15 個と、本にない追加分 8 個）
- どの関数も他のモジュールに依存しないので、コンテストでは必要な部分だけをコピーして提出できる
- 全関数にテストがある。小さな例のほか、ランダムな入力で総当たりの結果と照らし合わせている

## 使い方

```bash
# テストを実行する
python tests/test_core.py && python tests/test_extra.py

# 関数の一覧（モジュール・名前・説明）を表示する
python -m cplib.show

# 関数のソースを、必要な import ごと表示する（提出コードに貼る用）
python -m cplib.show dijkstra LCA

# 手元でパッケージとして使う
pip install -e .
```

```python
from cplib.shortest_paths import dijkstra
graph = [[(1, 4), (2, 1)], [(3, 1)], [(1, 2), (3, 5)], []]
print(dijkstra(graph, 0))   # [0, 3, 1, 4]
```

AtCoder などのジャッジには自作パッケージを置けない。だから `python -m cplib.show 関数名` で出したコードを、提出ファイルの先頭に貼って使う。

## モジュール一覧

| モジュール | 本の章 | 主な中身 |
| --- | --- | --- |
| `basics` | 1章 | 一括入力、Union-Find、整数・実数の二分探索、ビットでの部分集合の列挙 |
| `strings` | 2章 | アナグラム、トライ、境界配列と KMP、Rabin–Karp、Manacher、回転判定、最長共通部分文字列 |
| `sequences` | 3章 | 編集距離、LCS、LIS（長さ・復元）、格子の最大経路、石取りゲーム |
| `arrays` | 4章 | 累積和、Kadane、BIT、セグメント木、遅延セグメント木（区間加算・区間最小）、区間内の重複判定、尺取り |
| `intervals` | 5章 | 区間の和集合、点被覆、区間スケジューリング、区間木 |
| `graphs` | 6章 | DFS、BFS、格子 BFS、連結成分、二部判定、橋と関節点、トポロジカルソート、強連結成分、2-SAT |
| `cycles` | 7章 | オイラー閉路、閉路検出、Karp の最小平均閉路、巡回セールスマン（bit DP） |
| `shortest_paths` | 8章 | 0-1 BFS、Dijkstra（経路復元つきも）、Bellman–Ford、Floyd–Warshall、DAG の最短路、ボトルネック経路 |
| `flows` | 9章 | 二部マッチング、ハンガリー法、Gale–Shapley、Dinic と最小カット、辺素な経路、Dilworth（最小鎖分解） |
| `trees` | 10章 | Huffman（コスト・符号）、LCA（ダブリング）、木の直径（重みなし・重みつき）、Kruskal |
| `knapsack` | 11章 | 0-1 ナップサック、最少枚数の両替、両替の組み合わせの数、部分和（ビット列・半分全列挙）、3-sum、4-sum |
| `geometry` | 12章 | 外積、凸包（Andrew）、靴ひも公式、Pick の定理、点の内外判定、線分の交差判定、最近点対 |
| `rectangles` | 13章 | 最大正方形、ヒストグラムの最大長方形、格子の最大長方形、長方形の和集合の面積、長方形の数え上げ |
| `numbers` | 14章 | 拡張ユークリッド、逆元、中国剰余定理、二項係数 mod p、行列累乗、篩、Miller–Rabin、素因数分解、式の評価、ガウス消去、行列連鎖積 |
| `search` | 15章 | Algorithm X（完全被覆）、数独、次の順列、N クイーン、四則演算で作れる値の集合 |
| `run_length` | 追加 | ランレングス圧縮と復元 |
| `sparse_table` | 追加 | スパーステーブル（区間最小、更新なし） |
| `compress` | 追加 | 座標圧縮、転倒数 |
| `cumulative` | 追加 | 2次元累積和、いもす法（1次元・2次元） |
| `sliding_window` | 追加 | スライド最小値・最大値 |
| `divisors` | 追加 | 約数の列挙、1〜n の約数の表 |
| `weighted_union_find` | 追加 | 重み付き Union-Find（差の管理と矛盾の検出） |
| `rerooting` | 追加 | 全方位木 DP |

## 書き方の約束

- 頂点や添字は 0 始まり。ただし `Fenwick` だけは 1 始まり
- 区間はとくに書いていなければ半開区間 `[l, r)`
- 重み付きグラフは隣接リスト `graph[u] = [(v, w), ...]`。辺リストで受け取る関数は docstring に形を書いてある
- 届かない距離は `float("inf")`。BFS 系だけは `-1`

## 注意

- AtCoder のジャッジには `sortedcontainers`（`SortedList` など）と `ac-library-python`（`from atcoder.segtree import SegTree` など）が最初から入っている。順序つき集合や汎用セグ木はそちらを使えばよいので、cplib には入れていない。`SortedList`・`SortedSet` の使い方は検索ページの「書き方メモ」に載せてある

- 再帰を使っているのは `bipartite_matching`、`ext_gcd`、`union_area`、`exact_cover`、`n_queens_count`、`IntervalTree` の構築、`Dinic` の DFS。大きな入力では `sys.setrecursionlimit(10**6)` を入れること。PyPy では再帰が遅くなりやすいので、二部マッチングは `Dinic` に置き換えるのもよい
- グラフ探索（DFS、橋、強連結成分など）は、スタックを自分で持つ書き方にしてあるので再帰の上限を気にしなくてよい
- 重い計算は AtCoder なら PyPy で提出すると速い
- `gauss_jordan` は浮動小数点で計算する。整数のまま厳密に解きたいときは `fractions.Fraction` を渡すように書き換える

## 検索ページをアプリとして入れる

`index.html` は GitHub Pages で開くと、ホーム画面に追加してアプリのように使える（`manifest.webmanifest`・`sw.js`・`icons/`）。一度開いたあとはオフラインでも検索・コピーできる。

- Android（Chrome）：メニュー →「ホーム画面に追加」または「アプリをインストール」
- iPhone（Safari）：共有ボタン →「ホーム画面に追加」

## 自分のメモ

検索ページで関数を開くと「自分のメモ」の欄がある。使った問題やハマったところを書いておくと、メモの言葉でも検索できる（一覧には「✎ メモ」の印がつき、「自分のメモがあるものだけ」で絞り込める）。

関数に結びつかない話は、一覧の上の「ノート」に書く。「＋ 新しいノート」で何枚でも作れて、1行目がタイトルのかわりになる。検索した言葉を含むノートは、検索結果の上にまとめて出る。空のまま離れたノートは消える。

- メモとノートはそのブラウザの中だけに保存される。GitHub には上がらないし、ほかの端末には出ない
- 端末を移るときや念のための控えは、メモ欄の「メモを書き出す」でファイルにして（関数のメモとノートの両方が入る）、移った先で「メモを読み込む」。同じ関数に別のメモがあるときは、両方つなげて残す

## 検索ページ・練習道場を更新する

`index.html` と `practice.html` は手で書き換えず、作り直す。コードと必要な import・Pyodide 用モジュールは cplib の実物から自動で入る。

```bash
python search/build.py          # index.html と practice.html を作り直す
python search/build.py --check  # 最新か確かめる
```

- cplib にない短い書き方（bit 全探索など）は、`search/meta.json` の `notes` にコードごと書くと「書き方メモ」として載る
- 関数を足したら、`search/meta.json` の `items` に説明（`d`）・呼び方（`s`）・キーワード（`k`）・計算量（`o`）を足す。書き忘れても docstring から載るが、キーワードがないと探しにくい
- モジュールを足したら、`cplib/__init__.py` の `__all__` と、`search/meta.json` の `modules` にも足す。本にないものは `"book": false` にする（一覧で「+」がつく）
- 検索ページの見た目を変えるときは `search/template.html`、Python 練習道場（Pyodide 実行＆NoviSteps 連携）を変えるときは `search/practice_template.html` と `search/problems.json` を直す。manifest・アイコンの行と、末尾の `sw.js` を登録する `<script>` は残すこと
