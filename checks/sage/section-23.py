r"""Exact checks of Section 23 "Topology of two-dimensional surfaces" and its
answers (Sage).

Run: sage -python checks/sage/section-23.py (plain asserts; do not use -O).
The last line of the output is "ok section-23: N checks".

Book: A. S. Mishchenko, Yu. P. Solov'ev, A. T. Fomenko, Sbornik zadach po
differentsial'noi geometrii i topologii, 2nd ed., Fizmatlit, Moscow, 2004,
Section 23 (problems 23.1-23.26, pp. 165-168; answers pp. 356-360).  Pages
are the printed pages.  The expected values are the book's: the drawings of
figs. 97 and 154-167 are written below as literal combinatorial data read
off the printed figures (cells as cyclic lists of named points, the sides
of a rectangle or polygon glued as the arrows and numbers of the figure
say, the printed vertex labels); our Typst source is not parsed.  Where
the book is wrong, the printed reading is kept as a refuted check
(function `refuted`: the printed reading must fail) next to the corrected
one.

Method.  A drawing is a finite set of polygonal cells (lists of points in
the cyclic order of the boundary) together with identifications of paths
of boundary points (point i of one path goes to point i of the other).
Points are identified by union-find; edges by union-find with an
orientation parity, so every side of every cell knows its direction along
the glued edge.  From this the script computes V, E, F and chi = V - E + F;
the number of cell sides on each edge (two: inner edge, one: boundary
edge); the link of every vertex (the edge ends at the vertex joined by the
corners of the cells), which must be a cycle (inner vertex) or a path
(boundary vertex): then the result is a surface; orientability (a
consistent choice of cell orientations, solved by breadth-first search
over GF(2)); the number of boundary circles.  A closed surface is then
named by the classification (chi and orientability).  "Правильное"
partition (the definition on p. 165: two cells are disjoint or meet in one
common edge or one common vertex) is checked literally on the vertex and
edge classes.  A drawing in a rectangle is first checked as a plane disc
(chi = 1, one boundary circle, all cells oriented alike: the reading is a
plane map), then glued.  For a graph drawn on a surface the curves are
smoothed through the points where they cross the glued sides (degree 2);
the resulting graph is compared with K_{3,3}, K_{4,4}, K_6, the Petersen
graph (Sage graph isomorphism), and the faces of the graph are the classes
of cells joined across the glued sides, each checked to be an open disc
(chi = 1).  Simplicial complexes are compared with Sage's
SimplicialComplex (isomorphism, homology).  Everything is exact.

What is checked (answer pages in brackets):

  * 23.1 [356], fig. 154: the four squares with both diagonals and the
    printed side arrows give closed surfaces with chi = 0, 2, 0, 1,
    orientable, orientable, non-orientable, non-orientable: the torus, the
    sphere, the Klein bottle, the projective plane of the caption (they
    are partitions, not правильные: the corners are glued).
  * 23.2, fig. 97 (p. 165): 1/n + 1/k > 1/2 with n, k >= 3 has exactly 5
    solutions, and chi = 2 gives E = 6, 12, 12, 30, 30; the tetrahedron,
    octahedron, cube, dodecahedron, icosahedron (exact Sage polytopes) have
    these (V, E, F) and are combinatorially regular.
  * 23.3 [356]: the hint's system gives E = 3(V - chi) and
    V^2 - 7V + 6 chi >= 0, hence the bound (V >= 4 excludes the smaller
    root for chi <= 2); 7 for the torus, 6 for RP^2.
  * 23.4 а), 23.5 [356-357], figs. 155, 156, 158: fig. 155 with the bottom
    middle vertex labelled 5 (the logged correction C164) is a правильная
    triangulation of the torus with 7 vertices and 14 triangles, and its
    triangles are exactly those of fig. 156; the printed label 3 is not
    the label of the glued top vertex 5 (refuted).  Fig. 158: the labels
    i + 3j mod 7 of the triangular lattice are those printed (0..6 on the
    lower row, 0..6, 0 on the upper row from e2 = (4, 1)), the sublattice
    spanned by e1 = (7, 0), e2 = (4, 1) is the kernel of the labelling
    (index 7), and the 14 lattice triangles modulo it form a 7-vertex
    torus isomorphic to fig. 155 ("7 вершин, 14 треугольников"); all of
    them are isomorphic to Sage's 7-vertex torus.  23.5: F = 2V on the
    torus, so the bound 23.3 gives F >= 14.
  * 23.4 б) [356-357], fig. 157: the drawing is a triangulation of RP^2
    (chi = 1, non-orientable, 6 vertices, 10 triangles) but NOT a
    правильная one: the glued sides give two different edges joining 1
    and 2, and the triangles 1 2 3 and 1 2 4 meet in two vertices only
    (refuted).  Replacing the edge 1 2 of the left and right sides by the
    edge 4 6 (triangles 1 4 6, 2 4 6 instead of 1 2 6, 1 2 4) gives a
    правильная triangulation with 6 vertices, isomorphic to Sage's
    6-vertex RP^2 (the half-icosahedron).  The corrected drawing (the
    same square and vertices, the edge 4 6 drawn from 4 to the midpoint of
    the right side and from the glued midpoint of the left side to 6, the
    left and right sides no edge) is a plane disc; glued it is RP^2, its
    edges form K_6 without multiple edges, it cuts RP^2 into 10 open
    triangles with these vertex sets, and it is правильная.
  * 23.9 [357], fig. 159: the map is a plane disc drawing; glued it is
    RP^2; the six countries are open discs, any two of them share a
    border (the country graph is K_6, so 5 colours do not suffice), the
    borders form the Petersen graph (10 vertices, 15 edges).
  * 23.11 [357], fig. 160: T^2 # RP^2 (word a b a^-1 b^-1 c c) and
    RP^2 # RP^2 # RP^2 (a a b b c c) both have chi = -1 and are
    non-orientable, hence homeomorphic.
  * 23.12 [358], fig. 161: the Klein bottle square cut by two vertical
    lines into a middle strip and the two outer strips: both pieces are
    Moebius bands (chi = 0, non-orientable, one boundary circle).
  * 23.13, 23.14 [358-359], figs. 162, 163: the octagon with the sides
    1, 3, 2, 4, 5, 7, 6, 8 and the 12-gon with the sides 12, 1, 3, 2, 4, 5,
    7, 6, 8, 9, 11, 10 (clockwise) glued pairwise (2k - 1 with 2k,
    reversing the boundary direction) are closed orientable surfaces with
    chi = -2 and -4 (genus 2 and 3) whose vertices are one point.
  * 23.15-23.18 (problems): the words of M_g (g = 1..4) and N_alpha
    (alpha = 1..5) give chi = 2 - 2g, 2 - alpha; the concatenation of
    such words gives chi(X # Y) = chi(X) + chi(Y) - 2 and the orientability
    rule of 23.15; the sphere with k = 1..4 holes has chi = 2 - k and k
    boundary circles.
  * 23.19, 23.21, 23.22, 23.26 (problems): the identity
    1/n + 1/k = 1/2 + 1/E on the sphere; on the torus 1/n + 1/k = 1/2 has
    the solutions (3, 6), (4, 4), (6, 3) only; for hexagons with four at a
    vertex chi = -V/3 (odd for odd V: non-orientable); chi <= m + n - mn/2
    from 4F <= 2E.  23.20 and 23.25 follow: K_{3,3} and K_5 are not plane
    (9 > 8, 10 > 9), K_{4,4} not on RP^2 (8 - 8 = 0 < 1).
  * 23.20 [359-360], figs. 164, 165: the rectangle drawing of fig. 164 is
    a plane disc; glued by the arrows (left side up, right side down, the
    numbers 1-4 matching) it is a Moebius band (chi = 0, non-orientable,
    one boundary circle); the drawn graph, smoothed at the side points,
    is K_{3,3} with the black squares Д and the white squares К as the
    two parts; it cuts the band (capped by a disc: RP^2) into 4 faces,
    6 - 9 + 4 = 1.  Fig. 165: the nine segments read off the figure form
    K_{3,3}; its model, a hexagon with the three long diagonals as the
    rungs of a twisted ladder of three quadrilaterals, is a Moebius band
    containing K_{3,3}.
  * 23.24 [359], fig. 166: three Moebius bands joined by two untwisted
    strips have chi = -2, are non-orientable and have one boundary
    circle: N_3 with one hole.
  * 23.25 [360], fig. 167: the rectangle drawing (40 points, 62 segments,
    23 cells) is a plane disc; glued (top to bottom, left to right, the
    numbers matching) it is the torus; the graph is K_{4,4} (houses Д,
    wells К) and cuts the torus into 8 open discs, each bounded by 4
    edges (8 - 16 + 8 = 0).

What these checks do NOT establish.  The figures are taken as their
combinatorial data; positions are used only to orient the triangles of
figs. 154, 155, 157; that the curves of figs. 159, 164, 167 do not cross
is the reading of the printed figure, confirmed only by the consistency
of the plane map (every inner segment in two cells with opposite
directions, chi = 1).  The three-dimensional pictures of figs. 160, 161,
165, 166 are replaced by the cell models described above; that the folded
strip of fig. 165 is that model, and that fig. 166 lies in R^3 without
self-intersections, is not checked.  The classification of surfaces is
used, not proved.  Problems 23.6-23.8, 23.10 and the proofs of 23.3,
23.7, 23.15-23.26 are not checked beyond the identities above (23.6-23.8
and 23.21-23.23, 23.26 have no printed answer); the general formulas of
23.15-23.18 are checked on the listed cases only.  Nothing here compares
our text with the printed book.
"""
import itertools
from collections import deque

from sage.all import *

COUNT = [0]


def check(condition, label):
    """The book's statement (or our corrected reading) holds."""
    assert bool(condition), label
    COUNT[0] += 1


def refuted(condition, label):
    """The printed reading must fail: it is kept as a refuted check."""
    assert not bool(condition), 'printed reading unexpectedly holds: ' + label
    COUNT[0] += 1


# --------------------------------------------------------------------------
# cell complexes glued from polygons
# --------------------------------------------------------------------------

class UnionFind:
    def __init__(self):
        self.parent = {}

    def find(self, x):
        self.parent.setdefault(x, x)
        root = x
        while self.parent[root] != root:
            root = self.parent[root]
        while self.parent[x] != root:
            self.parent[x], x = root, self.parent[x]
        return root

    def union(self, a, b):
        ra, rb = self.find(a), self.find(b)
        if ra != rb:
            self.parent[ra] = rb


class ParityUnionFind:
    """Union-find keeping the parity of each element relative to its root."""

    def __init__(self):
        self.parent, self.parity = {}, {}

    def find(self, x):
        if x not in self.parent:
            self.parent[x], self.parity[x] = x, 0
        if self.parent[x] == x:
            return x, 0
        root, p = self.find(self.parent[x])
        self.parity[x] ^= p
        self.parent[x] = root
        return root, self.parity[x]

    def union(self, a, b, rel):
        ra, pa = self.find(a)
        rb, pb = self.find(b)
        if ra == rb:
            assert pa ^ pb == rel, 'an edge glued to itself reversed'
            return
        self.parent[ra], self.parity[ra] = rb, pa ^ pb ^ rel


def edge_key(a, b):
    """The unordered local edge and the direction of a -> b along it."""
    s, t = sorted((a, b), key=str)
    return (s, t), (0 if a == s else 1)


class Complex:
    """Polygonal cells glued along paths of boundary points."""

    def __init__(self, cells, glue=()):
        self.cells = [list(c) for c in cells]
        self.points = UnionFind()
        self.edges = ParityUnionFind()
        local = set()
        for c in self.cells:
            for i in range(len(c)):
                local.add(edge_key(c[i], c[(i + 1) % len(c)])[0])
                self.points.find(c[i])
        for P, Q in glue:
            assert len(P) == len(Q)
            for a, c in zip(P, Q):
                self.points.union(a, c)
            for i in range(len(P) - 1):
                e1, f1 = edge_key(P[i], P[i + 1])
                e2, f2 = edge_key(Q[i], Q[i + 1])
                assert e1 in local and e2 in local, (e1, e2)
                self.edges.union(e1, e2, f1 ^ f2)
        # sides: (cell, position) -> (edge class, direction along it)
        self.side = {}
        self.uses = {}
        for ci, c in enumerate(self.cells):
            for i in range(len(c)):
                e, f = edge_key(c[i], c[(i + 1) % len(c)])
                root, p = self.edges.find(e)
                self.side[(ci, i)] = (root, f ^ p)
                self.uses.setdefault(root, []).append((ci, f ^ p))
        self.V = len({self.points.find(p) for c in self.cells for p in c})
        self.E = len(self.uses)
        self.F = len(self.cells)

    def vertex(self, p):
        return self.points.find(p)

    def ends(self, root):
        """The vertex classes of the two ends of an edge class."""
        return self.vertex(root[0]), self.vertex(root[1])

    def chi(self):
        return self.V - self.E + self.F

    def boundary_edges(self):
        assert all(len(u) <= 2 for u in self.uses.values())
        return [r for r, u in self.uses.items() if len(u) == 1]

    def links(self):
        """vertex class -> list of link edges between edge ends."""
        link = {}
        for ci, c in enumerate(self.cells):
            n = len(c)
            for i in range(n):
                r_in, d_in = self.side[(ci, (i - 1) % n)]
                r_out, d_out = self.side[(ci, i)]
                head, tail = (r_in, 1 ^ d_in), (r_out, d_out)
                v = self.vertex(c[i])
                for (r, end) in (head, tail):
                    assert self.ends(r)[end] == v
                link.setdefault(v, []).append((head, tail))
        return link

    def is_surface(self):
        """Every vertex link is a cycle (inner) or a path (boundary)."""
        if any(len(u) > 2 for u in self.uses.values()):
            return False
        for v, ledges in self.links().items():
            uf, deg = UnionFind(), {}
            for a, b in ledges:
                uf.union(a, b)
                deg[a] = deg.get(a, 0) + 1
                deg[b] = deg.get(b, 0) + 1
            nodes = list(deg)
            if len({uf.find(x) for x in nodes}) != 1:
                return False
            ones = [x for x in nodes if deg[x] == 1]
            if any(deg[x] > 2 for x in nodes):
                return False
            if not ((len(ones) == 0 and len(ledges) == len(nodes))
                    or (len(ones) == 2 and len(ledges) == len(nodes) - 1)):
                return False
        return True

    def orientation(self):
        """A consistent orientation of the cells, or None."""
        cons = {}
        for root, u in self.uses.items():
            if len(u) == 2:
                (c1, d1), (c2, d2) = u
                cons.setdefault(c1, []).append((c2, 1 ^ d1 ^ d2))
                cons.setdefault(c2, []).append((c1, 1 ^ d1 ^ d2))
        eps = {}
        for start in range(self.F):
            if start in eps:
                continue
            eps[start] = 0
            queue = deque([start])
            while queue:
                a = queue.popleft()
                for b, rel in cons.get(a, []):
                    want = eps[a] ^ rel
                    if b not in eps:
                        eps[b] = want
                        queue.append(b)
                    elif eps[b] != want:
                        return None
        return eps

    def orientable(self):
        return self.orientation() is not None

    def connected(self):
        uf = UnionFind()
        for u in self.uses.values():
            if len(u) == 2:
                uf.union(u[0][0], u[1][0])
        return len({uf.find(i) for i in range(self.F)}) == 1

    def boundary_circles(self):
        uf = UnionFind()
        verts = set()
        for r in self.boundary_edges():
            a, b = self.ends(r)
            uf.union(a, b)
            verts |= {a, b}
        return len({uf.find(v) for v in verts})

    def regular(self):
        """The book's "правильное" partition (p. 165)."""
        vs = [[self.vertex(p) for p in c] for c in self.cells]
        es = [[self.side[(ci, i)][0] for i in range(len(c))]
              for ci, c in enumerate(self.cells)]
        for v, e in zip(vs, es):
            if len(set(v)) != len(v) or len(set(e)) != len(e):
                return False
        for i, j in itertools.combinations(range(self.F), 2):
            cv = set(vs[i]) & set(vs[j])
            ce = set(es[i]) & set(es[j])
            if (len(cv), len(ce)) in ((0, 0), (1, 0)):
                continue
            if len(cv) == 2 and len(ce) == 1 and \
                    set(self.ends(next(iter(ce)))) == cv:
                continue
            return False
        return True

    def simplicial(self, labels=None):
        """The triangles as frozensets of vertex classes (or labels)."""
        name = (lambda p: self.vertex(p)) if labels is None else \
            (lambda p: labels[self.vertex(p)])
        return [frozenset(name(p) for p in c) for c in self.cells]

    def class_labels(self, labels):
        """vertex class -> label, if the printed labels are consistent."""
        seen = {}
        for p, lab in labels.items():
            seen.setdefault(self.vertex(p), set()).add(lab)
        if any(len(s) != 1 for s in seen.values()):
            return None
        out = {v: next(iter(s)) for v, s in seen.items()}
        allv = {self.vertex(p) for c in self.cells for p in c}
        if set(out) != allv or len(set(out.values())) != len(out):
            return None
        return out


def surface_is(cx, chi, orientable, circles, label):
    check(cx.is_surface() and cx.connected() and cx.chi() == chi
          and cx.orientable() == orientable
          and cx.boundary_circles() == circles,
          label + ': chi = %d, %s, %d boundary circle(s)'
          % (chi, 'orientable' if orientable else 'non-orientable', circles))


def plane_disc(cells, label):
    """The unglued drawing is a plane map: a disc, cells oriented alike."""
    cx = Complex(cells)
    eps = cx.orientation()
    check(cx.is_surface() and cx.connected() and cx.chi() == 1
          and cx.boundary_circles() == 1 and eps is not None
          and len(set(eps.values())) == 1,
          label + ': the drawing is a plane disc, all cells oriented alike')


def oriented(cells, pos):
    """Order each cell counterclockwise by the positions given."""
    out = []
    for c in cells:
        area = sum(QQ(pos[c[i]][0]) * pos[c[(i + 1) % len(c)]][1]
                   - QQ(pos[c[(i + 1) % len(c)]][0]) * pos[c[i]][1]
                   for i in range(len(c)))
        assert area != 0
        out.append(list(c) if area > 0 else list(reversed(c)))
    return out


def path_segments(paths):
    segs = set()
    for P in paths:
        for i in range(len(P) - 1):
            segs.add(edge_key(P[i], P[i + 1])[0])
    return segs


def drawn_graph(cx, frame, keep):
    """The graph of the drawn curves (all local edges not on the frame
    paths), smoothed at the vertices not in `keep`; returns the Sage
    multigraph on `keep` and the map edge class -> chain."""
    frame = path_segments(frame)
    pieces = set()
    for ci, c in enumerate(cx.cells):
        for i in range(len(c)):
            e = edge_key(c[i], c[(i + 1) % len(c)])[0]
            if e not in frame:
                pieces.add(cx.side[(ci, i)][0])
    keepv = {cx.vertex(p): p for p in keep}
    at = {}
    for r in pieces:
        for end in (0, 1):
            at.setdefault(cx.ends(r)[end], []).append(r)
    chains = UnionFind()
    for v, rs in at.items():
        if v in keepv:
            continue
        assert len(rs) == 2, 'a curve point of degree != 2'
        chains.union(rs[0], rs[1])
    groups = {}
    for r in pieces:
        groups.setdefault(chains.find(r), []).append(r)
    G = Graph(multiedges=True, loops=True)
    G.add_vertices(list(keep))
    for g, rs in groups.items():
        ends = [keepv[cx.ends(r)[end]] for r in rs for end in (0, 1)
                if cx.ends(r)[end] in keepv]
        assert len(ends) == 2
        G.add_edge(ends[0], ends[1], g)
    return G, {r: chains.find(r) for r in pieces}


def faces_of(cx, chain):
    """Classes of cells joined across non-graph inner edges; for each the
    chi of the open region and the graph edges (chains) on its border."""
    uf = UnionFind()
    for root, u in cx.uses.items():
        if root not in chain and len(u) == 2:
            uf.union(u[0][0], u[1][0])
    comps = {}
    for ci in range(cx.F):
        comps.setdefault(uf.find(ci), []).append(ci)
    incident = {}
    for root, u in cx.uses.items():
        for end in (0, 1):
            incident.setdefault(cx.ends(root)[end], set()).add(root)
    out = []
    for comp in comps.values():
        cs = set(comp)
        inner = [r for r, u in cx.uses.items() if r not in chain
                 and len(u) == 2 and u[0][0] in cs]
        free = [r for r, u in cx.uses.items() if r not in chain
                and len(u) == 1 and u[0][0] in cs]
        inner_set = set(inner)
        interior_v = [v for v, rs in incident.items() if rs <= inner_set]
        borders = {chain[r] for r, u in cx.uses.items() if r in chain
                   for (ci, d) in u if ci in cs}
        out.append({'chi': len(comp) - len(inner) + len(interior_v),
                    'free': len(free), 'borders': borders})
    return out


def word_complex(word):
    """One polygon; word = list of (letter, +1/-1), clockwise sides.  Each
    side is subdivided by a midpoint (so that a 2-gon has distinct local
    edges); the midpoints do not change chi or the type."""
    n = len(word)
    corner = ['w%d' % i for i in range(n)]
    middle = ['m%d' % i for i in range(n)]
    pts = [p for i in range(n) for p in (corner[i], middle[i])]
    sides = {}
    for i, (a, s) in enumerate(word):
        P = [corner[i], middle[i], corner[(i + 1) % n]]
        sides.setdefault(a, []).append(P if s > 0 else P[::-1])
    glue = [tuple(v) for v in sides.values() if len(v) == 2]
    return Complex([pts], glue)


def corner_count(cx, n):
    """The number of point classes among the polygon corners."""
    return len({cx.vertex('w%d' % i) for i in range(n)})


def handle_word(g, tag):
    w = []
    for i in range(g):
        a, b = '%sa%d' % (tag, i), '%sb%d' % (tag, i)
        w += [(a, 1), (b, 1), (a, -1), (b, -1)]
    return w


def cap_word(alpha, tag):
    w = []
    for i in range(alpha):
        w += [('%sc%d' % (tag, i), 1)] * 2
    return w


# --------------------------------------------------------------------------
# 23.1, fig. 154
# --------------------------------------------------------------------------

def squares_154():
    pos = {'TL': (0, 1), 'TR': (1, 1), 'BR': (1, 0), 'BL': (0, 0),
           'C': (QQ(1) / 2, QQ(1) / 2)}
    cells = oriented([['TL', 'TR', 'C'], ['TR', 'BR', 'C'],
                      ['BR', 'BL', 'C'], ['BL', 'TL', 'C']], pos)
    # the side arrows of fig. 154 (a path is written in the arrow direction)
    left_up, right_up = ['BL', 'TL'], ['BR', 'TR']
    right_down = ['TR', 'BR']
    top_right, bottom_right = ['TL', 'TR'], ['BL', 'BR']
    bottom_left = ['BR', 'BL']
    torus = Complex(cells, [(left_up, right_up), (top_right, bottom_right)])
    sphere = Complex(cells, [(left_up, bottom_right), (top_right, right_up)])
    klein = Complex(cells, [(left_up, right_up), (top_right, bottom_left)])
    rp2 = Complex(cells, [(left_up, right_down), (top_right, bottom_left)])
    surface_is(torus, 0, True, 0, '23.1, fig. 154 T^2')
    surface_is(sphere, 2, True, 0, '23.1, fig. 154 S^2')
    surface_is(klein, 0, False, 0, '23.1, fig. 154 KL^2')
    surface_is(rp2, 1, False, 0, '23.1, fig. 154 RP^2')
    check(not any(c.regular() for c in (torus, sphere, klein, rp2)),
          '23.1, fig. 154: these partitions are not правильные (the '
          'answer says "Разбиения"; 23.1 does not ask for правильные)')


# --------------------------------------------------------------------------
# 23.2, fig. 97; 23.3, 23.5, 23.19, 23.21, 23.22, 23.26
# --------------------------------------------------------------------------

def counting():
    sols = [(n, k) for n in range(3, 50) for k in range(3, 50)
            if QQ(1) / n + QQ(1) / k > QQ(1) / 2]
    check(sorted(sols) == [(3, 3), (3, 4), (3, 5), (4, 3), (5, 3)],
          '23.2: 1/n + 1/k > 1/2, n, k >= 3 (n, k < 50; for n >= 6 or '
          'k >= 6 the sum is <= 1/2) has exactly 5 solutions')
    expected = {(3, 3): (4, 6, 4), (3, 4): (6, 12, 8), (4, 3): (8, 12, 6),
                (5, 3): (20, 30, 12), (3, 5): (12, 30, 20)}
    for (n, k), (V, E, F) in expected.items():
        Ec = 1 / (QQ(1) / n + QQ(1) / k - QQ(1) / 2)
        check(Ec == E and 2 * E / n == F and 2 * E / k == V
              and V - E + F == 2,
              '23.2: (n, k) = (%d, %d) gives (V, E, F) = (%d, %d, %d)'
              % (n, k, V, E, F))
    solids = {'tetrahedron': (polytopes.simplex(3), (4, 6, 4), 3, 3),
              'octahedron': (polytopes.cross_polytope(3), (6, 12, 8), 3, 4),
              'cube': (polytopes.hypercube(3), (8, 12, 6), 4, 3),
              'dodecahedron': (polytopes.dodecahedron(), (20, 30, 12), 5, 3),
              'icosahedron': (polytopes.icosahedron(), (12, 30, 20), 3, 5)}
    for name, (P, vef, n, k) in solids.items():
        f = P.f_vector()
        faces = P.faces(2)
        G = P.graph()
        check((f[1], f[2], f[3]) == vef
              and all(len(F.vertices()) == n for F in faces)
              and all(G.degree(v) == k for v in G.vertices()),
              '23.2, fig. 97: the %s has (V, E, F) = %s, %d-gonal faces, '
              '%d edges at a vertex' % (name, vef, n, k))
    # 23.3
    V, chi, E, F = var('V chi E F')
    sol = solve([V - E + F == chi, 3 * F == 2 * E], E, F)[0]
    Ev = sol[0].rhs()
    check(bool((Ev - 3 * (V - chi)).simplify_full() == 0),
          '23.3: V - E + F = chi, 3F = 2E give E = 3(V - chi)')
    check(bool((V * (V - 1) - 2 * Ev).expand()
               == (V ** 2 - 7 * V + 6 * chi).expand()),
          '23.3: V(V - 1) >= 2E is V^2 - 7V + 6chi >= 0')
    root = (7 + sqrt(49 - 24 * chi)) / 2
    small = (7 - sqrt(49 - 24 * chi)) / 2
    check(all(bool((root.subs(chi=c) ** 2 - 7 * root.subs(chi=c)
                    + 6 * c).simplify_full() == 0) for c in (2, 1, 0, -1, -2)),
          '23.3: (7 + sqrt(49 - 24chi))/2 is the larger root')
    check(all(bool(small.subs(chi=c) <= 3) for c in (2, 1, 0, -1, -2, -10)),
          '23.3: the smaller root is <= 3 < 4 <= V for chi <= 2 (checked '
          'for chi = 2, 1, 0, -1, -2, -10), so V >= the larger root')
    check(root.subs(chi=0) == 7 and root.subs(chi=1) == 6
          and root.subs(chi=2) == 4,
          '23.3: the bound is 7 for the torus, 6 for RP^2 (4 for S^2)')
    # 23.5: F = 2E/3 and E = 3V on the torus: F = 2V >= 14
    check(bool((2 * Ev / 3).subs(chi=0) == 2 * V),
          '23.5: on the torus F = 2V, so F >= 2 * 7 = 14')
    # 23.19
    n, k = var('n k')
    Es = 1 / (1 / n + 1 / k - QQ(1) / 2)
    check(bool((2 * Es / k - Es + 2 * Es / n - 2).simplify_full() == 0),
          '23.19: V = 2E/k, F = 2E/n with chi = 2 give 1/n + 1/k = 1/2 + 1/E')
    # 23.21
    sols = [(a, b) for a in range(3, 50) for b in range(3, 50)
            if QQ(1) / a + QQ(1) / b == QQ(1) / 2]
    check(sorted(sols) == [(3, 6), (4, 4), (6, 3)],
          '23.21: on the torus 1/n + 1/k = 1/2: triangles, squares, '
          'hexagons only')
    # 23.22: 6F = 2E = 4V
    chi22 = V - 2 * V + 2 * V / 3
    check(bool(chi22 == -V / 3),
          '23.22: hexagons, 4 at a vertex: chi = -V/3, odd for odd V, while '
          'chi = 2 - 2g of an orientable surface is even')
    # 23.26 and its consequences
    m_, n_ = var('m_ n_')
    bound = m_ + n_ - m_ * n_ / 2
    check(bound.subs(m_=3, n_=3) < 2 and bound.subs(m_=4, n_=4) == 0
          and bound.subs(m_=4, n_=4) < 1,
          '23.26 => 23.20 а), 23.25: K_{3,3} not on S^2 (3/2 < 2), K_{4,4} '
          'not on RP^2 (0 < 1), the torus not excluded (0 <= 0)')
    check(10 > 3 * 5 - 6 and 9 > 2 * 6 - 4,
          '23.20: K_5 has 10 > 3V - 6 = 9 edges, K_{3,3} 9 > 2V - 4 = 8')


# --------------------------------------------------------------------------
# 23.4, 23.5: figs. 155-158
# --------------------------------------------------------------------------

def torus_seven():
    # fig. 155: points of the square (screen positions, y downwards)
    pos = {'TL': (230, 1035), 'T1': (437, 1035), 'T2': (645, 1040),
           'TR': (850, 1040), 'BL': (225, 1665), 'B1': (430, 1665),
           'B2': (635, 1665), 'BR': (843, 1668), 'L2': (228, 1245),
           'L1': (228, 1455), 'R2': (848, 1250), 'R1': (845, 1460),
           'X6': (432, 1355), 'X0': (643, 1355)}
    tri = [('TL', 'T1', 'L2'), ('T1', 'T2', 'L2'), ('L2', 'T2', 'X6'),
           ('L2', 'X6', 'L1'), ('L1', 'X6', 'BL'), ('BL', 'X6', 'B1'),
           ('X6', 'B1', 'X0'), ('X6', 'X0', 'T2'), ('T2', 'X0', 'TR'),
           ('X0', 'TR', 'R2'), ('X0', 'R2', 'R1'), ('X0', 'R1', 'B1'),
           ('B1', 'R1', 'B2'), ('B2', 'R1', 'BR')]
    cells = oriented(tri, pos)
    plane_disc(cells, '23.4 а), fig. 155')
    glue = [(['TL', 'T1', 'T2', 'TR'], ['BL', 'B1', 'B2', 'BR']),
            (['BL', 'L1', 'L2', 'TL'], ['BR', 'R1', 'R2', 'TR'])]
    t155 = Complex(cells, glue)
    surface_is(t155, 0, True, 0, '23.4 а), fig. 155 (torus)')
    check(t155.V == 7 and t155.F == 14 and t155.regular(),
          '23.4 а), fig. 155: a правильная triangulation with 7 vertices, '
          '14 triangles')
    printed = {'TL': 4, 'T1': 1, 'T2': 5, 'TR': 4, 'BL': 4, 'B1': 1,
               'B2': 3, 'BR': 4, 'L1': 2, 'R1': 2, 'R2': 3, 'X6': 6,
               'X0': 0}
    refuted(t155.class_labels(printed) is not None,
            '23.4 а), fig. 155: printed label 3 of the bottom middle vertex '
            '(glued to the top vertex 5)')
    corrected = dict(printed, B2=5)
    labs = t155.class_labels(corrected)
    check(labs is not None and sorted(labs.values()) == list(range(7)),
          '23.4 а), fig. 155: with 5 the labels 0..6 are consistent with '
          'the gluing (the left middle vertex is 3)')
    s155 = set(t155.simplicial(labs))
    # fig. 156: the triangles read off the star-shaped picture
    s156 = {frozenset(t) for t in [
        (2, 4, 5), (3, 5, 6), (0, 5, 6), (0, 4, 5), (0, 3, 4), (1, 3, 4),
        (1, 3, 5), (2, 4, 6), (1, 4, 6), (0, 1, 6), (0, 1, 2), (0, 2, 3),
        (2, 3, 6), (1, 2, 5)]}
    check(s155 == s156,
          '23.4 а): the triangles of fig. 155 (corrected) are those of '
          'fig. 156')
    K156 = SimplicialComplex([list(t) for t in s156])
    check(K156.is_pseudomanifold() and K156.euler_characteristic() == 0
          and K156.homology(1).invariants() == (0, 0)
          and K156.homology(2).invariants() == (0,),
          '23.4 а), fig. 156: a closed orientable pseudomanifold with '
          'H_1 = Z^2, chi = 0 (the torus)')
    check(len(K156.faces()[1]) == 21,
          '23.4 а): all 21 pairs of the 7 vertices are edges')
    check(K156.is_isomorphic(simplicial_complexes.Torus()),
          '23.4 а): isomorphic to the 7-vertex torus')
    # fig. 158
    lab = lambda i, j: (i + 3 * j) % 7
    check([lab(i, 0) for i in range(7)] == [0, 1, 2, 3, 4, 5, 6]
          and [lab(i, 1) for i in range(4, 12)] == [0, 1, 2, 3, 4, 5, 6, 0],
          '23.5, fig. 158: i + 3j mod 7 gives the printed labels (lower '
          'row 0..6; upper row 0..6, 0 starting at e2 = (4, 1))')
    L = matrix(ZZ, [[7, 0], [4, 1]])
    check(abs(L.det()) == 7 and lab(7, 0) == 0 and lab(4, 1) == 0,
          '23.5, fig. 158: e1, e2 span an index-7 sublattice inside the '
          'kernel of the labelling, hence equal to it')
    reps = [(i, 0) for i in range(7)]
    tris = set()
    for (i, j) in reps:
        tris.add(frozenset([lab(i, j), lab(i + 1, j), lab(i, j + 1)]))
        tris.add(frozenset([lab(i + 1, j), lab(i, j + 1),
                            lab(i + 1, j + 1)]))
    check(len(tris) == 14 and all(len(t) == 3 for t in tris),
          '23.5, fig. 158: "7 вершин, 14 треугольников"')
    K158 = SimplicialComplex([list(t) for t in tris])
    check(K158.is_isomorphic(K156),
          '23.5: the lattice torus of fig. 158 is that of figs. 155, 156')


def projective_six():
    pos = {'TL': (130, 170), 'TR': (955, 170), 'BR': (950, 985),
           'BL': (130, 985), 'P3': (540, 430), 'P4': (690, 580),
           'P5': (540, 720), 'P6': (395, 580)}
    tri = [('TL', 'TR', 'P3'), ('TR', 'BR', 'P4'), ('BR', 'BL', 'P5'),
           ('BL', 'TL', 'P6'), ('TL', 'P3', 'P6'), ('TR', 'P3', 'P4'),
           ('BR', 'P4', 'P5'), ('BL', 'P5', 'P6'), ('P3', 'P6', 'P5'),
           ('P3', 'P4', 'P5')]
    cells = oriented(tri, pos)
    plane_disc(cells, '23.4 б), fig. 157')
    glue = [(['TL', 'TR'], ['BR', 'BL']), (['BL', 'TL'], ['TR', 'BR'])]
    rp2_157 = Complex(cells, glue)
    surface_is(rp2_157, 1, False, 0, '23.4 б), fig. 157 (RP^2)')
    labels = {'TL': 1, 'TR': 2, 'BR': 1, 'BL': 2, 'P3': 3, 'P4': 4,
              'P5': 5, 'P6': 6}
    labs = rp2_157.class_labels(labels)
    check(labs is not None and rp2_157.V == 6 and rp2_157.F == 10,
          '23.4 б), fig. 157: 6 vertices (the printed labels are '
          'consistent), 10 triangles')
    refuted(rp2_157.regular(),
            '23.4 б): fig. 157 is a правильная triangulation (the edges '
            '1 2 of the top and of the left side differ, the triangles '
            '1 2 3 and 1 2 4 meet in two vertices only)')
    s = [set(t) for t in rp2_157.simplicial(labs)]
    check({1, 2, 3} in s and {1, 2, 4} in s,
          '23.4 б): the triangles 1 2 3 and 1 2 4 of fig. 157')
    # the flip of the edge 1 2 of the left/right sides
    flipped = [t for t in s if t not in ({1, 2, 6}, {1, 2, 4})]
    flipped += [{1, 4, 6}, {2, 4, 6}]
    K = SimplicialComplex([list(t) for t in flipped])
    check(len(K.faces()[1]) == 15 and K.euler_characteristic() == 1
          and K.is_pseudomanifold() and K.homology(1).invariants() == (2,)
          and K.homology(2).invariants() == (),
          '23.4 б): with 1 4 6, 2 4 6 instead of 1 2 6, 1 2 4: 15 = C(6, 2) '
          'edges, chi = 1, H_1 = Z/2, H_2 = 0')
    check(K.is_isomorphic(simplicial_complexes.RealProjectivePlane()),
          '23.4 б): the flipped triangulation is the 6-vertex RP^2')
    ico = polytopes.icosahedron()
    vs = [tuple(v.vector()) for v in ico.vertices()]
    cls = {v: min(v, tuple(-x for x in v)) for v in vs}
    half = {frozenset(cls[tuple(w.vector())] for w in f.vertices())
            for f in ico.faces(2)}
    check(len(half) == 10
          and SimplicialComplex([list(t) for t in half]).is_isomorphic(K),
          '23.4 б): it is the icosahedron with opposite points identified')
    corrected_157(pos, labels)


def corrected_157(pos, labels):
    """The corrected fig. 157: the same square and vertices; the edge 4 6
    runs from 4 to the midpoint MR of the right side and from the glued
    midpoint ML of the left side to 6, so the left and right sides are no
    edge and the triangles 1 2 4, 1 2 6 become 1 4 6, 2 4 6."""
    pos = dict(pos, ML=(130, 577), MR=(955, 577))
    tri = [('TL', 'TR', 'P3'), ('BR', 'BL', 'P5'), ('TL', 'P3', 'P6'),
           ('TR', 'P3', 'P4'), ('BR', 'P4', 'P5'), ('BL', 'P5', 'P6'),
           ('P3', 'P6', 'P5'), ('P3', 'P4', 'P5'),
           ('TR', 'MR', 'P4'), ('MR', 'BR', 'P4'),
           ('BL', 'ML', 'P6'), ('ML', 'TL', 'P6')]
    cells = oriented(tri, pos)
    plane_disc(cells, '23.4 б), corrected fig. 157')
    top, bottom = ['TL', 'TR'], ['BR', 'BL']
    left, right = ['BL', 'ML', 'TL'], ['TR', 'MR', 'BR']
    cx = Complex(cells, [(top, bottom), (left, right)])
    surface_is(cx, 1, False, 0, '23.4 б), corrected fig. 157 (RP^2)')
    keep = ['TL', 'TR', 'P3', 'P4', 'P5', 'P6']
    G, chain = drawn_graph(cx, [left, right], keep)
    check(not G.has_multiple_edges() and not G.has_loops()
          and G.to_simple().is_isomorphic(graphs.CompleteGraph(6)),
          '23.4 б), corrected fig. 157: the edges (the left and right sides '
          'excluded, 4 6 smoothed at the glued midpoints) are the 15 edges '
          'of K_6, no two joining the same vertices')
    ends = {g: (a, b) for a, b, g in G.edges(sort=False)}
    faces = faces_of(cx, chain)
    tris = [frozenset(labels[v] for g in f['borders'] for v in ends[g])
            for f in faces]
    check(len(faces) == 10
          and all(f['chi'] == 1 and f['free'] == 0 and len(f['borders']) == 3
                  for f in faces)
          and all(len(t) == 3 for t in tris) and len(set(tris)) == 10,
          '23.4 б), corrected fig. 157: 10 triangles, open discs, each with '
          '3 edges and 3 distinct vertices, no two with the same vertices')
    # правильная: two triangles meet in nothing, one vertex, or one edge
    # with its two ends (the edges of the triangles are the chains)
    edges = [{g for g in f['borders']} for f in faces]
    ok = True
    for i, j in itertools.combinations(range(10), 2):
        cv, ce = tris[i] & tris[j], edges[i] & edges[j]
        if (len(cv), len(ce)) in ((0, 0), (1, 0)):
            continue
        g = next(iter(ce)) if len(ce) == 1 else None
        ok = ok and len(cv) == 2 and g is not None and \
            {labels[v] for v in ends[g]} == set(cv)
    check(ok, '23.4 б): the corrected fig. 157 is a правильная '
          'triangulation (chi = 1, non-orientable: RP^2)')
    flipped = set(tris)
    check(flipped == {frozenset(t) for t in (
        (1, 2, 3), (1, 2, 5), (1, 3, 6), (2, 3, 4), (1, 4, 5), (2, 5, 6),
        (3, 5, 6), (3, 4, 5), (1, 4, 6), (2, 4, 6))}
          and SimplicialComplex([list(t) for t in flipped]).is_isomorphic(
              simplicial_complexes.RealProjectivePlane()),
          '23.4 б), corrected fig. 157: the triangles are those of fig. 157 '
          'with 1 4 6, 2 4 6 instead of 1 2 4, 1 2 6, the 6-vertex RP^2')


# --------------------------------------------------------------------------
# 23.9, fig. 159
# --------------------------------------------------------------------------

def projective_map():
    pieces = {
        '2a': ['T1', 'v1', 'v2', 'R1', 'TR'],
        '4a': ['TL', 'L1', 'v4', 'v3', 'v1', 'T1'],
        '3a': ['L1', 'L2', 'v5', 'v4'],
        '2b': ['L2', 'BL', 'B1', 'v10', 'v6', 'v5'],
        '1': ['v4', 'v5', 'v6', 'v7', 'v3'],
        '5': ['v1', 'v3', 'v7', 'v8', 'v2'],
        '6': ['v6', 'v10', 'v9', 'v8', 'v7'],
        '4b': ['v10', 'B1', 'BR', 'R2', 'v9'],
        '3b': ['v2', 'v8', 'v9', 'R2', 'R1']}
    names = list(pieces)
    cells = [pieces[n] for n in names]
    country = {n: n[0] for n in names}
    plane_disc(cells, '23.9, fig. 159')
    top, bottom = ['TL', 'T1', 'TR'], ['BR', 'B1', 'BL']
    left, right = ['BL', 'L2', 'L1', 'TL'], ['TR', 'R1', 'R2', 'BR']
    cx = Complex(cells, [(top, bottom), (left, right)])
    surface_is(cx, 1, False, 0, '23.9, fig. 159 (RP^2)')
    frame = path_segments([top, bottom, left, right])
    border = set()
    for ci, c in enumerate(cells):
        for i in range(len(c)):
            if edge_key(c[i], c[(i + 1) % len(c)])[0] not in frame:
                border.add(cx.side[(ci, i)][0])
    check(all(country[names[u[0][0]]] == country[names[u[1][0]]]
              for r, u in cx.uses.items() if r not in border),
          '23.9: the glued sides join pieces of the same country (2, 3, 4)')
    pairs = set()
    for r in border:
        (c1, _), (c2, _) = cx.uses[r]
        pairs.add(frozenset([country[names[c1]], country[names[c2]]]))
    check(all(len(p) == 2 for p in pairs) and len(pairs) == 15,
          '23.9: every border separates two countries and all 15 pairs of '
          'the 6 countries share a border (the country graph is K_6, so 5 '
          'colours do not suffice)')
    regions = faces_of(cx, {r: r for r in border})
    check(len(regions) == 6 and all(f['chi'] == 1 and f['free'] == 0
                                    for f in regions),
          '23.9: the six countries are open discs')
    G, _ = drawn_graph(cx, [top, bottom, left, right],
                       ['v%d' % i for i in range(1, 11)])
    check(G.is_isomorphic(graphs.PetersenGraph()),
          '23.9: the borders form the Petersen graph (10 vertices, 15 edges)')


# --------------------------------------------------------------------------
# 23.11-23.18: words
# --------------------------------------------------------------------------

def words():
    w1 = handle_word(1, 'x') + cap_word(1, 'y')
    w2 = cap_word(3, 'z')
    a, b = word_complex(w1), word_complex(w2)
    surface_is(a, -1, False, 0, '23.11, fig. 160: T^2 # RP^2')
    surface_is(b, -1, False, 0, '23.11, fig. 160: RP^2 # RP^2 # RP^2')
    # 23.12, fig. 161: the Klein bottle square cut into three strips
    cells = [['B0', 'B1', 'T1', 'T0'], ['B1', 'B2', 'T2', 'T1'],
             ['B2', 'B3', 'T3', 'T2']]
    k = Complex(cells, [(['B0', 'T0'], ['B3', 'T3']),
                        (['B0', 'B1', 'B2', 'B3'], ['T3', 'T2', 'T1', 'T0'])])
    surface_is(k, 0, False, 0, '23.12: the square (a up, a up; b, b '
               'reversed)')
    mid = Complex([cells[1]], [(['B1', 'B2'], ['T2', 'T1'])])
    outer = Complex([cells[0], cells[2]],
                    [(['B0', 'T0'], ['B3', 'T3']),
                     (['B0', 'B1'], ['T3', 'T2']),
                     (['B2', 'B3'], ['T1', 'T0'])])
    surface_is(mid, 0, False, 1, '23.12, fig. 161: the middle strip '
               '(a Moebius band)')
    surface_is(outer, 0, False, 1, '23.12, fig. 161: the two outer strips '
               '(a Moebius band)')
    # 23.13, 23.14: figs. 162, 163 (clockwise side numbers)
    for order, chi, label in (
            ([1, 3, 2, 4, 5, 7, 6, 8], -2, '23.13, fig. 162'),
            ([12, 1, 3, 2, 4, 5, 7, 6, 8, 9, 11, 10], -4, '23.14, fig. 163')):
        w = [('s%d' % ((s + 1) // 2), 1 if s % 2 else -1) for s in order]
        cx = word_complex(w)
        surface_is(cx, chi, True, 0, label)
        check(corner_count(cx, len(order)) == 1,
              label + ': all vertices of the polygon are one '
              'point ("все вершины ... представляют одну точку")')
    # 23.15-23.17
    for g in range(1, 5):
        cx = word_complex(handle_word(g, 'h'))
        surface_is(cx, 2 - 2 * g, True, 0, '23.17: M_%d' % g)
    for al in range(1, 6):
        cx = word_complex(cap_word(al, 'c'))
        surface_is(cx, 2 - al, False, 0, '23.17: N_%d' % al)
    for (x, ox), (y, oy) in itertools.product(
            [(handle_word(1, 'p'), True), (handle_word(2, 'p'), True),
             (cap_word(1, 'p'), False), (cap_word(2, 'p'), False)],
            [(handle_word(1, 'q'), True), (cap_word(1, 'q'), False),
             (cap_word(3, 'q'), False)]):
        X, Y, XY = word_complex(x), word_complex(y), word_complex(x + y)
        check(XY.chi() == X.chi() + Y.chi() - 2
              and XY.orientable() == (ox and oy) and XY.is_surface(),
              '23.15, 23.16: chi(X # Y) = chi X + chi Y - 2, X # Y '
              'orientable iff both are (chi X = %d, chi Y = %d)'
              % (X.chi(), Y.chi()))
    # 23.18: k holes: e1 d1 e1^-1 e2 d2 e2^-1 ... (d_i free) for k >= 1
    for kk in range(1, 5):
        w = []
        for i in range(kk):
            w += [('e%d' % i, 1), ('d%d' % i, 1), ('e%d' % i, -1)]
        cx = word_complex(w)
        surface_is(cx, 2 - kk, True, kk, '23.18: S^2 minus %d discs' % kk)


# --------------------------------------------------------------------------
# 23.20, figs. 164, 165; 23.24, fig. 166
# --------------------------------------------------------------------------

def moebius_utility():
    cells = {
        'A': ['TL', 'TR', 'R4', 'W3', 'H3', 'L1'],
        'B': ['L2', 'L1', 'H3'],
        'C': ['L3', 'L2', 'H3', 'W3', 'H2', 'W1', 'H1'],
        'D': ['L4', 'L3', 'H1'],
        'E': ['BL', 'L4', 'H1', 'W1', 'R1', 'BR'],
        'F': ['W1', 'H2', 'W2', 'R2', 'R1'],
        'G': ['W2', 'R3', 'R2'],
        'H': ['H2', 'W3', 'R4', 'R3', 'W2']}
    cl = list(cells.values())
    plane_disc(cl, '23.20, fig. 164')
    left = ['BL', 'L4', 'L3', 'L2', 'L1', 'TL']     # arrow up
    right = ['TR', 'R4', 'R3', 'R2', 'R1', 'BR']    # arrow down
    top, bottom = ['TL', 'TR'], ['BL', 'BR']
    cx = Complex(cl, [(left, right)])
    surface_is(cx, 0, False, 1, '23.20, fig. 164 (a Moebius band)')
    houses, wells = ['H1', 'H2', 'H3'], ['W1', 'W2', 'W3']
    G, chain = drawn_graph(cx, [left, right, top, bottom], houses + wells)
    check(G.is_isomorphic(graphs.CompleteBipartiteGraph(3, 3))
          and all(G.has_edge(h, w) for h in houses for w in wells),
          '23.20, fig. 164: the drawn graph is K_{3,3}, houses Д and wells К '
          'the two parts')
    faces = faces_of(cx, chain)
    discs = [f for f in faces if f['free'] == 0]
    rim = [f for f in faces if f['free'] > 0]
    check(len(faces) == 4 and len(discs) == 3
          and all(f['chi'] == 1 for f in discs)
          and len(rim) == 1 and rim[0]['chi'] == 0
          and rim[0]['free'] == 2,
          '23.20, fig. 164: K_{3,3} cuts the band into 3 discs and one '
          'annulus along the edge of the band; capped (RP^2): 6 - 9 + 4 = 1')
    # fig. 165: the nine segments
    seg = [('D1', 'K2'), ('D1', 'K3'), ('K1', 'D3'), ('K1', 'D2'),
           ('K2', 'D2'), ('D3', 'K3'), ('D1', 'K1'), ('K2', 'D3'),
           ('D2', 'K3')]
    G165 = Graph(seg)
    check(G165.is_isomorphic(graphs.CompleteBipartiteGraph(3, 3))
          and set(G165.bipartite_sets()[0]) in ({'D1', 'D2', 'D3'},
                                                {'K1', 'K2', 'K3'}),
          '23.20, fig. 165: the segments form K_{3,3} (parts Д and К)')
    ladder = Complex([['v0', 'v1', 'v4', 'v3'], ['v1', 'v2', 'v5', 'v4'],
                      ['v2', 'v3', 'v0', 'v5']])
    surface_is(ladder, 0, False, 1, '23.20, fig. 165: three quadrilaterals '
               'on the rungs v_i v_(i+3) of a hexagon (a Moebius band)')
    skel = Graph([(cx_a, cx_b) for c in ladder.cells
                  for cx_a, cx_b in zip(c, c[1:] + c[:1])])
    check(skel.is_isomorphic(graphs.CompleteBipartiteGraph(3, 3)),
          '23.20, fig. 165: its edges (the hexagon and the rungs) form '
          'K_{3,3}, D and K alternating on the boundary')
    # fig. 166: three discs, a twisted band on each, two untwisted strips
    cells, glue = [], []
    for i in range(3):
        d = ['d%d_%d' % (i, j) for j in range(8)]
        cells.append(d)
        q = ['m%d_%d' % (i, j) for j in range(4)]
        cells.append(q)
        glue.append(([q[0], q[1]], [d[1], d[0]]))
        glue.append(([q[2], q[3]], [d[2], d[3]]))        # twisted
    for i in range(2):
        d, e = cells[2 * i], cells[2 * i + 2]
        s = ['s%d_%d' % (i, j) for j in range(4)]
        cells.append(s)
        glue.append(([s[0], s[1]], [d[5], d[4]]))
        glue.append(([s[2], s[3]], [e[7], e[6]]))        # untwisted
    one = Complex(cells[:2], glue[:2])
    surface_is(one, 0, False, 1, '23.24, fig. 166: a disc with a twisted '
               'band (a Moebius band)')
    whole = Complex(cells, glue)
    surface_is(whole, -2, False, 1, '23.24, fig. 166: three Moebius bands '
               'joined by two strips (N_3 minus a disc: chi(N_3) - 1 = -2)')


# --------------------------------------------------------------------------
# 23.25, fig. 167
# --------------------------------------------------------------------------

def torus_four_four():
    cells = [
        ['TL', 't1', 'l1'], ['l1', 't1', 't2', 'l2'],
        ['l2', 't2', 't3', 'l3'], ['l3', 't3', 't5', 'D1', 'K1', 'l4'],
        ['t5', 't6', 'D1'], ['t6', 't7', 'D1'],
        ['t7', 't8', 'D2', 'K1', 'D1'], ['t8', 't9', 'D3', 'K3', 'D2'],
        ['t9', 't10', 'D4', 'r2', 'r3', 'D3'], ['t10', 't11', 'D4'],
        ['t11', 'TR', 'r1', 'D4'], ['D4', 'r1', 'r2'], ['D3', 'r3', 'r4'],
        ['D3', 'r4', 'BR', 'b11', 'K3'],
        ['K3', 'b11', 'b10', 'K4', 'b7', 'b6'], ['K4', 'b8', 'b7'],
        ['K4', 'b9', 'b8'], ['K4', 'b10', 'b9'],
        ['K3', 'b6', 'b5', 'K2', 'D2'], ['K2', 'b5', 'b3'],
        ['K2', 'b3', 'b2'], ['K1', 'D2', 'K2', 'b2', 'b1'],
        ['l4', 'K1', 'b1', 'BL']]
    nums = [1, 2, 3, 5, 6, 7, 8, 9, 10, 11]
    top = ['TL'] + ['t%d' % i for i in nums] + ['TR']
    bottom = ['BL'] + ['b%d' % i for i in nums] + ['BR']
    left = ['BL', 'l4', 'l3', 'l2', 'l1', 'TL']
    right = ['BR', 'r4', 'r3', 'r2', 'r1', 'TR']
    pts = {p for c in cells for p in c}
    plane = Complex(cells)
    check(len(pts) == 40 and plane.E == 62 and plane.F == 23,
          '23.25, fig. 167: 40 points, 62 segments, 23 cells')
    plane_disc(cells, '23.25, fig. 167')
    cx = Complex(cells, [(top, bottom), (left, right)])
    surface_is(cx, 0, True, 0, '23.25, fig. 167 (the torus)')
    houses = ['D%d' % i for i in range(1, 5)]
    wells = ['K%d' % i for i in range(1, 5)]
    G, chain = drawn_graph(cx, [top, bottom, left, right], houses + wells)
    check(G.is_isomorphic(graphs.CompleteBipartiteGraph(4, 4))
          and all(G.has_edge(h, w) for h in houses for w in wells),
          '23.25, fig. 167: the drawn graph is K_{4,4}, houses Д and wells К '
          'the two parts')
    faces = faces_of(cx, chain)
    check(len(faces) == 8 and all(f['chi'] == 1 and f['free'] == 0
                                  and len(f['borders']) == 4
                                  for f in faces),
          '23.25, fig. 167: K_{4,4} cuts the torus into 8 open discs, each '
          'bounded by 4 edges: 8 - 16 + 8 = 0')


def main():
    squares_154()
    counting()
    torus_seven()
    projective_six()
    projective_map()
    words()
    moebius_utility()
    torus_four_four()
    print('ok section-23: %d checks' % COUNT[0])


if __name__ == '__main__':
    main()
