"""Box construction: P = {(x,y) in Z^2 : 0<=x,y<=L}, L = ceil(2*sqrt(m)); scaled by 1/sqrt(m) the vectors of S = {|v|^2=m} are unit vectors.
Claim: every point of P has >= r_2(m)/4 neighbours p+v (v in S) inside P, so P is a unit-distance set with minimum degree >= r_2(m)/4.
Check by direct computation for small m, then tabulate n against 2^k and 3^(k/2)."""
import math
def S_of(m):
    r=math.isqrt(m); return [(a,b) for a in range(-r,r+1) for b in range(-r,r+1) if a*a+b*b==m]
def box_min_degree(m):
    L=math.isqrt(4*m); 
    if L*L<4*m: L+=1            # L = ceil(2 sqrt m)
    S=S_of(m); best=10**9
    for x in range(L+1):
        for y in range(L+1):
            d=sum(1 for a,b in S if 0<=x+a<=L and 0<=y+b<=L)
            best=min(best,d)
    return L,len(S),best
for m in (1,5,13,25,65,85,325):
    L,K,md=box_min_degree(m); print('m=%d |S|=%d L=%d n=%d min degree=%d  >= |S|/4=%d : %s'%(m,K,L,(L+1)**2,md,K//4,md>=K//4))
print()
primes=[p for p in range(5,200) if p%4==1 and all(p%q for q in range(2,int(p**.5)+1))]
print('j  m  k=r2(m)/4=2^j  n_box=(ceil(2 sqrt m)+1)^2   3^(k/2)   2^k')
m=1
for j,p in enumerate(primes[:8],1):
    m*=p; k=2**j; L=math.isqrt(4*m)+(0 if math.isqrt(4*m)**2==4*m else 1); n=(L+1)**2
    print(j,m,k,n,'%.3g'%(3**(k/2)),'%.3g'%(2.0**k),'  box smaller than 3^(k/2): ',n<3**(k/2))
