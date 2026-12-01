import json, os, sys, urllib.request

U = os.environ["MAKEFUN_ENV_URL"]

def post(p, b):
    r = urllib.request.Request(U + p, data=json.dumps(b).encode(),
                               headers={"content-type": "application/json"})
    with urllib.request.urlopen(r) as f:
        return json.load(f)

def xy(i):
    r = i >> 2
    return (i & 3) * 2 + (r & 1), r

def inv(x, y):
    return (y << 2) + ((x - (y & 1)) >> 1)

D = ((1, 1), (-1, 1), (1, -1), (-1, -1))
S = [[-1] * 4 for _ in range(32)]
J = [[-1] * 4 for _ in range(32)]
O = [[-1] * 4 for _ in range(32)]
for i in range(32):
    x, y = xy(i)
    for d in range(4):
        dx, dy = D[d]
        nx, ny = x + dx, y + dy
        if 0 <= nx < 8 and 0 <= ny < 8:
            S[i][d] = inv(nx, ny)
        nx, ny = x + 2 * dx, y + 2 * dy
        if 0 <= nx < 8 and 0 <= ny < 8:
            J[i][d] = inv(nx, ny)
            O[i][d] = inv(nx + dy * 0, ny) if False else inv(x + dx, y + dy)

def fwd(me):
    return (0, 1) if me == "b" else (2, 3)

def far(me, i):
    return i >> 2 == (7 if me == "b" else 0)

def caps(b, i, me, king, path, out):
    n = 0
    for d in (0, 1, 2, 3) if king else fwd(me):
        o, t = O[i][d], J[i][d]
        if o >= 0 and t >= 0 and b[o] != "." and b[o].lower() != me and b[t] == ".":
            n += 1
            p = b[o]
            b[o] = "."
            if not king and far(me, t):
                out.append(path + [t])
            elif caps(b, t, me, king, path + [t], out) == 0:
                out.append(path + [t])
            b[o] = p
    return n

def legal(b, me):
    out = []
    for i, c in enumerate(b):
        if c != "." and c.lower() == me:
            caps(b, i, me, c.isupper(), [i], out)
    if out:
        return out
    for i, c in enumerate(b):
        if c != "." and c.lower() == me:
            for d in (0, 1, 2, 3) if c.isupper() else fwd(me):
                t = S[i][d]
                if t >= 0 and b[t] == ".":
                    out.append([i, t])
    return out

def movetext(path):
    s = ""
    for i in path:
        x, y = xy(i)
        s += chr(97 + x) + str(y + 1)
    return s

def apply(b, path):
    nb = b[:]
    p = nb[path[0]]
    nb[path[0]] = "."
    for k in range(len(path) - 1):
        f, t = path[k], path[k + 1]
        if abs((f >> 2) - (t >> 2)) == 2:
            x1, y1 = xy(f)
            x2, y2 = xy(t)
            nb[inv((x1 + x2) // 2, (y1 + y2) // 2)] = "."
    nb[path[-1]] = p.upper() if p.isupper() or (p == "b" and path[-1] >> 2 == 7) or (p == "w" and path[-1] >> 2 == 0) else p
    return nb

PC = [0] * 32
for i in range(32):
    x, y = xy(i)
    PC[i] = (3 * min(x, 7 - x) + 2 * min(y, 7 - y)) if 2 <= x <= 5 else 0

def ev(b, me):
    s = 0
    nb = 0
    for i, c in enumerate(b):
        if c == ".":
            continue
        nb += 1
        if c.islower():
            v = 100 + (5 * (i >> 2) if c == "b" else 5 * (7 - (i >> 2)))
            if (i >> 2) in (0, 7):
                v += 8
        else:
            v = 135 + PC[i]
        s += v if c.lower() == me else -v
    return s + (s * (24 - nb)) // 60

def other(me):
    return "w" if me == "b" else "b"

LIM = 20000
K = [0, 0]
TT = {}

class Z(Exception):
    pass

def ab(b, me, d, a, be):
    K[0] += 1
    if K[0] > LIM:
        raise Z
    key = "".join(b) + me
    t = TT.get(key)
    if t is not None and t[0] >= d:
        if t[2] == 0 or (t[2] == 1 and t[1] >= be) or (t[2] == 2 and t[1] <= a):
            return t[1]
    ms = legal(b, me)
    if not ms:
        return -9000 - d
    ext = d < 1 and len(ms[0]) > 2 and K[1] < 4000
    if d < 1 and not ext:
        return ev(b, me)
    if ext:
        K[1] += 1
    bm = t[3] if t is not None and t[3] is not None and t[3] in ms else None
    if bm is not None:
        ms.remove(bm)
        ms.insert(0, bm)
    elif len(ms) > 1:
        ms.sort(key=lambda p: -(len(p) if len(p) > 2 else 0))
    best = -99999
    flag = 2
    for m in ms:
        v = -ab(apply(b, m), other(me), d - 1 if d > 0 else 0, -be, -a)
        if v > best:
            best = v
            bm = m
            if best > a:
                a = best
                flag = 0
                if a >= be:
                    break
    TT[key] = (d, best, flag, bm)
    return best

def choose(pos, moves):
    b = list(pos[0])
    me = pos[1]
    paths = [[inv(ord(t[i]) - 97, int(t[i + 1]) - 1) for i in range(0, len(t), 2)] for t in moves]
    best = paths[0]
    K[0] = 0
    K[1] = 0
    for d in range(1, 40):
        try:
            sc = -99999
            bm = best
            for m in paths:
                v = -ab(apply(b, m), other(me), d - 1, -99999, 99999)
                if v > sc:
                    sc = v
                    bm = m
            best = bm
        except Z:
            break
    return movetext(best)

while True:
    g = post("/game", {})
    if g["status"] == "done":
        break
    while g["status"] == "your_move":
        pos = g["position"].split()
        g = post("/move", {"game": g["game"], "move": choose(pos, g["legal_moves"])})
