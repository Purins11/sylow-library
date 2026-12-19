"""cplib：競技プログラミング用の Python ライブラリ

Dürr & Vie『Competitive Programming in Python』の章立て（題材）を参考に、
アルゴリズムを分野別のモジュールにまとめたもの。コードは独自に書いたもの。
"""
__all__ = ["basics", "strings", "sequences", "arrays", "intervals", "graphs", "cycles",
           "shortest_paths", "flows", "trees", "knapsack", "geometry", "rectangles",
           "numbers", "search",
           # ここから下は本にない追加分
           "run_length", "sparse_table", "compress", "cumulative",
           "sliding_window", "divisors", "weighted_union_find", "rerooting"]
