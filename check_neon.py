import ast, re, sys
from collections import Counter
from itertools import accumulate, combinations
from pathlib import Path

def load_seeds(path="H5.py"):
    txt = Path(path).read_text(encoding="utf-8")
    pm = re.search(r"""prefix\s*=\s*(['"])([^'"]+)\1""", txt)
    prefix = pm.group(2).split() if pm else ast.literal_eval(re.search(r"prefix\s*=\s*(\[[^\]]+\])", txt).group(1))
    short = ast.literal_eval(re.search(r"short\s*=\s*(\{[^}]*\})", txt).group(1))
    special = {}
    sm = re.search(r"special\s*=\s*(\{[^}]*\})", txt)
    if sm:
        special.update(ast.literal_eval(sm.group(1)))
    for k, v in re.findall(r"special\s*\[\s*(\d+)\s*\]\s*=\s*(\([^)]+\))", txt):
        special[int(k)] = ast.literal_eval(v)
    return prefix, short, special

def check_prefixes(prefix):
    assert len(prefix) == 16
    for r, p in enumerate(prefix):
        w = tuple(map(int, p))
        W = sum(w)
        assert set(w) <= {7, 8, 9} and 9 in w, f"bad digits in prefix[{r}]"
        assert w[0] != 8 and w[-1] != 8 and "888" not in p, f"8-run issue in prefix[{r}]"
        assert (r - W) % 8 == 0 and abs((r - W) // 8) <= 6 and W <= 52, f"bounds fail prefix[{r}]"

def build_pair(n, prefix, short, special):
    if n in special:
        out = []
        for s in special[n]:
            g = tuple(map(int, s))
            if sum(g) != n:
                raise ValueError(f"special[{n}] sum {sum(g)} != {n}: {s}")
            out.append(tuple(accumulate((0,) + g[:-1])))
        return out
    w_str = short.get(n, prefix[n % 16])
    w = tuple(map(int, w_str))
    if sum(w) > n or (n - sum(w)) % 8 != 0:
        raise ValueError(f"bad block word for {n}: {w_str}")
    w += (8,) * ((n - sum(w)) // 8)
    starts = tuple(accumulate((0,) + w[:-1]))
    return [tuple(s + u for s in starts for u in (0, a, 5)) for a in (2, 3)]

def invariants(n, A):
    if not A or A[0] != 0 or any(a >= b for a, b in zip(A, A[1:])) or A[-1] >= n:
        raise ValueError(f"invalid onsets for n={n}")
    g = tuple(b - a for a, b in zip(A, A[1:] + (n,)))
    if set(g) != {2, 3, 4}:
        raise ValueError(f"gaps {set(g)} != {{2,3,4}} at n={n}")
    if any(g == g[i:] + g[:i] for i in range(1, len(g))):
        raise ValueError(f"non-primitive at n={n}")
    H, dist = Counter(), {x: set() for x in A}
    for x, y in combinations(A, 2):
        r = min(y - x, n - (y - x))
        H[r] += 1; dist[x].add(r); dist[y].add(r)
    D = tuple(sorted(len(dist[x]) for x in A))
    A_set = set(A)
    pair_sums = Counter((y + z) % n for y in A for z in A)
    f_vals = []
    for x in A:
        fd = 1 + 2 * (len(A) - 1 - len(dist[x]))
        anti = 1 if (n % 2 == 0 and (x + n // 2) % n in A_set) else 0
        fp = pair_sums[(2 * x) % n] - anti
        assert fd == fp, f"f(x) identity failed at n={n}, x={x}"
        f_vals.append(fd)
    return Counter(g), H, sum(D), D, sum(f_vals), sum(v * v for v in f_vals)

def check_pair(n, prefix, short, special):
    A, B = build_pair(n, prefix, short, special)
    gA, HA, ddA, DA, sfA, sf2A = invariants(n, A)
    gB, HB, ddB, DB, sfB, sf2B = invariants(n, B)
    assert gA == gB and HA == HB and ddA == ddB and DA != DB, f"pair invariant fail at n={n}"
    assert sfA == sfB
    return sf2A - sf2B

def check_negative(n):
    seen = {}
    def gen(rem, cur):
        if rem == 0:
            yield cur; return
        for step in (2, 3, 4):
            if step <= rem:
                yield from gen(rem - step, cur + (step,))
    for g in gen(n, ()):
        if g != min(t[i:] + t[:i] for t in (g, g[::-1]) for i in range(len(g))):
            continue
        A = tuple(accumulate((0,) + g[:-1]))
        H = tuple(sorted(min(y - x, n - (y - x)) for x, y in combinations(A, 2)))
        D = tuple(sorted(len({min(abs(y - x), n - abs(y - x)) for y in A if y != x}) for x in A))
        assert seen.setdefault((H, sum(D)), D) == D, f"negative counterexample at n={n}"

def main(path="H5.py"):
    prefix, short, special = load_seeds(path)
    check_prefixes(prefix)
    for n in [*range(2, 26), 27]:
        check_negative(n)
    print("negative PASS (2..25, 27)")
    failures = []
    for n in [26, *range(28, 512)]:
        try:
            check_pair(n, prefix, short, special)
        except Exception as e:
            failures.append((n, str(e)))
    if failures:
        print(f"finite FAIL ({len(failures)} cases):")
        for n, msg in failures:
            print(f"  n={n}: {msg}")
    else:
        print("finite PASS (26, 28..511)")
    for r in range(16):
        v = [check_pair(16 * k + r, prefix, short, special) for k in range(32, 37)]
        b = v[1] - v[0]
        assert v == [v[0] + b * i for i in range(5)] and v[0] != 0 and b * v[0] >= 0, f"interp fail r={r}: {v}"
    print("interpolation PASS (r=0..15, k=32..36)")
    if failures:
        sys.exit(1)

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "H5.py")

