import sys
sys.argv=[sys.argv[0],'3']
from dreg_perm import count
from math import comb
def bell(n):
    b=[1]
    for i in range(n): b.append(sum(comb(i,k)*b[k] for k in range(i+1)))
    return b
B=bell(30)
print("Kontrolle OEIS-API: nicht noetig; rein lokale Rechnung")
# 1. a_d(n) = B_{n-d+1} for n <= 2d ; excess at n = 2d+1 equals B_d ?
for d in range(2,9):
    ok_small=all(count(n,d)==B[max(n-d+1,0)] if n>=d else count(n,d)==1 for n in range(0,2*d+1))
    ex=count(2*d+1,d)-B[d+2]
    print('d=%d  a_d(n)=B_{n-d+1} for n<=2d: %s ;  a_d(2d+1)-B_{d+2} = %d  (B_d = %d)'%(d,ok_small,ex,B[d]))
# 2. excess at n=2d+2
for d in range(2,8):
    print('d=%d  excess at n=2d+2: %d'%(d,count(2*d+2,d)-B[d+3]))
