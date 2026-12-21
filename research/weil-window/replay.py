"""Recheck the stored dyadic witness with alternate quadrature and no factor search."""
from pathlib import Path
import json
from flint import arb as R, arb_mat as M
import certify as c
import crosscheck as cc

def verify(A, err):
    data = json.loads((Path(__file__).parent/'results'/'obstruction.json').read_text())
    x = [R((int(m), int(e))) for m,e in data['dyadic_coefficients']]
    c.check(len(x)==29 and x[-1]==1, 'witness convention')
    v = M([x])
    B = M([r[:29] for r in A.tolist()[:29]])
    q = (v*B*v.transpose())[0,0]/sum(t*t for t in x)
    c.check(q-29*err > R('-2.755e-24') and q+29*err < R('-2.754e-24'), 'witness interval')
    return dict(stored_vector_passed=True, order=c.Q, quotient=q.str(15),
                panel_allowance=(29*err).str(9))

if __name__=='__main__':
    c.Q = 112
    c.panels, c.spherical, c.pole = cc.panels, cc.spherical, cc.pole
    c.CASES['weak'] = (None,560,64,'0.109',None,None)
    print(json.dumps(c.certify('weak',verify),indent=2))
