r"""Exact checks of § 17 "Curves and surfaces: equations and
parametrizations" and its answers (Sage).

Run: sage -python checks/sage/section-17.py (plain asserts; do not use -O).
The last line of the output is "ok section-17: N checks".

Book: A. S. Mishchenko, Yu. P. Solov'ev, A. T. Fomenko, Sbornik zadach po
differentsial'noi geometrii i topologii, 2nd ed., Fizmatlit, 2004: § 17,
pp. 110-122 (problems 17.1-17.101), answers pp. 314-327.  Pages are the
printed pages.  The expected values are the book's, written below as
literals read off the printed pages; our Typst source is not parsed.  Where
the book is wrong, the printed reading is kept as a refuted check (function
`refuted`: the printed reading must fail) next to the corrected one.

Conventions.  cos, sin of an angle are variables c, s modulo the prime
ideal c^2 + s^2 = 1 (with d/dt c = -s, d/dt s = c); tg(phi/2) is a
variable t with d/dphi t = (1 + t^2)/2; e^u is a variable p with
d/du p = p; a square root is a variable W modulo W^2 = (radicand).  Every
identity is then one of rational functions over QQ, tested by reduction of
the numerator modulo the ideal.  The envelope of a family F(X, alpha) = 0
is computed from F = dF/dalpha = 0 (and the edge of regression from
d^2F/dalpha^2 = 0 as well); for families linear in the point X these are
linear systems solved exactly.  [r] is r turned by +pi/2:
[(x, y)] = (-y, x) (the book's note before answer 17.15), so
<[p], q> = p_x q_y - p_y q_x.  The bars |r1' x r2'|, |r' x r''|,
|r1' x (r2 - r1)| of answers 17.15-17.17, 17.31 are read, as in answer
2.9, as the signed coordinate of the plane vector product, i.e. as the
determinant x1' y2' - x2' y1' that the same answers write in
coordinates; a modulus would make the vector formulas wrong for a
negative determinant (shown below).  Formulas of the Frenet apparatus are
checked in a differential field (k, k', ... and kappa, kappa', ... are
variables k0, k1, ... and x0, x1, ...; the book's b' = -kappa n); a vector
is a triple of coefficients in the frame (v, n, b), and the coefficients
w_v, w_n, w_b of r - rho(s) for a fixed point r have the derivatives
-1 + k w_n, -k w_v + kappa w_b, -kappa w_n.  Generic vectors are triples
of independent variables.  Integrals and limits are taken in the symbolic
ring under stated assumptions.

What is checked (answer pages in brackets):

  * 17.1 а) [314]: x = t^2, y = t^3 has r'(0) = 0; r' = t (2, 3t), so the
    direction turns by pi (б)).  17.3 а) [314]: the corrected example
    x = t|t|^(n-1)/ln(1/t^2), y = |t|^n/ln(1/t^2) is the graph y = |x| for
    every n; the printed x = t^n/ln(1/t^2) is even for even n (then the
    curve is only the ray y = x >= 0: refuted); for n = 1, ..., 4 the k-th
    derivatives of t^n/ln(1/t^2) tend to 0 at t = 0+ for k <= n, and
    t ln^2 t times the (n+1)-st tends to n!/2 != 0 (C^n, not C^(n+1)).
    17.4 [314] on samples (k, n): б) k odd, n = km: r = (s, s^m), s = t^k;
    а) k odd, k not dividing n: the graph (s, s^(n/k)) is C^q, not
    C^(q+1), q = [n/k]; в) k even: r(-t) = (x(t), (-1)^n y(t)), two
    branches touching Ox (n odd) or one arc traced twice (n even).
  * 17.6 [314]: the parametrization lies on the lemniscate and is regular
    (the ideal of the zeros of r' is the unit ideal).  17.7 [315]: phi ->
    phi + pi reflects the curve in Oy and changes the sign of the curvature
    density, so the turning number is 0 (a simple closed curve has +-1).
  * 17.8 [315]: а) PN = y y' = a on y^2 = 2ax - 2C; б) PT = -y/y' = a on
    y = C e^(-x/a); в) MN^2 = a^2 on (x - C)^2 + y^2 = a^2.  17.9: the
    tractrix x = a(ln tg(phi/2) + cos phi) + C, y = a sin phi (dx and dy as
    printed, MT = a); the corrected explicit form (y under the roots) has
    dx/dy = -sqrt(a^2 - y^2)/y, MT = a, and is the branch C = 0,
    pi/2 <= phi < pi; the printed form (x under the roots) contains no y
    (refuted).  Fig. 72: x = a(t - th t), y = a/ch t is this tractrix
    (C = 0, tg(phi/2) = e^t) with tangent foot (at, 0).  17.10: the
    construction gives y = a^3/(x^2 + a^2), x = a ctg t, y = a sin^2 t;
    fig. 73 is built by the same construction.
  * 17.12, 17.15-17.17 [315-317]: rigid rod (<r2 - r1, r2' - r1'> = 0):
    the equal projections; the fixed centrode (vector and coordinate forms;
    the printed minus in eta refuted); the moving centrode (both printed
    forms, also the use of <r2 - r1, r1'> for <r2 - r1, r2'>); 17.17:
    a' = s[a], s = 1/lambda, [a'] = -(1/lambda) a, R' = (1/lambda)[r]
    (printed "- eta lambda a" and "[r] = lambda r1' - xi[a] - eta a"
    refuted).
  * 17.19, 17.20 (problems): the astroid's tangent segment between the
    axes has length a (also fig. 75); the cardioids are orthogonal at
    (0, +-a).
  * 17.21-17.32 [317-318]: the envelopes: (a/sqrt 2, b/sqrt 2)-ellipse;
    xy = +-s/2; y = ax^2 + (9as^2/16)^(1/3) (segment area a d^3/6); the
    excircle (x - l/cos(alpha/2))^2 + y^2 = (l tg(alpha/2))^2; x^2/a^2 +
    y^2/(2a^2) = 1; the astroid (l cos^3 v, l sin^3 v); the nephroid of
    17.27 (an epicycloid: its cusps are its points nearest the centre;
    the printed "гипоциклоида" refuted); 17.28 xy = +-c/(2 pi) (the printed
    +-(1/2) sqrt c refuted); (x - c)^2 + y^2 = 4a^2; r +- a[r']/|r'|; the
    evolute (vector and coordinate forms); 17.32 the cardioid with cusp at
    (-a/3, 0) through the source (a, 0).
  * 17.33-17.40 [318-319]: tangent lines and normal planes; 17.36 the
    determinant formulas; arc lengths 5at, 8a sqrt 2, 9a, 10 and the four
    cusps of 17.40.  17.42: the envelope condition and point.
  * 17.46-17.65 [319-323]: the tube (radius a; the printed form without a
    refuted); 17.48 the principal normal of the helix and the right
    helicoid; 17.49: the principal-normal surface rho + lambda n (the
    printed lambda(n cos phi + b sin phi) is a surface of normals: refuted);
    17.50 the surface and its quartic; 17.52, 17.53 the conoids; 17.54 the
    circles, the elliptic cylinder of case 1, the corrected second surface
    on the printed quartic (printed "+ lambda" and the printed parallelism
    in case 2 refuted), the quartic irreducible; 17.55, 17.56 the implicit
    equations; 17.57, 17.58, 17.59, 17.60 the generators; 17.61 the
    corrected solution (the printed direction (u, 1, 1) and the printed
    final line refuted: at phi = pi/2 it meets y = 0 at (0, 0, 1/2)); 17.62
    rho + u rho'; 17.63 the cone; 17.64 the screw motion; 17.65 the normals
    of the tube meet the curve orthogonally.
  * 17.67-17.78 [323-324]: 9a^3/2; the tangent plane and the sum a^6;
    17.69 the section of the conoid (u = u1 cos(v + v1)/cos 2v1 and its
    circular projection); 17.70, 17.71, 17.72 the tangent planes;
    17.73-17.75 in the Frenet frame (printed forms of 17.74 refuted);
    17.77 the identity behind the functional determinant; 17.78 (problem)
    (rho' x a) x (a' x a) = -(rho', a, a') a.
  * 17.80-17.101 [324-327]: 17.80 [120, 324]: the printed family
    alpha^2(x^2/a^2 + y^2/b^2) + z^2/c^2 = 1 has no envelope surface
    (refuted); the corrected family alpha^2(x^2/a^2 + y^2/b^2) +
    z^2/(alpha^2 c^2) = 1 has the corrected envelope 4z^2(...) = c^2 (the
    printed right side 1 refuted) and no real edge of regression; 17.81,
    17.82 (edge at the origin), 17.83 (parameter sqrt(p^2 + q^2)); 17.84,
    17.85 in the frame; 17.86 the torus and its edge (printed family
    refuted); 17.87 the resultant (corrected polynomial, the printed one
    refuted), the edge
    equations and its parametrization; 17.88-17.92; 17.93 (printed
    derivations refuted), 17.94 (the edge is the centre of the osculating
    sphere), 17.95 (Cramer's rule); 17.96 the family touches both
    parabolas; 17.97 the normal and the edge; 17.98 (problem) developable;
    17.99 the constant angle, the characteristics, the corrected edge
    (printed refuted); 17.100; 17.101 the family touches both circles and
    meets x = 0 in Z^2 - Y^2 = a^2 b^2/(a^2 - b^2).

What these checks do NOT establish.  The proofs of 17.1 б), в), 17.2,
17.5, 17.11, 17.13, 17.14, 17.66, 17.76, 17.79 and the regular homotopy
invariance of the turning number used in 17.7 (Whitney-Graustein) are not
checked; 17.18 and 17.41 have no printed answer; the answers 17.43-17.45,
17.47, 17.51 are the definitions written as formulas.  17.3 is checked
for n = 1, ..., 4 only, the limits at t = 0- following by parity.  17.4
is checked on the sample pairs (k, n) only and for the parametrizations
named there: that no other regular parametrization is analytic (а)) or
regular (в)) is not shown.  An envelope point found from F = F_alpha = 0
is shown to lie on the printed envelope; that the printed curve or
surface contains no other points is not shown where the printed answer is
an implicit equation.  17.80: the correction of the problem is the
minimal one that matches the printed answer; that the authors meant this
family is not established.  Fig. 76 (the conoid) is drawn from data and
is not checked here.  Nothing here compares our text with the printed
book.
"""
from sage.all import (
    QQ, SR, PolynomialRing, assume, diff, factorial, forget, integrate, limit,
    log, matrix, pi, sin, cos, sqrt, var, vector,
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


def ring(names, rels=None):
    """Polynomial ring QQ[names], the ideal of rels(gens) and the fraction
    field with its generators by name."""
    R = PolynomialRing(QQ, names)
    g = dict(zip(R.variable_names(), R.gens()))
    I = R.ideal(rels(g) if rels else [R(0)])
    F = R.fraction_field()
    G = dict(zip(R.variable_names(), F.gens()))
    return I, F, G


def vanishes(I, f):
    """The numerator of f lies in the ideal I."""
    F = I.ring().fraction_field()
    return I.reduce(F(f).numerator()) == 0


def all_vanish(I, fs):
    return all(vanishes(I, f) for f in fs)


def make_D(F, rules):
    """The derivation of F with D(g) = rules[name of g] (0 if absent)."""
    gens = F.gens()

    def D(f):
        f = F(f)
        res = F(0)
        for g in gens:
            r = rules.get(str(g), 0)
            if r == 0:
                continue
            df = f.derivative(g)
            if df != 0:
                res += df * r
        return res
    return D


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def cross(a, b):
    return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2],
            a[0] * b[1] - a[1] * b[0])


def det3(a, b, c):
    return matrix([list(a), list(b), list(c)]).det()


def det2(p, q):
    return p[0] * q[1] - p[1] * q[0]


def rot(q):
    """[q]: q turned by +pi/2."""
    return (-q[1], q[0])


def add(*vs):
    return tuple(sum(c) for c in zip(*vs))


def mul(k, v):
    return tuple(k * c for c in v)


def sub(a, b):
    return tuple(x - y for x, y in zip(a, b))


def solve_linear(F, rows, rhs):
    return list(matrix(F, rows).solve_right(vector(F, rhs)))


def line_envelope(F, D, A, B, C):
    """The envelope point of the lines A X + B Y + C = 0."""
    return solve_linear(F, [[A, B], [D(A), D(B)]], [-C, -D(C)])


def plane_edge(F, D, N, C):
    """The point of the edge of regression of the planes <N, X> + C = 0."""
    N1 = [D(x) for x in N]
    N2 = [D(x) for x in N1]
    return solve_linear(F, [list(N), N1, N2], [-C, -D(C), -D(D(C))])


def subst(F, f, mapping):
    """Substitute generators of F (by name) in the fraction f."""
    f = F(f)
    num, den = f.numerator(), f.denominator()
    R = num.parent()
    images = [mapping.get(str(g), F(g)) for g in R.gens()]
    return num(*images) / den(*images)


def frenet_field(extra=()):
    names = ['k%d' % i for i in range(5)] + ['x%d' % i for i in range(5)]
    names += list(extra)
    F = PolynomialRing(QQ, names).fraction_field()
    g = dict(zip(names, F.gens()))
    rules = {}
    for i in range(4):
        rules['k%d' % i] = g['k%d' % (i + 1)]
        rules['x%d' % i] = g['x%d' % (i + 1)]
    return F, g, rules


def frenet_dvec(D, k, x):
    """d/ds of the vector with frame coefficients (cv, cn, cb)."""
    def Dv(c):
        cv, cn, cb = c
        return (D(cv) - k * cn, D(cn) + k * cv - x * cb, D(cb) + x * cn)
    return Dv


# ---------------------------------------------------------------------------
# 17.1-17.10: plane curves.

def analytic_examples():
    R = PolynomialRing(QQ, 't')
    t = R.gen()
    x, y = t ** 2, t ** 3
    dx, dy = x.derivative(), y.derivative()
    check(dx(0) == 0 and dy(0) == 0, "17.1 а) x = t^2, y = t^3: r'(0) = 0")
    check(dx == t * 2 and dy == t * (3 * t),
          "17.1 б) r'(t) = t w(t), w(0) = (2, 0): the direction of r' jumps "
          'by pi at t = 0')

    # 17.3 а)
    t = var('t')
    L = log(1 / t ** 2)
    xp = t ** 2 / L
    check((xp.subs(t=-t) - xp).simplify_full() == 0,
          '17.3 а) printed x = t^n/ln(1/t^2), n = 2: x is even')
    refuted(bool(xp.subs(t=-SR(1) / 2) < 0),
            '17.3 а) printed x = t^n/ln(1/t^2) takes negative values for '
            'n = 2 (it does not: the curve is the ray y = x >= 0)')
    for n in range(1, 5):
        xc = t * abs(t) ** (n - 1) / L
        yc = abs(t) ** n / L
        check((xc.subs(t=-t) + xc).simplify_full() == 0
              and (yc.subs(t=-t) - yc).simplify_full() == 0,
              '17.3 а) corrected x = t|t|^(n-1)/ln(1/t^2) odd, y even, '
              'n = %d' % n)
        if n % 2:
            check((xc - t ** n / L).simplify_full() == 0,
                  '17.3 а) for odd n the corrected x is the printed t^n/'
                  'ln(1/t^2), n = %d' % n)
    assume(t > 0)
    for n in range(1, 5):
        xc = t * abs(t) ** (n - 1) / L
        yc = abs(t) ** n / L
        check((xc - yc).simplify_full() == 0,
              '17.3 а) y = x for t > 0, n = %d (so y = |x|)' % n)
        f = t ** n / (-2 * log(t))
        check((f - yc).simplify_full() == 0, '17.3 а) ln(1/t^2) = -2 ln t')
        lims = [limit(diff(f, t, k), t=0, dir='+') for k in range(n + 1)]
        top = limit(diff(f, t, n + 1) * t * log(t) ** 2, t=0, dir='+')
        check(all(lim == 0 for lim in lims) and top == factorial(n) / 2,
              '17.3 а) the derivatives of order <= %d tend to 0, the next '
              'one is unbounded (C^n, not C^(n+1))' % n)
    forget(t > 0)

    # 17.4: x = t^k, y = t^n, k <= n.
    R = PolynomialRing(QQ, 't,s')
    t, s = R.gens()
    for k, m in ((1, 1), (1, 4), (3, 1), (3, 2), (5, 3)):
        n = k * m
        check((t ** k) ** m == t ** n
              and (s ** m).derivative(s)(s=0) == (1 if m == 1 else 0),
              '17.4 б) k = %d odd, n = %d = km: s = t^k gives r = (s, s^m), '
              "r' = (1, m s^(m-1)) != 0, analytic" % (k, n))
    x = var('x')
    assume(x > 0)
    for k, n in ((3, 4), (3, 5), (3, 7), (5, 7), (5, 13)):
        q = n // k
        f = x ** (QQ(n) / k)
        low = [limit(diff(f, x, j), x=0, dir='+') for j in range(q + 1)]
        high = limit(diff(f, x, q + 1), x=0, dir='+')
        check(all(v == 0 for v in low) and str(high) == '+Infinity',
              '17.4 а) k = %d odd, n = %d: the graph parametrization '
              '(s, s^(n/k)) is regular, C^%d and not C^%d' % (k, n, q, q + 1))
    forget(x > 0)
    for k, n in ((2, 3), (2, 5), (4, 7), (2, 2), (2, 4), (4, 6)):
        xs, ys = t ** k, t ** n
        sym = xs(t=-t) == xs and ys(t=-t) == (-1) ** n * ys
        if n % 2:   # n > k: y/x = t^(n-k) -> 0, both branches touch Ox
            sym = sym and ys == xs * t ** (n - k) and n > k
        check(sym, '17.4 в) k = %d even, n = %d: r(-t) = (x(t), (-1)^n '
              'y(t)): %s' % (k, n, 'two branches y = +-x^(n/k), x >= 0, '
                             'tangent to Ox at 0 (a cusp)' if n % 2 else
                             'the arc y = x^(n/k), x >= 0, traced twice'))


def lemniscate():
    # x = a c S/sqrt 2, y = a c s/sqrt 2, S = sqrt(1 + c^2); X = sqrt 2 x.
    I, F, g = ring('a,c,s,S', lambda g: [g['c'] ** 2 + g['s'] ** 2 - 1,
                                        g['S'] ** 2 - 1 - g['c'] ** 2])
    a, c, s, S = g['a'], g['c'], g['s'], g['S']
    D = make_D(F, {'c': -s, 's': c, 'S': -c * s / S})
    X, Y = a * c * S, a * c * s
    check(vanishes(I, (X ** 2 + Y ** 2) ** 2 - 2 * a ** 2 * (X ** 2 - Y ** 2)),
          '17.6 (x^2 + y^2)^2 = a^2 (x^2 - y^2) on the printed curve')
    check(vanishes(I, D(X) * S + a * s * (1 + 2 * c ** 2))
          and vanishes(I, D(Y) - a * (c ** 2 - s ** 2)),
          "17.6 r' = (-a s(1 + 2c^2)/S, a(c^2 - s^2))/sqrt 2")
    P = PolynomialRing(QQ, 'c,s,S')
    c_, s_, S_ = P.gens()
    J = P.ideal([c_ ** 2 + s_ ** 2 - 1, S_ ** 2 - 1 - c_ ** 2,
                 s_ * (1 + 2 * c_ ** 2), c_ ** 2 - s_ ** 2])
    check(J == P.ideal(1), "17.6 r' never vanishes: the parametrization is "
          'regular')
    # 17.7: phi -> phi + pi is (c, s, S) -> (-c, -s, S).
    w = (D(X) * D(D(Y)) - D(D(X)) * D(Y)) / (D(X) ** 2 + D(Y) ** 2)
    shift = {'c': -c, 's': -s}
    check(subst(F, X, shift) == -X and subst(F, Y, shift) == Y,
          '17.7 phi -> phi + pi reflects the lemniscate in Oy')
    check(vanishes(I, w + subst(F, w, shift)),
          '17.7 the curvature density k |r\'| changes sign under phi -> '
          'phi + pi: the turning number of the lemniscate is 0')


def constant_segments():
    # Tangent direction (1, y'); T, N on Ox; P = (x, 0).
    I, F, g = ring('a,C,x,y,E')
    a, C, x, y, E = (g[n] for n in 'a C x y E'.split())

    def segments(yp):
        xT = x - y / yp
        xN = x + y * yp
        return xN - x, xT - x, (xN - x) ** 2 + y ** 2, (xT - x) ** 2 + y ** 2
    # а) y^2 = 2ax - 2C: y' = a/y.
    PN, PT, MN2, MT2 = segments(a / y)
    check(PN == a, '17.8 а) y^2 = 2ax - 2C: PN = y y\' = a')
    # б) y = C e^(-x/a): y' = -y/a.
    PN, PT, MN2, MT2 = segments(-y / a)
    check(PT == a, '17.8 б) y = C e^(-x/a): PT = -y/y\' = a')
    Dx = make_D(F, {'x': 1, 'E': -E / a})
    check(Dx(C * E) == -(C * E) / a, '17.8 б) (C e^(-x/a))\' = -y/a')
    # в) (x - C)^2 + y^2 = a^2: y' = -(x - C)/y.
    PN, PT, MN2, MT2 = segments(-(x - C) / y)
    check(MN2 - a ** 2 == (x - C) ** 2 + y ** 2 - a ** 2,
          '17.8 в) MN^2 - a^2 = (x - C)^2 + y^2 - a^2')

    # 17.9: t = tg(phi/2); d(ln t)/dphi = (1 + t^2)/(2t) = 1/sin phi.
    I, F, g = ring('a,t')
    a, t = g['a'], g['t']
    D = make_D(F, {'t': (1 + t ** 2) / 2})
    co, si = (1 - t ** 2) / (1 + t ** 2), 2 * t / (1 + t ** 2)
    xphi = a * (D(t) / t + D(co))
    yphi = D(a * si)
    check(xphi == a * (1 / si - si) and xphi == a * co ** 2 / si
          and yphi == a * co,
          '17.9 dx = a(1/sin phi - sin phi) dphi = a cos^2 phi/sin phi dphi, '
          'dy = a cos phi dphi')
    y = a * si
    check(y ** 2 * (1 + (xphi / yphi) ** 2) == a ** 2,
          '17.9 MT^2 = y^2 (1 + (dx/dy)^2) = a^2')
    # The explicit form, w = sqrt(a^2 - y^2).
    I2, F2, g2 = ring('a,y,w', lambda g: [g['w'] ** 2 - g['a'] ** 2
                                          + g['y'] ** 2])
    a2, y2, w = g2['a'], g2['y'], g2['w']
    Dy = make_D(F2, {'y': 1, 'w': -y2 / w})
    xy = a2 / 2 * (Dy(w) / (a2 + w) + Dy(w) / (a2 - w)) - Dy(w)
    check(vanishes(I2, xy + w / y2)
          and vanishes(I2, y2 ** 2 * (1 + xy ** 2) - a2 ** 2),
          '17.9 x = a/2 ln((a + sqrt(a^2 - y^2))/(a - sqrt(a^2 - y^2))) '
          '- sqrt(a^2 - y^2): dx/dy = -sqrt(a^2 - y^2)/y, MT = a')
    wphi = -a * co
    check(wphi ** 2 == a ** 2 - y ** 2 and (a + wphi) / (a - wphi) == t ** 2,
          '17.9 with sqrt(a^2 - y^2) = -a cos phi (pi/2 <= phi < pi) the '
          'explicit form is a(ln tg(phi/2) + cos phi), C = 0')
    refuted(y2 ** 2 == a2 ** 2,
            '17.9 printed form with x under the roots: it contains no y, so '
            'x is constant along it and MT^2 = y^2 would equal a^2')

    # Fig. 72: x = a(tau - th tau), y = a/ch tau, p = e^tau.
    I, F, g = ring('a,p')
    a, p = g['a'], g['p']
    D = make_D(F, {'p': p})
    ch, sh = (p + 1 / p) / 2, (p - 1 / p) / 2
    th = sh / ch
    x_minus_atau = -a * th
    xt = a * (1 - D(th))
    y = a / ch
    yt = D(y)
    check(y ** 2 * (1 + (xt / yt) ** 2) == a ** 2,
          'fig. 72 (a(t - th t), a/ch t): MT = a')
    check(x_minus_atau - y * xt / yt == 0,
          'fig. 72 the tangent meets Ox at (a t, 0)')
    check(2 * p / (1 + p ** 2) == 1 / ch
          and (1 - p ** 2) / (1 + p ** 2) == -th,
          'fig. 72 is 17.9 with C = 0, tg(phi/2) = e^t (sin phi = 1/ch t, '
          'cos phi = -th t)')


def witch():
    I, F, g = ring('a,c,s', lambda g: [g['c'] ** 2 + g['s'] ** 2 - 1])
    a, c, s = g['a'], g['c'], g['s']
    Dpt = (a * s * c, a * s ** 2)
    E = (a * c / s, a)
    check(vanishes(I, Dpt[0] ** 2 + (Dpt[1] - a / 2) ** 2 - a ** 2 / 4)
          and Dpt[0] * s - Dpt[1] * c == 0 and E[0] * s - E[1] * c == 0,
          '17.10 D = a sin t (cos t, sin t) on the circle and on the ray, '
          'E = (a ctg t, a) on the ray and on y = a')
    M = (E[0], Dpt[1])
    check(vanishes(I, M[1] * (M[0] ** 2 + a ** 2) - a ** 3),
          '17.10 M = (a ctg t, a sin^2 t): y = a^3/(x^2 + a^2)')
    # Fig. 73: D = sigma E, sigma = a e_y/|E|^2 with E = (e, a).
    I, F, g = ring('a,e')
    a, e = g['a'], g['e']
    sig = a * a / (e ** 2 + a ** 2)
    Dpt = (sig * e, sig * a)
    check(Dpt[0] ** 2 + (Dpt[1] - a / 2) ** 2 == a ** 2 / 4
          and Dpt[1] == a ** 3 / (e ** 2 + a ** 2),
          'fig. 73: the drawn D lies on the circle and M = (e, y_D) on '
          'y = a^3/(x^2 + a^2)')


# ---------------------------------------------------------------------------
# 17.12, 17.15-17.17: the rigid rod.

def rod():
    I, F, g = ring('x1,y1,x2,y2,p1,q1,q2,xi,eta')
    x1, y1, x2, y2 = g['x1'], g['y1'], g['x2'], g['y2']
    p1, q1, q2, xi, eta = g['p1'], g['q1'], g['q2'], g['xi'], g['eta']
    # The constraint <a, a'> = 0 solved for p2.
    p2 = p1 - (y2 - y1) * (q2 - q1) / (x2 - x1)
    r1, r2, d1, d2 = (x1, y1), (x2, y2), (p1, q1), (p2, q2)
    a = sub(r2, r1)
    ad = sub(d2, d1)
    check(dot(a, ad) == 0, 'rod: <a, a\'> = 0')
    check(dot(a, d1) == dot(a, d2),
          '17.12 equal projections of the velocities on the rod')
    check(dot(rot(d1), d2) == det2(d1, d2),
          '<[r1\'], r2\'> = x1\' y2\' - x2\' y1\'')

    lam = dot(a, d2) / det2(d1, d2)
    rho = add(r1, mul(lam, rot(d1)))
    check(dot(sub(r1, r2), d2) + dot(mul(lam, rot(d1)), d2) == 0,
          '17.15 <r1 - r2, r2\'> + <lambda [r1\'], r2\'> = 0')
    check(dot(sub(rho, r2), d2) == 0 and dot(sub(rho, r1), d1) == 0,
          '17.15 rho = r1 + lambda [r1\'] lies on both normals')
    num = (x2 - x1) * p2 + (y2 - y1) * q2
    den = p1 * q2 - p2 * q1
    check(rho[0] == x1 - num / den * q1 and rho[1] == y1 + num / den * p1,
          '17.15 coordinates xi = x1 - (...) y1\', eta = y1 + (...) x1\'')
    refuted(rho[1] == y1 - num / den * p1,
            '17.15 printed eta = y1 - (...) x1\'')
    # A modulus in place of the determinant fails when it is negative:
    # r1 = (0, 0), r2 = (1, 0), r1' = (1, 0), r2' = (1, -1).
    A1, A2, B1, B2 = (0, 0), (1, 0), (1, 0), (1, -1)
    aa = sub(A2, A1)
    check(dot(aa, sub(B2, B1)) == 0 and det2(B1, B2) == -1,
          '17.15 a rod position with x1\' y2\' - x2\' y1\' = -1')
    rho_mod = add(A1, mul(QQ(dot(aa, B2)) / abs(det2(B1, B2)), rot(B1)))
    rho_det = add(A1, mul(QQ(dot(aa, B2)) / det2(B1, B2), rot(B1)))
    check(dot(sub(rho_det, A2), B2) == 0,
          '17.15 with the signed determinant rho = (0, -1) is the centre')
    refuted(dot(sub(rho_mod, A2), B2) == 0,
            '17.15 |r1\' x r2\'| read as a modulus: rho = (0, 1) is not '
            'on the normal at r2')

    # 17.16: coordinates of the centre along a and [a], times |a|.
    Xc = dot(mul(lam, rot(d1)), a)
    Yc = dot(mul(lam, rot(d1)), rot(a))
    check(Xc == dot(a, d1) / det2(d1, d2) * det2(d1, a)
          and Yc == dot(a, d2) / det2(d1, d2) * dot(d1, a),
          '17.16 x |a| = <a, r1\'>/<[r1\'], r2\'> <[r1\'], a>, '
          'y |a| = <a, r2\'>/<[r1\'], r2\'> <r1\', a>')
    m1 = matrix(F, [[p1, q1], [x2 - x1, y2 - y1]]).det()
    m2 = matrix(F, [[p1, q1], [p2, q2]]).det()
    check(Xc == ((x2 - x1) * p1 + (y2 - y1) * q1) * m1 / m2
          and Yc == num * ((x2 - x1) * p1 + (y2 - y1) * q1) / m2,
          '17.16 the coordinate forms of x and y')

    # 17.17: R = r1 + xi a + eta [a], xi, eta constant.
    Rd = add(d1, mul(xi, ad), mul(eta, rot(ad)))
    sv = det2(d1, d2) / dot(a, d1)
    check(ad == mul(sv, rot(a)), '17.17 a\' = s [a]')
    check(dot(ad, rot(d1)) == sv * dot(rot(a), rot(d1))
          and dot(rot(d1), d2) == sv * dot(a, d1),
          '17.17 <r2\' - r1\', [r1\']> = s <[a], [r1\']>, '
          '<[r1\'], r2\'> = s <a, r1\'>')
    check(sv == 1 / lam, '17.17 s = 1/lambda')
    check(rot(ad) == mul(-1 / lam, a), '17.17 [a\'] = -(1/lambda) a')
    check(Rd == add(d1, mul(xi / lam, rot(a)), mul(-eta / lam, a)),
          '17.17 R\' = r1\' + (xi/lambda)[a] - (eta/lambda) a')
    refuted(Rd == add(d1, mul(xi / lam, rot(a)), mul(-eta * lam, a)),
            '17.17 printed "- eta lambda a"')
    R = add(r1, mul(xi, a), mul(eta, rot(a)))
    r = sub(R, rho)
    check(r == add(mul(xi, a), mul(eta, rot(a)), mul(-lam, rot(d1))),
          '17.17 r = xi a + eta [a] - lambda [r1\']')
    check(rot(r) == add(mul(lam, d1), mul(xi, rot(a)), mul(-eta, a)),
          '17.17 [r] = lambda r1\' + xi [a] - eta a')
    refuted(rot(r) == add(mul(lam, d1), mul(-xi, rot(a)), mul(-eta, a)),
            '17.17 printed "[r] = lambda r1\' - xi[a] - eta a"')
    check(Rd == mul(1 / lam, rot(r)),
          '17.17 R\' = (1/lambda)[r]: v = omega [r], omega = 1/lambda')


# ---------------------------------------------------------------------------
# 17.19-17.32: plane envelopes.

def plane_problems():
    I, F, g = ring('a,c,s', lambda g: [g['c'] ** 2 + g['s'] ** 2 - 1])
    a, c, s = g['a'], g['c'], g['s']
    P = (a * c ** 3, a * s ** 3)
    Pd = (-3 * a * c ** 2 * s, 3 * a * s ** 2 * c)
    X0 = P[0] - P[1] / Pd[1] * Pd[0]
    Y0 = P[1] - P[0] / Pd[0] * Pd[1]
    check(vanishes(I, X0 - a * c) and vanishes(I, Y0 - a * s),
          '17.19 the tangent of the astroid meets the axes at (a cos t, 0), '
          '(0, a sin t) (fig. 75: t = pi/4)')
    check(vanishes(I, X0 ** 2 + Y0 ** 2 - a ** 2),
          '17.19 the segment has length a')

    # 17.20: r = a(1 +- cos phi) meet where cos phi = 0.
    def tangent(r, rp, cc, ss):
        return (rp * cc - r * ss, rp * ss + r * cc)
    ok = True
    for ss in (1, -1):
        T1 = tangent(a, -a * ss, 0, ss)
        T2 = tangent(a, a * ss, 0, ss)
        ok = ok and dot(T1, T2) == 0
    check(ok, '17.20 the cardioids are orthogonal at (0, +-a)')


def envelopes():
    I, F, g = ring('a,b,c,s', lambda g: [g['c'] ** 2 + g['s'] ** 2 - 1])
    a, b, c, s = g['a'], g['b'], g['c'], g['s']
    D = make_D(F, {'c': -s, 's': c})

    def through(P, Q):
        A = Q[1] - P[1]
        B = -(Q[0] - P[0])
        return A, B, -(A * P[0] + B * P[1])
    # 17.21: P = (a cos t, b sin t), Q = (-a sin t, b cos t) = P'.
    P, Q = (a * c, b * s), (-a * s, b * c)
    check((D(P[0]), D(P[1])) == Q,
          '17.21 OQ is parallel to the tangent at P (conjugate diameters)')
    x, y = line_envelope(F, D, *through(P, Q))
    check(vanishes(I, x ** 2 / (a ** 2 / 2) + y ** 2 / (b ** 2 / 2) - 1),
          '17.21 envelope x^2/(a/sqrt 2)^2 + y^2/(b/sqrt 2)^2 = 1')

    # 17.22: x/p + y/q = 1, pq = +-2s.
    I2, F2, g2 = ring('s,p')
    s2, p = g2['s'], g2['p']
    Dp = make_D(F2, {'p': 1})
    for sign in (1, -1):
        q = sign * 2 * s2 / p
        x, y = line_envelope(F2, Dp, 1 / p, 1 / q, F2(-1))
        check(x * y == sign * s2 / 2,
              '17.22 envelope xy = %ss/2' % ('+' if sign > 0 else '-'))

    # 17.23: chord of y = a x^2 over [m - d/2, m + d/2].
    I3, F3, g3 = ring('a,m,d')
    a3, m, d = g3['a'], g3['m'], g3['d']
    Px = PolynomialRing(F3, 'x')
    X = Px.gen()
    chord = a3 * 2 * m * X - a3 * (m ** 2 - d ** 2 / 4)
    x1, x2 = m - d / 2, m + d / 2
    check(chord(x1) == a3 * x1 ** 2 and chord(x2) == a3 * x2 ** 2,
          '17.23 the chord y = 2amx - a(m^2 - d^2/4)')
    area = (chord - a3 * X ** 2).integral()
    check(area(x2) - area(x1) == a3 * d ** 3 / 6,
          '17.23 the segment has area a d^3/6')
    Dm = make_D(F3, {'m': 1})
    x, y = line_envelope(F3, Dm, -2 * a3 * m, F3(1),
                         a3 * (m ** 2 - d ** 2 / 4))
    sarea = a3 * d ** 3 / 6
    check(y - a3 * x ** 2 == a3 * d ** 2 / 4
          and (y - a3 * x ** 2) ** 3 == 9 * a3 * sarea ** 2 / 16,
          '17.23 envelope y = a x^2 + (9 a s^2/16)^(1/3)')

    # 17.24: sides along (cos beta, +-sin beta), beta = alpha/2.
    I4, F4, g4 = ring('l,p,cb,sb', lambda g: [g['cb'] ** 2 + g['sb'] ** 2 - 1])
    l, p4, cb, sb = g4['l'], g4['p'], g4['cb'], g4['sb']
    q4 = l * (l - p4) / (l - p4 * cb ** 2)
    U = (p4 * cb, p4 * sb)
    V = (q4 * cb, -q4 * sb)
    UV = sub(U, V)
    check(vanishes(I4, (2 * l - p4 - q4) ** 2 - dot(UV, UV)),
          '17.24 p + q + |PQ| = 2l for q = l(l - p)/(l - p cos^2 beta)')
    x, y = line_envelope(F4, make_D(F4, {'p': 1}), *through(U, V))
    check(vanishes(I4, (x - l / cb) ** 2 + y ** 2 - (l * sb / cb) ** 2),
          '17.24 envelope (x - l/cos(alpha/2))^2 + y^2 = (l tg(alpha/2))^2')

    # 17.25: circle on the chord y = h of x^2 + y^2 = a^2.
    R5 = PolynomialRing(QQ, 'a,h,x,y')
    a5, h, x5, y5 = R5.gens()
    Fc = x5 ** 2 + (y5 - h) ** 2 - (a5 ** 2 - h ** 2)
    sub5 = {h: y5 / 2}
    check(Fc.derivative(h).subs(sub5) == 0
          and Fc.subs(sub5) == x5 ** 2 + y5 ** 2 / 2 - a5 ** 2,
          '17.25 envelope x^2/a^2 + y^2/(2a^2) = 1')

    # 17.26: semi-axes p = l cos^2 v, q = l - p.
    I6, F6, g6 = ring('l,c,s', lambda g: [g['c'] ** 2 + g['s'] ** 2 - 1])
    l6, c6, s6 = g6['l'], g6['c'], g6['s']
    p6 = l6 * c6 ** 2
    q6 = l6 - p6
    x6, y6 = l6 * c6 ** 3, l6 * s6 ** 3
    check(all_vanish(I6, [x6 ** 2 / p6 ** 2 + y6 ** 2 / q6 ** 2 - 1,
                          -2 * x6 ** 2 / p6 ** 3 + 2 * y6 ** 2 / q6 ** 3]),
          '17.26 (l cos^3 v, l sin^3 v) on the ellipse p = l cos^2 v, and '
          'dF/dp = 0 there')

    # 17.27: rays along Ox reflected at P = a(c, s).
    n = (c, s)
    e = sub((1, 0), mul(2 * dot((1, 0), n), n))
    A, B = e[1], -e[0]
    C = -(A * a * c + B * a * s)
    c3, s3 = 4 * c ** 3 - 3 * c, 3 * s - 4 * s ** 3
    x = a / 4 * (3 * c - c3)
    y = a / 4 * (3 * s - s3)
    check(all_vanish(I, [A * x + B * y + C, D(A) * x + D(B) * y + D(C)]),
          '17.27 envelope x = a/4 (3cos v - cos 3v), y = a/4 (3sin v - '
          'sin 3v)')
    check(vanishes(I, x ** 2 + y ** 2
                   - a ** 2 / 16 * (10 - 6 * (c ** 2 - s ** 2))),
          '17.27 |r|^2 = a^2 (10 - 6 cos 2v)/16')
    cusp = {'c': F(1), 's': F(0)}
    check(subst(F, D(x), cusp) == 0 and subst(F, D(y), cusp) == 0
          and subst(F, x ** 2 + y ** 2, cusp) == a ** 2 / 4,
          '17.27 the cusp v = 0 is at the least distance a/2 from the centre '
          '(epicycloid, R = a/2, r = a/4)')
    refuted(QQ(1) / 4 >= 1,
            '17.27 printed "гипоциклоида": its cusps would be at the largest '
            'distance, but |r|^2 = a^2/4 at the cusp < a^2 at v = pi/2')

    # 17.28: x^2/p^2 + y^2/q^2 = 1, pq = k = c/pi; X2 = x^2, Y2 = y^2.
    I8, F8, g8 = ring('k,p')
    k, p8 = g8['k'], g8['p']
    X2, Y2 = p8 ** 2 / 2, k ** 2 / (2 * p8 ** 2)
    G = X2 / p8 ** 2 + Y2 * p8 ** 2 / k ** 2 - 1
    Gp = -2 * X2 / p8 ** 3 + 2 * Y2 * p8 / k ** 2
    check(G == 0 and Gp == 0 and X2 * Y2 == k ** 2 / 4,
          '17.28 envelope |xy| = pq/2 = c/(2 pi)')
    refuted(SR(1) / 4 == pi / 4,
            '17.28 printed xy = +-(1/2) sqrt c: for c = pi (pq = 1) it gives '
            '(xy)^2 = pi/4, the envelope has (xy)^2 = 1/4')

    # 17.29: centres (a cos t, b sin t), through the focus (-f, 0).
    I9, F9, g9 = ring('a,b,f,c,s,X,Y', lambda g: [
        g['c'] ** 2 + g['s'] ** 2 - 1,
        g['f'] ** 2 - g['a'] ** 2 + g['b'] ** 2])
    a9, b9, f, c9, s9, X9, Y9 = (g9[nm] for nm in 'a b f c s X Y'.split())
    D9 = make_D(F9, {'c': -s9, 's': c9})
    fam = ((X9 - a9 * c9) ** 2 + (Y9 - b9 * s9) ** 2
           - (a9 * c9 + f) ** 2 - b9 ** 2 * s9 ** 2)
    famt = D9(fam)
    check(vanishes(I9, famt - 2 * (a9 * s9 * (X9 + f) - b9 * c9 * Y9)),
          '17.29 F_t = 0 is a line through the focus (-c, 0)')
    mu = 2 * b9 * (c9 * f + a9) / (b9 ** 2 * c9 ** 2 + a9 ** 2 * s9 ** 2)
    Qx, Qy = -f + mu * b9 * c9, mu * a9 * s9
    atQ = {'X': Qx, 'Y': Qy}
    check(vanishes(I9, subst(F9, fam, atQ))
          and vanishes(I9, subst(F9, famt, atQ)),
          '17.29 Q, the second point of the circle on that line: F = F_t = 0')
    check(vanishes(I9, (Qx - f) ** 2 + Qy ** 2 - 4 * a9 ** 2),
          '17.29 envelope (x - c)^2 + y^2 = 4a^2, c = sqrt(a^2 - b^2)')

    # 17.30, 17.31: generic jets r' = (p, q), r'' = (p2, q2), N = |r'|.
    I0, F0, g0 = ring('a,p,q,p2,q2,N', lambda g: [
        g['N'] ** 2 - g['p'] ** 2 - g['q'] ** 2])
    a0, p0, q0, p2, q2, N = (g0[nm] for nm in 'a p q p2 q2 N'.split())
    for eps in (1, -1):
        w = mul(eps * a0 / N, rot((p0, q0)))
        check(vanishes(I0, dot(w, w) - a0 ** 2) and dot(w, (p0, q0)) == 0,
              '17.30 rho = r %s a[r\']/|r\'|: F = 0, F_t = 0'
              % ('+' if eps > 0 else '-'))
    mu = (p0 ** 2 + q0 ** 2) / det2((p0, q0), (p2, q2))
    w = mul(mu, rot((p0, q0)))
    check(dot(w, (p0, q0)) == 0
          and -(p0 ** 2 + q0 ** 2) + dot(w, (p2, q2)) == 0,
          '17.31 rho = r + [r\'] |r\'|^2/(x\'y\'\' - x\'\'y\'): the '
          'normal and '
          'its derivative')
    check(w == (-q0 * (p0 ** 2 + q0 ** 2) / (p0 * q2 - p2 * q0),
                p0 * (p0 ** 2 + q0 ** 2) / (p0 * q2 - p2 * q0)),
          '17.31 the coordinate form xi, eta')
    # Modulus reading: r = (t, -t^2) at t = 0, r' = (1, 0), r'' = (0, -2).
    w_mod = mul(QQ(1) / 2, rot((1, 0)))
    refuted(-1 + dot(w_mod, (0, -2)) == 0,
            '17.31 |r\' x r\'\'| read as a modulus: for y = -x^2 at 0 the '
            'point (0, 1/2) is not on the envelope of the normals')

    # 17.32: source S = (a, 0) on the circle.
    P = (a * c, a * s)
    dd = sub(P, (a, 0))
    e = sub(dd, mul(2 * dot(dd, n), n))
    A, B = e[1], -e[0]
    x, y = line_envelope(F, D, A, B, -(A * P[0] + B * P[1]))
    X = x + a / 3
    check(vanishes(I, (X ** 2 + y ** 2 - 2 * a / 3 * X) ** 2
                   - 4 * a ** 2 / 9 * (X ** 2 + y ** 2)),
          '17.32 the caustic is the cardioid with cusp (-a/3, 0) through '
          'the source')


# ---------------------------------------------------------------------------
# 17.33-17.42: space curves.

def space_curves():
    R = PolynomialRing(QQ, 't')
    t = R.gen()
    r = [t ** 3 - t ** 2 - 5, 3 * t ** 2 + 1, 2 * t ** 3 - 16]
    p0 = [ri(2) for ri in r]
    d1 = [ri.derivative()(2) for ri in r]
    check(p0 == [-1, 13, 0] and d1 == [8, 12, 24],
          '17.33 r(2) = (-1, 13, 0), r\'(2) = 4 (2, 3, 6)')
    check(2 * p0[0] + 3 * p0[1] + 6 * p0[2] - 37 == 0,
          '17.33 normal plane 2x + 3y + 6z - 37 = 0')

    r = [t ** 4 + t ** 2 + 1, 4 * t ** 3 + 5 * t + 2, t ** 4 - t ** 3]
    A = [3, -7, 2]
    g = (r[0] - A[0]).gcd(r[1] - A[1]).gcd(r[2] - A[2])
    check(g == t + 1, '17.34 A(3, -7, 2) is r(t) only for t = -1')
    d1 = [ri.derivative()(-1) for ri in r]
    check(d1 == [-6, 17, -7] and 6 * 3 - 17 * (-7) + 7 * 2 - 151 == 0,
          '17.34 direction (6, -17, 7), normal plane 6x - 17y + 7z - 151 = 0')

    r = [t ** 2 - 2 * t + 3, t ** 3 - 2 * t ** 2 + t, 2 * t ** 3 - 6 * t + 2]
    A = [2, 0, -2]
    g = (r[0] - A[0]).gcd(r[1] - A[1]).gcd(r[2] - A[2])
    check(g.radical() == t - 1, '17.35 A(2, 0, -2) is r(t) only for t = 1')
    d1 = [ri.derivative()(1) for ri in r]
    d2 = [ri.derivative(2)(1) for ri in r]
    check(d1 == [0, 0, 0] and d2 == [2, 2, 12]
          and 2 + 0 + 6 * (-2) + 10 == 0,
          '17.35 r\'(1) = 0, r\'\'(1) = (2, 2, 12), normal plane '
          'x + y + 6z + 10 = 0')

    # 17.36: generic gradients.
    Rg = PolynomialRing(QQ, 'f1,f2,f3,h1,h2,h3,X,Y,Z,x,y,z')
    f1, f2, f3, h1, h2, h3, X, Y, Z, x, y, z = Rg.gens()
    G1, G2 = (f1, f2, f3), (h1, h2, h3)
    T = cross(G1, G2)
    minors = (matrix([[f2, f3], [h2, h3]]).det(),
              matrix([[f3, f1], [h3, h1]]).det(),
              matrix([[f1, f2], [h1, h2]]).det())
    check(T == minors and dot(T, G1) == 0 and dot(T, G2) == 0,
          '17.36 the tangent direction is the vector of the printed minors')
    check(det3((X - x, Y - y, Z - z), G1, G2) == dot((X - x, Y - y, Z - z), T),
          '17.36 normal plane det(R - r, grad F1, grad F2) = 0')

    # 17.37-17.40: arc lengths.
    a, tt = var('a t')
    assume(a > 0)
    rr = [3 * a * cos(tt), 3 * a * sin(tt), 4 * a * tt]
    sp2 = sum(diff(ri, tt) ** 2 for ri in rr).simplify_full()
    check(sp2 == 25 * a ** 2 and rr[2].subs({tt: 0}) == 0,
          '17.37 |r\'| = 5a, z = 0 at t = 0: s = 5at')
    rr = [a * (tt - sin(tt)), a * (1 - cos(tt)), 4 * a * cos(tt / 2)]
    sp2 = sum(diff(ri, tt) ** 2 for ri in rr)
    check(((sp2 - 8 * a ** 2 * sin(tt / 2) ** 2).simplify_full()
           .trig_reduce().simplify_full()) == 0,
          '17.38 |r\'|^2 = 8a^2 sin^2(t/2)')
    check(rr[2].subs({tt: pi}) == 0 and rr[2].subs({tt: 3 * pi}) == 0,
          '17.38 z = 0 at t = pi, 3 pi')
    L = 2 * sqrt(2) * a * (integrate(sin(tt / 2), tt, pi, 2 * pi)
                           - integrate(sin(tt / 2), tt, 2 * pi, 3 * pi))
    check((L - 8 * a * sqrt(2)).simplify_full() == 0,
          '17.38 s = 8a sqrt 2 (sin(t/2) >= 0 on [pi, 2pi], <= 0 on '
          '[2pi, 3pi])')
    x = var('x')
    assume(x > 0)
    rr = [x, x ** 3 / (3 * a ** 2), a ** 2 / (2 * x)]
    sp2 = sum(diff(ri, x) ** 2 for ri in rr)
    integrand = x ** 2 / a ** 2 + a ** 2 / (2 * x ** 2)
    check((sp2 - integrand ** 2).simplify_full() == 0,
          '17.39 |r\'|^2 = (x^2/a^2 + a^2/(2x^2))^2')
    check(rr[1].subs(x=a) == a / 3 and rr[1].subs(x=3 * a) == 9 * a
          and (integrate(integrand, x, a, 3 * a) - 9 * a).simplify_full() == 0,
          '17.39 y = a/3, 9a at x = a, 3a; s = 9a')
    forget(x > 0)
    rr = [cos(tt) ** 3, sin(tt) ** 3, cos(2 * tt)]
    dr = [diff(ri, tt) for ri in rr]
    sp2 = sum(d ** 2 for d in dr)
    check((sp2 - 25 * sin(tt) ** 2 * cos(tt) ** 2).simplify_full()
          .trig_reduce() == 0,
          '17.40 |r\'| = 5|sin t cos t|')
    check(4 * integrate(5 * sin(tt) * cos(tt), tt, 0, pi / 2) == 10,
          '17.40 s = 10 (|sin t cos t| has period pi/2)')
    check(all(all(d.subs({tt: k * pi / 2}) == 0 for d in dr)
              for k in range(4)),
          '17.40 r\' = 0 at t = 0, pi/2, pi, 3pi/2 (ds/dt = 5 sin t cos t '
          'changes sign there)')
    forget(a > 0)

    # 17.42: e' = w x e is orthogonal to e; rho' = alpha e + beta e'.
    Rv = PolynomialRing(QQ, 'e1,e2,e3,w1,w2,w3,al,be,ld')
    e1, e2, e3, w1, w2, w3, al, be, ld = Rv.gens()
    Fv = Rv.fraction_field()
    e = (e1, e2, e3)
    ep = cross((w1, w2, w3), e)
    rp = add(mul(al, e), mul(be, ep))
    lam = -dot(rp, ep) / dot(ep, ep)
    check(det3(rp, e, ep) == 0 and lam == -be,
          '17.42 (rho\', e, e\') = 0 and lambda = -<rho\', e\'>/|e\'|^2')
    rprime = add(rp, mul(Fv(ld), e), mul(lam, ep))
    check(cross(rprime, e) == (0, 0, 0),
          '17.42 r = rho - <rho\', e\'>/|e\'|^2 e is tangent to the lines')
    Rw = PolynomialRing(QQ, 'r1,r2,r3,e1,e2,e3,f1,f2,f3,l,m')
    r1, r2, r3, e1, e2, e3, f1, f2, f3, l, m = Rw.gens()
    gen = add((r1, r2, r3), mul(l, (f1, f2, f3)), mul(m, (e1, e2, e3)))
    check(dot(gen, cross((e1, e2, e3), (f1, f2, f3)))
          == det3((r1, r2, r3), (e1, e2, e3), (f1, f2, f3)),
          '17.42 necessity: <rho\' + lambda e\' + lambda\' e, e x e\'> = '
          '(rho\', e, e\')')


# ---------------------------------------------------------------------------
# 17.43-17.65: surfaces.

def frame_problems():
    F, g, rules = frenet_field(('cf', 'sf', 'lam', 'a', 'mu', 'w1', 'w2',
                                'w3'))
    k, x, k1 = g['k0'], g['x0'], g['k1']
    cf, sf, lam, a, mu = g['cf'], g['sf'], g['lam'], g['a'], g['mu']
    w1, w2, w3 = g['w1'], g['w2'], g['w3']
    R = F.ring()
    I = R.ideal([R('cf') ** 2 + R('sf') ** 2 - 1])
    D = make_D(F, rules)
    Dv = frenet_dvec(D, k, x)
    v, n, b = (F(1), F(0), F(0)), (F(0), F(1), F(0)), (F(0), F(0), F(1))
    zero = (F(0), F(0), F(0))

    # 17.46, 17.65: the circle of radius a in the normal plane.
    w = (F(0), a * cf, a * sf)
    check(vanishes(I, dot(w, w) - a ** 2) and dot(w, v) == 0,
          '17.46 rho + a n cos phi + a b sin phi: radius a, normal plane')
    w_pr = (F(0), cf, sf)
    refuted(vanishes(I, dot(w_pr, w_pr) - a ** 2),
            '17.46 printed rho + n cos phi + b sin phi has radius 1, not a')
    # 17.65 б): R_s, R_phi and the normal.
    Rs = add(v, Dv(w))
    Rphi = (F(0), -a * sf, a * cf)
    Nn = cross(Rs, Rphi)
    check(all_vanish(I, cross(Nn, w)) and vanishes(I, dot(Nn, v)),
          '17.65 the normal of the tube is parallel to R - r: it passes '
          'through r(u) and is orthogonal to r\'')
    check(vanishes(I, dot(Nn, w) + a ** 2 * (1 - a * k * cf)),
          '17.65 |R_s x R_phi| = a(1 - ak cos phi) != 0 for ak < 1')

    # 17.49: the generators lambda(n cos phi + b sin phi).
    check(cross(n, n) == zero, '17.49 rho + lambda n: the principal normals')
    refuted(cross((F(0), F(0), F(1)), n) == zero,
            '17.49 printed lambda(n cos phi + b sin phi): for phi = pi/2 '
            'the generator is the binormal')

    # 17.73-17.75.
    Ts, Tl = add(v, mul(lam, Dv(v))), v
    check(Ts == (1, lam * k, 0) and cross(Tl, Ts) == mul(lam * k, b),
          '17.73 r_s = v + lambda k n, r_lambda x r_s = lambda k b')
    Ns, Nl = add(v, mul(lam, Dv(n))), n
    N74 = cross(Ns, Nl)
    check(Ns == (1 - lam * k, 0, lam * x)
          and N74 == add(mul(1 - lam * k, b), mul(-lam * x, v)),
          '17.74 r_s = v + lambda(-k v + kappa b), r_s x r_lambda = '
          '(1 - lambda k) b - lambda kappa v')
    check(dot(mul(lam, n), N74) == 0,
          '17.74 <R - rho - lambda n, N> = <R, N> - <rho, N>')
    pt = add(mul(lam, n), Ns)
    refuted(dot(pt, add(b, mul(-lam * x, v))) + lam ** 2 * x == 0,
            '17.74 printed "<R, b - lambda kappa v> - <rho, b - lambda kappa '
            'v> + lambda^2 kappa = 0" (fails at a point of the tangent '
            'plane)')
    refuted(cross(add(b, mul(-lam * x, v)), N74) == zero,
            '17.74 printed normal direction b - lambda kappa v')
    Bs, Bl = add(v, mul(lam, Dv(b))), b
    N75 = cross(Bs, Bl)
    check(Bs == (1, -lam * x, 0) and N75 == add(mul(-1, n), mul(-lam * x, v)),
          '17.75 r_s = v - lambda kappa n, r_s x r_lambda = -n - lambda '
          'kappa v')
    check(dot(b, add(n, mul(lam * x, v))) == 0,
          '17.75 <R - rho - lambda b, N> = <R - rho, N>')

    # 17.84, 17.85: spheres of radius a centred on rho(s).
    w = (F(0), a * sf, a * cf)
    check(vanishes(I, dot(w, w) - a ** 2) and dot(w, v) == 0,
          '17.84 R = rho + a(b cos phi + n sin phi): F = 0, F_s = 0')
    # (<R - rho, v>)' for fixed R: -1 + k <R - rho, n>.
    Dw = make_D(F, dict(rules, w1=-1 + k * w2, w2=-k * w1 + x * w3,
                        w3=-x * w2))
    check(Dw(w1) == -1 + k * w2,
          '17.85 F_ss = 0 iff <R - rho, n> = 1/k: R lies on the axis of '
          'curvature rho + n/k + mu b')
    pt = {'w1': F(0), 'w2': 1 / k, 'w3': mu}
    check(subst(F, Dw(w1), pt) == 0
          and subst(F, w1 ** 2 + w2 ** 2 + w3 ** 2, pt)
          == 1 / k ** 2 + mu ** 2,
          '17.85 the edge: the axis of curvature meets the sphere '
          '(mu^2 = a^2 - 1/k^2)')

    # 17.93: <r - rho, b> = 0.
    d1 = Dw(w3)
    check(d1 == -x * w2, '17.93 (<r - rho, b>)\' = -kappa <r - rho, n>')
    refuted(d1 == -x * w1, '17.93 printed "<r - rho, v> = 0" after the first '
            'derivative')
    d2 = subst(F, Dw(w2), {'w3': F(0)})
    check(d2 == -k * w1,
          '17.93 (<r - rho, n>)\' = -k <r - rho, v> when <r - rho, b> = 0: '
          'the edge is the curve')
    refuted(d2 == -x * w3 or d2 == 0,
            '17.93 printed "<r - rho, b> = 0" after the second derivative')
    # 17.94: <r - rho, v> = 0.
    e1 = Dw(w1)
    check(e1 == -1 + k * w2, '17.94 characteristic <r - rho, n> = 1/k '
          '(axis of curvature)')
    e2 = subst(F, Dw(e1), {'w1': F(0), 'w2': 1 / k})
    check(e2 == k1 / k + k * x * w3,
          '17.94 edge <r - rho, b> = -k\'/(k^2 kappa): the centre of the '
          'osculating sphere')


def surfaces():
    I, F, g = ring('a,b,h,lam,u,v,c,s', lambda g: [
        g['c'] ** 2 + g['s'] ** 2 - 1])
    a, b, h, lam, u, v, c, s = (g[nm] for nm in 'a b h lam u v c s'.split())
    D = make_D(F, {'c': -s, 's': c})

    # 17.48: helix (a cos u, a sin u, b u).
    rho = (a * c, a * s, b * u)
    Du = make_D(F, {'c': -s, 's': c, 'u': 1})
    r1 = tuple(Du(x) for x in rho)
    r2 = tuple(Du(x) for x in r1)
    nvec = (-c, -s, F(0))
    check(dot(r1, r2) == 0 and r2 == mul(a, nvec),
          '17.48 r\'\' = a(-cos u, -sin u, 0) _|_ r\': '
          'n = (-cos u, -sin u, 0)')
    check(sub(rho, mul(lam, nvec)) == ((a + lam) * c, (a + lam) * s, b * u),
          '17.48 rho - lambda n = ((a + lambda) cos u, (a + lambda) sin u, '
          'bu)')

    # 17.50.
    nn, kk = (c, s, F(0)), (F(0), F(0), F(1))
    al = add(mul(c, nn), mul(s, kk))
    rr = add((a * c, a * s, F(0)), mul(v, al))
    check(rr == (a * c + v * c ** 2, a * s + v * s * c, v * s),
          '17.50 r = (a cos u + v cos^2 u, a sin u + v sin u cos u, v sin u)')
    check(dot(al, (-s, c, F(0))) == 0 and vanishes(I, dot(al, nn) - c)
          and vanishes(I, dot(al, al) - 1),
          '17.50 the line lies in the normal plane at angle u to n')
    X, Y, Z = rr
    check(vanishes(I, X - c / s * (a * s + Z * c)) and Y == a * s + Z * c,
          '17.50 x = ctg u (a sin u + z cos u), y = a sin u + z cos u')
    check(vanishes(I, Y ** 2 * (X ** 2 + Y ** 2) - (a * Y + X * Z) ** 2),
          '17.50 y^2 (x^2 + y^2) = (ay + xz)^2')

    # 17.52: line (u, 0, h), ellipse (a cos v, b sin v, 0); cos v = c.
    rr = (a * c, b * (1 - lam) * s, lam * h)
    X, Y, Z = rr
    check(vanishes(I, (1 - X ** 2 / a ** 2) * (Z / h - 1) ** 2
                   - Y ** 2 / b ** 2),
          '17.52 (1 - x^2/a^2)(z/h - 1)^2 - y^2/b^2 = 0')
    check(subst(F, rr[1], {'lam': F(1)}) == 0
          and subst(F, rr[2], {'lam': F(1)}) == h,
          '17.52 lambda = 1 is on the line y = 0, z = h; x is constant on a '
          'generator')
    # 17.53.
    p = b
    rr = (a * lam, v * (1 - lam), v ** 2 / (2 * p))
    X, Y, Z = rr
    check(a ** 2 * Y ** 2 == 2 * p * Z * (X - a) ** 2,
          '17.53 a^2 y^2 = 2pz(x - a)^2')
    check(subst(F, rr[0], {'lam': F(1)}) == a
          and subst(F, rr[1], {'lam': F(1)}) == 0,
          '17.53 lambda = 1 is on the line x = a, y = 0; z is constant on a '
          'generator')

    # 17.54: cos u = c, sin u = s.
    r1 = (a * (1 + c), F(0), a * s)
    check(vanishes(I, r1[0] ** 2 + r1[2] ** 2 - 2 * a * r1[0]),
          '17.54 r1 on x^2 + z^2 - 2ax = 0')
    cyl = add(r1, mul(lam, (1, -1, 0)))
    check(vanishes(I, (cyl[0] + cyl[1] - a) ** 2 + cyl[2] ** 2 - a ** 2),
          '17.54 case 1: the elliptic cylinder (x + y - a)^2 + z^2 = a^2')
    r2 = (F(0), a * (1 - c), a * s)
    check(vanishes(I, r2[1] ** 2 + r2[2] ** 2 - 2 * a * r2[1]),
          '17.54 case 2: v = pi - u gives r2 = (0, a(1 - cos u), a sin u)')
    Rs = add(r1, mul(lam, sub(r1, r2)))
    check(Rs == (a * (1 + lam) * (1 + c), -a * lam * (1 - c), a * s),
          '17.54 R = (a(1 + lambda)(1 + cos u), -a lambda(1 - cos u), '
          'a sin u)')

    def quartic(X, Y, Z):
        return (Z ** 4 + Z ** 2 * ((X - Y) ** 2 - 2 * a * (X + Y))
                + 4 * a ** 2 * X * Y)
    check(vanishes(I, quartic(*Rs)), '17.54 R lies on z^4 + z^2((x - y)^2 '
          '- 2a(x + y)) + 4a^2 xy = 0')
    Rp = (Rs[0] + lam, Rs[1], Rs[2])
    refuted(vanishes(I, quartic(*Rp)), '17.54 printed "+ lambda" in R')
    refuted(vanishes(I, det2(sub(r1, r2)[:2], (1, -1))),
            '17.54 printed: in case 2 r1 - r2 is parallel to (1, -1, 0)')
    P4 = PolynomialRing(QQ, 'a,x,y,z')
    a_, x_, y_, z_ = P4.gens()
    Q4 = (z_ ** 4 + z_ ** 2 * ((x_ - y_) ** 2 - 2 * a_ * (x_ + y_))
          + 4 * a_ ** 2 * x_ * y_)
    check(len(Q4.factor()) == 1 and Q4.factor()[0][1] == 1,
          '17.54 the quartic is irreducible: the cylindroid is the cylinder '
          'of case 1 and the quartic surface of case 2')

    # 17.55.
    rr = (u ** 2 / (2 * p) * (1 + 2 * v), u * (1 + v), u * v)
    check(rr == add((u ** 2 / (2 * p), u, F(0)), mul(v, (u ** 2 / p, u, u)))
          and rr[1] ** 2 - rr[2] ** 2 == 2 * p * rr[0],
          '17.55 r = (u^2/2p (1 + 2v), u(1 + v), uv), y^2 - z^2 = 2px')
    r1 = (u ** 2 / (2 * p), u, F(0))
    r2 = (-v ** 2 / (2 * p), F(0), v)
    dd = sub(r1, r2)
    check(subst(F, dd[1] - dd[2], {'v': -u}) == 0,
          '17.55 r1 - r2 parallel to y - z = 0 iff u + v = 0')
    # 17.56: cos v = c, sin v = s.
    rr = (lam * b * c, lam * b * s, a ** 3 / (b ** 2 * c * s))
    X, Y, Z = rr
    check(vanishes(I, b ** 2 * X * Y * Z - a ** 3 * (X ** 2 + Y ** 2)),
          '17.56 b^2 xyz = a^3 (x^2 + y^2)')
    check(vanishes(I, subst(F, X * Y * Z, {'lam': F(1)}) - a ** 3),
          '17.56 lambda = 1 is on xyz = a^3, x^2 + y^2 = b^2')

    # 17.57: generic vectors.
    Rv = PolynomialRing(QQ, ','.join('%s%d' % (nm, i) for nm in 'abnr'
                                     for i in range(3)))
    G = Rv.gens()
    av, bv, nv, rv = G[0:3], G[3:6], G[6:9], G[9:12]
    Fv = Rv.fraction_field()
    uu = dot(nv, sub(rv, av)) / Fv(dot(nv, bv))
    check(dot(sub(add(av, mul(uu, bv)), rv), nv) == 0,
          '17.57 u = <n, rho - a>/<n, b>: the generator is orthogonal to n')

    # 17.58: sin v = (c0/b) sin u, cos v = W/b, W^2 = b^2 - c0^2 sin^2 u.
    I8, F8, g8 = ring('a,b,c0,C,S,W,t', lambda g: [
        g['C'] ** 2 + g['S'] ** 2 - 1,
        g['W'] ** 2 - g['b'] ** 2 + g['c0'] ** 2 * g['S'] ** 2])
    a8, b8, c0, C, S, W, t = (g8[nm] for nm in 'a b c0 C S W t'.split())
    r1 = (a8, b8 * C, c0 * S)
    cv, sv = W / b8, c0 / b8 * S
    r2 = (-a8, c0 * cv, b8 * sv)
    check(vanishes(I8, r1[1] ** 2 / b8 ** 2 + r1[2] ** 2 / c0 ** 2 - 1)
          and vanishes(I8, r2[1] ** 2 / c0 ** 2 + r2[2] ** 2 / b8 ** 2 - 1)
          and vanishes(I8, cv ** 2 + sv ** 2 - 1),
          '17.58 the points on the two ellipses')
    Rr = add(r1, mul(t, (2 * a8, b8 * C - c0 / b8 * W, F8(0))))
    check(r1[2] == r2[2] and subst(F8, Rr[2], {}) == c0 * S
          and tuple(subst(F8, x, {'t': F8(-1)}) for x in Rr) == r2,
          '17.58 R = (a + 2av, b cos u + v(b cos u -+ (c/b) sqrt(...)), '
          'c sin u) joins them horizontally')

    # 17.59, 17.60.
    rr = (u * v, u ** 2 * v, u ** 3)
    check(subst(F, rr[0], {'v': F(1)}) == u and rr[2] == u ** 3
          and subst(F, rr[0], {'v': F(0)}) == 0,
          '17.59 (uv, u^2 v, u^3): v = 1 on the curve, v = 0 on Oz, z '
          'constant')
    rr = (b * v, a * v * c, (b + a * c) * (1 - v) + a * s)
    at1 = tuple(subst(F, x, {'v': F(1)}) for x in rr)
    at0 = tuple(subst(F, x, {'v': F(0)}) for x in rr)
    check(at1 == (b, a * c, a * s) and at0[:2] == (0, 0)
          and sum(sub(at1, at0)) == 0,
          '17.60 the generator joins Oz and the circle parallel to '
          'x + y + z = 0')

    # 17.61: t = tg(phi/2).
    I1, F1, g1 = ring('t,psi,lam,u,v')
    t, psi, lm, u1, v1 = (g1[nm] for nm in 't psi lam u v'.split())
    co, si = (1 - t ** 2) / (1 + t ** 2), 2 * t / (1 + t ** 2)
    u_c = 1 - t
    v_c = -si / (1 - si)
    line = add((F1(1), v_c, F1(0)), mul(lm, (u_c - 1, 1 - v_c, F1(1))))
    at = tuple(subst(F1, x, {'lam': si}) for x in line)
    check(at == (co, 0, si),
          '17.61 corrected: through (1 - tg(phi/2), 1, 1) and '
          '(1, -sin phi/(1 - sin phi), 0) meets the circle at (cos phi, 0, '
          'sin phi) (lambda = sin phi)')
    gen = add((F1(1), v1, F1(0)), mul(lm, (u1 - 1, 1 - v1, F1(1))))
    check(tuple(subst(F1, x, {'lam': F1(1)}) for x in gen) == (u1, 1, 1),
          '17.61 (1, v, 0) + lambda(u - 1, 1 - v, 1) passes through (u, 1, 1)')
    pr = add((F1(1), v1, F1(0)), mul(lm, (u1, F1(1), F1(1))))
    refuted(tuple(subst(F1, x, {'lam': F1(1)}) for x in pr) == (u1, 1, 1),
            '17.61 printed (1, v, 0) + lambda(u, 1, 1): it meets the line '
            '(u, 1, 1) only if v = 0')
    fin = (1 + psi * t, -(psi + si) / (1 - si), -psi)
    check(tuple(subst(F1, x, {'psi': -si}) for x in fin) == (co, 0, si)
          and tuple(subst(F1, x, {'psi': F1(-1)}) for x in fin)
          == (u_c, 1, 1)
          and tuple(subst(F1, x, {'psi': F1(0)}) for x in fin) == (1, v_c, 0),
          '17.61 corrected r = (1 + psi tg(phi/2), -(psi + sin phi)/(1 - '
          'sin phi), -psi)')
    pf = (1 + psi * (1 + t), -si - psi * (1 + si), -psi)
    psi0 = -si / (1 + si)
    meet = tuple(subst(F1, x, {'psi': psi0}) for x in pf)
    check(meet[1] == 0, '17.61 printed final line meets y = 0 at '
          'psi = -sin phi/(1 + sin phi)')
    refuted(meet[0] ** 2 + meet[2] ** 2 == 1,
            '17.61 printed final line: that point is on the circle')
    check(tuple(subst(F1, x, {'t': F1(1)}) for x in meet) == (0, 0, QQ(1) / 2),
          '17.61 printed final line at phi = pi/2 meets y = 0 at (0, 0, 1/2)')

    # 17.62, 17.63, 17.64.
    rho = (a * c, a * s, b * v)
    Dv = make_D(F, {'c': -s, 's': c, 'v': 1})
    check(add(rho, mul(u, tuple(Dv(x) for x in rho)))
          == (a * (c - u * s), a * (s + u * c), b * (u + v)),
          '17.62 rho + u rho\' = (a(cos v - u sin v), a(sin v + u cos v), '
          'b(u + v))')
    Rc = PolynomialRing(QQ, 'a,c,t,x0,y0')
    a_, c_, t_, x0, y0 = Rc.gens()
    pt = (t_ * x0, t_ * y0, -c_ + t_ * c_)
    lem = (x0 ** 2 + y0 ** 2) ** 2 - a_ ** 2 * (x0 ** 2 - y0 ** 2)
    val = (c_ ** 2 * (pt[0] ** 2 + pt[1] ** 2) ** 2
           - a_ ** 2 * (pt[0] ** 2 - pt[1] ** 2) * (pt[2] + c_) ** 2)
    check(val == c_ ** 2 * t_ ** 4 * lem,
          '17.63 c^2 (x^2 + y^2)^2 = a^2 (x^2 - y^2)(z + c)^2 on the cone')
    I4, F4, g4 = ring('xi,eta,a,v,c,s', lambda g: [
        g['c'] ** 2 + g['s'] ** 2 - 1])
    xi, eta, a4, v4, c4, s4 = (g4[nm] for nm in 'xi eta a v c s'.split())
    Rsc = (xi * c4, xi * s4, eta + a4 * v4)
    rot_back = (c4 * Rsc[0] + s4 * Rsc[1], -s4 * Rsc[0] + c4 * Rsc[1],
                Rsc[2] - a4 * v4)
    check(all_vanish(I4, sub(rot_back, (xi, 0, eta))),
          '17.64 R(u, v) is (xi, 0, eta) turned by v about Oz and moved by av '
          '(xi = u, eta = 0: the right helicoid)')


def tangent_planes():
    # 17.67.
    I, F, g = ring('a,u,v')
    a, u, v = g['a'], g['u'], g['v']
    r = (u, v, a ** 3 / (u * v))
    Du, Dv = make_D(F, {'u': 1}), make_D(F, {'v': 1})
    N = cross(tuple(Du(x) for x in r), tuple(Dv(x) for x in r))
    h = dot(r, N)
    icp = (h / N[0], h / N[1], h / N[2])
    check(icp == (3 * u, 3 * v, 3 * a ** 3 / (u * v))
          and icp[0] * icp[1] * icp[2] / 6 == 9 * a ** 3 / 2,
          '17.67 intercepts 3u, 3v, 3a^3/(uv); volume 9a^3/2')

    # 17.68.
    I, F, g = ring('a,u,W,c,s', lambda g: [
        g['c'] ** 2 + g['s'] ** 2 - 1,
        g['W'] ** 2 - g['a'] ** 2 + g['u'] ** 2])
    a, u, W, c, s = (g[nm] for nm in 'a u W c s'.split())
    Du = make_D(F, {'u': 1, 'W': -u / W})
    Dv = make_D(F, {'c': -s, 's': c})
    r = (u ** 3 * s ** 3, u ** 3 * c ** 3, W ** 3)
    N = cross(tuple(Du(x) for x in r), tuple(Dv(x) for x in r))
    m = (1 / (u * s), 1 / (u * c), 1 / W)
    check(all_vanish(I, cross(N, m)) and vanishes(I, dot(r, m) - a ** 2),
          '17.68 tangent plane x/(u sin v) + y/(u cos v) + z/sqrt(a^2 - u^2) '
          '= a^2')
    check(vanishes(I, (a ** 2 * u * s) ** 2 + (a ** 2 * u * c) ** 2
                   + (a ** 2 * W) ** 2 - a ** 6),
          '17.68 the sum of the squared intercepts is a^6')

    # 17.69: v (c, s), v1 (c1, s1).
    I, F, g = ring('a,u,u1,c,s,c1,s1', lambda g: [
        g['c'] ** 2 + g['s'] ** 2 - 1, g['c1'] ** 2 + g['s1'] ** 2 - 1])
    a, u, u1, c, s, c1, s1 = (g[nm] for nm in 'a u u1 c s c1 s1'.split())

    def r(uu, cc, ss):
        return (uu * cc, uu * ss, 2 * a * ss * cc)
    N1 = cross((c1, s1, F(0)),
               (-u1 * s1, u1 * c1, 2 * a * (c1 ** 2 - s1 ** 2)))
    r1 = r(u1, c1, s1)

    def plane(pt):
        return dot(sub(pt, r1), N1)
    cos2v1 = c1 ** 2 - s1 ** 2
    cos_sum = c * c1 - s * s1
    u_pr = u1 * cos_sum / cos2v1
    check(vanishes(I, plane(r(u_pr, c, s))),
          '17.69 u = u1 cos(v + v1)/cos 2v1 lies in the tangent plane')
    check(vanishes(I, plane(r(u, c1, s1))),
          '17.69 the generator v = v1 lies in it')
    coef = plane(r(u, c, s)).numerator().derivative(
        F.ring()('u')) / plane(r(u, c, s)).denominator()
    check(vanishes(I, coef ** 2 - 4 * a ** 2 * cos2v1 ** 2
                   * (s * c1 - c * s1) ** 2),
          '17.69 the plane equation is linear in u with coefficient '
          '+-2a cos 2v1 sin(v - v1): no other points')
    X, Y = u_pr * c, u_pr * s
    check(vanishes(I, X ** 2 + Y ** 2 - u1 / cos2v1 * (X * c1 - Y * s1)),
          '17.69 projection x^2 + y^2 = u1/cos 2v1 (x cos v1 - y sin v1)')

    # 17.70: z = x f(y/x); f0, f1, f2 = f, f', f'' at y/x.
    I, F, g = ring('x,y,f0,f1,f2')
    x, y, f0, f1, f2 = (g[nm] for nm in 'x y f0 f1 f2'.split())
    Dx = make_D(F, {'x': 1, 'f0': -y / x ** 2 * f1, 'f1': -y / x ** 2 * f2})
    Dy = make_D(F, {'y': 1, 'f0': f1 / x, 'f1': f2 / x})
    z = x * f0
    check(Dx(z) == f0 - y / x * f1 and Dy(z) == f1,
          '17.70 z_x = f - (y/x) f\', z_y = f\'')
    check(z - Dx(z) * x - Dy(z) * y == 0,
          '17.70 Z = (f - (y/x) f\') X + Y f\': through the origin')

    # 17.71: helicoid (v cos u, v sin u, k u).
    I, F, g = ring('k,v,U,c,s,lam', lambda g: [g['c'] ** 2 + g['s'] ** 2 - 1])
    k, v, U, c, s, lam = (g[nm] for nm in 'k v U c s lam'.split())
    r = (v * c, v * s, k * U)
    Du = make_D(F, {'c': -s, 's': c, 'U': 1})
    Dv = make_D(F, {'v': 1})
    N = cross(tuple(Du(x) for x in r), tuple(Dv(x) for x in r))
    m = (k * s, -k * c, v)
    check(all_vanish(I, cross(N, m))
          and vanishes(I, k * r[0] * s - k * r[1] * c + v * r[2] - k * U * v),
          '17.71 tangent plane kx sin u - ky cos u + vz - kuv = 0')
    check(add(r, mul(lam, m)) == (v * c + lam * k * s, v * s - lam * k * c,
                                  k * U + lam * v),
          '17.71 normal (v cos u + lambda k sin u, v sin u - lambda k cos u, '
          'ku + lambda v)')

    # 17.72.
    Rp = PolynomialRing(QQ, 'x,y,z,X,Y,Z')
    x, y, z, X, Y, Z = Rp.gens()
    lhs = y * z * (X - x) + x * z * (Y - y) + x * y * (Z - z)
    check(lhs == x * y * z * (X / x + Y / y + Z / z - 3),
          '17.72 X/x + Y/y + Z/z = 3')

    # 17.77, 17.78: generic vectors.
    Rv = PolynomialRing(QQ, ','.join('%s%d' % (nm, i) for nm in 'aruvp'
                                     for i in range(3)))
    G = Rv.gens()
    av, rv, ru, rw, pv = G[0:3], G[3:6], G[6:9], G[9:12], G[12:15]
    check(dot(rv, cross(av, cross(ru, rw)))
          == dot(rv, ru) * dot(av, rw) - dot(rv, rw) * dot(av, ru),
          '17.77 <r, a x (r_u x r_v)> = <r, r_u><a, r_v> - <r, r_v><a, r_u>')
    check(cross(cross(pv, av), cross(ru, av)) == mul(-det3(pv, av, ru), av),
          '17.78 (rho\' x a) x (a\' x a) = -(rho\', a, a\') a: the normals '
          'along a generator are parallel iff (rho\', a, a\') = 0')


# ---------------------------------------------------------------------------
# 17.80-17.101: envelopes of surfaces and planes.

def surface_envelopes():
    # 17.80, printed family (problem): F_alpha = 2 alpha P.
    I, F, g = ring('c,al,P,Z2')
    c, al, P, Z2 = g['c'], g['al'], g['P'], g['Z2']
    Fpr = al ** 2 * P + Z2 / c ** 2 - 1
    check(Fpr.numerator().derivative(F.ring()('al')) == 2 * al * P * c ** 2,
          '17.80 printed family: F_alpha = 2 alpha (x^2/a^2 + y^2/b^2)')
    refuted(subst(F, Fpr, {'al': F(0), 'P': F(1), 'Z2': QQ(1) / 4}) == 0,
            '17.80 printed envelope: its point x = a, y = 0, z = 1/2 has '
            'F_alpha = 0 only for alpha = 0, and then F != 0')
    # The family alpha^2 P + z^2/(alpha^2 c^2) = 1.
    G = al ** 2 * P + Z2 / (al ** 2 * c ** 2) - 1
    Ga = 2 * al * P - 2 * Z2 / (al ** 3 * c ** 2)
    pt = {'P': 1 / (2 * al ** 2), 'Z2': al ** 2 * c ** 2 / 2}
    check(subst(F, G, pt) == 0 and subst(F, Ga, pt) == 0
          and subst(F, 4 * Z2 * P, pt) == c ** 2,
          '17.80 corrected family alpha^2(x^2/a^2 + y^2/b^2) + '
          'z^2/(alpha^2 c^2) = 1: envelope 4z^2(x^2/a^2 + y^2/b^2) = c^2')
    refuted(subst(F, 4 * Z2 * P, pt) == 1,
            '17.80 printed answer 4z^2(x^2/a^2 + y^2/b^2) = 1 for the '
            'corrected family (true only for c = +-1)')
    Gaa = 2 * P + 6 * Z2 / (al ** 4 * c ** 2)
    Rr = PolynomialRing(QQ, 'c,al,P,Z2,ia,ic')
    J = Rr.ideal([Rr(f.numerator()) for f in (G, Ga, Gaa)]
                 + [Rr('al') * Rr('ia') - 1, Rr('c') * Rr('ic') - 1])
    check(J == Rr.ideal(1),
          '17.80 F = F_alpha = F_alpha_alpha = 0 has no solution: no real '
          'edge of regression')

    # 17.81: chord y = h of the ellipse.
    R = PolynomialRing(QQ, 'a,b,x,y,z')
    a, b, x, y, z = R.gens()
    Fr = R.fraction_field()
    h = b ** 2 * y / (a ** 2 + b ** 2)
    sph = x ** 2 + (y - h) ** 2 + z ** 2 - a ** 2 * (1 - h ** 2 / b ** 2)
    sph_h = -2 * (y - h) + 2 * a ** 2 * h / b ** 2
    check(sph_h == 0 and Fr(sph) == x ** 2 + a ** 2 / (a ** 2 + b ** 2)
          * y ** 2 + z ** 2 - a ** 2,
          '17.81 envelope x^2 + a^2/(a^2 + b^2) y^2 + z^2 = a^2')

    # 17.82: theta (C, Sn), psi = 2 theta.
    I, F, g = ring('x,y,z,C,Sn', lambda g: [g['C'] ** 2 + g['Sn'] ** 2 - 1])
    x, y, z, C, Sn = (g[nm] for nm in 'x y z C Sn'.split())
    S3 = x ** 2 + y ** 2 + z ** 2
    centre = (C ** 2, C * Sn)
    check(vanishes(I, (2 * C ** 2) ** 2 + (2 * C * Sn) ** 2 - 2 * 2 * C ** 2)
          and vanishes(I, centre[0] ** 2 + centre[1] ** 2 - C ** 2),
          '17.82 the chord through O at angle theta: centre (cos^2, cos sin), '
          'radius |cos theta|')
    c2, s2 = C ** 2 - Sn ** 2, 2 * C * Sn
    Fs = S3 - x * (1 + c2) - y * s2
    check(vanishes(I, Fs - (S3 - 2 * x * centre[0] - 2 * y * centre[1])),
          '17.82 the sphere x^2 + y^2 + z^2 - x(1 + cos 2theta) '
          '- y sin 2theta '
          '= 0')
    check(vanishes(I, (x * c2 + y * s2) ** 2 + (x * s2 - y * c2) ** 2
                   - x ** 2 - y ** 2),
          '17.82 F = F_psi = 0 give (x^2 + y^2 + z^2 - x)^2 = x^2 + y^2')
    check(vanishes(I, matrix(F, [[s2, -c2], [c2, s2]]).det() - 1),
          '17.82 F_psi = F_psi_psi = 0 force x = y = 0, then z = 0: the edge '
          'is the origin')

    # 17.83.
    I, F, g = ring('p,q,m,x,z')
    p, q, m, x, z = (g[nm] for nm in 'p q m x z'.split())
    Pp = PolynomialRing(F, 'Y')
    Yv = Pp.gen()
    on1 = (p * m ** 2 / 2) * Yv ** 2 / (2 * p) + m * Yv + 1
    on2 = (q * m ** 2 / 2) * Yv ** 2 / (2 * q) + m * Yv + 1
    check(on1.discriminant() == 0 and on2.discriminant() == 0,
          '17.83 the planes (p m^2/2) x + m y + (q m^2/2) z + 1 = 0 touch '
          'both parabolas')
    y = -2 / m
    xz = 2 / m ** 2          # p x + q z
    check((m ** 2 / 2) * xz + m * y + 1 == 0 and m * xz + y == 0,
          '17.83 the plane and its m-derivative p m x + y + q m z vanish at '
          'y = -2/m, px + qz = 2/m^2')
    check(y ** 2 == 2 * xz, '17.83 envelope y^2 = 2px + 2qz, parameter '
          'sqrt(p^2 + q^2)')

    # 17.86: torus.
    I, F, g = ring('a,b,rr,z,c,s', lambda g: [g['c'] ** 2 + g['s'] ** 2 - 1])
    a, b, rr, z, c, s = (g[nm] for nm in 'a b rr z c s'.split())
    x, y = rr * c, rr * s
    Fam = (x - b * c) ** 2 + (y - b * s) ** 2 + z ** 2 - a ** 2
    Famphi = 2 * b * (x * s - y * c)
    check(Famphi == 0 and vanishes(I, Fam - ((rr - b) ** 2 + z ** 2 - a ** 2)),
          '17.86 F_phi = 0 at (rho cos phi, rho sin phi, z), where '
          'F = (rho - b)^2 + z^2 - a^2')
    tor = (x ** 2 + y ** 2 + z ** 2 + b ** 2 - a ** 2) ** 2 \
        - 4 * b ** 2 * (x ** 2 + y ** 2)
    check(vanishes(I, tor - Fam * (Fam + 4 * b * rr)),
          '17.86 torus (x^2 + y^2 + z^2 + b^2 - a^2)^2 - 4b^2(x^2 + y^2) = 0')
    check(vanishes(I, matrix(F, [[s, -c], [c, s]]).det() - 1),
          '17.86 F_phi = F_phi_phi = 0 force x = y = 0: edge z^2 = a^2 - b^2 '
          '(two points for a > b, the origin for a = b)')
    P3 = PolynomialRing(QQ, 'a,b,x,y,z')
    a_, b_, x_, y_, z_ = P3.gens()
    fam_pr = (x_ - b_) ** 2 + y_ - b_ * 0 + z_ ** 2 - a_ ** 2
    refuted(fam_pr.coefficient({y_: 2}) == 1,
            '17.86 printed "(x - b cos phi)^2 + y - b sin^2 phi + z^2 - a^2": '
            'at phi = 0 it is no sphere')

    # 17.87.
    R = PolynomialRing(QQ, 'x,y,z,u')
    x, y, z, u = R.gens()
    S = x ** 2 + y ** 2 + z ** 2
    Fu = S - 2 * u ** 3 * x - 2 * u ** 2 * y - 2 * u * z
    Gu = 3 * u ** 2 * x + 2 * u * y + z
    check(Fu.derivative(u) == -2 * Gu
          and Gu.derivative(u) == 6 * u * x + 2 * y,
          '17.87 F_u = -2(3u^2 x + 2uy + z), then 6ux + 2y')
    res = Fu.resultant(Gu, u)
    A = 9 * x * S + 2 * z * y
    B = 12 * x * z - 4 * y ** 2
    Pc = 3 * x * A ** 2 + 2 * y * A * B + z * B ** 2
    check(9 * res == Pc, '17.87 envelope 3x(9xS + 2zy)^2 + 2y(9xS + 2zy)'
          '(12xz - 4y^2) + z(12xz - 4y^2)^2 = 0 (the resultant)')
    Pp = 3 * x * (9 * x * S - 2 * z * y) ** 2 \
        + 2 * y * (9 * x * S - 2 * z * y) - B + z * B ** 2
    refuted(res.divides(Pp), '17.87 printed envelope polynomial')
    Fq = PolynomialRing(QQ, 'u').fraction_field()
    uq = Fq.gen()
    den = 9 * uq ** 4 + 9 * uq ** 2 + 1
    ex, ey, ez = 2 * uq ** 3 / den, -6 * uq ** 4 / den, 6 * uq ** 5 / den
    check(all(f(ex, ey, ez, uq) == 0 for f in (Fu, Gu, 6 * u * x + 2 * y)),
          '17.87 the edge (2u^3, -6u^4, 6u^5)/(9u^4 + 9u^2 + 1)')
    Se = ex ** 2 + ey ** 2 + ez ** 2
    check(27 * ex ** 2 * Se - 4 * ey ** 3 + 18 * ex * ey * ez == 0
          and ey ** 2 - 3 * ex * ez == 0 and -ey / (3 * ex) == uq,
          '17.87 u = -y/3x; edge 27x^2 S - 4y^3 + 18xyz = 0, y^2 - 3xz = 0')

    # 17.88, 17.89: X on the unit sphere.
    I, F, g = ring('l,X1,X2,X3', lambda g: [
        g['X1'] ** 2 + g['X2'] ** 2 + g['X3'] ** 2 - 1])
    l, X1, X2, X3 = (g[nm] for nm in 'l X1 X2 X3'.split())
    Xs = (X1, X2, X3)
    semi = tuple(l * t ** 2 for t in Xs)
    pt = tuple(l * t ** 3 for t in Xs)
    check(vanishes(I, sum(semi) - l)
          and vanishes(I, sum(p ** 2 / A ** 2 for p, A in zip(pt, semi)) - 1)
          and all(-2 * p ** 2 / A ** 3 == -2 / l for p, A in zip(pt, semi)),
          '17.88 (l X_i^3) lies on the ellipsoid with semi-axes l X_i^2 '
          '(sum l) and F_a = F_b = F_c: an envelope point; x_i^(2/3) = '
          'l^(2/3) X_i^2')
    check(vanishes(I, sum(p / (l * t) for p, t in zip(pt, Xs)) - 1)
          and vanishes(I, sum((l * t) ** 2 for t in Xs) - l ** 2)
          and all(-p / (l * t) ** 2 == -t / l for p, t in zip(pt, Xs)),
          '17.89 the plane sum x_i/(a X_i) = 1 (squared intercepts sum a^2) '
          'touches x^(2/3) + y^(2/3) + z^(2/3) = a^(2/3) at (a X_i^3)')
    # 17.90.
    Ra = PolynomialRing(QQ, 'a').fraction_field()
    a = Ra.gen()
    kk = 2 * a ** 3 / 9
    check(27 * kk / 6 == a ** 3,
          '17.90 the tangent plane of xyz = k cuts the intercepts 3x, 3y, 3z: '
          'volume 9k/2 = a^3 for k = 2a^3/9')

    # 17.91.
    R = PolynomialRing(QQ, 'x,y,z')
    x, y, z = R.gens()
    Fr = R.fraction_field()
    alpha = -y / (2 * x)
    check(Fr(x * alpha ** 2 + y * alpha + z) * 4 * x == 4 * x * z - y ** 2,
          '17.91 envelope y^2 = 4xz; edge 2x = 0, y = 0, z = 0')

    # 17.92: (c, s) of alpha, A = alpha.
    I, F, g = ring('C,A,c,s', lambda g: [g['c'] ** 2 + g['s'] ** 2 - 1])
    C, A, c, s = (g[nm] for nm in 'C A c s'.split())
    D = make_D(F, {'A': 1, 'c': -s, 's': c})
    X, Y, Z = C * c, C * s, C * A
    fam = X * s - Y * c + Z - A * C
    fa = X * c + Y * s - C
    faa = -X * s + Y * c
    check(all_vanish(I, [fam, fa, faa]),
          '17.92 edge x = C cos alpha, y = C sin alpha, z = C alpha')
    N = (s, -c, F(1))
    edge = plane_edge(F, D, N, -A * C)
    check(all_vanish(I, sub(edge, (X, Y, Z))), '17.92 the edge is unique')


def plane_families():
    # 17.95: |n| = 1, <n, n'> = 0.
    R = PolynomialRing(QQ, 'n1,n2,n3,m1,m2,m3,D0,D1,lam')
    n1, n2, n3, m1, m2, m3, D0, D1, lam = R.gens()
    I = R.ideal([n1 ** 2 + n2 ** 2 + n3 ** 2 - 1, n1 * m1 + n2 * m2 + n3 * m3])
    F = R.fraction_field()
    n, m = (n1, n2, n3), (m1, m2, m3)
    r = add(mul(-D0, n), mul(-D1 / F(dot(m, m)), m), mul(lam, cross(n, m)))
    check(vanishes(I, dot(r, n) + D0) and vanishes(I, dot(r, m) + D1),
          '17.95 r = -D n - D\' n\'/|n\'|^2 + lambda n x n\' satisfies '
          '<r, n> + D = 0, <r, n\'> + D\' = 0')
    Rg = PolynomialRing(QQ, ','.join('%s%d' % (nm, i) for nm in 'pqwr'
                                     for i in range(3)))
    G = Rg.gens()
    p, q, w, rr = G[0:3], G[3:6], G[6:9], G[9:12]
    lhs = mul(det3(p, q, w), rr)
    rhs = add(mul(dot(rr, p), cross(q, w)), mul(dot(rr, q), cross(w, p)),
              mul(dot(rr, w), cross(p, q)))
    check(lhs == rhs, '17.95 r (n, n\', n\'\') = <r, n> n\' x n\'\' + '
          '<r, n\'> n\'\' x n + <r, n\'\'> n x n\' (the edge)')

    # 17.96.
    I, F, g = ring('a,b,al')
    a, b, al = g['a'], g['b'], g['al']
    P1 = PolynomialRing(F, 'Y')
    Y = P1.gen()
    at0 = (Y ** 2 / (4 * a)) * al - 2 * a * Y + 4 * a ** 3 / al
    P2 = PolynomialRing(F, 'X')
    X = P2.gen()
    atb = X * al - 2 * a * (X ** 2 / (4 * a)) \
        - (al ** 2 / (2 * b) + 4 * a ** 3 / (b * al)) * b + 4 * a ** 3 / al
    check(at0.discriminant() == 0 and atb.discriminant() == 0,
          '17.96 the planes touch y^2 = 4ax (z = 0) and x^2 = 4ay (z = b)')

    # 17.97.
    I, F, g = ring('u,v,c,s', lambda g: [g['c'] ** 2 + g['s'] ** 2 - 1])
    u, v, c, s = (g[nm] for nm in 'u v c s'.split())
    Du = make_D(F, {'u': 1})
    Dv = make_D(F, {'v': 1, 'c': -s, 's': c})
    r = (c - (u + v) * s, s + (u + v) * c, u + 2 * v)
    N = cross(tuple(Du(x) for x in r), tuple(Dv(x) for x in r))
    check(all_vanish(I, sub(N, mul(u + v, (s, -c, F(1))))),
          '17.97 n = (u + v)(i sin v - j cos v + k): zero on u + v = 0')
    hel = (c, s, v)
    hd = tuple(Dv(x) for x in hel)
    check(r == add(hel, mul(u + v, hd)),
          '17.97 the surface is the tangent surface of (cos v, sin v, v), '
          'the edge u + v = 0')

    # 17.98 (problem): r = rho(u) + v a(u).
    R = PolynomialRing(QQ, 'u')
    u = R.gen()
    rho = (u ** 2, 2 * u ** 3, u ** 4)
    av = (R(1) / 3, u, 2 * u ** 2 / 3)
    check(det3(tuple(x.derivative() for x in rho), av,
               tuple(x.derivative() for x in av)) == 0,
          '17.98 (rho\', a, a\') = 0: the surface is developable')

    # 17.99: x = 2au cos v, y = 2bu sin v.
    I, F, g = ring('a,b,u,c,s', lambda g: [g['c'] ** 2 + g['s'] ** 2 - 1])
    a, b, u, c, s = (g[nm] for nm in 'a b u c s'.split())
    Du = make_D(F, {'u': 1})
    Dv = make_D(F, {'c': -s, 's': c})
    r = (2 * a * u * c, 2 * b * u * s, 2 * u ** 2 * (a * c ** 2 + b * s ** 2))
    N = cross(tuple(Du(x) for x in r), tuple(Dv(x) for x in r))
    Nh = (2 * u * c, 2 * u * s, F(-1))
    check(all_vanish(I, cross(N, Nh)),
          '17.99 the normal is parallel to (2u cos v, 2u sin v, -1)')
    check(vanishes(I, dot(Nh, Nh) - (1 + 4 * u ** 2)),
          '17.99 cos^2 of the angle with xOy is 1/(1 + 4u^2): constant iff '
          'u = const')
    ch = cross(Nh, tuple(Dv(x) for x in Nh))
    check(all_vanish(I, sub(ch, (2 * u * c, 2 * u * s, 4 * u ** 2)))
          and vanishes(I, dot(ch, ch) - 4 * u ** 2 * (1 + 4 * u ** 2)),
          '17.99 the characteristics (2u cos v, 2u sin v, 4u^2) make a '
          'constant angle with Oz')
    edge = plane_edge(F, Dv, Nh, -dot(Nh, r))
    corr = (2 * (a - b) * u * c ** 3, 2 * (b - a) * u * s ** 3,
            2 * u ** 2 * ((a - 2 * b) * c ** 2 + (b - 2 * a) * s ** 2))
    check(all_vanish(I, sub(edge, corr)),
          '17.99 edge x = 2(a - b)u cos^3 v, y = 2(b - a)u sin^3 v, '
          'z = 2u^2((a - 2b) cos^2 v + (b - 2a) sin^2 v)')
    printed = (2 * (a - b) * u * c ** 2, 2 * (a - b) * u * s ** 3, corr[2])
    refuted(all_vanish(I, sub(edge, printed)),
            '17.99 printed "x = 2(a - b)u cos^2 v, y = 2(a - b)u sin^3 v"')

    # 17.100: tangent planes of az = xy along x^2 = by.
    I, F, g = ring('a,b,t')
    a, b, t = g['a'], g['b'], g['t']
    D = make_D(F, {'t': 1})
    pt = (t, t ** 2 / b, t ** 3 / (a * b))
    nrm = (pt[1], pt[0], -a)
    check(a * pt[2] == pt[0] * pt[1] and pt[0] ** 2 == b * pt[1],
          '17.100 (t, t^2/b, t^3/(ab)) on both surfaces')
    edge = plane_edge(F, D, nrm, -dot(nrm, pt))
    check(edge == [3 * t, -3 * t ** 2 / b, -t ** 3 / (a * b)],
          '17.100 edge x = 3t, y = -3t^2/b, z = -t^3/(ab)')

    # 17.101: P = sqrt(a^2 - t^2), Q = sqrt(a^4/b^2 - t^2).
    I, F, g = ring('a,b,t,P,Q', lambda g: [
        g['P'] ** 2 - g['a'] ** 2 + g['t'] ** 2,
        g['Q'] ** 2 * g['b'] ** 2 - g['a'] ** 4 + g['b'] ** 2 * g['t'] ** 2])
    a, b, t, P, Q = (g[nm] for nm in 'a b t P Q'.split())
    check(vanishes(I, t ** 2 + P ** 2 - a ** 2),
          '17.101 at z = 0 the line Xx + Y sqrt(a^2 - x^2) = a^2 touches '
          'x^2 + y^2 = a^2 at (x, sqrt(a^2 - x^2))')
    tp = (b ** 2 / a ** 2 * t, b ** 2 / a ** 2 * Q)
    check(vanishes(I, tp[0] * t + tp[1] * Q - a ** 2)
          and vanishes(I, tp[0] ** 2 + tp[1] ** 2 - b ** 2),
          '17.101 at y = 0 the line touches x^2 + z^2 = b^2 at '
          '(b^2/a^2)(x, sqrt(a^4/b^2 - x^2))')
    D = make_D(F, {'t': 1, 'P': -t / P, 'Q': -t / Q})
    Yh, Zh = line_envelope(F, D, P, Q, -a ** 2)
    check(vanishes(I, Zh ** 2 - Yh ** 2 - a ** 2 * b ** 2 / (a ** 2 - b ** 2)),
          '17.101 in x = 0 the envelope is z^2 - y^2 = a^2 b^2/(a^2 - b^2), '
          'an equilateral hyperbola')


def main():
    analytic_examples()
    lemniscate()
    constant_segments()
    witch()
    rod()
    plane_problems()
    envelopes()
    space_curves()
    frame_problems()
    surfaces()
    tangent_planes()
    surface_envelopes()
    plane_families()
    print('ok section-17: %d checks' % COUNT[0])


if __name__ == '__main__':
    main()
