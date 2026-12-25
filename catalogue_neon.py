from collections import Counter, defaultdict
from itertools import combinations
import re, zipfile
FILE_RE = re.compile(r"(?:^|/)zn-(\d+)-(\d+)\.txt$")
GRP_RE = re.compile(r"^=+\s*([^=]+?)\s*=+$")
NUM_RE, G234 = re.compile(r"\d+"), {2, 3, 4}

def gaps(a, n):
    return tuple(a[i + 1] - a[i] for i in range(len(a) - 1)) + (n + a[0] - a[-1],)
def is_prim(a, n):
    s = set(a)
    return all({(x + t) % n for x in s} != s for t in range(1, n) if n % t == 0)
def canon(a, n):
    return min(tuple(sorted((sgn * (x - r)) % n for x in a)) for sgn in (1, -1) for r in a)
def cword(w):
    return min(s[i:] + s[:i] for s in (w, w[::-1]) for i in range(len(w)))
def stats(a, n):
    m, h = n // 2, [0] * (n // 2)
    for i, x in enumerate(a):
        for y in a[i + 1:]:
            d = y - x
            h[(n - d if d > m else d) - 1] += 1
    D = tuple(sorted(len({min((y - x) % n, (x - y) % n) for y in a if y != x}) for x in a))
    g = gaps(a, n)
    return tuple(h), D, sum(D), g, tuple(sorted(Counter(g).items())), is_prim(a, n)

SEEDS26 = {
    "9a": (0, 1, 3, 4, 5, 7, 9, 10, 12), "9b": (0, 1, 3, 5, 6, 8, 9, 10, 12),
    "7a": (0, 1, 3, 6, 7, 8, 12), "7b": (0, 1, 5, 6, 7, 9, 12),
}
seed_orb = {tuple(sorted((sgn * x + t) % 26 for x in s)): k
            for k, s in SEEDS26.items() for sgn in (1, -1) for t in range(26)}
cov = defaultdict(lambda: defaultdict(lambda: [0, 0]))
cands, seed_hits = defaultdict(dict), defaultdict(list)

with zipfile.ZipFile("I-data.zip") as zf:
    for mem in sorted(zf.namelist()):
        m = None if mem.startswith("__MACOSX") else FILE_RE.search(mem)
        if not m or int(m.group(1)) > 28: continue
        n, k, gid = int(m.group(1)), int(m.group(2)), None
        with zf.open(mem) as f:
            for raw in f:
                ln = raw.decode("utf-8", "replace").strip()
                gm = GRP_RE.match(ln)
                if gm:
                    gid = gm.group(1); cov[n][k][0] += 1
                elif ln.startswith("{") and ln.endswith("}"):
                    a = tuple(sorted({int(x) % n for x in NUM_RE.findall(ln)}))
                    if not a: continue
                    cov[n][k][1] += 1
                    if n == 26 and a in seed_orb:
                        sn = seed_orb[a]; seed_hits[sn].append((mem, gid, a == SEEDS26[sn]))
                    g = gaps(a, n)
                    if set(g) == G234 and is_prim(a, n):
                        c = canon(a, n)
                        rec = cands[n].get(c)
                        if rec is None:
                            H, D, DD, g, gh, _ = stats(a, n)
                            cands[n][c] = {"srcs": [(mem, gid)], "raw": a, "H": H, "D": D, "DD": DD, "g": g, "gh": gh}
                        elif (mem, gid) not in rec["srcs"]:
                            rec["srcs"].append((mem, gid))

print("=== COVERAGE (n<=28) ===")
for n in sorted(cov):
    ks = sorted(cov[n])
    tg, tr = sum(cov[n][k][0] for k in ks), sum(cov[n][k][1] for k in ks)
    det = " ".join(f"{k}:{cov[n][k][0]}g/{cov[n][k][1]}r" for k in ks) if n >= 26 else f"k={ks}"
    print(f"n={n:2d} groups={tg} rows={tr} prim234={len(cands[n])} | {det}")

print("\n=== H5 PAIRS (n<=28) ===")
TGT26 = {cword("223324343"), cword("223234334")}
h5_n26_c, h5_n26_H, h5_cnt = set(), set(), 0
for n in sorted(cands):
    bkt = defaultdict(list)
    for c, r in cands[n].items(): bkt[(r["H"], r["DD"])].append((c, r))
    for (_, dd), items in bkt.items():
        for (c1, r1), (c2, r2) in combinations(items, 2):
            if r1["gh"] == r2["gh"] and r1["D"] != r2["D"]:
                h5_cnt += 1
                w1, w2 = "".join(map(str, r1["g"])), "".join(map(str, r2["g"]))
                m26 = f" tgt26_match={set((cword(w1), cword(w2))) == TGT26}" if n == 26 else ""
                if n == 26: h5_n26_c.update((c1, c2)); h5_n26_H.add(r1["H"])
                print(f"n={n} k={len(r1['raw'])} DD={dd} gh={dict(r1['gh'])}{m26}\n  A: {r1['srcs']} set={list(r1['raw'])} D={list(r1['D'])} word={w1}\n  B: {r2['srcs']} set={list(r2['raw'])} D={list(r2['D'])} word={w2}")
print(f"Total H5 pairs: {h5_cnt} | N26 target words:", {w: [r["srcs"] for r in cands[26].values() if cword("".join(map(str, r["g"]))) == cword(w)] for w in ("223324343", "223234334")})

print("\n=== N26 RAW SEEDS vs H5 WITNESS ===")
for lbl, k1, k2 in [("9-delay", "9a", "9b"), ("7-delay", "7a", "7b")]:
    s1, s2 = SEEDS26[k1], SEEDS26[k2]
    H1, D1, DD1, g1, gh1, p1 = stats(s1, 26); H2, D2, DD2, g2, gh2, p2 = stats(s2, 26)
    h5 = p1 and p2 and set(g1) == set(g2) == G234 and gh1 == gh2 and H1 == H2 and DD1 == DD2 and D1 != D2
    print(f"{lbl}: {list(s1)} vs {list(s2)} | hits {k1}={seed_hits[k1]} {k2}={seed_hits[k2]}\n  prim=({p1},{p2}) H_eq={H1==H2} DD=({DD1},{DD2}) D_eq={D1==D2} D1={list(D1)} D2={list(D2)} gaps=({sorted(set(g1))},{sorted(set(g2))}) gh_eq={gh1==gh2} is_H5={h5} in_H5={(canon(s1,26) in h5_n26_c, canon(s2,26) in h5_n26_c)} H_in_H5={H1 in h5_n26_H}")

print("\n=== N32 EXAMPLE 5.2 ===")
S32 = (0, 7, 8, 9, 12, 15, 17, 18, 19, 20, 21, 22, 26, 27, 29, 30)
Q32 = (0, 1, 8, 9, 10, 12, 13, 15, 18, 19, 20, 21, 22, 23, 27, 30)
HS, DS, DDS, gS, ghS, pS = stats(S32, 32); HQ, DQ, DDQ, gQ, ghQ, pQ = stats(Q32, 32)
for t, H, D, DD, gh, p in [("S", HS, DS, DDS, ghS, pS), ("Q", HQ, DQ, DDQ, ghQ, pQ)]:
    print(f"{t}: prim={p} DD={DD} D={list(D)} gh={dict(gh)} H={list(H)}")
print(f"cmp: H_eq={HS==HQ} DD_eq={DDS==DDQ} D_eq={DS==DQ} gh_eq={ghS==ghQ} prim=({pS},{pQ}) canon_eq={canon(S32,32)==canon(Q32,32)} exact234={(set(gS)==G234,set(gQ)==G234)}")
