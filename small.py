from pathlib import Path
from runpy import run_path
from itertools import combinations
f=run_path(str(Path(__file__).with_name("rhythms.py")))
def example(m):
 for w in range(3,m//2+1):
    seen={}
    for tail in combinations(range(1,m),w-1):
        S=(0,)+tail
        C=tuple(sum((x+r)%m in S for x in S) for r in range(1,m//2+1))
        if min(tuple(sorted((x-i)%m for x in S)) for i in S)!=S:continue
        if any(all((x+i)%m in S for x in S) for i in S[1:]):continue
        A=tuple(3*i+(i in S) for i in range(m))
        h,dd,d,g=f["metrics"](3*m,A)
        if C in seen and d!=seen[C][1]:
            T=seen[C][0]
            f["check"](3*m,A,tuple(3*i+(i in T) for i in range(m)))
            return S,T,dd
        seen[C]=(S,d)
for m in range(9,18):
 print(m,example(m))
