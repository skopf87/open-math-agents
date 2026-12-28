import numpy as np, math, time
from lattice_cover import *
t=time.time()
for name,B0,B1,R in (('A2xA3',A2,A3,2),('Z2xA3',Z(2),A3,2)):
    L=tensor(B0,B1); rho,H=covering(L,R); r0,_=covering(B0,3); r1,_=covering(B1,3)
    _,H0=covering(B0,3); _,H1=covering(B1,3)
    pt=max(cvp_dist(L,np.kron(a,b),1) for a in H0[:4] for b in H1[:4])
    print('%s dim %d: rho(L0)=%.4f rho(L1)=%.4f rho(L0xL1)=%.5f ratio=%.4f ; pure-tensor-hole distance %.4f ; lambda1 %.4f vs %.4f  [%.0fs]'%(name,L.shape[0],r0,r1,rho,rho/(r0*r1),pt,min_norm(L,1),min_norm(B0)*min_norm(B1),time.time()-t),flush=True)
