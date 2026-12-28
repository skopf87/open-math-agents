"""Count d-regular permutations of [n]: no cycle contains two distinct elements x, y with |x-y| < d.
Method: build the permutation by inserting 1..n one by one into cycles (a new element joins a cycle of size k in k ways,
or starts a new cycle). Element x may join a cycle only if that cycle contains none of x-d+1..x-1.
State: sizes of the cycles of the last d-1 elements (window) and the multiset of sizes of all other cycles."""
import itertools, sys
from collections import defaultdict
def count(n,d):
    if d==1:
        import math; return math.factorial(n)
    # state: (window, pool): window = tuple of sizes of cycle containing x-d+1..x-1 (oldest first, length min(x-1,d-1));
    #        pool = sorted tuple of sizes of other cycles
    states={((),()):1}
    for x in range(1,n+1):
        new=defaultdict(int)
        def push(win,pool,size,w):
            win=win+(size,)
            if len(win)>d-1:               # oldest element of the window becomes available for x+1
                pool=tuple(sorted(pool+(win[0],))); win=win[1:]
            new[(win,pool)]+=w
        for (win,pool),w in states.items():
            push(win,pool,1,w)                         # x starts a new cycle
            seen=set()
            for k in pool:                             # x joins an available cycle of size k (k ways)
                if k in seen: continue
                seen.add(k); mult=pool.count(k)
                p=list(pool); p.remove(k)
                push(win,tuple(p),k+1,w*k*mult)
        states=new
    return sum(states.values())
def brute(n,d):
    c=0
    for perm in itertools.permutations(range(n)):
        seen=[False]*n; ok=True
        for s in range(n):
            if seen[s]: continue
            cyc=[];x=s
            while not seen[x]: seen[x]=True; cyc.append(x); x=perm[x]
            if any(abs(a-b)<d for a,b in itertools.combinations(cyc,2)): ok=False;break
        c+=ok
    return c
if __name__=='__main__':
    for d in range(1,5):
        for n in range(1,8):
            assert count(n,d)==brute(n,d),(n,d,count(n,d),brute(n,d))
    print('DP matches brute force for d<=4, n<=7')
    N=int(sys.argv[1]) if len(sys.argv)>1 else 16
    for d in range(1,7):
        print('d=%d:'%d,[count(n,d) for n in range(0,N+1)])
