"""検索ページ index.html を、cplib のソースと search/meta.json から作り直す。

    python search/build.py          # index.html を書き出す
    python search/build.py --check  # index.html が最新か確かめるだけ（テスト用）

- コード（src）と必要な import（imp）は、cplib の実物から自動で取る。手で写さない
- 名前・説明・キーワード・計算量は search/meta.json に書く
- meta.json にまだ書いていない関数は、docstring の1行目を説明にして載せ、警告を出す
- meta.json の notes は「書き方メモ」。cplib にない短い書き方（bit 全探索など）を、コードごと meta.json に書く
- ページの見た目は search/template.html。__DATA__ の所にデータが入る
"""
import importlib
import inspect
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))


def import_lines(mod):
    """モジュールの import 行と、その行で使える名前の組"""
    out = []
    for line in inspect.getsource(mod).splitlines():
        if line.startswith("import "):
            names = [p.strip().split(" as ")[-1].split(".")[0] for p in line[7:].split(",")]
        elif line.startswith("from "):
            names = [p.strip().split(" as ")[-1] for p in line.split(" import ", 1)[1].split(",")]
        else:
            continue
        out.append((line, names))
    return out


def build():
    meta = json.loads((ROOT / "search/meta.json").read_text(encoding="utf-8"))
    cplib = importlib.import_module("cplib")
    mods = meta["modules"]
    order = sorted(cplib.__all__ + ["memo"], key=lambda m: (mods.get(m, {}).get("c", 99), not mods.get(m, {}).get("book", False), (cplib.__all__ + ["memo"]).index(m)))
    data, seen, warn = [], set(), []
    for m in order:
        if m not in mods:
            raise SystemExit(f"search/meta.json の modules に {m} がない（c=近い章の番号, l=表示名, book=false を足す）")
        if m == "memo":
            for x in meta.get("notes", []):
                data.append({"n": x["n"], "m": m, "c": mods[m]["c"], "l": mods[m]["l"], "b": False, "memo": True,
                             "d": x["d"], "s": x["s"], "k": x["k"], "o": x["o"], "src": x["src"], "imp": x["imp"], "cls": False})
            continue
        mod = importlib.import_module(f"cplib.{m}")
        imps = import_lines(mod)
        objs = sorted((inspect.getsourcelines(o)[1], k, o) for k, o in vars(mod).items()
                      if (inspect.isfunction(o) or inspect.isclass(o)) and o.__module__ == mod.__name__)
        for _, name, obj in objs:
            src = inspect.getsource(obj)
            info = meta["items"].get(name)
            if info is None:
                doc = (inspect.getdoc(obj) or "").splitlines()
                info = {"s": name + ("(...)" if inspect.isfunction(obj) else ""), "k": "", "o": "", "d": doc[0] if doc else ""}
                warn.append(name)
            data.append({"n": name, "m": m, "c": mods[m]["c"], "l": mods[m]["l"], "b": mods[m]["book"],
                         "d": info["d"], "s": info["s"], "k": info["k"], "o": info["o"], "src": src,
                         "imp": [line for line, names in imps if any(re.search(r"\b" + re.escape(n) + r"\b", src) for n in names)],
                         "cls": inspect.isclass(obj)})
            seen.add(name)
    stale = sorted(set(meta["items"]) - seen)
    tpl = (ROOT / "search/template.html").read_text(encoding="utf-8")
    js = json.dumps(data, ensure_ascii=False, separators=(", ", ": ")).replace("</", "<\\/")
    return tpl.replace("__DATA__", js), data, warn, stale


def main(argv):
    html, data, warn, stale = build()
    for n in warn:
        print(f"注意: {n} は search/meta.json にない。説明は docstring から取った。キーワードを足すと探しやすくなる", file=sys.stderr)
    for n in stale:
        print(f"注意: search/meta.json の {n} は cplib にもうない", file=sys.stderr)
    out = ROOT / "index.html"
    if "--check" in argv:
        if out.read_text(encoding="utf-8") != html:
            raise SystemExit("index.html が古い。python search/build.py を実行して")
        print(f"index.html は最新（{len(data)} 件）")
        return
    out.write_text(html, encoding="utf-8")
    print(f"index.html を書き出した（{len(data)} 件）")


if __name__ == "__main__":
    main(sys.argv[1:])
