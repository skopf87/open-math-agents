"""Analyse of non-Galois (S3) cubic fields: class number one and number of ramified primes. Input TSV columns: |D|, complex(1)/real(0), h, omega(D)."""
import sys, collections, math
rows=[tuple(map(int,l.split())) for l in open(sys.argv[1])]
X=max(r[0] for r in rows); print('fields:',len(rows),' max |D| =',X)
def block(sign,name):
    R=[r for r in rows if r[1]==sign]
    print('\n==',name,'(%d fields)'%len(R))
    # proportion of h=1 by decade ranges
    edges=[0,10**3,10**4,10**5,5*10**5,10**6,2*10**6]
    print(' range of |D|        fields   h=1     share')
    for lo,hi in zip(edges,edges[1:]):
        S=[r for r in R if lo<r[0]<=hi]
        if S: print(' (%8d,%8d] %7d %7d  %.3f'%(lo,hi,len(S),sum(1 for r in S if r[2]==1),sum(1 for r in S if r[2]==1)/len(S)))
    # max omega
    byw=collections.defaultdict(lambda:[0,0,None])
    for d,s,h,om in R:
        b=byw[om]; b[0]+=1
        if h==1:
            b[1]+=1
            if b[2] is None or d<b[2]: b[2]=d      # smallest |D| with this omega and h=1
    print(' omega(D)  fields  h=1  smallest |D| with h=1')
    for om in sorted(byw): print(' %7d %8d %5d  %s'%(om,byw[om][0],byw[om][1],byw[om][2]))
block(0,'totally real cubic fields (D>0)')
block(1,'complex cubic fields (D<0)')

# naive Cohen-Lenstra-type value prod_{k>=r+1} 1/zeta(k) (r = unit rank), for orientation only
import math
def zeta(k): return sum(n**-k for n in range(1,200000)) if k<4 else sum(n**-k for n in range(1,2000))
def prod(r): 
    v=1.0
    for k in range(r+1,60): v/=zeta(k)
    return v
print('\nnaive prod_{k>=r+1} 1/zeta(k): complex (r=1): %.3f   real (r=2): %.3f'%(prod(1),prod(2)))
