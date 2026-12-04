"""Section 21 (parametrizations of known two-dimensional surfaces): problems
on printed pages 157-162.  The section has no printed answers; the checks
cover the claims of the problems and the surfaces of figs. 90-93.

Run: sage -python checks/sage/section-21.py

Points of the sphere are written (X, Y, Z) = (cos t cos f, cos t sin f,
sin t), t the latitude, f the longitude; trigonometric functions are ring
variables with cos^2 + sin^2 = 1.  Real singular sets are found with exact
Groebner bases in the affine charts of the projective plane, and real roots
of the eliminating polynomials are isolated exactly (AA).

Checked (problem number in brackets):

* [21.1] r = (2(X^2 - Y^2), 4XY, 2YZ) on the sphere: the map is even, the
  sphere covers the surface twice, (t, f) and (-t, f + pi) give the same
  point; the singular points are exactly (X, Y, Z) = (+-1, 0, 0) and
  (0, 0, +-1), i.e. (t, f) = (0, 0) and t = pi/2; two different points of
  the projective plane have the same image only on Y = 0 (f = 0), as
  (X, 0, Z) and (X, 0, -Z).
* [21.2] Apery's parametrization: r(-t, f + pi) = r(t, f); for points off
  the poles the parametrization is singular exactly when
  tg t = sqrt 2 cos 3f and b = sqrt 2 sin 3f cos 3f/(1 + 2 cos^2 3f); the
  last quantity lies in [-1/sqrt 6, 1/sqrt 6] and reaches its ends, so for
  1/sqrt 6 < b < 1 (denominator 1 - b sin 3f sin 2t > 0) there are no pinch
  points and for 0 < b <= 1/sqrt 6 there are; the point (0, 0, 2/3) has
  three preimages in the projective plane for every b (a triple point on
  the axis of the threefold symmetry).
* [figs. 90, 93] the quartic map used for the whole surface in these
  figures, (x, y, z) -> (((2x^2 - y^2 - z^2)(x^2 + y^2 + z^2)
  + 2yz(y^2 - z^2) + zx(x^2 - z^2) + xy(y^2 - x^2))/2,
  sqrt 3/2 ((y^2 - z^2)(x^2 + y^2 + z^2) + zx(z^2 - x^2) + xy(y^2 - x^2)),
  w(w^3 + 4(y - x)(z - y)(x - z))/8), w = x + y + z: it is even, has no
  real singular point on the sphere (an immersion of the projective plane)
  and the point (0, 0, 1/72) of its axis has three preimages: (1, -1, 1),
  (-1, 1, 1), (-1, -1, 1) (normalized).
* [21.3, 21.8] (X^2 - Y^2, 2XZ, 2YZ, 2XY) and (u^2 - v^2, uv, uw, vw):
  E = 4(3 cos^4 t - 3 cos^2 t + 1), F = 0, G = 4 cos^2 t, the rank at the
  poles is 2, and no real point of the sphere is singular (charts); the
  image determines X^2 + Y^2 = sqrt(w^2 + z^2), hence the matrix p p^T and
  p up to sign: an embedding of the projective plane.
* [21.4 а)] e1 = (b sin u, 0, 2a cos 2u)/|R0'| is a unit vector orthogonal
  to R0' (the printed a cos 2u is refuted); R(u + pi, v) is the mirror
  image of R(u, pi - v) in z = 0, so (R_x, R_y, R_z^2) is defined on the
  Klein bottle.
* [21.4 б)] r_a(u + 2pi, -v) = r_a(u, v); in cylindrical coordinates
  r_u x r_v = (rho g_v, g_u f_v - f_u g_v, -rho f_v) with
  g_u f_v - f_u g_v = sin 2v (1 + 4 cos 2v)/4 and (f_v, g_v) != 0, so the
  singular points are those with rho = 0 and that factor 0; since
  sin^2 v + sin^2 2v <= 25/16 with equality at cos 2v = -1/4, the map is an
  immersion exactly when |a| > 5/4.  The printed "a is a real number" is
  refuted: explicit singular points for a = 0, 1, 5/4.
* [21.5] r(t, f + 2pi) = r(-t, f); E = 1, F = 0, G = (1 + t sin(f/2))^2
  + t^2/4; rho = |(x, y)| and (rho - 1, z) recover (t, f): an embedding for
  |t| < 1, in particular for t in (-1/2, 1/2).
* [21.7] the parametrization satisfies the equation; off the z-axis every
  solution with K = k1 cos^2 f + k2 sin^2 f != 0 is reached.  Claim а)
  fails as printed: the whole z-axis solves the equation, while the
  parametrization reaches only z = 0 and 2/max(k1, k2) <= z <=
  2/min(k1, k2) on it (k1, k2 > 0); for k1 k2 < 0 also the lines z = 0 in
  the directions K = 0.  б): the singular points of the parametrization
  are t = -pi/2 (the edge sent to the origin, polar coordinates) and
  t = pi/2, f = 0, pi/2, pi, 3pi/2 (the pinch points at the ends of the
  double segment).  в): the printed square -pi/2 <= t <= pi/2,
  0 <= f <= pi is refuted: its image lies in y >= 0 (k1, k2 > 0), while
  the surface is symmetric in y, and its sides f = 0, pi go to the two
  halves of one circle; in the corrected rectangle -pi/2 <= t <= 3pi/2,
  0 <= f <= pi the points (t, pi) and (pi - t, 0) have the same image, so
  it glues into a Moebius band (its sides t = -pi/2, 3pi/2 go to the
  origin), and it reaches y < 0.

Not established here: 21.4 а) for the printed numerical parameters (a
numerical matter), 21.6 (no computation; the infimum in б) is not
computed), the smoothness of Apery's surface
at the image of the poles beyond the first order, and the number of triple
points of the two Boy surfaces apart from the one on the axis.
"""
from sage.all import AA, QQ, QuadraticField, PolynomialRing, matrix

COUNT = [0]


def check(condition, label):
    """The book's statement (or our corrected reading) holds."""
    assert bool(condition), label
    COUNT[0] += 1


def refuted(condition, label):
    """The printed reading must fail: it is kept as a refuted check."""
    assert not bool(condition), 'printed reading unexpectedly holds: ' + label
    COUNT[0] += 1


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def cross(a, b):
    return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2],
            a[0] * b[1] - a[1] * b[0])


def real_points(polys, R2):
    """Number of real solutions of polys in QQ[X, Y] (None if the ideal is
    not zero-dimensional)."""
    J = R2.ideal(polys)
    d = J.dimension()
    if d < 0:
        return 0
    if d > 0:
        return None
    return len(J.variety(AA))


def singular_charts(P, names='x,y,z'):
    """Real singular points on the sphere of an even map P of R^3: the
    bivector of the tangent plane p^perp, pushed forward by the Jacobian,
    vanishes.  Counted in the charts z = 1, (z = 0, y = 1), (1, 0, 0)."""
    R = P[0].parent()
    x, y, z = R.gens()
    Jm = matrix(R, [[f.derivative(v) for v in (x, y, z)] for f in P])
    B = {(0, 1): z, (0, 2): -y, (1, 2): x}       # t1 ^ t2 dual to p
    rows = range(len(P))
    conds = []
    for i in rows:
        for j in rows:
            if i < j:
                conds.append(sum(Jm.matrix_from_rows_and_columns(
                    [i, j], [k, l]).det() * B[(k, l)] for (k, l) in B))
    R2 = PolynomialRing(QQ, 'X,Y', order='lex')
    X, Y = R2.gens()
    counts = []
    for sub in [(X, Y, 1), (X, 1, 0), (1, 0, 0)]:
        polys = [R2(c(*sub)) for c in conds]
        if all(p == 0 for p in polys):
            counts.append(None)
        else:
            counts.append(real_points(polys, R2))
    return counts, conds


# ---------------------------------------------------------------- 21.1

def cross_cap_sphere():
    R = PolynomialRing(QQ, 'C,S,c,s')
    C, S, c, s = R.gens()
    J = R.ideal([C ** 2 + S ** 2 - 1, c ** 2 + s ** 2 - 1])
    X, Y, Z = C * c, C * s, S
    printed = ((1 + (C ** 2 - S ** 2)) * (c ** 2 - s ** 2),
               (1 + (C ** 2 - S ** 2)) * 2 * s * c, 2 * S * C * s)
    quad = (2 * (X ** 2 - Y ** 2), 4 * X * Y, 2 * Y * Z)
    check(all(J.reduce(a - b) == 0 for a, b in zip(printed, quad)),
          '21.1 r = (2(X^2 - Y^2), 4XY, 2YZ) on the sphere')
    flip = {C: C, S: -S, c: -c, s: -s}             # (t, f) -> (-t, f + pi)
    check(all(p.subs(flip) == p for p in printed)
          and (X.subs(flip), Y.subs(flip), Z.subs(flip)) == (-X, -Y, -Z),
          '21.1 (t, f) and (-t, f + pi): antipodal points, the same image')
    R3 = PolynomialRing(QQ, 'x,y,z')
    x, y, z = R3.gens()
    P = [x ** 2 - y ** 2, 2 * x * y, y * z]
    counts, conds = singular_charts(P)
    # chart z = 1 has no real singular point; chart (x, 1, 0) neither; the
    # point (1, 0, 0) is singular; (0, 0, 1) is in the chart z = 1 as x = y = 0
    R2 = PolynomialRing(QQ, 'X,Y', order='lex')
    Xc, Yc = R2.gens()
    Jz = R2.ideal([R2(cnd(Xc, Yc, 1)) for cnd in conds])
    V = Jz.variety(AA)
    check(len(V) == 1 and all(val == 0 for val in V[0].values()),
          '21.1 chart z = 1: the only singular point is (0, 0, 1) (t = pi/2)')
    check(counts[1] == 0, '21.1 chart (x, 1, 0): no singular point')
    check(all(cnd(1, 0, 0) == 0 for cnd in conds),
          '21.1 (1, 0, 0), i.e. (t, f) = (0, 0), is singular')
    # double points: P(p) = P(q) for real p != +-q forces Y = 0 and
    # q = (X, 0, -Z) up to sign.  The first two components agree iff
    # (x2 + i y2)^2 = (x1 + i y1)^2; over the reals this is the identity
    # below with a product of two sums of squares.
    Rd = PolynomialRing(QQ, 'x1,y1,z1,x2,y2,z2')
    x1, y1, z1, x2, y2, z2 = Rd.gens()
    Pd = lambda a, b, cc: [a ** 2 - b ** 2, 2 * a * b, b * cc]
    d1, d2, d3 = [u - w for u, w in zip(Pd(x1, y1, z1), Pd(x2, y2, z2))]
    check(d1 ** 2 + d2 ** 2 == ((x1 - x2) ** 2 + (y1 - y2) ** 2)
          * ((x1 + x2) ** 2 + (y1 + y2) ** 2),
          '21.1 equal first two components iff (x2, y2) = +-(x1, y1)')
    sph = z1 ** 2 - z2 ** 2          # equal on the sphere once (x, y) agree
    plus = {x2: x1, y2: y1}
    minus = {x2: -x1, y2: -y1}
    check(d3.subs(plus) == y1 * (z1 - z2) and sph == (z1 - z2) * (z1 + z2)
          and d3.subs(minus) == y1 * (z1 + z2),
          '21.1 then y1 (z1 -+ z2) = 0 with z2 = +-z1: a point other than '
          '+-p exists only for Y = 0, namely (X, 0, -Z) ~ (-X, 0, Z)')
    check(all(f.subs({y1: 0, z1: -z1}) == f.subs({y1: 0}) for f in
              Pd(x1, y1, z1)),
          '21.1 (X, 0, Z) and (X, 0, -Z) have the same image: the double '
          'curve is f = 0, the segment between the pinch points')


# ---------------------------------------------------------------- 21.2

def apery_boy():
    K = QuadraticField(2, 'q2')
    q2 = K.gen()
    R = PolynomialRing(K, 'b,C,S,c,s', order='lex')
    b, C, S, c, s = R.gens()
    circ = [C ** 2 + S ** 2 - 1, c ** 2 + s ** 2 - 1]
    Jc = R.ideal(circ)
    sin3, cos3 = 3 * s - 4 * s ** 3, 4 * c ** 3 - 3 * c
    D = 1 - b * sin3 * 2 * S * C
    r1, r2 = q2 / 3, QQ(2) / 3
    N = [C ** 2 * r1 * (c ** 2 - s ** 2) + S * C * r2 * c,
         C ** 2 * r1 * 2 * s * c - S * C * r2 * s, C ** 2]
    flip = {S: -S, c: -c, s: -s}
    check(all(f.subs(flip) == f for f in N) and D.subs(flip) == D,
          '21.2 r(-t, f + pi) = r(t, f): the sphere covers the surface twice')

    def dth(f):
        return f.derivative(C) * (-S) + f.derivative(S) * C

    def dph(f):
        return f.derivative(c) * (-s) + f.derivative(s) * c
    # r = N/D is singular at a point with D != 0 iff the 3 x 4 matrix of
    # (N, D) and its derivatives has rank < 3
    M = matrix(R, [N + [D], [dth(x) for x in N + [D]],
                   [dph(x) for x in N + [D]]])
    minors = M.minors(3)
    m0 = [m for m in minors if m.degree(b) == 0 and m != 0][0]
    curve = S - q2 * cos3 * C
    # m0 = kappa C^3 (S - sqrt2 cos3f C) modulo the circles
    kappa = None
    for cand in [QQ(-4) / 9, QQ(4) / 9]:
        if Jc.reduce(m0 - cand * C ** 3 * curve) == 0:
            kappa = cand
    check(kappa is not None, '21.2 the b-free minor is a nonzero constant '
          'times cos^3 t (sin t - sqrt2 cos 3f cos t)')
    I = R.ideal(circ + [curve] + minors)
    target = R.ideal(circ + [curve, b - q2 * C ** 2 * sin3 * cos3])
    check(I == target,
          '21.2 off the poles: singular iff tg t = sqrt2 cos 3f and '
          'b = sqrt2 cos^2 t sin 3f cos 3f')
    # on the curve cos^2 t = 1/(1 + 2 cos^2 3f):
    check(R.ideal(circ + [curve]).reduce(C ** 2 * (1 + 2 * cos3 ** 2) - 1) == 0,
          '21.2 on the curve cos^2 t (1 + 2 cos^2 3f) = 1')
    # 1/6 - b^2 = (4 cos^2 3f - 1)^2/(6 (1 + 2 cos^2 3f)^2) >= 0
    Rt = PolynomialRing(QQ, 'u3,v3')
    u3, v3 = Rt.gens()          # u3 = cos 3f, v3 = sin 3f
    Jt = Rt.ideal([u3 ** 2 + v3 ** 2 - 1])
    check(Jt.reduce((1 + 2 * u3 ** 2) ** 2 - 12 * v3 ** 2 * u3 ** 2
                    - (4 * u3 ** 2 - 1) ** 2) == 0,
          '21.2 (1 + 2c^2)^2 - 12 s^2 c^2 = (4c^2 - 1)^2: |b| <= 1/sqrt 6 '
          'on the singular set, equality at cos^2 3f = 1/4')
    # b = 1/sqrt 6 is reached: cos 3f = 1/2, sin 3f = sqrt3/2
    bb = AA(2).sqrt() * (AA(3).sqrt() / 2) * QQ(1) / 2 / (1 + 2 * QQ(1) / 4)
    check(bb == 1 / AA(6).sqrt(), '21.2 the value 1/sqrt 6 is attained: for '
          'b <= 1/sqrt 6 pinch points exist')
    # triple point on the axis: sin 3f = 0, tg t = -+ r1/r2 = -+ 1/sqrt 2
    pts = []
    for f3 in [0, 1, 2, 3, 4, 5]:            # f = f3 pi/3
        cc = [AA(1), AA(1) / 2, AA(-1) / 2, AA(-1), AA(-1) / 2, AA(1) / 2][f3]
        ss = [AA(0), AA(3).sqrt() / 2, AA(3).sqrt() / 2, AA(0),
              -AA(3).sqrt() / 2, -AA(3).sqrt() / 2][f3]
        e3 = 1 if f3 % 2 == 0 else -1         # cos 3f
        tg = -e3 * (AA(2).sqrt() / 3) / (QQ(2) / 3)
        Cv = 1 / (1 + tg ** 2).sqrt()
        Sv = tg * Cv
        Nv = [Cv ** 2 * AA(2).sqrt() / 3 * (cc ** 2 - ss ** 2)
              + Sv * Cv * QQ(2) / 3 * cc,
              Cv ** 2 * AA(2).sqrt() / 3 * 2 * ss * cc
              - Sv * Cv * QQ(2) / 3 * ss, Cv ** 2]
        pts.append(((Cv * cc, Cv * ss, Sv), Nv))
    check(all(Nv == [0, 0, QQ(2) / 3] for _, Nv in pts),
          '21.2 six points (three antipodal pairs) go to (0, 0, 2/3), '
          'where sin 3f = 0 and the denominator is 1')
    classes = []
    for p, _ in pts:
        if not any(all(a == b_ for a, b_ in zip(p, q)) or
                   all(a == -b_ for a, b_ in zip(p, q)) for q in classes):
            classes.append(p)
    check(len(classes) == 3, '21.2 (0, 0, 2/3) is a triple point: three '
          'points of the projective plane')


def figure_model():
    R3 = PolynomialRing(QQ, 'x,y,z')
    x, y, z = R3.gens()
    w = x + y + z
    q = x ** 2 + y ** 2 + z ** 2
    P = [((2 * x ** 2 - y ** 2 - z ** 2) * q + 2 * y * z * (y ** 2 - z ** 2)
          + z * x * (x ** 2 - z ** 2) + x * y * (y ** 2 - x ** 2)) / 2,
         (y ** 2 - z ** 2) * q + z * x * (z ** 2 - x ** 2)
         + x * y * (y ** 2 - x ** 2),      # the factor sqrt3/2 dropped
         w * (w ** 3 + 4 * (y - x) * (z - y) * (x - z)) / 8]
    check(all(f.is_homogeneous() and f.degree() == 4 for f in P),
          'figs. 90, 93: the map is a quartic form, even on the sphere')
    counts, _ = singular_charts(P)
    check(counts == [0, 0, 0],
          'figs. 90, 93: no real singular point on the sphere: an immersion '
          'of the projective plane')
    imgs = [tuple(f(*p) / 9 for f in P) for p in [(1, -1, 1), (-1, 1, 1),
                                                  (-1, -1, 1)]]
    check(all(i == (0, 0, QQ(1) / 72) for i in imgs),
          'figs. 90, 93: (1, -1, 1), (-1, 1, 1), (-1, -1, 1) (normalized) go '
          'to (0, 0, 1/72): a triple point on the axis')
    check(tuple(f(1, 1, 1) / 9 for f in P) == (0, 0, QQ(9) / 8),
          'figs. 90, 93: (1, 1, 1)/sqrt 3 goes to the top (0, 0, 9/8) of the '
          'axis')


# ---------------------------------------------------------------- 21.3, 21.8

def veronese():
    R = PolynomialRing(QQ, 'C,S,c,s')
    C, S, c, s = R.gens()
    J = R.ideal([C ** 2 + S ** 2 - 1, c ** 2 + s ** 2 - 1])

    def dth(f):
        return f.derivative(C) * (-S) + f.derivative(S) * C

    def dph(f):
        return f.derivative(c) * (-s) + f.derivative(s) * c
    r = [C ** 2 * (c ** 2 - s ** 2), 2 * S * C * c, 2 * S * C * s,
         C ** 2 * 2 * s * c]
    X, Y, Z = C * c, C * s, S
    check(all(J.reduce(a - b) == 0 for a, b in zip(
        r, [X ** 2 - Y ** 2, 2 * X * Z, 2 * Y * Z, 2 * X * Y])),
        '21.3 r = (X^2 - Y^2, 2XZ, 2YZ, 2XY)')
    rt, rp = [dth(f) for f in r], [dph(f) for f in r]
    E, F, G = dot(rt, rt), dot(rt, rp), dot(rp, rp)
    check(J.reduce(E - 4 * (3 * C ** 4 - 3 * C ** 2 + 1)) == 0
          and J.reduce(F) == 0 and J.reduce(G - 4 * C ** 2) == 0,
          '21.3 E = 4(3cos^4 t - 3cos^2 t + 1) > 0, F = 0, G = 4cos^2 t')
    R3 = PolynomialRing(QQ, 'x,y,z')
    x, y, z = R3.gens()
    P = [x ** 2 - y ** 2, 2 * x * z, 2 * y * z, 2 * x * y]
    counts, _ = singular_charts(P)
    check(counts == [0, 0, 0], '21.3 no real singular point on the sphere, '
          'the poles included')
    w_, z_ = P[0], P[3]
    check((x ** 2 + y ** 2) ** 2 == w_ ** 2 + z_ ** 2,
          '21.3 (X^2 + Y^2)^2 = w^2 + z^2: the image gives X^2 + Y^2, hence '
          'all X_i X_j, hence p up to sign')
    P8 = [x ** 2 - y ** 2, x * y, x * z, y * z]
    check(P8 == [P[0], P[3] / 2, P[1] / 2, P[2] / 2],
          '21.8 the map is that of 21.3 with coordinates halved and permuted')
    counts8, _ = singular_charts(P8)
    check(counts8 == [0, 0, 0], '21.8 a regular immersion of the sphere')


# ---------------------------------------------------------------- 21.4, 21.5

def klein_bottles():
    R = PolynomialRing(QQ, 'a,b,c,s,c2,s2,rho,cv,sv')
    a, b, c, s, c2, s2, rho, cv, sv = R.gens()
    J = R.ideal([c ** 2 + s ** 2 - 1, c2 - (c ** 2 - s ** 2), s2 - 2 * s * c,
                 cv ** 2 + sv ** 2 - 1])
    R0p = (2 * a * c2, 0, -b * s)                 # R0'(u)
    e1 = (b * s, 0, 2 * a * c2)                   # times 1/|R0'|
    check(J.reduce(dot(e1, R0p)) == 0 and J.reduce(dot(e1, e1)
                                                   - dot(R0p, R0p)) == 0,
          '21.4 а) e1 = (b sin u, 0, 2a cos 2u)/|R0\'| is a unit vector '
          'orthogonal to R0\'')
    refuted(J.reduce(dot((b * s, 0, a * c2), R0p)) == 0,
            '21.4 а) printed reading e1 = (b sin u, 0, a cos 2u)/|R0\'|')
    # u -> u + pi: c, s -> -c, -s (c2, s2 unchanged); v -> pi - v
    Rv = lambda cc, ss, cvv, svv: tuple(
        r0 + rho * (e * cvv) + rho * (e2 * svv)
        for r0, e, e2 in zip((a * s2, 0, b * cc), (b * ss, 0, 2 * a * c2),
                             (0, 1, 0)))
    A = Rv(-c, -s, cv, sv)          # R(u + pi, v) (rho has period pi)
    B = Rv(c, s, -cv, sv)           # R(u, pi - v)
    check(A[0] == B[0] and A[1] == B[1] and A[2] == -B[2],
          '21.4 а) R(u + pi, v) is the mirror image of R(u, pi - v) in z = 0: '
          'r = (R_x, R_y, R_z^2) is defined on the Klein bottle')
    # б): (f, g) = rotation by u/2 of (sin v, sin 2v)
    Rb = PolynomialRing(QQ, 'a,ch,sh,cv,sv')
    a, ch, sh, cv, sv = Rb.gens()                 # ch = cos(u/2), sh = sin(u/2)
    Jb = Rb.ideal([ch ** 2 + sh ** 2 - 1, cv ** 2 + sv ** 2 - 1])
    s2v, c2v = 2 * sv * cv, cv ** 2 - sv ** 2
    f = ch * sv - sh * s2v
    g = sh * sv + ch * s2v
    du = lambda h: (h.derivative(ch) * (-sh) + h.derivative(sh) * ch) / 2
    dv = lambda h: h.derivative(cv) * (-sv) + h.derivative(sv) * cv
    cu, su = ch ** 2 - sh ** 2, 2 * sh * ch
    rho = a + f
    r = (rho * cu, rho * su, g)
    # (u + 2pi, -v): ch, sh -> -ch, -sh; sv -> -sv
    tw = {ch: -ch, sh: -sh, sv: -sv}
    check(all(x.subs(tw) == x for x in r),
          '21.4 б) r_a(u + 2pi, -v) = r_a(u, v): a Klein bottle')
    ru = [du(x) for x in r]
    rv = [dv(x) for x in r]
    cr = cross(ru, rv)
    # frame e_rho = (cu, su, 0), e_u = (-su, cu, 0), e_z
    er, eu = (cu, su, 0), (-su, cu, 0)
    comp = (dot(cr, er), dot(cr, eu), cr[2])
    Dfac = du(g) * dv(f) - du(f) * dv(g)
    check(Jb.reduce(comp[0] - rho * dv(g)) == 0
          and Jb.reduce(comp[1] - Dfac) == 0
          and Jb.reduce(comp[2] + rho * dv(f)) == 0,
          '21.4 б) r_u x r_v = (rho g_v, g_u f_v - f_u g_v, -rho f_v)')
    check(Jb.reduce(Dfac - (sv * cv + 2 * s2v * c2v) / 2) == 0,
          '21.4 б) g_u f_v - f_u g_v = (sin v cos v + 2 sin 2v cos 2v)/2')
    check(Jb.reduce(dv(f) ** 2 + dv(g) ** 2 - (cv ** 2 + 4 * c2v ** 2)) == 0
          and Jb.reduce(c2v + 1 - 2 * cv ** 2) == 0,
          '21.4 б) (f_v, g_v) != 0 (cos v = 0 gives cos 2v = -1): singular '
          'iff rho = 0 and the factor vanishes')
    check(Jb.reduce(f ** 2 + g ** 2 - (sv ** 2 + s2v ** 2)) == 0,
          '21.4 б) |rho - a| <= sqrt(sin^2 v + sin^2 2v)')
    Rs = PolynomialRing(QQ, 'q')
    qq = Rs.gen()                                  # q = sin^2 v
    check(QQ(25) / 16 - (qq + 4 * qq * (1 - qq)) == (2 * qq - QQ(5) / 4) ** 2,
          '21.4 б) sin^2 v + sin^2 2v <= 25/16, equality iff sin^2 v = 5/8 '
          '(cos 2v = -1/4)')
    check(Jb.reduce(2 * Dfac - s2v * (1 + 4 * c2v) / 2) == 0,
          '21.4 б) the factor is sin 2v (1 + 4 cos 2v)/4: it vanishes at '
          'sin 2v = 0 and at cos 2v = -1/4')
    # so for |a| > 5/4 rho never vanishes and r_a is an immersion; for
    # |a| <= 5/4 there are singular points.  Explicit ones:

    def cross_at(aval, chv, shv, cvv, svv):
        return [AA(Rb(x)(aval, chv, shv, cvv, svv)) for x in cr]
    # a = 1, u = 2pi, v = pi/2: rho = 1 + cos pi = 0, sin 2v = 0
    check(all(x == 0 for x in cross_at(1, -1, 0, 0, 1)),
          '21.4 б) a = 1: r_u x r_v = 0 at (u, v) = (2pi, pi/2)')
    # a = 5/4: sin v = sqrt(5/8), cos v = sqrt(3/8) (cos 2v = -1/4),
    # w = (sin v, sin 2v), |w| = 5/4, (cos(u/2), -sin(u/2)) = -w/|w|
    svv, cvv = AA(QQ(5) / 8).sqrt(), AA(QQ(3) / 8).sqrt()
    w0, w1 = svv, 2 * svv * cvv
    chv, shv = -QQ(4) / 5 * w0, QQ(4) / 5 * w1
    check(chv ** 2 + shv ** 2 == 1
          and all(x == 0 for x in cross_at(QQ(5) / 4, chv, shv, cvv, svv)),
          '21.4 б) a = 5/4: an explicit singular point; the printed claim '
          '(any real a) holds exactly for |a| > 5/4')
    refuted(any(x != 0 for x in cross_at(0, 1, 0, 1, 0)),
            '21.4 б) printed "a is a real number": a = 0, v = 0 is singular')


def mobius():
    R = PolynomialRing(QQ, 't,ch,sh')
    t, ch, sh = R.gens()                # ch = cos(f/2), sh = sin(f/2)
    J = R.ideal([ch ** 2 + sh ** 2 - 1])
    rho = 1 + t * sh
    r = (rho * (ch ** 2 - sh ** 2), rho * 2 * sh * ch, t * ch)
    tw = {t: -t, ch: -ch, sh: -sh}      # (t, f) -> (-t, f + 2pi)
    check(all(x.subs(tw) == x for x in r),
          '21.5 r(t, f + 2pi) = r(-t, f): a Moebius band')
    df = lambda h: (h.derivative(ch) * (-sh) + h.derivative(sh) * ch) / 2
    rt = [x.derivative(t) for x in r]
    rf = [df(x) for x in r]
    E, F, G = dot(rt, rt), dot(rt, rf), dot(rf, rf)
    check(J.reduce(E - 1) == 0 and J.reduce(F) == 0
          and J.reduce(G - (rho ** 2 + t ** 2 / 4)) == 0,
          '21.5 E = 1, F = 0, G = (1 + t sin(f/2))^2 + t^2/4 > 0: '
          'an immersion')
    check(J.reduce((r[0] ** 2 + r[1] ** 2) - rho ** 2) == 0
          and J.reduce(r[2] ** 2 + (rho - 1) ** 2 - t ** 2) == 0,
          '21.5 for |t| < 1: rho = |(x, y)| = 1 + t sin(f/2) > 0 gives f mod '
          '2pi, and (rho - 1, z) = t (sin(f/2), cos(f/2)) gives (t, f/2) up '
          'to (-t, f/2 + pi): an embedding, in particular for |t| < 1/2')


# ---------------------------------------------------------------- 21.7

def cross_cap_equation():
    R = PolynomialRing(QQ, 'k1,k2,C,S,c,s')
    k1, k2, C, S, c, s = R.gens()
    J = R.ideal([C ** 2 + S ** 2 - 1, c ** 2 + s ** 2 - 1])
    K = k1 * c ** 2 + k2 * s ** 2
    F = R.fraction_field()
    x, y, z = F(C * c) / K, F(C * s) / K, F(1 + S) / K
    def eq(x, y, z, a=k1, b=k2):
        return (a * x ** 2 + b * y ** 2) * (x ** 2 + y ** 2 + z ** 2) \
            - 2 * z * (x ** 2 + y ** 2)
    check(J.reduce(eq(x, y, z).numerator()) == 0,
          '21.7 the parametrization satisfies the equation')
    # converse off the z-axis: with rho^2 = x^2 + y^2 > 0 and direction f,
    # the equation is K(rho^2 + z^2) = 2z, and then (K rho)^2 + (Kz - 1)^2 = 1
    Rr = PolynomialRing(QQ, 'Kv,rho,zv')
    Kv, rho, zv = Rr.gens()
    check((Kv * rho) ** 2 + (Kv * zv - 1) ** 2 - 1
          == Kv * (Kv * (rho ** 2 + zv ** 2) - 2 * zv),
          '21.7 а) off the axis every solution with K(f) != 0 is reached: '
          'cos t = K rho, sin t = Kz - 1')
    Rz = PolynomialRing(QQ, 'k1,k2,zz')
    a1, a2, zz = Rz.gens()
    check(eq(Rz(0), Rz(0), zz, a1, a2) == 0,
          '21.7 а) every point (0, 0, z) solves the equation')
    # on the axis the parametrization gives cos t = 0: z = 0 or z = 2/K(f)
    check(J.reduce((z - 2 / K).numerator().subs({C: 0, S: 1})) == 0
          and (z.numerator().subs({C: 0, S: -1})) == 0,
          '21.7 а) on the axis only z = 0 and z = 2/K(f), 2/max k <= z <= '
          '2/min k, are reached: the printed claim fails on the rest of the '
          'axis')
    # K = 0 directions for k1 k2 < 0 (e.g. k1 = 1, k2 = -1): the lines
    # z = 0, x = +-y solve the equation and are not reached
    check(eq(QQ(3), QQ(3), QQ(0), 1, -1) == 0,
          '21.7 а) for k1 = 1, k2 = -1 the line z = 0, x = y solves the '
          'equation (K = 0 there)')
    # singular points of the parametrization (times K^3, K != 0)
    Rf = F
    dth = lambda h: Rf(h).derivative(C) * (-S) + Rf(h).derivative(S) * C
    dph = lambda h: Rf(h).derivative(c) * (-s) + Rf(h).derivative(s) * c
    rt, rp = [dth(v) for v in (x, y, z)], [dph(v) for v in (x, y, z)]
    cr = [(v * K ** 3) for v in cross(rt, rp)]
    check(all(v.denominator() == 1 for v in cr),
          '21.7 б) K^3 r_t x r_f is a polynomial')
    cr = [R(v.numerator()) for v in cr]
    check(J.reduce(cr[2] + K * C * S) == 0,
          '21.7 б) third component -K cos t sin t: singular points need '
          'cos t = 0 or sin t = 0')
    # sin t = 0, cos t = 1: the first two components have no common zero
    # with K != 0
    Rq = PolynomialRing(QQ, 'k1,k2,c,s')
    q1, q2_, qc, qs = Rq.gens()
    comps = [Rq(v.subs({S: 0, C: 1})(q1, q2_, 1, 0, qc, qs)) for v in cr[:2]]
    Ieq = Rq.ideal(comps + [qc ** 2 + qs ** 2 - 1])
    Kq = q1 * qc ** 2 + q2_ * qs ** 2
    check(Ieq.saturation(Rq.ideal([Kq]))[0] == Rq.ideal(1),
          '21.7 б) no singular point with sin t = 0')
    top = [v.subs({S: 1, C: 0}) for v in cr[:2]]
    check(J.reduce(top[0] + 4 * (k1 - k2) * s ** 2 * c) == 0
          and J.reduce(top[1] - 4 * (k1 - k2) * c ** 2 * s) == 0,
          '21.7 б) t = pi/2: components -+4(k1 - k2) cos f sin f (sin f, '
          'cos f): singular exactly at f = 0, pi/2, pi, 3pi/2, the pinch '
          'points (0, 0, 2/k1), (0, 0, 2/k2)')
    bot = [v.subs({S: -1, C: 0}) for v in cr]
    check(all(J.reduce(v) == 0 for v in bot),
          '21.7 б) t = -pi/2: the whole edge goes to the origin (polar '
          'coordinates; there the surface is z = (k1 x^2 + k2 y^2)/2 + ...)')
    # the printed square: cos t >= 0, sin f >= 0 and K > 0 (k1, k2 > 0)
    # give y >= 0, while the equation is even in y
    check(eq(x, -y, z) == eq(x, y, z),
          '21.7 в) the surface is symmetric in y; the square of the problem '
          'gives only its half y >= 0')
    e0 = [v.subs({c: 1, s: 0}) for v in (x, y, z)]       # f = 0
    e1 = [v.subs({c: -1, s: 0}) for v in (x, y, z)]      # f = pi
    check(e1[0] == -e0[0] and e1[1] == e0[1] == 0 and e1[2] == e0[2],
          '21.7 в) the sides f = 0 and f = pi of the printed square go to the '
          'two halves x >= 0 and x <= 0 of one circle in y = 0')
    e0m = [v.subs({S: -S}) for v in e0]                  # t -> -t
    refuted(e1 == e0 or e1 == e0m,
            '21.7 в) printed square -pi/2 <= t <= pi/2: its sides f = 0 and '
            'f = pi are glued (by t -> t or t -> -t) into a Moebius band')
    # corrected: the rectangle -pi/2 <= t <= 3pi/2, 0 <= f <= pi.
    # (t, f) -> (pi - t, f + pi): cos t, sin t, cos f, sin f -> -C, S, -c, -s
    flip = {C: -C, c: -c, s: -s}
    check(all(F(v.numerator().subs(flip)) / F(v.denominator().subs(flip))
              == v for v in (x, y, z)),
          '21.7 в) (t, f) and (pi - t, f + pi) give the same point: in the '
          'rectangle -pi/2 <= t <= 3pi/2, 0 <= f <= pi the side f = pi is '
          'glued to f = 0 by t -> pi - t, a Moebius band')
    check(y.subs({C: -1, S: 0, c: 0, s: 1}) == -1 / k2,
          '21.7 в) the rectangle reaches y < 0: t = pi, f = pi/2 gives '
          'y = -1/k2')


def main():
    cross_cap_sphere()
    apery_boy()
    figure_model()
    veronese()
    klein_bottles()
    mobius()
    cross_cap_equation()
    print('ok section-21: %d checks' % COUNT[0])


if __name__ == '__main__':
    main()
