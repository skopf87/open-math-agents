"""Random reduced 2D lattices L0, L1 (basis (1,0),(x,y), x in [0,1/2], y >= sqrt(1-x^2)); L0 x L1 has dimension 4.
Records ratio rho(L0 x L1)/(rho0*rho1), whether lambda1 is multiplicative, and the distance of pure tensors of deep holes."""
import numpy as np, math, sys
from lattice_cover import *
rng=np.random.default_rng(int(sys.argv[2]) if len(sys.argv)>2 else 1)
def rand_lat():
    x=rng.uniform(0,0.5); y=math.sqrt(1-x*x)+rng.exponential(0.7)
    if rng.random()<0.25: y=math.sqrt(1-x*x)+rng.uniform(0,0.15)       # include many near-hexagonal/near-boundary shapes
    return np.array([[1,0],[x,y]])
rows=[]; bad_l=0; bad_pt=0
for it in range(int(sys.argv[1])):
    B0,B1=rand_lat(),rand_lat(); L=tensor(B0,B1)
    rho,_=covering(L,3); r0,H0=covering(B0,3); r1,H1=covering(B1,3)
    if abs(min_norm(L,2)-min_norm(B0)*min_norm(B1))>1e-9: bad_l+=1
    pt=max(cvp_dist(L,np.kron(a,b),2) for a in H0 for b in H1)
    if abs(pt-r0*r1)>1e-6: bad_pt+=1
    rows.append((rho/(r0*r1),r0,r1,rho))
q=np.array([r[0] for r in rows])
print('pairs',len(rows),' ratio rho(L0xL1)/(rho0 rho1): min %.4f  max %.4f  median %.4f'%(q.min(),q.max(),np.median(q)))
print('lambda1 multiplicative violated in',bad_l,'pairs; pure tensor of deep holes at distance != rho0*rho1 in',bad_pt,'pairs')
i=int(q.argmin()); print('smallest ratio at rho0=%.4f rho1=%.4f rho=%.4f'%(rows[i][1],rows[i][2],rows[i][3]))
print('ratio >= 2 for all pairs:',bool((q>=2-1e-9).all()),'; rho >= rho0*rho1*2?')
