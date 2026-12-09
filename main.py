import os
import sys

# translate table: '#' -> 0 (wall), everything else -> 1 (open)
_t = bytearray(b"\x01" * 256)
_t[35] = 0
_TAB = bytes(_t)


def solve_one(rows, R, C):
    """rows: list of bytes, each exactly C chars. Return shortest steps or -1."""
    # find S and E
    sr = sc = er = ec = -1
    for r, row in enumerate(rows):
        i = row.find(b"S")
        if i >= 0:
            sr, sc = r, i
        i = row.find(b"E")
        if i >= 0:
            er, ec = r, i
        if sr >= 0 and er >= 0:
            break
    # Manhattan shortcut: bounding rectangle of S and E wall-free?
    r1 = sr if sr < er else er
    r2 = er if sr < er else sr
    c1 = sc if sc < ec else ec
    c2 = ec if sc < ec else sc
    wall = False
    for r in range(r1, r2 + 1):
        if rows[r].count(b"#", c1, c2 + 1):
            wall = True
            break
    if not wall:
        return (r2 - r1) + (c2 - c1)

    # flat grid padded with walls; dist: 0=wall, 1=open unvisited,
    # >=2 visited from S (S-distance = v-2), <=-2 visited from E (E-distance = -v-2)
    W = C + 2
    parts = [b"\x00" * W]
    ap = parts.append
    for row in rows:
        ap(b"\x00" + row[:C].translate(_TAB) + b"\x00")
    ap(b"\x00" * W)
    dist = list(b"".join(parts))
    s = (sr + 1) * W + sc + 1
    e = (er + 1) * W + ec + 1
    dist[s] = 2
    dist[e] = -2
    fs = [s]
    fe = [e]
    ds = 0
    de = 0
    # balanced phase: expand the smaller-depth side (S on ties).
    # First meeting found here is provably the shortest path, so return at once.
    while fs and fe:
        if ds <= de:
            nxt = []
            ap2 = nxt.append
            nd = ds + 3
            for i in fs:
                j = i - W
                v = dist[j]
                if v == 1:
                    dist[j] = nd
                    ap2(j)
                elif v < 0:
                    return ds - v - 1
                j = i + W
                v = dist[j]
                if v == 1:
                    dist[j] = nd
                    ap2(j)
                elif v < 0:
                    return ds - v - 1
                j = i - 1
                v = dist[j]
                if v == 1:
                    dist[j] = nd
                    ap2(j)
                elif v < 0:
                    return ds - v - 1
                j = i + 1
                v = dist[j]
                if v == 1:
                    dist[j] = nd
                    ap2(j)
                elif v < 0:
                    return ds - v - 1
            fs = nxt
            ds += 1
        else:
            nxt = []
            ap2 = nxt.append
            nd = -(de + 3)
            for i in fe:
                j = i - W
                v = dist[j]
                if v == 1:
                    dist[j] = nd
                    ap2(j)
                elif v > 1:
                    return de + v - 1
                j = i + W
                v = dist[j]
                if v == 1:
                    dist[j] = nd
                    ap2(j)
                elif v > 1:
                    return de + v - 1
                j = i - 1
                v = dist[j]
                if v == 1:
                    dist[j] = nd
                    ap2(j)
                elif v > 1:
                    return de + v - 1
                j = i + 1
                v = dist[j]
                if v == 1:
                    dist[j] = nd
                    ap2(j)
                elif v > 1:
                    return de + v - 1
            fe = nxt
            de += 1
    # exhausted phase: one side ran out before any meeting.
    # Keep expanding the live side, tracking the best meeting seen;
    # stop once the next layer cannot beat it.
    best = -1
    while fs:
        if best >= 0 and ds + 1 >= best:
            return best
        nxt = []
        ap2 = nxt.append
        nd = ds + 3
        for i in fs:
            j = i - W
            v = dist[j]
            if v == 1:
                dist[j] = nd
                ap2(j)
            elif v < 0:
                c = ds - v - 1
                if best < 0 or c < best:
                    best = c
            j = i + W
            v = dist[j]
            if v == 1:
                dist[j] = nd
                ap2(j)
            elif v < 0:
                c = ds - v - 1
                if best < 0 or c < best:
                    best = c
            j = i - 1
            v = dist[j]
            if v == 1:
                dist[j] = nd
                ap2(j)
            elif v < 0:
                c = ds - v - 1
                if best < 0 or c < best:
                    best = c
            j = i + 1
            v = dist[j]
            if v == 1:
                dist[j] = nd
                ap2(j)
            elif v < 0:
                c = ds - v - 1
                if best < 0 or c < best:
                    best = c
        fs = nxt
        ds += 1
    while fe:
        if best >= 0 and de + 1 >= best:
            return best
        nxt = []
        ap2 = nxt.append
        nd = -(de + 3)
        for i in fe:
            j = i - W
            v = dist[j]
            if v == 1:
                dist[j] = nd
                ap2(j)
            elif v > 1:
                c = de + v - 1
                if best < 0 or c < best:
                    best = c
            j = i + W
            v = dist[j]
            if v == 1:
                dist[j] = nd
                ap2(j)
            elif v > 1:
                c = de + v - 1
                if best < 0 or c < best:
                    best = c
            j = i - 1
            v = dist[j]
            if v == 1:
                dist[j] = nd
                ap2(j)
            elif v > 1:
                c = de + v - 1
                if best < 0 or c < best:
                    best = c
            j = i + 1
            v = dist[j]
            if v == 1:
                dist[j] = nd
                ap2(j)
            elif v > 1:
                c = de + v - 1
                if best < 0 or c < best:
                    best = c
        fe = nxt
        de += 1
    return best


def main():
    in_dir = sys.argv[1] if len(sys.argv) > 1 else os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = sys.argv[2] if len(sys.argv) > 2 else os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    names = [n for n in os.listdir(in_dir) if n.endswith(".in")]
    if not names:
        names = os.listdir(in_dir)
    name = names[0]
    with open(os.path.join(in_dir, name), "rb") as f:
        data = f.read()
    lines = data.split(b"\n")
    t = int(lines[0])
    p = 1
    out = []
    for _ in range(t):
        sp = lines[p].split()
        R = int(sp[0])
        C = int(sp[1])
        p += 1
        rows = lines[p:p + R]
        p += R
        out.append(str(solve_one(rows, R, C)))
    oid = name[:-3] if name.endswith(".in") else name
    with open(os.path.join(out_dir, oid + ".out"), "wb") as f:
        f.write(("\n".join(out) + "\n").encode())


if __name__ == "__main__":
    main()
