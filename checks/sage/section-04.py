r"""Exact checks of § 4 "Theory of curves" and its answers (Sage).

Run: sage -python checks/sage/section-04.py (plain asserts; do not use -O).
The last line of the output is "ok section-04: N checks".

Book: A. S. Mishchenko, Yu. P. Solov'ev, A. T. Fomenko, Sbornik zadach po
differentsial'noi geometrii i topologii, 2nd ed., Fizmatlit, 2004: § 4,
pp. 26-37 (problems 4.1-4.58), answers pp. 255-264.  Pages are the printed
pages.  The expected values are the book's, written below as literals read
off the printed pages; our Typst source is not parsed.  Where the book is
wrong, the printed reading is kept as a refuted check (function `refuted`:
the printed reading must fail) next to the corrected one.

Conventions.  The torsion is the book's: db/ds = -kappa n (answer 4.37), so
kappa = (r', r'', r''')/|r' x r''|^2 in any parameter, and k^2 = |r' x
r''|^2/|r'|^6.  An absolute value |X| in a printed curvature is compared
through squares (and the sign of X where it matters).  cos, sin of the
parameter (or of its half) are variables c, s modulo c^2 + s^2 = 1 (a prime
ideal), e^t is a variable p with dp/dt = p; then every identity is one of
rational functions over QQ (or a quadratic field), tested by reduction of
the numerator modulo the ideal.  Formulas of the Frenet apparatus are
checked in a differential field: k, k', k'', ... and kappa, kappa', ... are
independent variables k0, k1, ... and x0, x1, ...; a vector field is a
triple of coefficients in the positively oriented frame (v, n, b), and
d/ds acts by the Frenet formulas v' = k n, n' = -k v + kappa b,
b' = -kappa n (in the plane n' = -k v); the mixed product is the
determinant of the coefficients.  A constant vector e enters through
E_v = <e, v>, E_n = <e, n>, E_b = <e, b>, the position r - m (m constant)
through its coefficients P, Q, S, with the derivatives these formulas
give.  Transcendental relations (logarithms, arcs) are checked in the
symbolic ring by differentiation, with the stated assumptions.

What is checked:

  * 4.1, 4.6 (answer p. 255): the general formulas (Lagrange identity;
    the polar formula from x = r cos phi, y = r sin phi); а) 1; б) a/y^2;
    в) 3r/a^2 (modulo the lemniscate's equation); г) 3/(4a|cos(phi/2)|);
    д) (2 + phi^2)/(a(1 + phi^2)^(3/2)); е) 1/(3a|sin t cos t|);
    ж) 1/(4a|sin(t/2)|).  4.2 (no printed answer): for r^2 = 2a^2 cos 2phi
    |k| ds = 3 dphi, so the integral of |k| is 3 pi; the integral of k is
    0 (Bernoulli's parametrization, the reflection x -> -x reverses the
    sign of k ds).  4.3: a/b^2 and b/a^2.  4.4 and 4.5 (p. 255): the
    printed numerators from y'' of the implicit function and from the
    direction field (Q, -P).
  * 4.7-4.9 (pp. 255-256): the printed natural parametrizations are the
    given curves with |dr/ds| = 1.
  * 4.10 (p. 256): k and kappa of а)-д) (k squared, kappa exactly).
    4.11, 4.12: k = 1/sqrt 6, kappa = 1 and k = sqrt 6/9 from power series
    of the implicit curves; in 4.12 kappa = 1/2 (also by the formula of
    4.13), the printed kappa = -1/2 refuted.  4.13: k, kappa, v, b and n for
    y = y(x), z = z(x) (independent jets).  4.14: v, n, b, k, kappa of
    (t^2, 1 - t, t^3).  4.15: k, kappa, maximum at h = a, the frame of the
    helix.  4.16: the centre of curvature lies on the cylinder iff h = a.
    4.17 (no printed answer): lim S^2/h^3 = 32/(9k) for k > 0 (power
    series of y = k x^2/2 + c x^3 + d x^4, the terms of higher order do not
    enter).  4.18, 4.19 (p. 257): the matrix of y x ., the Jacobi identity,
    the
    printed consequence and [Y, Z] = matrix of y x z (generic vectors).
  * 4.21 (p. 257): а) R^2 + 4s^2 - 6as = 0; б) (27s + 8)^2 = (4 + 9 *
    36R^2/(27s + 8)^2)^3; в) the corrected s (product) and the printed sum
    refuted at the vertex; г), е) ds/dx and k; д) R = a + s^2/a;
    ж) R^2 + a^2 = a^2 e^(-2s/a); з) s^2 + 9R^2 = 16a^2 for all
    -pi < phi < pi (the printed range 0 <= phi <= pi/4 is a part of it);
    и) R^2 = 2as; к) R^2 + s^2 - 8as = 0 on 0 <= t <= 2 pi.
  * 4.22 (p. 258): а) r = C e^(a phi) satisfies R = as for every C > 0
    (the printed C is one admissible value; the integrals x, y taken from 0
    would give arctg(1/a) in place of arctg a; the curve is determined up
    to a motion); б) dx/dt, dy/dt, ds/dt and dalpha/ds = 1/R (a != b; for
    a = b the same derivatives give the cycloid x = (a/4)(2t + sin 2t),
    y = -(a/4) cos 2t); в) the clothoid has R s = a^2; г) the catenary has
    s = a tg t,
    R = a/cos^2 t = a + s^2/a (0 <= t < pi/2; the printed closed range
    refuted); д) the involute (R^2 = 2as, checked under 4.21 и)).
  * 4.23-4.27: 4.24 (no printed answer) the arc length 4R sin(t/2) from
    the lowest point, y = s^2/(8R), s'' = -(g/(4R)) s; 4.25 (p. 258):
    r = C e^(k phi) has the constant angle with ctg = k; 4.26 (p. 258):
    dp/ds = -k <r, v> = -k l dl/ds; 4.27: (k r + n)' = k' r + kappa b.
  * 4.29, 4.30 (pp. 258-259): phi', phi'', phi''' and phi^(4) of the power
    of the point with respect to the osculating circle, their values
    0, 0, -2 R_0 k'(s_0) and, at a vertex, 0 and -2 R_0 k''(s_0); the
    printed <n_0, n> in the first R_0 k k' term of phi^(4) refuted.
  * 4.31 (p. 259): the four parametrizations have the required curvature,
    angle or arc length (arbitrary functions f).
  * 4.32 (pp. 259-260), Viviani's curve: the point lies on the sphere and
    the cylinder; the tangent, normal plane, binormal, principal normal and
    osculating plane; v, n, b with their norms, k and kappa; the printed b
    with a missing comma refuted.  4.33 (p. 260): the parabola lies in
    x sqrt b - y sqrt a = 0 (the second branch (sqrt(2a) t, -sqrt(2b) t,
    t^2) of the intersection lies in x sqrt b + y sqrt a = 0).
  * 4.34-4.44 (pp. 260-262): phi''' = <b_0, k' n + k(-k v + kappa b)>,
    phi'''(s_0) = k kappa (the printed minus refuted); the contradiction of
    4.35 (1 lies in the ideal of the derived relations); 4.36 r''';
    4.37 (v, b, b') = kappa; 4.38 (b', b'', b''') = kappa^5 (k/kappa)';
    4.39 the printed v''' and (v', v'', v''') = k^5 (kappa/k)'; 4.40 the
    chain of relations (the printed "= 0" refuted), <e, b> = C Lambda,
    the condition Lambda' + kappa = 0 and the vector
    e = (kappa/k) Lambda v + n + Lambda b with e' = (Lambda' + kappa)
    ((kappa/k) v + b); 4.41-4.44 the derived relations.
  * 4.45 (p. 262): the mixed product is a multiple of f''' - f' (resp.
    f''' + f'), the answers make it vanish (printed C_1 e^(6t) refuted),
    and r' x r'' never vanishes.  4.46 (no printed answer): а) lies in
    x - 4y + 2z + 1 = 0, б) in the plane through c spanned by a, b.
  * 4.47 а) (p. 262), 4.48 (p. 263): the tangent image has d(s bar)/ds = k
    (so it is regular iff k != 0, б)); sqrt(k^2 + kappa^2), |kappa| (the
    printed |kappa^2| refuted).
  * 4.49 (p. 263): the chain <n, r - m> = -1/k, <b, r - m> = k'/(k^2
    kappa), the relation kappa/k = (k'/(kappa k^2))' and m' = 0 under it.
  * 4.50 (pp. 263-264): for constant k: r*' = (kappa/k) b, r*'',
    [r*', r*''] = (kappa^3/k^2) v, r*''' as printed, the mixed product
    kappa^5/k^2 (the printed "(kappa^3/k^2) v" refuted as its value),
    k* = k, kappa* = k^2/kappa.
  * 4.51 (p. 264): c' = 2<v, r - m>, c'' = 2k<n, r - m> + 2, c''' as
    printed (the printed c' without the factor 2 refuted).  4.53, 4.54:
    the centres of spheres of contact of order 2 and 3 and
    R*^2 = 1/k^2 + k'^2/(k^4 kappa^2).
  * 4.52 (problem p. 36, no printed answer): (rho^2 + (rho' sigma)^2)' =
    2 rho' (rho + sigma (rho' sigma)') and rho + sigma (rho' sigma)' is
    (1/kappa) times the defect of the relation of 4.49; the helix
    (cos(s/sqrt 2), sin(s/sqrt 2), s/sqrt 2) has k = kappa = 1/2,
    rho^2 + (rho' sigma)^2 = 4 and lies on no sphere, so the statement as
    printed (k != 0, kappa != 0 only) is refuted; with k' != 0 as well it
    follows from 4.49, the radius being a.
  * 4.55 (p. 264): the answer uses (k'/(kappa k^2))' = kappa/k of 4.49,
    checked above; the rest of it is an argument, not a computation.

What these checks do NOT establish.  Identities in the differential field
hold for arbitrary values of k, kappa and their derivatives at a point, so
they cover every curve with nonzero k (and kappa where divided by); the
existence of the Frenet frame and of curves with given k(s), kappa(s) is
used, not proved.  Power series give the derivatives at the point of 4.11,
4.12 and the leading term in 4.17 only.  The answer to 4.23 (y, z
constant) is read off 1 + y'^2 + z'^2 = 1, not computed.  The proofs of
4.20, 4.28, 4.47 в) (Fenchel's theorem), 4.56, 4.57 and the question 4.58
(no printed answers) are not checked.  Nothing here compares our text
with the printed book.
"""
from sage.all import (
    QQ, SR, PolynomialRing, PowerSeriesRing, QuadraticField, assume,
    cos, diff, exp, forget, function, ln, matrix, pi, sin, sqrt, tan, var,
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


def zero(e):
    """Exact zero test in the symbolic ring."""
    return bool(SR(e).simplify_full() == 0)


def zero_pos(e):
    """Exact zero test when every radicand is positive (radicals taken
    positively, under the assumptions in force)."""
    return bool(SR(e).canonicalize_radical().simplify_full() == 0)


def vanishes(I, f):
    """The numerator of the fraction f lies in the prime ideal I."""
    return I.reduce(f.numerator()) == 0


def make_D(F, rules):
    """The derivation of the fraction field F with D(g) = rules[name of g]."""
    gens = F.gens()

    def D(f):
        f = F(f)
        res = F(0)
        for g in gens:
            df = f.derivative(g)
            if df != 0:
                res += df * rules[str(g)]
        return res
    return D


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def cross(a, b):
    return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2],
            a[0] * b[1] - a[1] * b[0])


def det3(a, b, c):
    return matrix([list(a), list(b), list(c)]).det()


def k2_kappa(d1, d2, d3):
    """k^2 and kappa from r', r'', r''' in any parameter."""
    c = cross(d1, d2)
    return dot(c, c) / dot(d1, d1) ** 3, det3(d1, d2, d3) / dot(c, c)


def plane_k2(d1, d2):
    num = d1[0] * d2[1] - d1[1] * d2[0]
    return num ** 2 / (d1[0] ** 2 + d1[1] ** 2) ** 3


def trig_field(names='a'):
    """QQ(names, c, s, p) with the ideal c^2 + s^2 = 1."""
    R = PolynomialRing(QQ, names + ',c,s,p')
    I = R.ideal(R('c') ** 2 + R('s') ** 2 - 1)
    return R, I, R.fraction_field()


def frenet_field(extra=()):
    names = ['k%d' % i for i in range(7)] + ['x%d' % i for i in range(7)]
    names += list(extra)
    F = PolynomialRing(QQ, names).fraction_field()
    g = dict(zip(names, F.gens()))
    rules = {}
    for i in range(6):
        rules['k%d' % i] = g['k%d' % (i + 1)]
        rules['x%d' % i] = g['x%d' % (i + 1)]
    return F, g, rules


def frenet_dvec(D, k, x):
    def Dv(c):
        cv, cn, cb = c
        return (D(cv) - k * cn, D(cn) + k * cv - x * cb, D(cb) + x * cn)
    return Dv


# ---------------------------------------------------------------------------
# 4.1-4.6: plane curvature.

def plane_curvatures():
    G = PolynomialRing(QQ, 'a1,a2,a3,b1,b2,b3')
    a = G.gens()[:3]
    b = G.gens()[3:]
    lhs = [dot(a, a) * bi - dot(a, b) * ai for ai, bi in zip(a, b)]
    c = cross(a, b)
    check(dot(lhs, lhs) == dot(a, a) * dot(c, c),
          '4.1 ||r\'|^2 r\'\' - (r\', r\'\') r\'|/|r\'|^4 = |[r\', r\'\']|/'
          '|r\'|^3 (Lagrange identity)')

    R, I, F = trig_field('r,r1,r2')
    r, r1, r2, c, s, p = F.gens()
    D = make_D(F, {'r': r1, 'r1': r2, 'c': -s, 's': c})
    x, y = r * c, r * s
    d1 = (D(x), D(y))
    d2 = (D(d1[0]), D(d1[1]))
    check(vanishes(I, plane_k2(d1, d2)
                   - (r ** 2 + 2 * r1 ** 2 - r * r2) ** 2
                   / (r ** 2 + r1 ** 2) ** 3),
          '4.1, 4.6 k = |r^2 + 2r\'^2 - r r\'\'|/(r^2 + r\'^2)^(3/2)')

    check(plane_k2((1, 0), (0, -1)) == 1,
          '4.1 а) y = sin x at x = pi/2: y\' = 0, y\'\' = -1, k = 1')

    Fa = PolynomialRing(QQ, 'a,p').fraction_field()
    a, p = Fa.gens()  # p = e^(x/a)
    Da = make_D(Fa, {'a': 0, 'p': p / a})
    yy = a * (p + 1 / p) / 2
    y1 = Da(yy)
    y2 = Da(y1)
    check(plane_k2((1, y1), (0, y2)) == (a / yy ** 2) ** 2,
          '4.1 б) catenary y = a ch(x/a): k = a/y^2')

    L = PolynomialRing(QQ, 'a,x,y')
    a, x, y = L.gens()
    Fl = (x ** 2 + y ** 2) ** 2 - a ** 2 * (x ** 2 - y ** 2)
    Fx, Fy = Fl.derivative(x), Fl.derivative(y)
    N = Fx ** 2 * Fl.derivative(y, 2) - 2 * Fx * Fy * Fl.derivative(x, y) \
        + Fy ** 2 * Fl.derivative(x, 2)
    G2 = (Fx ** 2 + Fy ** 2) ** 3
    check(L.ideal(Fl).reduce(N ** 2 * a ** 4 - 9 * (x ** 2 + y ** 2) * G2)
          == 0,
          '4.1 в) lemniscate r^2 = a^2 cos 2phi: k = 3r/a^2 (k^2 a^4 = '
          '9 r^2 on the curve)')

    # 4.2 (no printed answer): r^2 = A^2 cos 2phi with A^2 = 2a^2; C, S are
    # cos 2phi, sin 2phi, and r r' = -A^2 S
    L2 = PolynomialRing(QQ, 'A,r,C,S')
    I2 = L2.ideal([L2('C') ** 2 + L2('S') ** 2 - 1,
                   L2('r') ** 2 - L2('A') ** 2 * L2('C')])
    F2 = L2.fraction_field()
    A, r, C, S = F2.gens()
    D2 = make_D(F2, {'A': 0, 'r': -A ** 2 * S / r, 'C': -2 * S, 'S': 2 * C})
    r1 = D2(r)
    r2 = D2(r1)
    k2 = (r ** 2 + 2 * r1 ** 2 - r * r2) ** 2 / (r ** 2 + r1 ** 2) ** 3
    check(vanishes(I2, (r ** 2 + r1 ** 2) * r ** 2 - A ** 4)
          and vanishes(I2, k2 - 9 * r ** 2 / A ** 4)
          and vanishes(I2, k2 * (r ** 2 + r1 ** 2) - 9),
          '4.2 ds/dphi = A^2/r, |k| = 3r/A^2, so |k| ds = 3 dphi: the '
          'integral of |k| is 3 pi (phi runs over two intervals of length '
          'pi/2)')
    # Bernoulli's parametrization; t -> t + pi is the reflection x -> -x
    L3 = PolynomialRing(QQ, 'A,c,s')
    I3 = L3.ideal(L3('c') ** 2 + L3('s') ** 2 - 1)
    F3 = L3.fraction_field()
    A, c, s = F3.gens()
    D3 = make_D(F3, {'A': 0, 'c': -s, 's': c})
    xb, yb = A * c / (1 + s ** 2), A * s * c / (1 + s ** 2)
    d1 = (D3(xb), D3(yb))
    d2 = (D3(d1[0]), D3(d1[1]))
    turn = (d1[0] * d2[1] - d1[1] * d2[0]) / (d1[0] ** 2 + d1[1] ** 2)
    num, den = turn.numerator(), turn.denominator()
    flip = {'c': -L3('c'), 's': -L3('s')}
    turn_shift = F3(num.subs(**flip)) / F3(den.subs(**flip))
    check(vanishes(I3, (xb ** 2 + yb ** 2) ** 2 - A ** 2 * (xb ** 2 - yb ** 2))
          and vanishes(I3, turn_shift + turn),
          '4.2 x = A cos t/(1 + sin^2 t), y = A sin t cos t/(1 + sin^2 t): '
          'k ds/dt changes sign under t -> t + pi, so the integral of k is 0')

    # г) r = a(1 + cos phi) = 2a cos^2(phi/2); c, s = cos, sin of phi/2
    R, I, F = trig_field('a')
    a, c, s, p = F.gens()
    D = make_D(F, {'a': 0, 'c': -s / 2, 's': c / 2})
    rr = a * (1 + c ** 2 - s ** 2)
    r1 = D(rr)
    r2 = D(r1)
    k2 = (rr ** 2 + 2 * r1 ** 2 - rr * r2) ** 2 / (rr ** 2 + r1 ** 2) ** 3
    check(vanishes(I, k2 - 9 / (16 * a ** 2 * c ** 2)),
          '4.1 г) cardioid: k = 3/(4a|cos(phi/2)|)')
    Fp = PolynomialRing(QQ, 'a,phi').fraction_field()
    a, ph = Fp.gens()
    rr, r1, r2 = a * ph, a, 0
    check((rr ** 2 + 2 * r1 ** 2 - rr * r2) ** 2 / (rr ** 2 + r1 ** 2) ** 3
          == (2 + ph ** 2) ** 2 / (a ** 2 * (1 + ph ** 2) ** 3),
          '4.1 д) r = a phi: k = (2 + phi^2)/(a(1 + phi^2)^(3/2))')
    R, I, F = trig_field('a')
    a, c, s, p = F.gens()
    D = make_D(F, {'a': 0, 'c': -s, 's': c})
    r = (a * c ** 3, a * s ** 3)
    d1 = (D(r[0]), D(r[1]))
    d2 = (D(d1[0]), D(d1[1]))
    check(vanishes(I, plane_k2(d1, d2) - 1 / (9 * a ** 2 * s ** 2 * c ** 2)),
          '4.1 е) astroid: k = 1/(3a|sin t cos t|)')
    # ж) cycloid: x' = a(1 - cos t), y' = a sin t; c, s of t/2
    D = make_D(F, {'a': 0, 'c': -s / 2, 's': c / 2})
    d1 = (a * (1 - (c ** 2 - s ** 2)), a * 2 * c * s)
    d2 = (D(d1[0]), D(d1[1]))
    check(vanishes(I, plane_k2(d1, d2) - 1 / (16 * a ** 2 * s ** 2)),
          '4.1 ж) cycloid: k = 1/(4a|sin(t/2)|)')

    Fe = PolynomialRing(QQ, 'a,b').fraction_field()
    a, b = Fe.gens()
    check(plane_k2((0, b), (-a, 0)) == (a / b ** 2) ** 2
          and plane_k2((-a, 0), (0, -b)) == (b / a ** 2) ** 2,
          '4.3 ellipse (a cos t, b sin t): k = a/b^2 at (a, 0), b/a^2 at '
          '(0, b)')

    J = PolynomialRing(QQ, 'Fx,Fy,Fxx,Fxy,Fyy').fraction_field()
    Fx, Fy, Fxx, Fxy, Fyy = J.gens()
    y1 = -Fx / Fy
    y2 = -(Fxx + 2 * Fxy * y1 + Fyy * y1 ** 2) / Fy
    check(y2 ** 2 / (1 + y1 ** 2) ** 3
          == (Fx ** 2 * Fyy - 2 * Fx * Fy * Fxy + Fy ** 2 * Fxx) ** 2
          / (Fx ** 2 + Fy ** 2) ** 3,
          '4.4 k = |F_x^2 F_yy - 2 F_x F_y F_xy + F_y^2 F_xx|/(F_x^2 + '
          'F_y^2)^(3/2)')
    K = PolynomialRing(QQ, 'P,Q,Px,Py,Qx,Qy').fraction_field()
    P, Q, Px, Py, Qx, Qy = K.gens()
    # along a solution: x' = Q, y' = -P (so P dx + Q dy = 0)
    xd2 = Qx * Q + Qy * (-P)
    yd2 = -(Px * Q + Py * (-P))
    check((Q * yd2 - (-P) * xd2)
          == P * (Q * Qx - P * Qy) + Q * (P * Py - Q * Px),
          '4.5 the numerator P(Q Q_x - P Q_y) + Q(P P_y - Q P_x), '
          'denominator (P^2 + Q^2)^(3/2)')


# ---------------------------------------------------------------------------
# 4.7-4.9: natural parameters.

def natural_parameters():
    a, b, s, t = var('a b s t')
    assume(a > 0, b > 0)
    w = sqrt(a ** 2 + b ** 2)
    r = [a * cos(s / w), a * sin(s / w), b * s / w]
    check(zero_pos(sum(diff(e, s) ** 2 for e in r) - 1),
          '4.7 the printed r(s) has |dr/ds| = 1')
    rt = [a * cos(t), a * sin(t), b * t]
    check(all(zero(e.subs(s=w * t) - f) for e, f in zip(r, rt)),
          '4.7 r(s(t)) = (a cos t, a sin t, b t) with s = t sqrt(a^2 + b^2)')
    forget()
    assume(s > -sqrt(3), t > -10)
    q = (s + sqrt(3)) / sqrt(3)
    r = [q * cos(ln(q)), q * sin(ln(q)), q]
    check(zero_pos(sum(diff(e, s) ** 2 for e in r) - 1),
          '4.8 the printed r(s) has |dr/ds| = 1')
    st = sqrt(3) * (exp(t) - 1)
    rt = [exp(t) * cos(t), exp(t) * sin(t), exp(t)]
    check(all(zero_pos(e.subs(s=st) - f) for e, f in zip(r, rt)),
          '4.8 r(s(t)) = (e^t cos t, e^t sin t, e^t), s = sqrt 3 (e^t - 1)')
    forget()
    r = [sqrt((2 + s ** 2) / 2), s / sqrt(2),
         ln(s / sqrt(2) + sqrt((2 + s ** 2) / 2))]
    check(zero_pos(sum(diff(e, s) ** 2 for e in r) - 1),
          '4.9 the printed r(s) has |dr/ds| = 1')
    st = sqrt(2) * (exp(t) - exp(-t)) / 2
    rt = [(exp(t) + exp(-t)) / 2, (exp(t) - exp(-t)) / 2, t]
    assume(t > 0)
    check(all(zero_pos(e.subs(s=st) - f) for e, f in zip(r, rt)),
          '4.9 r(s(t)) = (ch t, sh t, t), s = sqrt 2 sh t')
    forget()


# ---------------------------------------------------------------------------
# 4.10-4.16: curvature, torsion, frames.

def curvature_torsion():
    K = QuadraticField(2, 'r2')
    r2 = K.gen()
    F = PolynomialRing(K, 'p').fraction_field()
    p = F.gen()  # p = e^t
    D = make_D(F, {'p': p})
    d1 = (p, -1 / p, r2)
    d2 = tuple(D(e) for e in d1)
    d3 = tuple(D(e) for e in d2)
    k2, ka = k2_kappa(d1, d2, d3)
    E = p + 1 / p
    check(k2 == (r2 / E ** 2) ** 2 and ka == -r2 / E ** 2,
          '4.10 а) k = sqrt 2/(e^t + e^-t)^2, kappa = -sqrt 2/(e^t + e^-t)^2')
    Ft = PolynomialRing(QQ, 't').fraction_field()
    t = Ft.gen()
    d1 = (Ft(2), 1 / t, 2 * t)
    d2 = tuple(e.derivative(t) for e in d1)
    d3 = tuple(e.derivative(t) for e in d2)
    k2, ka = k2_kappa(d1, d2, d3)
    check(k2 == (2 * t / (1 + 2 * t ** 2) ** 2) ** 2
          and ka == -2 * t / (1 + 2 * t ** 2) ** 2,
          '4.10 б) k = 2t/(1 + 2t^2)^2, kappa = -2t/(1 + 2t^2)^2 (t > 0)')
    R, I, Fc = trig_field('a')
    a, c, s, p = Fc.gens()
    D = make_D(Fc, {'a': 0, 'c': -s, 's': c, 'p': p})
    r = (p * s, p * c, p)
    d1 = tuple(D(e) for e in r)
    d2 = tuple(D(e) for e in d1)
    d3 = tuple(D(e) for e in d2)
    k2, ka = k2_kappa(d1, d2, d3)
    check(vanishes(I, k2 - 2 / (9 * p ** 2)) and vanishes(I, ka + 1 / (3 * p)),
          '4.10 в) k = sqrt 2/(3 e^t), kappa = -1/(3 e^t)')
    r = (3 * t - t ** 3, 3 * t ** 2, 3 * t + t ** 3)
    d1 = tuple(e.derivative(t) for e in r)
    d2 = tuple(e.derivative(t) for e in d1)
    d3 = tuple(e.derivative(t) for e in d2)
    k2, ka = k2_kappa(d1, d2, d3)
    check(k2 == (1 / (3 * (t ** 2 + 1) ** 2)) ** 2
          and ka == 1 / (3 * (t ** 2 + 1) ** 2),
          '4.10 г) k = kappa = 1/(3(t^2 + 1)^2)')
    r = (c ** 3, s ** 3, c ** 2 - s ** 2)
    d1 = tuple(D(e) for e in r)
    d2 = tuple(D(e) for e in d1)
    d3 = tuple(D(e) for e in d2)
    k2, ka = k2_kappa(d1, d2, d3)
    check(vanishes(I, k2 - 9 / (625 * s ** 2 * c ** 2))
          and vanishes(I, ka - 4 / (25 * s * c)),
          '4.10 д) k = 3/(25|sin t cos t|), kappa = 4/(25 sin t cos t)')


def implicit_curves():
    # 4.11 at M(1, 1, 1): x = 1 + u, y = 1 + w(u), z = 2x - y^2
    S = PowerSeriesRing(QQ, 'u', default_prec=8)
    u = S.gen()
    P = PolynomialRing(QQ, 'U,W')
    U, W = P.gens()
    Fp = (1 + U) ** 2 + (2 * (1 + U) - (1 + W) ** 2) ** 2 - (1 + W) ** 2 - 1
    FW = Fp.derivative(W)
    w = u
    for _ in range(6):
        w = w - Fp(u, w) / FW(u, w)
    check(Fp(u, w).valuation() >= 6,
          '4.11 the series solves the system to order 5')
    z = 2 * (1 + u) - (1 + w) ** 2
    y = 1 + w
    d1 = (QQ(1), y[1], z[1])
    d2 = (QQ(0), 2 * y[2], 2 * z[2])
    d3 = (QQ(0), 6 * y[3], 6 * z[3])
    check(z[0] == 1 and y[0] == 1 and d1 == (1, 1, 0),
          '4.11 the curve passes through M(1, 1, 1) with tangent (1, 1, 0)')
    k2, ka = k2_kappa(d1, d2, d3)
    check(k2 == QQ(1) / 6 and ka == 1, '4.11 k = 1/sqrt 6, kappa = 1')

    T = PowerSeriesRing(QQ, 'x', default_prec=8)
    x = T.gen()
    G = (x.sin() + x).reverse()      # y as a function of sin y + y
    y = G(x + x.sinh())
    H = (x + x.exp() - 1).reverse()  # z as a function of z + e^z - 1
    z = H(x + (1 + x).log())
    check((y.sin() + y - x - x.sinh()).valuation() >= 7
          and (z + z.exp() - 1 - x - (1 + x).log()).valuation() >= 7,
          '4.12 the series solve the system to order 6')
    d1 = (QQ(1), y[1], z[1])
    d2 = (QQ(0), 2 * y[2], 2 * z[2])
    d3 = (QQ(0), 6 * y[3], 6 * z[3])
    check(d1 == (1, 1, 1) and d2 == (0, 0, -1) and d3 == (0, 1, 2),
          '4.12 at M(0, 0, 0): y\' = 1, y\'\' = 0, y\'\'\' = 1, z\' = 1, '
          'z\'\' = -1, z\'\'\' = 2')
    k2, ka = k2_kappa(d1, d2, d3)
    check(k2 == QQ(6) / 81, '4.12 k = sqrt 6/9')
    # the formula of answer 4.13 gives the same torsion; kappa does not
    # change when the parameter is reversed, so its sign is determined
    w = d1[1] * d2[2] - d2[1] * d1[2]
    check(ka == QQ(1) / 2
          and ka == (d2[1] * d3[2] - d3[1] * d2[2])
          / (d2[1] ** 2 + d2[2] ** 2 + w ** 2),
          '4.12 corrected: kappa = 1/2 (also by the formula of 4.13)')
    refuted(ka == QQ(-1) / 2, '4.12 printed kappa = -1/2')


def frames():
    J = PolynomialRing(QQ, 'y1,y2,y3,z1,z2,z3').fraction_field()
    y1, y2, y3, z1, z2, z3 = J.gens()
    d1, d2, d3 = (J(1), y1, z1), (J(0), y2, z2), (J(0), y3, z3)
    W = y1 * z2 - y2 * z1
    N2 = y2 ** 2 + z2 ** 2 + W ** 2
    k2, ka = k2_kappa(d1, d2, d3)
    check(k2 == N2 / (1 + y1 ** 2 + z1 ** 2) ** 3
          and ka == (y2 * z3 - y3 * z2) / N2,
          '4.13 k = sqrt(y\'\'^2 + z\'\'^2 + (y\'z\'\' - y\'\'z\')^2)/(1 + '
          'y\'^2 + z\'^2)^(3/2), kappa = (y\'\'z\'\'\' - y\'\'\'z\'\')/(...)')
    bb = (W, -z2, y2)
    check(cross(d1, d2) == bb, '4.13 b is proportional to (y\'z\'\' - '
          'y\'\'z\', -z\'\', y\'\') = r\' x r\'\' (positive factor)')
    nn = (-z1 * z2 - y1 * y2, y2 - z1 * W, z2 + y1 * W)
    check(cross(bb, d1) == nn
          and dot(nn, nn) == (z1 * z2 + y1 * y2) ** 2 + (y2 - z1 * W) ** 2
          + (z2 + y1 * (y1 * z2 - z1 * y2)) ** 2,
          '4.13 n = b x v and its printed norm')

    Ft = PolynomialRing(QQ, 't').fraction_field()
    t = Ft.gen()
    r = (t ** 2, 1 - t, t ** 3)
    d1 = tuple(e.derivative(t) for e in r)
    d2 = tuple(e.derivative(t) for e in d1)
    d3 = tuple(e.derivative(t) for e in d2)
    vv = (2 * t, Ft(-1), 3 * t ** 2)
    bb = (-3 * t, -3 * t ** 2, Ft(1))
    nn = (1 - 9 * t ** 4, 2 * t + 9 * t ** 3, 3 * t + 6 * t ** 3)
    check(d1 == vv and dot(vv, vv) == 1 + 4 * t ** 2 + 9 * t ** 4,
          '4.14 v = (2t, -1, 3t^2)/sqrt(1 + 4t^2 + 9t^4)')
    check(cross(d1, d2) == tuple(2 * e for e in bb)
          and dot(bb, bb) == 1 + 9 * t ** 2 + 9 * t ** 4,
          '4.14 b = (-3t, -3t^2, 1)/sqrt(1 + 9t^2 + 9t^4)')
    check(cross(bb, vv) == nn, '4.14 n = b x v = (1 - 9t^4, 2t + 9t^3, '
          '3t + 6t^3)/|...|')
    k2, ka = k2_kappa(d1, d2, d3)
    check(k2 == 4 * (1 + 9 * t ** 2 + 9 * t ** 4)
          / (1 + 4 * t ** 2 + 9 * t ** 4) ** 3
          and ka == 3 / (1 + 9 * t ** 2 + 9 * t ** 4),
          '4.14 k = 2(1 + 9t^2 + 9t^4)^(1/2)/(1 + 4t^2 + 9t^4)^(3/2), '
          'kappa = 3/(1 + 9t^2 + 9t^4)')

    R, I, F = trig_field('a,h')
    a, h, c, s, p = F.gens()
    D = make_D(F, {'a': 0, 'h': 0, 'c': -s, 's': c})
    d1 = (-a * s, a * c, h)
    d2 = tuple(D(e) for e in d1)
    d3 = tuple(D(e) for e in d2)
    k2, ka = k2_kappa(d1, d2, d3)
    check(vanishes(I, k2 - (a / (a ** 2 + h ** 2)) ** 2)
          and vanishes(I, ka - h / (a ** 2 + h ** 2)),
          '4.15 а) k = a/(a^2 + h^2), kappa = h/(a^2 + h^2) (constant)')
    G = PolynomialRing(QQ, 'a,h').fraction_field()
    ga, gh = G.gens()
    tau = gh / (ga ** 2 + gh ** 2)
    check(tau.derivative(gh) == (ga ** 2 - gh ** 2) / (ga ** 2 + gh ** 2) ** 2,
          '4.15 б) d kappa/dh = (a^2 - h^2)/(a^2 + h^2)^2: maximum at h = a')
    vv = (-a * s, a * c, h)
    nn = (-c, -s, F(0))
    bb = (h * s, -h * c, a)
    check(all(vanishes(I, e - f) for e, f in zip(cross(vv, nn), bb))
          and vanishes(I, dot(nn, nn) - 1)
          and vanishes(I, dot(vv, vv) - (a ** 2 + h ** 2))
          and vanishes(I, dot(bb, bb) - (a ** 2 + h ** 2))
          and dot(vv, nn) == 0
          and vanishes(I, cross(d1, d2)[2] - a ** 2)
          and all(vanishes(I, e - a * f) for e, f in zip(cross(d1, d2), bb)),
          '4.15 в) v = (-a sin t, a cos t, h)/sqrt(a^2 + h^2), n = (-cos t, '
          '-sin t, 0), b = (h sin t, -h cos t, a)/sqrt(a^2 + h^2)')
    check(vanishes(I, d2[0] - a * nn[0]) and vanishes(I, d2[1] - a * nn[1]),
          '4.15 в) r\'\' = a n: n points to the axis')
    # 4.16: centre r + R n = ((a - R) cos t, (a - R) sin t, h t), R = 1/k
    Rk = (ga ** 2 + gh ** 2) / ga
    check((Rk - ga) ** 2 - ga ** 2
          == (gh ** 2 - ga ** 2) * (gh ** 2 + ga ** 2) / ga ** 2,
          '4.16 |a - R| = a iff h^2 = a^2, i.e. 2 pi a = 2 pi h (the pitch)')

    # 4.17 (no printed answer): y = k x^2/2 + c x^3 + d x^4 near the
    # tangent y = 0, the secant y = h = k tau^2/2, its ends x = tau w(tau)
    Fs = PolynomialRing(QQ, 'k,c,d').fraction_field()
    kk, cc, dd = Fs.gens()
    Ts = PowerSeriesRing(Fs, 'tau', default_prec=10)
    tau = Ts.gen()

    def end(w):
        for _ in range(8):
            g = kk * w ** 2 / 2 + cc * tau * w ** 3 + dd * tau ** 2 * w ** 4 \
                - kk / 2
            dg = kk * w + 3 * cc * tau * w ** 2 + 4 * dd * tau ** 2 * w ** 3
            w = w - g / dg
        return tau * w

    def prim(x):
        return kk * x ** 3 / 6 + cc * x ** 4 / 4 + dd * x ** 5 / 5
    xp, xm = end(Ts(1)), end(Ts(-1))
    hh = kk * tau ** 2 / 2
    area = hh * (xp - xm) - (prim(xp) - prim(xm))
    check(area.valuation() == 3
          and (area.shift(-3) ** 2 * 8 / kk ** 3)[0] == 32 / (9 * kk),
          '4.17 S = (2/3) k tau^3 + ..., lim S^2/h^3 = 32/(9k) (k > 0)')

    V = PolynomialRing(QQ, 'x1,x2,x3,y1,y2,y3,z1,z2,z3')
    g = V.gens()
    xv, yv, zv = g[0:3], g[3:6], g[6:9]

    def Ymat(y):
        return matrix(V, [[0, -y[2], y[1]], [y[2], 0, -y[0]],
                          [-y[1], y[0], 0]])
    check((Ymat(yv) * matrix(V, 3, 1, list(xv))).list()
          == list(cross(yv, xv)),
          '4.18 y x x = Y x with Y = (0, -y3, y2; y3, 0, -y1; -y2, y1, 0)')
    W = PolynomialRing(QQ, 'm1,m2,m3')
    m1, m2, m3 = W.gens()
    M = matrix(W, [[0, -m3, m2], [m3, 0, -m1], [-m2, m1, 0]])
    yM = (M[2, 1], M[0, 2], M[1, 0])
    check(Ymat(yv).transpose() == -Ymat(yv)
          and M.change_ring(V) == Ymat(tuple(V(e) for e in yM)),
          '4.18 Y is skew-symmetric; every skew matrix is Y for (m32, m13, '
          'm21)')
    jac = [sum(e) for e in zip(cross(xv, cross(yv, zv)),
                               cross(yv, cross(zv, xv)),
                               cross(zv, cross(xv, yv)))]
    check(jac == [0, 0, 0], '4.19 Jacobi identity')
    lhs = cross(cross(yv, zv), xv)
    rhs = [p_ - q_ for p_, q_ in zip(cross(yv, cross(zv, xv)),
                                     cross(zv, cross(yv, xv)))]
    check(list(lhs) == rhs,
          '4.19 (y x z) x x = y x (z x x) - z x (y x x)')
    check(Ymat(cross(yv, zv)) == Ymat(yv) * Ymat(zv) - Ymat(zv) * Ymat(yv),
          '4.19 the matrix of (y x z) x . is [Y, Z] = YZ - ZY')


# ---------------------------------------------------------------------------
# 4.21: natural equations.

def natural_equations():
    R, I, F = trig_field('a')
    a, c, s, p = F.gens()
    D = make_D(F, {'a': 0, 'c': -s, 's': c})
    # а) astroid, 0 <= t <= pi/2: |r'| = 3a s c >= 0
    d1 = (D(a * c ** 3), D(a * s ** 3))
    d2 = (D(d1[0]), D(d1[1]))
    sa = 3 * a * s ** 2 / 2
    Ra = 3 * a * s * c
    check(vanishes(I, d1[0] ** 2 + d1[1] ** 2 - D(sa) ** 2)
          and vanishes(I, D(sa) - 3 * a * s * c)
          and vanishes(I, plane_k2(d1, d2) - 1 / Ra ** 2),
          '4.21 а) s = (3a/2) sin^2 t, R = 3a sin t cos t on [0, pi/2]')
    check(vanishes(I, Ra ** 2 + 4 * sa ** 2 - 6 * a * sa),
          '4.21 а) R^2 + 4s^2 - 6as = 0')
    # б) y = x^(3/2), x = u^2, w = sqrt(1 + 9x/4)
    B = PolynomialRing(QQ, 'u,w')
    Ib = B.ideal(B('w') ** 2 - 1 - 9 * B('u') ** 2 / 4)
    Fb = B.fraction_field()
    u, w = Fb.gens()
    Db = make_D(Fb, {'u': 1, 'w': 9 * u / (4 * w)})
    y1, y2 = 3 * u / 2, 3 / (4 * u)  # dy/dx, d^2y/dx^2 at x = u^2
    sb = 8 * (w ** 3 - 1) / 27
    Rb2 = (1 + y1 ** 2) ** 3 / y2 ** 2
    check(vanishes(Ib, Db(sb) - 2 * u * w)
          and vanishes(Ib, (1 + y1 ** 2) - w ** 2),
          '4.21 б) s = (8/27)((1 + 9x/4)^(3/2) - 1): ds/dx = sqrt(1 + 9x/4)')
    check(vanishes(Ib, (27 * sb + 8) ** 2
                   - (4 + 9 * 36 * Rb2 / (27 * sb + 8) ** 2) ** 3),
          '4.21 б) (27s + 8)^2 = (4 + 9 * 36R^2/(27s + 8)^2)^3')
    # в) y = x^2, x >= 0
    x = var('x')
    assume(x >= 0)
    q = sqrt(1 + 4 * x ** 2)
    sv = x / 2 * q + ln(2 * x + q) / 4
    Rv = q ** 3 / 2
    check(zero_pos(diff(sv, x) - q), '4.21 в) s = (x/2) sqrt(1 + 4x^2) + '
          '(1/4) ln(2x + sqrt(1 + 4x^2)) is the arc from the vertex')
    cr = (2 * Rv) ** (QQ(1) / 3)
    sq = sqrt((4 * Rv ** 2) ** (QQ(1) / 3) - 1)
    check(zero_pos(cr - q) and zero_pos(sq - 2 * x),
          '4.21 в) cbrt(2R) = sqrt(1 + 4x^2), sqrt(cbrt(4R^2) - 1) = 2x')
    check(zero_pos(sq * cr / 4 + ln(sq + cr) / 4 - sv),
          '4.21 в) corrected: s = (1/4) sqrt(cbrt(4R^2) - 1) cbrt(2R) + '
          '(1/4) ln(...)')
    printed0 = (sq / 4 + cr + ln(sq + cr) / 4).subs(x=0)
    refuted(zero(printed0 - sv.subs(x=0)),
            '4.21 в) printed sum "... + cbrt(2R) + ...": at the vertex it '
            'gives 1, not 0')
    forget()
    # г) y = ln x, е) y = e^x
    assume(x > 0)
    qg = sqrt(1 + x ** 2)
    check(zero_pos(diff(qg + ln((qg - 1) / x), x) - sqrt(1 + 1 / x ** 2))
          and zero_pos((1 / x ** 2) / (1 + 1 / x ** 2) ** (QQ(3) / 2)
                       - x / (1 + x ** 2) ** (QQ(3) / 2)),
          '4.21 г) ds/dx = sqrt(1 + 1/x^2), k = x/(1 + x^2)^(3/2)')
    forget()
    qe = sqrt(1 + exp(2 * x))
    check(zero_pos(diff(qe + ln((qe - 1) / exp(x)), x) - qe)
          and zero_pos(exp(x) / (1 + exp(2 * x)) ** (QQ(3) / 2)
                       - diff(exp(x), x, 2)
                       / (1 + diff(exp(x), x) ** 2) ** (QQ(3) / 2)),
          '4.21 е) ds/dx = sqrt(1 + e^(2x)), k = e^x/(1 + e^(2x))^(3/2)')
    # д) catenary y = a ch(x/a): p = e^(x/a), s = a sh(x/a), R = y^2/a
    # (4.1 б))
    Fa = PolynomialRing(QQ, 'a,p').fraction_field()
    aa, pp = Fa.gens()
    Da = make_D(Fa, {'a': 0, 'p': pp / aa})
    yd = aa * (pp + 1 / pp) / 2
    sd = aa * (pp - 1 / pp) / 2
    Rd = yd ** 2 / aa
    check(Da(sd) ** 2 == 1 + Da(yd) ** 2 and Rd == aa + sd ** 2 / aa,
          '4.21 д) s = a sh(x/a) (ds/dx = sqrt(1 + y\'^2)), R = a + s^2/a')
    # ж) tractrix: x' = a cos^2 t/sin t, y' = a cos t; s = a ln sin t
    # x = a(ln tg(t/2) + cos t), y = a sin t; with u = t/2,
    # d/dt ln tg(t/2) = (1/2) d/du ln tg u
    u = var('u')
    check(zero((diff(ln(tan(u)), u) / 2 - 1 / sin(2 * u)).trig_expand()),
          '4.21 ж) (ln tg(t/2))\' = 1/sin t, so x\' = a cos^2 t/sin t')
    d1 = (a * c ** 2 / s, a * c)
    d2 = (D(d1[0]), D(d1[1]))
    Rz2 = 1 / plane_k2(d1, d2)
    check(vanishes(I, d1[0] ** 2 + d1[1] ** 2 - (a * c / s) ** 2)
          and vanishes(I, Rz2 - a ** 2 * c ** 2 / s ** 2),
          '4.21 ж) |r\'| = a cos t/sin t = d(a ln sin t)/dt, R = a ctg t '
          '(0 < t <= pi/2)')
    check(vanishes(I, Rz2 + a ** 2 - a ** 2 / s ** 2),
          '4.21 ж) R^2 + a^2 = a^2/sin^2 t = a^2 e^(-2s/a)')
    # з) cardioid, c, s of phi/2: |r'| = 2a cos(phi/2), s = 4a sin(phi/2)
    Dh = make_D(F, {'a': 0, 'c': -s / 2, 's': c / 2})
    rr = a * (1 + c ** 2 - s ** 2)
    check(vanishes(I, rr ** 2 + Dh(rr) ** 2 - (2 * a * c) ** 2)
          and vanishes(I, Dh(4 * a * s) - 2 * a * c),
          '4.21 з) s = 4a sin(phi/2) is the arc from phi = 0 (|phi| < pi)')
    check(vanishes(I, (4 * a * s) ** 2 + 9 * (4 * a * c / 3) ** 2
                   - 16 * a ** 2),
          '4.21 з) R = (4a/3) cos(phi/2) (4.1 г)), s^2 + 9R^2 = 16a^2 for '
          'all -pi < phi < pi')
    # и) involute: r' = (a t cos t, a t sin t), s = a t^2/2, R = a t
    Ft = PolynomialRing(QQ, 'a,t').fraction_field()
    at, t = Ft.gens()
    check((at * t) ** 2 == 2 * at * (at * t ** 2 / 2),
          '4.21 и) |r\'| = a t, s = a t^2/2, R = a t: R^2 = 2as')
    G = PolynomialRing(QQ, 'a,t,c,s')
    ga, gt, gc, gs = G.gens()
    Ig = G.ideal(gc ** 2 + gs ** 2 - 1)
    Fg = G.fraction_field()
    a2, t2, c2, s2 = Fg.gens()
    Dg = make_D(Fg, {'a': 0, 't': 1, 'c': -s2, 's': c2})
    rI = (a2 * (c2 + t2 * s2), a2 * (s2 - t2 * c2))
    d1 = (Dg(rI[0]), Dg(rI[1]))
    d2 = (Dg(d1[0]), Dg(d1[1]))
    check(vanishes(Ig, d1[0] - a2 * t2 * c2) and vanishes(Ig, d1[1]
                                                          - a2 * t2 * s2)
          and vanishes(Ig, plane_k2(d1, d2) - 1 / (a2 * t2) ** 2),
          '4.21 и) the involute has r\' = a t (cos t, sin t), k = 1/(a t)')
    # к) cycloid, c, s of t/2: |r'| = 2a sin(t/2) on [0, 2 pi]
    sk = 4 * a * (1 - c)
    Rk = 4 * a * s
    d1 = (a * (1 - (c ** 2 - s ** 2)), a * 2 * s * c)
    check(vanishes(I, d1[0] ** 2 + d1[1] ** 2 - (2 * a * s) ** 2)
          and vanishes(I, Dh(sk) - 2 * a * s)
          and vanishes(I, Rk ** 2 + sk ** 2 - 8 * a * sk),
          '4.21 к) s = 4a(1 - cos(t/2)), R = 4a sin(t/2): R^2 + s^2 - 8as = 0')


def from_natural_equations():
    # а) r = C e^(a phi): E = r, r' = a E, r'' = a^2 E; w = sqrt(1 + a^2)
    B = PolynomialRing(QQ, 'a,E,w')
    Ib = B.ideal(B('w') ** 2 - 1 - B('a') ** 2)
    Fb = B.fraction_field()
    a, E, w = Fb.gens()
    Db = make_D(Fb, {'a': 0, 'w': 0, 'E': a * E})
    k2 = (E ** 2 + 2 * (a * E) ** 2 - E * a ** 2 * E) ** 2 \
        / (E ** 2 + (a * E) ** 2) ** 3
    sA = E * w / a
    check(vanishes(Ib, Db(sA) ** 2 - (E ** 2 + (a * E) ** 2))
          and vanishes(Ib, 1 / k2 - (a * sA) ** 2),
          '4.22 а) r = C e^(a phi): s = r sqrt(1 + a^2)/a from the pole and '
          'R = a s for every C > 0')
    # а) with alpha = (ln s)/a and the integrals x, y taken from 0: the
    # point is (a s/w) (cos(alpha - th), sin(alpha - th)), tg th = 1/a, so
    # C = (a/w) e^(a arctg(1/a)); the printed C has arctg a instead
    a, s = var('a s')
    assume(a > 0, s > 0)
    L = ln(s) / a
    xs = a * s * (a * cos(L) + sin(L)) / (a ** 2 + 1)
    ys = a * s * (a * sin(L) - cos(L)) / (a ** 2 + 1)
    w = sqrt(a ** 2 + 1)
    cth, sth = a / w, 1 / w
    check(zero(diff(xs, s) - cos(L)) and zero(diff(ys, s) - sin(L))
          and zero_pos(xs - a * s / w * (cos(L) * cth + sin(L) * sth))
          and zero_pos(ys - a * s / w * (sin(L) * cth - cos(L) * sth)),
          '4.22 а) integrals from 0 give r = (a/sqrt(a^2 + 1)) '
          'e^(a arctg(1/a)) e^(a phi)')
    forget()
    # б)
    a, b, t = var('a b t')
    assume(a > 0, b > 0, a - b != 0)
    xb = a / 2 * (b / (a + b) * sin((a + b) * t / b)
                  + b / (a - b) * sin((a - b) * t / b))
    yb = a / 2 * (-b / (a + b) * cos((a + b) * t / b)
                  - b / (a - b) * cos((a - b) * t / b))
    al = a * t / b
    check(zero((diff(xb, t) - a * cos(al) * cos(t)).trig_reduce())
          and zero((diff(yb, t) - a * sin(al) * cos(t)).trig_reduce()),
          '4.22 б) x\' = a cos(at/b) cos t, y\' = a sin(at/b) cos t: '
          'ds/dt = a cos t, s = a sin t, angle alpha = at/b')
    check(zero(diff(al, t) / (a * cos(t)) - 1 / (b * cos(t)))
          and zero((a * sin(t)) ** 2 / a ** 2 + (b * cos(t)) ** 2 / b ** 2
                   - 1),
          '4.22 б) d alpha/ds = 1/(b cos t) = 1/R and s^2/a^2 + R^2/b^2 = 1')
    forget()
    # б) with a = b the printed formulas divide by zero; the same
    # derivatives (alpha = t) give the cycloid below
    xc, yc = a / 4 * (2 * t + sin(2 * t)), -a / 4 * cos(2 * t)
    check(zero((diff(xc, t) - a * cos(t) * cos(t)).trig_reduce())
          and zero((diff(yc, t) - a * sin(t) * cos(t)).trig_reduce()),
          '4.22 б) a = b: x = (a/4)(2t + sin 2t), y = -(a/4) cos 2t (a '
          'cycloid) has x\' = a cos^2 t, y\' = a sin t cos t')
    # в) clothoid
    s, a = var('s a')
    al = s ** 2 / (2 * a ** 2)
    check(zero(diff(al, s) * a ** 2 - s),
          '4.22 в) alpha = s^2/(2a^2): k = s/a^2, R s = a^2')
    # г) catenary x = a ln tg(pi/4 + t/2), y = a/cos t, 0 <= t < pi/2
    t, u = var('t u')
    assume(t > 0, t < pi / 2, a > 0)
    xg = a * ln(tan(pi / 4 + t / 2))
    yg = a / cos(t)
    # with t = 2u - pi/2 the half angle becomes u
    dx = a / cos(t)
    check(zero((diff(xg, t) - dx).subs(t=2 * u - pi / 2).trig_expand())
          and zero(diff(yg, t) - a * sin(t) / cos(t) ** 2),
          '4.22 г) x\' = a/cos t, y\' = a sin t/cos^2 t = (a/cos^2 t)'
          '(cos t, sin t): the tangent angle is t')
    sg = a * tan(t)
    check(zero(diff(sg, t) ** 2 - dx ** 2 - diff(yg, t) ** 2)
          and zero(diff(sg, t) - a / cos(t) ** 2),
          '4.22 г) s = a tg t, ds/dt = a/cos^2 t, R = ds/dt = a/cos^2 t')
    check(zero(a / cos(t) ** 2 - (a + sg ** 2 / a)),
          '4.22 г) R = a + s^2/a')
    refuted(cos(pi / 2) != 0,
            '4.22 г) printed range 0 <= t <= pi/2: at t = pi/2 cos t = 0, '
            'and y = a/cos t, s = a tg t are not defined')
    forget()


def problems_23_27():
    R, I, F = trig_field('g,Rc')
    g, Rc, c, s, p = F.gens()
    D = make_D(F, {'g': 0, 'Rc': 0, 'c': -s / 2, 's': c / 2})
    # x = R(t + pi + sin t), y = R - R cos t; c, s of t/2
    d1 = (Rc * (1 + c ** 2 - s ** 2), Rc * 2 * s * c)
    sa = 4 * Rc * s
    check(vanishes(I, d1[0] ** 2 + d1[1] ** 2 - D(sa) ** 2)
          and vanishes(I, D(sa) - 2 * Rc * c),
          '4.24 s = 4R sin(t/2) is the arc from the lowest point (|t| < pi)')
    yy = Rc - Rc * (c ** 2 - s ** 2)
    check(vanishes(I, yy - sa ** 2 / (8 * Rc)),
          '4.24 y = s^2/(8R): s\'\' = -g dy/ds = -(g/(4R)) s, period '
          '4 pi sqrt(R/g) for every amplitude')
    R2, I2, F2 = trig_field('C,k')
    C2, k2, c2, s2, p2 = F2.gens()
    D2 = make_D(F2, {'C': 0, 'k': 0, 'c': -s2, 's': c2, 'p': k2 * p2})
    r = (C2 * p2 * c2, C2 * p2 * s2)  # p = e^(k phi)
    d1 = (D2(r[0]), D2(r[1]))
    rv = dot(r, d1)
    check(vanishes(I2, rv ** 2 * (1 + k2 ** 2)
                   - k2 ** 2 * dot(r, r) * dot(d1, d1)),
          '4.25 r = C e^(k phi): cos^2 of the angle (r, r\') = k^2/(1 + k^2), '
          'ctg alpha = k')
    # 4.26: plane frame, <r, n> = Pn, <r, v> = Pv
    Fq = PolynomialRing(QQ, 'k0,k1,Pv,Pn').fraction_field()
    k0, k1, Pv, Pn = Fq.gens()
    Dq = make_D(Fq, {'k0': k1, 'Pv': 1 + k0 * Pn, 'Pn': -k0 * Pv})
    check(Dq(Pn) == -k0 * Pv and Dq(Pv ** 2 + Pn ** 2) == 2 * Pv,
          '4.26 dp/ds = -k <r, v> and d(l^2)/ds = 2<r, v>: dp/ds = -k l '
          'dl/ds')
    Fr, gr, rules = frenet_field(('P', 'Q', 'S'))
    k, x = gr['k0'], gr['x0']
    rules.update({'P': 1 + k * gr['Q'], 'Q': -k * gr['P'] + x * gr['S'],
                  'S': -x * gr['Q']})
    Dr = make_D(Fr, rules)
    Dv = frenet_dvec(Dr, k, x)
    pos = (gr['P'], gr['Q'], gr['S'])
    kr_n = (k * pos[0], k * pos[1] + 1, k * pos[2])
    check(Dv(kr_n) == (gr['k1'] * pos[0], gr['k1'] * pos[1],
                       gr['k1'] * pos[2] + x),
          '4.27 (k r + n)\' = k\' r + kappa b: the integral over a closed '
          'curve vanishes')


def osculating_circle():
    names = 'k0,k1,k2,k3,R0,A,Pv,Pn,Q0,Qv,Qn'
    F = PolynomialRing(QQ, names).fraction_field()
    k0, k1, k2, k3, R0, A, Pv, Pn, Q0, Qv, Qn = F.gens()
    D = make_D(F, {'k0': k1, 'k1': k2, 'k2': k3, 'R0': 0, 'A': 2 * Pv,
                   'Pv': k0 * Pn + 1, 'Pn': -k0 * Pv, 'Q0': Qv,
                   'Qv': k0 * Qn, 'Qn': -k0 * Qv})
    # A = <r - r0, r - r0>, P = <., r - r0>, Q = <n0, .>
    phi = A - 2 * R0 * Q0
    p1 = D(phi)
    p2 = D(p1)
    p3 = D(p2)
    p4 = D(p3)
    k, kd, kdd = k0, k1, k2
    check(p1 == 2 * Pv - 2 * R0 * Qv, '4.29 phi\'(s)')
    check(p2 == 2 + 2 * k * Pn - 2 * R0 * k * Qn, '4.29 phi\'\'(s)')
    check(p3 == 2 * kd * Pn - 2 * k ** 2 * Pv - 2 * R0 * kd * Qn
          + 2 * R0 * k ** 2 * Qv, '4.29 phi\'\'\'(s)')
    at0 = {A: 0, Pv: 0, Pn: 0, Q0: 0, Qv: 0, Qn: 1, R0: 1 / k0}
    check(p1.subs(at0) == 0 and p2.subs(at0) == 0
          and p3.subs(at0) == -2 * (1 / k0) * kd,
          '4.29 phi\'(s0) = phi\'\'(s0) = 0, phi\'\'\'(s0) = -2 R0 k\'(s0)')
    printed4 = (2 * kdd * Pn - 2 * k * kd * Pv - 4 * k * kd * Pv
                - 2 * k ** 3 * Pn - 2 * k ** 2 - 2 * R0 * kdd * Qn
                + 2 * R0 * k * kd * Qv + 4 * R0 * k * kd * Qv
                + 2 * R0 * k ** 3 * Qn)
    check(p4 == printed4, '4.30 corrected phi^(4)(s) (2 R0 k k\' <n0, v>)')
    refuted(p4 == printed4 - 2 * R0 * k * kd * Qv + 2 * R0 * k * kd * Qn,
            '4.30 printed "+ 2 R0 k k\' <n0, n>"')
    check(p3.subs(at0).subs({k1: 0}) == 0
          and p4.subs(at0) == -2 * (1 / k0) * kdd,
          '4.30 at a vertex (k\'(s0) = 0) phi\'\'\'(s0) = 0 and phi^(4)(s0) = '
          '-2k0^2 - 2 R0 k\'\'0 + 2 k0^2 = -2 R0 k\'\'0')


def angle_with_vector():
    al, R = var('al R')
    f = function('f')
    # а) R = f(alpha): x' = f cos, y' = f sin (parameter alpha)
    d1 = (f(al) * cos(al), f(al) * sin(al))
    d2 = (diff(d1[0], al), diff(d1[1], al))
    num = d1[0] * d2[1] - d1[1] * d2[0]
    check(zero(num - f(al) ** 2)
          and zero(d1[0] ** 2 + d1[1] ** 2 - f(al) ** 2),
          '4.31 а) k = f^2/|f|^3 = 1/f(alpha), tangent angle alpha')
    d1 = (R * diff(f(R), R) * cos(f(R)), R * diff(f(R), R) * sin(f(R)))
    d2 = (diff(d1[0], R), diff(d1[1], R))
    num = d1[0] * d2[1] - d1[1] * d2[0]
    gR = R * diff(f(R), R)
    check(zero(num - gR ** 2 * diff(f(R), R))
          and zero(d1[0] ** 2 + d1[1] ** 2 - gR ** 2),
          '4.31 б) ds = R f\'(R) dR and k = g^2 f\'/|g|^3 = 1/R '
          '(g = R f\' > 0)')
    d1 = (diff(f(al), al) * cos(al), diff(f(al), al) * sin(al))
    check(zero(d1[0] ** 2 + d1[1] ** 2 - diff(f(al), al) ** 2),
          '4.31 в) |dr/d alpha| = f\'(alpha) = ds/d alpha, angle alpha')
    sv = var('sv')
    d1 = (cos(f(sv)), sin(f(sv)))
    check(zero(d1[0] ** 2 + d1[1] ** 2 - 1),
          '4.31 г) unit speed, angle f(s)')


def viviani():
    R, I, F = trig_field('a')
    a, c, s, p = F.gens()
    D = make_D(F, {'a': 0, 'c': -s / 2, 's': c / 2})
    ct, st = c ** 2 - s ** 2, 2 * s * c  # cos t, sin t; c, s of t/2
    r = (a / 2 * (1 + ct), a / 2 * st, a * s)
    check(vanishes(I, dot(r, r) - a ** 2)
          and vanishes(I, (r[0] - a / 2) ** 2 + r[1] ** 2 - a ** 2 / 4),
          '4.32 r = (a/2 (1 + cos t), a/2 sin t, a sin(t/2)) on the sphere '
          'and the cylinder')
    d1 = tuple(D(e) for e in r)
    d2 = tuple(D(e) for e in d1)
    d3 = tuple(D(e) for e in d2)
    tv = (-st, ct, c)
    check(all(vanishes(I, e - a / 2 * f) for e, f in zip(d1, tv)),
          '4.32 tangent direction (-sin t, cos t, cos(t/2))')
    check(vanishes(I, dot(tv, tv) - (1 + c ** 2)),
          '4.32 v = (-sin t, cos t, cos(t/2))/sqrt(1 + cos^2(t/2))')
    check(vanishes(I, dot(r, tv)),
          '4.32 normal plane x sin t - y cos t - z cos(t/2) = 0 passes '
          'through r(t)')
    bv = ((2 + ct) * s, -(1 + ct) * c, F(2))
    cr = cross(d1, d2)
    check(all(vanishes(I, e - a ** 2 / 8 * f) for e, f in zip(cr, bv)),
          '4.32 r\' x r\'\' = (a^2/8)((2 + cos t) sin(t/2), -(1 + cos t) '
          'cos(t/2), 2): the binormal')
    check(vanishes(I, dot(bv, bv) - (13 + 3 * ct) / 2),
          '4.32 b = sqrt(2/(13 + 3 cos t)) ((2 + cos t) sin(t/2), -(1 + '
          'cos t) cos(t/2), 2)')
    # the printed b without the comma, read as the vector
    # sqrt(2/(13 + 3 cos t)) ((2 + cos t) sin(t/2) - (1 + cos t) cos(t/2), 2)
    pb = (2 + ct) * s - (1 + ct) * c
    refuted(vanishes(I, 2 * (pb ** 2 + 4) - (13 + 3 * ct)),
            '4.32 printed b without the comma is not a unit vector')
    nv = (-ct ** 2 - 6 * ct - 1, -st * (6 + ct), -2 * s)
    bxv = cross(bv, tv)
    check(all(vanishes(I, 2 * e - f) for e, f in zip(bxv, nv))
          and dot(nv, nv) == (ct ** 2 + 6 * ct + 1) ** 2
          + st ** 2 * (6 + ct) ** 2 + 4 * s ** 2,
          '4.32 n = b x v is a positive multiple of (-cos^2 t - 6 cos t - 1, '
          '-sin t (6 + cos t), -2 sin(t/2)) with the printed norm')
    pn = (2 * ct + (1 + ct) * c ** 2, (6 + ct) * st / 2, s)
    check(all(vanishes(I, 2 * e + f) for e, f in zip(pn, nv)),
          '4.32 principal normal line: direction -(2cos t + (1 + cos t) '
          'cos^2(t/2), (6 + cos t) sin t/2, sin(t/2))')
    osc = bv[0] * r[0] + bv[1] * r[1] + bv[2] * r[2] \
        - a / 2 * (5 + ct) * s
    check(vanishes(I, osc),
          '4.32 osculating plane x(2 + cos t) sin(t/2) - y(1 + cos t) '
          'cos(t/2) + 2z - a/2 (5 + cos t) sin(t/2) = 0 through r(t)')
    k2, ka = k2_kappa(d1, d2, d3)
    check(vanishes(I, k2 - (13 + 3 * ct) / (a ** 2 * 2 * (1 + c ** 2) ** 3)),
          '4.32 k = (1/a) sqrt((13 + 3 cos t)/(2(1 + cos^2(t/2))^3))')
    check(vanishes(I, ka - 12 * c / (a * (13 + 3 * ct))),
          '4.32 kappa = 12 cos(t/2)/(a(13 + 3 cos t))')
    # 4.33
    A, B, t = var('A B t')
    assume(A > 0, B > 0)
    x, y, z = sqrt(2 * A) * t, sqrt(2 * B) * t, t ** 2
    check(zero(x ** 2 - 2 * A * z) and zero(y ** 2 - 2 * B * z)
          and zero_pos(x * sqrt(B) - y * sqrt(A)),
          '4.33 (sqrt(2a) t, sqrt(2b) t, t^2) lies on both cylinders and in '
          'x sqrt b - y sqrt a = 0')
    check(zero_pos(x * sqrt(B) + (-y) * sqrt(A))
          and not zero_pos(x * sqrt(B) - (-y) * sqrt(A)),
          '4.33 the second branch (sqrt(2a) t, -sqrt(2b) t, t^2) lies in '
          'x sqrt b + y sqrt a = 0')
    forget()


def frenet_algebra():
    F, g, rules = frenet_field(('Bv', 'Bn', 'Bb', 'Ev', 'En', 'Eb', 'P', 'Q',
                                'S', 'C'))
    k, x = g['k0'], g['x0']
    k1, k2, x1 = g['k1'], g['k2'], g['x1']
    Bv, Bn, Bb = g['Bv'], g['Bn'], g['Bb']
    Ev, En, Eb = g['Ev'], g['En'], g['Eb']
    P, Q, S = g['P'], g['Q'], g['S']
    rules.update({'Bv': k * Bn, 'Bn': -k * Bv + x * Bb, 'Bb': -x * Bn,
                  'Ev': k * En, 'En': -k * Ev + x * Eb, 'Eb': -x * En,
                  'P': 1 + k * Q, 'Q': -k * P + x * S, 'S': -x * Q, 'C': 0})
    D = make_D(F, rules)
    Dv = frenet_dvec(D, k, x)
    v, n, b = (F(1), F(0), F(0)), (F(0), F(1), F(0)), (F(0), F(0), F(1))

    # 4.34: phi = <b0, r - r0>, phi' = <b0, v> = Bv
    p2 = D(Bv)
    p3 = D(p2)
    check(p2 == k * Bn and p3 == k1 * Bn + k * (-k * Bv + x * Bb),
          '4.34 phi\'\' = <b0, k n>, phi\'\'\' = <b0, k\' n + k(-k v + '
          'kappa b)>')
    at0 = {Bv: 0, Bn: 0, Bb: 1}
    check(p3.subs(at0) == k * x, '4.34 phi\'\'\'(s0) = k kappa != 0')
    refuted(p3 == k1 * Bn - k * (-k * Bv + x * Bb),
            '4.34 printed "k\' n - k(-k v + kappa b)"')
    refuted(p3.subs(at0) == -k * x, '4.34 printed phi\'\'\'(s0) = -k kappa')

    # 4.35: Y = r0 - r = Pv v + Pn n + Pb b, Y' = -v:
    # Pv' = -1 + k Pn, Pn' = -k Pv + kappa Pb, Pb' = -kappa Pn.
    # Pb = 0 for all s, then its derivatives vanish; k, kappa invertible.
    R = PolynomialRing(QQ, 'k,x,Pv,Pn,Pb,ik,ix')
    kk, xx, Pv, Pn, Pb, ik, ix = R.gens()
    rel = [Pb, -xx * Pn, -kk * Pv + xx * Pb, -1 + kk * Pn,
           kk * ik - 1, xx * ix - 1]
    check(R.one() in R.ideal(rel),
          '4.35 <b, r0 - r> = 0 and its derivatives (kappa <n, r0 - r> = 0, '
          '<v, r0 - r> = 0, <k n, r0 - r> = 1) are contradictory for '
          'k kappa != 0')

    # 4.36
    r2 = Dv(v)
    r3 = Dv(r2)
    check(r2 == (0, k, 0) and r3 == (-k ** 2, k1, k * x),
          '4.36 r\' = v, r\'\' = k n, r\'\'\' = -k^2 v + k\' n + k kappa b')
    # 4.37
    check(det3(v, b, Dv(b)) == x, '4.37 (v, b, b\') = kappa')
    # 4.38
    b1 = Dv(b)
    b2 = Dv(b1)
    b3 = Dv(b2)
    check(det3(b1, b2, b3) == x ** 5 * D(k / x),
          '4.38 (b\', b\'\', b\'\'\') = kappa^5 (k/kappa)\'')
    # 4.39
    v1 = Dv(v)
    v2 = Dv(v1)
    v3 = Dv(v2)
    pr = (-2 * k * k1 - k1 * k, -k ** 3 + k2 - k * x ** 2,
          k1 * x + k1 * x + k * x1)
    check(v3 == pr, '4.39 the printed v\'\'\' = -2kk\'v - k^3 n + k\'\'n + '
          'k\'(-kv + kappa b) + k\' kappa b + k kappa\' b - k kappa^2 n')
    check(det3(v1, v2, v3) == k ** 5 * D(x / k),
          '4.39 (v\', v\'\', v\'\'\') = k^5 (kappa/k)\'')

    # 4.40
    u = x / k
    Lam = (k ** 2 + x ** 2) / (k * D(u))
    check(D(En) == -k * Ev + x * Eb, '4.40 <e, n>\' = <e, -k v + kappa b>')
    # with <e, n> = C: E_v = (kappa/k) E_b; differentiate E_v - u E_b
    expr = D(Ev - u * Eb)
    check(expr == k * En - D(u) * Eb + u * x * En,
          '4.40 (<e, v> - (kappa/k)<e, b>)\' = <e, n> k - (kappa/k)\'<e, b> '
          '+ (kappa^2/k)<e, n>')
    Ebs = (k + u * x) * En / D(u)
    check(Ebs == En * Lam,
          '4.40 <e, b> = C (k^2 + kappa^2)/(k (kappa/k)\')')
    check((D(Eb - Lam * En)).subs({Eb: Lam * En, Ev: u * Lam * En})
          == -(x + D(Lam)) * En,
          '4.40 then (<e, b> - Lambda C)\' = -(kappa + Lambda\') C: '
          'Lambda\' + kappa = 0')
    rhs = (D(u) * Eb - u * x * En).subs({Eb: Lam * En})
    check(rhs == k * En,
          '4.40 with <e, b> = C Lambda: (kappa/k)\'<e, b> - (kappa^2/k)'
          '<e, n> = k C')
    refuted(rhs == 0, '4.40 printed "... = 0" at the end of the chain '
            '(it would give k C = 0)')
    e = (u * Lam, F(1), Lam)
    de = Dv(e)
    check(de == tuple((D(Lam) + x) * f for f in (u, F(0), F(1))),
          '4.40 e = (kappa/k) Lambda v + n + Lambda b has e\' = (Lambda\' + '
          'kappa)((kappa/k) v + b): constant iff the relation holds')
    # 4.41-4.44
    check(D(Ev) == k * En and D(En).subs({En: 0, Ev: 0}) == x * Eb,
          '4.41 <e, v> = 0 gives k<e, n> = 0, then kappa <e, b> = 0')
    check(D(Eb) == -x * En and D(En).subs({Eb: 0}) == -k * Ev,
          '4.42, 4.44 <e, b> = const gives kappa <e, n> = 0; then '
          '-k <e, v> = 0')
    check(Dv(b) == (0, -x, 0) and Dv(v) == (0, k, 0),
          '4.43 а), в) v\' = k n, b\' = -kappa n')
    check(D(S) == -x * Q and D(S).subs({x: 0}) == 0,
          '4.43 б) <r - r0, b>\' = <v, b> - kappa <r - r0, n> = 0 when '
          'kappa = 0 (b constant)')
    # 4.47, 4.48
    check(dot(Dv(v), Dv(v)) == k ** 2,
          '4.47 а) the tangent image: |dv/ds|^2 = k^2, d(s bar)/ds = k')
    check(dot(Dv(n), Dv(n)) == k ** 2 + x ** 2,
          '4.48 ds*/ds = |n\'| = sqrt(k^2 + kappa^2)')
    check(dot(Dv(b), Dv(b)) == x ** 2, '4.48 |b\'|^2 = kappa^2: |b\'| = '
          '|kappa|')
    refuted(dot(Dv(b), Dv(b)) == x ** 4,
            '4.48 printed |b\'| = |kappa^2| (it would give |b\'|^2 = '
            'kappa^4)')

    # 4.49, 4.51-4.54: Y = r - m has coordinates (P, Q, S)
    c0 = P ** 2 + Q ** 2 + S ** 2
    c1, c2, c3 = D(c0), D(D(c0)), D(D(D(c0)))
    check(c1 == 2 * P, '4.51 c\' = 2<v, r - m>')
    refuted(c1 == P, '4.51 printed c\' = <v, r - m>')
    check(c2 == 2 * k * Q + 2, '4.51 c\'\' = 2k<n, r - m> + 2')
    refuted(c2 == k * Q + 1, '4.51 printed c\'\' = k<n, r - m> + 1')
    check(c3 == 2 * (k1 * Q - k ** 2 * P + k * x * S),
          '4.51 c\'\'\' = 2<k\' n - k^2 v + k kappa b, r - m>')
    sol2 = {P: 0, Q: -1 / k}
    check(c1.subs(sol2) == 0 and c2.subs(sol2) == 0,
          '4.53 r(s0) - m = -(1/k) n - lambda b: c\' = c\'\' = 0, any '
          'lambda')
    Sx = k1 / (k ** 2 * x)
    sol3 = {P: 0, Q: -1 / k, S: Sx}
    check(c3.subs(sol3) == 0 and c3.subs({P: 0, Q: -1 / k}).derivative(S)
          == 2 * k * x,
          '4.54 c\'\'\' = 0 fixes <b, r - m> = k\'/(k^2 kappa) (k kappa != 0)')
    check(c0.subs(sol3) == 1 / k ** 2 + k1 ** 2 / (k ** 4 * x ** 2),
          '4.54 R*^2 = 1/k^2 + k\'^2/(k^4 kappa^2)')
    # 4.49: on a sphere P = 0, Q = -1/k, S = k'/(k^2 kappa) for all s
    check(D(Q).subs(sol3) == D(-1 / k),
          '4.49 <n, r - m> = -1/k is consistent with <b, r - m> = '
          'k\'/(k^2 kappa)')
    defect = D(S).subs(sol3) - D(Sx)
    check(defect == x / k - D(k1 / (x * k ** 2)),
          '4.49 <b, r - m>\' = kappa/k must equal (k\'/(kappa k^2))\': '
          'the relation')
    mvec = tuple(-e for e in (F(0), -1 / k, Sx))  # m - r
    dm = tuple(p + q for p, q in zip(v, Dv(mvec)))
    check(dm == (0, 0, defect),
          '4.49 m = r + (1/k) n - k\'/(k^2 kappa) b has m\' = (kappa/k - '
          '(k\'/(kappa k^2))\') b')
    # 4.52
    rho, sig = 1 / k, 1 / x
    Fq = rho ** 2 + (D(rho) * sig) ** 2
    check(D(Fq) == 2 * D(rho) * (rho + sig * D(D(rho) * sig)),
          '4.52 (rho^2 + (rho\' sigma)^2)\' = 2 rho\' (rho + sigma '
          '(rho\' sigma)\')')
    check(rho + sig * D(D(rho) * sig) == defect / x,
          '4.52 rho + sigma (rho\' sigma)\' = (1/kappa)(kappa/k - '
          '(k\'/(kappa k^2))\')')
    check(Fq == c0.subs(sol3),
          '4.52 with k\' != 0: the relation holds, the curve lies on the '
          'sphere of 4.49 and its radius^2 is rho^2 + (rho\' sigma)^2 = a^2')
    helix = {k: QQ(1) / 2, x: QQ(1) / 2, k1: 0, k2: 0, g['k3']: 0, x1: 0,
             g['x2']: 0}
    check(Fq.subs(helix) == 4 and defect.subs(helix) == 1,
          '4.52 the helix with k = kappa = 1/2: rho^2 + (rho\' sigma)^2 = 4 '
          'but kappa/k - (k\'/(kappa k^2))\' = 1 != 0')
    refuted(defect.subs(helix) == 0,
            '4.52 printed statement (without k\' != 0): the helix would be '
            'spherical')
    return D, Dv, g


def helix_counterexample():
    s = var('s')
    r = [cos(s / sqrt(2)), sin(s / sqrt(2)), s / sqrt(2)]
    d1 = [diff(e, s) for e in r]
    d2 = [diff(e, s) for e in d1]
    d3 = [diff(e, s) for e in d2]
    cr = [d1[1] * d2[2] - d1[2] * d2[1], d1[2] * d2[0] - d1[0] * d2[2],
          d1[0] * d2[1] - d1[1] * d2[0]]
    check(zero(sum(e ** 2 for e in d1) - 1)
          and zero(sum(e ** 2 for e in d2) - QQ(1) / 4)
          and zero(matrix([d1, d2, d3]).det() / sum(e ** 2 for e in cr)
                   - QQ(1) / 2),
          '4.52 (cos(s/sqrt 2), sin(s/sqrt 2), s/sqrt 2): natural parameter, '
          'k = kappa = 1/2')
    check(zero(r[2].subs(s=2 * pi * sqrt(2)) - 2 * pi)
          and zero(r[0].subs(s=2 * pi * sqrt(2)) - 1),
          '4.52 z grows without bound (r(2 pi n sqrt 2) = (1, 0, 2 pi n)): '
          'no sphere contains the helix')


def centres_of_curvature(D, Dv, g):
    k, x = g['k0'], g['x0']
    x1 = g['x1']
    const = {g['k1']: 0, g['k2']: 0, g['k3']: 0}
    rs = tuple(p_ + q_ for p_, q_ in zip((1, 0, 0), Dv((0, 1 / k, 0))))
    d1 = tuple(e.subs(const) for e in rs)
    check(d1 == (0, 0, x / k), '4.50 r*\' = v + (1/k)(-k v + kappa b) = '
          '(kappa/k) b')
    d2 = tuple(e.subs(const) for e in Dv(d1))
    check(d2 == (0, -x ** 2 / k, x1 / k),
          '4.50 r*\'\' = (kappa\'/k) b - (kappa^2/k) n')
    check(cross(d1, d2) == (x ** 3 / k ** 2, 0, 0),
          '4.50 [r*\', r*\'\'] = (kappa^3/k^2) v')
    d3 = tuple(e.subs(const) for e in Dv(d2))
    pr = (x ** 2 / k * k, -x1 * x / k - D(x ** 2 / k).subs(const),
          D(x1 / k).subs(const) - x ** 2 / k * x)
    check(d3 == pr, '4.50 the printed r*\'\'\'')
    mp = det3(d1, d2, d3)
    check(mp == x ** 5 / k ** 2, '4.50 (r*\', r*\'\', r*\'\'\') = '
          'kappa^5/k^2')
    refuted(mp == x ** 3 / k ** 2,
            '4.50 printed "= (kappa^3/k^2) v" as the value of the mixed '
            'product')
    c = cross(d1, d2)
    check(dot(c, c) / dot(d1, d1) ** 3 == k ** 2
          and mp / dot(c, c) == k ** 2 / x,
          '4.50 k* = k, kappa* = k^2/kappa')


def plane_functions():
    t, A = var('t A')
    f = function('f')
    r = [exp(t), 2 * exp(-t), f(t)]
    d1 = [diff(e, t) for e in r]
    d2 = [diff(e, t) for e in d1]
    d3 = [diff(e, t) for e in d2]
    m = matrix([d1, d2, d3]).det()
    check(zero(m - 4 * (diff(f(t), t, 3) - diff(f(t), t))),
          '4.45 а) (r\', r\'\', r\'\'\') = 4(f\'\'\' - f\')')
    check(zero(d1[0] * d2[1] - d1[1] * d2[0] - 4),
          '4.45 а) r\' x r\'\' has third component 4: never zero')
    C1, C2, C3 = var('C1 C2 C3')
    sol = C1 * exp(t) + C2 * exp(-t) + C3
    check(zero(diff(sol, t, 3) - diff(sol, t)),
          '4.45 а) f = C1 e^t + C2 e^-t + C3')
    pr = exp(6 * t)
    refuted(zero(diff(pr, t, 3) - diff(pr, t)),
            '4.45 а) printed C1 e^(6t)')
    r = [A * cos(t), A * sin(t), f(t)]
    d1 = [diff(e, t) for e in r]
    d2 = [diff(e, t) for e in d1]
    d3 = [diff(e, t) for e in d2]
    m = matrix([d1, d2, d3]).det()
    check(zero(m - A ** 2 * (diff(f(t), t, 3) + diff(f(t), t)))
          and zero(d1[0] * d2[1] - d1[1] * d2[0] - A ** 2),
          '4.45 б) (r\', r\'\', r\'\'\') = a^2(f\'\'\' + f\'), '
          '[r\', r\'\'] != 0')
    sol = C1 * sin(t) + C2 * cos(t) + C3
    check(zero(diff(sol, t, 3) + diff(sol, t)),
          '4.45 б) f = C1 sin t + C2 cos t + C3')
    Ft = PolynomialRing(QQ, 't').fraction_field()
    tt = Ft.gen()
    x, y, z = (1 + tt) / (1 - tt), 1 / (1 - tt ** 2), 1 / (1 + tt)
    check(x - 4 * y + 2 * z + 1 == 0,
          '4.46 а) the curve lies in x - 4y + 2z + 1 = 0')
    G = PolynomialRing(QQ, 'a1,a2,a3,b1,b2,b3,c1,c2,c3,t')
    a1, a2, a3, b1, b2, b3, c1, c2, c3, T = G.gens()
    av, bv, cv = (a1, a2, a3), (b1, b2, b3), (c1, c2, c3)
    rq = [ai * T ** 2 + bi * T + ci for ai, bi, ci in zip(av, bv, cv)]
    check(det3([e - ci for e, ci in zip(rq, cv)], av, bv) == 0,
          '4.46 б) the curve lies in the plane through c spanned by a, b')


def main():
    plane_curvatures()
    natural_parameters()
    curvature_torsion()
    implicit_curves()
    frames()
    natural_equations()
    from_natural_equations()
    problems_23_27()
    osculating_circle()
    angle_with_vector()
    viviani()
    D, Dv, g = frenet_algebra()
    helix_counterexample()
    centres_of_curvature(D, Dv, g)
    plane_functions()
    print('ok section-04: %d checks' % COUNT[0])


if __name__ == '__main__':
    main()
