"""Site sensors for the 111-point graph. Python 3.8+, standard library.

Columns encode the initial state in geometry.py site order. A tick applies
the unnormalized Laplacian L to the state. Thus a sensor r measured now and
one tick later produces the rows r and rL. The check also applies to ticks
aI+bL for b nonzero, since each repeated sensor was read initially.
"""
from collections import Counter
from functools import reduce
from itertools import product
from math import gcd
import json
from geometry import build, frames, check

P = 1009
coords, rooms, edges = build()
n = len(coords)
degree = Counter(i for e in edges for i in e)
private_edges = [i for i in range(n) if degree[i] == 4]
I = [[int(i == j) for j in range(n)] for i in range(n)]


def step(row):
    """Right multiplication by the combinatorial graph Laplacian."""
    y = [0]*n
    for i, j in edges:
        d = row[i]-row[j]
        y[i] += d
        y[j] -= d
    return y


def sensors():
    f = frames()
    z = coords.index(((0,0),)*3)
    corners = [i for i in range(n) if degree[i] == 6]
    rows = [I[z]]+[I[i] for i in corners]
    for r, axis, side in product(range(5), range(3), (-1,1)):
        wall = [0]*n
        for t in product((-1,0,1), repeat=3):
            if t[axis] == side:
                wall[f[(r,)+t]] = 1
        check(sum(wall)==9, "wall")
        rows.append(wall)
    return rows


class Basis:
    """Incremental row elimination over a prime field."""
    def __init__(self, rows):
        self.pivots = {}
        for row in rows:
            self.add(row)

    def add(self, row):
        a = [x % P for x in row]
        for i in range(n):
            x = a[i]
            if x == 0:
                continue
            if i not in self.pivots:
                inv = pow(x, -1, P)
                self.pivots[i] = [q*inv % P for q in a]
                return True
            v = self.pivots[i]
            for j in range(i,n):
                a[j] = (a[j]-x*v[j]) % P
        return False

    def __len__(self):
        return len(self.pivots)


class RationalBasis(Basis):
    """Independent fraction-free elimination, choosing rightmost pivots."""
    def add(self, row):
        a = row[:]
        for i in reversed(range(n)):
            x = a[i]
            if not x:
                continue
            if i not in self.pivots:
                self.pivots[i] = a
                return True
            v = self.pivots[i]
            a = [v[i]*r-x*s for r,s in zip(a,v)]
            d = reduce(gcd, a, 0)
            if d > 1:
                a = [r//d for r in a]
        return False


def rank(rows, basis=Basis):
    return len(basis(rows))


def eigenrows(lam):
    return [[a-lam*b for a,b in zip(step(r), r)] for r in I]


def select(initial, candidates, rows):
    b = Basis(initial)
    return [i for i in candidates if b.add(rows[i])]


def audit():
    C = sensors()
    CL = [step(r) for r in C]
    CL2 = [step(r) for r in CL]
    M = C + CL
    L = [step(r) for r in I]
    check(len(C)==51 and len(private_edges)==60, "sensor families")
    # Fixed once by modular elimination, using increasing physical site IDs.
    first = select(C+eigenrows(4), private_edges, I)
    A = [I[i] for i in first]
    repeat = select(M+A, first, L)
    B = [L[i] for i in repeat]
    check(len(first)==21 and len(repeat)==10, "sensor counts")
    def measure(basis):
        return dict(ranks=[rank(X,basis) for X in (C,M,M+CL2)],
                    blind_dimensions={s:n-rank(C+eigenrows(s),basis) for s in (4,6)},
                    remaining={s:n-rank(C+eigenrows(s)+A,basis) for s in (4,6)},
                    ranks_added=[rank(M+A,basis),rank(M+A+B,basis)])
    result = measure(Basis)
    check(result == measure(RationalBasis), "rational cross-check")
    check(result == dict(ranks=[51,80,80], blind_dimensions={4:21,6:10},
                         remaining={4:0,6:0}, ranks_added=[101,111]), "ranks")
    return dict(prime=P, rational_agreement=True, selected=first, repeat=repeat,
                **result)


if __name__ == '__main__':
    print(json.dumps(audit(), indent=2))
