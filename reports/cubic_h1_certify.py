import sys,time
from cypari import pari
pari.allocatemem(2*10**9)
X=int(sys.argv[1]); t=time.time(); n=0; bad=0; h1=0
for p in pari('nflist("S3",[1,%d],-1)'%X):
    bnf=pari.bnfinit(p,1); n+=1
    if int(bnf.bnf_get_no())==1: h1+=1
    ok=int(pari.bnfcertify(bnf))
    if ok!=1: bad+=1; print('NOT certified',p)
print('X=%d fields=%d class-number-one=%d certification failures=%d time=%.0fs'%(X,n,h1,bad,time.time()-t))
