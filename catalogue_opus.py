#!/usr/bin/env python3
# Read-only, stdlib only: python -I catalogue_opus.py [I-data.zip]
# Members are streamed, never extracted. "Equal gap multiplicities" = same gap histogram in both sets.
import hashlib, io, re, sys, zipfile
from collections import Counter, defaultdict
from itertools import combinations
from math import gcd
PATH = sys.argv[1] if len(sys.argv) > 1 else "I-data.zip"
NAME = re.compile(r"(?:^|/)zn-(\d+)-(\d+)\.txt$")
HEAD = re.compile(r"=+\s*(\d+)\s*=+$")
ROW = re.compile(r"\{\s*\d+(?:\s*,\s*\d+)*\s*,?\s*\}$")
def gaps(s, n):
    return [(s[(i + 1) % len(s)] - s[i]) % n or n for i in range(len(s))]
def orbit(s, n):
    return {tuple(sorted((e * x + t) % n for x in s)) for e in (1, -1) for t in range(n)}
def canon(s, n):
    return min(orbit(s, n))
def word(w):
    return tuple(sum(map(int, w[:i])) for i in range(len(w)))
def info(s, n):
    rows = [[min((a - b) % n, (b - a) % n) for b in s if b != a] for a in s]
    c = Counter(d for r in rows for d in r)
    D = tuple(sorted(len(set(r)) for r in rows))
    prim = all({(x + t) % n for x in s} != set(s) for t in range(1, n))
    return dict(H=tuple(c[d] // 2 for d in range(1, n // 2 + 1)), D=D, DD=sum(D),
                gaps=tuple(sorted(Counter(gaps(s, n)).items())), primitive=prim)
def h5(a, b):
    return {"primitive": a["primitive"] and b["primitive"],
            "gapset{2,3,4}": all({g for g, _ in x["gaps"]} == {2, 3, 4} for x in (a, b)),
            "gapmult=": a["gaps"] == b["gaps"], "H=": a["H"] == b["H"],
            "DD=": a["DD"] == b["DD"], "D differs": a["D"] != b["D"]}
def compare(label, a, b, n):
    A, B = info(a, n), info(b, n)
    c = h5(A, B)
    print(f"\n{label} (N={n}, k={len(a)},{len(b)}) dihedrally congruent={canon(a, n) == canon(b, n)}")
    for s, x in ((a, A), (b, B)):
        print("  ", s, *(f"\n      {key}={val}" for key, val in x.items()))
    print("   H5:", all(c.values()), "| failed:", [key for key, ok in c.items() if not ok])
WIT = (word("223324343"), word("223234334"))
RAW9 = ((0, 1, 3, 4, 5, 7, 9, 10, 12), (0, 1, 3, 5, 6, 8, 9, 10, 12))
RAW7 = ((0, 1, 3, 6, 7, 8, 12), (0, 1, 5, 6, 7, 9, 12))
S32 = (0, 7, 8, 9, 12, 15, 17, 18, 19, 20, 21, 22, 26, 27, 29, 30)
Q32 = (0, 1, 8, 9, 10, 12, 13, 15, 18, 19, 20, 21, 22, 23, 27, 30)
TARGETS = {f"{lab}-{i}": s for lab, p in (("H5-witness", WIT), ("raw9", RAW9), ("raw7", RAW7))
           for i, s in enumerate(p, 1)}
ORB = {t: lab for lab, s in TARGETS.items() for t in orbit(s, 26)}
cov, pool, hits = defaultdict(dict), defaultdict(lambda: defaultdict(list)), defaultdict(list)
with open(PATH, "rb") as f:
    sha = hashlib.sha256()
    for block in iter(lambda: f.read(1 << 20), b""):
        sha.update(block)
print("archive", PATH, "sha256", sha.hexdigest())
with zipfile.ZipFile(PATH) as z:
    members = sorted((int(m[1]), int(m[2]), x) for x in z.namelist() if (m := NAME.search(x)))
    for n, k, name in (m for m in members if 8 <= m[0] <= 28):
        st, gid, skip, last = Counter(), None, False, ""
        with z.open(name) as raw:  # reading to EOF also verifies the member CRC
            for line in io.TextIOWrapper(raw, encoding="ascii", errors="replace"):
                line = line.strip()
                if not line:
                    continue
                last = line
                if line[0] == "=":
                    if m := HEAD.match(line):
                        gid, skip = int(m[1]), True
                        st["groups"] += 1
                    continue
                if skip:  # encoded line; setlike>0 would mean the assumed format is wrong
                    skip = False
                    st["setlike_code"] += bool(ROW.match(line))
                    continue
                s = tuple(sorted(map(int, re.findall(r"\d+", line)))) if ROW.match(line) else ()
                if len(set(s)) != k or len(s) != k or s[-1] >= n:
                    st["bad"] += 1
                    continue
                st["rows"] += 1
                if n == 26 and s in ORB:
                    hits[ORB[s]].append((name, gid, s))
                if set(gaps(s, n)) == {2, 3, 4} and (x := info(s, n))["primitive"]:
                    st["gap234_primitive"] += 1
                    pool[n, x["H"], x["DD"]][canon(s, n)].append((name, gid, s, x))
        st["tail_suspect"] = int(bool(last) and not (ROW.match(last) or last[0] == "="))
        cov[n][k] = st
print("\n== Coverage (relevant k: gap set {2,3,4} is arithmetically possible) ==")
for n in range(8, 29):
    need, tot = [k for k in range(3, n) if 2 * k + 3 <= n <= 4 * k - 3], sum(cov[n].values(), Counter())
    print(f"N{n}: k={sorted(cov[n])} missing relevant k={[k for k in need if k not in cov[n]]} {dict(tot)}")
    for k in sorted(cov[n]) if n >= 26 else ():
        print(f"    k={k}: {dict(cov[n][k])}")
print("Absence is only meaningful for files present and complete; N28 is partial.\n\n== H5 pairs ==")
found, wit = Counter(), {canon(s, 26) for s in WIT}
for (n, H, DD), classes in sorted(pool.items(), key=lambda kv: kv[0]):
    for (ca, ra), (cb, rb) in combinations(sorted(classes.items()), 2):
        if all(h5(ra[0][3], rb[0][3]).values()):
            found[n] += 1
            print(f"N{n} k={len(ca)} DD={DD} H={H} is_223324343/223234334={n == 26 and {ca, cb} == wit}")
            for r in (ra, rb):
                print("   ", [q[:2] for q in r], "set", r[0][2], "gaps", gaps(r[0][2], n), "D", r[0][3]["D"])
print("H5 pair counts by N:", dict(found), "| total", sum(found.values()))
print("\n== N26 archive lookup, up to dihedral (file, group id, archived set) ==")
for lab, s in TARGETS.items():
    print(f"{lab} {s}: literal={any(h[2] == s for h in hits[lab])} hits={hits[lab] or 'ABSENT'}")
units = [u for u in range(1, 26) if gcd(u, 26) == 1 and {canon([u * x % 26 for x in s], 26) for s in RAW9} == wit]
print("unit multipliers mod 26 carrying the raw9 pair onto the H5 witness pair:", units or "none")
for lab, (a, b), n in (("H5 witness", WIT, 26), ("raw nine-delay seeds", RAW9, 26),
                       ("raw seven-delay seeds", RAW7, 26), ("Example 5.2 S,Q", (S32, Q32), 32)):
    compare(lab, a, b, n)
