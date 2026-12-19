"""ランレングス圧縮。"""


def run_length_encode(s):
    """連続する同じ文字を (文字, 個数) のリストにする。"""
    if not s:
        return []
    res = []
    cur, cnt = s[0], 1
    for ch in s[1:]:
        if ch == cur:
            cnt += 1
        else:
            res.append((cur, cnt))
            cur, cnt = ch, 1
    res.append((cur, cnt))
    return res


def run_length_decode(pairs):
    """(文字, 個数) のリストを文字列に戻す。"""
    return ''.join(ch * cnt for ch, cnt in pairs)
