"""Independent bit-vector referee. No generator imports, run with plain python."""
from pathlib import Path
from itertools import product,groupby
from collections import Counter
if not __debug__: raise RuntimeError("Enable assertions")
P,Q=(0,1,3,6,7,8,12),(0,1,5,6,7,9,12)
S,T=(0,1,3,4,5,7,9,10,12),(0,1,3,5,6,8,9,10,12)
def rot(x,i,n):
    return (x>>i)|((x&((1<<i)-1))<<(n-i))
def bitset(m,U):
    return sum(1<<(3*i+(i in U)) for i in range(m))
def period(x,n):
    return any(n%i==0 and rot(x,i,n)==x for i in range(1,n//2+1))
def stats(m,U):
    n=m*3
    x=bitset(m,U)
    assert x.bit_count()==m and not period(x,n)
    gaps=[3+((i+1)%m in U)-(i in U) for i in range(m)]
    assert set(gaps)=={2,3,4}
    # Two opposite traversals count directed distances. Fold by OR once per row.
    counts=[0]*n
    for r in range(1,n//2+1):
        a,b=rot(x,r,n),rot(x,n-r,n)
        v=x&(a|b)
        while v:
            t=v&-v
            counts[t.bit_length()-1]+=1
            v-=t
    H=tuple((x&rot(x,r,n)).bit_count() for r in range(1,n))
    D=Counter(c for c in counts if c)
    assert D.total()==m
    dd=sum(counts)
    assert dd==formula(m,U)
    return H,dd,Counter(gaps),D,gaps
def formula(m,U):
    w=len(U)
    if m%2:return (m*(m-1)+3*w*(m-w))//2
    h=m//2
    split=Counter(i%2 for i in U)
    mismatch=sum((i in U)!=((i+h) in U) for i in range(h))
    return m*h+w*(m-w)-mismatch+sum(v*(h-v) for v in split.values())
def pair(m,U,V):
    a,b=stats(m,U),stats(m,V)
    assert a[:3]==b[:3] and a[3]!=b[3],(m,U,V)
    return a,b
def blocks(q,J):
    m=25*q
    R=[sum((2*j-r)%q in J for r in J) for j in J]
    for k,y in zip((4,3),pair(m,*({25*j+s for j in J for s in seed} for seed in (P,Q)))):
        assert max(y[3])==m-1-(min(R)-1)//2
        assert y[3][max(y[3])]==k*R.count(min(R))
        if all(j in J or (j+1)%q in J for j in range(q)):
            assert max(len(list(g)) for _,g in groupby(y[4]*2))<=36
rows=[]
for line in Path(__file__).with_name("PROOF.md").read_text(encoding="utf8").splitlines():
    if line.startswith("|1") and line[2].isdigit():
        m,A,B,dd=line.strip("|").split("|")
        assert pair(int(m),set(map(int,A.split(","))),set(map(int,B.split(","))))[0][1]==int(dd)
        rows.append(int(m))
        print("table",m,dd)
assert rows==list(range(12,18))
for m in range(18,105):
    a,b=pair(m,S,T)
    if m<25:
        assert (a[3][m-1],b[3][m-1])==[(4,0),(1,0),(3,0),(3,1),(4,2),(4,2),(5,3)][m-18]
    else:
        assert a[1]==((m-1)*(m+27)//2-108 if m%2 else m*(m+27)//2-131)
        assert (a[3][m-1],b[3][m-1])==(5,3)
        c,d=pair(m,P,Q)
        assert (c[3][m-1],d[3][m-1])==(4,3)
print("seeds and formulas PASS")
for q in (3,5,7,9):
    t=0
    for mask in range(1,2**q-1):
        if mask!=min(rot(mask,r,q) for r in range(q)) or period(mask,q):continue
        blocks(q,{i for i in range(q) if mask>>i&1})
        t+=1
    print("cyclic q",q,"aperiodic classes",t,flush=True)
for q in (11,15,21):
    blocks(q,set(range(1,q)))
for m in range(1,15):
    for mask in range(1<<m):
        U={i for i in range(m) if mask>>i&1}
        x=bitset(m,U)
        assert formula(m,U)==sum((x&(rot(x,r,3*m)|rot(x,3*m-r,3*m))).bit_count() for r in range(1,3*m//2+1))
print("PASS including 32766 binary patterns")

# Additional test of the orbit count using canonical cyclic gap words.
def bracelet(U,q):
    bits={25*j+s for j in range(q) if U[0]>>j&1 for s in U[1]}
    word=bytes(3+((i+1)%(25*q) in bits)-(i in bits) for i in range(25*q))
    return min(y[i:]+y[:i] for y in (word,word[::-1]) for i in range(len(y)))
for q in (3,5,7,11):
    pairs=set()
    for mask in range(1,2**q-1):
        if min(rot(mask,r,q) for r in range(q))!=mask:continue
        pairs.add(frozenset(bracelet((mask,U),q) for U in (P,Q)))
    assert len(pairs)==(2**q-2)//q
    assert len(set.union(*(set(p) for p in pairs)))==2*len(pairs)
    print("orbits", q, len(pairs))
# Compare printed diversity distributions in the proof with the direct bit counts.
import re
table=Path(__file__).with_name("PROOF.md").read_text(encoding="utf8").splitlines()
for m in range(12,18):
    A,B=next(l for l in table if l.startswith(f"|{m}|")).split("|")[2:4]
    row=next(l for l in table if l.startswith(f"| {m} |")).split("|")[2:4]
    for delays,cell in zip([A,B],row):
        assert stats(m,set(map(int,delays.split(","))))[3]==dict((int(k),int(v)) for k,v in re.findall(r"\((\d+),(\d+)\)",cell))
print("Printed frequency tables PASS")
