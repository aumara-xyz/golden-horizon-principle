"""Weil window certificate. Python 3 + python-flint. Run with 04, 07, 09 or log7."""
import sys
import json
from math import factorial
from flint import arb as R, acb as C, arb_mat as Matrix, ctx

# L in tenths, cutoff T, first omitted degree K, floor, target even and odd
CASES = {
    '04': (4, 32, 64, '0.64755', '0.0001', '0.009'),
    '07': (7, 160, 180, '0.28', '2e-13', '1e-10'),
    'log7': (None, 800, 960, '0.45', '1e-30', '1e-27'),
    '09': (9, 560, 620, '0.10', '1e-24', '1e-21'),
}
Q = 104

def check(ok, what):
    if not ok:
        raise ArithmeticError(what)

def alpha(t):
    return C(R(1)/4, t/2).digamma().real - R.pi().log()

def width(num):
    return R(7).log()/2 if num is None else R(num)/10

def comb(L):
    out = []
    for n,p in [(2,2),(3,3),(4,2),(5,5),(7,7)]:
        a = R(n).log()
        if n == 7:  # all prescribed widths are <= log(7)/2, equality has zero overlap
            break
        if a < 2*L:
            out.append((a,2*R(p).log()/R(n).sqrt()))
        else:
            check(a > 2*L, 'threshold')
            break
    return out

def panels(T):
    a = 0
    while a < T:
        b = min(T, a + min(16,max(1,a)))
        yield a,b
        a = b

def spherical(z,K):
    # Two rigorous high-order anchors, then downward recurrence.
    y = -z*z/4
    f = z**(K-1) * (2**(K-1)) * R.fac_ui(K-1) / R.fac_ui(2*K-1)
    v = [None]*(K+1)
    v[K-1] = f*y.hypgeom_0f1(R(K)+R(1)/2)
    v[K] = f*z/(2*K+1)*y.hypgeom_0f1(R(K)+R(3)/2)
    for k in range(K-1,0,-1):
        v[k-1] = (2*k+1)*v[k]/z - v[k+1]
    check(v[0].overlaps(z.sin()/z), 'anchor cross-check')
    return v[:-1]

def pole(L,K):
    # Components of cosh on even degrees and sinh on odd degrees.
    z = L/2
    f = R(1)
    out = []
    for k in range(K):
        out.append((2*L*(2*k+1)).sqrt()*f*(z*z/4).hypgeom_0f1(k+R(3)/2))
        f *= z/(2*k+3)
    return out

def factor_check(A, target, err):
    # L is just a trial matrix. Verify the residual from scratch in balls.
    n = A.nrows()
    margin = target/100
    B = A.tolist()
    for i in range(n):
        B[i][i] -= target + margin
    L = [[R(0) for j in range(n)] for i in range(n)]
    for i in range(n):
        v = L[i]
        for j in range(i+1):
            row = L[j]
            a = B[i][j].mid() - sum((v[k]*row[k] for k in range(j)),R(0))
            if i == j:
                check(a>0,'trial pivot %d: %s'%(i,a))
                v[j] = a.sqrt().mid()
            else:
                v[j] = (a/row[j]).mid()
    F = Matrix(L)
    residual = (Matrix(B)-F*F.transpose()).tolist()
    check(all(x.is_finite() for row in residual for x in row), 'nonfinite residual')
    bound = max(sum(abs(x) for x in row).upper() for row in residual)+n*err
    check(bound < margin/2, 'residual %s vs %s'%(bound,margin/2))
    return dict(dimension=n, residual_plus_quadrature=bound.str(9), margin=margin.str(9))

def certify(case, witness=None):
    num,T,K,beta,even,odd = CASES[case]
    check(num is None or num in (4,7,9), 'width')
    check(0 < T <= 800 and 0 < K <= 1200 and K%2==0, 'scope')
    ctx.prec = 192
    L, beta = width(num), R(beta)
    comb_terms = comb(L)
    b = sum(c for a,c in comb_terms)
    check(0 < beta < 1 and b<5 and L<1, 'ellipse constants')
    if witness:
        check(alpha(R(T))-b < beta, 'upper comparator')
    else:
        check(alpha(R(T))-b > beta > 0, 'outside floor')
    check(alpha(R(0))-b-beta > -12 and alpha(R(T))+b-beta < 12,'real band')
    # Chebyshev ellipse rho=2 for exp(-iLty), |y|<=1 on the real interval.
    delta = 4*(3*L*T/4).exp()/2**K
    mass = 2*L*T/R.pi()*delta**2
    p = 3*(L/2)**K/factorial(K)
    c = beta-12*mass-2*p*p
    cross = 12*mass.sqrt()+6*p
    err = R(8)*T*10**10/2**(2*Q-1)
    out = dict(window=case, cutoff=T, degrees=K, order=Q, prime_powers=len(comb_terms),
               floor=beta.str(8), outside=(alpha(R(T))-b).str(10),
               mass=mass.str(8), pole_tail=p.str(8), coupling=cross.str(8),
               complement=c.str(8), entry_error=err.str(8))
    high = max(256 + 2*K, 1280 if witness else 0)
    ctx.prec = high
    nodes = [R.legendre_p_root(Q,j,weight=True) for j in range(Q)]
    check(all(w>0 and x>-1 and x<1 for x,w in nodes),'quadrature nodes')
    # Evaluate at high precision, reduce to 160 bits for matrix work.
    L = width(num)
    norm = [((2*k+1)*L/R.pi()).sqrt()*(-1 if k%4 in (2,3) else 1) for k in range(K)]
    ctx.prec = 160
    D = K//2
    G = [Matrix(D,D),Matrix(D,D)]
    for left,right in panels(T):
        ctx.prec = high
        z = [(R(left+right)+(right-left)*x)/2 for x,w in nodes]
        V = [spherical(L*t,K) for t in z]
        ctx.prec = 160
        W = [(right-left)*w*(alpha(t)-sum(c*(a*t).cos() for a,c in comb_terms)-beta)
             for t,(_,w) in zip(z,nodes)]
        for s in (0,1):
            v = [[norm[k]*row[k] for k in range(s,K,2)] for row in V]
            G[s] += Matrix(v).transpose()*Matrix([[w*y for y in row] for w,row in zip(W,v)])
    P = pole(L,K)
    for s,target in enumerate([even,odd]):
        if witness and s == 0:
            continue
        v = Matrix([P[s::2]])
        A = G[s]+(2 if s==0 else -2)*(v.transpose()*v)
        for i in range(D):
            A[i,i] += beta
        if witness:
            return witness(A,err)
        result = factor_check(A,R(target),err)
        check(c>R(target) and R(target)/200*(c-R(target))>cross**2,'two blocks')
        result.update(target=target, passed=True)
        out['odd' if s else 'even'] = result
    return out

if __name__=='__main__':
    if len(sys.argv)!=2 or sys.argv[1] not in CASES:
        raise SystemExit('python3 certify.py {'+','.join(CASES)+'}')
    print(json.dumps(certify(sys.argv[1]),sort_keys=True,indent=2))
