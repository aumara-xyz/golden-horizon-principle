"""Exact five-cube graph. Python 3, standard library only.

Each scalar pair (a,b) means a+b*phi, with phi**2=phi+1. The output
coordinates are twice the usual dodecahedron coordinates, so all grid
points stay integral in this ring. The grid spacing is 2. Site indices
sort the coordinate triples lexicographically by their integer pairs,
not by floating point. Rooms sort by their eight undoubled corners.
Only axis steps within a room are edges. Coincident sites are merged.
"""
from collections import Counter
from itertools import combinations, product
import json

ZERO = ((0, 0),) * 3


def add(u, v):
    return tuple((a+c, b+d) for (a, b), (c, d) in zip(u, v))


def scale(k, u):
    return tuple((k*a, k*b) for a, b in u)


def dot(u, v):
    x = y = 0
    for (a, b), (c, d) in zip(u, v):
        x += a*c+b*d
        y += a*d+b*c+b*d
    return x, y


def check(condition, why):
    if not condition:
        raise ValueError(why)


def cubes():
    # Each inscribed cube splits into antipodal regular tetrahedra.
    # At radius sqrt(3) such tetrahedra have pairwise dot product -1.
    vertices = {tuple((s, 0) for s in p) for p in product((-1, 1), repeat=3)}
    for s, t in product((-1, 1), repeat=2):
        p = ((0, 0), (-s, s), (0, t))  # (0, +/-1/phi, +/-phi)
        vertices.update(p[i:]+p[:i] for i in range(3))
    check(len(vertices) == 20 and all(dot(v, v) == (3, 0) for v in vertices),
          "outer vertices")
    families = Counter()
    for tet in combinations(sorted(vertices), 4):
        if all(dot(v, w) == (-1, 0) for v, w in combinations(tet, 2)):
            families[tuple(sorted(tet + tuple(scale(-1, v) for v in tet)))] += 1
    check(len(families) == 5 and set(families.values()) == {2}, "cube count")
    check(Counter(v for cube in families for v in cube) == Counter({v: 2 for v in vertices}),
          "corner ownership")
    return sorted(families)


def _construct():
    grids, links = [], set()
    for cube in cubes():
        v = cube[0]
        axes = [add(w, scale(-1, v)) for w in cube if dot(v, w) == (1, 0)]
        check(len(axes) == 3 and all(dot(d, d) == (4, 0) for d in axes) and
              all(dot(d, e) == (0, 0) for d, e in combinations(axes, 2)), "axes")
        grid = {}
        for t in product(range(3), repeat=3):
            p = scale(2, v)
            for i, d in zip(t, axes):
                p = add(p, scale(i, d))
            grid[t] = p
            for j in range(3):
                if t[j]:
                    q = grid[t[:j]+(t[j]-1,)+t[j+1:]]
                    links.add(tuple(sorted((q, p))))
        check({grid[t] for t in product((0, 2), repeat=3)} ==
              {scale(2, p) for p in cube}, "grid corners")
        grids.append(grid)

    coords = sorted({p for grid in grids for p in grid.values()})
    index = {p: i for i, p in enumerate(coords)}
    rooms = tuple(tuple(sorted(index[p] for p in grid.values())) for grid in grids)
    edges = tuple((index[p], index[q]) for p, q in sorted(links))
    check(len(coords) == 111 and all(len(r) == 27 for r in rooms), "site count")
    check(len(edges) == 270, "edge count")
    local = {(r, x-1, y-1, z-1): index[p] for r, grid in enumerate(grids)
             for (x, y, z), p in grid.items()}
    return coords, rooms, edges, local


def build():
    """Return a list of coordinates, a tuple of five rooms and a tuple of edges."""
    return _construct()[:3]


def frames():
    """Map (room_id, x, y, z) to site index. Room ids range from 0 to 4.

    Local coordinates range from -1 to 1. Each room's lexicographically
    first corner is (-1,-1,-1). Its three neighboring cube corners in
    lexicographic order define the positive x, y, z axes respectively.
    Handedness is not prescribed.
    """
    return _construct()[3]


def audit():
    coords, rooms, edges = build()
    center = coords.index(ZERO)
    owners = Counter(i for room in rooms for i in room)
    check(Counter(owners.values()) == {1: 90, 2: 20, 5: 1} and owners[center] == 5,
          "site multiplicities")
    for a, b in combinations(rooms, 2):
        i, j = sorted((set(a) & set(b)) - {center})
        check(coords[i] == scale(-1, coords[j]) and dot(coords[i], coords[i]) == (12, 0),
              "paired corners")
    degrees = Counter(i for edge in edges for i in edge)
    check(Counter(degrees.values()) == {4: 60, 5: 30, 6: 20, 30: 1}, "degrees")
    # The five room sums of a unit pulse give its room-incidence signature.
    signatures = Counter(tuple(int(i in r) for r in rooms) for i in range(len(coords)))
    check(Counter(signatures.values()) == {18: 5, 2: 10, 1: 1}, "pulse classes")
    gram = [[len(set(a) & set(b)) for b in rooms] for a in rooms]
    check(gram == [[27 if i == j else 3 for i in range(5)] for j in range(5)],
          "room sums of room indicators")
    return dict(sites=len(coords), edges=len(edges), center=center,
                membership=Counter(owners.values()), degree=Counter(degrees.values()),
                signatures=len(signatures), class_sizes=Counter(signatures.values()),
                room_indicator_sums=gram)


if __name__ == "__main__":
    print(json.dumps(audit(), indent=2, sort_keys=True))
