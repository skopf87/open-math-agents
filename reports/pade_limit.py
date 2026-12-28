"""MO 446163: estimate L = lim_{t->inf} f(t) from the Taylor series of f at 0 (f = tanh(g (t - t0)), poles on the line Re t = t0, radius of convergence |t0 + i pi/(2g)|).
Method: diagonal Pade [N/N] built from the first 2N+1 Taylor coefficients, evaluated at large real t. Working precision is varied to show that the
Taylor coefficients must be known to many digits (they are ill-conditioned: Pade of a series with finite radius of convergence)."""
from mpmath import mp, mpf, tanh, taylor, pade, polyval, fabs, nstr
import sys
def pade_value(g,t0,N,dps,t):
    mp.dps=dps
    g=mpf(g); t0=mpf(t0)
    c=taylor(lambda x: tanh(g*(x-t0)),0,2*N)
    p,q=pade(c,N,N)
    return polyval(p[::-1],mpf(t))/polyval(q[::-1],mpf(t))
print('f(t)=tanh(g(t-t0)), true limit L = 1; error |Pade[N/N](t) - 1| at t = 30')
for g,t0 in ((1,1),(1,3),(2,2)):
    print('\n g=%s t0=%s  radius of convergence = %.3f'%(g,t0,abs(complex(t0,3.14159265/(2*g)))))
    print(' N   dps=15      dps=30      dps=60      dps=120')
    for N in (4,8,12,16,24,32):
        row=[]
        for dps in (15,30,60,120):
            try:
                v=pade_value(g,t0,N,dps,30); row.append(nstr(fabs(v-1),3))
            except Exception as e: row.append('fail')
        print(' %2d  %-10s %-10s %-10s %-10s'%(N,*row),flush=True)
