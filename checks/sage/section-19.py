"""Section 19 (Riemannian metric, further problems): problems on printed
pages 141-150, answers on printed pages 335-342.

Run: sage -python checks/sage/section-19.py

Every expected value below is a literal read off the printed page.  Where the
printed reading is wrong it stays here as a `refuted` check next to the
corrected value.

Checked (problem or answer number in brackets):

* [19.1] the chain sh x = sh(c/2) sin(beta), sh b = sh c sin(beta) gives
  sh x / sh(b/2) = ch(b/2)/ch(c/2) (the printed inverted ratio is refuted).
* [19.2] midpoints of DA, DB, DC on the sphere and on the hyperboloid model
  are collinear only when D lies on the line ABC: an exact determinant
  identity and the independence of chords of a conic.
* [19.4, 19.5, 19.7] areas in the upper half-plane ds^2 = (dx^2 + dy^2)/y^2:
  the area above an arc of the circle (x - c)^2 + y^2 = R^2 between two
  vertical lines is arcsin((x2 - c)/R) - arcsin((x1 - c)/R).  Angles are
  compared exactly: equal values of exp(i * angle) in QQbar plus a rigorous
  interval bound that excludes a shift by 2 pi.  Printed values 19.4 a), b),
  d) (= г)), e) (= е)) and 19.5 hold; the printed 19.4 в), д), ж) and 19.7
  are refuted, the computed values are checked.
* [19.13] the bisector, median and inradius identities, from the hyperboloid
  model, the law of cosines and the right-triangle relation
  tg A = th(opposite leg)/sh(adjacent leg); hyperbolic functions are
  rational functions of exponentials.
* [19.14] the map (x, y) -> (x, y)/(1 + sqrt(1 - x^2 - y^2)) pulls the
  Poincare metric 4|dz|^2/(1 - |z|^2)^2 back to the printed metric of item
  б); its inverse; the printed Christoffel symbols of item в); chords are
  geodesics (item д)).
* [19.15] rotations preserve the metric of the problem.
* [19.16] the printed angle formula (via the Lagrange identity on the
  ideal of the intersection point); the printed first root (c2
  for c1) is refuted on an explicit pair of circles.
* [19.17] first fundamental forms а)-ж) and the types of the seven quadrics;
  the printed readings of б) (no factor 1/(u + v)^4 at du dv) and г) (no
  factor v at du dv) are refuted.
* [19.18, 19.19] the two surfaces are hyperboloids of revolution (one- and
  two-sheeted), with their first forms.
* [19.21] semigeodesic forms of the sphere, torus, catenoid and Beltrami
  pseudosphere: unit-speed meridians with the printed G(u).
* [19.22] the pseudosphere metric becomes a^2/v^2 (du^2 + dv^2).
* [19.26] the equation for rho(r) and the isothermal catenoid formulas.
* [19.27] the four matrices: б), в), г) are E + grad f grad f^T (metrics of
  graphs); the printed а) (1 + 2x^2, 4xy, 1 + 2y^2) is not positive
  definite and is refuted; the corrected 1 + 4x^2, 4xy, 1 + 4y^2 is the
  metric of the graph of x^2 + y^2; the coordinates
  u = integral of sqrt(1 + f'(r)^2) dr, v = phi.
* [19.28] the factorization of ds^2, the system (*), the inverse system,
  the Beltrami-Laplace equation, the Cauchy-Riemann case, and
  |sigma|^2 = 1/lambda (the printed sigma^2 = 1/lambda is refuted).
* [19.30] the Mercator map and the metric (dx^2 + dy^2)/ch^2 y.
* [19.31-19.33] the velocity-space metric: under v = c th(chi) it is
  c^2 (dchi^2 + sh^2 chi dphi^2), so 19.32 holds for c = 1; in polar
  coordinates of the unit disc, rho = th(chi/2), it is
  4(drho^2 + rho^2 dphi^2)/(1 - rho^2)^2; the printed answer 19.33 without
  the factor 4 has curvature -4 and is refuted.
* [19.39] realization of a/r^2 (dx^2 + dy^2) on a cylinder of radius sqrt a.
* [19.48 в)] flatness of dr^2/(1 - r)^p + r^2 dphi^2/(1 - r)^q happens
  exactly for (p, q) = (4, 2) and for the Euclidean case (0, 0) (the
  printed "only for p = 4, q = 2" is refuted); for (4, 2) rho = r/(1 - r)
  gives the isometry onto the plane.
* [19.49] the metric of the general helicoid; the substitution of item в)
  with H(r) = -integral h f'(u) du/(h^2 + u^2) and the printed r(u) (the
  printed H without the minus sign and the printed dr^2 coefficient
  1 + f'^2 u'^2 are refuted); the bending of item г) with
  F = integral R du/(g(g^2 - h^2)) and the printed G (the printed F with an
  extra factor h is refuted); the screw motion of item д).
* [19.50] the geodesic curvature G_u/(2G) of the lines u = const.
* [19.51] the bending of the ellipsoid preserves the metric when
  z = integral sqrt(g'^2 + t^2) du and psi'^2 is chosen as below; the
  printed sqrt(g'^2 + t) is refuted.

Not established here: the synthetic proofs (19.1 monotonicity, 19.12,
19.29, 19.34-19.38, 19.40-19.47), problems without printed answers
(19.3, 19.6, 19.8-19.11, 19.14 г), 19.20, 19.23-19.25, 19.48 а), б)), the
parallel transport of 19.14 г), and the range of t in 19.51.  Generic
functions are handled by Sage symbolic differentiation; equalities of
symbolic expressions are decided by exact simplification.
"""
from sage.all import (
    AA, I, QQ, QQbar, RIF, SR, PolynomialRing, diff, exp, function, log,
    matrix, sqrt, var, vector,
)
from sage.all import arcsin as Arcsin, arcsinh as Arsh
from sage.all import cos as Cos, cosh as Cosh, cot as Cot
from sage.all import sin as Sin, sinh as Sinh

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
    """An exact symbolic expression simplifies to zero."""
    e = SR(expr).simplify_full()
    return bool(e == 0) or bool(e.simplify_trig().simplify_full() == 0)


def ring(names, rels=None):
    """Polynomial ring QQ[names], the ideal of rels(gens) and the fraction
    field with its generators by name."""
    R = PolynomialRing(QQ, names)
    g = dict(zip(R.variable_names(), R.gens()))
    J = R.ideal(rels(g) if rels else [R(0)])
    F = R.fraction_field()
    G = dict(zip(R.variable_names(), F.gens()))
    return J, F, G


def vanishes(J, f):
    """The numerator of f lies in the ideal J."""
    F = J.ring().fraction_field()
    return J.reduce(F(f).numerator()) == 0


def cross(a, b):
    return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2],
            a[0] * b[1] - a[1] * b[0])


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def make_D(F, rules):
    """The derivation of F with D(g) = rules[name of g] (0 if absent)."""
    gens = F.gens()

    def D(f):
        f = F(f)
        res = F(0)
        for g in gens:
            r = rules.get(str(g), 0)
            if r != 0:
                res += f.derivative(g) * r
        return res
    return D


# ---------------------------------------------------------------- angles

class Angle:
    """sum of n_k arcsin(q_k) plus (r) pi, q_k real algebraic, r rational."""

    def __init__(self, terms=(), pi_part=0):
        self.terms = [(n, AA(q)) for n, q in terms]
        self.pi_part = QQ(pi_part)

    def __sub__(self, other):
        return Angle(self.terms + [(-n, q) for n, q in other.terms],
                     self.pi_part - other.pi_part)

    def expi(self):
        z = QQbar(1)
        for n, q in self.terms:
            z *= (AA(1 - q ** 2).sqrt() + QQbar(I) * q) ** n
        num, den = self.pi_part.numerator(), self.pi_part.denominator()
        return z * QQbar.zeta(2 * den) ** num

    def interval(self):
        v = RIF(self.pi_part) * RIF.pi()
        for n, q in self.terms:
            v += n * RIF(q).arcsin()
        return v


def same_angle(a, b):
    """a = b exactly: exp(i a) = exp(i b) and |a - b| < 2 pi rigorously."""
    d = a - b
    return d.expi() == 1 and abs(d.interval()) < 2 * RIF.pi()


def strip_area(x1, x2, c, R2):
    """Area for (dx^2 + dy^2)/y^2 of {x1 < x < x2, y above the arc of
    (x - c)^2 + y^2 = R2}: integral of dx/sqrt(R2 - (x - c)^2)."""
    R = AA(R2).sqrt()
    return Angle([(1, (x2 - c) / R), (-1, (x1 - c) / R)])


def area_formula():
    x, y, y0, c, R = var('x y y0 c R')
    # antiderivative -1/y of 1/y^2 tends to 0 at infinity
    check(zero(1 / y0 + (-1 / y).subs(y=y0))
          and zero(diff(-1 / y, y) - 1 / y ** 2),
          'the inner integral of dy/y^2 from y0 to infinity is 1/y0')
    # both sides positive for |x - c| < R, R > 0: compare squares
    check(zero(diff(Arcsin((x - c) / R), x) ** 2
               - 1 / (R ** 2 - (x - c) ** 2)),
          'd/dx arcsin((x - c)/R) = 1/sqrt(R^2 - (x - c)^2)')


def half_plane_areas():
    area_formula()
    # 19.4, a = 1 (the areas do not depend on the scale a)
    pi = lambda r: Angle(pi_part=r)
    check(same_angle(strip_area(-1, 1, 0, 1), pi(1)), '19.4 а) area pi')
    check(same_angle(strip_area(1, 2, 1, 1), pi(QQ(1) / 2)),
          '19.4 б) area pi/2')
    A_v = strip_area(0, QQ(1) / 2, 0, 4)
    refuted(same_angle(A_v, pi(QQ(1) / 2)), '19.4 в) printed area pi/2')
    check(same_angle(A_v, Angle([(1, QQ(1) / 4)])),
          '19.4 в) area arcsin(1/4)')
    check(same_angle(strip_area(0, QQ(1) / 2, 0, 1), pi(QQ(1) / 6)),
          '19.4 г) area pi/6')
    A_d = strip_area(-1, 1, 0, 4)
    refuted(same_angle(A_d, pi(QQ(1) / 2)), '19.4 д) printed area pi/2')
    check(same_angle(A_d, pi(QQ(1) / 3)), '19.4 д) area pi/3')
    check(same_angle(strip_area(-1, 1, 0, 2), pi(QQ(1) / 2)),
          '19.4 е) area pi/2')
    # ж): x = a, x = b, (x - a)^2 + y^2 = 2 b^2 with 0 < b, a < b
    for a, b in [(0, 1), (1, 2), (-1, 3), (QQ(1) / 2, 5)]:
        A_z = strip_area(a, b, a, 2 * b ** 2)
        check(same_angle(A_z, Angle([(1, (b - a) / (AA(2).sqrt() * b))])),
              '19.4 ж) area arcsin((b - a)/(b sqrt 2)), a=%s b=%s' % (a, b))
        if a == 0:
            check(same_angle(A_z, pi(QQ(1) / 4)),
                  '19.4 ж) pi/4 only for a = 0')
        else:
            refuted(same_angle(A_z, pi(QQ(1) / 4)),
                    '19.4 ж) printed area pi/4, a=%s b=%s' % (a, b))
    # 19.5: vertices (-2, 2), (0, 2), (2, 2): sides on circles
    # (x + 1)^2 + y^2 = 5, (x - 1)^2 + y^2 = 5 and x^2 + y^2 = 8
    for c, R2, P in [(-1, 5, (-2, 2)), (-1, 5, (0, 2)), (1, 5, (0, 2)),
                     (1, 5, (2, 2)), (0, 8, (-2, 2)), (0, 8, (2, 2))]:
        assert (P[0] - c) ** 2 + P[1] ** 2 == R2
    A5 = Angle(strip_area(-2, 0, -1, 5).terms + strip_area(0, 2, 1, 5).terms
               + [(-n, q) for n, q in strip_area(-2, 2, 0, 8).terms])
    check(same_angle(A5, Angle([(4, 1 / AA(5).sqrt())], QQ(-1) / 2)),
          '19.5 area 4 arcsin(1/sqrt 5) - pi/2')
    # 19.7, a = 1: vertices (0, sqrt 12), (0, 2), (1, 1), (1, sqrt 3);
    # sides x = 0, x = 1 and the circles (x + 1)^2 + y^2 = 5 (lower),
    # (x + 4)^2 + y^2 = 28 (upper)
    s3 = AA(3).sqrt()
    for c, R2, P in [(-1, 5, (0, 2)), (-1, 5, (1, 1)), (-4, 28, (0, 2 * s3)),
                     (-4, 28, (1, s3))]:
        assert (P[0] - c) ** 2 + P[1] ** 2 == R2
    lower = strip_area(0, 1, -1, 5)
    upper = strip_area(0, 1, -4, 28)
    A7 = lower - upper
    refuted(same_angle(A7, Angle(pi_part=QQ(1) / 2)), '19.7 printed area pi/2')
    check(same_angle(A7, Angle([(1, QQ(3) / 5), (-1, 3 * s3 / 14)])),
          '19.7 area arcsin(3/5) - arcsin(3 sqrt3/14)')
    check(same_angle(A7, Angle([(1, (39 - 12 * s3) / 70)])),
          '19.7 area arcsin((39 - 12 sqrt 3)/70)')


# ---------------------------------------------------------------- 19.1-19.2

def right_triangle_ratio():
    # exponentials: Y = e^(b/2), Z = e^(c/2)
    _, F, g = ring('Y,Z')
    Y, Z = g['Y'], g['Z']
    sh = lambda t: (t - 1 / t) / 2
    ch = lambda t: (t + 1 / t) / 2
    sin_beta = sh(Y ** 2) / sh(Z ** 2)       # sh b = sh c sin(beta)
    sh_x = sh(Z) * sin_beta                  # sh x = sh(c/2) sin(beta)
    check(sh_x / sh(Y) == ch(Y) / ch(Z),
          '19.1 sh x/sh(b/2) = ch(b/2)/ch(c/2)')
    refuted(sh_x / sh(Y) == ch(Z) / ch(Y),
            '19.1 printed reading ch(c/2)/ch(b/2)')


def midpoints():
    R = PolynomialRing(QQ, ['%s%d' % (n, k) for n in 'ABCD' for k in range(3)])
    v = {n: vector(R, R.gens()[3 * k:3 * k + 3]) for k, n in enumerate('ABCD')}
    A, B, C, D = v['A'], v['B'], v['C'], v['D']
    det = lambda p, q, r: matrix([p, q, r]).det()
    check(det(D + A, D + B, D + C) == det(A, B, C) + det(D, B - A, C - A),
          '19.2 det(D + A, D + B, D + C) = det(A, B, C) + det(D, B - A, C - A),'
          ' and det(A, B, C) = 0 for A, B, C on one line')
    # three distinct points of a conic in the plane of the line: the chords
    # B - A, C - A are independent (circle and hyperbola branch)
    _, F, g = ring('s,t,w')
    s, t, w = g['s'], g['t'], g['w']
    circ = lambda p: ((1 - p ** 2) / (1 + p ** 2), 2 * p / (1 + p ** 2))
    hyp = lambda p: ((p + 1 / p) / 2, (p - 1 / p) / 2)
    # (hyperbola branch: parameter e^t > 0, so the monomial factor is not 0)
    for conic, name in [(circ, 'sphere'), (hyp, 'hyperboloid')]:
        P, Q, S = conic(s), conic(t), conic(w)
        d = (Q[0] - P[0]) * (S[1] - P[1]) - (Q[1] - P[1]) * (S[0] - P[0])
        quo = d / ((s - t) * (t - w) * (w - s))
        num, den = quo.numerator(), quo.denominator()
        check(num.is_monomial() or num.is_constant(),
              '19.2 det(B - A, C - A) for a %s section is (s - t)(t - w)'
              '(w - s) times %s' % (name, quo))


# ---------------------------------------------------------------- 19.13

def triangle_identities():
    _, F, g = ring('X,Y,Z')     # X = e^(a/2), Y = e^(b/2), Z = e^(c/2)
    X, Y, Z = g['X'], g['Y'], g['Z']
    sh = lambda t: (t - 1 / t) / 2
    ch = lambda t: (t + 1 / t) / 2
    cha, chb, chc = ch(X ** 2), ch(Y ** 2), ch(Z ** 2)
    shb, shc = sh(Y ** 2), sh(Z ** 2)
    # law of cosines: cos(alpha) = (ch b ch c - ch a)/(sh b sh c)
    cos_al = (chb * chc - cha) / (shb * shc)
    cos_half_sq = (1 + cos_al) / 2
    # а) the A-coefficient of ch(l) A + sh(l) w, w the unit bisector
    #    (u_B + u_C)/(2 cos(alpha/2)), vanishes: th l = 2 cos(a/2)/(cth b +
    #    cth c); compare squares (both sides positive)
    th_l_sq = 4 * cos_half_sq / (chc / shc + chb / shb) ** 2
    printed = (2 * shb * shc) ** 2 * cos_half_sq / sh(Y ** 2 * Z ** 2) ** 2
    check(th_l_sq == printed,
          '19.13 а) th l_a = 2 sh b sh c cos(alpha/2)/sh(b + c)')
    # б) the midpoint M = (B + C)/(2 ch(a/2)); ch m = -<A, M>
    ch_m = (chc + chb) / (2 * ch(X))
    check(ch_m == ch(Y * Z) * ch(Y / Z) / ch(X),
          '19.13 б) ch m_a = ch((b + c)/2) ch((b - c)/2)/ch(a/2)')
    # в) half-angle: tg^2(alpha/2) = sh(p - b) sh(p - c)/(sh p sh(p - a)),
    #    tangent length p - a and th r = sh(p - a) tg(alpha/2)
    tg_half_sq = (1 - cos_al) / (1 + cos_al)
    E = {'p': X * Y * Z, 'pa': Y * Z / X, 'pb': X * Z / Y, 'pc': X * Y / Z}
    check(tg_half_sq == sh(E['pb']) * sh(E['pc']) / (sh(E['p']) * sh(E['pa'])),
          '19.13 в) half-angle formula from the law of cosines')
    th_r_sq = sh(E['pa']) ** 2 * tg_half_sq
    check(th_r_sq == sh(E['pa']) * sh(E['pb']) * sh(E['pc']) / sh(E['p']),
          '19.13 в) th^2 r = sh(p - a) sh(p - b) sh(p - c)/sh p')
    # the hyperboloid-model derivation of а) and б) with a Gram matrix
    R = PolynomialRing(QQ, 'A1,B1,C1')
    A1, B1, C1 = R.gens()[:3]   # ch a, ch b, ch c
    Gm = matrix(R, [[-1, -C1, -B1], [-C1, -1, -A1], [-B1, -A1, -1]])
    ip = lambda p, q: (vector(p) * Gm * vector(q))
    eA, eB, eC = (1, 0, 0), (0, 1, 0), (0, 0, 1)
    M2 = [x + y for x, y in zip(eB, eC)]   # (B + C), |B + C|^2 = -2 - 2 ch a
    check(ip(M2, M2) == -2 - 2 * A1 and -ip(eA, M2) == B1 + C1,
          '19.13 б) <B + C, B + C> = -4 ch^2(a/2), -<A, B + C> = ch b + ch c')


# ---------------------------------------------------------------- 19.14-19.16

def klein_model():
    J, F, g = ring('x,y,W', lambda g: [g['W'] ** 2 - 1 + g['x'] ** 2
                                              + g['y'] ** 2])
    x, y, W = g['x'], g['y'], g['W']
    D = {'x': make_D(F, {'x': 1, 'W': -x / W}),
         'y': make_D(F, {'y': 1, 'W': -y / W})}
    P = [x / (1 + W), y / (1 + W)]
    Jac = [[D[v](p) for v in 'xy'] for p in P]
    lam = 4 / (1 - P[0] ** 2 - P[1] ** 2) ** 2
    g_pull = [[lam * sum(Jac[k][i] * Jac[k][j] for k in range(2))
               for j in range(2)] for i in range(2)]
    r2 = x ** 2 + y ** 2
    printed = [[(1 - y ** 2) / (1 - r2) ** 2, x * y / (1 - r2) ** 2],
               [x * y / (1 - r2) ** 2, (1 - x ** 2) / (1 - r2) ** 2]]
    check(all(vanishes(J, g_pull[i][j] - printed[i][j])
              for i in range(2) for j in range(2)),
          '19.14 б) pull-back of the Poincare metric is the printed metric')
    # а) inverse map z -> 2z/(1 + |z|^2)
    P2 = P[0] ** 2 + P[1] ** 2
    check(all(vanishes(J, 2 * p / (1 + P2) - q) for p, q in zip(P, [x, y])),
          '19.14 а) the map is inverted by z -> 2z/(1 + |z|^2)')
    check(vanishes(J, P2 - (1 - W) / (1 + W)),
          '19.14 а) |image|^2 = (1 - W)/(1 + W) < 1')
    # в) Christoffel symbols of the printed metric
    _, F2, h = ring('x,y,v1,v2')
    x, y = h['x'], h['y']
    r2 = x ** 2 + y ** 2
    G = matrix(F2, [[1 - y ** 2, x * y], [x * y, 1 - x ** 2]]) / (1 - r2) ** 2
    Gi = G.inverse()
    X = [x, y]
    dG = [G.apply_map(lambda e: e.derivative(X[k])) for k in range(2)]
    Gam = [[[sum(Gi[k, l] * (dG[i][l, j] + dG[j][l, i] - dG[l][i, j])
                 for l in range(2)) / 2 for j in range(2)] for i in range(2)]
           for k in range(2)]
    q = 1 - r2
    check(Gam[0][0][0] == 2 * x / q and Gam[1][0][1] == x / q
          and Gam[1][1][0] == x / q,
          '19.14 в) Gamma^1_11 = 2 Gamma^2_12 = 2 Gamma^2_21 = 2x/(1 - r^2)')
    check(Gam[1][1][1] == 2 * y / q and Gam[0][0][1] == y / q
          and Gam[0][1][0] == y / q,
          '19.14 в) Gamma^2_22 = 2 Gamma^1_12 = 2 Gamma^1_21 = 2y/(1 - r^2)')
    check(Gam[1][0][0] == 0 and Gam[0][1][1] == 0,
          '19.14 в) Gamma^2_11 = Gamma^1_22 = 0')
    v = [h['v1'], h['v2']]
    acc = [sum(Gam[k][i][j] * v[i] * v[j] for i in range(2) for j in range(2))
           for k in range(2)]
    check(acc[0] * v[1] - acc[1] * v[0] == 0,
          '19.14 д) Gamma(v, v) is parallel to v: chords are geodesics')


def rotation_invariance():
    J, F, g = ring('x,y,c,s', lambda g: [g['c'] ** 2 + g['s'] ** 2 - 1])
    x, y, c, s = g['x'], g['y'], g['c'], g['s']

    def M(x, y):
        return matrix(F, [[1 - y ** 2, x * y], [x * y, 1 - x ** 2]]) \
            / (1 - x ** 2 - y ** 2)
    Rm = matrix(F, [[c, -s], [s, c]])
    X = Rm * vector(F, [x, y])
    diffm = Rm.transpose() * M(X[0], X[1]) * Rm - M(x, y)
    check(all(vanishes(J, e) for e in diffm.list()),
          '19.15 rotations are motions of the metric')


def sphere_circles():
    names = ['n1%d' % k for k in range(3)] + ['n2%d' % k for k in range(3)] \
        + ['P%d' % k for k in range(3)]
    R = PolynomialRing(QQ, names)
    gg = R.gens()
    n1, n2, P = gg[0:3], gg[3:6], gg[6:9]
    d1, d2 = dot(n1, P), dot(n2, P)
    J = R.ideal([dot(P, P) - 1])
    t1, t2 = cross(n1, P), cross(n2, P)
    check(J.reduce(dot(t1, t2) - (dot(n1, n2) - d1 * d2)) == 0,
          '19.16 numerator: <n1 x P, n2 x P> = <n1, n2> - d1 d2')
    check(J.reduce(dot(t1, t1) - (dot(n1, n1) - d1 ** 2)) == 0,
          '19.16 root: |n1 x P|^2 = a1^2 + b1^2 + c1^2 - d1^2')
    # explicit circles z = 0 and x + 2z = 0 meeting at (0, 1, 0)
    m1, m2, Q = (0, 0, 1), (1, 0, 2), (0, 1, 0)
    c_true = AA(dot(cross(m1, Q), cross(m2, Q))) / (
        AA(dot(cross(m1, Q), cross(m1, Q))).sqrt()
        * AA(dot(cross(m2, Q), cross(m2, Q))).sqrt())
    num = dot(m1, m2)
    check(c_true == num / (AA(m1[0] ** 2 + m1[1] ** 2 + m1[2] ** 2).sqrt()
                           * AA(5).sqrt()),
          '19.16 formula on z = 0, x + 2z = 0')
    refuted(c_true == num / (AA(m1[0] ** 2 + m1[1] ** 2 + m2[2] ** 2).sqrt()
                             * AA(5).sqrt()),
            '19.16 printed reading with c2^2 in the first root')


# ---------------------------------------------------------------- 19.17-19.22

def first_form(J, D_u, D_v, r):
    ru = [D_u(x) for x in r]
    rv = [D_v(x) for x in r]
    return dot(ru, ru), dot(ru, rv), dot(rv, rv)


def same_form(J, got, expected):
    return all(vanishes(J, a - b) for a, b in zip(got, expected))


def quadric_forms():
    J, F, g = ring('u,v,c,s,a,b,k,p,q,P,Q',
                   lambda g: [g['c'] ** 2 + g['s'] ** 2 - 1,
                              g['P'] ** 2 - g['p'], g['Q'] ** 2 - g['q']])
    u, v, c, s, a, b, k = (g[n] for n in 'u v c s a b k'.split())
    p, q, P, Q = g['p'], g['q'], g['P'], g['Q']
    Du = make_D(F, {'u': 1, 'c': -s, 's': c})
    Dv = make_D(F, {'v': 1})
    Du_plain = make_D(F, {'u': 1})
    # а) (k plays the role of the semi-axis c)
    r = [a / 2 * (v + 1 / v) * c, b / 2 * (v + 1 / v) * s, k / 2 * (v - 1 / v)]
    E, Fm, G = first_form(J, Du, Dv, r)
    check(same_form(J, (E, 2 * Fm, G), (
        (v + 1 / v) ** 2 * (a ** 2 * s ** 2 + b ** 2 * c ** 2) / 4,
        (b ** 2 - a ** 2) * s * c * (v - 1 / v ** 3) / 2,
        ((1 - 1 / v ** 2) ** 2 * (a ** 2 * c ** 2 + b ** 2 * s ** 2)
         + k ** 2 * (1 + 1 / v ** 2) ** 2) / 4)), '19.17 а) first form')
    check(vanishes(J, r[0] ** 2 / a ** 2 + r[1] ** 2 / b ** 2
                   - r[2] ** 2 / k ** 2 - 1),
          '19.17 а) one-sheeted hyperboloid')
    # б)
    r = [a * (u * v + 1) / (v + u), b * (v - u) / (v + u),
         k * (u * v - 1) / (v + u)]
    E, Fm, G = first_form(J, Du_plain, Dv, r)
    w4 = (u + v) ** 4
    mid = 2 * (a ** 2 * (u ** 2 - 1) * (v ** 2 - 1) - 4 * b ** 2 * u * v
               + k ** 2 * (u ** 2 + 1) * (v ** 2 + 1))
    check(same_form(J, (E, 2 * Fm, G), (
        (a ** 2 * (v ** 2 - 1) ** 2 + 4 * b ** 2 * v ** 2
         + k ** 2 * (v ** 2 + 1) ** 2) / w4,
        mid / w4,
        (a ** 2 * (u ** 2 - 1) ** 2 + 4 * b ** 2 * u ** 2
         + k ** 2 * (u ** 2 + 1) ** 2) / w4)), '19.17 б) first form')
    refuted(vanishes(J, 2 * Fm - mid),
            '19.17 б) printed reading without 1/(u + v)^4 at du dv')
    check(vanishes(J, r[0] ** 2 / a ** 2 + r[1] ** 2 / b ** 2
                   - r[2] ** 2 / k ** 2 - 1),
          '19.17 б) one-sheeted hyperboloid')
    # в)
    r = [a / 2 * (v - 1 / v) * c, b / 2 * (v - 1 / v) * s, k / 2 * (v + 1 / v)]
    E, Fm, G = first_form(J, Du, Dv, r)
    check(same_form(J, (E, 2 * Fm, G), (
        (v - 1 / v) ** 2 * (a ** 2 * s ** 2 + b ** 2 * c ** 2) / 4,
        (b ** 2 - a ** 2) * s * c * (v - 1 / v ** 3) / 2,
        ((1 + 1 / v ** 2) ** 2 * (a ** 2 * c ** 2 + b ** 2 * s ** 2)
         + k ** 2 * (1 - 1 / v ** 2) ** 2) / 4)), '19.17 в) first form')
    check(vanishes(J, r[2] ** 2 / k ** 2 - r[0] ** 2 / a ** 2
                   - r[1] ** 2 / b ** 2 - 1),
          '19.17 в) two-sheeted hyperboloid')
    # г)
    r = [v * P * c, v * Q * s, v ** 2 / 2]
    E, Fm, G = first_form(J, Du, Dv, r)
    check(same_form(J, (E, 2 * Fm, G), (
        (p * s ** 2 + q * c ** 2) * v ** 2, 2 * (q - p) * v * s * c,
        p * c ** 2 + q * s ** 2 + v ** 2)), '19.17 г) first form')
    refuted(vanishes(J, 2 * Fm - 2 * (q - p) * s * c),
            '19.17 г) printed reading without v at du dv')
    check(vanishes(J, r[0] ** 2 / p + r[1] ** 2 / q - 2 * r[2]),
          '19.17 г) elliptic paraboloid')
    # д)
    r = [(u + v) * P, (u - v) * Q, 2 * u * v]
    E, Fm, G = first_form(J, Du_plain, Dv, r)
    check(same_form(J, (E, 2 * Fm, G), (
        p + q + 4 * v ** 2, 2 * (p - q + 4 * u * v), p + q + 4 * u ** 2)),
        '19.17 д) first form')
    check(vanishes(J, r[0] ** 2 / p - r[1] ** 2 / q - 2 * r[2]),
          '19.17 д) hyperbolic paraboloid')
    # е)
    r = [a * c, b * s, v]
    E, Fm, G = first_form(J, Du, Dv, r)
    check(same_form(J, (E, Fm, G), (a ** 2 * s ** 2 + b ** 2 * c ** 2, 0, 1)),
          '19.17 е) first form')
    # ж)
    r = [a / 2 * (u + 1 / u), b / 2 * (u - 1 / u), v]
    E, Fm, G = first_form(J, Du_plain, Dv, r)
    check(same_form(J, (E, Fm, G), (
        a ** 2 / 4 * (1 - 1 / u ** 2) ** 2 + b ** 2 / 4 * (1 + 1 / u ** 2) ** 2,
        0, 1)), '19.17 ж) first form')
    check(vanishes(J, r[0] ** 2 / a ** 2 - r[1] ** 2 / b ** 2 - 1),
          '19.17 ж) hyperbolic cylinder')
    # 19.18, 19.19 with exponentials: e = e^u
    J2, F2, h = ring('e,c,s,a,k', lambda g: [g['c'] ** 2 + g['s'] ** 2 - 1])
    e, c, s, a, k = (h[n] for n in 'e c s a k'.split())
    ch, sh = (e + 1 / e) / 2, (e - 1 / e) / 2
    Du = make_D(F2, {'e': e})
    Dv = make_D(F2, {'c': -s, 's': c})
    r = [a * ch * c, a * ch * s, k * sh]
    check(vanishes(J2, (r[0] ** 2 + r[1] ** 2) / a ** 2 - r[2] ** 2 / k ** 2
                   - 1)
          and same_form(J2, first_form(J2, Du, Dv, r),
                        (a ** 2 * sh ** 2 + k ** 2 * ch ** 2, 0,
                         a ** 2 * ch ** 2)),
          '19.18 one-sheeted hyperboloid of revolution, '
          '(a^2 sh^2 u + c^2 ch^2 u) du^2 + a^2 ch^2 u dv^2')
    r = [a * sh * c, a * sh * s, k * ch]
    check(vanishes(J2, r[2] ** 2 / k ** 2 - (r[0] ** 2 + r[1] ** 2) / a ** 2
                   - 1)
          and same_form(J2, first_form(J2, Du, Dv, r),
                        (a ** 2 * ch ** 2 + k ** 2 * sh ** 2, 0,
                         a ** 2 * sh ** 2)),
          '19.19 two-sheeted hyperboloid of revolution, '
          '(a^2 ch^2 u + c^2 sh^2 u) du^2 + a^2 sh^2 u dv^2')


def semigeodesic_examples():
    u, a, b, R = var('u a b R')
    cases = [
        ('sphere', R * Cos(u / R), R * Sin(u / R),
         R ** 2 * Cos(u / R) ** 2),
        ('torus', a + b * Cos(u / b), b * Sin(u / b),
         (a + b * Cos(u / b)) ** 2),
        ('catenoid', sqrt(a ** 2 + u ** 2), a * Arsh(u / a),
         a ** 2 + u ** 2),
    ]
    for name, rho, z, G in cases:
        check(zero(diff(rho, u) ** 2 + diff(z, u) ** 2 - 1)
              and zero(rho ** 2 - G),
              '19.21 %s: unit-speed meridian, G = printed' % name)
    # pseudosphere of radius a: rho = a e^(-u/a), z' = sqrt(1 - e^(-2u/a))
    # (u >= 0); with v = a phi, rho^2 dphi^2 = e^(-2u/a) dv^2
    rho = a * exp(-u / a)
    check(zero(diff(rho, u) ** 2 + (1 - exp(-2 * u / a)) - 1)
          and zero(rho ** 2 / a ** 2 - exp(-2 * u / a)),
          '19.21 pseudosphere: unit-speed meridian, G = e^(-2u/a) '
          'for v = a phi')
    # 19.22: du~^2 + e^(-2u~/a) dv~^2, u = v~, v = a e^(u~/a)
    J, F, g = ring('v,a,du,dv')
    v, a_, du, dv = g['v'], g['a'], g['du'], g['dv']
    # e^(u~/a) = v/a, du~ = a dv/v, dv~ = du
    dut, dvt = a_ * dv / v, du
    check(dut ** 2 + (a_ / v) ** 2 * dvt ** 2
          == a_ ** 2 / v ** 2 * (du ** 2 + dv ** 2),
          '19.22 the pseudosphere metric becomes a^2/v^2 (du^2 + dv^2)')


# ---------------------------------------------------------------- 19.26-19.28

def isothermal_revolution():
    r = var('r')
    f, g = function('f')(r), function('g')(r)
    rho = function('rho')(r)
    # rho'/rho = sqrt(f'^2 + g'^2)/f  makes the metric conformal:
    # (f'^2 + g'^2) dr^2 + f^2 dphi^2 = (f/rho)^2 (drho^2 + rho^2 dphi^2)
    rho_p = rho * sqrt(diff(f, r) ** 2 + diff(g, r) ** 2) / f
    check(zero((f / rho) ** 2 * rho_p ** 2
               - (diff(f, r) ** 2 + diff(g, r) ** 2)),
          '19.26 ln rho = integral sqrt(f\'^2 + g\'^2)/f dr gives '
          'Lambda = f/rho')
    # catenoid f = ch z, g = z: the integrand is 1, rho = e^z
    z = var('z')
    check(zero(sqrt(Sinh(z) ** 2 + 1) ** 2 / Cosh(z) ** 2 - 1),
          '19.26 catenoid: sqrt(f\'^2 + g\'^2)/f = 1, rho = e^z')
    J, F, gg = ring('u,v')
    u, v = gg['u'], gg['v']
    n2 = u ** 2 + v ** 2
    x, y = (u + u / n2) / 2, (v + v / n2) / 2
    Du, Dv = make_D(F, {'u': 1}), make_D(F, {'v': 1})
    zu, zv = u / n2, v / n2          # z = ln(u^2 + v^2)/2
    E = Du(x) ** 2 + Du(y) ** 2 + zu ** 2
    Fm = Du(x) * Dv(x) + Du(y) * Dv(y) + zu * zv
    G = Dv(x) ** 2 + Dv(y) ** 2 + zv ** 2
    check(E == G and Fm == 0, '19.26 the printed catenoid parametrization '
          'is isothermal')
    # the same point: rho = e^z = sqrt(u^2 + v^2), x = ch z cos phi
    #   = (rho + 1/rho)/2 * u/rho
    check(x == (n2 + 1) / 2 * u / n2 and y == (n2 + 1) / 2 * v / n2,
          '19.26 x = ch z cos phi, y = ch z sin phi with rho = e^z')
    # x = Re(w + 1/w)/2, y = Re(-i w + i/w)/2
    R = PolynomialRing(QQ, 'u,v').fraction_field()
    u, v = R.gens()
    w_re, w_im = u, v
    inv_re, inv_im = u / (u ** 2 + v ** 2), -v / (u ** 2 + v ** 2)
    check((w_re + inv_re) / 2 == (u + u / (u ** 2 + v ** 2)) / 2
          and (w_im - inv_im) / 2 == (v + v / (u ** 2 + v ** 2)) / 2,
          '19.26 x = Re(w + 1/w)/2, y = Re(-iw + i/w)/2')


def matrix_metrics():
    J, F, g = ring('x,y,W', lambda g: [g['W'] ** 2 - 1 + g['x'] ** 2
                                        + g['y'] ** 2])
    x, y, W = g['x'], g['y'], g['W']
    Dx = make_D(F, {'x': 1, 'W': -x / W})
    Dy = make_D(F, {'y': 1, 'W': -y / W})
    r2 = x ** 2 + y ** 2

    def graph_metric(f):
        fx, fy = Dx(f), Dy(f)
        return [1 + fx ** 2, fx * fy, 1 + fy ** 2]

    def same(m, pr):
        return all(vanishes(J, a - b) for a, b in zip(m, pr))
    printed_a = [1 + 2 * x ** 2, 4 * x * y, 1 + 2 * y ** 2]
    det_a = printed_a[0] * printed_a[2] - printed_a[1] ** 2
    det_11 = det_a.numerator()(1, 1, 0) / det_a.denominator()(1, 1, 0)
    check(det_11 == -7, '19.27 а) printed 1 + 2x^2, 4xy, 1 + 2y^2: det at '
          '(1, 1) is -7')
    refuted(det_11 > 0, '19.27 а) printed matrix (1 + 2x^2, 4xy, 1 + 2y^2) '
            'is positive definite (a Riemannian metric)')
    m = graph_metric(r2)
    check(list(m) == [1 + 4 * x ** 2, 4 * x * y, 1 + 4 * y ** 2],
          '19.27 а) corrected 1 + 4x^2, 4xy, 1 + 4y^2: graph of x^2 + y^2')
    check(m[0] * m[2] - m[1] ** 2 == 1 + 4 * r2,
          '19.27 а) corrected: det = 1 + 4(x^2 + y^2) > 0, trace > 0')
    check(same(graph_metric(r2 ** 2),
               [1 + 16 * x ** 2 * r2 ** 2, 16 * x * y * r2 ** 2,
                1 + 16 * y ** 2 * r2 ** 2]),
          '19.27 б) graph of (x^2 + y^2)^2')
    check(same(graph_metric(W), [(1 - y ** 2) / (1 - r2), x * y / (1 - r2),
                                 (1 - x ** 2) / (1 - r2)]),
          '19.27 в) graph of sqrt(1 - x^2 - y^2) (hemisphere)')
    check(same(graph_metric(-1 / r2),
               [(4 * x ** 2 + r2 ** 4) / r2 ** 4, 4 * x * y / r2 ** 4,
                (4 * y ** 2 + r2 ** 4) / r2 ** 4]),
          '19.27 г) graph of -1/(x^2 + y^2)')
    # a radial graph metric in polar coordinates: (1 + f'^2) dr^2 + r^2 dphi^2
    rr, ph, dr, dph = var('rr ph dr dph')
    fr = function('fr')(rr)
    X, Y = rr * Cos(ph), rr * Sin(ph)
    dX = diff(X, rr) * dr + diff(X, ph) * dph
    dY = diff(Y, rr) * dr + diff(Y, ph) * dph
    df = diff(fr, rr) * dr
    check(zero(dX ** 2 + dY ** 2 + df ** 2
               - ((1 + diff(fr, rr) ** 2) * dr ** 2 + rr ** 2 * dph ** 2)),
          '19.27 u = integral sqrt(1 + f\'(r)^2) dr, v = phi give '
          'du^2 + r(u)^2 dv^2')


def isothermal_system():
    R = PolynomialRing(QQ, 'E,F,G,W,up,uq,dp,dq')
    E, Fm, G, W, up, uq, dp, dq = R.gens()
    J = R.ideal([W ** 2 - (E * G - Fm ** 2)])
    K = R.fraction_field()
    # (sqrt E dp + (F + iW)/sqrt E dq)(sqrt E dp + (F - iW)/sqrt E dq)
    #   = E dp^2 + 2F dp dq + (F^2 + W^2)/E dq^2
    check(J.reduce((E * (E * dp ** 2 + 2 * Fm * dp * dq) + (Fm ** 2 + W ** 2)
                    * dq ** 2) - E * (E * dp ** 2 + 2 * Fm * dp * dq
                                      + G * dq ** 2)) == 0,
          '19.28 the factorization of ds^2')
    vp = (Fm * up - E * uq) / K(W)
    vq = (G * up - Fm * uq) / K(W)
    # E(u_q + i v_q) = (F + iW)(u_p + i v_p): real and imaginary parts
    check(vanishes(J, E * uq - (Fm * up - W * vp))
          and vanishes(J, E * vq - (W * up + Fm * vp)),
          '19.28 (*) solves E u_q = F u_p - W v_p, E v_q = W u_p + F v_p')
    check(vanishes(J, up - (E * vq - Fm * vp) / W)
          and vanishes(J, uq - (Fm * vq - G * vp) / W),
          '19.28 the inverse system for u_p, u_q')
    # Cauchy-Riemann: E = G = mu, F = 0, W = mu
    cr = {E: E, Fm: 0, G: E, W: E}
    vp_cr = vp.numerator().subs(cr) / vp.denominator().subs(cr)
    vq_cr = vq.numerator().subs(cr) / vq.denominator().subs(cr)
    check(vp_cr == -uq and vq_cr == up,
          '19.28 E = G = mu, F = 0: v_x = -u_y, v_y = u_x')
    # Beltrami-Laplace: d/dq v_p - d/dp v_q is the printed operator
    p, q = var('p q')
    Ef, Ff, Gf, uf = (function(n)(p, q) for n in ('Ef', 'Ff', 'Gf', 'uf'))
    Wf = sqrt(Ef * Gf - Ff ** 2)
    vp_s = (Ff * diff(uf, p) - Ef * diff(uf, q)) / Wf
    vq_s = (Gf * diff(uf, p) - Ff * diff(uf, q)) / Wf
    printed = diff((Ff * diff(uf, p) - Ef * diff(uf, q)) / Wf, q) \
        + diff((Ff * diff(uf, q) - Gf * diff(uf, p)) / Wf, p)
    check(zero(diff(vp_s, q) - diff(vq_s, p) - printed),
          '19.28 v_pq = v_qp is the printed Beltrami-Laplace equation')
    # sigma(du-form) = du + i dv gives |sigma|^2 ds^2 = du^2 + dv^2, so
    # |sigma|^2 = 1/lambda; sigma itself need not be real: the plane with
    # u + iv = i(p + iq), sigma = i, lambda = 1
    sigma, lam = QQbar(I), 1
    check(sigma * sigma.conjugate() == 1 / QQ(lam),
          '19.28 |sigma|^2 = 1/lambda (sigma = i, lambda = 1)')
    refuted(sigma ** 2 == 1 / QQ(lam), '19.28 printed sigma^2 = 1/lambda')


# ---------------------------------------------------------------- 19.30-19.33

def mercator_and_velocity():
    # theta = 2t, sin(theta) = 2 sin t cos t, d/dtheta = (1/2) d/dt
    t = var('t')
    y = log(Cot(t))
    sin_th = 2 * Sin(t) * Cos(t)
    dy_dth = diff(y, t) / 2
    check(zero(-sin_th * dy_dth - 1),
          '19.30 а) -sin(theta) dy/dtheta = dx/dphi = 1 '
          'for y = ln ctg(theta/2)')
    ch_y = (Cot(t) + 1 / Cot(t)) / 2     # ch y, e^y = ctg(theta/2)
    check(zero(1 / ch_y - sin_th), '19.30 б) sin(theta) = 1/ch y')
    check(zero((dy_dth * sin_th) ** 2 - 1),
          '19.30 б) dtheta^2 = sin^2(theta) dy^2: '
          'ds^2 = sin^2(theta)(dx^2 + dy^2)')
    # 19.31 -> 19.32: v = c th(chi), with T = e^chi
    _, F, g = ring('T,C,dchi,dphi')
    T, C, dchi, dphi = g['T'], g['C'], g['dchi'], g['dphi']
    sh, ch = (T - 1 / T) / 2, (T + 1 / T) / 2

    def printed31(v, dv, cc):
        return dv ** 2 / (1 - v ** 2 / cc ** 2) ** 2 \
            + v ** 2 * dphi ** 2 / (1 - v ** 2 / cc ** 2)
    target = dchi ** 2 + sh ** 2 * dphi ** 2
    th, dth = sh / ch, dchi / ch ** 2
    check(printed31(C * th, C * dth, C) == C ** 2 * target,
          '19.31 under v = c th(chi) the printed metric is '
          'c^2 (dchi^2 + sh^2 chi dphi^2)')
    check(printed31(th, dth, 1) == target,
          '19.32 v = th(chi), c = 1: dchi^2 + sh^2 chi dphi^2')
    refuted(printed31(th, dth, C) == target,
            '19.32 the same substitution with the speed of light c kept')
    # 19.33: rho = th(chi/2), R = e^(chi/2): T = R^2
    _, F2, h = ring('R,dchi,dphi')
    R, dchi, dphi = h['R'], h['dchi'], h['dphi']
    rho = (R - 1 / R) / (R + 1 / R)
    drho = (1 - rho ** 2) / 2 * dchi        # d th(t)/dt = 1 - th^2, t = chi/2
    sh_chi = (R ** 2 - 1 / R ** 2) / 2
    target = dchi ** 2 + sh_chi ** 2 * dphi ** 2
    check(4 * (drho ** 2 + rho ** 2 * dphi ** 2) / (1 - rho ** 2) ** 2
          == target,
          '19.33 rho = th(chi/2): 4(drho^2 + rho^2 dphi^2)/(1 - rho^2)^2')
    # curvature of lambda (dx^2 + dy^2): K = -Laplace(ln lambda)/(2 lambda)
    x_, y_ = var('x_ y_')
    for k, K_expected, ok in [(4, -1, True), (1, -4, False)]:
        lam = k / (1 - x_ ** 2 - y_ ** 2) ** 2
        K = -(diff(log(lam), x_, 2) + diff(log(lam), y_, 2)) / (2 * lam)
        check(zero(K - K_expected),
              '19.33 curvature of %d(dx^2 + dy^2)/(1 - r^2)^2 is %d'
              % (k, K_expected))
        if not ok:
            refuted(zero(K + 1), '19.33 printed metric without the factor 4 '
                    'has curvature -1')


# ---------------------------------------------------------------- 19.39-19.51

def cylinder_realization():
    J, F, g = ring('rho,a,A,c,s,drho,dphi',
                   lambda g: [g['A'] ** 2 - g['a'],
                              g['c'] ** 2 + g['s'] ** 2 - 1])
    rho, a, A, c, s = g['rho'], g['a'], g['A'], g['c'], g['s']
    drho, dphi = g['drho'], g['dphi']
    # r = (A cos phi, A sin phi, A ln rho), A^2 = a
    dr = [-A * s * dphi, A * c * dphi, A * drho / rho]
    check(vanishes(J, dot(dr, dr) - a / rho ** 2 * (drho ** 2
                                                   + rho ** 2 * dphi ** 2)),
          '19.39 a/r^2 (dx^2 + dy^2) on the cylinder of radius sqrt a: '
          '(sqrt a cos phi, sqrt a sin phi, sqrt a ln r)')


def polar_metric_flatness():
    r, p, q = var('r p q')
    sqE = (1 - r) ** (-p / 2)
    sqG = r * (1 - r) ** (-q / 2)
    ratio = diff(sqG, r) / sqE
    m, k = (p - q - 2) / 2, q / 2 - 1
    check(zero(ratio - (1 - r) ** m * (1 + k * r)),
          '19.48 (sqrt G)_r/sqrt E = (1 - r)^((p - q - 2)/2)(1 + (q/2 - 1) r)')
    check(zero(diff(ratio, r)
               - (1 - r) ** (m - 1) * ((k - m) - k * (m + 1) * r)),
          '19.48 its r-derivative is (1 - r)^(m - 1)((k - m) - k(m + 1) r)')
    # K = 0 on an interval iff k = m and k(m + 1) = 0
    R = PolynomialRing(QQ, 'P,Q')
    P, Q = R.gens()
    mm, kk = (P - Q - 2) / 2, Q / 2 - 1
    sols = R.ideal([kk - mm, kk * (mm + 1)]).variety()
    flat = sorted((s[P], s[Q]) for s in sols)
    check(flat == [(0, 0), (4, 2)],
          '19.48 в) flat exactly for (p, q) = (4, 2) and (0, 0)')
    check(zero((sqE ** 2).subs(p=0) - 1)
          and zero((sqG ** 2).subs(q=0) - r ** 2),
          '19.48 в) p = q = 0 is the Euclidean dr^2 + r^2 dphi^2 (the '
          'corrected wording excepts it)')
    refuted(flat == [(4, 2)], '19.48 в) printed "only for p = 4, q = 2"')
    rho = r / (1 - r)
    check(zero(diff(rho, r) ** 2 - (1 - r) ** (-4))
          and zero(rho ** 2 - r ** 2 / (1 - r) ** 2),
          '19.48 в) p = 4, q = 2: rho = r/(1 - r) maps onto the plane '
          'd rho^2 + rho^2 dphi^2')


def helicoids():
    u, v, h, phi, t = var('u v h phi t')
    f = function('f')(u)
    c, s = Cos, Sin
    rr = [u * c(v), u * s(v), h * v + f]
    du, dv = var('du dv')
    dr = [diff(x, u) * du + diff(x, v) * dv for x in rr]
    ds2 = sum(x ** 2 for x in dr)
    check(zero(ds2 - ((1 + diff(f, u) ** 2) * du ** 2
                      + 2 * h * diff(f, u) * du * dv
                      + (h ** 2 + u ** 2) * dv ** 2)),
          '19.49 в) metric of the general helicoid')
    # substitution v = H(u) + phi (H as a function of u; r = r(u))
    Hu = var('Hu')
    dphi = var('dphi')
    sub = (1 + diff(f, u) ** 2) * du ** 2 \
        + 2 * h * diff(f, u) * du * (Hu * du + dphi) \
        + (h ** 2 + u ** 2) * (Hu * du + dphi) ** 2
    sub = sub.expand()
    cross_coef = sub.coefficient(du, 1).coefficient(dphi, 1)
    good = -h * diff(f, u) / (h ** 2 + u ** 2)
    check(zero(cross_coef.subs(Hu=good)),
          '19.49 в) H\' = -h f\'/(h^2 + u^2) removes the du dphi term')
    refuted(zero(cross_coef.subs(Hu=-good)),
            '19.49 в) printed H = +integral h f\' du/(h^2 + u^2)')
    du2 = sub.subs(Hu=good).expand().coefficient(du, 2)
    check(zero(du2 - (1 + u ** 2 * diff(f, u) ** 2 / (h ** 2 + u ** 2))),
          '19.49 в) then dr/du = sqrt(1 + u^2 f\'^2/(h^2 + u^2)) as printed '
          'for r(u)')
    # the dr^2 coefficient in terms of r: u = u(r), H = H(r)
    rv = var('rv')
    U = function('U')(rv)
    Hr = function('Hr')(rv)
    fp = function('fp')(rv)     # f'(u(r))
    dr_, dph = var('dr_ dph')
    du_ = diff(U, rv) * dr_
    dv_ = diff(Hr, rv) * dr_ + dph
    met = (1 + fp ** 2) * du_ ** 2 + 2 * h * fp * du_ * dv_ \
        + (h ** 2 + U ** 2) * dv_ ** 2
    coef = met.expand().coefficient(dr_, 2)
    corrected = (1 + fp ** 2) * diff(U, rv) ** 2 \
        + 2 * h * fp * diff(U, rv) * diff(Hr, rv) \
        + (h ** 2 + U ** 2) * diff(Hr, rv) ** 2
    printed = 1 + fp ** 2 * diff(U, rv) ** 2 \
        + 2 * h * fp * diff(U, rv) * diff(Hr, rv) \
        + (h ** 2 + U ** 2) * diff(Hr, rv) ** 2
    check(zero(coef - corrected), '19.49 в) dr^2 coefficient '
          '(1 + f\'^2(u(r))) u\'^2(r) + ...')
    refuted(zero(coef - printed), '19.49 в) printed dr^2 coefficient '
            '1 + f\'^2(u(r)) u\'^2(r) + ...')
    # г) the bending of a surface of revolution into helicoids
    g = function('g')(u)
    Rr = sqrt(g ** 2 - h ** 2 - g ** 2 * diff(g, u) ** 2)
    rho = sqrt(g ** 2 - h ** 2)

    def metric_of(Fp, Gp):
        # x + iy = rho e^(i(phi + h F)), z = h phi + h^2 F + G
        dpsi_du, dpsi_dphi = h * Fp, 1
        dz_du, dz_dphi = h ** 2 * Fp + Gp, h
        drho = diff(rho, u)
        E = drho ** 2 + rho ** 2 * dpsi_du ** 2 + dz_du ** 2
        Fm = rho ** 2 * dpsi_du * dpsi_dphi + dz_du * dz_dphi
        G = rho ** 2 * dpsi_dphi ** 2 + dz_dphi ** 2
        return E, Fm, G
    Fp = Rr / (g * (g ** 2 - h ** 2))
    Gp = -g * Rr / (g ** 2 - h ** 2)
    E, Fm, G = metric_of(Fp, Gp)
    check(zero(E - 1) and zero(Fm) and zero(G - g ** 2),
          '19.49 г) F = integral R du/(g(g^2 - h^2)), printed G: metric '
          'du^2 + g^2 dphi^2')
    E, Fm, G = metric_of(h * Fp, Gp)
    refuted(zero(E - 1) and zero(Fm),
            '19.49 г) printed F = integral h R du/(g(g^2 - h^2))')
    check(zero(Gp.subs(h=0) ** 2 - (1 - diff(g, u) ** 2)),
          '19.49 г) h = 0 gives z = -integral sqrt(1 - g\'^2) du')
    # д) r(u, v + t) = Rot_t r(u, v) + (0, 0, h t)
    rot = matrix(SR, [[c(t), -s(t), 0], [s(t), c(t), 0], [0, 0, 1]])
    moved = rot * vector(SR, rr) + vector(SR, [0, 0, h * t])
    shifted = [x.subs(v=v + t) for x in rr]
    check(all(zero((a - b).expand_trig()) for a, b in zip(moved, shifted)),
          '19.49 д) sliding is the screw motion: rotation by t and shift h t')


def sliding_curvature():
    u, v = var('u v')
    G = function('G')(u, v)
    # Christoffel Gamma^u_vv of du^2 + G dv^2 is -G_u/2; the unit tangent of
    # u = const is d_v/sqrt G, the unit normal d_u: k_g = -Gamma^u_vv/G
    Gam_u_vv = -diff(G, u) / 2
    check(zero(-Gam_u_vv / G - diff(G, u) / (2 * G)),
          '19.50 k_g of u = const is G_u/(2G)')


def ellipsoid_bending():
    u, v, t = var('u v t')
    f = function('f')(v)
    g = function('g')(u)
    psi_p = var('psi_p')
    Zp = var('Zp')
    du, dv = var('du dv')
    c, s = Cos, Sin

    def metric(rho_coef, angle_p, z_p):
        # x + iy = u rho_coef(v) e^(i angle), dz = z_p du
        drho = rho_coef * du + u * diff(rho_coef, v) * dv
        return (drho ** 2 + (u * rho_coef) ** 2 * angle_p ** 2 * dv ** 2
                + z_p ** 2 * du ** 2).expand()
    original = metric(f, 1, diff(g, u))
    Fv = sqrt(f ** 2 - t ** 2)
    psi2 = (f ** 4 - t ** 2 * f ** 2 - t ** 2 * diff(f, v) ** 2) \
        / (f ** 2 - t ** 2) ** 2
    good = metric(Fv, sqrt(psi2), sqrt(diff(g, u) ** 2 + t ** 2))
    check(zero(good - original),
          '19.51 z = integral sqrt(g\'^2 + t^2) du and '
          'psi\'^2 = (f^4 - t^2 f^2 - t^2 f\'^2)/(f^2 - t^2)^2 preserve the '
          'metric')
    bad = metric(Fv, sqrt(psi2), sqrt(diff(g, u) ** 2 + t))
    refuted(zero(bad - original), '19.51 printed z = integral '
            'sqrt(g\'^2 + t) du')


def main():
    right_triangle_ratio()
    midpoints()
    half_plane_areas()
    triangle_identities()
    klein_model()
    rotation_invariance()
    sphere_circles()
    quadric_forms()
    semigeodesic_examples()
    isothermal_revolution()
    matrix_metrics()
    isothermal_system()
    mercator_and_velocity()
    cylinder_realization()
    polar_metric_flatness()
    helicoids()
    sliding_curvature()
    ellipsoid_bending()
    print('ok section-19: %d checks' % COUNT[0])


if __name__ == '__main__':
    main()
