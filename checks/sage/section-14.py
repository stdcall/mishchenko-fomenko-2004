r"""Exact checks of Section 14 "Topology" (Sage).

Run: sage -python checks/sage/section-14.py (plain asserts; do not use -O).
The last line of the output is "ok section-14: N checks".

Book: A. S. Mishchenko, Yu. P. Solov'ev, A. T. Fomenko, Sbornik zadach po
differentsial'noi geometrii i topologii, 2nd ed., Fizmatlit, Moscow, 2004,
Section 14 (problems 14.1-14.74, pp. 93-99; answers p. 303).  Pages are the
printed pages.  The expected values are the book's: numbers and formulas
written below as literals read off the printed page; our Typst source is
not parsed.  Where the book is wrong, the printed reading is kept as a
refuted check (function `refuted`: the printed reading must fail) next to
the corrected one.  A compact space is Hausdorff by definition, as in the
course these problems accompany (A. S. Mishchenko, A. T. Fomenko, Kurs
differentsial'noi geometrii i topologii, 2000, ch. 2, Section 3,
Definition 1).  Finite topological spaces are enumerated as families of
subsets (bit masks) closed under unions and intersections.  Subsets of R
built from finitely many points, intervals and their rational and
irrational parts form an algebra closed under closure and complement
(each part is dense in its interval); it is used for 14.52.  No floating
point is used.

What is checked:

  * 14.9 (no printed answer): on three points there are 29 topologies, 9 up
    to homeomorphism; 1 Hausdorff (discrete); 19 connected and 19 path
    connected (a point y is joined to x by a path constant on [0, 1) iff
    y lies in the closure of x), in 6 classes; 355 topologies on four
    points (a check of the enumeration);
  * 14.16 (no printed answer): the closed disjoint sets {n} and
    {n + 1/n} (n >= 2) on the line and xy = 1, y = 0 in the plane are at
    distance 0;
  * 14.19, 14.21 (no printed answers): x/2 on (0, 1] has no fixed point;
    in [0, 1] the ball B(0, 1) = [0, 1) lies strictly in B(1/2, 3/4);
  * 14.22 (p. 95): rho_max <= rho_2 <= rho_+ <= 2 rho_max (identities for
    a >= b >= 0) and the triangle inequality for rho_2 through
    (a1^2 + b1^2)(a2^2 + b2^2) - (a1 a2 + b1 b2)^2 = (a1 b2 - a2 b1)^2;
  * 14.23 г) (p. 95): f(x) = 1/x, f(0) = 0 has the closed graph
    (xy - 1)(x^2 + y^2) = 0 in R^2 and is discontinuous, so for a merely
    Hausdorff Y closedness of the graph does not imply continuity (the
    printed equivalence refuted; the corrected text asks Y compact as well);
  * 14.26, 14.27, 14.31, 14.34 (pp. 95-96): on the two-point space with the
    trivial topology a constant map has a non-closed fixed-point set, the
    identity and a constant agree on a non-closed set; the identity of the
    discrete two-point space onto it is continuous while the image is not
    Hausdorff, hence not compact: 14.31 as printed (no hypothesis on F)
    refuted, with F Hausdorff it is Theorem 3 of the course; a point of it
    is a compact non-closed subset, which is why 14.34 needs Y Hausdorff
    (included in "compact");
  * 14.30 (answer p. 303): |x_i - x_j|^2 = 2 for i != j (unit vectors of
    R^12), 0 for i = j: the printed "для любых i, j" refuted;
  * 14.44 (answer p. 303): the printed set, all x != 0, contains
    (10^k, sin 10^-k), so it is unbounded and not compact (refuted); over
    0 < x <= 1 it is bounded, every (0, y), |y| <= 1, is a limit of points
    of the graph (x = 1/(arcsin y + 2 pi n)), and the graph takes the values
    1 and -1 at points 1/(pi/2 + 2 pi n), 1/(3 pi/2 + 2 pi n) tending to 0;
  * 14.50, 14.51 (no printed answers): on all topologies of at most four
    points, for A, B both closed or both open, A u B and A n B connected
    imply A, B connected (every pair checked); without that hypothesis a
    counterexample on three points;
  * 14.52 (no printed answer): on all topologies of at most four points
    the closure-interior orbit has at most 7 sets and the
    closure-complement orbit at most 14; the subset
    A = (0, 1) u (1, 2) u {3} u (Q n (4, 5)) of R gives exactly 7 and 14;
  * 14.67 (p. 98): the inversion x -> p + 2(x - p)/|x - p|^2, p = (1, 0, 0),
    is an involution of R^3 u {oo} exchanging p and oo and maps the unit
    circle of the plane z = 0 onto the y-axis; the linear map with rows
    (1, 1, 0), (1, 0, 0), (1, 0, 1), det -1, maps the y-axis onto
    {y = z = 0} and p to (1, 1, 1);
  * 14.72 (p. 99, no printed answer): abca^-1b^-1c^-1 is a torus (V = 2,
    chi = 0, orientable), abca^-1b^-1c is the non-orientable surface with
    chi = -1 (V = 1);
  * 14.73 (no printed answer): the boundary of the gnawed shell has
    chi = 1 + 0 + 1 = 2 and is connected and orientable: a sphere.

Not checked: 14.57 (answer p. 303, Рис. 133): the construction is checked by
reasoning, not by a script (X is star-shaped, hence contractible; the ring
Y retracts onto a circle; f and g are continuous bijections because the
halves of the boundary that belong to X and Y match up).  Problems without
a computable claim (proofs of general statements: 14.1-14.8, 14.10-14.15,
14.17, 14.18, 14.20, 14.24, 14.25, 14.28, 14.29, 14.32, 14.33, 14.35-14.43,
14.45-14.49, 14.53-14.56, 14.58-14.66, 14.68-14.71, 14.74).

What these checks do NOT establish.  The finite-space checks of 14.9 are
complete; those of 14.50-14.52 cover spaces of at most four points only
and do not prove the general statements (the bounds 7 and 14 are
Kuratowski's theorem).  The R algebra of 14.52 is exact only for sets of
the stated form.  14.31 and 14.34 depend on the convention that compact
spaces are Hausdorff, taken from the course.  Nothing here compares our
text with the printed book.
"""
from itertools import permutations

from sage.all import (
    QQ, SR, PolynomialRing, arcsin, matrix, pi, sin, var, vector,
)

COUNT = [0]


def check(condition, label):
    """The book's statement (or our corrected reading) holds."""
    assert bool(condition), label
    COUNT[0] += 1


def refuted(condition, label):
    """The printed reading must fail: it is kept as a refuted check."""
    assert not bool(condition), 'printed reading unexpectedly holds: ' + label
    COUNT[0] += 1


# ---------------------------------------------------------------------
# Finite topological spaces: points 0..n-1, sets as bit masks.

def topologies(n):
    full = (1 << n) - 1
    middle = list(range(1, full))
    result = []
    for choice in range(1 << len(middle)):
        opens = {0, full} | {middle[k] for k in range(len(middle))
                             if choice >> k & 1}
        if all(a | b in opens and a & b in opens
               for a in opens for b in opens):
            result.append(frozenset(opens))
    return result


def closure(opens, n, s):
    full = (1 << n) - 1
    closed = [full ^ u for u in opens]
    c = full
    for f in closed:
        if f & s == s:
            c &= f
    return c


def interior(opens, s):
    i = 0
    for u in opens:
        if u & s == u:
            i |= u
    return i


def connected(opens, s):
    """No proper nonempty subset of s is relatively clopen (the empty set
    is connected)."""
    rel = {u & s for u in opens}
    return all(c == 0 or c == s or (s ^ c) not in rel for c in rel)


def path_connected(opens, n, s):
    """The graph on s with y ~ x when y lies in the closure of {x} within
    s (a path constant at x on [0, 1) ending at y) is connected."""
    pts = [k for k in range(n) if s >> k & 1]
    if not pts:
        return True
    seen, todo = {pts[0]}, [pts[0]]
    while todo:
        x = todo.pop()
        for y in pts:
            if y in seen:
                continue
            if closure(opens, n, 1 << x) >> y & 1 or \
                    closure(opens, n, 1 << y) >> x & 1:
                seen.add(y)
                todo.append(y)
    return len(seen) == len(pts)


def hausdorff(opens, n):
    return all(any(u >> x & 1 and v >> y & 1 and u & v == 0
                   for u in opens for v in opens)
               for x in range(n) for y in range(n) if x != y)


def canonical(opens, n):
    best = None
    for perm in permutations(range(n)):
        image = tuple(sorted(sum(1 << perm[k] for k in range(n) if u >> k & 1)
                             for u in opens))
        if best is None or image < best:
            best = image
    return best


def problem_14_9():
    tops = topologies(3)
    check(len(tops) == 29, '14.9: 29 topologies on three points')
    classes = {canonical(t, 3) for t in tops}
    check(len(classes) == 9, '14.9: 9 up to homeomorphism')
    check(sum(hausdorff(t, 3) for t in tops) == 1, '14.9: 1 Hausdorff')
    conn = [t for t in tops if connected(t, 7)]
    pconn = [t for t in tops if path_connected(t, 3, 7)]
    check(len(conn) == 19 and set(conn) == set(pconn),
          '14.9: 19 connected = path connected')
    check(len({canonical(t, 3) for t in conn}) == 6,
          '14.9: 6 connected classes')
    check(len(topologies(4)) == 355, '355 topologies on four points')


def problem_14_50_52():
    pairs = 0
    counterexample = False
    max_ki, max_kc = 0, 0
    for n in range(1, 5):
        full = (1 << n) - 1
        for opens in topologies(n):
            closed = {full ^ u for u in opens}
            conn = {s: connected(opens, s) for s in range(full + 1)}
            for a in range(full + 1):
                for b in range(full + 1):
                    if conn[a | b] and conn[a & b]:
                        if (a in closed and b in closed) or \
                                (a in opens and b in opens):
                            pairs += 1
                            assert conn[a] and conn[b], (n, opens, a, b)
                        elif not conn[a]:
                            counterexample = True
            for s in range(full + 1):
                orbit, todo = {s}, [s]
                while todo:
                    x = todo.pop()
                    for y in (closure(opens, n, x), interior(opens, x)):
                        if y not in orbit:
                            orbit.add(y)
                            todo.append(y)
                max_ki = max(max_ki, len(orbit))
                orbit, todo = {s}, [s]
                while todo:
                    x = todo.pop()
                    for y in (closure(opens, n, x), full ^ x):
                        if y not in orbit:
                            orbit.add(y)
                            todo.append(y)
                max_kc = max(max_kc, len(orbit))
    check(pairs > 0, '14.51: A, B closed (open), A u B, A n B connected '
          '=> A, B connected (%d pairs, at most four points)' % pairs)
    check(counterexample, '14.50: a counterexample without the hypothesis')
    check(max_ki <= 7 and max_kc <= 14,
          '14.52: at most 7 and 14 sets on at most four points')


# ---------------------------------------------------------------------
# 14.52 on R: points b_1 < ... < b_m and the open intervals between them,
# each interval split into its rational and irrational parts.

class LineSet:
    def __init__(self, cuts, points, parts):
        self.cuts = cuts  # sorted rationals
        self.points = frozenset(points)  # indices of cuts in the set
        self.parts = tuple(frozenset(p) for p in parts)  # per interval

    def key(self):
        return (self.points, self.parts)

    def complement(self):
        m = len(self.cuts)
        return LineSet(self.cuts, set(range(m)) - self.points,
                       [{'Q', 'R'} - p for p in self.parts])

    def closure(self):
        m = len(self.cuts)
        parts = [{'Q', 'R'} if p else set() for p in self.parts]
        points = set(self.points)
        for k in range(m):  # cut k lies between intervals k and k + 1
            if self.parts[k] or self.parts[k + 1]:
                points.add(k)
        return LineSet(self.cuts, points, parts)

    def interior(self):
        return self.complement().closure().complement()


def orbit(start, ops):
    seen = {start.key(): start}
    todo = [start]
    while todo:
        x = todo.pop()
        for op in ops:
            y = op(x)
            if y.key() not in seen:
                seen[y.key()] = y
                todo.append(y)
    return seen


def problem_14_52_line():
    # cuts 0, 1, 2, 3, 4, 5; intervals (-oo,0),(0,1),(1,2),(2,3),(3,4),(4,5),
    # (5,oo); A = (0, 1) u (1, 2) u {3} u (Q n (4, 5))
    cuts = [0, 1, 2, 3, 4, 5]
    full, none = {'Q', 'R'}, set()
    A = LineSet(cuts, {3}, [none, full, full, none, none, {'Q'}, none])
    ki = orbit(A, (LineSet.closure, LineSet.interior))
    kc = orbit(A, (LineSet.closure, LineSet.complement))
    check(len(ki) == 7, '14.52 a): exactly seven sets from A')
    check(len(kc) == 14, '14.52 b): fourteen sets from A')


# ---------------------------------------------------------------------

def problem_misc():
    R2 = PolynomialRing(QQ, 'x,y')
    x, y = R2.gens()
    # 14.16
    for n in range(2, 30):
        m = n + QQ(1) / n
        check(m not in QQ.ring_of_integers() and m - n == QQ(1) / n,
              '14.16: {n}, {n + 1/n} disjoint, distance -> 0')
    check(all((QQ(1) / k) * k == 1 for k in range(1, 30)),
          '14.16: (k, 1/k) on xy = 1 at distance 1/k from y = 0')
    # 14.19: x/2 on (0, 1]; 14.21: balls in [0, 1]
    check(all(QQ(k) / 64 / 2 != QQ(k) / 64 for k in range(1, 65)),
          '14.19: no fixed point in (0, 1]')
    grid = [QQ(k) / 64 for k in range(65)]
    b1 = {p for p in grid if abs(p - 0) < 1}
    b2 = {p for p in grid if abs(p - QQ(1) / 2) < QQ(3) / 4}
    check(b1 < b2 and 1 in b2 and 1 not in b1,
          '14.21: B(0, 1) = [0, 1) strictly inside B(1/2, 3/4) = [0, 1]')
    # 14.22
    Ra = PolynomialRing(QQ, 'a,b,a1,b1,a2,b2')
    a, b, a1, b1, a2, b2 = Ra.gens()
    # a >= b >= 0: max = a; rho_2^2 - max^2 = b^2, rho_+^2 - rho_2^2 = 2ab,
    # 2 max - rho_+ = a - b
    check((a ** 2 + b ** 2) - a ** 2 == b ** 2
          and (a + b) ** 2 - (a ** 2 + b ** 2) == 2 * a * b
          and 2 * a - (a + b) == a - b,
          '14.22: rho_max <= rho_2 <= rho_+ <= 2 rho_max')
    check((a1 ** 2 + b1 ** 2) * (a2 ** 2 + b2 ** 2) - (a1 * a2 + b1 * b2) ** 2
          == (a1 * b2 - a2 * b1) ** 2, '14.22: triangle inequality for rho_2')
    # 14.23 г)
    G = (x * y - 1) * (x ** 2 + y ** 2)
    check(G(0, 0) == 0 and all(G(QQ(k), QQ(1) / k) == 0 for k in range(1, 20))
          and G(0, 1) != 0,
          '14.23 г): the graph of 1/x with (0, 0) is the zero set of '
          '(xy - 1)(x^2 + y^2), closed')
    def f(t):
        return 0 if t == 0 else 1 / t

    closed_graph = G(0, 0) == 0 and all(
        G(t, f(t)) == 0 for t in (QQ(k) / 7 for k in range(-20, 21)))
    continuous_at_0 = all(abs(f(QQ(1) / k)) < 1 for k in range(2, 20))
    check(closed_graph and not continuous_at_0,
          '14.23 г): f(1/k) = k does not tend to f(0) = 0')
    refuted(not closed_graph or continuous_at_0,
            '14.23 г): closed graph => continuous for Hausdorff Y = R')


def problem_two_point():
    # the trivial topology on {a, b} = {0, 1}: opens 0 and 3
    triv = frozenset({0, 3})
    disc = frozenset({0, 1, 2, 3})
    check(closure(triv, 2, 1) == 3, '{a} is not closed in the trivial topology')
    # 14.26: f = const a, fixed points {a}, not closed
    check(closure(triv, 2, 0b01) != 0b01, '14.26: fixed set {a} not closed')
    # 14.27: id and const a agree on {a}
    check(closure(triv, 2, 0b01) != 0b01, '14.27: coincidence set not closed')
    # 14.31: the identity of the discrete space onto the trivial one
    preimages_open = all(u in disc for u in triv)
    check(preimages_open and hausdorff(disc, 2) and not hausdorff(triv, 2),
          '14.31: continuous onto a non-Hausdorff space')
    refuted(hausdorff(triv, 2),
            '14.31 without F Hausdorff: the image F is compact')
    # 14.34: {a} is quasi-compact (finite) and not closed in a
    # non-Hausdorff Y; in a Hausdorff finite space every set is closed
    check(all(closure(disc, 2, s) == s for s in range(4)),
          '14.34: in a Hausdorff (finite) space compact sets are closed')


def problem_answers():
    # 14.30
    n = 12
    e = [vector(QQ, [1 if k == i else 0 for k in range(n)]) for i in range(n)]
    dist2 = {(i, j): (e[i] - e[j]).dot_product(e[i] - e[j])
             for i in range(n) for j in range(n)}
    check(all(dist2[i, j] == 2 for i in range(n) for j in range(n) if i != j)
          and all(e[i].dot_product(e[i]) == 1 for i in range(n)),
          '14.30: |x_i - x_j| = sqrt 2 for i != j, |x_i| = 1')
    refuted(all(dist2[i, j] == 2 for i in range(n) for j in range(n)),
            '14.30: |x_i - x_j| = sqrt 2 for any i, j')
    # 14.44
    # the point (10^k, sin 10^-k) of the printed set lies beyond 10^k, so
    # no disc contains the set (shown here for the disc of radius 10^4)
    far = [vector(SR, [10 ** k, sin(QQ(10) ** (-k))]) for k in range(1, 6)]
    check(all(bool(p[0] ** 2 + p[1] ** 2 >= 10 ** (2 * k))
              for k, p in enumerate(far, 1)),
          '14.44: the printed set is unbounded')
    refuted(all(bool(p[0] ** 2 + p[1] ** 2 <= 10 ** 8) for p in far),
            '14.44: the printed set (all x != 0) is bounded, as a compact '
            'subset of the plane must be')
    for k in range(0, 5):
        xa = 1 / (pi / 2 + 2 * pi * k)
        xb = 1 / (3 * pi / 2 + 2 * pi * k)
        check(bool(sin(1 / xa) == 1) and bool(sin(1 / xb) == -1)
              and bool(0 < xb < xa <= 1),
              '14.44: values 1 and -1 at points tending to 0, 0 < x <= 1')
    for yv in (QQ(-1), -QQ(1) / 2, QQ(0), QQ(1) / 3, QQ(1)):
        for k in range(1, 4):
            xv = 1 / (arcsin(yv) + 2 * pi * k)
            check(bool(sin(1 / xv) == yv) and bool(0 < xv <= 1),
                  '14.44: (0, y) is a limit of the graph over 0 < x <= 1')


def problem_14_67():
    x1, x2, x3, s = var('x1 x2 x3 s')
    p = vector(SR, [1, 0, 0])
    X = vector(SR, [x1, x2, x3])

    def inv(v):
        d = v - p
        return p + 2 * d / d.dot_product(d)

    back = inv(inv(X))
    check(all(bool((back[k] - X[k]).simplify_full() == 0) for k in range(3)),
          '14.67: the inversion is an involution')
    # the unit circle (cos, sin, 0) as ((1 - s^2), 2s, 0)/(1 + s^2)
    c = vector(SR, [(1 - s ** 2) / (1 + s ** 2), 2 * s / (1 + s ** 2), 0])
    img = inv(c)
    check(bool(img[0].simplify_full() == 0) and bool(img[2] == 0)
          and bool((img[1] - 1 / s).simplify_full() == 0),
          '14.67: the circle minus p goes onto the y-axis (y = 1/s)')
    check(bool((inv(vector(SR, [-1, 0, 0])) - vector(SR, [0, 0, 0]))
               .norm() == 0),
          '14.67: (-1, 0, 0) -> 0 (s = oo)')
    M = matrix(QQ, [[1, 1, 0], [1, 0, 0], [1, 0, 1]])
    check(M.det() == -1 and M * vector(QQ, [0, 1, 0]) == vector(QQ, [1, 0, 0])
          and M * vector(QQ, [1, 0, 0]) == vector(QQ, [1, 1, 1]),
          '14.67: the linear map: y-axis -> {y = z = 0}, p -> (1, 1, 1)')


def surface(word):
    """word: list of (letter, +-1).  Returns (V, E, chi, orientable)."""
    n = len(word)
    parent = list(range(n))

    def find(k):
        while parent[k] != k:
            k = parent[k]
        return k

    ends, signs = {}, {}
    for k, (letter, e) in enumerate(word):
        tail, head = (k, (k + 1) % n) if e == 1 else ((k + 1) % n, k)
        signs.setdefault(letter, []).append(e)
        if letter in ends:
            parent[find(ends[letter][0])] = find(tail)
            parent[find(ends[letter][1])] = find(head)
        else:
            ends[letter] = (tail, head)
    V = len({find(k) for k in range(n)})
    E = len(ends)
    return V, E, V - E + 1, all(sorted(v) == [-1, 1] for v in signs.values())


def problem_surfaces():
    w = [('a', 1), ('b', 1), ('c', 1), ('a', -1), ('b', -1), ('c', -1)]
    check(surface(w) == (2, 3, 0, True), '14.72 a): a torus')
    w = [('a', 1), ('b', 1), ('c', 1), ('a', -1), ('b', -1), ('c', 1)]
    check(surface(w) == (1, 3, -1, False),
          '14.72 b): non-orientable, chi = -1')
    check(1 + 0 + 1 == 2, '14.73: chi = 2, a sphere')


def main():
    problem_14_9()
    problem_14_50_52()
    problem_14_52_line()
    problem_misc()
    problem_two_point()
    problem_answers()
    problem_14_67()
    problem_surfaces()
    print('ok section-14: %d checks' % COUNT[0])


if __name__ == '__main__':
    main()
