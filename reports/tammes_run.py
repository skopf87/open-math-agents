import sys, json, time, multiprocessing as mp
from tammes_density import *
def job(a):
    n,R=a; t=time.time(); b=best_for(n,R,seed=1,top=4); return n,R,b,time.time()-t
if __name__=='__main__':
    lo,hi,out=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]
    def restarts(n): return 600 if n<=30 else 300 if n<=60 else 150
    jobs=[(n,restarts(n)) for n in range(lo,hi+1)]
    with mp.Pool(4) as pool, open(out,'a') as f:
        for n,R,b,dt in pool.imap_unordered(job,jobs):
            f.write(json.dumps({'n':n,'restarts':R,'chord':b,'theta_deg':theta_deg(b),'rho':density_from_dmin(b),'sec':round(dt,1)})+'\n'); f.flush()
