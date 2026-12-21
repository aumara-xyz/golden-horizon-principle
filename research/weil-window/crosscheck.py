"""Sensitivity check. Shares the ball library, proof and matrix test with certify.py."""
import json
import certify as c
from flint import arb as R
from obstruction import direction

def panels(T):
    a = 0
    while a < T:
        b = min(T,a+min(12,max(a,1)))
        yield a,b
        a = b

def spherical(z,K):
    scale = (R.pi()/(2*z)).sqrt()
    v = [None]*(K+1)
    for i in (K,K-1):
        v[i] = scale*z.bessel_j(i+R(1)/2)
    for k in range(K-1,0,-1):
        v[k-1] = (2*k+1)*v[k]/z - v[k+1]
    c.check(v[0].overlaps(z.sin()/z),'anchor cross-check')
    return v[:-1]

def pole(L,K):
    return [(2*R.pi()*(2*k+1)).sqrt()*(L/2).bessel_i(k+R(1)/2)
            for k in range(K)]

if __name__=='__main__':
    c.Q = 112
    c.panels, c.spherical, c.pole = panels, spherical, pole
    out = {name:c.certify(name) for name in ('04','07','09','log7')}
    c.CASES['weak'] = (None,560,64,'0.109',None,None)
    out['weak'] = c.certify('weak',direction)
    print(json.dumps(out,indent=2,sort_keys=True))
