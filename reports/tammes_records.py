import json,sys
R={}
for l in open(sys.argv[1]):
    d=json.loads(l); d['rho']=d['n']*d['rho']; R[d['n']]=d      # stored value is rho/n; multiply by n
ns=sorted(R); print('computed n:',ns[0],'..',ns[-1],' missing:',[n for n in range(ns[0],ns[-1]+1) if n not in R])
oeis=[2,3,4,6,8,9,10,11,12,20,24,32,38,42,44,48]; conj=[72,78,84,92,98,120]
rec=[];best=-1
for n in ns:
    if R[n]['rho']>best+1e-12: rec.append(n); best=R[n]['rho']
print('records found:',rec)
print('OEIS terms <=48 reproduced:',[n for n in oeis if n in rec],' missing:',[n for n in oeis if n not in rec],' extra (<=48):',[n for n in rec if n<=48 and n not in oeis])
print('records found above 48:',[n for n in rec if n>48],'; conjectured:',conj)
print('\n  n   theta(deg)    rho        running max before n     margin (rho(n)/runmax-1)')
run=-1
for n in ns:
    r=R[n]['rho']
    if n>=40 and (n in conj or n in rec or r>run*0.985):
        print('%4d  %9.4f  %.6f  %.6f   %+.4f%%  %s'%(n,R[n]['theta_deg'],r,run,100*(r/run-1) if run>0 else 0,'RECORD' if n in rec else ''))
    run=max(run,r)
