import math
from cypari import pari
pari.allocatemem(2*10**9)
PR=[2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53]
def wQ(m):
    w=2
    for p in PR:
        if m%(p-1)==0:
            v=0;t=m
            while t%p==0: t//=p; v+=1
            w*=p**(1+v)
    return w
L=[p for p in pari('nflist("C4",[68000,70000],0)')]
print('C4 totally real fields with 68000<=disc<=70000:',[(str(p),int(pari.nfdisc(p))) for p in L])
for p in L:
    pari('default(realprecision,200)'); pari('K=lfuncreate(nfinit(%s))'%str(p))
    for k in (10,):
        pari('XX=lfun(K,%d)'%(1-k)); pari('QQ=bestappr(XX,10^80)'); q=pari('QQ')
        print('k=%d  zeta_K(1-k)='%k, q, ' den=',int(q.denominator()), ' 41 | den:', int(q.denominator())%41==0, ' w_40(Q)=',wQ(40),' w_40/16=',wQ(40)//16)
