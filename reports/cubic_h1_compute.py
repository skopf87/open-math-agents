import sys, multiprocessing as mp
def work(rng):
    a,b=rng
    from cypari import pari
    pari.allocatemem(10**9)
    out=[]
    for p in pari('nflist("S3",[%d,%d],-1)'%(a,b)):
        bnf=pari.bnfinit(p,1)
        D=int(bnf.nf_get_disc()) if hasattr(bnf,'nf_get_disc') else int(pari.nfdisc(p))
        h=int(bnf.bnf_get_no())
        om=len(pari.factor(abs(D))[0])
        out.append((abs(D),1 if D<0 else 0,h,om))   # sign flag: 1 = complex (D<0), 0 = totally real
    return out
if __name__=='__main__':
    X=int(sys.argv[1]); W=int(sys.argv[2])
    rngs=[(a,min(a+W-1,X)) for a in range(1,X+1,W)]
    with mp.Pool(4) as pool, open(sys.argv[3],'w') as f:
        done=0
        for res in pool.imap(work,rngs):
            for r in res: f.write('%d\t%d\t%d\t%d\n'%r)
            done+=1
            if done%10==0: f.flush(); print('chunks',done,'/',len(rngs),flush=True)
