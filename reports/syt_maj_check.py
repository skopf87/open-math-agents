import itertools, sys
from functools import lru_cache
def partitions(n, m=None):
    if m is None: m=n
    if n==0: yield (); return
    for k in range(min(n,m),0,-1):
        for p in partitions(n-k,k): yield (k,)+p
def syts(shape):
    """all standard Young tableaux as dict cell->entry, via removing the largest entry"""
    n=sum(shape)
    @lru_cache(None)
    def rec(sh):
        m=sum(sh)
        if m==0: return [()]
        out=[]
        for i,r in enumerate(sh):
            if r>0 and (i==len(sh)-1 or sh[i+1]<r):   # removable corner in row i
                sub=list(sh); sub[i]-=1
                while sub and sub[-1]==0: sub.pop()
                for t in rec(tuple(sub)):
                    out.append(t+((i,r-1,m),))   # cell (row i, col r-1) holds m
        return out
    return rec(tuple(shape))
def maj(T,N):
    # descent i: i+1 appears in a strictly lower row than i
    row={e:r for (r,c,e) in T}
    return sum(i for i in range(1,N) if row[i+1]>row[i])
def addable(sh):
    res=[]
    for i in range(len(sh)+1):
        r=sh[i] if i<len(sh) else 0
        if i==0 or sh[i-1]>r:
            new=list(sh)+[0] if i==len(sh) else list(sh)
            new[i]+=1; res.append(tuple(new))
    return res
bad=0; tot=0
for n in range(1,int(sys.argv[1])+1):
    for lam in partitions(n):
        d=len(syts(lam))
        adds=addable(lam)
        cnt=[0]*(n+1)
        for mu in adds:
            for T in syts(mu):
                cnt[maj(T,n+1)%(n+1)]+=1
        tot+=1
        for r in range(n+1):
            if cnt[r]!=d:
                bad+=1; print('FAIL',lam,'r',r,'d',d,'got',cnt[r]); break
print('partitions checked',tot,'failures',bad)
