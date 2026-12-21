"""Find a polynomial on which even the upper comparator fails."""
import json
import certify as c
from flint import arb as R, arb_mat as M

def direction(A,err):
    # Leading 29 odd indices. Solve with midpoint factors only to propose x.
    d = 29
    a = [r[:d] for r in A.tolist()[:d]]
    f = [[R(0)]*d for _ in range(d)]
    for i in range(d):
        for j in range(min(i+1,d-1)):
            u = a[i][j].mid()-sum((f[i][k]*f[j][k] for k in range(j)),R(0))
            f[i][j] = (u.sqrt() if i==j else u/f[j][j]).mid()
    x = [R(1)]*d
    for j in reversed(range(d-1)):
        x[j] = (-sum(f[k][j]*x[k] for k in range(j+1,d))/f[j][j]).mid()
    col = M([x]).transpose()
    q = (col.transpose()*M(a)*col)[0,0]/sum(t*t for t in x)
    c.check(q+d*err < -R('2.75e-24'), 'no negative witness')
    return {'window':'log7','cutoff':560,'upper_floor':'0.109','degrees':'1,3,...,57','rayleigh_before_panel_error':q.str(12),
            'panel_error':(d*err).str(8),'negative':True,
            'dyadic_coefficients':[[str(u) for u in t.man_exp()] for t in x]}

if __name__=='__main__':
    c.CASES['weak']=(None,560,64,'0.109',None,None)
    print(json.dumps(c.certify('weak',direction),indent=2))
