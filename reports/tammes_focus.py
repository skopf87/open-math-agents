import sys, json, multiprocessing as mp
from tammes_density import *
def job(a):
    n,seed,R=a; b=best_for(n,R,seed=seed,top=5); return n,seed,R,b
if __name__=='__main__':
    ns=[int(x) for x in sys.argv[1].split(',')]; R=int(sys.argv[2]); out=sys.argv[3]
    jobs=[(n,s,R) for n in ns for s in (11,12)]
    with mp.Pool(4) as pool, open(out,'a') as f:
        for n,s,R,b in pool.imap_unordered(job,jobs):
            f.write(json.dumps({'n':n,'seed':s,'restarts':R,'chord':b,'theta_deg':theta_deg(b),'rho':n*density_from_dmin(b)})+'\n'); f.flush()
