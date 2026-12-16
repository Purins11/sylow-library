"""関数やクラスのソースを表示する（コンテストに貼り付ける用）

使い方:
    python -m cplib.show            # 全関数の一覧
    python -m cplib.show dijkstra   # dijkstra のソースを表示
"""
import importlib
import inspect
import sys

from . import __all__ as MODULES


def collect():
    table = {}
    for name in MODULES:
        mod = importlib.import_module(f"cplib.{name}")
        for obj_name, obj in vars(mod).items():
            if (inspect.isfunction(obj) or inspect.isclass(obj)) and obj.__module__ == mod.__name__:
                table[obj_name] = (name, obj)
    return table


def main(argv):
    table = collect()
    if not argv:
        for obj_name, (mod, obj) in sorted(table.items(), key=lambda kv: (kv[1][0], kv[0])):
            doc = (inspect.getdoc(obj) or "").splitlines()
            print(f"{mod:15s} {obj_name:28s} {doc[0] if doc else ''}")
        return
    for obj_name in argv:
        if obj_name not in table:
            print(f"# {obj_name} は見つからない", file=sys.stderr)
            continue
        mod, obj = table[obj_name]
        src_mod = importlib.import_module(f"cplib.{mod}")
        header = [l for l in inspect.getsource(src_mod).splitlines()
                  if l.startswith(("import ", "from "))]
        print("\n".join(header))
        print()
        print(inspect.getsource(obj))


if __name__ == "__main__":
    main(sys.argv[1:])
