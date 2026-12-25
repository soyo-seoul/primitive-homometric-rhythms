"""Primitive homometric rhythms. Pure Python 3.10+, no dependencies."""
from collections import Counter
from itertools import combinations

P = (0, 1, 3, 6, 7, 8, 12)
Q = (0, 1, 5, 6, 7, 9, 12)


def family(m, blocks=(0,)):
    J = set(blocks)
    if not J or min(J) != 0 or m < 50*max(J) + 25:
        raise ValueError("Use nonnegative block indices including 0 and m >= 50 max(J)+25")
    for seed in (P, Q):
        delayed = {25*j + s for j in J for s in seed}
        yield tuple(3*i + int(i in delayed) for i in range(m))


def metrics(n, A):
    """Direct distances. No autocorrelation, color or progression shortcut."""
    assert sorted(set(A)) == list(A) and 0 <= A[0] <= A[-1] < n
    gaps = tuple(b-a for a,b in zip(A, A[1:]+(A[0]+n,)))
    assert set(gaps) <= {2,3,4}
    assert not any(gaps == gaps[i:]+gaps[:i] for i in range(1,len(A)))
    local = {x:set() for x in A}
    H = Counter()
    for x,y in combinations(A,2):
        d = min(y-x, n-y+x)
        H[d] += 1
        local[x].add(d)
        local[y].add(d)
    D = sorted(map(len,local.values()))
    return H, sum(D), D, gaps


def check(n,A,B):
    a,b = metrics(n, A),metrics(n, B)
    assert a[:2] == b[:2] and a[2] != b[2], (n, a, b)
    return a,b


def test(m, J):
    a,b = check(3*m, *family(m,J))
    z = sum(not any(x-r in J and x+r in J for r in range(1,x+1)) for x in J)
    for data,k in zip((a,b),(4,3)):
        assert data[2].count(m-1) == k*z
        assert Counter(data[3]) == {2:4*len(J), 3:m-8*len(J), 4:4*len(J)}
    return a[1]


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O")
    for m in range(25, 151):
        test(m, {0})
    for mask in range(32):
        J = {0} | {i+1 for i in range(5) if mask >> i & 1}
        for delta in (0,1,25):
            test(50*max(J)+25+delta, J)
    print("PASS: 126 one-block and 96 variable-block checks")
    a,b = check(75,*family(25))
    print("N=75 DD", a[1])
    for data in (a,b):
        print("gaps", ''.join(map(str,data[3])), "D counts", sorted(Counter(data[2]).items()))
