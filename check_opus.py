import re, sys
from collections import Counter

def need(ok, msg):
    if not ok:
        raise SystemExit("FAIL: " + str(msg))

path = sys.argv[1] if len(sys.argv) > 1 else "H5.py"
with open(path, encoding="utf-8") as fh:
    src = fh.read()
Q = "[\"']"
prefix = re.search(r"prefix\s*=\s*" + Q + r"([789\s]+)" + Q, src).group(1).split()
body = re.search(r"short\s*=\s*\{(.*?)\}", src, re.S).group(1)
short = {int(n): w for n, w in
         re.findall(r"(\d+)\s*:\s*" + Q + "([789]+)" + Q, body)}
special = {int(n): (a, b) for n, a, b in re.findall(
    r"special\[(\d+)\]\s*=\s*\(\s*" + Q + "([234]+)" + Q +
    r"\s*,\s*" + Q + "([234]+)" + Q, src)}
need((len(prefix), len(short), len(special)) == (16, 14, 17), "seed parse")

def onsets(gaps):
    out, p = [], 0
    for g in gaps:
        out.append(p)
        p += g
    return out, p

def measure(n, A):
    full, half = (1 << n) - 1, (1 << (n // 2 + 1)) - 2
    m = sum(1 << x for x in A)
    r = sum(1 << (-x % n) for x in A)
    def rot(z, s):
        return ((z >> s) | (z << (n - s))) & full
    def pop(z):
        return bin(z).count("1")
    # An antipodal pair is counted twice, consistently for every set.
    H = tuple(pop(m & rot(m, u)) for u in range(1, n // 2 + 1))
    D = [pop((rot(m, x) | rot(r, -x % n)) & half) for x in A]
    return H, D

def build(n):
    if n in special:
        res = []
        for s in special[n]:
            A, total = onsets(map(int, s))
            need(total == n, ("special sum", n))
            res.append(A)
        return res
    w = [int(c) for c in short.get(n, prefix[n % 16])]
    q, rem = divmod(n - sum(w), 8)
    need(q >= 0 and rem == 0, ("block sum", n))
    S, _ = onsets(w + [8] * q)
    return [[s + o for s in S for o in (0, a, 5)] for a in (2, 3)]

def pair(n):
    res = []
    for A in build(n):
        g = "".join(str((y - x) % n) for x, y in zip(A, A[1:] + A[:1]))
        need(set(g) == set("234"), ("gaps", n))
        need(g not in (g + g)[1:-1], ("primitive", n))
        H, D = measure(n, A)
        f2 = sum((1 + 2 * (len(A) - 1 - d)) ** 2 for d in D)
        res.append((H, sum(D), Counter(g), sorted(D), f2))
    a, b = res
    need(a[:3] == b[:3], ("H/DD/gap histogram", n))
    need(a[3] != b[3], ("D equal", n))
    return a[4] - b[4]

def negative(n):
    seen, stack = {}, [(0, ())]
    while stack:
        p, A = stack.pop()
        if p == n:
            H, D = measure(n, A)
            D = tuple(sorted(D))
            need(seen.setdefault((H, sum(D)), D) == D, ("negative", n, A))
            continue
        for g in (2, 3, 4):
            if p + g <= n:
                stack.append((p + g, A + (p,)))

def structure(r, which):
    off = (0, 2 + which, 5)
    w = [int(c) for c in prefix[r]]
    S, W = onsets(w)
    need((r - W) % 8 == 0, ("residue", r))
    # progression = (start, slope, constant); length = slope*k + constant
    P = [(s + o, 0, 1) for s in S for o in off]
    P += [(W + o, 2, (r - W) // 8) for o in off]
    cuts, terms = {(0, 0)}, {}
    for c, u, v in P:
        cuts.add((u, v))
        terms[c] = []
        for e in (-1, 0, 1):
            for a, p, q in P:
                for b, s, t in P:
                    B, rem = divmod(2 * c + e * r - a - b, 8)
                    if rem:
                        continue
                    need(abs(B) <= 16, ("B bound", r))
                    terms[c].append((e, B, a == b, p, q, s, t))
                    for x, y in ((0, 0), (p, q), (s, t), (p + s, q + t)):
                        need(x % 2 == 0, "integer slope")
                        cuts.add((x // 2 - e, -((B - y) // 2)))
    need(max(abs(y) for _, y in cuts) <= 14, ("cut bound", r))
    for k in (32, 33):
        n, got = 16 * k + r, {}
        for c, u, v in P:
            for i in range(u * k + v):
                total = 0
                for e, B, same, p, q, s, t in terms[c]:
                    z, la, lb = 2 * i + 2 * e * k + B, p * k + q, s * k + t
                    total += (max(0, z + 1) - max(0, z + 1 - la)
                              - max(0, z + 1 - lb) + max(0, z + 1 - la - lb))
                    if e and same and z % 2 == 0 and 0 <= z // 2 < la:
                        total -= 1
                got[c + 8 * i] = total
        A = build(n)[which]
        _, D = measure(n, A)
        need(got == {x: 1 + 2 * (len(A) - 1 - d) for x, d in zip(A, D)},
             ("progression formula", n))

if __name__ == "__main__":
    for n in [*range(2, 26), 27]:
        negative(n)
    print("negative PASS: 2..25, 27")
    for n in [26, *range(28, 512)]:
        pair(n)
    print("positive PASS: 26, 28..511")
    for r in range(16):
        structure(r, 0)
        structure(r, 1)
        v = [pair(16 * k + r) for k in range(32, 36)]
        b = v[1] - v[0]
        need(v == [v[0] + b * i for i in range(4)], ("affine", r, v))
        need(v[0] != 0 and b * v[0] >= 0, ("sign", r, v))
        for k in (36, 37, 50, 64):
            need(pair(16 * k + r) == v[0] + b * (k - 32), ("holdout", r, k))
        print(r, prefix[r], v[0], b)
    print("ALL PASS")

