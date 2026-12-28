"""OEIS A342559: density records for n equal spheres touching the inside of a container sphere (best packing of n points on a sphere = Tammes problem).
rho(n) = n r^3 / (R^3 - (R-2r)^3), R = 1, r = s/(1+s), s = sin(theta/2), theta = best minimum angular separation of n points.
Heuristic: soft-min (Riesz-type) minimisation with increasing exponent from random starts, then SLSQP polish of the best candidates."""
import numpy as np, math, sys, json, time
from scipy.optimize import minimize
def unit(x): return x/np.linalg.norm(x,axis=1,keepdims=True)
def softmin_fg(xflat,n,p):
    x=xflat.reshape(n,3); nr=np.linalg.norm(x,axis=1,keepdims=True); y=x/nr
    D=y[:,None,:]-y[None,:,:]; d=np.sqrt((D**2).sum(2)); iu=np.triu_indices(n,1); dd=d[iu]
    L=-p*np.log(dd); mx=L.max(); w=np.exp(L-mx); S=w.sum(); F=(mx+np.log(S))/p; w/=S
    coef=np.zeros((n,n)); coef[iu]=-w/dd           # dF/dd_ij
    coef=coef+coef.T
    gy=(coef/np.where(d>0,d,1))[:,:,None]*D        # sum_j dF/dd_ij * (yi-yj)/d_ij
    gy=gy.sum(1)
    gx=(gy-(gy*y).sum(1,keepdims=True)*y)/nr
    return F,gx.ravel()
def dmin(y):
    n=len(y); D=np.linalg.norm(y[:,None,:]-y[None,:,:],axis=2); D[np.arange(n),np.arange(n)]=9; return D.min()
def descend(n,rng,ps=(4,16,64,256,1024,4096)):
    x=rng.normal(size=(n,3)).ravel()
    for p in ps:
        r=minimize(softmin_fg,x,args=(n,p),jac=True,method='L-BFGS-B',options={'maxiter':400})
        x=r.x
    y=unit(x.reshape(n,3)); return y
def polish(y,iters=200):
    n=len(y)
    for _ in range(8):
        d0=dmin(y); D=np.linalg.norm(y[:,None,:]-y[None,:,:],axis=2)
        I,J=np.where(np.triu(D<1.6*d0,1))
        def cons_in(z): Y=z[:-1].reshape(n,3); return ((Y[I]-Y[J])**2).sum(1)-z[-1]
        def cons_eq(z): Y=z[:-1].reshape(n,3); return (Y**2).sum(1)-1
        z0=np.concatenate([y.ravel(),[d0**2]])
        r=minimize(lambda z:-z[-1],z0,jac=lambda z:np.concatenate([np.zeros(3*n),[-1.0]]),method='SLSQP',
                   constraints=[{'type':'ineq','fun':cons_in},{'type':'eq','fun':cons_eq}],options={'maxiter':iters,'ftol':1e-14})
        yn=unit(r.x[:-1].reshape(n,3))
        if dmin(yn)>d0+1e-12: y=yn
        else: break
    return y
def density_from_dmin(d):                      # d = chordal distance of unit-sphere points
    s=d/2.0                                      # sin(theta/2) = chord/2
    r=s/(1+s); return r**3/(1-(1-2*r)**3)      # = rho(n)/n, multiply by n for the density
def best_for(n,restarts,seed=0,top=3):
    rng=np.random.default_rng(seed*1000+n)
    cands=[]
    for _ in range(restarts):
        y=descend(n,rng); cands.append((dmin(y),y))
    cands.sort(key=lambda t:-t[0]); best=0
    for d,y in cands[:top]:
        yp=polish(y); best=max(best,dmin(yp),d)
    return best
def theta_deg(chord): return math.degrees(2*math.asin(chord/2))
if __name__=='__main__':
    for n,known in ((12,63.4349),(13,57.1367),(14,55.6706),(24,43.6908)):
        t=time.time(); b=best_for(n,12); print('n=%d  found theta=%.4f deg  known %.4f   [%.1fs]'%(n,theta_deg(b),known,time.time()-t),flush=True)
