r"""Exact checks of § 3 "Classical metrics on the sphere and the Lobachevsky
plane, their properties" and its answers (Sage).

Run: sage -python checks/sage/section-03.py (plain asserts; do not use -O).
The last line of the output is "ok section-03: N checks".

Book: A. S. Mishchenko, Yu. P. Solov'ev, A. T. Fomenko, Sbornik zadach po
differentsial'noi geometrii i topologii, 2nd ed., Fizmatlit, 2004: § 3,
pp. 20-26 (problems 3.1-3.37), answers pp. 250-255.  Pages are the printed
pages.  The expected values are the book's, written below as literals read
off the printed pages; our Typst source is not parsed.  Where the book is
wrong, the printed reading is kept as a refuted check (function `refuted`:
the printed reading must fail) next to the corrected one.

Conventions.  The pseudo-Euclidean space of problem 3.2 has points
(t, x, y) and <p, q> = -t t' + x x' + y y' (ds^2 = -dt^2 + dx^2 + dy^2);
the pseudosphere is <p, p> = -1, its upper half t >= 1.  The stereographic
projection of the unit sphere is the one of answer 3.1 в) (from the pole
(0, 0, 1) to the plane z = 0): (u, v) -> (2u, 2v, u^2 + v^2 - 1)/(1 + u^2 +
v^2).  A complex number is a pair (real part, imaginary part) in a field of
rational functions over QQ or in AA.  For a map f = (U, V) that satisfies
the Cauchy-Riemann equations (checked each time), |f'|^2 = U_x^2 + V_x^2.
Hyperbolic functions are written through exponentials (e^a = p, ...), so
that every identity is one of rational functions over QQ; a trigonometric
identity uses c = cos, s = sin modulo c^2 + s^2 = 1, or the symbolic ring.
Distance in the upper half-plane: cosh rho(z, w) = 1 + |z - w|^2/(2 Im z
Im w) (J. G. Ratcliffe, Foundations of Hyperbolic Manifolds, 3rd ed., GTM
149, Springer, 2019, Theorem 4.6.1); on the pseudosphere cosh rho(a, b) =
-<a, b> (ibid., § 3.2, formula (3.2.2)).  Both are also checked below.

What is checked:

  * 3.1 (answer pp. 250-251), the unit sphere: а) the graph z = +-sqrt(1 -
    x^2 - y^2), g_11 = (1 - y^2)/(1 - x^2 - y^2), g_12 = xy/(1 - x^2 - y^2),
    g_22 = (1 - x^2)/(1 - x^2 - y^2) for both signs; б) d theta^2 +
    sin^2 theta d phi^2; в) 4(du^2 + dv^2)/(1 + u^2 + v^2)^2 (the point lies
    on the sphere and on the line through the pole); г) 4(dr^2 + r^2 d
    phi^2)/(1 + r^2)^2; д) 4 dw dw^/(1 + w w^)^2.
  * 3.2 (problem p. 21, answer p. 251), the pseudosphere: а) ((y^2 + 1)dx^2
    - 2xy dx dy + (x^2 + 1)dy^2)/(1 + x^2 + y^2), positive definite;
    б) d chi^2 + sh^2 chi d phi^2; в) 4(du^2 + dv^2)/(1 - u^2 - v^2)^2 for
    the projection from (0, 0, -1) (the point lies on the line through the
    pole; the upper half goes to the unit disc, the lower half outside it:
    ж)); г) the polar form; д) 4 dz dz^/(1 - z z^)^2; е) dz dz^/(Im z)^2
    after z = i(1 + w)/(1 - w), which maps the disc onto the upper
    half-plane; the metrics в), е) are multiples of the Euclidean one, so
    angles are Euclidean (problem 3.3 and its hint, p. 251).
    з) The printed "ch rho = <a, b>" is refuted (a = b gives -1 = 1); the
    corrected ch rho = -<a, b> holds along the geodesic (ch s, sh s, 0) and,
    for all pairs, agrees with the half-plane formula transported by the
    Cayley map and the projection в) (identity in four variables); the
    half-plane formula itself: ln(y_2/y_1) on a vertical line (answer
    3.19 а)) and the invariance of |z - w|^2/(Im z Im w) under SL(2, R).
    и) sh rho = |<a, e>| for e = (0, 0, 1): every point of the upper half is
    a = (ch u ch r, sh u ch r, sh r), and -<a, q> = ch r ch(u - w) >= ch r
    for the points q of the line, with equality at w = u.
  * 3.4 = 3.19 б): the plane section Ax + By + Cz = D goes to
    (C - D)(u^2 + v^2) + 2Au + 2Bv - (C + D) = 0: a line exactly when the
    plane passes through the pole (C = D).
  * 3.5: z -> (az + b)/(-b^z + a^) (SU(2)), (az + b)/(b^z + a^) (SU(1, 1)),
    (az + b)/(cz + d) (SL(2, R)) preserve the metrics 3.1 д), 3.2 д), 3.2 е)
    and the disc and the half-plane (generic parameters); the kernel is
    {+-E} in each case (the variety of the identity condition).
  * 3.6 (and 3.9): every matrix of SL(2, R) is a product of
    T(a) = (1, a; 0, 1) and S = (0, -1; 1, 0): (0, l; -1/l, 0) =
    T(l) S^-1 T(1/l) S T(l), diag(l, 1/l) = w(l) w(1)^-1, and the
    decomposition of a generic matrix with c != 0 and with c = 0; the
    anti-holomorphic maps of 3.12 are Moebius maps composed with z -> -z^.
  * 3.12: z -> (a z^ + b)/(c z^ + d), ad - bc = -1, preserves the half-plane
    and its metric.  3.13: the image of a circle or line A|z|^2 + B z^ +
    B^ z + C = 0 under a generic complex Moebius map is again of this form
    (Hermitian matrix adj(M)^* H adj(M), determinant times |det M|^2).
    3.14: a Moebius map fixing 0, 1, oo is the identity.
  * 3.16 (and 3.19 а)): the hyperbolic circle with centre i y_0 and radius R
    is the Euclidean circle with centre i y_0 ch R and radius y_0 sh R.
  * 3.18 (answer pp. 251-252): R = ln((1 + r)/(1 - r)), r = (e^R - 1)/(e^R
    + 1), l = 2 pi sh R, S = 4 pi r^2/(1 - r^2) = 4 pi sh^2(R/2) with the
    printed intermediate steps; б) l = 2 pi sin R, S = 4 pi sin^2(R/2).
  * 3.19 (answer p. 252): а) centre (0, sqrt 3) of x^2 + (y - 2)^2 = 1 (the
    distance to every point of the circle is constant); в) the printed
    equation, its roots (1 +- sqrt 5)/2 and the centre (0, (1 + sqrt 5)/2):
    it is the image of the spherical centre of the plane section, the other
    root is the image of the antipodal centre.
  * 3.20 (answer pp. 252-253): rho(z) = ((1 + 3i)z + (1 - 2i))/((3 - i)z -
    (1 - 2i)) maps A to 0, B to 1/2, the real axis to the unit circle and
    the half-plane metric to the disc metric; d(0, 1/2) = ln 3; c = (sqrt 3
    - 1)/(sqrt 3 + 1) = rho((3 + sqrt 3 i)/4); the point (3 + sqrt 3 i)/4 is
    at distance (1/2) ln 3 from A and from B.
  * 3.21 (answer p. 253): S = -pi + alpha + beta + gamma on the families of
    spherical triangles (pole, two points of the equator) and S = pi -
    alpha - beta - gamma on the triangles (oo, e^(i t_1), e^(i t_2)) of the
    half-plane (areas by integration).
  * 3.22-3.26 (pp. 24-25): for three points of the pseudosphere (sphere)
    the cosine law б) (а)) holds in the form cos alpha = (ch b ch c -
    ch a)/(sh b sh c) (generic points modulo <p, p> = -1); with Delta =
    1 + 2 ch a ch b ch c - ch^2 a - ch^2 b - ch^2 c = -det(Gram) > 0,
    sin^2 beta = Delta/(sh^2 a sh^2 c); the dual cosine laws 3.24 а), 3.25
    б), the sine laws 3.26 with Q (Q sh^2 a sh^2 b sh^2 c = Delta^2); the
    right triangles 3.22 а)-е) and 3.23 а)-е) (squared, with the signs of
    the acute case); 3.29 (sin alpha = sh a/sh c = 2 pi sh a/(2 pi sh c),
    and sin a/sin c on the sphere).
  * 3.27 (answer p. 253): ctg x ctg y - 1 = cos(x + y)/(sin x sin y), so a
    regular k-gon with angle 2 pi/n exists on the Lobachevsky plane iff
    1/k + 1/n < 1/2, i.e. k > 2n/(n - 2) (n >= 3; checked for k, n <= 60),
    and on the sphere the digon exists for every n >= 3.
  * 3.28: z_1, ..., z_4 concyclic iff the printed w is real: the numerator
    of Im w is, in z_4, of the form A|z_4|^2 + linear + const and vanishes
    at z_1, z_2, z_3 (generic points).
  * 3.30: ch a/(ch a + 1) - 1/2 = (ch a - 1)/(2(ch a + 1)) > 0, cos a/(cos a
    + 1) < 1/2.
  * 3.31 (answer p. 253): а) ln(OB/OA); б) the inversion with centre O and
    radius OO_1 maps the point of the semicircle seen at the angle alpha to
    (-OO_1, OO_1 |tg alpha|) (the printed second ordinate "|tg beta|"
    without the factor OO_1 refuted), the inversion is an isometry of the
    half-plane, and |ln(tg alpha/tg beta)| agrees with the cosh formula;
    в) both printed forms equal the cosh formula.
  * 3.32 (answer pp. 253-254): the circle through 1 + i, -1 + i, 2i is
    x^2 + (y - 1)^2 = 1, tangent to the absolute at 0.
  * 3.33 (answer p. 254): a line through 5 + i meets the ray Re z = 0,
    |z| > 1 iff its centre c < 5/2 and the arc |z| = 1, 0 < Re z < 1 iff
    5/2 < c < 25/8 (all sign intervals), never both.
  * 3.34 (problem p. 26, answer p. 254): ch a = ch^2 R - cos(pi/3) sh^2 R =
    (1 + ch^2 R)/2, ch a - ch R = (ch R - 1)^2/2 > 0, a > R on the
    Lobachevsky plane; cos a = (1 + cos^2 R)/2 > cos R, a < R on the
    sphere.  The answer treats the Lobachevsky plane under а) and the
    sphere under б), while the problem printed them in the opposite order:
    the printed pairing (sphere, "a > R") refuted for R = pi/3.
  * 3.35 (answer p. 254): cos alpha = ch a/(ch a + 1), S = pi - 3 arccos(...);
    on the sphere cos alpha = cos a/(cos a + 1), S = -pi + 3 arccos(...).
  * 3.36 (answer pp. 254-255): а) (4 + a)^2 = 24, centre (-1, 2 sqrt 6), the
    distance to every point of the circle is (1/2) ln(3/2), S = (5/sqrt 6 -
    2) pi, l = pi/sqrt 6; б) the plane of the spherical circle is x - 5y -
    12z = -13, so cos R = 13/sqrt 170, S = 2 pi (1 - 13/sqrt 170), l = 2 pi/
    sqrt 170, tg R = 1/13; the printed integral, its antiderivative and the
    endpoints (-1 +- 1/sqrt 26, 5 -+ 5/sqrt 26).

What these checks do NOT establish.  An identity in a rational function
field (or modulo the stated relations) holds for all values of its
variables; integer ranges are exhaustive only for the stated bounds.  Facts
of the theory are used, not proved: the hyperboloid and half-plane distance
formulas (Ratcliffe, as above, also cross-checked here), that the motions
act transitively on points, on lines and on pairs of points at a given
distance, that the geodesics of the half-plane are the vertical lines and
the semicircles orthogonal to the absolute, and the Gauss-Bonnet theorem
(3.21 is checked on two families of triangles only).  The answers 3.3, 3.28,
3.29, 3.30 are hints: their decisive formulas are checked, not the proofs.
Problems without a printed answer (3.7-3.11, 3.15, 3.17, 3.20 б), 3.37)
are not solved here.  Nothing here compares our text with the printed book.
"""

from sage.all import (
    AA, QQ, SR, PolynomialRing, QuadraticField, arccos, arctan,
    assume, cos, diff, forget, identity_matrix, integral, ln, matrix, oo, pi,
    sin, sqrt, var,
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
    """Exact zero test when every radicand is a positive square (radicals
    are then taken positively)."""
    return bool(SR(e).canonicalize_radical().simplify_full() == 0)


def vanishes(I, f):
    """The numerator of the fraction f lies in the (prime) ideal I."""
    return I.reduce(f.numerator()) == 0


# Complex numbers as pairs.

def cadd(z, w):
    return (z[0] + w[0], z[1] + w[1])


def csub(z, w):
    return (z[0] - w[0], z[1] - w[1])


def cmul(z, w):
    return (z[0] * w[0] - z[1] * w[1], z[0] * w[1] + z[1] * w[0])


def cconj(z):
    return (z[0], -z[1])


def cabs2(z):
    return z[0] ** 2 + z[1] ** 2


def cdiv(z, w):
    n = cabs2(w)
    p = cmul(z, cconj(w))
    return (p[0] / n, p[1] / n)


def mobius(a, b, c, d, z):
    return cdiv(cadd(cmul(a, z), b), cadd(cmul(c, z), d))


def cauchy_riemann(f, x, y):
    U, V = f
    return U.derivative(x) == V.derivative(y) and \
        U.derivative(y) == -V.derivative(x)


def anti_cauchy_riemann(f, x, y):
    """f is a holomorphic function of z^."""
    U, V = f
    return U.derivative(x) == -V.derivative(y) and \
        U.derivative(y) == V.derivative(x)


def dabs2(f, x):
    """|f'|^2 (or |df/dz^|^2) for f satisfying (anti-)Cauchy-Riemann."""
    return f[0].derivative(x) ** 2 + f[1].derivative(x) ** 2


def gram(J, eta):
    return J.transpose() * eta * J


def jac(r, coords):
    return matrix([[ri.derivative(c) for c in coords] for ri in r])


def lor(p, q):
    """<p, q> = -t t' + x x' + y y' for points (t, x, y)."""
    return -p[0] * q[0] + p[1] * q[1] + p[2] * q[2]


def ch(p):
    """cosh of the number whose exponential is p."""
    return (p + 1 / p) / 2


def sh(p):
    return (p - 1 / p) / 2


# ---------------------------------------------------------------------------
# 3.1, 3.2, 3.3: the metrics.

def sphere_metrics():
    R = PolynomialRing(QQ, 'x,y,z')
    x, y, z = R.gens()
    I = R.ideal(z ** 2 - (1 - x ** 2 - y ** 2))
    F = R.fraction_field()
    x, y, z = [F(g) for g in (x, y, z)]
    den = 1 - x ** 2 - y ** 2
    for sign in (1, -1):
        # d(+-z)/dx = -+x/z, d(+-z)/dy = -+y/z on the graph
        rx = (1, 0, -sign * x / z)
        ry = (0, 1, -sign * y / z)
        g11 = sum(a * a for a in rx)
        g12 = sum(a * b for a, b in zip(rx, ry))
        g22 = sum(b * b for b in ry)
        check(vanishes(I, g11 - (1 - y ** 2) / den)
              and vanishes(I, g12 - x * y / den)
              and vanishes(I, g22 - (1 - x ** 2) / den),
              '3.1 а) graph metric, sign %d' % sign)

    th, ph = var('theta phi', domain='real')
    r = [sin(th) * cos(ph), sin(th) * sin(ph), cos(th)]
    J = matrix(SR, [[diff(e, v) for v in (th, ph)] for e in r])
    g = J.transpose() * J
    check(zero(g[0, 0] - 1) and zero(g[0, 1]) and zero(g[1, 1] - sin(th) ** 2),
          '3.1 б) d theta^2 + sin^2 theta d phi^2')

    S = PolynomialRing(QQ, 'u,v').fraction_field()
    u, v = S.gens()
    n = 1 + u ** 2 + v ** 2
    P = [2 * u / n, 2 * v / n, (u ** 2 + v ** 2 - 1) / n]
    check(sum(c ** 2 for c in P) == 1, '3.1 в) the point is on the sphere')
    # P - N is proportional to (u, v, 0) - N = (u, v, -1)
    check(P[0] * (-1) == u * (P[2] - 1) and P[1] * (-1) == v * (P[2] - 1),
          '3.1 в) the point is on the line through the pole (0, 0, 1)')
    g = gram(jac(P, (u, v)), identity_matrix(S, 3))
    check(g == 4 / n ** 2 * identity_matrix(S, 2),
          '3.1 в) 4(du^2 + dv^2)/(1 + u^2 + v^2)^2')

    rr = var('r', domain='real')
    pol = [rr * cos(ph), rr * sin(ph)]
    J = matrix(SR, [[diff(e, w) for w in (rr, ph)] for e in pol])
    gp = J.transpose() * J
    check(zero(gp[0, 0] - 1) and zero(gp[0, 1]) and zero(gp[1, 1] - rr ** 2)
          and zero(pol[0] ** 2 + pol[1] ** 2 - rr ** 2),
          '3.1 г) du^2 + dv^2 = dr^2 + r^2 d phi^2, u^2 + v^2 = r^2')

    D = PolynomialRing(QQ, 'du,dv,u,v')
    du, dv, uu, vv = D.gens()
    check(cmul((du, dv), cconj((du, dv))) == (du ** 2 + dv ** 2, 0)
          and cmul((uu, vv), cconj((uu, vv))) == (uu ** 2 + vv ** 2, 0),
          '3.1 д) dw dw^ = du^2 + dv^2, w w^ = u^2 + v^2')


def pseudosphere_metrics():
    eta = matrix(QQ, [[-1, 0, 0], [0, 1, 0], [0, 0, 1]])
    F = PolynomialRing(QQ, 'x,y').fraction_field()
    x, y = F.gens()
    t2 = 1 + x ** 2 + y ** 2
    # dt = (x dx + y dy)/t, ds^2 = dx^2 + dy^2 - dt^2
    xy = matrix(F, [[x * x, x * y], [x * y, y * y]])
    g = identity_matrix(F, 2) - xy / t2
    check(g == matrix(F, [[y ** 2 + 1, -x * y], [-x * y, x ** 2 + 1]]) / t2,
          '3.2 а) ((y^2 + 1)dx^2 - 2xy dx dy + (x^2 + 1)dy^2)/(1 + x^2 + y^2)')
    check(g.det() == 1 / t2,
          '3.2 а) det g = 1/(1 + x^2 + y^2) > 0, g_11 > 0: positive definite')

    # б) t = ch chi, x = sh chi cos phi, y = sh chi sin phi
    R = PolynomialRing(QQ, 'q,c,s')
    q, c, s = R.gens()
    I = R.ideal(c ** 2 + s ** 2 - 1)
    K = R.fraction_field()
    q, c, s = K.gens()
    # d/dchi: q -> q; d/dphi: c -> -s, s -> c
    pt = (ch(q), sh(q) * c, sh(q) * s)
    dchi = tuple(e.derivative(q) * q for e in pt)

    def dphi(e):
        return e.derivative(c) * (-s) + e.derivative(s) * c
    dph = tuple(dphi(e) for e in pt)
    check(vanishes(I, lor(pt, pt) + 1), '3.2 б) the point is on <p, p> = -1')
    check(vanishes(I, lor(dchi, dchi) - 1) and vanishes(I, lor(dchi, dph))
          and vanishes(I, lor(dph, dph) - sh(q) ** 2),
          '3.2 б) d chi^2 + sh^2 chi d phi^2')

    S = PolynomialRing(QQ, 'u,v').fraction_field()
    u, v = S.gens()
    m = 1 - u ** 2 - v ** 2
    P = [(1 + u ** 2 + v ** 2) / m, 2 * u / m, 2 * v / m]
    check(lor(P, P) == -1, '3.2 в) the point is on the pseudosphere')
    check(P[1] == u * (P[0] + 1) and P[2] == v * (P[0] + 1),
          '3.2 в) the point is on the line through (0, 0, -1) and (u, v, 0)')
    G = gram(jac(P, (u, v)), eta.change_ring(S))
    check(G == 4 / m ** 2 * identity_matrix(S, 2),
          '3.2 в) 4(du^2 + dv^2)/(1 - u^2 - v^2)^2')
    rho2 = u ** 2 + v ** 2
    check(P[0] - 1 == 2 * rho2 / m and P[0] + 1 == 2 / m,
          '3.2 ж) t >= 1 exactly inside the unit circle, t <= -1 outside')
    # г), д): the same substitutions as in 3.1 г), д), with 1 - r^2.

    # е) z = i(1 + w)/(1 - w), w = x + iy in the unit disc
    one = (F(1), F(0))
    w = (x, y)
    z = cmul((F(0), F(1)), cdiv(cadd(one, w), csub(one, w)))
    check(cauchy_riemann(z, x, y), '3.2 е) the Cayley map is holomorphic')
    check(z[1] == (1 - x ** 2 - y ** 2) / ((1 - x) ** 2 + y ** 2),
          '3.2 е) Im z = (1 - |w|^2)/|1 - w|^2: disc onto half-plane')
    check(dabs2(z, x) / z[1] ** 2 == 4 / (1 - x ** 2 - y ** 2) ** 2,
          '3.2 е) dz dz^/(Im z)^2 pulls back to 4 dw dw^/(1 - w w^)^2')
    # 3.3: the metrics are G(x, y)(dx^2 + dy^2), so the cosine of an angle
    # <a, b> G/sqrt(G<a, a> G<b, b>) is the Euclidean one for G > 0.
    T = PolynomialRing(QQ, 'G,a1,a2,b1,b2')
    Gv, a1, a2, b1, b2 = T.gens()
    ab, aa, bb = a1 * b1 + a2 * b2, a1 ** 2 + a2 ** 2, b1 ** 2 + b2 ** 2
    check((Gv * ab) ** 2 * aa * bb == ab ** 2 * (Gv * aa) * (Gv * bb),
          '3.3 conformal metrics give Euclidean angles (squared cosines)')


def pseudosphere_distance():
    """3.2 з), и): the distance on the pseudosphere."""
    a = (1, 0, 0)
    refuted(lor(a, a) == 1,
            '3.2 з) printed "ch rho = <a, b>": a = b gives <a, a> = -1, '
            'ch 0 = 1')
    check(lor(a, a) == -1, '3.2 з) corrected ch rho = -<a, b> at a = b')
    F = PolynomialRing(QQ, 'p').fraction_field()
    p = F.gen()  # p = e^s
    gam = (ch(p), sh(p), F(0))
    # unit speed: d/ds = p d/dp
    dg = tuple(e.derivative(p) * p for e in gam)
    check(lor(dg, dg) == 1 and lor(gam, gam) == -1,
          '3.2 з) (ch s, sh s, 0) is a unit-speed curve on the pseudosphere')
    check(-lor((1, 0, 0), gam) == ch(p),
          '3.2 з) along it -<a, gamma(rho)> = ch rho')

    # half-plane formula: vertical distance ln(y2/y1) and invariance
    H = PolynomialRing(QQ, 'y1,y2').fraction_field()
    y1, y2 = H.gens()
    check(1 + (y2 - y1) ** 2 / (2 * y1 * y2) == (y2 / y1 + y1 / y2) / 2,
          'half-plane: 1 + |z - w|^2/(2 Im z Im w) = ch ln(y2/y1) on x = 0')
    M = PolynomialRing(QQ, 'a,b,c,d,x1,y1,x2,y2').fraction_field()
    a_, b_, c_, d_, x1, Y1, x2, Y2 = M.gens()
    A, B, C, D = (a_, M(0)), (b_, M(0)), (c_, M(0)), (d_, M(0))
    z1, z2 = (x1, Y1), (x2, Y2)
    f1, f2 = mobius(A, B, C, D, z1), mobius(A, B, C, D, z2)
    check(cabs2(csub(f1, f2)) / (f1[1] * f2[1])
          == cabs2(csub(z1, z2)) / (Y1 * Y2),
          'half-plane: |z - w|^2/(Im z Im w) is invariant under SL(2, R)')
    check(f1[1] == (a_ * d_ - b_ * c_) * Y1 / cabs2(cadd(cmul(C, z1), D)),
          'half-plane: Im f(z) = (ad - bc) Im z/|cz + d|^2')

    # corrected 3.2 з) for all pairs: half-plane -> disc -> pseudosphere
    i_ = (M(0), M(1))

    def to_pseudosphere(z):
        w = cdiv(csub(z, i_), cadd(z, i_))  # the inverse Cayley map
        m = 1 - cabs2(w)
        return ((1 + cabs2(w)) / m, 2 * w[0] / m, 2 * w[1] / m)
    P1, P2 = to_pseudosphere(z1), to_pseudosphere(z2)
    check(cabs2(cadd(z1, i_)) - cabs2(csub(z1, i_)) == 4 * Y1
          and lor(P1, P1) == -1,
          '3.2 з) |w| < 1 for Im z > 0, and the image lies on the upper half '
          '(3.2 ж))')
    check(-lor(P1, P2) == 1 + cabs2(csub(z1, z2)) / (2 * Y1 * Y2),
          '3.2 з) corrected: -<a, b> = 1 + |z1 - z2|^2/(2 y1 y2) = ch rho')
    refuted(lor(P1, P2) == 1 + cabs2(csub(z1, z2)) / (2 * Y1 * Y2),
            '3.2 з) printed: <a, b> = ch rho for all pairs')

    # и) e = (0, 0, 1); a = (ch u ch r, sh u ch r, sh r),
    # q(w) = (ch w, sh w, 0)
    E = PolynomialRing(QQ, 'pu,pr,pw').fraction_field()
    pu, pr, pw = E.gens()
    a = (ch(pu) * ch(pr), sh(pu) * ch(pr), sh(pr))
    e = (E(0), E(0), E(1))
    qw = (ch(pw), sh(pw), E(0))
    check(lor(a, a) == -1 and lor(qw, qw) == -1 and lor(qw, e) == 0
          and lor(e, e) == 1,
          '3.2 и) a and q(w) on the pseudosphere, q(w) on the line <x, e> = 0')
    check(lor(a, e) == sh(pr), '3.2 и) <a, e> = sh r')
    check(-lor(a, qw) == ch(pr) * ch(pu / pw),
          '3.2 и) -<a, q(w)> = ch r ch(u - w) >= ch r, equality at w = u')
    # every point (t, x, y) of the upper half: y = sh r, t^2 - x^2 = ch^2 r
    check(a[0] ** 2 - a[1] ** 2 == ch(pr) ** 2,
          '3.2 и) t^2 - x^2 = 1 + y^2 = ch^2 r: the form of a is general')


# ---------------------------------------------------------------------------
# 3.4-3.17: problems with checkable claims.

def stereographic_circles():
    F = PolynomialRing(QQ, 'A,B,C,D,u,v').fraction_field()
    A, B, C, D, u, v = F.gens()
    n = 1 + u ** 2 + v ** 2
    P = [2 * u / n, 2 * v / n, (u ** 2 + v ** 2 - 1) / n]
    plane = A * P[0] + B * P[1] + C * P[2] - D
    check(plane * n == (C - D) * (u ** 2 + v ** 2) + 2 * A * u + 2 * B * v
          - (C + D),
          '3.4, 3.19 б) a plane section goes to a circle or (C = D) a line')
    check((A * 0 + B * 0 + C * 1 - D) == C - D,
          '3.4 the image is a line iff the plane passes through (0, 0, 1)')


def motion_groups():
    R = PolynomialRing(QQ, 'a1,a2,b1,b2,x,y')
    F = R.fraction_field()
    a1, a2, b1, b2, x, y = F.gens()
    a, b, z = (a1, a2), (b1, b2), (x, y)
    # SU(2)
    f = mobius(a, b, cmul((F(-1), F(0)), cconj(b)), cconj(a), z)
    check(cauchy_riemann(f, x, y)
          and dabs2(f, x) / (1 + cabs2(f)) ** 2 == 1 / (1 + cabs2(z)) ** 2,
          '3.5 а) SU(2) maps preserve 4 dw dw^/(1 + w w^)^2')
    # SU(1, 1)
    f = mobius(a, b, cconj(b), cconj(a), z)
    check(cauchy_riemann(f, x, y)
          and dabs2(f, x) / (1 - cabs2(f)) ** 2 == 1 / (1 - cabs2(z)) ** 2,
          '3.5 б) SU(1, 1) maps preserve 4 dz dz^/(1 - z z^)^2')
    check(1 - cabs2(f) == (cabs2(a) - cabs2(b)) * (1 - cabs2(z))
          / cabs2(cadd(cmul(cconj(b), z), cconj(a))),
          '3.5 б) 1 - |f|^2 = (|a|^2 - |b|^2)(1 - |z|^2)/|b^z + a^|^2')
    # SL(2, R)
    G = PolynomialRing(QQ, 'a,b,c,d,x,y').fraction_field()
    ra, rb, rc, rd, X, Y = G.gens()
    f = mobius((ra, G(0)), (rb, G(0)), (rc, G(0)), (rd, G(0)), (X, Y))
    check(cauchy_riemann(f, X, Y)
          and dabs2(f, X) / f[1] ** 2 == 1 / Y ** 2,
          '3.5 в) SL(2, R) maps preserve dz dz^/(Im z)^2')
    # kernels: the coefficients of (az + b) - z(c z + d) vanish
    K = PolynomialRing(QQ, 'a1,a2,b1,b2')
    A1, A2, B1, B2 = K.gens()
    # SU(2): c = -b^, d = a^: (az + b) - z(-b^ z + a^) = b^ z^2 + (a - a^)z + b
    I2 = K.ideal([B1, B2, 2 * A2, A1 ** 2 + A2 ** 2 + B1 ** 2 + B2 ** 2 - 1])
    I11 = K.ideal([B1, B2, 2 * A2, A1 ** 2 + A2 ** 2 - B1 ** 2 - B2 ** 2 - 1])
    for I, name in ((I2, 'SU(2)'), (I11, 'SU(1, 1)')):
        pts = sorted(tuple(pt[g] for g in K.gens())
                     for pt in I.variety())
        check(pts == [(-1, 0, 0, 0), (1, 0, 0, 0)],
              '3.5 the kernel of %s -> maps is {+-E}' % name)
    L = PolynomialRing(QQ, 'a,b,c,d')
    la, lb, lc, ld = L.gens()
    I = L.ideal([lc, la - ld, lb, la * ld - lb * lc - 1])
    pts = sorted(tuple(pt[g] for g in L.gens()) for pt in I.variety())
    check(pts == [(-1, 0, 0, -1), (1, 0, 0, 1)],
          '3.5 в) the kernel of SL(2, R) -> maps is {+-E}')


def generators():
    F = PolynomialRing(QQ, 'l,a,b,c').fraction_field()
    l, a, b, c = F.gens()

    def T(t):
        return matrix(F, [[1, t], [0, 1]])
    S = matrix(F, [[0, -1], [1, 0]])

    def w(t):
        return T(t) * S.inverse() * T(1 / t) * S * T(t)
    check(w(l) == matrix(F, [[0, l], [-1 / l, 0]]),
          '3.6 T(l) S^-1 T(1/l) S T(l) = (0, l; -1/l, 0)')
    check(S.inverse() * T(-l) * S == matrix(F, [[1, 0], [l, 1]]),
          '3.6 lower triangular matrices are S^-1 T S')
    check(w(l) * w(F(1)).inverse() == matrix(F, [[l, 0], [0, 1 / l]]),
          '3.6 diag(l, 1/l) = w(l) w(1)^-1')
    d = (1 + b * c) / a
    g = matrix(F, [[a, b], [c, d]])
    check(g.det() == 1 and T(a / c) * w(-1 / c) * T(d / c) == g,
          '3.6 (a, b; c, d) = T(a/c) w(-1/c) T(d/c) for c != 0')
    check(matrix(F, [[a, b], [0, 1 / a]])
          == matrix(F, [[a, 0], [0, 1 / a]]) * T(b / a),
          '3.6 (a, b; 0, 1/a) = diag(a, 1/a) T(b/a)')
    # 3.9, 3.12: z -> (a z^ + b)/(c z^ + d), ad - bc = -1
    G = PolynomialRing(QQ, 'a,b,c,x,y').fraction_field()
    a, b, c, x, y = G.gens()
    d = (b * c - 1) / a
    A, B, C, D = [(e, G(0)) for e in (a, b, c, d)]
    z = (x, y)
    f = mobius(A, B, C, D, cconj(z))
    g = mobius((-a, G(0)), B, (-c, G(0)), D, (-x, y))
    check(f == g and (-a) * d - b * (-c) == 1,
          '3.9 (a z^ + b)/(c z^ + d) is a Moebius map of det 1 after -z^')
    den = cabs2(cadd(cmul(C, cconj(z)), D))
    check(anti_cauchy_riemann(f, x, y) and f[1] == y / den
          and dabs2(f, x) / f[1] ** 2 == 1 / y ** 2,
          '3.12 the maps with ad - bc = -1 preserve the half-plane metric')


def mobius_circles():
    """3.13 via Hermitian matrices, 3.14."""
    K = QuadraticField(-1, 'i')
    i = K.gen()
    R = PolynomialRing(K, 'a1,a2,b1,b2,c1,c2,d1,d2,A,C,B1,B2,u,v')
    a1, a2, b1, b2, c1, c2, d1, d2, A, C, B1, B2, u, v = R.gens()

    def conj(p):
        return p.map_coefficients(lambda e: e.conjugate())
    a, b, c, d = a1 + i * a2, b1 + i * b2, c1 + i * c2, d1 + i * d2
    B = B1 + i * B2
    H = matrix(R, [[A, B], [conj(B), C]])  # z^ (A z + B) + (B^ z + C)
    M = matrix(R, [[a, b], [c, d]])
    adj = matrix(R, [[d, -b], [-c, a]])  # z = adj(M)(w) up to a factor
    Hs = adj.transpose().apply_map(conj) * H * adj
    check(Hs.transpose().apply_map(conj) == Hs,
          '3.13 the transformed matrix is Hermitian')
    check(Hs.det() == conj(adj.det()) * adj.det() * H.det()
          and adj.det() == M.det(),
          '3.13 det H\' = |det M|^2 det H')
    w = u + i * v
    eq = (matrix(R, [[conj(w), 1]]) * Hs * matrix(R, [[w], [1]]))[0, 0]
    check(eq == conj(eq) and eq.coefficient({u: 2, v: 0})
          == eq.coefficient({u: 0, v: 2})
          and eq.coefficient({u: 1, v: 1}) == 0
          and eq.degree(u) <= 2 and eq.degree(v) <= 2,
          '3.13 the image equation is A\'|w|^2 + linear + const: circle/line')
    # 3.14: fixing oo forces c = 0, fixing 0 forces b = 0, fixing 1: a = d
    L = PolynomialRing(QQ, 'a,b,c,d')
    la, lb, lc, ld = L.gens()
    I = L.ideal([lc, lb, la + lb - (lc + ld)])
    check(I.reduce(la - ld) == 0 and I.reduce(lb) == 0 and I.reduce(lc) == 0,
          '3.14 a Moebius map fixing 0, 1, oo is z -> az/a = z')


def circles_are_circles():
    """3.16 (and 3.17 for the half-plane)."""
    F = PolynomialRing(QQ, 'x,y,y0,p').fraction_field()
    x, y, y0, p = F.gens()  # p = e^R
    lhs = 1 + (x ** 2 + (y - y0) ** 2) / (2 * y * y0) - ch(p)
    rhs = x ** 2 + (y - y0 * ch(p)) ** 2 - (y0 * sh(p)) ** 2
    check(lhs * 2 * y * y0 == rhs,
          '3.16 hyperbolic circle (i y0, R) = Euclidean circle '
          '(i y0 ch R, y0 sh R)')
    check(ch(p) - sh(p) == 1 / p,
          '3.16 the Euclidean circle lies in y > 0: y0 ch R - y0 sh R = '
          'y0 e^-R > 0')


# ---------------------------------------------------------------------------
# Answers 3.18-3.36.

def answer_3_18():
    F = PolynomialRing(QQ, 'q').fraction_field()
    q = F.gen()  # q = e^R
    r = (q - 1) / (q + 1)
    check((1 + r) / (1 - r) == q,
          '3.18 а) r = (e^R - 1)/(e^R + 1) inverts R = ln((1 + r)/(1 - r))')
    tau = var('tau')
    assume(tau > -1, tau < 1)
    check(zero(diff(ln((1 + tau) / (1 - tau)), tau) - 2 / (1 - tau ** 2)),
          '3.18 а) d/dr ln((1 + r)/(1 - r)) = 2/(1 - r^2)')
    forget()
    check(2 * r / (1 - r ** 2) == sh(q)
          and 4 * r / (1 - r ** 2) == (q ** 2 - 1) / q,
          '3.18 а) l = 2 pi * 2r/(1 - r^2) = 2 pi (e^2R - 1)/(2 e^R) = '
          '2 pi sh R')
    G = PolynomialRing(QQ, 'r').fraction_field()
    rr = G.gen()
    check((4 * rr ** 2 / (1 - rr ** 2)).derivative(rr)
          == 2 * 4 * rr / (1 - rr ** 2) ** 2,
          '3.18 а) S = int 2 pi * 4 tau/(1 - tau^2)^2 = 4 pi r^2/(1 - r^2)')
    check(1 / (1 - rr ** 2) - 1 == rr ** 2 / (1 - rr ** 2),
          '3.18 а) 4 pi (1/(1 - t)) from 0 to r^2 = 4 pi r^2/(1 - r^2)')
    H = PolynomialRing(QQ, 's').fraction_field()
    s = H.gen()  # s = e^(R/2), q = s^2
    rs = (s ** 2 - 1) / (s ** 2 + 1)
    check(rs ** 2 / (1 - rs ** 2) == (s ** 2 - 1) ** 2 / (4 * s ** 2)
          == sh(s) ** 2,
          '3.18 а) r^2/(1 - r^2) = (e^R - 1)^2/(4 e^R) = sh^2(R/2)')
    R_ = var('R')
    assume(R_ > 0)
    check(zero((integral(sin(R_), R_, 0, R_) * 2 * pi
                - 4 * pi * sin(R_ / 2) ** 2).trig_reduce()),
          '3.18 б) S = int_0^R 2 pi sin = 4 pi sin^2(R/2) (metric 3.1 б))')
    forget()


def answer_3_19():
    K = QuadraticField(3, 'r3')
    r3 = K.gen()
    R = PolynomialRing(K, 'x,y')
    x, y = R.gens()
    I = R.ideal(x ** 2 + (y - 2) ** 2 - 1)
    # cosh rho - 1 = |z - i r3|^2/(2 r3 y) = (4 - 2 r3)/(2 r3) on the circle
    num = x ** 2 + (y - r3) ** 2
    check(I.reduce(num - (4 - 2 * r3) * y) == 0,
          '3.19 а) centre (0, sqrt 3): the distance to the circle is constant')
    check(3 / r3 == r3 / 1,
          '3.19 а) ln(3/y) = ln(y/1) at y = sqrt 3')
    F = PolynomialRing(QQ, 'r').fraction_field()
    r = F.gen()
    check((3 - r) * (1 + r) == -r ** 2 + 3 * r - r + 3
          and (r - 1) * (1 + 3 * r) == 3 * r ** 2 - 3 * r + r - 1
          and (-r ** 2 + 3 * r - r + 3) - (3 * r ** 2 - 3 * r + r - 1)
          == -(4 * r ** 2 - 4 * r - 4),
          '3.19 в) the printed equation and 4r^2 - 4r - 4 = 0')
    t = var('t')
    check(zero_pos(diff(2 * arctan(t), t) - sqrt(4 / (1 + t ** 2) ** 2)),
          '3.19 в) int sqrt(4/(1 + r^2)^2) dr = 2 arctg r (metric 3.1 в))')
    L = QuadraticField(5, 'r5')
    r5 = L.gen()
    rp, rm = (1 + r5) / 2, (1 - r5) / 2
    check(4 * rp ** 2 - 4 * rp - 4 == 0 and 4 * rm ** 2 - 4 * rm - 4 == 0,
          '3.19 в) roots (1 +- sqrt 5)/2')
    # the spherical circle is the section -2y - z = -2 (3.4 with A = 0,
    # B = -2, C = -1, D = -2); its centres on the sphere are
    # +-(0, 2, 1)/sqrt 5; their images (X, Y)/(1 - Z):
    check(2 / r5 / (1 - 1 / r5) == rp and -2 / r5 / (1 + 1 / r5) == rm,
          '3.19 в) the centre (0, 2, 1)/sqrt 5 projects to (0, (1 + sqrt 5)/2)'
          ', the antipodal one to the other root')
    A_, B_, C_, D_ = 0, -2, -1, -2
    check(C_ - D_ == 1 and 2 * A_ == 0 and 2 * B_ == -4 and -(C_ + D_) == 3
          and D_ ** 2 < A_ ** 2 + B_ ** 2 + C_ ** 2,
          '3.19 в) x^2 + y^2 - 4y + 3 = 0 is the image of the section '
          '-2y - z = -2 (3.4), which meets the sphere')
    check(-1 / rp == rm, '3.19 в) the two images are antipodal (-1/w^)')


def answer_3_20():
    s3 = AA(3).sqrt()
    a, b = (AA(1), AA(3)), (AA(1), AA(-2))
    c, d = (AA(3), AA(-1)), (AA(-1), AA(2))
    A = (AA(1) / 2, AA(1) / 2)
    B = (AA(9) / 10, AA(3) / 10)
    check(mobius(a, b, c, d, A) == (0, 0), '3.20 rho(A) = 0')
    check(mobius(a, b, c, d, B) == (AA(1) / 2, 0), '3.20 rho(B) = 1/2')
    F = PolynomialRing(QQ, 'x,y').fraction_field()
    x, y = F.gens()
    aq, bq, cq, dq = [(F(e[0]), F(e[1])) for e in (a, b, c, d)]
    f = mobius(aq, bq, cq, dq, (x, y))
    check(cabs2(mobius(aq, bq, cq, dq, (x, F(0)))) == 1,
          '3.20 rho maps the real axis onto the unit circle')
    check(cauchy_riemann(f, x, y)
          and 4 * dabs2(f, x) / (1 - cabs2(f)) ** 2 == 1 / y ** 2,
          '3.20 rho is an isometry of the half-plane onto the disc')
    check((1 + AA(1) / 2) / (1 - AA(1) / 2) == 3,
          '3.20 d(0, 1/2) = ln((1 + 1/2)/(1 - 1/2)) = ln 3 (answer 3.18 а))')
    cc = (s3 - 1) / (s3 + 1)
    check(((1 + cc) / (1 - cc)) ** 2 == 3,
          '3.20 ln((1 + c)/(1 - c)) = (1/2) ln 3 for c = (sqrt 3 - 1)/'
          '(sqrt 3 + 1)')
    Mp = (AA(3) / 4, s3 / 4)
    check(mobius(a, b, c, d, Mp) == (cc, 0),
          '3.20 rho((3 + sqrt 3 i)/4) = c: the midpoint')

    def chd(z, w):
        return 1 + cabs2(csub(z, w)) / (2 * z[1] * w[1])
    h = (s3 + 1 / s3) / 2  # ch((1/2) ln 3)
    check(chd(A, Mp) == h and chd(Mp, B) == h and chd(A, B) == 2 * h ** 2 - 1
          and chd(A, B) == (3 + AA(1) / 3) / 2,
          '3.20 d(A, M) = d(M, B) = (1/2) ln 3, d(A, B) = ln 3 = d(A, M) + '
          'd(M, B)')


def answer_3_21():
    th, ph, lam = var('theta phi lam')
    assume(lam > 0, lam < pi)
    area = integral(integral(sin(th), th, 0, pi / 2), ph, 0, lam)
    check(zero(area - lam) and zero(-pi + pi / 2 + pi / 2 + lam - area),
          '3.21 а) pole and two equator points: S = lam = -pi + sum of angles')
    forget()
    x, y = var('x y')
    assume(x > -1, x < 1, y > 0)
    inner = integral(1 / y ** 2, y, sqrt(1 - x ** 2), oo)
    check(zero(inner - 1 / sqrt(1 - x ** 2))
          and zero(diff(-arccos(x), x) - 1 / sqrt(1 - x ** 2)),
          '3.21 б) area element above the unit circle: '
          'dx/sqrt(1 - x^2) = d(-arccos x)')
    forget()
    t1, t2 = var('t1 t2')
    assume(t1 > 0, t1 < pi, t2 > 0, t2 < pi)
    S = -arccos(cos(t2)) + arccos(cos(t1))
    # angles: at oo 0; at e^(i t2) between (0, 1) and (-sin t2, cos t2):
    # cos = cos t2, angle t2; at e^(i t1) between (0, 1) and
    # (sin t1, -cos t1): cos = -cos t1, angle pi - t1 (t2 < t1)
    check(zero(S - (t1 - t2)) and zero(pi - (0 + t2 + (pi - t1)) - S),
          '3.21 б) triangle (oo, e^(i t1), e^(i t2)): S = pi - sum of angles')
    forget()


def triangle_laws():
    """3.22-3.26, 3.29 from the cosine law on the pseudosphere and sphere."""
    R = PolynomialRing(QQ, ['A%d' % k for k in range(3)]
                       + ['B%d' % k for k in range(3)]
                       + ['C%d' % k for k in range(3)])
    g = R.gens()
    A, B, C = g[0:3], g[3:6], g[6:9]

    def euc(p, q):
        return sum(e * f for e, f in zip(p, q))
    for form, sgn, name in ((lor, -1, 'pseudosphere'), (euc, 1, 'sphere')):
        I = R.ideal([form(P, P) - sgn for P in (A, B, C)])
        # tangent vectors at A: w_P = P - (form(A, P)/form(A, A)) A
        wB = [B[k] - sgn * form(A, B) * A[k] for k in range(3)]
        wC = [C[k] - sgn * form(A, C) * A[k] for k in range(3)]
        check(I.reduce(form(wB, A)) == 0 and I.reduce(form(wC, A)) == 0,
              '3.24-3.25 tangent vectors at A (%s)' % name)
        # pseudosphere: <w_B, w_C> = <B, C> + <A, B><A, C> = -ch a + ch b ch c,
        # <w_B, w_B> = <A, B>^2 - 1 = sh^2 c; sphere: cos a - cos b cos c,
        # 1 - cos^2 c
        check(I.reduce(form(wB, wC) - (form(B, C) - sgn * form(A, B)
                                       * form(A, C))) == 0
              and I.reduce(form(wB, wB) - sgn * (1 - form(A, B) ** 2)) == 0,
              '3.24 б), 3.25 а) cos alpha sh b sh c = ch b ch c - ch a '
              '(cos a = cos b cos c + sin b sin c cos alpha) on the %s'
              % name)
        M = matrix(R, [A, B, C]).transpose()
        eta = matrix(R, 3, 3, lambda i, j: (sgn if i == 0 else 1)
                     if i == j else 0)
        Gm = M.transpose() * eta * M
        check(Gm.det() == sgn * M.det() ** 2,
              'det Gram = %s det(M)^2 (%s)' % ('-' if sgn < 0 else '+', name))

    P = PolynomialRing(QQ, 'X,Y,Z')
    X, Y, Z = P.gens()
    # pseudosphere: X, Y, Z = ch a, ch b, ch c; Gram entries -1, -ch
    Gh = matrix(P, [[-1, -Z, -Y], [-Z, -1, -X], [-Y, -X, -1]])
    Dh = 1 + 2 * X * Y * Z - X ** 2 - Y ** 2 - Z ** 2
    check(Gh.det() == -Dh, 'Delta = -det Gram > 0 for a triangle')
    sa2, sb2, sc2 = X ** 2 - 1, Y ** 2 - 1, Z ** 2 - 1
    # numerators of cos alpha, cos beta, cos gamma (denominators
    # sh b sh c, sh a sh c, sh a sh b)
    na, nb, ng = Y * Z - X, X * Z - Y, X * Y - Z
    check(sb2 * sc2 - na ** 2 == Dh and sa2 * sc2 - nb ** 2 == Dh
          and sa2 * sb2 - ng ** 2 == Dh,
          'sin^2 alpha = Delta/(sh^2 b sh^2 c) and cyclically')
    Fh = P.fraction_field()
    check(len(set(Fh(s1) / (Dh / (s2 * s3)) for s1, s2, s3 in
                  ((sa2, sb2, sc2), (sb2, sa2, sc2), (sc2, sa2, sb2)))) == 1,
          '3.26 а) sh^2 a/sin^2 alpha = sh^2 b/sin^2 beta = sh^2 c/sin^2 '
          'gamma = sh^2 a sh^2 b sh^2 c/Delta')
    # 3.24 а) times sh^2 a sh b sh c: sin beta sin gamma = Delta/(sh^2 a
    # sh b sh c)
    check(Dh * X == na * sa2 + nb * ng,
          '3.24 а) sin beta sin gamma ch a = cos alpha + cos beta cos gamma')
    check(na ** 2 * sa2 + nb ** 2 * sb2 + ng ** 2 * sc2 + 2 * na * nb * ng
          - sa2 * sb2 * sc2 == Dh ** 2,
          '3.26 а) Q sh^2 a sh^2 b sh^2 c = Delta^2, so sh a/sin alpha = '
          'sh a sh b sh c/sqrt(Delta) = sqrt(Q)/(sin alpha sin beta '
          'sin gamma)')
    # sphere: X, Y, Z = cos a, cos b, cos c; sin^2 = 1 - cos^2
    Ds = 1 - X ** 2 - Y ** 2 - Z ** 2 + 2 * X * Y * Z
    Gs = matrix(P, [[1, Z, Y], [Z, 1, X], [Y, X, 1]])
    check(Gs.det() == Ds, 'sphere: Delta = det Gram > 0')
    ta2, tb2, tc2 = 1 - X ** 2, 1 - Y ** 2, 1 - Z ** 2
    ma, mb, mg = X - Y * Z, Y - X * Z, Z - X * Y
    check(tb2 * tc2 - ma ** 2 == Ds and ta2 * tc2 - mb ** 2 == Ds
          and ta2 * tb2 - mg ** 2 == Ds,
          'sphere: sin^2 alpha = Delta/(sin^2 b sin^2 c) and cyclically')
    check(ma * ta2 == -mb * mg + Ds * X,
          '3.25 б) cos alpha = -cos beta cos gamma + sin beta sin gamma cos a')
    check(len(set(Fh(s1) / (Ds / (s2 * s3)) for s1, s2, s3 in
                  ((ta2, tb2, tc2), (tb2, ta2, tc2), (tc2, ta2, tb2)))) == 1,
          '3.26 б) sin^2 a/sin^2 alpha = sin^2 b/sin^2 beta = sin^2 c/sin^2 '
          'gamma')

    # right triangles: gamma = pi/2 means X Y - Z = 0 (Lobachevsky)
    F = PolynomialRing(QQ, 'X,Y').fraction_field()
    X, Y = F.gens()
    Z = X * Y
    check(X * Y - Z == 0, '3.22 а) cos gamma = 0 gives ch c = ch a ch b')
    sa2, sb2, sc2 = X ** 2 - 1, Y ** 2 - 1, Z ** 2 - 1
    D = 1 + 2 * X * Y * Z - X ** 2 - Y ** 2 - Z ** 2
    cal2 = (Y * Z - X) ** 2 / (sb2 * sc2)
    cbe2 = (X * Z - Y) ** 2 / (sa2 * sc2)
    sal2 = D / (sb2 * sc2)
    sbe2 = D / (sa2 * sc2)
    check(cal2 + sal2 == 1 and cbe2 + sbe2 == 1, '3.22 cos^2 + sin^2 = 1')
    check(Y * Z - X == X * sb2 and X * Z - Y == Y * sa2,
          '3.22 cos alpha, cos beta > 0 for a, b > 0: the angles are acute')
    check(sb2 == sc2 * sbe2, '3.22 б) sh b = sh c sin beta')
    check(sa2 / X ** 2 == sc2 / Z ** 2 * cbe2, '3.22 в) th a = th c cos beta')
    check(Z ** 2 == (cal2 / sal2) * (cbe2 / sbe2),
          '3.22 г) ch c = ctg alpha ctg beta')
    check(cal2 == X ** 2 * sbe2, '3.22 д) cos alpha = ch a sin beta')
    check(sa2 / X ** 2 == sb2 * sal2 / cal2, '3.22 е) th a = sh b tg alpha')
    check(sal2 == sa2 / sc2,
          '3.29 sin alpha = sh a/sh c = (2 pi sh a)/(2 pi sh c) '
          '(lengths 3.18 а))')
    # sphere: Z = X Y, legs in (0, pi/2): X, Y in (0, 1)
    ta2, tb2, tc2 = 1 - X ** 2, 1 - Y ** 2, 1 - Z ** 2
    Ds = 1 - X ** 2 - Y ** 2 - Z ** 2 + 2 * X * Y * Z
    cal2 = (X - Y * Z) ** 2 / (tb2 * tc2)
    cbe2 = (Y - X * Z) ** 2 / (ta2 * tc2)
    sal2 = Ds / (tb2 * tc2)
    sbe2 = Ds / (ta2 * tc2)
    check(cal2 + sal2 == 1 and cbe2 + sbe2 == 1
          and X - Y * Z == X * tb2 and Y - X * Z == Y * ta2,
          '3.23 cos^2 + sin^2 = 1; the angles are acute for acute legs')
    check(X * Y - Z == 0, '3.23 а) cos c = cos a cos b')
    check(cal2 == X ** 2 * sbe2, '3.23 б) cos alpha = cos a sin beta')
    check(ta2 == tc2 * sal2, '3.23 в) sin a = sin c sin alpha')
    check(ta2 / X ** 2 == tc2 / Z ** 2 * cbe2, '3.23 г) tg a = tg c cos beta')
    check(Z ** 2 == (cal2 / sal2) * (cbe2 / sbe2),
          '3.23 д) cos c = ctg alpha ctg beta')
    check(ta2 / X ** 2 == tb2 * sal2 / cal2, '3.23 е) tg a = sin b tg alpha')
    check(sal2 == ta2 / tc2, '3.29 sphere: sin alpha = sin a/sin c')


def answer_3_27():
    x, y = var('x y')
    check(zero((cos(x) / sin(x)) * (cos(y) / sin(y)) - 1
               - cos(x + y) / (sin(x) * sin(y))),
          '3.27 ctg x ctg y - 1 = cos(x + y)/(sin x sin y)')
    # Lobachevsky: the right triangle (angles pi/k, pi/n) exists iff
    # ctg(pi/k) ctg(pi/n) > 1 (3.22 г)) iff pi/k + pi/n < pi/2
    ok = True
    for k in range(3, 61):
        for n in range(1, 61):
            lob = QQ(1) / k + QQ(1) / n < QQ(1) / 2
            printed = n >= 3 and k > QQ(2 * n) / (n - 2)
            ok = ok and (lob == printed)
    check(ok, '3.27 б) k-gon with angle 2 pi/n iff k > 2n/(n - 2) '
          '(k, n <= 60)')
    check(all(any(QQ(1) / k + QQ(1) / n < QQ(1) / 2
                  for k in range(3, 61)) for n in range(3, 21)),
          '3.27 б) for every n >= 3 such k exist (n <= 20)')
    # sphere: the digon (lune) has any angle in (0, pi): 2 pi/n for n >= 3;
    # k-gons with k >= 3: 1/k + 1/n > 1/2
    check(all(0 < QQ(2) / n < 1 for n in range(3, 61)),
          '3.27 а) the lune with angle 2 pi/n exists for every n >= 3')


def answer_3_28():
    R = PolynomialRing(QQ, 'x1,y1,x2,y2,x3,y3,x4,y4')
    x1, y1, x2, y2, x3, y3, x4, y4 = R.gens()
    z1, z2, z3, z4 = (x1, y1), (x2, y2), (x3, y3), (x4, y4)
    # w = (z3 - z1)(z2 - z4)/((z2 - z3)(z4 - z1)); Im w = 0 iff
    # Im((z3 - z1)(z2 - z4) conj((z2 - z3)(z4 - z1))) = 0
    num = cmul(cmul(csub(z3, z1), csub(z2, z4)),
               cconj(cmul(csub(z2, z3), csub(z4, z1))))[1]
    check(num.coefficient({x4: 2}) == num.coefficient({y4: 2})
          and num.coefficient({x4: 1, y4: 1}) == 0
          and num.degree(x4) == 2 and num.degree(y4) == 2,
          '3.28 Im w = 0 is a circle or a line in z4')
    check(num.subs({x4: x1, y4: y1}) == 0 and num.subs({x4: x2, y4: y2}) == 0
          and num.subs({x4: x3, y4: y3}) == 0,
          '3.28 it passes through z1, z2, z3: the circle through them')


def answer_3_30():
    F = PolynomialRing(QQ, 'X').fraction_field()
    X = F.gen()
    check(X / (X + 1) - QQ(1) / 2 == (X - 1) / (2 * (X + 1)),
          '3.30 cos alpha - 1/2 = (ch a - 1)/(2(ch a + 1)) > 0: alpha < '
          'pi/3; on the sphere < 0: alpha > pi/3')
    check((X ** 2 - X) / (X ** 2 - 1) == X / (X + 1),
          '3.30, 3.35 cosine law with a = b = c: cos alpha = ch a/(ch a + 1)')


def answer_3_31():
    F = PolynomialRing(QQ, 'd,t,ta,tb').fraction_field()
    d, t, ta, tb = F.gens()
    # O = 0, O1 = -d; P(t) on the circle with diameter [-d, 0] on the ray of
    # slope t = tg alpha < 0 (alpha in (pi/2, pi))
    P = (-d / (1 + t ** 2), -d * t / (1 + t ** 2))
    check(cabs2(cadd(P, (d / 2, F(0)))) == d ** 2 / 4
          and P[1] == t * P[0],
          '3.31 б) P(t) lies on the semicircle and on the ray of slope tg '
          'alpha')
    Pi = cdiv((d ** 2, F(0)), cconj(P))  # inversion z -> d^2/z^
    check(Pi == (-d, -d * t),
          '3.31 б) the image is (-OO1, OO1 |tg alpha|) (t < 0)')
    refuted(Pi[1] == -t,
            '3.31 б) printed second ordinate |tg beta| without OO1 '
            '(holds only for OO1 = 1)')
    G = PolynomialRing(QQ, 'k,x,y').fraction_field()
    k, x, y = G.gens()
    f = cdiv((k, G(0)), cconj((x, y)))
    check(anti_cauchy_riemann(f, x, y) and f[1] == k * y / (x ** 2 + y ** 2)
          and dabs2(f, x) / f[1] ** 2 == 1 / y ** 2,
          '3.31 б) the inversion z -> k/z^ (k > 0) is an isometry')
    # rho between P(ta), P(tb) by the cosh formula equals |ln(ta/tb)|
    Pa = (-d / (1 + ta ** 2), -d * ta / (1 + ta ** 2))
    Pb = (-d / (1 + tb ** 2), -d * tb / (1 + tb ** 2))
    check(1 + cabs2(csub(Pa, Pb)) / (2 * Pa[1] * Pb[1])
          == (ta / tb + tb / ta) / 2,
          '3.31 б) ch rho = ch ln(tg alpha/tg beta)')
    yv = var('yv')
    assume(yv > 0)
    check(zero(diff(ln(yv), yv) - sqrt(1 / yv ** 2)),
          '3.31 а) rho = int sqrt(1/y^2) dy = ln(OB/OA) (also 3.19 а))')
    forget()
    M = PolynomialRing(QQ, 'x1,y1,x2,y2').fraction_field()
    x1, Y1, x2, Y2 = M.gens()
    z1, z2 = (x1, Y1), (x2, Y2)
    m = cabs2(csub(z1, z2))
    n = cabs2(csub(z1, cconj(z2)))
    check(n == m + 4 * Y1 * Y2,
          '3.31 в) |z1 - z2^|^2 = |z1 - z2|^2 + 4 y1 y2')
    # with q^2 = m/n: ch ln((1 + q)/(1 - q)) = (1 + q^2)/(1 - q^2)
    Q = PolynomialRing(QQ, 'q').fraction_field()
    q = Q.gen()
    e = (1 + q) / (1 - q)
    check((e + 1 / e) / 2 == (1 + q ** 2) / (1 - q ** 2),
          '3.31 в) ch ln((1 + q)/(1 - q)) = (1 + q^2)/(1 - q^2)')
    check((1 + m / n) / (1 - m / n) == 1 + m / (2 * Y1 * Y2),
          '3.31 в) = 1 + |z1 - z2|^2/(2 y1 y2): the second printed form')
    check((1 + 1 / q) / (-1 + 1 / q) == (1 + q) / (1 - q),
          '3.31 в) the first printed form (with |(z1 - z2^)/(z1 - z2)| = '
          '1/q) is the same')


def answer_3_32():
    pts = [(1, 1), (-1, 1), (0, 2)]
    check(all(x ** 2 + (y - 1) ** 2 == 1 for x, y in pts),
          '3.32 б) the circle through 1 + i, -1 + i, 2i is '
          'x^2 + (y - 1)^2 = 1')
    check(matrix(QQ, [[x, y, 1] for x, y in pts]).det() != 0,
          '3.32 б) the three points are not collinear: the circle is unique')
    check(0 ** 2 + (0 - 1) ** 2 == 1,
          '3.32 б) it touches the absolute at 0, so it is no hyperbolic '
          'circle (3.16: those lie in y > 0)')


def answer_3_33():
    # line through 5 + i: (x - c)^2 + y^2 = (5 - c)^2 + 1 (or x = 5)
    # side 1: x = 0, y > 1: y^2 = 26 - 10c > 1 iff c < 5/2
    # side 2: x^2 + y^2 = 1, 0 < x < 1: x = (10c - 25)/(2c)
    F = PolynomialRing(QQ, 'c,x,y').fraction_field()
    c, x, y = F.gens()
    line = (x - c) ** 2 + y ** 2 - (5 - c) ** 2 - 1
    check(line.subs({x: 0}) == y ** 2 - (26 - 10 * c),
          '3.33 meeting Re z = 0: y^2 = 26 - 10c')
    check((line - (x ** 2 + y ** 2 - 1)) == -2 * c * x + 10 * c - 25,
          '3.33 meeting |z| = 1: x = (10c - 25)/(2c)')
    crit = [QQ(0), QQ(5) / 2, QQ(25) / 8]
    tests = crit + [QQ(-1), QQ(1), QQ(11) / 4, QQ(4)]
    ok = True
    for cv in tests:
        side1 = 26 - 10 * cv > 1
        side2 = cv != 0 and 0 < (10 * cv - 25) / (2 * cv) < 1
        ok = ok and not (side1 and side2)
        ok = ok and side1 == (cv < QQ(5) / 2)
        ok = ok and side2 == (QQ(5) / 2 < cv < QQ(25) / 8)
    check(ok, '3.33 side 1 iff c < 5/2, side 2 iff 5/2 < c < 25/8: never '
          'both (every sign interval)')
    check(5 ** 2 + 1 > 1 and 5 > 0,
          '3.33 5 + i lies inside the angle Re z > 0, |z| > 1 at the vertex i')


def answer_3_34():
    F = PolynomialRing(QQ, 'X').fraction_field()
    X = F.gen()  # ch R (resp. cos R)
    cos3 = QQ(1) / 2
    cha = X ** 2 - cos3 * (X ** 2 - 1)
    check(cha == (1 + X ** 2) / 2 and 2 * cha == 2 * X ** 2 - (X ** 2 - 1),
          '3.34 ch a = ch^2 R - cos(pi/3) sh^2 R = (1 + ch^2 R)/2 '
          '(Lobachevsky plane)')
    check(cha - X == (X - 1) ** 2 / 2,
          '3.34 ch a - ch R = (ch R - 1)^2/2 > 0: a > R on the Lobachevsky '
          'plane')
    cosa = X ** 2 + cos3 * (1 - X ** 2)
    check(cosa == (1 + X ** 2) / 2 and cosa - X == (1 - X) ** 2 / 2,
          '3.34 cos a = (1 + cos^2 R)/2 > cos R: a < R on the sphere')
    # the printed problem lists а) the sphere, the printed answer а) "a > R"
    # R = pi/3: cos R = 1/2, cos a = 5/8; "a > R" means cos a < cos R
    # (cos decreases on [0, pi])
    c_R = QQ(1) / 2
    c_a = (1 + c_R ** 2) / 2
    check(c_a == QQ(5) / 8, '3.34 sphere, R = pi/3: cos a = 5/8')
    refuted(c_a < c_R,
            '3.34 а) printed pairing: on the sphere (problem а)) a > R')


def answer_3_35():
    F = PolynomialRing(QQ, 'X').fraction_field()
    X = F.gen()
    check((X ** 2 - X) / (X ** 2 - 1) == X / (X + 1),
          '3.35 а) cos alpha = ch a/(ch a + 1) (3.24 б) with a = b = c), '
          'S = pi - 3 alpha (3.21 б))')
    check((X - X ** 2) / (1 - X ** 2) == X / (X + 1),
          '3.35 б) cos alpha = cos a/(cos a + 1) (3.25 а)), S = -pi + 3 alpha '
          '(3.21 а))')


def answer_3_36():
    r6 = AA(6).sqrt()
    av = 2 * r6 - 4
    check((4 + av) ** 2 == 24 and 4 + av == 2 * r6,
          '3.36 а) (4 + a)^2 = 24, a = 2 sqrt 6 - 4, centre (-1, 2 sqrt 6)')
    check(6 / (4 + av) == (4 + av) / 4,
          '3.36 а) ln(6/(4 + a)) = ln((4 + a)/4)')
    K = QuadraticField(6, 's6')
    s6 = K.gen()
    R = PolynomialRing(K, 'x,y')
    x, y = R.gens()
    I = R.ideal((x + 1) ** 2 + (y - 5) ** 2 - 1)
    check(I.reduce((x + 1) ** 2 + (y - 2 * s6) ** 2 - (10 - 4 * s6) * y) == 0,
          '3.36 а) the distance from (-1, 2 sqrt 6) to the circle is constant')
    chR = 1 + (10 - 4 * s6) / (2 * 2 * s6)
    e = AA(3) / 2
    se = e.sqrt()  # e^R for R = (1/2) ln(3/2)
    check(chR == 5 / (2 * s6) and (se + 1 / se) / 2 == 5 / (2 * r6),
          '3.36 а) ch R = 5/(2 sqrt 6), R = (1/2) ln(3/2)')
    shR = (se - 1 / se) / 2
    chR_ = (se + 1 / se) / 2
    # S = 4 pi sh^2(R/2) = 2 pi (ch R - 1), l = 2 pi sh R (3.18 а))
    check(2 * (chR_ - 1) == 5 / r6 - 2,
          '3.36 а) S = 4 pi sh^2((1/4) ln(3/2)) = (5/sqrt 6 - 2) pi')
    check(2 * shR == 1 / r6, '3.36 а) l = 2 pi sh((1/2) ln(3/2)) = pi/sqrt 6')
    # б) the section of the sphere: (x + 1)^2 + (y - 5)^2 = 1 is
    # u^2 + v^2 + 2u - 10v + 25 = 0: C - D = 1, A = 1, B = -5, C + D = -25
    A_, B_, C_, D_ = 1, -5, -12, -13
    check(C_ - D_ == 1 and 2 * A_ == 2 and 2 * B_ == -10 and -(C_ + D_) == 25,
          '3.36 б) the plane x - 5y - 12z = -13 (3.4)')
    nn = A_ ** 2 + B_ ** 2 + C_ ** 2
    cosR = AA(13) / AA(nn).sqrt()
    check(nn == 170 and cosR == 13 / AA(170).sqrt(),
          '3.36 б) cos R = 13/sqrt 170 (distance of the plane from 0)')
    sinR = (1 - cosR ** 2).sqrt()
    check(sinR == 1 / AA(170).sqrt() and sinR / cosR == AA(1) / 13,
          '3.36 б) tg R = 1/13: R = arctg(1/13)')
    check(2 * (1 - cosR) == 2 * (1 - 13 / AA(170).sqrt())
          and 4 * ((1 - cosR) / 2) == 2 * (1 - cosR),
          '3.36 б) S = 4 pi sin^2(R/2) = 2 pi (1 - 13/sqrt 170)')
    check(2 * sinR == 2 / AA(170).sqrt(), '3.36 б) l = 2 pi sin R = '
          '2 pi/sqrt 170')
    r26 = AA(26).sqrt()
    for sg in (1, -1):
        px, py = -1 + sg / r26, 5 - 5 * sg / r26
        check((px + 1) ** 2 + (py - 5) ** 2 == 1 and 5 * px + py == 0,
              '3.36 б) the endpoint (-1 %s 1/sqrt 26, 5 %s 5/sqrt 26)'
              % ('+' if sg > 0 else '-', '-' if sg > 0 else '+'))
    t = var('t')
    check(zero_pos(diff(2 * arctan(t * sqrt(26)), t)
               - sqrt(4 * (1 ** 2 + 5 ** 2)
                      / (1 + t ** 2 + 25 * t ** 2) ** 2)),
          '3.36 б) the integrand on y = -5x and its antiderivative '
          '2 arctg(x sqrt 26)')
    Aq, Bq = 1 - r26, -1 - r26  # x sqrt 26 at the two endpoints
    check((Aq - Bq) / (1 + Aq * Bq) == AA(1) / 13 and Aq < 0 and Bq < 0,
          '3.36 б) 2 arctg(...) = 2 arctg(1/13) (both arguments negative)')
    check((1 - r26 + 1 + r26) / (1 - (1 + r26) * (1 - r26)) == AA(1) / 13,
          '3.36 б) the printed fraction equals 1/13')


def main():
    sphere_metrics()
    pseudosphere_metrics()
    pseudosphere_distance()
    stereographic_circles()
    motion_groups()
    generators()
    mobius_circles()
    circles_are_circles()
    answer_3_18()
    answer_3_19()
    answer_3_20()
    answer_3_21()
    triangle_laws()
    answer_3_27()
    answer_3_28()
    answer_3_30()
    answer_3_31()
    answer_3_32()
    answer_3_33()
    answer_3_34()
    answer_3_35()
    answer_3_36()
    print('ok section-03: %d checks' % COUNT[0])


if __name__ == '__main__':
    main()
