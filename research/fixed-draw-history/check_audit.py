from fractions import Fraction
from math import comb
from itertools import combinations
from collections import defaultdict
import numpy as np

def C(n,k): return comb(n,k) if 0 <= k <= n else 0

def masks(n,s):
    return [sum(1<<i for i in z) for z in combinations(range(n),s)]

def chi(A,d):
    v=1
    for j in range(d): v*=((A>>(2*j))&1)-((A>>(2*j+1))&1)
    return v

def K(n,s,d,m,l):
    M=n-2*d
    return sum((-1)**r*C(M,r)*C(M-r,s-d)**(2*l)*C(M-r+d,s)**(m-2*l) for r in range(M+1))

def dp_cdfs(n,sets,weights,maxm):
    dp={0:1}; tot=sum(weights); out=[Fraction(0)]
    for m in range(1,maxm+1):
        nxt=defaultdict(int)
        for seen,count in dp.items():
            for A,w in zip(sets,weights):
                if w: nxt[seen|A]+=count*w
        dp=nxt; out.append(Fraction(dp.get((1<<n)-1,0),tot**m))
    return out

checks=0
for n in range(2,8):
    for s in range(1,n):
        sets=masks(n,s);N=len(sets)
        baseline=dp_cdfs(n,sets,[1]*N,6)
        for d in range(1,min(s,n-s)+1):
            for a,b in [(1,1),(-1,3)]:
                theta=Fraction(a,b)
                observed=dp_cdfs(n,sets,[b+a*chi(A,d) for A in sets],6)
                for m in range(7):
                    predicted=Fraction((-1)**d*2**d,N**m)*sum((C(m,2*l)*theta**(2*l)*K(n,s,d,m,l) for l in range(1,m//2+1)),Fraction())
                    assert observed[m]-baseline[m]==predicted,(n,s,d,m,a,b)
                    checks+=1
print('EXACT CDF CHECKS:',checks,'mismatches: 0')

for n,s in [(6,2),(6,3),(7,3),(8,3),(8,4)]:
    sets=masks(n,s);N=len(sets)
    H=np.zeros((N,N))
    for R in range(1,1<<n):
        v=np.array([not (A&R) for A in sets],dtype=float)
        a=v.sum()/N
        H += 2*(-1)**(R.bit_count()+1)/(1-a)**3*np.outer(v,v)
    P=np.eye(N)-np.ones((N,N))/N
    vals=np.linalg.eigvalsh(P@H@P)
    predicted=[0.]
    rows=[]
    for d in range(1,min(s,n-s)+1):
        M=n-2*d; L=C(M,s-d)
        lam=(-1)**(d+1)*Fraction(2,L)*sum(((-1)**r*C(M,r)*C(M-r,s-d)**2*Fraction(N,N-C(M-r+d,s))**3 for r in range(M+1)),Fraction())
        mult=C(n,d)-C(n,d-1)
        predicted += [float(lam)]*mult
        rows.append((d,float(lam),mult))
    err=max(abs(vals-np.sort(predicted)))
    assert err<1e-8
    print('HESSIAN',n,s,'spectral error',err,'blocks',rows)
