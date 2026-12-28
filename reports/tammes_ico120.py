"""n = 120: generic orbit of the full icosahedral group I_h (order 120) acting on one point p; maximise the minimum distance over p (2 parameters).
Also tests other orbit-unions: 12+20+30+60 etc. are not tried here."""
import numpy as np, math, itertools
from scipy.optimize import minimize
phi=(1+5**.5)/2
def rot(axis,ang):
    a=np.array(axis,float); a/=np.linalg.norm(a); K=np.array([[0,-a[2],a[1]],[a[2],0,-a[0]],[-a[1],a[0],0]])
    return np.eye(3)+math.sin(ang)*K+(1-math.cos(ang))*K@K
G=[np.eye(3)]
gens=[rot((0,1,phi),2*math.pi/5),rot((1,1,1),2*math.pi/3)]
changed=True
while changed:
    changed=False
    for g in list(G):
        for h in gens:
            m=h@g
            if not any(np.allclose(m,x,atol=1e-9) for x in G): G.append(m); changed=True
print('rotation group order',len(G))
Ih=G+[-g for g in G]; print('I_h order',len(Ih))
def orbit(p): return np.array([g@p for g in Ih])
def dmin_pts(P):
    D=np.linalg.norm(P[:,None,:]-P[None,:,:],axis=2); D[np.arange(len(P)),np.arange(len(P))]=9; return D.min()
def obj(v):
    th,ph=v; p=np.array([math.sin(th)*math.cos(ph),math.sin(th)*math.sin(ph),math.cos(th)]); return -dmin_pts(orbit(p))
rng=np.random.default_rng(1); best=0;bp=None
for k in range(300):
    v0=[math.acos(rng.uniform(-1,1)),rng.uniform(0,2*math.pi)]
    r=minimize(obj,v0,method='Nelder-Mead',options={'xatol':1e-12,'fatol':1e-14,'maxiter':2000})
    if -r.fun>best: best=-r.fun;bp=r.x
P=orbit(np.array([math.sin(bp[0])*math.cos(bp[1]),math.sin(bp[0])*math.sin(bp[1]),math.cos(bp[0])]))
print('best I_h-orbit of 120 points: chord %.8f  theta %.5f deg  distinct points %d'%(best,math.degrees(2*math.asin(best/2)),len({tuple(np.round(q,6)) for q in P})))
s=best/2; r=s/(1+s); rho=120*r**3/(1-(1-2*r)**3)
print('rho(120) for this packing = %.6f   (rho(98) found = 0.555178, random-search rho(120) = 0.554781)'%rho)
