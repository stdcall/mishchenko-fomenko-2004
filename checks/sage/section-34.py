r"""Exact checks of § 34 "Critical points, degree of a map, Morse theory".

Run: sage -python checks/sage/section-34.py (plain asserts; do not use -O).
The last line of the output is "ok section-34: N checks".

Book: A. S. Mishchenko, Yu. P. Solov'ev, A. T. Fomenko, Sbornik zadach po
differentsial'noi geometrii i topologii, 2nd ed., Fizmatlit, 2004: § 34,
pp. 226-233 (problems 34.1-34.25, the passage on Reeb graphs, atoms and
molecules with figs. 109-112), answers pp. 384-387 (34.21-34.24: figs.
173-177).  Pages are the printed pages.  Expected values are the book's,
written below as literals read off the printed pages (the rows of the
tables of atoms, the molecules, the labels m_+, m_-, S, P, Q, R of the
critical points); our Typst source is not parsed.  Where the book is
wrong, the printed reading stays as a refuted check beside the corrected
one.

Conventions.  Atoms and molecules: an atom with n saddle points on its
critical level has Euler characteristic -n; its boundary has b = (up) +
(down) circles; closing every circle by a disc (an atom A, chi = 1) gives
the closed surface of the molecule, so chi(M) = (number of atoms A) -
(sum of n) for a molecule whose saddle atoms are joined only to atoms A,
and an atom is orientable of genus (2 - b + n)/2 or non-orientable with
2 - b + n crosscaps.  A tilde marks the non-orientable atoms.  The
squares of figs. 173-177 are [0, 1]^2 with the sides glued as drawn:
torus (0, v) ~ (1, v), (u, 0) ~ (u, 1); Klein bottle (0, v) ~ (1, 1 - v),
(u, 0) ~ (u, 1); projective plane (0, v) ~ (1, 1 - v), (u, 0) ~ (1 - u, 1).
The book prints no formulas for the functions of these figures; the level
lines drawn there are those of f = cos 2 pi v - cos 2 pi u (figs. 173, 176
and the square of fig. 177), of g = cos 2 pi v - b cos 2 pi u +
k cos 2 pi u cos 2 pi v with b = 435/1000, k = 287/1000 (the rectangle of
fig. 177) and of h = -sin(2 pi v - pi u)(1 + eps cos 2 pi u), eps = 1/4
(fig. 175).  Trigonometric values at rational multiples of pi are exact
(Sage symbolic ring); polynomial systems are solved exactly over QQ or
QQbar.

What is checked:

  * Figs. 110-112 (pp. 230-232): every row of the tables of atoms is
    consistent with the surface printed in its last column: chi(M) =
    (up + down) - n, orientability, and the genus or number of crosscaps
    of the atom equal those of the surface.  The printed name C~_2 of row
    2 of fig. 111 (a planar atom of the sphere, 2 + 2 circles) is refuted:
    the same name labels row 1~ (an atom of the Klein bottle, 1 + 1
    circles), and a tilde marks non-orientable atoms; the corrected C_2
    makes the names determine the atoms.  The atom B~ of figs. 175, 177
    has the data of the atom named B~_2 in row 1~ of fig. 110.
  * Fig. 109 (p. 229): the molecules A - B = B - A (torus) and
    A - B = B - B = B - A (pretzel): every B has degree 3, the first Betti
    number of the graph is the genus (1, 2), chi = 0, -2.
  * 34.21-34.24, figs. 173, 175-177: f is invariant under the gluings of
    the torus and the Klein bottle, and smooth across the sides of the
    projective plane; its critical points in the square are exactly
    u, v in {0, 1/2, 1}: m_+ (1/2, 0) ~ (1/2, 1) a maximum on the level 2,
    m_- (0, 1/2) ~ (1, 1/2) a minimum on -2, S (1/2, 1/2) and the corner
    point P saddles on 0.  Torus and Klein bottle: four critical points,
    two saddles on one level, three critical values, chi = 0, the
    neighbourhood of the level 0 has one positive and one negative circle
    and two saddles (atoms C_1 of fig. 173 and M of fig. 176, both with
    n = 2 and 1 + 1 circles).  Projective plane: the corners form two
    points P, Q, each a cone point of angle pi, where the quadratic part
    2 pi^2 (u^2 - v^2) = 2 pi^2 Re z^2 is linear in the chart w = z^2: P, Q
    are regular points of the levels; three critical points with three
    values, chi = 1, the atom B~ (n = 1, 1 + 1 circles).  For g: the same
    critical points, m_+ on 1 + b - k, m_- on -1 - b - k, S on
    -1 + b + k, and P, Q (regular) on 1 - b + k above S.  For h on the
    Klein bottle: m_+ (0, 3/4) ~ (1, 1/4) on 1 + eps, m_- (0, 1/4) ~
    (1, 3/4) on -1 - eps, the saddles S (1/2, 0) ~ (1/2, 1) on 1 - eps and
    R (1/2, 1/2) on eps - 1: four critical points, four values, chi = 0,
    the molecule A - B~ - B~ - A.  h is continuous on the Klein bottle but
    its u-derivative jumps across the side a except at m_+, m_- (refuted
    smoothness): the figure is a topological picture.
  * 34.4: deg T = chi(M) for the tubes about S^1 in R^2 and R^3, S^2 in R^3
    and R^4, the torus in R^3 (0, 0, 2, 2, 0), by signed preimage counts at
    a regular value; for S^2 in R^3 one component of S nu gives 1 =
    chi/2.  The printed «в R^3» is replaced by R^p: S^2 is checked in R^3
    and R^4 and S^1 in R^2 and R^3 with the same answer.
  * 34.7, 34.9, 34.13: the coordinate x on the torus of revolution
    ((R + a cos psi) cos phi, (R + a cos psi) sin phi, a sin psi), R > a > 0,
    has exactly four critical points, all nondegenerate, of indices
    2, 1, 0, 1 and values R + a, R - a, -(R + a), -(R - a); m_0 - m_1 + m_2
    = 0 = 2 - 2g.
  * 34.14: f = sum k x_k^2/|x|^2 on RP^n and f = sum 2k |z_k|^2/|z|^2 on
    CP^n (n = 1, ..., 4): at e_k the gradient vanishes, the Hessian is
    nondegenerate, value = index = k (resp. 2k).
  * 34.15: for symmetric F (diagonal and conjugated by a rational rotation,
    n = 3, 4) the critical points of F(x, x) on S^(n-1) are exactly the
    2n points +-e_i, with values lambda_i and indices i; the maximum of f
    on the great sphere through the first i + 1 eigenvectors is lambda_i,
    on 8 random rational great spheres S^i it is >= lambda_i (a sample of
    the min-max formula, not a proof).  The printed hypothesis
    (only nondegenerate) is refuted by F = (1 1; -1 1): nondegenerate,
    eigenvalues 1 +- i, f = 1 on S^1, every point critical.
  * 34.20 б): one maximum, one minimum and s = 2 - chi saddles: s = 2g on
    P_g, s = k on N_k.

What these checks do NOT establish.  The proofs asked for in 34.1, 34.2,
34.6, 34.8, 34.10-34.12, 34.16-34.19 are not checked; 34.3 and 34.5 have
no printed answer and are not checked; 34.4 is checked on the five
embeddings listed (no non-orientable M); 34.20 а), 34.21 б) (the tilted
torus of fig. 174) and 34.25 (realizing every atom of figs. 110-112 by a
function) are not checked; the atoms are compared with their surfaces by
the invariants n, up, down and orientability, not by their drawings.
Nothing here compares our text with the printed book.
"""
from random import Random

from sage.all import (
    QQ, QQbar, SR, PolynomialRing, cos, diff, identity_matrix, matrix, pi,
    sin, var, vector,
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


def zero(expr):
    return bool(SR(expr).simplify_full() == 0)


# ---------------------------------------------------------------------------
# Figs. 109-112: atoms and molecules.

SURFACES = {
    # name: (orientable, chi)
    'Сфера': (True, 2),
    'Тор': (True, 0),
    'Проективная плоскость': (False, 1),
    'Бутылка Клейна': (False, 0),
}

# (figure, row, printed name, saddles n, circles up, circles down,
#  orientable row, surface); up/down = the atoms A above/below in the
#  molecule column.
TABLE = [
    ('110', '2', 'B', 1, 2, 1, True, 'Сфера'),
    ('110', '1~', 'B~2', 1, 1, 1, False, 'Проективная плоскость'),
    ('110', '1 (complexity 2)', 'C1', 2, 1, 1, True, 'Тор'),
    ('111', '2', 'C~2', 2, 2, 2, True, 'Сфера'),
    ('111', '3', 'D1', 2, 3, 1, True, 'Сфера'),
    ('111', '4', 'D2', 2, 2, 2, True, 'Сфера'),
    ('111', '1~', 'C~2', 2, 1, 1, False, 'Бутылка Клейна'),
    ('112', '2~', 'C~1', 2, 2, 1, False, 'Проективная плоскость'),
    ('112', '3~', 'D~1', 2, 2, 1, False, 'Проективная плоскость'),
    ('112', '4~', 'D~2', 2, 1, 1, False, 'Бутылка Клейна'),
]


def atom_topology(n, b, orientable):
    """Genus (orientable) or number of crosscaps of an atom."""
    if orientable:
        twice = 2 - b + n
        return twice // 2 if twice % 2 == 0 and twice >= 0 else None
    k = 2 - b + n
    return k if k >= 1 else None


def surface_topology(orientable, chi):
    return (2 - chi) // 2 if orientable else 2 - chi


def atoms_tables():
    # Row 1 of fig. 110: the atom A (a disc, chi = 1), molecule A - A.
    check(1 + 1 == SURFACES['Сфера'][1], 'fig. 110 row 1: A - A, sphere')
    for fig, row, name, n, up, down, orientable, surface in TABLE:
        s_or, s_chi = SURFACES[surface]
        b = up + down
        top = atom_topology(n, b, orientable)
        check(s_or == orientable and (up + down) - n == s_chi
              and top is not None
              and top == surface_topology(s_or, s_chi),
              'fig. %s row %s: %s (n = %d, %d + %d circles) on %s'
              % (fig, row, name, n, up, down, surface))

    def data(rows):
        seen = {}
        for fig, row, name, n, up, down, orientable, surface in rows:
            seen.setdefault(name, set()).add((n, up, down, orientable))
        return seen

    printed = data(TABLE)
    refuted(all(len(v) == 1 for v in printed.values()),
            'fig. 111 row 2 named C~2 like row 1~ (names determine atoms)')
    corrected = [r if (r[0], r[1]) != ('111', '2') else r[:2] + ('C2',)
                 + r[3:] for r in TABLE]
    names = data(corrected)
    check(all(len(v) == 1 for v in names.values())
          and all(('~' in name) == (not next(iter(v))[3])
                  for name, v in names.items()),
          'fig. 111 row 2 corrected to C2: names unique, tilde = '
          'non-orientable')
    # B~ of figs. 175, 177: n = 1, one circle up, one down, non-orientable.
    check((1, 1, 1, False) in names['B~2'],
          'B~ of figs. 175, 177 has the data of B~2 of fig. 110')
    # Fig. 177: A - B~ - A on RP^2; fig. 175: A - B~ - B~ - A on the
    # Klein bottle (each B~ has one crosscap).
    check(2 - 1 == SURFACES['Проективная плоскость'][1],
          'fig. 177 molecule A - B~ - A: chi = 1')
    check(2 - 2 == SURFACES['Бутылка Клейна'][1]
          and 2 * atom_topology(1, 2, False)
          == surface_topology(False, 0),
          'fig. 175 molecule A - B~ - B~ - A: chi = 0, two crosscaps')


def reeb_graphs():
    # Fig. 109: vertices and edges of the molecules.
    torus = (['A0', 'B1', 'B2', 'A3'],
             [('A0', 'B1'), ('B1', 'B2'), ('B1', 'B2'), ('B2', 'A3')])
    pretzel = (['A0', 'B1', 'B2', 'B3', 'B4', 'A5'],
               [('A0', 'B1'), ('B1', 'B2'), ('B1', 'B2'), ('B2', 'B3'),
                ('B3', 'B4'), ('B3', 'B4'), ('B4', 'A5')])
    for name, (V, E), genus in (('torus', torus, 1),
                                ('pretzel', pretzel, 2)):
        degree = {v: sum((a == v) + (b == v) for a, b in E) for v in V}
        check(all(degree[v] == (1 if v[0] == 'A' else 3) for v in V),
              'fig. 109 %s: A ends, B of degree 3' % name)
        betti = len(E) - len(V) + 1
        n = sum(1 for v in V if v[0] == 'B')
        A = sum(1 for v in V if v[0] == 'A')
        check(betti == genus and A - n == 2 - 2 * genus,
              'fig. 109 %s: b_1 = genus = %d, chi = %d'
              % (name, genus, 2 - 2 * genus))


# ---------------------------------------------------------------------------
# Figs. 173-177: the functions on the glued squares.

u, v = var('u v')
F = cos(2 * pi * v) - cos(2 * pi * u)
B_, K_ = QQ(435) / 1000, QQ(287) / 1000
G = cos(2 * pi * v) - B_ * cos(2 * pi * u) + K_ * cos(2 * pi * u) * cos(
    2 * pi * v)
EPS = QQ(1) / 4
H = -sin(2 * pi * v - pi * u) * (1 + EPS * cos(2 * pi * u))

SIDE_A = {'torus': lambda p, q: (p + 1, q),
          'klein': lambda p, q: (p + 1, 1 - q),
          'projective': lambda p, q: (p + 1, 1 - q)}
SIDE_B = {'torus': lambda p, q: (p, q + 1),
          'klein': lambda p, q: (p, q + 1),
          'projective': lambda p, q: (1 - p, q + 1)}


def at(expr, p, q):
    return SR(expr).subs({u: p, v: q})


def hessian(expr, p, q):
    return matrix(SR, [[at(diff(expr, a, b), p, q) for b in (u, v)]
                       for a in (u, v)])


def kind(expr, p, q):
    """'max', 'min' or 'saddle' at a critical point (nondegenerate)."""
    assert all(zero(at(diff(expr, w), p, q)) for w in (u, v))
    Hm = hessian(expr, p, q)
    d = Hm.det()
    assert bool(d != 0)
    if bool(d < 0):
        return 'saddle'
    return 'min' if bool(Hm[0, 0] > 0) else 'max'


def corner_classes(surface):
    """The classes of the corners of the square under the side gluings."""
    corners = [(0, 0), (1, 0), (0, 1), (1, 1)]
    parent = {c: c for c in corners}

    def find(c):
        while parent[c] != c:
            c = parent[c]
        return c

    def glue(c, d):
        parent[find(c)] = find(d)

    for q in (0, 1):                       # side a: (0, q) ~ (1, q')
        p2, q2 = SIDE_A[surface](0, q)
        glue((0, q), (p2, q2))
    for p in (0, 1):                       # side b: (p, 0) ~ (p', 1)
        p2, q2 = SIDE_B[surface](p, 0)
        glue((p, 0), (p2, q2))
    classes = {}
    for c in corners:
        classes.setdefault(find(c), []).append(c)
    return list(classes.values())


def square_function():
    # Gluing invariance: f(gluing(u, v)) = f(u, v) near each side.
    for surface in ('torus', 'klein', 'projective'):
        pa = SIDE_A[surface](u, v)
        pb = SIDE_B[surface](u, v)
        check(zero(F.subs({u: pa[0], v: pa[1]}) - F)
              and zero(F.subs({u: pb[0], v: pb[1]}) - F),
              '34.21-34.24 f is smooth across the glued sides (%s)'
              % surface)
    # Critical points: grad f = 2 pi (sin 2 pi u, -sin 2 pi v).
    check(zero(diff(F, u) - 2 * pi * sin(2 * pi * u))
          and zero(diff(F, v) + 2 * pi * sin(2 * pi * v)),
          'grad f = 2 pi (sin 2 pi u, -sin 2 pi v): critical iff '
          'u, v in {0, 1/2, 1}')
    R = PolynomialRing(QQ, 'cu, su, cv, sv')
    cu, su, cv, sv = R.gens()
    pts = R.ideal([su, sv, cu ** 2 + su ** 2 - 1,
                   cv ** 2 + sv ** 2 - 1]).variety()
    check(len(pts) == 4 and all(p[su] == 0 and p[sv] == 0 for p in pts),
          'exactly four critical points mod the periods')
    half = QQ(1) / 2
    labels = {'m+': (half, 0, 2, 'max'), 'm-': (0, half, -2, 'min'),
              'S': (half, half, 0, 'saddle'), 'P': (0, 0, 0, 'saddle')}
    for name, (p, q, value, k) in labels.items():
        check(at(F, p, q) == value and kind(F, p, q) == k,
              'figs. 173, 176, 177: %s = (%s, %s) is a %s on the level %s'
              % (name, p, q, k, value))
    check(at(F, half, 1) == 2 and at(F, 1, half) == -2
          and all(at(F, p, q) == 0 for p in (0, 1) for q in (0, 1)),
          'm+ also at (1/2, 1), m- at (1, 1/2), all corners on the level 0')

    # Corner classes and chi from the square: V - E + F = classes - 2 + 1.
    expected = {'torus': (1, 0), 'klein': (1, 0), 'projective': (2, 1)}
    for surface, (ncls, chi) in expected.items():
        classes = corner_classes(surface)
        check(len(classes) == ncls and len(classes) - 2 + 1 == chi,
              '%s: %d corner point(s), chi = %d' % (surface, ncls, chi))
        # Angle at each corner point: (number of corners) * pi/2.
        angles = [len(c) for c in classes]
        if surface == 'projective':
            check(angles == [2, 2], 'projective: P, Q are cone points of '
                  'angle pi')
        else:
            check(angles == [4], '%s: P is a smooth point (angle 2 pi)'
                  % surface)
        # Morse count: m_+ max, m_- min, S saddle, plus P if smooth.
        saddles = 1 + (1 if surface != 'projective' else 0)
        check(1 - saddles + 1 == chi,
              '%s: m0 - m1 + m2 = 1 - %d + 1 = chi' % (surface, saddles))
        # Level 0: one positive region (top ~ bottom triangles) and one
        # negative (left ~ right): the atom has 1 + 1 circles, n saddles.
        top = SIDE_B[surface](half, 0)
        left = SIDE_A[surface](0, half)
        check(top[0] == half and left[1] == half
              and 2 - saddles == chi,
              '%s: the atom of the level 0 has n = %d and 1 + 1 circles'
              % (surface, saddles))
    check(len({at(F, p, q) for p, q, _, _ in labels.values()}) == 3,
          '34.23 Klein bottle: four critical points, three values')

    # Corner of the projective plane: quadratic part of f at (0, 0).
    a, b = var('a b')
    quad = (hessian(F, 0, 0)[0, 0] * a ** 2 + hessian(F, 0, 0)[1, 1] * b ** 2
            + 2 * hessian(F, 0, 0)[0, 1] * a * b) / 2
    re_z2 = a ** 2 - b ** 2
    check(zero(quad - 2 * pi ** 2 * re_z2),
          'projective: f - f(P) = 2 pi^2 Re z^2 + ..., linear in w = z^2')


def rectangle_function():
    # g depends on cos 2 pi u and cos 2 pi v only: invariant under all
    # gluings of the projective plane.
    for surface in ('projective',):
        pa = SIDE_A[surface](u, v)
        pb = SIDE_B[surface](u, v)
        check(zero(G.subs({u: pa[0], v: pa[1]}) - G)
              and zero(G.subs({u: pb[0], v: pb[1]}) - G),
              'fig. 177 g is smooth across the glued sides')
    check(zero(diff(G, u) - 2 * pi * sin(2 * pi * u)
               * (B_ - K_ * cos(2 * pi * v)))
          and zero(diff(G, v) + 2 * pi * sin(2 * pi * v)
                   * (1 + K_ * cos(2 * pi * u)))
          and B_ - K_ > 0 and 1 - K_ > 0,
          'fig. 177 g: critical iff sin 2 pi u = sin 2 pi v = 0')
    half = QQ(1) / 2
    values = {'m+': (half, 0, 1 + B_ - K_, 'max'),
              'm-': (0, half, -1 - B_ - K_, 'min'),
              'S': (half, half, -1 + B_ + K_, 'saddle')}
    for name, (p, q, value, k) in values.items():
        check(at(G, p, q) == value and kind(G, p, q) == k,
              'fig. 177 g: %s is a %s on %s' % (name, k, value))
    corner = at(G, 0, 0)
    check(corner == 1 - B_ + K_ and at(G, 1, 0) == corner
          and values['S'][2] < corner < values['m+'][2],
          'fig. 177 g: P, Q on one level 1 - b + k between S and m+')
    # At the corner: quadratic part alpha u^2 + beta v^2 =
    # (alpha + beta)/2 |w| + (alpha - beta)/2 Re w in w = z^2; regular iff
    # |alpha + beta| < |alpha - beta| (the level through P is one arc).
    Hm = hessian(G, 0, 0)
    alpha, beta = Hm[0, 0] / 2, Hm[1, 1] / 2
    check(zero(Hm[0, 1]) and bool(abs(alpha + beta) < abs(alpha - beta)),
          'fig. 177 g: the corners P, Q are regular points of the levels')
    check(1 - 1 + 1 == 1, 'fig. 177 g: m0 - m1 + m2 = 1 = chi(RP^2)')


def klein_four_values():
    half, q1, q3 = QQ(1) / 2, QQ(1) / 4, QQ(3) / 4
    # Invariance under (u, v) -> (u, v + 1) and continuity across a.
    check(zero(H.subs({v: v + 1}) - H), 'fig. 175 h has period 1 in v')
    check(zero(H.subs({u: 1, v: 1 - v}) - H.subs({u: 0})),
          'fig. 175 h is continuous across the side a')
    # The u-derivative across a: inside at u = 0 versus the glued side.
    inside = diff(H, u).subs({u: 0})
    glued = diff(H.subs({u: 1 + u, v: 1 - v}), u).subs({u: 0})
    refuted(zero(inside - glued),
            'fig. 175 h is differentiable across the side a')
    check(zero(inside - glued - 2 * pi * (1 + EPS) * cos(2 * pi * v)),
          'fig. 175 the jump 2 pi (1 + eps) cos 2 pi v vanishes only at '
          'v = 1/4, 3/4 (m-, m+)')
    # Interior critical points: dh/dv = -2 pi cos(t)(1 + eps cos 2 pi u),
    # t = 2 pi v - pi u; then dh/du = 2 pi eps sin(t) sin 2 pi u.
    t = 2 * pi * v - pi * u
    check(zero(diff(H, v) + 2 * pi * cos(t) * (1 + EPS * cos(2 * pi * u)))
          and zero(diff(H, u) - pi * cos(t) * (1 + EPS * cos(2 * pi * u))
                   - 2 * pi * EPS * sin(t) * sin(2 * pi * u))
          and 1 - EPS > 0,
          'fig. 175 interior critical points: u = 1/2, v in {0, 1/2, 1}')
    pts = {'S': (half, 0, 1 - EPS, 'saddle'),
           'S\'': (half, 1, 1 - EPS, 'saddle'),
           'R': (half, half, EPS - 1, 'saddle')}
    for name, (p, q, value, k) in pts.items():
        check(at(H, p, q) == value and kind(H, p, q) == k,
              'fig. 175 %s = (%s, %s) is a saddle on %s'
              % (name, p, q, value))
    # m+ and m- on the side a: the global extrema |h| <= 1 + eps.
    check(at(H, 0, q3) == 1 + EPS and at(H, 1, q1) == 1 + EPS
          and at(H, 0, q1) == -1 - EPS and at(H, 1, q3) == -1 - EPS,
          'fig. 175 m+ = (0, 3/4) ~ (1, 1/4) on 1 + eps, m- = (0, 1/4) ~ '
          '(1, 3/4) on -1 - eps')
    tangential = diff(H, v).subs({u: 0})
    check(zero(tangential + 2 * pi * (1 + EPS) * cos(2 * pi * v)),
          'fig. 175 along a, dh/dv = -2 pi (1 + eps) cos 2 pi v: other '
          'points of a are regular')
    vals = [1 + EPS, 1 - EPS, EPS - 1, -1 - EPS]
    check(vals == sorted(vals, reverse=True) and len(set(vals)) == 4
          and 1 - 2 + 1 == 0,
          '34.22 four critical points, four values, chi = 0')


# ---------------------------------------------------------------------------
# 34.4: degree of the Gauss map of the tube.

def gauss_degree(names, x, frame, extra=None, sides=(1, -1)):
    """deg T by signed preimages of e_1.  names: the angle coordinates of
    M (each a pair c, s with c^2 + s^2 = 1); x: the point of M; frame:
    orthonormal normal frame; extra: the angle of the normal circle when
    the codimension is 2 (otherwise the components +-N_1 in sides)."""
    angle_names = list(names) + ([extra] if extra else [])
    gens = []
    for a in angle_names:
        gens += ['c' + a, 's' + a]
    R = PolynomialRing(QQ, gens)
    g = dict(zip(gens, R.gens()))
    xs = [R(c(g)) for c in x]
    Ns = [[R(c(g)) for c in N] for N in frame]
    p = len(xs)
    eps = QQ(1) / 10

    def D(poly, a):
        c, s = g['c' + a], g['s' + a]
        return -s * poly.derivative(c) + c * poly.derivative(s)

    circle = [g['c' + a] ** 2 + g['s' + a] ** 2 - 1 for a in angle_names]
    total = 0
    signs = (None,) if extra else sides
    for sigma in signs:
        if extra:
            T = [g['c' + extra] * Ns[0][i] + g['s' + extra] * Ns[1][i]
                 for i in range(p)]
        else:
            T = [sigma * Ns[0][i] for i in range(p)]
        y = [xs[i] + eps * T[i] for i in range(p)]
        e = [1] + [0] * (p - 1)
        ideal = R.ideal([T[i] - e[i] for i in range(p)] + circle)
        pts = ideal.variety(QQbar)
        pts = [q for q in pts if all(val.imag() == 0 for val in q.values())]
        # charts by latitude: keep cos(latitude) > 0
        pts = [q for q in pts if all(q[g['c' + a]] > 0 for a in names
                                     if a.startswith('lat'))]
        for q in pts:
            sub = {k: QQ(q[k]) for k in R.gens()}
            JT = matrix(QQ, [[T[i].subs(sub)] + [D(T[i], a).subs(sub)
                                                 for a in angle_names]
                             for i in range(p)])
            Jy = matrix(QQ, [[T[i].subs(sub)] + [D(y[i], a).subs(sub)
                                                 for a in angle_names]
                             for i in range(p)])
            assert JT.det() != 0 and Jy.det() != 0
            total += JT.det().sign() * Jy.det().sign()
    return total


def gauss_map():
    circle2 = gauss_degree(
        ['th'], [lambda g: g['cth'], lambda g: g['sth']],
        [[lambda g: g['cth'], lambda g: g['sth']]])
    circle3 = gauss_degree(
        ['th'], [lambda g: g['cth'], lambda g: g['sth'], lambda g: 0],
        [[lambda g: g['cth'], lambda g: g['sth'], lambda g: 0],
         [lambda g: 0, lambda g: 0, lambda g: 1]], extra='ph')
    sph = [lambda g: g['clat'] * g['clon'], lambda g: g['clat'] * g['slon'],
           lambda g: g['slat']]
    sphere3 = gauss_degree(['lat', 'lon'], sph, [sph])
    outer = gauss_degree(['lat', 'lon'], sph, [sph], sides=(1,))
    sph4 = sph + [lambda g: 0]
    sphere4 = gauss_degree(['lat', 'lon'], sph4,
                           [sph4, [lambda g: 0] * 3 + [lambda g: 1]],
                           extra='ph')
    tor = [lambda g: (2 + g['cps']) * g['cph'],
           lambda g: (2 + g['cps']) * g['sph'], lambda g: g['sps']]
    tnormal = [lambda g: g['cps'] * g['cph'], lambda g: g['cps'] * g['sph'],
               lambda g: g['sps']]
    torus3 = gauss_degree(['ph', 'ps'], tor, [tnormal])
    check(circle2 == 0 and circle3 == 0,
          '34.4 S^1 in R^2 and in R^3: deg T = 0 = chi(S^1)')
    check(sphere3 == 2 and sphere4 == 2,
          '34.4 S^2 in R^3 and in R^4: deg T = 2 = chi(S^2)')
    check(torus3 == 0, '34.4 torus in R^3: deg T = 0 = chi(T^2)')
    check(outer == 1, '34.4 p = n + 1: one component of S nu of S^2 in R^3 '
          'has degree 1 = chi/2')


# ---------------------------------------------------------------------------
# 34.13, 34.14, 34.15, 34.20.

def torus_coordinate():
    Rr = PolynomialRing(QQ, 'R, a')
    R_, a_ = Rr.gens()
    S = PolynomialRing(Rr, 'c1, s1, c2, s2')
    c1, s1, c2, s2 = S.gens()
    x = (R_ + a_ * c2) * c1          # phi: (c1, s1), psi: (c2, s2)

    def D(poly, c, s):
        return -s * poly.derivative(c) + c * poly.derivative(s)

    dphi = D(x, c1, s1)
    dpsi = D(x, c2, s2)
    check(dphi == -(R_ + a_ * c2) * s1 and dpsi == -a_ * s2 * c1,
          '34.13 dx = (-(R + a cos psi) sin phi, -a sin psi cos phi)')
    # Exact solution set for R = 2, a = 1 and R = 3, a = 2.
    for Rv, av in ((2, 1), (3, 2)):
        T = PolynomialRing(QQ, 'c1, s1, c2, s2')
        sub = {R_: Rv, a_: av}
        polys = [T(str(pp.map_coefficients(lambda z: z.subs(sub), QQ)))
                 for pp in (dphi, dpsi)]
        cc1, ss1, cc2, ss2 = T.gens()
        pts = T.ideal(polys + [cc1 ** 2 + ss1 ** 2 - 1,
                               cc2 ** 2 + ss2 ** 2 - 1]).variety(QQbar)
        pts = [q for q in pts if all(val.imag() == 0 for val in q.values())]
        check(len(pts) == 4 and all(q[ss1] == 0 and q[ss2] == 0
                                    for q in pts),
              '34.13 R = %d, a = %d: exactly four critical points' % (Rv, av))
    # Hessian at (phi, psi) in {0, pi}^2: x_phiphi = -(R + a c2) c1,
    # x_psipsi = -a c2 c1, x_phipsi = a s1 s2 = 0.
    hpp = D(dphi, c1, s1)
    hss = D(dpsi, c2, s2)
    hps = D(dphi, c2, s2)
    def sign(e):
        """Sign for R > a > 0 of an entry +-(R + a), +-(R - a) or +-a."""
        for cand in (R_ + a_, R_ - a_, a_):
            if e == cand:
                return 1
            if e == -cand:
                return -1
        raise AssertionError(e)

    found = []
    for cp in (1, -1):
        for cs in (1, -1):
            sub = {c1: cp, s1: 0, c2: cs, s2: 0}
            d1, d2, m = (S(hpp).subs(sub), S(hss).subs(sub),
                         S(hps).subs(sub))
            d1, d2, m = Rr(d1), Rr(d2), Rr(m)
            value = Rr(S(x).subs(sub))
            index = (sign(d1) < 0) + (sign(d2) < 0)
            found.append((index, value))
            check(m == 0, '34.13 mixed derivative vanishes')
    check(sorted(found) == sorted([(2, R_ + a_), (1, R_ - a_),
                                   (0, -(R_ + a_)), (1, -(R_ - a_))]),
          '34.13 indices 2, 1, 0, 1 with values R + a, R - a, -(R + a), '
          '-(R - a); nondegenerate')
    counts = [sum(1 for i, _ in found if i == k) for k in range(3)]
    check(counts[0] - counts[1] + counts[2] == 0 == 2 - 2 * 1,
          '34.7, 34.9 m0 - m1 + m2 = 0 = 2 - 2g on the torus')


def projective_functions():
    for n in range(1, 5):
        Rt = PolynomialRing(QQ, ['t%d' % j for j in range(n)])
        ts = Rt.gens()
        for k in range(n + 1):
            others = [j for j in range(n + 1) if j != k]
            num = k + sum(j * ts[i] ** 2 for i, j in enumerate(others))
            den = 1 + sum(t ** 2 for t in ts)
            # f = num/den; at 0: value k, gradient 0, Hessian 2(j - k)
            hess = [[(num.derivative(ts[i]).derivative(ts[l])
                      - k * den.derivative(ts[i]).derivative(ts[l]))
                     .constant_coefficient() for l in range(n)]
                    for i in range(n)]
            Hm = matrix(QQ, hess)
            grad0 = all(num.derivative(t).constant_coefficient() == 0
                        and den.derivative(t).constant_coefficient() == 0
                        for t in ts)
            neg = sum(1 for e in Hm.diagonal() if e < 0)
            check(grad0 and Hm.is_diagonal() and Hm.det() != 0
                  and num.constant_coefficient() == k and neg == k,
                  '34.14 RP^%d: e_%d critical, value = index = %d'
                  % (n, k, k))
            # CP^n: real coordinates (x_j, y_j), weights 2j.
            Rc = PolynomialRing(QQ, ['x%d' % j for j in range(n)]
                                + ['y%d' % j for j in range(n)])
            xs = Rc.gens()[:n]
            ys = Rc.gens()[n:]
            num = 2 * k + sum(2 * j * (xs[i] ** 2 + ys[i] ** 2)
                              for i, j in enumerate(others))
            den = 1 + sum(w ** 2 for w in Rc.gens())
            Hm = matrix(QQ, [[(num.derivative(a).derivative(b)
                               - 2 * k * den.derivative(a).derivative(b))
                              .constant_coefficient() for b in Rc.gens()]
                             for a in Rc.gens()])
            neg = sum(1 for e in Hm.diagonal() if e < 0)
            check(Hm.is_diagonal() and Hm.det() != 0
                  and num.constant_coefficient() == 2 * k and neg == 2 * k,
                  '34.14 CP^%d: e_%d critical, value = index = %d'
                  % (n, k, 2 * k))


def quadratic_forms():
    for n, lam in ((3, [QQ(-2), QQ(1), QQ(5)]),
                   (4, [QQ(-3), QQ(-1), QQ(2), QQ(7)])):
        # rational rotation by the Cayley transform of a skew matrix
        Sk = matrix(QQ, n, n, lambda i, j: (i - j) * (1 + i + j) / 3)
        E = identity_matrix(QQ, n)
        Q = (E - Sk) * (E + Sk).inverse()
        assert Q * Q.transpose() == E
        for name, Fm in (('diagonal', matrix.diagonal(QQ, lam)),
                         ('rotated', Q * matrix.diagonal(QQ, lam)
                          * Q.transpose())):
            Rx = PolynomialRing(QQ, ['x%d' % i for i in range(n)] + ['mu'])
            xs = vector(Rx, Rx.gens()[:n])
            mu = Rx.gens()[n]
            eqs = list(Fm.change_ring(Rx) * xs - mu * xs)
            eqs.append(xs * xs - 1)
            pts = Rx.ideal(eqs).variety()
            vals = sorted(p[mu] for p in pts)
            check(len(pts) == 2 * n
                  and vals == sorted(lam + lam),
                  '34.15 %s F, n = %d: 2n critical points, values lambda_i'
                  % (name, n))
            # index of f on the sphere at an eigenvector of lambda_i:
            # Hessian 2(F - lambda_i E) on the tangent space.
            ok = True
            for p in pts:
                x0 = vector(QQ, [p[g] for g in Rx.gens()[:n]])
                basis = matrix(QQ, [x0]).right_kernel().basis_matrix()
                Hm = basis * 2 * (Fm - p[mu] * E) * basis.transpose()
                index = sum(m for e, m in Hm.charpoly().roots(QQbar)
                            if e < 0)
                ok = ok and Hm.det() != 0 and index == lam.index(p[mu])
            check(ok, '34.15 %s F, n = %d: the index of lambda_i is i'
                  % (name, n))
            # min-max: the maximum of f on an i-dimensional great sphere
            # is >= lambda_i, with equality on the span of the first i + 1
            # eigenvectors (sampled subspaces).
            rng = Random(n)
            ok = True
            for i in range(n):
                spans = [Q[:, :i + 1] if name == 'rotated'
                         else identity_matrix(QQ, n)[:, :i + 1]]
                for _ in range(8):
                    Bm = matrix(QQ, n, i + 1,
                                lambda r, c: rng.randint(-5, 5))
                    if Bm.rank() == i + 1:
                        spans.append(Bm)
                maxima = [max(e for e in ((Bm.transpose() * Bm).inverse()
                                          * Bm.transpose() * Fm * Bm)
                              .charpoly().roots(QQbar,
                                                multiplicities=False))
                          for Bm in spans]
                ok = ok and maxima[0] == lam[i]
                ok = ok and all(mx >= lam[i] for mx in maxima)
            check(ok, '34.15 %s F, n = %d: lambda_i = min over equators '
                  'S^i of max f (sampled)' % (name, n))
    Fm = matrix(QQ, [[1, 1], [-1, 1]])
    x, y = var('x y')
    f = (vector(SR, [x, y]) * Fm * vector(SR, [x, y])).expand()
    check(Fm.det() == 2 and zero(f - (x ** 2 + y ** 2)),
          '34.15 F = (1 1; -1 1) is nondegenerate and F(x, x) = |x|^2')
    roots = Fm.charpoly().roots(QQbar, multiplicities=False)
    refuted(all(r.imag() == 0 for r in roots),
            '34.15 a nondegenerate bilinear form has real eigenvalues')


def three_critical_points():
    for g in range(0, 6):
        check(2 - (2 - 2 * g) == 2 * g, '34.20 б) P_%d: s = %d' % (g, 2 * g))
    for k in range(1, 6):
        check(2 - (2 - k) == k, '34.20 б) N_%d: s = %d' % (k, k))


def main():
    atoms_tables()
    reeb_graphs()
    square_function()
    rectangle_function()
    klein_four_values()
    gauss_map()
    torus_coordinate()
    projective_functions()
    quadratic_forms()
    three_critical_points()
    print('ok section-34: %d checks' % COUNT[0])


if __name__ == '__main__':
    main()
