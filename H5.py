from itertools import accumulate,combinations
from collections import Counter
if not __debug__: raise SystemExit("enable assertions")
prefix="79 97889 97899 98899 997999 777879 7797 78897 789 97889 97899 9899 777779 77779 7779 779".split()
short={31:"7789",32:"7889",38:"77879",40:"78898",45:"777789",46:"777889",52:"7777879",53:"7787789",55:"7779799",57:"7889889",58:"7899889",60:"77777889",68:"78999989",74:"778989899"}
special={}
special[26]=('223324343', '223234334')
special[28]=('2233342324', '2233324243')
special[29]=('22232244233', '22223234324')
special[30]=('222322432224', '222322422243')
special[33]=('222232233444', '222223234344')
special[34]=('2222322243433', '2222232243343')
special[35]=('2222323433324', '2222323324334')
special[36]=('2222322443433', '2222322334434')
special[37]=('222223432322224', '222223322232244')
special[39]=('222223222443243', '222223222344234')
special[41]=('2222232432422324', '2222232422324324')
special[42]=('22222232222423433', '22222223222423343')
special[43]=('222222223432322224', '222222223322232244')
special[44]=('22222232243233433', '22222232233323434')
special[49]=('222222222223432322224', '222222222223322232244')
special[50]=('2222222222343334424', '2222222222333434244')
special[51]=('2222222222223432322224', '2222222222223322232244')
def make(n):
 if n in special:
  return [tuple(accumulate((0,)+tuple(map(int,s[:-1])))) for s in special[n]]
 w=tuple(map(int,short.get(n,prefix[n%16])))
 assert sum(w)<=n and (n-sum(w))%8==0
 w+=(8,)*((n-sum(w))//8)
 return [tuple(x+y for x in accumulate((0,)+w[:-1]) for y in (0,a,5)) for a in (2,3)]
def stats(n,A):
 g=tuple(b-a for a,b in zip(A,A[1:]+(n,)))
 assert set(g)=={2,3,4} and all(g!=g[i:]+g[:i] for i in range(1,len(g)))
 d={x:set() for x in A}
 H=Counter()
 for x,y in combinations(A,2):
  r=min(y-x,n-y+x)
  H[r]+=1;d[x].add(r);d[y].add(r)
 D=sorted(map(len,d.values()))
 return H,sum(D),D,Counter(g),sum((2*(len(A)-1-x)+1)**2 for x in D)
def check(n):
 a,b=[stats(n,x) for x in make(n)]
 assert a[:2]==b[:2] and a[2]!=b[2] and a[3]==b[3],n
 return a[4]-b[4]
def negative(n):
 seen={}
 def gaps(k):
  if not k:yield ()
  for i in (2,3,4):
   if i<=k:
    for tail in gaps(k-i):yield (i,)+tail
 for g in gaps(n):
  if g!=min(t[i:]+t[:i] for t in (g,g[::-1]) for i in range(len(g))):continue
  A=list(accumulate((0,)+g[:-1]))
  H=tuple(sorted(min(y-x,n-y+x) for x,y in combinations(A,2)))
  D=tuple(sorted(len({min(abs(y-x),n-abs(y-x)) for y in A if y!=x}) for x in A))
  assert seen.setdefault((H,sum(D)),D)==D,n
if __name__=="__main__":
 for n in [*range(2,26),27]:negative(n)
 for n in [26,*range(28,512)]:check(n)
 print("finite PASS")
 for r in range(16):
  v=[check(16*k+r) for k in range(32,36)]
  b=v[1]-v[0]
  assert v==[v[0]+b*i for i in range(4)] and v[0]!=0 and b*v[0]>=0
  print(r,prefix[r],v[0],b)
