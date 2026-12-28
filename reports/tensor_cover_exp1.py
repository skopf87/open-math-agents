import numpy as np, math, time
from lattice_cover import *
def show(name,B0,B1,R=3):
    L=tensor(B0,B1); t=time.time(); rho,h=covering(L,R); r0,_=covering(B0,3 if B0.shape[0]<3 else 2); r1,_=covering(B1,3 if B1.shape[0]<3 else 2)
    l0,l1,l=min_norm(B0),min_norm(B1),min_norm(L,2)
    # is some pure tensor of deep holes of the factors a deep hole of the product?
    _,H0=covering(B0,3 if B0.shape[0]<3 else 2); _,H1=covering(B1,3 if B1.shape[0]<3 else 2)
    best=max(cvp_dist(L,np.kron(a,b),2) for a in H0[:6] for b in H1[:6])
    print('%-8s rho(L0)=%.4f rho(L1)=%.4f rho(L0 x L1)=%.5f ratio rho/(rho0 rho1)=%.4f | lambda: %.4f vs %.4f | pure-tensor hole dist %.4f (=rho? %s) [%.1fs]'%(name,r0,r1,rho,rho/(r0*r1),l,l0*l1,best,abs(best-rho)<1e-6,time.time()-t),flush=True)
show('Z2xA2',Z(2),A2,3)
show('A2xA2',A2,A2,3)
show('Z2xZ2',Z(2),Z(2),2)
