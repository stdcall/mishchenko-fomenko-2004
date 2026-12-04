r"""Exact checks of Section 5 "Riemannian metric" (Sage).

Run: sage -python checks/sage/section-05.py (plain asserts; do not use -O).
The last line of the output is "ok section-05: N checks".

Book: A. S. Mishchenko, Yu. P. Solov'ev, A. T. Fomenko, Sbornik zadach po
differentsial'noi geometrii i topologii, 2nd ed., Fizmatlit, Moscow, 2004,
Section 5 (problems pp. 37-45, answers pp. 264-269).  Pages are the printed
pages.  The expected values are the book's: formulas and numbers written
below as literals read off the printed page; our Typst source is not parsed.
Where the book is wrong, the printed reading is kept as a refuted check
(function `refuted`: the printed reading must fail) next to the corrected
one.  Items a), b), c), ... of a problem are the book's lettered items in
order.  Symbolic checks use the symbolic ring with explicit assumptions
(radicals are canonicalized only where the variables under them are
positive) or polynomial rings over QQ; no floating point is used for
equalities or signs.  Frenet-frame computations (answer 5.2) are done in
the coordinates of the moving orthonormal frame v, n, b with
v' = k n, n' = -k v + kappa b, b' = -kappa n.

What is checked:

  * 5.1 (p. 264): the first forms of the sphere, the ellipsoid, the cone
    and the cylinder; for the cone the corrected coefficient
    2(b^2 - a^2) v sin u cos u of du dv, the printed one without v refuted;
  * 5.2 (p. 265): a)-c) for arbitrary curves rho(s) with natural
    parameter, a constant vector e and a unit vector function e(s);
    d), h), i) (canal surface, principal normal and binormal surfaces) in
    the Frenet frame with arbitrary k(s), kappa(s); e)-g) explicitly; k) the
    corrected coefficient ch^2(z/a) of dz^2 (the printed sh^2 refuted);
  * 5.3 (p. 265): the pseudosphere, a^2 ctg^2 u du^2 + a^2 sin^2 u dv^2;
  * angles: 5.4 (cos = 2/3), 5.5 (cos = 7/9 for the pair of lines; the
    tangent vectors (1, 2), (1, -2) give -7/9, the supplementary angle),
    5.6, 5.7 (-sqrt 7/sqrt 11 for the directions (1, 2), (1, -2)), 5.12
    (for the directions (2, -1), (1, 4); the reversed (-2, 1) gives the
    opposite sign), 5.13 (F = 0, the angle pi/2);
  * 5.8-5.11 (pp. 40-41, 265): the matrices are positive definite where
    stated (determinant and the (1, 1) entry); the lengths pi R (5.8, 5.9 a,
    5.10), 2 pi R sqrt(alpha) (5.9 b) and the corrected 2 pi sqrt(alpha)
    (5.11; the printed 2 pi alpha refuted for alpha = 4); the angles pi/2
    with the lines v = k u, y = k x;
  * 5.14: the derivative of the printed answer is sqrt(u^2 + 1)/u, i.e.
    sqrt(E) du = sqrt(G) dv, so the curves bisect the angles;
  * 5.15: E = u^2/(u^2 - a^2), F = 0, G = u^2; the corrected
    v = tg theta ln(u + sqrt(u^2 - a^2)) meets v = const at the angle theta;
    the printed factor tg theta / a refuted for a = 2;
  * 5.16: the curves y^2 + z^2 = const and x^2 + z^2 = const on xy = az
    are orthogonal to the rulings x = const, y = const respectively;
  * 5.17 (pp. 265-266): the loxodrome equation, the vectors v, n, b of the
    printed answer (b = [v, n] with r', r'' and the Frenet orientation), the
    curvature k and the torsion kappa;
  * 5.19 (pp. 266-267): ds on AB and AC (the corrected factor a; the
    printed ds = (v^2/2 + 1) dv refuted), the lengths 7a/6, a, the perimeter
    10a/3, cos A = 1, cos B = cos C = 2/3, the area of c);
  * 5.20 (p. 267): the area (v0^2 + sh^2 v0)/4, the sides v0, sh v0,
    sqrt 2 sh v0, the angles pi/2, pi/4, pi/4;
  * 5.21, 5.22 (p. 267): 2 alpha R^2 and 4 pi^2 r R;
  * 5.23 (p. 267): with h' = lambda g the area forms differ by lambda
    (2 x 2, generic entries);
  * 5.25 (p. 267): the stereographic formulas are mutually inverse, the
    poles go to 0 and infinity, zeta -> a zeta pulls the metric
    4|d zeta|^2/(1 + |zeta|^2)^2 back to a conformal multiple;
  * 5.26 (p. 268): G, G', det G = det G' = 1 + u^2 + v^2;
  * 5.27 (p. 268): the catenoid R(u, v) has the metric of the helicoid,
    u = a sh(z/a) gives R(z, phi); the printed R(z, phi) without the factor
    a in the second coordinate is not a surface of revolution (refuted,
    a = 2);
  * 5.28 (p. 268): both metrics and the correspondence of the problem;
  * 5.29 (p. 268): with r^2 = rho^2 + a^2 and phi = v + h(rho),
    h' = a^2/(rho (rho^2 + a^2)), the two metrics coincide (the second
    equation is ours; the book gives only the first);
  * 5.30 (pp. 268-269): the two metrics for an arbitrary F(u), and the
    printed conditions on G and H make the correspondence an isometry;
  * 5.32, 5.33 (p. 269): the metrics ds^2 + dv^2 of a cylinder and
    v^2 du^2 + dv^2 of a cone (u the arc length of e(u) on the unit sphere).

Not checked (no computable answer): 5.18, 5.24, 5.31 (no answers), the
general statements of 5.23 (conformality as a multiple of the metric), 5.25
(the classification of conformal maps of the sphere), 5.34 (the qualitative
answer "no").

What these checks do NOT establish.  An identity in the symbolic ring with
arbitrary functions holds for all functions where the written expressions
are defined; numerical parameters (a = 2, alpha = 4) are single refuting
cases.  The Frenet-frame identities assume the Frenet equations; the
statements "metric", "local isometry" are reduced to the coefficient
identities stated.  Nothing here compares our text with the printed book.
"""
from sage.all import (
    QQ, SR, PolynomialRing, arctan, arcsinh, assume, cos, cosh, function,
    integrate, ln, matrix, oo, pi, sin, sinh, sqrt, tan, var, vector,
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
    """Exact zero test in the symbolic ring (circular and hyperbolic
    functions; the latter are rewritten through exponentials if needed)."""
    e = SR(e)
    if bool(e.simplify_full() == 0):
        return True
    return bool(e.exponentialize().simplify_full() == 0)


def zero_pos(e):
    """Exact zero test when every variable under a radical is positive."""
    e = SR(e)
    if bool(e.canonicalize_radical().simplify_full() == 0):
        return True
    return zero(e)


def vzero(w):
    return all(zero(c) for c in w)


def vdiff(w, x):
    return vector(SR, [SR(c).diff(x) for c in w])


def cross(p, q):
    return vector(SR, [p[1] * q[2] - p[2] * q[1], p[2] * q[0] - p[0] * q[2],
                       p[0] * q[1] - p[1] * q[0]])


def first_form(r, x, y):
    ru, rv = vdiff(r, x), vdiff(r, y)
    return (ru.dot_product(ru), ru.dot_product(rv), rv.dot_product(rv))


def cos_angle(G, p, q):
    """cos of the angle between the vectors p, q in the metric G."""
    p, q = vector(SR, p), vector(SR, q)
    return (p * G * q) / sqrt((p * G * p) * (q * G * q))


u, v, s, t, x, y, z = var('u v s t x y z', domain='real')
a, b, c, R = var('a b c R', domain='positive')


# ---------------------------------------------------------------------------
# 5.1, 5.2, 5.3: first quadratic forms.

def first_forms():
    E, F, G = first_form(vector(SR, [a * cos(u) * cos(v), a * sin(u) * cos(v),
                                     a * sin(v)]), u, v)
    check(zero(E - a ** 2 * cos(v) ** 2) and zero(F) and zero(G - a ** 2),
          '5.1 a): a^2 (cos^2 v du^2 + dv^2)')
    E, F, G = first_form(vector(SR, [a * cos(u) * cos(v), b * sin(u) * cos(v),
                                     c * sin(v)]), u, v)
    check(zero(E - (a ** 2 * sin(u) ** 2 + b ** 2 * cos(u) ** 2) * cos(v) ** 2)
          and zero(2 * F - 2 * (a ** 2 - b ** 2) * sin(u) * cos(u) * sin(v)
                   * cos(v))
          and zero(G - ((a ** 2 * cos(u) ** 2 + b ** 2 * sin(u) ** 2)
                        * sin(v) ** 2 + c ** 2 * cos(v) ** 2)),
          '5.1 b): the ellipsoid')
    E, F, G = first_form(vector(SR, [a * v * cos(u), b * v * sin(u), c * v]),
                         u, v)
    check(zero(E - v ** 2 * (a ** 2 * sin(u) ** 2 + b ** 2 * cos(u) ** 2))
          and zero(G - (a ** 2 * cos(u) ** 2 + b ** 2 * sin(u) ** 2 + c ** 2)),
          '5.1 c): E and G of the cone')
    check(zero(2 * F - 2 * (b ** 2 - a ** 2) * v * sin(u) * cos(u)),
          '5.1 c) corrected: 2(b^2 - a^2) v sin u cos u du dv')
    refuted(zero((2 * F - 2 * (b ** 2 - a ** 2) * sin(u) * cos(u))
                 .subs(a=1, b=2)),
            '5.1 c) printed: 2(b^2 - a^2) sin u cos u du dv (a = 1, b = 2)')
    E, F, G = first_form(vector(SR, [a * cos(u), b * sin(u), c * v]), u, v)
    check(zero(E - (a ** 2 * sin(u) ** 2 + b ** 2 * cos(u) ** 2)) and zero(F)
          and zero(G - c ** 2), '5.1 d): the cylinder')

    # 5.2 a)-c): arbitrary curve rho(s); |rho'| = 1 is used as |v| = 1.
    rho = vector(SR, [function('r%d' % i)(s) for i in range(3)])
    vel = vdiff(rho, s)
    lam = var('lam', domain='real')
    e0 = vector(SR, var('e0 e1 e2', domain='real'))
    E, F, G = first_form(rho + lam * e0, s, lam)
    check(zero(E - vel.dot_product(vel)) and zero(F - vel.dot_product(e0))
          and zero(G - e0.dot_product(e0)),
          '5.2 a): ds^2 + 2<v, e> ds d lambda + <e, e> d lambda^2')
    E, F, G = first_form(v * rho, s, v)
    check(zero(E - v ** 2 * vel.dot_product(vel))
          and zero(F - v * vel.dot_product(rho))
          and zero(G - rho.dot_product(rho)),
          '5.2 b): v^2 ds^2 + 2v<v, rho> ds dv + <rho, rho> dv^2')
    al, be = function('al')(s), function('be')(s)
    es = vector(SR, [cos(al) * cos(be), cos(al) * sin(be), sin(al)])
    E, F, G = first_form(rho + lam * es, s, lam)
    w = vel + lam * vdiff(es, s)
    check(zero(E - w.dot_product(w)) and zero(F - es.dot_product(vel))
          and zero(G - 1),
          '5.2 c): |v + lambda de/ds|^2 ds^2 + 2<e, v> ds d lambda + '
          'd lambda^2 (|e| = 1)')

    # 5.2 d), h), i): the Frenet frame (coordinates in v, n, b).
    k, ka = function('k')(s), function('ka')(s)

    def fd(X):
        """d/ds of x1 v + x2 n + x3 b in frame coordinates."""
        x1, x2, x3 = X
        return vector(SR, [x1.diff(s) - k * x2,
                           x2.diff(s) + k * x1 - ka * x3,
                           x3.diff(s) + ka * x2])

    ph = var('ph', domain='real')
    one = vector(SR, [1, 0, 0])              # rho' = v
    Rs = one + fd(vector(SR, [0, cos(ph), sin(ph)]))
    Rp = vector(SR, [0, -sin(ph), cos(ph)])
    check(zero(Rs.dot_product(Rs) - ((1 - k * cos(ph)) ** 2 + ka ** 2))
          and zero(Rs.dot_product(Rp) - ka) and zero(Rp.dot_product(Rp) - 1),
          '5.2 d): ((1 - k cos phi)^2 + kappa^2) ds^2 + 2 kappa ds dphi + '
          'dphi^2')
    Rs = one + lam * fd(vector(SR, [0, 1, 0]))
    Rl = vector(SR, [0, 1, 0])
    check(zero(Rs.dot_product(Rs) - ((1 - lam * k) ** 2 + ka ** 2 * lam ** 2))
          and zero(Rs.dot_product(Rl)) and zero(Rl.dot_product(Rl) - 1),
          '5.2 h): ((1 - lambda k)^2 + kappa^2 lambda^2) ds^2 + d lambda^2')
    Rs = one + lam * fd(vector(SR, [0, 0, 1]))
    Rl = vector(SR, [0, 0, 1])
    check(zero(Rs.dot_product(Rs) - (1 + lam ** 2 * ka ** 2))
          and zero(Rs.dot_product(Rl)) and zero(Rl.dot_product(Rl) - 1),
          '5.2 i): (1 + lambda^2 kappa^2) ds^2 + d lambda^2')

    f1, f2 = function('f1')(v), function('f2')(v)
    E, F, G = first_form(vector(SR, [f1 * cos(u), f1 * sin(u), f2]), u, v)
    check(zero(E - f1 ** 2) and zero(F)
          and zero(G - f1.diff(v) ** 2 - f2.diff(v) ** 2),
          "5.2 e): phi^2 du^2 + (phi'^2 + psi'^2) dv^2")
    E, F, G = first_form(vector(SR, [(a + b * cos(v)) * cos(u),
                                     (a + b * cos(v)) * sin(u), b * sin(v)]),
                         u, v)
    check(zero(E - (a + b * cos(v)) ** 2) and zero(F) and zero(G - b ** 2),
          '5.2 f): the torus')
    E, F, G = first_form(vector(SR, [u * cos(v), u * sin(v), a * v]), u, v)
    check(zero(E - 1) and zero(F) and zero(G - u ** 2 - a ** 2),
          '5.2 g): the helicoid du^2 + (u^2 + a^2) dv^2')
    E, F, G = first_form(vector(SR, [a * cosh(z / a) * cos(ph),
                                     a * cosh(z / a) * sin(ph), z]), z, ph)
    check(zero(G - a ** 2 * cosh(z / a) ** 2) and zero(F)
          and zero(E - cosh(z / a) ** 2),
          '5.2 k) corrected: a^2 ch^2(z/a) dphi^2 + ch^2(z/a) dz^2')
    refuted(zero((E - sinh(z / a) ** 2).subs(z=0, a=1)),
            '5.2 k) printed: sh^2(z/a) dz^2 (z = 0)')

    E, F, G = first_form(vector(SR, [a * sin(u) * cos(v), a * sin(u) * sin(v),
                                     a * (ln(tan(u / 2)) + cos(u))]), u, v)
    w = var('w', domain='real')        # u = 2w, to expand tg(u/2)
    check(zero((E - a ** 2 * cos(u) ** 2 / sin(u) ** 2).subs(u=2 * w)
               .trig_expand()) and zero(F)
          and zero(G - a ** 2 * sin(u) ** 2),
          '5.3: a^2 ctg^2 u du^2 + a^2 sin^2 u dv^2')


# ---------------------------------------------------------------------------
# Angles, lengths and metrics: 5.4-5.16.

def angles_and_lengths():
    # 5.4: x = u cos v, y = u sin v, z = u^2; v = u + 1, v = 3 - u meet at
    # (u, v) = (1, 2).
    E, F, G = first_form(vector(SR, [u * cos(v), u * sin(v), u ** 2]), u, v)
    Gm = matrix(SR, [[E, F], [F, G]]).subs(u=1, v=2)
    check(zero(cos_angle(Gm, (1, 1), (1, -1)) - QQ(2) / 3),
          '5.4: cos theta = 2/3')
    # 5.5: du^2 + 2 dv^2, lines v = 2u, v = -2u.
    Gm = matrix(SR, [[1, 0], [0, 2]])
    check(zero(cos_angle(Gm, (1, 2), (-1, 2)) - QQ(7) / 9),
          '5.5: cos theta = 7/9 (the acute angle between the lines)')
    check(zero(cos_angle(Gm, (1, 2), (1, -2)) + QQ(7) / 9),
          '5.5: the tangent vectors (1, 2), (1, -2) make the angle '
          'arccos(-7/9) = pi - arccos(7/9)')
    # 5.6: helicoid, u + v = 0 and u - v = 0 at (0, 0).
    E, F, G = first_form(vector(SR, [u * cos(v), u * sin(v), a * v]), u, v)
    Gm = matrix(SR, [[E, F], [F, G]]).subs(u=0, v=0)
    check(zero_pos(cos_angle(Gm, (1, -1), (1, 1))
                   - (1 - a ** 2) / (1 + a ** 2)),
          '5.6: cos theta = (1 - a^2)/(1 + a^2)')
    # 5.7.
    Gm = matrix(SR, [[2, 1], [1, 4]])
    cs = cos_angle(Gm, (1, 2), (1, -2))
    check(zero(cs + sqrt(7) / sqrt(11)),
          '5.7: cos theta = -sqrt 7/sqrt 11 for the directions (1, 2), '
          '(1, -2)')
    # 5.12: u + 2v = 0, 4u - v = 0 on the helicoid, at (0, 0).
    Gm = matrix(SR, [[E, F], [F, G]]).subs(u=0, v=0)
    printed = (2 - 4 * a ** 2) / sqrt((4 + a ** 2) * (1 + 16 * a ** 2))
    check(zero_pos(cos_angle(Gm, (2, -1), (1, 4)) - printed),
          '5.12: cos theta = (2 - 4a^2)/sqrt((4 + a^2)(1 + 16a^2))')
    check(zero_pos(cos_angle(Gm, (-2, 1), (1, 4)) + printed),
          '5.12: the reversed direction gives the supplementary angle')
    # 5.13.
    E, F, G = first_form(vector(SR, [u * (3 * v ** 2 - u ** 2 - QQ(1) / 3),
                                     v * (3 * u ** 2 - v ** 2 - QQ(1) / 3),
                                     2 * u * v]), u, v)
    check(zero(F), '5.13: F = 0, the coordinate lines meet at pi/2')

    # 5.8: positive definite, the line u = v has length pi R.
    Q = 1 + u ** 2 + v ** 2
    Gm = R ** 2 / Q ** 2 * matrix(SR, [[1 + v ** 2, -u * v],
                                       [-u * v, 1 + u ** 2]])
    check(zero(Gm.det() - R ** 4 / Q ** 3) and zero(Gm[0, 0] * Q ** 2
                                                   - R ** 2 * (1 + v ** 2)),
          '5.8: det G = R^4/(1 + u^2 + v^2)^3 > 0, G_11 > 0')
    ds2 = (vector(SR, [1, 1]) * Gm * vector(SR, [1, 1])).subs(v=u)
    check(zero(ds2 - 2 * R ** 2 / (1 + 2 * u ** 2) ** 2),
          '5.8: on u = v, ds^2 = 2R^2 du^2/(1 + 2u^2)^2')
    check(zero(integrate(sqrt(2) * R / (1 + 2 * u ** 2), u, -oo, oo) - pi * R),
          '5.8: l = pi R')
    # 5.9, 5.10.
    P = 1 - u ** 2 - v ** 2
    for sign, name in ((1, '5.9'), (-1, '5.10')):
        Gm = R ** 2 / P * matrix(SR, [[1 - v ** 2, sign * u * v],
                                      [sign * u * v, 1 - u ** 2]])
        check(zero(Gm.det() - R ** 4 / P),
              name + ': det G = R^4/(1 - u^2 - v^2) > 0 in the disc')
        check(zero(Gm[0, 0].subs(v=0) - R ** 2 / (1 - u ** 2))
              and zero(integrate(R / sqrt(1 - u ** 2), u, -1, 1) - pi * R),
              name + ' a): the diameter v = 0 has length pi R')
    Gm = R ** 2 / P * matrix(SR, [[1 - v ** 2, u * v], [u * v, 1 - u ** 2]])
    al = var('al', domain='positive')
    tang = vector(SR, [-v, u])
    rad = vector(SR, [u, v])
    q = (tang * Gm * tang).subs(v=sqrt(al - u ** 2))
    check(zero(q - R ** 2 * al),
          '5.9 b): the tangent (-v, u) of S_alpha has |.|^2 = R^2 alpha, so '
          'l_alpha = 2 pi R sqrt(alpha)')
    check(zero(tang * Gm * rad), '5.9 b): theta = pi/2 with v = k u')
    # 5.11.
    r2 = x ** 2 + y ** 2
    Gm = 1 / r2 ** 4 * matrix(SR, [[4 * x ** 2 + r2 ** 4, 4 * x * y],
                                   [4 * x * y, 4 * y ** 2 + r2 ** 4]])
    check(zero(Gm.det() - (4 * r2 + r2 ** 4) / r2 ** 4),
          '5.11: det G = (4r^2 + r^8)/r^8 > 0, a metric off the origin')
    tang = vector(SR, [-y, x])
    q = tang * Gm * tang
    check(zero(q - r2), '5.11: |(-y, x)|^2 = x^2 + y^2 = alpha')
    th = var('th', domain='real')
    speed = sqrt(q.subs(x=sqrt(al) * cos(th), y=sqrt(al) * sin(th)))
    ell = integrate(speed.canonicalize_radical(), th, 0, 2 * pi)
    check(zero(ell - 2 * pi * sqrt(al)),
          '5.11 corrected: l = 2 pi sqrt(alpha)')
    refuted(zero((ell - 2 * pi * al).subs(al=4)),
            '5.11 printed: l = 2 pi alpha (alpha = 4)')
    check(zero(tang * Gm * vector(SR, [x, y])),
          '5.11: theta = pi/2 with y = k x')

    # 5.14: paraboloid (u cos v, u sin v, u^2/2).
    E, F, G = first_form(vector(SR, [u * cos(v), u * sin(v), u ** 2 / 2]),
                         u, v)
    check(zero(E - 1 - u ** 2) and zero(F) and zero(G - u ** 2),
          '5.14: E = 1 + u^2, F = 0, G = u^2')
    up = var('up', domain='positive')
    ans = sqrt(up ** 2 + 1) + ln((sqrt(up ** 2 + 1) - 1) / up)
    check(zero_pos(ans.diff(up) - sqrt(up ** 2 + 1) / up),
          '5.14: v = +-(sqrt(u^2 + 1) + ln((sqrt(u^2 + 1) - 1)/u)) + const '
          'solves sqrt(E) du = +-sqrt(G) dv (equal angles with both '
          'coordinate lines)')

    # 5.15.
    assume(u > a)
    E, F, G = first_form(vector(SR, [u * cos(v), u * sin(v),
                                     a * ln(u + sqrt(u ** 2 - a ** 2))]), u, v)
    check(zero(E - u ** 2 / (u ** 2 - a ** 2)) and zero(F)
          and zero(G - u ** 2), '5.15: E = u^2/(u^2 - a^2), F = 0, G = u^2')
    T = var('T', domain='positive')       # T = tg theta
    vc = T * ln(u + sqrt(u ** 2 - a ** 2))
    vp = vc.diff(u)
    # the angle with v = const (direction (1, 0)): tg = sqrt(G) v'/sqrt(E),
    # compared through tg^2 (both sides positive)
    check(zero(G * vp ** 2 / E - T ** 2),
          '5.15 corrected: v = tg theta ln(u + sqrt(u^2 - a^2)) + const')
    refuted(zero((G * (vc / a).diff(u) ** 2 / E - T ** 2).subs(a=2)),
            '5.15 printed: v = (tg theta/a) ln(u + sqrt(u^2 - a^2)) + const '
            '(a = 2)')

    # 5.16: xy = az; the rulings x = const have direction (0, a, x), the
    # rulings y = const (a, 0, y).
    Rq = PolynomialRing(QQ, 'X,Y,A')
    X, Y, A = Rq.gens()
    K = Rq.fraction_field()
    Z = K(X * Y) / A
    gS = vector(K, [Y, X, -A])                 # grad(xy - az)
    t1 = cross_k(gS, vector(K, [0, 2 * Y, 2 * Z]))
    check(t1.dot_product(vector(K, [0, A, X])) == 0,
          '5.16 a): y^2 + z^2 = const, xy = az meets the rulings x = const '
          'at right angles')
    t2 = cross_k(gS, vector(K, [2 * X, 0, 2 * Z]))
    check(t2.dot_product(vector(K, [A, 0, Y])) == 0,
          '5.16 b): x^2 + z^2 = const, xy = az meets the rulings y = const '
          'at right angles')


def cross_k(p, q):
    return vector([p[1] * q[2] - p[2] * q[1], p[2] * q[0] - p[0] * q[2],
                   p[0] * q[1] - p[1] * q[0]])


# ---------------------------------------------------------------------------
# 5.17: the loxodrome.

def loxodrome():
    T = var('T', domain='positive')        # T = tg theta, 0 < theta < pi/2
    U = var('U', domain='real')            # U = u(v) along the curve
    w = var('w', domain='real')
    assume(cos(v) > 0)
    uv = T * ln(tan(pi / 4 + v / 2))
    check(zero((uv.diff(v) - T / cos(v)).subs(v=2 * w).trig_expand()),
          '5.17: u = tg theta ln tg(pi/4 + v/2) has du/dv = tg theta/cos v')
    r = a * vector(SR, [cos(v) * cos(U), cos(v) * sin(U), sin(v)])
    ru, rv = vdiff(r, U), vdiff(r, v)

    def D(e):
        """d/dv along the loxodrome: dU/dv = T/cos v."""
        e = SR(e)
        return e.diff(v) + e.diff(U) * T / cos(v)

    r1 = vector(SR, [D(e) for e in r])
    r2 = vector(SR, [D(e) for e in r1])
    r3 = vector(SR, [D(e) for e in r2])
    ct2 = 1 / (1 + T ** 2)                 # cos^2 theta
    c2 = r1.dot_product(rv) ** 2 / (r1.dot_product(r1)
                                    * rv.dot_product(rv))
    check(zero(c2 - ct2) and zero(r1.dot_product(rv) - a ** 2),
          '5.17: the curve meets the meridians u = const at the angle theta')
    wv = vector(SR, [-sin(v) * cos(U) - sin(U) * T,
                     -sin(v) * sin(U) + cos(U) * T, cos(v)])
    check(vzero(r1 - a * wv) and zero(wv.dot_product(wv) - 1 / ct2),
          '5.17: v = cos theta (-sin v cos u - sin u tg theta, '
          '-sin v sin u + cos u tg theta, cos v)')
    wb = vector(SR, [sin(U), -cos(U), T / cos(v)])
    bb = cross(r1, r2)
    check(vzero(bb - a ** 2 * (1 + T ** 2) * wb),
          '5.17: b is the positive multiple of (sin u, -cos u, '
          'tg theta/cos v): [r\', r"] = a^2 (1 + tg^2 theta) times it')
    check(zero(wb.dot_product(wb) - (1 + T ** 2 / cos(v) ** 2)),
          '5.17: |(sin u, -cos u, tg theta/cos v)|^2 = 1 + tg^2 theta/cos^2 v')
    wn = vector(SR, [-cos(U) * cos(v) + tan(v) * sin(U) * T
                     - cos(U) / cos(v) * T ** 2,
                     -sin(U) * cos(v) - tan(v) * cos(U) * T
                     - sin(U) / cos(v) * T ** 2,
                     -sin(v)])
    check(vzero(cross(wb, wv) - wn),
          '5.17: n = [b, v]: the printed n with the factor '
          'cos theta/sqrt(1 + tg^2 theta/cos^2 v)')
    cc = cross(r1, r2)
    k2 = cc.dot_product(cc) / r1.dot_product(r1) ** 3
    check(zero(k2 - ct2 / a ** 2 * (1 + T ** 2 / cos(v) ** 2)),
          '5.17: k = (cos theta/a) sqrt(1 + tg^2 theta/cos^2 v)')
    tors = matrix(SR, [r1, r2, r3]).det() / cc.dot_product(cc)
    check(zero(tors - T / (a * (cos(v) ** 2 + T ** 2))),
          '5.17: kappa = tg theta/(a (cos^2 v + tg^2 theta))')


# ---------------------------------------------------------------------------
# 5.19-5.22: triangles and areas.

def areas():
    w = var('w', domain='positive')
    # 5.19: ds^2 = du^2 + (u^2 + a^2) dv^2.
    met = lambda du, dv, uu: du ** 2 + (uu ** 2 + a ** 2) * dv ** 2
    ds2 = met(a * v, 1, a * v ** 2 / 2)
    check(zero(ds2 - a ** 2 * (v ** 4 / 4 + v ** 2 + 1))
          and zero(ds2 - a ** 2 * (v ** 2 / 2 + 1) ** 2),
          '5.19 a) corrected: on AB ds^2 = a^2(v^4/4 + v^2 + 1) dv^2, '
          'ds = a (v^2/2 + 1) dv')
    check(zero(met(-a * v, 1, -a * v ** 2 / 2) - ds2), '5.19 a): AC alike')
    refuted(zero((ds2 - (v ** 2 / 2 + 1) ** 2).subs(a=2, v=1)),
            '5.19 a) printed: ds = (v^2/2 + 1) dv (a = 2)')
    ab = a * integrate(v ** 2 / 2 + 1, v, 0, 1)
    check(zero(ab - 7 * a / 6) and zero(ab + ab + a - 10 * a / 3),
          '5.19 a): AB = AC = 7a/6, CB = a, perimeter 10a/3')
    # angles: A = (0, 0), B = (a/2, 1); AB has direction (a v, 1).
    Gm = lambda uu: matrix(SR, [[1, 0], [0, uu ** 2 + a ** 2]])
    check(zero_pos(cos_angle(Gm(0), (0, 1), (0, 1)) - 1), '5.19 b): cos A = 1')
    check(zero_pos(cos_angle(Gm(a / 2), (-a, -1), (-1, 0)) - QQ(2) / 3),
          '5.19 b): cos B = 2/3')
    check(zero_pos(cos_angle(Gm(-a / 2), (a, -1), (1, 0)) - QQ(2) / 3),
          '5.19 b): cos C = 2/3')
    inner = integrate(sqrt(u ** 2 + a ** 2), u, -a * w, a * w)
    S = integrate(inner, w, 0, 1).subs({arcsinh(1): ln(1 + sqrt(2))})
    check(zero_pos(S - a ** 2 * (QQ(2) / 3 - sqrt(2) / 3 + ln(1 + sqrt(2)))),
          '5.19 c): S = a^2 (2/3 - sqrt 2/3 + ln(1 + sqrt 2)) '
          '(arsh 1 = ln(1 + sqrt 2))')

    # 5.20: r = (u sin v, u cos v, v): E = 1, F = 0, G = u^2 + 1.
    E, F, G = first_form(vector(SR, [u * sin(v), u * cos(v), v]), u, v)
    check(zero(E - 1) and zero(F) and zero(G - u ** 2 - 1),
          '5.20: E = 1, F = 0, G = 1 + u^2')
    v0 = var('v0', domain='positive')
    inner = (sinh(w) * cosh(w) + w) / 2
    check(zero((inner.diff(w) - sqrt(sinh(w) ** 2 + 1) * cosh(w))
               .exponentialize().canonicalize_radical()),
          '5.20 a): int_0^(sh v) sqrt(1 + u^2) du = (sh v ch v + v)/2 '
          '(derivative in the upper limit)')
    area = (v0 ** 2 + sinh(v0) ** 2) / 4
    check(zero(area.diff(v0) - inner.subs(w=v0)) and zero(area.subs(v0=0)),
          '5.20 a): area (v0^2 + sh^2 v0)/4')
    ds_side = sqrt(met_h(cosh(v), 1, sinh(v)))
    check(zero_pos((ds_side - sqrt(2) * cosh(v)).exponentialize()),
          '5.20 b): on u = sh v, ds = sqrt 2 ch v dv')
    check(zero(integrate(sqrt(2) * cosh(v), v, 0, v0) - sqrt(2) * sinh(v0))
          and zero(integrate(1, v, 0, v0) - v0)
          and zero(integrate(1, u, 0, sinh(v0)) - sinh(v0)),
          '5.20 b): sides v0, sh v0, sqrt 2 sh v0')
    Gh = lambda uu: matrix(SR, [[1, 0], [0, uu ** 2 + 1]])
    check(zero(cos_angle(Gh(0), (0, 1), (1, 0))), '5.20 c): pi/2 at (0, v0)')
    check(zero(cos_angle(Gh(0), (0, 1), (1, 1)) - 1 / sqrt(2)),
          '5.20 c): pi/4 at (0, 0)')
    cB = cos_angle(Gh(sinh(v0)), (1, 0), (cosh(v0), 1))
    check(zero_pos((cB - 1 / sqrt(2)).exponentialize()),
          '5.20 c): pi/4 at (sh v0, v0)')

    # 5.21, 5.22.
    al, th, ph = var('al th ph', domain='positive')
    check(zero(integrate(integrate(R ** 2 * sin(th), th, 0, pi), ph, 0, al)
               - 2 * al * R ** 2), '5.21: S = 2 alpha R^2')
    rr = var('rr', domain='positive')
    E, F, G = first_form(vector(SR, [(R + rr * cos(v)) * cos(u),
                                     (R + rr * cos(v)) * sin(u),
                                     rr * sin(v)]), u, v)
    check(zero(E * G - F ** 2 - rr ** 2 * (R + rr * cos(v)) ** 2)
          and zero(integrate(integrate(rr * (R + rr * cos(v)), u, 0, 2 * pi),
                             v, 0, 2 * pi) - 4 * pi ** 2 * rr * R),
          '5.22: the torus (R > r) has area 4 pi^2 r R')


def met_h(du, dv, uu):
    """The metric du^2 + (1 + u^2) dv^2 of 5.20."""
    return du ** 2 + (uu ** 2 + 1) * dv ** 2


# ---------------------------------------------------------------------------
# 5.23-5.30: conformal maps and local isometries.

def isometries():
    # 5.23: h' = lambda g gives sqrt(det h') = lambda sqrt(det g).
    g11, g12, g22, lm = var('g11 g12 g22 lm', domain='real')
    g = matrix(SR, [[g11, g12], [g12, g22]])
    check(zero((lm * g).det() - lm ** 2 * g.det()),
          '5.23: det(lambda g) = lambda^2 det g, so '
          'd sigma\' = lambda d sigma')

    # 5.25: stereographic projection from the north pole.
    xi, eta = var('xi eta', domain='real')
    den = 1 + xi ** 2 + eta ** 2
    X1, Y1, Z1 = 2 * xi / den, 2 * eta / den, (xi ** 2 + eta ** 2 - 1) / den
    check(zero(X1 ** 2 + Y1 ** 2 + Z1 ** 2 - 1)
          and zero(X1 / (1 - Z1) - xi) and zero(Y1 / (1 - Z1) - eta),
          '5.25: (x1, y1, z1)(xi, eta) lies on S and inverts '
          'xi = x/(1 - z), eta = y/(1 - z)')
    check(zero(Z1.subs(xi=0, eta=0) + 1)
          and zero((Z1.subs(xi=t, eta=0) - 1) * (1 + t ** 2) + 2),
          '5.25: the south pole goes to 0, the north pole to infinity '
          '(z1 -> 1 as |zeta| -> oo)')
    p, q = var('p q', domain='real')     # a = p + i q
    xi1, eta1 = p * xi - q * eta, q * xi + p * eta
    J = matrix(SR, [[xi1.diff(xi), xi1.diff(eta)],
                    [eta1.diff(xi), eta1.diff(eta)]])
    lam1 = 4 / (1 + xi1 ** 2 + eta1 ** 2) ** 2
    pull = lam1 * J.transpose() * J
    check(zero(pull[0, 1]) and zero(pull[0, 0] - pull[1, 1]),
          '5.25: zeta -> a zeta pulls 4|d zeta|^2/(1 + |zeta|^2)^2 back to a '
          'multiple of the same metric (conformal)')

    # 5.26.
    G0 = matrix(SR, [[1 + u ** 2, -u * v], [-u * v, 1 + v ** 2]])
    E, F, G = first_form(vector(SR, [u, v, (u ** 2 - v ** 2) / 2]), u, v)
    check(zero(E - G0[0, 0]) and zero(F - G0[0, 1]) and zero(G - G0[1, 1])
          and zero(G0.det() - (1 + u ** 2 + v ** 2)),
          '5.26: G and det G = 1 + u^2 + v^2')
    E, F, G = first_form(vector(SR, [u, v, sin(t) / 2 * (u ** 2 - v ** 2)
                                     + u * v * cos(t)]), u, v)
    p1 = u * sin(t) + v * cos(t)
    p2 = u * cos(t) - v * sin(t)
    check(zero(E - 1 - p1 ** 2) and zero(F - p1 * p2) and zero(G - 1 - p2 ** 2)
          and zero(E * G - F ** 2 - (1 + u ** 2 + v ** 2)),
          '5.26: G\' and det G\' = 1 + u^2 + v^2 (area preserved)')

    # 5.27.
    E0, F0, G0_ = first_form(vector(SR, [u * sin(v), u * cos(v), a * v]), u, v)
    Rr = vector(SR, [sqrt(a ** 2 + u ** 2) * cos(v), sqrt(a ** 2 + u ** 2)
                     * sin(v), a * ln((u + sqrt(a ** 2 + u ** 2)) / a)])
    E, F, G = first_form(Rr, u, v)
    check(zero(E - E0) and zero(F - F0) and zero(G - G0_)
          and zero(E0 - 1) and zero(G0_ - u ** 2 - a ** 2),
          '5.27: the catenoid R(u, v) has the metric du^2 + (u^2 + a^2) dv^2 '
          'of the helicoid')
    sub = Rr.subs(u=a * sinh(z / a))
    check(zero_pos((sub[0] - a * cosh(z / a) * cos(v)).exponentialize())
          and zero_pos((sub[2] - z).exponentialize()),
          '5.27: u = a sh(z/a) gives R(z, phi) = (a ch(z/a) cos phi, '
          'a ch(z/a) sin phi, z)')
    pr = vector(SR, [a * cosh(z / a) * cos(v), cosh(z / a) * sin(v), z])
    rho2 = (pr[0] ** 2 + pr[1] ** 2).subs(a=2, z=1)
    refuted(zero(rho2.subs(v=0) - rho2.subs(v=pi / 2)),
            '5.27 printed: (a ch(z/a) cos phi, ch(z/a) sin phi, z) is a '
            'surface of revolution (a = 2)')

    # 5.28: conoid (rho cos v, rho sin v, rho + v), hyperboloid
    # (r cos phi, r sin phi, sqrt(r^2 - 1)), phi = v + arctg rho,
    # r^2 = rho^2 + 1.
    rh = var('rh', domain='positive')
    E, F, G = first_form(vector(SR, [rh * cos(v), rh * sin(v), rh + v]), rh, v)
    check(zero(E - 2) and zero(F - 1) and zero(G - rh ** 2 - 1),
          '5.28: the conoid has 2 d rho^2 + 2 d rho dv + (rho^2 + 1) dv^2')
    r = var('r', domain='positive')
    phi2 = var('phi2', domain='real')
    assume(r > 1)
    E2, F2, G2 = first_form(vector(SR, [r * cos(phi2), r * sin(phi2),
                                        sqrt(r ** 2 - 1)]), r, phi2)
    check(zero_pos(E2 - (2 * r ** 2 - 1) / (r ** 2 - 1)) and zero(F2)
          and zero(G2 - r ** 2),
          '5.28: the hyperboloid has (2r^2 - 1)/(r^2 - 1) dr^2 + r^2 dphi^2')
    hyp = vector(SR, [r * cos(phi2), r * sin(phi2), sqrt(r ** 2 - 1)]).subs(
        {r: sqrt(rh ** 2 + 1), phi2: v + arctan(rh)})
    E, F, G = first_form(hyp, rh, v)
    check(zero_pos(E - 2) and zero_pos(F - 1) and zero_pos(G - rh ** 2 - 1),
          '5.28: under phi = v + arctg rho, r^2 = rho^2 + 1 the second metric '
          'becomes the first')

    # 5.29: helicoidal (rho cos v, rho sin v, a(ln(rho/a) + v)) and the
    # surface of revolution z = a sqrt 2 ln(r + sqrt(r^2 - a^2)).
    E, F, G = first_form(vector(SR, [rh * cos(v), rh * sin(v),
                                     a * (ln(rh / a) + v)]), rh, v)
    h = function('h')(rh)
    rr = sqrt(rh ** 2 + a ** 2)
    rev = vector(SR, [rr * cos(v + h), rr * sin(v + h),
                      a * sqrt(2) * ln(rr + sqrt(rr ** 2 - a ** 2))])
    E2, F2, G2 = first_form(rev, rh, v)
    hp = a ** 2 / (rh * (rh ** 2 + a ** 2))
    dsub = {h.diff(rh): hp}
    check(zero_pos(E2.subs(dsub) - E) and zero_pos(F2.subs(dsub) - F)
          and zero_pos(G2 - G),
          '5.29: r^2 = rho^2 + a^2 with phi = v + h(rho), '
          'h\' = a^2/(rho(rho^2 + a^2)), is a local isometry')

    # 5.30: (u cos v, u sin v, F(u) + a v) and (r cos phi, r sin phi, G(r)).
    Ff = function('Ff')(u)
    E, F, G = first_form(vector(SR, [u * cos(v), u * sin(v), Ff + a * v]),
                         u, v)
    Fp = Ff.diff(u)
    check(zero(E - 1 - Fp ** 2) and zero(F - a * Fp)
          and zero(G - u ** 2 - a ** 2),
          "5.30: (1 + F'^2) du^2 + 2aF' du dv + (u^2 + a^2) dv^2")
    Gp = var('Gp')                 # G'(r) at r = sqrt(u^2 + a^2)
    Hp = var('Hp')                 # H'(u)
    rr = sqrt(u ** 2 + a ** 2)
    drdu = rr.diff(u)
    Er = (1 + Gp ** 2) * drdu ** 2 + rr ** 2 * Hp ** 2
    Fr = rr ** 2 * Hp
    Gr = rr ** 2
    cond = {Gp: sqrt(Fp ** 2 + a ** 2 / u ** 2),
            Hp: a / (u ** 2 + a ** 2) * Fp}
    check(zero(Er.subs(cond) - E) and zero(Fr.subs(cond) - F)
          and zero(Gr - G),
          "5.30: with G'(r)^2 = F'(u)^2 + a^2/u^2, "
          "H'(u) = a F'(u)/(u^2 + a^2) the pulled-back metric "
          "(1 + G'^2) dr^2 + r^2 dphi^2 equals the first")

    # 5.32, 5.33.
    psi = function('psi')(s)
    gam_p = vector(SR, [cos(psi), sin(psi), 0])     # gamma'(s), |gamma'| = 1
    ev = vector(SR, [0, 0, 1])
    check(zero(gam_p.dot_product(gam_p) - 1) and zero(gam_p.dot_product(ev)),
          '5.32: r = gamma(s) + v e has ds^2 + dv^2')
    al, be = function('al')(u), function('be')(u)
    eu = vector(SR, [cos(al) * cos(be), cos(al) * sin(be), sin(al)])
    E, F, G = first_form(v * eu, u, v)
    deu = vdiff(eu, u)
    check(zero(F) and zero(G - 1) and zero(E - v ** 2 * deu.dot_product(deu)),
          '5.33: r = v e(u), |e| = 1: v^2 |e\'|^2 du^2 + dv^2, the polar '
          'form dv^2 + v^2 du^2 when |e\'| = 1')


def main():
    first_forms()
    angles_and_lengths()
    loxodrome()
    areas()
    isometries()
    print('ok section-05: %d checks' % COUNT[0])


if __name__ == '__main__':
    main()
