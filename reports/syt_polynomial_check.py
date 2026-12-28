"""Exact check of: sum over addable cells a of F_{lambda+a}(q) = [n+1]_q * F_lambda(q), F_mu(q) = sum_T q^maj(T)."""
import sys
sys.argv=[sys.argv[0],'0']
exec(open(__file__.replace('syt_polynomial_check','syt_maj_check')).read().split('bad=0; tot=0')[0])
def F(mu):
    N=sum(mu); p=[0]*(N*(N+1)//2+1)
    for T in syts(mu): p[maj(T,N)]+=1
    return p
def add(a,b):
    r=[0]*max(len(a),len(b))
    for i,x in enumerate(a): r[i]+=x
    for i,x in enumerate(b): r[i]+=x
    return r
def mulq(p,N):  # times [N]_q = 1+q+...+q^(N-1)
    r=[0]*(len(p)+N-1)
    for i,x in enumerate(p):
        for j in range(N): r[i+j]+=x
    return r
strip=lambda p:(lambda q:(q.pop() if False else q))(list(p))
def norm(p):
    p=list(p)
    while p and p[-1]==0: p.pop()
    return p
checked=0
for n in range(1,int(__import__('os').environ.get('NMAX','11'))+1):
    for lam in partitions(n):
        lhs=[]
        for mu in addable(lam): lhs=add(lhs,F(mu))
        if norm(lhs)!=norm(mulq(F(lam),n+1)): print('FAIL',lam); raise SystemExit(1)
        checked+=1
print('polynomial identity holds for',checked,'partitions, n <= ',n)
