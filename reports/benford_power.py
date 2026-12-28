"""Benford's law for powers (MO 141822): first-digit law of |X|^alpha for X ~ N(0,1) (and Exp(1)), computed to 40 digits.
P(first digit = d) = sum_n P(d*10^n <= |X|^alpha < (d+1)*10^n).  Prediction from the Mellin transform: the k-th Fourier coefficient of frac(log10 |X|^alpha)
is E|X|^{i t}, t = 2 pi k alpha / ln 10; |E|X|^{it}| ~ exp(-pi |t| / 4) for half-normal, ~ exp(-pi |t| / 2) for Exp(1)."""
from mpmath import mp, mpf, erf, exp, log, sqrt, pi, gamma, fabs, log10, nstr
mp.dps=50
def cdf_halfnormal(x): return erf(x/sqrt(2))
def cdf_exp(x): return 1-exp(-x)
def digit_probs(cdf,alpha,nmin=-400,nmax=400):
    P=[mpf(0)]*10
    for n in range(nmin,nmax+1):
        for d in range(1,10):
            lo=(mpf(d)*mpf(10)**n)**(1/alpha); hi=(mpf(d+1)*mpf(10)**n)**(1/alpha)
            P[d]+=cdf(hi)-cdf(lo)
    return P
benford=[None]+[log10(1+mpf(1)/d) for d in range(1,10)]
def maxdev(P): return max(fabs(P[d]-benford[d]) for d in range(1,10))
def fourier1(abs_mellin,alpha):    # |first Fourier coefficient| = |E |X|^{it}|, t = 2 pi alpha / ln 10
    t=2*pi*alpha/log(10); return fabs(abs_mellin(t))
mellin_hn=lambda t: 2**(1j*t/2)*gamma((1+1j*t)/2)/sqrt(pi)      # E|X|^{it}, X~N(0,1)
mellin_ex=lambda t: gamma(1+1j*t)                                # E X^{it}, X~Exp(1)
if __name__=='__main__':
    print('alpha   maxdev(normal)   |phi_1|(normal)   maxdev(Exp)   |phi_1|(Exp)   decay rate per unit alpha: normal %.4f  Exp %.4f'%(float(pi**2/(2*log(10))*1),float(pi**2/log(10))))
    for a in (0.5,1,2,3,4,6,8,10,12):
        a=mpf(a); Pn=digit_probs(cdf_halfnormal,a); Pe=digit_probs(cdf_exp,a)
        print('%5s  %s  %s  %s  %s'%(nstr(a,3),nstr(maxdev(Pn),5),nstr(fourier1(mellin_hn,a),5),nstr(maxdev(Pe),5),nstr(fourier1(mellin_ex,a),5)),flush=True)
