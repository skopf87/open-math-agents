"""Check, for all mu |- N <= NMAX and all r, that
   #{T in SYT(mu): maj(T) = r mod N} = (1/N) * sum_{e | N} c_e(r) * chi^mu(e^{N/e}),
c_e(r) = Ramanujan sum, chi^mu by Murnaghan-Nakayama (Kraskiewicz-Weyman: this count is the multiplicity of S^mu in Ind_{C_N}^{S_N} chi^r)."""
import sys, os
from functools import lru_cache
from math import gcd
sys.argv=[sys.argv[0],'0']
exec(open('syt_maj_check.py').read().split('bad=0; tot=0')[0])
def mobius(n):
    r=1;p=2
    while p*p<=n:
        if n%p==0:
            n//=p
            if n%p==0: return 0
            r=-r
        p+=1
    return -r if n>1 else r
def ram(e,r):  # Ramanujan sum c_e(r) = sum_{d | gcd(e,r)} mu(e/d) d  (r = 0 allowed: gcd(e,0)=e)
    g=gcd(e,r); return sum(mobius(e//d)*d for d in range(1,g+1) if g%d==0)
@lru_cache(None)
def chi(mu,e):
    """character of S^mu at the class (e^{|mu|/e}); mu tuple, e divides |mu|"""
    if sum(mu)==0: return 1
    L=len(mu); beta=frozenset(mu[i]+(L-1-i) for i in range(L))
    tot=0
    for b in beta:
        if b-e>=0 and (b-e) not in beta:
            sign=(-1)**sum(1 for x in beta if b-e<x<b)
            nb=sorted((beta-{b})|{b-e},reverse=True)
            new=tuple(x-(L-1-i) for i,x in enumerate(nb))
            new=tuple(p for p in new if p>0)
            tot+=sign*chi(new,e)
    return tot
NMAX=int(os.environ.get('NMAX','10')); cnt=0
for N in range(1,NMAX+1):
    for mu in partitions(N):
        g=[0]*N
        for T in syts(mu): g[maj(T,N)%N]+=1
        for r in range(N):
            s=sum(ram(e,r)*chi(mu,e) for e in range(1,N+1) if N%e==0)
            assert s%N==0 and s//N==g[r], (mu,r,g[r],s/N)
        cnt+=1
print('formula verified for',cnt,'partitions, N <=',NMAX)
