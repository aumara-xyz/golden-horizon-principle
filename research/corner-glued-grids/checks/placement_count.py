"""Exact two-time point-observation schedule count for the five-cube graph.

An unordered initial set contains 21 distinct edge midpoints. Its repeat set
is an unordered 10-subset. Standard measurements are taken at both times.
All elimination is fraction-free over the rationals. Python >= 3.9.
"""
from collections import Counter
from itertools import combinations, product
from math import comb, gcd, prod, factorial
from fractions import Fraction
import json


def normalized(row):
    divisor = gcd(*row)
    if not divisor:
        return ()
    if next(x for x in row if x) < 0:
        divisor = -divisor
    return tuple(x // divisor for x in row)


def reduce_rows(rows):
    """Canonical primitive integer representatives of rational RREF rows."""
    a = list(rows)
    piv = 0
    for j in range(len(a[0]) if a else 0):
        i = next((k for k in range(piv, len(a)) if a[k][j]), None)
        if i is None:
            continue
        a[i], a[piv] = a[piv], a[i]
        p = a[piv] = normalized(a[piv])
        for k, r in enumerate(a):
            if k != piv and r[j]:
                a[k] = tuple(p[j]*x - r[j]*y for x, y in zip(r, p))
        piv += 1
    return tuple(normalized(r) for r in a[:piv])


def local_patterns():
    """Classify local initial sets and count their allowed repeat pairs.

    Column order b_x,b_y,b_z,c_xy,c_yz,c_zx. Each local row has the
    form b_i*s - b_j*t + c_ij*s*t where (i,j) is cyclic.
    """
    rows = []
    for i, s, t in product(range(3), (-1, 1), (-1, 1)):
        r = [0]*6
        r[i], r[(i+1)%3], r[i+3] = s, -t, s*t
        rows.append(tuple(r))
    patterns = [Counter() for _ in range(4)]
    for size in range(3, 7):
        for ids in combinations(range(12), size):
            red = reduce_rows([rows[i] for i in ids])
            if len(red) != size or not all(red[i][i] for i in range(3)):
                continue
            constraints = tuple(r[3:] for r in red[3:])
            repeats = sum(i//4 != j//4 for i,j in combinations(ids, 2))
            patterns[size-3][constraints] += repeats
    return patterns


def lift(room):
    """3-by-6 map from the circulation coordinates to 4 times local c.

    Six free K5 flows q_ij (i < j < 4) determine q_i4 by conservation.
    Assign neighbors in increasing order bijectively to (+++),(+--),
    (-+-),(--+) in the sign-product coordinates xy,yz,zx. All 24
    bijections are related by a symmetry of the cube on the four body
    diagonals; these symmetries preserve admissible point schedules.
    """
    sign = [(1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1)]
    ans = [[] for _ in range(3)]
    for a,b in combinations(range(4),2):
        q = [[0]*5 for _ in range(5)]
        for i,j in [(a,b),(b,4),(4,a)]:
            q[i][j],q[j][i] = 1,-1
        vals = [q[room][j] for j in range(5) if j != room]
        for k in range(3):
            ans[k].append(sum(x[k]*v for x,v in zip(sign,vals)))
    return ans


def lifted_patterns(local):
    out = []
    for i in range(5):
        mat = lift(i)
        options = []
        for table in local:
            def image(space):
                return reduce_rows([tuple(sum(x*y for x,y in zip(r,col))
                                          for col in zip(*mat)) for r in space])
            d = {image(space):weight for space,weight in table.items()}
            if len(d) != len(table):
                raise ValueError('unexpected local rank loss')
            options.append(d)
        out.append(options)
    return out


def enumerate_pattern(options, extra):
    # Only full-rank unions can extend to an invertible global schedule.
    dp = {():1}
    for room, d in enumerate(extra):
        nxt = Counter()
        for old,num in dp.items():
            for block,w in options[room][d].items():
                new = reduce_rows(old + block)
                if len(new)==len(old)+d:
                    nxt[new] += num*w
        dp = nxt
    return sum(dp.values())


def count():
    local = local_patterns()
    options = lifted_patterns(local)
    # The full graph on five rooms admits arbitrary permutations of
    # room labels up to local cube symmetries and orientation choices.
    # These preserve the modal rank test and local repeat-pair rule.
    parts = {}
    for extra in product(range(4),repeat=5):
        if sum(extra)!=6 or sorted(extra,reverse=True)!=list(extra):
            continue
        multiplicity = factorial(5)//prod(factorial(n) for n in Counter(extra).values())
        one = enumerate_pattern(options,extra)
        parts[''.join(map(str,extra))] = dict(permutations=multiplicity,
                                                 per_order=one,total=one*multiplicity)
    good = sum(p['total'] for p in parts.values())
    all_schedules = comb(60,21)*comb(21,10)
    return dict(local_classes=list(map(len,local)),
                local_totals=[sum(t.values()) for t in local],
                extra_site_patterns=parts,
                good=good,total=all_schedules,
                fraction=str(Fraction(good,all_schedules)),
                probability=float(Fraction(good,all_schedules)),
                good_rewired=288**5,total_rewired=comb(60,15)*comb(15,10))


if __name__ == '__main__':
    print(json.dumps(count(),indent=2))
