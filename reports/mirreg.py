"""m-irregular primes (MO 415124): p | B_{1, chi*omega^{-2}}, chi = character of Q(sqrt(-m)), m squarefree, m != 3 mod 4, so conductor 4m.
Method A (exact, small p): by Kummer p | B_{1,chi w^-2}  <=>  p | numerator of B_{p-2,chi}/(p-2) (with B_{k,chi} = N^(k-1) sum chi(a) B_k(a/N)).
Method B (fast): S = sum_{a<=N*p, gcd(a,Np)=1} chi(a) * omega(a)^(-2) * a with omega(a) = a^p mod p^2 (Teichmuller lift mod p^2);
                 B_{1,psi} = S/(N p), so p | B_{1,psi}  <=>  p^2 | S."""
import sys, math, numpy as np
from fractions import Fraction
def kron(D,n):   # Kronecker symbol (D/n) for n>0 via simple jacobi implementation
    if n==0: return 1 if abs(D)==1 else 0
    r=1
    while n%2==0:
        n//=2
        if D%2==0: return 0
        if D%8 in (3,5): r=-r
    # Jacobi (D/n), n odd positive
    a=D%n; 
    while a:
        while a%2==0:
            a//=2
            if n%8 in (3,5): r=-r
        a,n=n,a
        if a%4==3 and n%4==3: r=-r
        a%=n
    return r if n==1 else 0
def primes_upto(n):
    s=bytearray([1])*(n+1); s[0:2]=b'\0\0'
    for i in range(2,int(n**.5)+1):
        if s[i]: s[i*i::i]=bytearray(len(s[i*i::i]))
    return [i for i in range(n+1) if s[i]]
def sqfree(m): return all(m%(q*q) for q in range(2,int(m**.5)+1))
def chi_table(m):
    N=4*m; return N,np.array([kron(-N,a) for a in range(N)],dtype=np.int64)
def method_B(m,p,N,chi):
    f=N*p; a=np.arange(1,f+1,dtype=np.int64)
    c=chi[a%N]; ok=(c!=0)&(a%p!=0)
    a=a[ok]; c=c[ok]; p2=p*p
    # omega(a)^-2 = (a^p)^-2 mod p^2 = a^(-2p) ; exponent of the unit group mod p^2 is p(p-1): a^(-2p) = a^(p(p-1)-2p)
    e=p*(p-1)-2*p
    t=np.ones_like(a); base=a%p2; ee=e
    while ee:
        if ee&1: t=(t*base)%p2
        base=(base*base)%p2; ee>>=1
    S=int(((c*t%p2)*(a%p2)%p2).sum()%p2)   # sum psi(a)*a mod p^2
    return S%p==0 and S%p2==0, (S%p==0)
def bernoulli_numbers(n):
    B=[Fraction(0)]*(n+1); B[0]=Fraction(1)
    for m in range(1,n+1):
        B[m]=-sum(math.comb(m+1,k)*B[k] for k in range(m))/(m+1)
    return B
def method_A(m,p,N,chi,B):
    k=p-2
    def Bk(x): return sum(math.comb(k,j)*B[j]*x**(k-j) for j in range(k+1))   # B_1=-1/2 in B list
    S=sum(int(chi[a%N])*Bk(Fraction(a,N)) for a in range(1,N+1) if chi[a%N])
    Bchi=Fraction(N)**(k-1)*S
    val=Bchi/(p-2)
    return val.numerator%p==0
if __name__=='__main__':
    mode=sys.argv[1]
    if mode=='check':
        B=bernoulli_numbers(200); B[1]=Fraction(-1,2)
        bad=0;tot=0
        for m in (1,2,5,6,10,13,14,17,21,22):
            if m%4==3 or not sqfree(m): continue
            N,chi=chi_table(m)
            for p in primes_upto(150):
                if p<5 or m%p==0: continue
                a=method_A(m,p,N,chi,B); b,_=method_B(m,p,N,chi); tot+=1
                if a!=b: bad+=1; print('MISMATCH',m,p,a,b)
        print('checked',tot,'pairs (m,p); mismatches:',bad)
    else:
        X=int(sys.argv[2]); ms=[int(t) for t in sys.argv[3].split(',')] if ',' in sys.argv[3] else [m for m in range(1,int(sys.argv[3])+1) if m%4!=3 and sqfree(m)]
        P=[p for p in primes_upto(X) if p>=5]
        for m in ms:
            N,chi=chi_table(m); hits=[]; nonint=0
            for p in P:
                if m%p==0: continue
                good,int_ok=method_B(m,p,N,chi)
                if not int_ok: nonint+=1
                if good: hits.append(p)
            exp=sum(1/p for p in P if m%p)
            print('m=%d  primes<=%d: %d hits, sum 1/p = %.2f, non-integral cases: %d  hits: %s'%(m,X,len(hits),exp,nonint,hits),flush=True)
