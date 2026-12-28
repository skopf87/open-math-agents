import sys, math, collections
from fractions import Fraction
from cypari import pari
pari.allocatemem(3*10**9)
PR=[2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107,109,113,127,131,137,139,149,151,157,163,167,173,179,181,191,193,197,199,211,223,227,229,233,239,241,251]
def wQ(m):
    w=2
    for p in PR:
        if m%(p-1)==0:
            v=0;t=m
            while t%p==0: t//=p; v+=1
            w*=p**(1+v)
    return w
KS=(2,4,6,8,10,12)
# Bernoulli polynomial coefficients B_k(x)=sum_j C(k,j) B_j x^(k-j) with B_1=-1/2
def bern(j): 
    b=pari.bernfrac(j); return Fraction(int(b.numerator()),int(b.denominator()))
BN={j:bern(j) for j in range(0,14)}; BN[1]=Fraction(-1,2)
def Bk_of(k,x):                   # x Fraction
    return sum(math.comb(k,j)*BN[j]*x**(k-j) for j in range(k+1))
def zeta_quad(D,k,chi):           # zeta_K(1-k) for Q(sqrt D), D fundamental discriminant > 0, k even
    f=D
    S=sum(c*Bk_of(k,Fraction(a,f)) for a,c in chi)
    Bchi=Fraction(f)**(k-1)*S
    return (-BN[k]/k)*(-Bchi/k)
def fund_discs(N):
    for D in range(5,N+1):
        if D%4==1 and all(D%(q*q) for q in range(2,int(D**.5)+1)): yield D
        elif D%4==0 and (D//4)%4 in (2,3) and all((D//4)%(q*q) for q in range(2,int((D//4)**.5)+1)): yield D
stat=collections.defaultdict(lambda:{'n':0,'lcm':1,'fail_M0':0,'noninteger':0,'worst':None})
def record(d,k,lab,z):            # z Fraction
    M0=wQ(d*k); M=2**d*M0
    x=z*M
    s=stat[(d,k)]
    if x.denominator!=1: s['noninteger']+=1; s['worst']=lab; return
    den=z.denominator; s['n']+=1; s['lcm']=s['lcm']*den//math.gcd(s['lcm'],den)
    if (z*M0).denominator!=1: s['fail_M0']+=1
# degree 2
NQ=int(sys.argv[1]); 
for D in fund_discs(NQ):
    chi=[(a,int(pari.kronecker(D,a))) for a in range(1,D+1)]; chi=[(a,c) for a,c in chi if c]
    for k in KS: record(2,k,'D=%d'%D,zeta_quad(D,k,chi))
print('quadratic done',flush=True)
def zeta_lfun(pol,k,d):
    pari('K=lfuncreate(nfinit(%s))'%str(pol))
    pari('default(realprecision,60)'); mag=float(pari('abs(lfun(K,%d))'%(1-k)))
    digits=int(40+d*5+math.log10(max(mag,1))+math.log10(wQ(d*k)*2**d))
    pari('default(realprecision,%d)'%digits)
    pari('XX=%d*lfun(K,%d)'%(1,1-k)); pari('QQ=bestappr(XX,10^%d)'%(digits//2-5))
    q=pari('QQ'); 
    if str(pari('type(QQ)')) not in ('t_FRAC','t_INT'): return None
    return Fraction(int(q.numerator()),int(q.denominator()))
cnt=collections.Counter()
groups=[(3,"C3",int(sys.argv[2])),(3,"S3",int(sys.argv[3])),(4,"C4",int(sys.argv[4])),(4,"V4",int(sys.argv[5])),(4,"D4",int(sys.argv[6])),(4,"A4",int(sys.argv[7])),(4,"S4",int(sys.argv[8])),(5,"C5",int(sys.argv[9])),(5,"D5",int(sys.argv[10])),(5,"F5",int(sys.argv[11]))]
for d,G,N in groups:
    for p in pari('nflist("%s",[1,%d],0)'%(G,N)):
        cnt[(d,G)]+=1
        for k in KS:
            z=zeta_lfun(p,k,d)
            if z is None: stat[(d,k)]['noninteger']+=1; stat[(d,k)]['worst']=str(p); continue
            record(d,k,str(p),z)
    pari('default(realprecision,38)'); print('group',G,'done; fields so far',dict(cnt),flush=True)
print('\nfield counts:',dict(cnt))
print('d k  fields   M=2^d*w_{dk}(Q)   lcm(den)   M/lcm   fail(w_{dk}(Q) alone)   non-rational/non-integer')
for (d,k),s in sorted(stat.items()):
    M=2**d*wQ(d*k); print(d,k,s['n'],M,s['lcm'],M//s['lcm'],s['fail_M0'],s['noninteger'],s['worst'] or '')
