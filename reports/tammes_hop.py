import sys, json, time, numpy as np, multiprocessing as mp
from tammes_density import *
def hop_run(a):
    n,seed,starts,hops=a; rng=np.random.default_rng(seed)
    cur=None;curd=0
    for _ in range(starts):
        y=descend(n,rng); d=dmin(y)
        if d>curd: cur,curd=y,d
    cur=polish(cur); curd=dmin(cur); t0=time.time()
    for h in range(hops):
        sig=rng.choice([0.01,0.03,0.08]); y=unit(cur+sig*rng.normal(size=cur.shape))
        y=descend_from(y); d=dmin(y)
        if d>curd-2e-4:                       # candidate for polishing
            yp=polish(y); dp=dmin(yp)
            if dp>curd: cur,curd=yp,dp
    return n,seed,curd
def descend_from(y,ps=(256,1024,4096)):
    x=y.ravel()
    for p in ps:
        r=minimize(softmin_fg,x,args=(len(y),p),jac=True,method='L-BFGS-B',options={'maxiter':400}); x=r.x
    return unit(x.reshape(len(y),3))
if __name__=='__main__':
    n=int(sys.argv[1]); starts=int(sys.argv[2]); hops=int(sys.argv[3]); out=sys.argv[4]
    with mp.Pool(4) as pool, open(out,'a') as f:
        for n_,s,d in pool.imap_unordered(hop_run,[(n,100+s,starts,hops) for s in range(4)]):
            f.write(json.dumps({'n':n_,'seed':s,'chord':d,'theta_deg':theta_deg(d),'rho':n_*density_from_dmin(d)})+'\n'); f.flush()
