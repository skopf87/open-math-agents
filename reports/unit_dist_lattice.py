"""Unit-distance sets with minimum degree k from the Gaussian-integer lattice (collinear triples ALLOWED).
Scale Z[i] by 1/sqrt(m): lattice vectors v with |v|^2 = m become unit vectors. S = {v in Z^2 : |v|^2 = m}, |S| = r_2(m).
P0 = lattice points of a disc of radius R; P = its k-core (repeatedly delete points with fewer than k neighbours in P).
Result: a finite plane set with all unit-distance degrees >= k, with its size n."""
import numpy as np, sys, math, time
def vectors(m):
    r=int(math.isqrt(m)); return [(a,b) for a in range(-r,r+1) for b in range(-r,r+1) if a*a+b*b==m]
def core(m,R,k):
    S=vectors(m); H=int(R)+1
    xs=np.arange(-H,H+1); X,Y=np.meshgrid(xs,xs,indexing='ij')
    A=(X*X+Y*Y<=R*R)
    pad=int(math.isqrt(m))
    while True:
        B=np.pad(A,pad)
        deg=np.zeros(A.shape,dtype=np.int32)
        for a,b in S:
            deg+=B[pad+a:pad+a+A.shape[0],pad+b:pad+b+A.shape[1]]
        keep=A&(deg>=k)
        if keep.sum()==A.sum(): return int(A.sum()),S
        A=keep
        if A.sum()==0: return 0,S
def smallest(m,k):
    S=vectors(m); lo=math.isqrt(m); hi=lo*4+4
    if core(m,hi,k)[0]==0: return None
    while hi-lo>1:
        mid=(lo+hi)//2
        if core(m,mid,k)[0]>0: hi=mid
        else: lo=mid
    return hi,core(m,hi,k)[0],len(S)
if __name__=='__main__':
    print('m, |S|=r2(m), k, R_min, n(core), 3^(k/2), k^3')
    for m in [1,5,25,65,325,1105,5525,32045]:
        K=len(vectors(m))
        for k in sorted({K//2,K//2-1,K//4}):
            if k<1: continue
            t=time.time(); r=smallest(m,k)
            if r: print(m,K,k,r[0],r[1],'%.3g'%(3**(k/2)),k**3,'(%.0fs)'%(time.time()-t),flush=True)
            else: print(m,K,k,'kein Kern bis R=4*sqrt(m)',flush=True)
