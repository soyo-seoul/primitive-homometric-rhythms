"""Check the cyclic extension and Claude's independent seed by direct enumeration."""
from pathlib import Path
from runpy import run_path
from itertools import groupby
f = run_path(str(Path(__file__).with_name("rhythms.py")))
check, P, Q = (f[k] for k in ("check","P","Q"))


def lift(m, seeds):
    return [tuple(3*i + (i in S) for i in range(m)) for S in seeds]


def cyclic(q, J):
    m = 25*q
    seeds = [{25*j+s for j in J for s in S} for S in (P,Q)]
    data = check(3*m, *lift(m,seeds))
    counts = [sum((2*j-r)%q in J for r in J) for j in J]
    a = min(counts)
    for k,(_,_,D,g) in zip((4,3),data):
        assert max(D)==m-1-(a-1)//2
        assert D.count(max(D))==k*counts.count(a)
        if all(i in J or (i+1)%q in J for i in range(q)):
            assert max(len(list(group)) for _,group in groupby(g+g)) <= 36
    return data[0][1]


def opus(m):
    U,V = {0,1,3},{0,4,9}
    A,B = ({u+v for u in U for v in T} for T in (V,{9-v for v in V}))
    a,b = check(3*m,*lift(m,(A,B)))
    assert a[2].count(m-1)==5 and b[2].count(m-1)==3
    if m>=27:
        assert a[2].count(m-4)==1 and b[2].count(m-4)==0
        assert a[1]==((m-1)*(m+27)//2-108 if m%2 else m*(m+27)//2-131)


if __name__=="__main__":
    if not __debug__: raise SystemExit("Run without -O")
    for m in range(25,151):
        opus(m)
    print("Claude seed PASS, 25..150")
    for q in (3,5,7):
        for mask in range(1,2**q-1):
            cyclic(q,{i for i in range(q) if mask>>i & 1})
    for q in (3,5,7,9,11,13,15):
        print(q,cyclic(q,set(range(1,q))))
    print("Cyclic blocks PASS")
