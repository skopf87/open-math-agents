import sys,time
from dreg_perm import count
N=int(sys.argv[1])
for d in range(2,7):
    t=time.time(); row=[count(n,d) for n in range(0,N+1)]
    print('d=%d:'%d,row,'(%.1fs)'%(time.time()-t),flush=True)
