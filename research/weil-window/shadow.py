"""Finite inverse experiment. Standard library. All certification uses Fractions."""
from fractions import Fraction as F
from itertools import combinations, product
from math import isqrt, exp
import json

h, eta, eps = F(1,16), F(1,6400), F(1,100)
N = 31

def check(ok):
    if not ok:
        raise ArithmeticError('shadow check failed')

def logs(n):
    # Tail of 2 atanh((n-1)/(n+1)), bounded by a geometric series.
    z = F(n-1,n+1)
    a = 2*sum(z**(2*k+1)/(2*k+1) for k in range(24))
    return a, a+2*z**49/(49*(1-z*z))

def boxes(atoms):
    # Already calibrated (background - measured form)/2.
    return [sum(w*max(F(0),j*h-a) for a,w in atoms) for j in range(N+1)]

def recover(y):
    # No offset list, count or arithmetic weights are used in this function.
    groups = []
    for j in range(1,len(y)-1):
        d = (y[j+1]-2*y[j]+y[j-1])/h
        if d <= eps:
            continue
        if not groups or groups[-1][-1][0]+1 != j:
            groups.append([])
        groups[-1].append((j,d))
    for group in groups:
        check(len(group)<=2)
        w = sum(d for j,d in group)
        a = h*sum(j*d for j,d in group)/w
        yield a,w

def bounds():
    low, high, minima = [], [], []
    prev = 0
    for n,p in [(2,2),(3,3),(4,2),(5,5)]:
        l,u = logs(n)
        check(l-prev>3*h and u < (N-1)*h)
        prev = u
        scale = 10**12
        root = isqrt(n*scale**2)
        w,v = logs(p)[0]*scale/(root+1), logs(p)[1]*scale/root
        k = l//h
        check(k == u//h and w>F(34,100))
        minima.append([int(10**6*w*(k+1-u/h)),int(10**6*w*(l/h-k))])
        low.append((u,w))
        high.append((l,v))
    check(N*h<logs(7)[0] and min(min(r) for r in minima)>44000)
    check(eps==4*eta/h and 2*eps<F(44,1000))
    check(h*eps/(F(34,100)-2*eps)<F(2,1000))
    check(5*F(2,1000)/(1-F(2,1000))<F(1,2))
    return low,high,minima

def demo():
    low,high,minima = bounds()
    # Choose integer samples, verifying error including the log and sqrt enclosures.
    lower,upper = boxes(low), boxes(high)
    samples = [round((l+u)/(2*eta)) for l,u in zip(lower,upper)]
    y = [m*eta for m in samples]
    check(all(t-eta<=l<=u<=t+eta for t,l,u in zip(y,lower,upper)))
    got = list(recover(y))
    check(len(got)==4)
    rows = []
    for (a,w),(u,b),(l,c) in zip(got,low,high):
        check(max(abs(a-l), abs(a-u))<F(2,1000))
        check(max(abs(w-b), abs(w-c))<=2*eps)
        rows.append(dict(location=str(a), weight=str(w), rounded_label=round(exp(float(a)))))
    check([r['rounded_label'] for r in rows]==[2,3,4,5])
    # Tight local error tests. At each site inspect all 8 corner perturbations.
    tested = 0
    for j in range(1,N):
        for x,y0,z in product((-eta,eta),repeat=3):
            check(abs((z-2*y0+x)/h)<=eps)
            tested += 1
    # Two offsets with unit weights vs one with weight two in the same bin.
    a,b = boxes([(F(13,64),1),(F(15,64),1)]), boxes([(F(14,64),2)])
    check(a==b)
    def diffs(x):
        return sorted(j-i for i,j in combinations(x,2))
    A,B = [0,1,4,10,12,17], [0,1,8,11,13,17]
    check(diffs(A)==diffs(B)==list(range(1,14))+[16,17])
    check(A!=B and sorted(17-i for i in A)!=B)
    return dict(grid='j/16, j=0,...,31', units='1/6400', calibrated_integers=samples,
                decoded=rows, minimum_D_millionths=minima, local_noise_checks=tested,
                equal_grid_samples=sum(x==y for x,y in zip(a,b)), equal_Bloom_differences=15)

if __name__=='__main__':
    print(json.dumps(demo(),indent=2))
