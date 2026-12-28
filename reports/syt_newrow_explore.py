import sys
sys.argv=[sys.argv[0],'0']
exec(open('syt_maj_check.py').read().split('bad=0; tot=0')[0])
import math
from fractions import Fraction
def g_vec(lam):
    n=sum(lam); mu=tuple(lam)+(1,); cnt=[0]*(n+1)
    for T in syts(mu): cnt[maj(T,n+1)%(n+1)]+=1
    return cnt
for n in range(1,9):
    for lam in partitions(n):
        g=g_vec(lam); d=len(syts(lam))
        print(n,lam,'d=',d,'g=',g,'sum=',sum(g),'max-min=',max(g)-min(g))
