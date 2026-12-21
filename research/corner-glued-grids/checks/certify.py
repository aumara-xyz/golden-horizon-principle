"""Exact auxiliary checks for the fixed-PENTORA case, Python 3.9+, stdlib."""
import json
from itertools import product
from fractions import Fraction as Q
from math import comb
from geometry import audit, check, frames
from sites import audit as greedy, sensors, step, I, rank, RationalBasis, n

def lag(t):
    a,b=Q(15,16)**t,Q(29,32)**t
    return (1+a)/(a-b)

def timing():
    # For t>=35, 1/a^t alone exceeds the candidate, forever.
    bound=35
    opt=min(range(1,bound),key=lag)
    check(opt==16 and Q(16,15)**bound > lag(opt),'global minimum')
    check(sum(lag(i)==lag(opt) for i in range(1,bound))==1,'unique minimum')
    return dict(best=opt,one=str(lag(1)),best_ratio=str(lag(opt)),
                gain=float(lag(1)/lag(opt)),cutoff=bound)

def schedule():
    loc=frames()
    tri=[(1,-1,0),(0,1,-1),(-1,0,1)]
    first=[loc[(r,)+t] for r in range(5) for t in tri]
    first+=[loc[(r,)+tuple(-v for v in t)] for r in range(3) for t in tri[:3-r]]
    repeat=[loc[(r,)+t] for r in range(5) for t in tri[:2]]
    swap=loc[2,0,-1,1]
    C=sensors()
    after=[step(c) for c in C]
    A=C+after
    B=[I[i] for i in first]
    R=[step(I[i]) for i in repeat]
    ranks=[rank(matrix,RationalBasis) for matrix in
           [C,A,A+[step(x) for x in after],A+B,A+B+R,A+B[:-1]+[I[swap]]+R]]
    check(ranks==[51,80,80,101,111,110],'physical sites')
    return dict(first=first,repeat=repeat,swap_for_last=swap,ranks=ranks)

def spectrum_checks():
    """Direct rank on physical matrices for all 288 forward permutations.

    Sites follow the actual Cartesian grids. Each lower-index room
    permutes the high-ID endpoints of its links to larger-index rooms.
    """
    from itertools import permutations
    from collections import Counter
    from geometry import build
    loc=frames()
    rooms=build()[1]
    z=loc[0,0,0,0]
    ends=[tuple(max((set(rooms[i]) & set(rooms[j]))-{z}) for j in range(i+1,5))
          for i in range(5)]
    corners=sorted({a for k,a in loc.items() if 0 not in k[1:]})
    def cycles(p):
        unvisited=set(p)
        k=0
        while unvisited:
            k+=1
            a=next(iter(unvisited))
            while a in unvisited:
                unvisited.remove(a)
                a=p[a]
        return k
    hist=Counter()
    for perm in product(*(permutations(row) for row in ends)):
        rel=[dict(zip(a,b)) for a,b in zip(ends,perm)]
        d=sum(cycles(r)-1 for r in rel if r)
        f={k:rel[k[0]].get(i,i) for k,i in loc.items()}
        C=[I[z]]+[I[i] for i in corners]
        L=[[0]*n for _ in I]
        for k,i in f.items():
            for j in (1,2,3):
                if k[j] < 1:
                    t=list(k);t[j]+=1
                    a=f[tuple(t)]
                    L[i][i]+=1;L[a][a]+=1
                    L[i][a]-=1;L[a][i]-=1
        for r,j,s in product(range(5),range(1,4),(-1,1)):
            wall=[0]*n
            for k,i in f.items():
                if k[0]==r and k[j]==s:wall[i]=1
            C.append(wall)
        # Restriction CL from sparse support of C.
        CL=[[sum(t) for t in zip(*(L[i] for i,w in enumerate(c) if w))] for c in C]
        # A full minor modulo 1009 proves the matching lower bound in R.
        check(rank(C+CL)==86-d,'predicted rank')
        hist[d]+=1
    check([hist[i] for i in range(7)]==[12,52,91,82,40,10,1],'288 histogram')
    return dict(sorted(hist.items()))

if __name__=='__main__':
    print(json.dumps(dict(geometry=audit(),greedy=greedy(),physical=schedule(),
                          timing=timing(),forward=spectrum_checks()),indent=2))
