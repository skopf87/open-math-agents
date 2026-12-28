"""Covering radius and deep holes of a lattice via periodic Delaunay triangulation (qhull). Rows of B = basis vectors."""
import numpy as np, itertools, math
from scipy.spatial import Delaunay
def gauss_reduce(B):
    b0,b1=B[0].copy(),B[1].copy()
    while True:
        if b0@b0>b1@b1: b0,b1=b1,b0
        m=round((b0@b1)/(b0@b0))
        if m==0: return np.array([b0,b1])
        b1=b1-m*b0
def covering(B,R=3):
    n=B.shape[0]; rng=range(-R,R+1)
    Z=np.array(list(itertools.product(rng,repeat=n)),dtype=float); P=Z@B
    tri=Delaunay(P)
    S=P[tri.simplices]                                   # (m,n+1,dim)
    A=2*(S[:,1:,:]-S[:,:1,:]); rhs=(S[:,1:,:]**2).sum(2)-(S[:,:1,:]**2).sum(2)
    # circumcenter c: A c = rhs  (A: m x n x dim, square since dim==n)
    ok=np.abs(np.linalg.det(A))>1e-9
    C=np.linalg.solve(A[ok],rhs[ok][...,None])[...,0]
    r=np.linalg.norm(C-S[ok][:,0,:],axis=1)
    coords=C@np.linalg.inv(B)                            # lattice coordinates of centres
    inner=np.all(np.abs(coords)<0.5+1e-9,axis=1)         # centres in a fundamental domain around 0
    rho=r[inner].max()
    holes=C[inner][r[inner]>rho-1e-7]
    return rho,holes
def cvp_dist(B,x,w=3):                                   # distance of x to the lattice (search around rounded coordinates)
    n=B.shape[0]; c=np.rint(x@np.linalg.inv(B))
    best=1e18
    for d in itertools.product(range(-w,w+1),repeat=n):
        v=(c+np.array(d))@B; best=min(best,float(np.linalg.norm(x-v)))
    return best
def min_norm(B,w=3):
    n=B.shape[0]; best=1e18
    for z in itertools.product(range(-w,w+1),repeat=n):
        if any(z):
            v=np.array(z,dtype=float)@B; best=min(best,float(np.linalg.norm(v)))
    return best
def tensor(B0,B1):
    return np.array([np.kron(a,b) for a in B0 for b in B1])
A2=np.array([[1,0],[-0.5,math.sqrt(3)/2]])
Z=lambda n: np.eye(n)
A3=np.array([[1,1,0],[0,1,1],[1,0,1]],dtype=float)/math.sqrt(2)*math.sqrt(2)  # fcc: min norm sqrt2
D4=np.array([[1,1,0,0],[0,1,1,0],[0,0,1,1],[1,-1,0,0]],dtype=float)
if __name__=='__main__':
    print('validation (known: Z^n sqrt(n)/2; A2 with min norm 1: 1/sqrt3 = %.4f; fcc min norm sqrt2: 1; D4 min norm sqrt2: 1)'%(1/math.sqrt(3)))
    for name,B,R in (('Z3',Z(3),2),('Z4',Z(4),2),('A2',A2,3),('A3(fcc)',A3,3),('D4',D4,2)):
        rho,h=covering(B,R); print(' %-8s rho=%.6f  deep holes (mod lattice, count of simplices): %d'%(name,rho,len(h)))
