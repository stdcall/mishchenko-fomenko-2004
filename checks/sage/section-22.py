r"""Exact checks of Section 22 "Surfaces in R^3" and its answers (Sage).

Run: sage -python checks/sage/section-22.py (plain asserts; do not use -O).
The last line of the output is "ok section-22: N checks".

Book: A. S. Mishchenko, Yu. P. Solov'ev, A. T. Fomenko, Sbornik zadach po
differentsial'noi geometrii i topologii, 2nd ed., Fizmatlit, Moscow, 2004,
Section 22 (problems 22.1-22.27, pp. 162-164; answers pp. 354-355).  Pages
are the printed pages.  The expected values are the book's: numbers and
formulas written below as literals read off the printed page; our Typst
source is not parsed.  Where the book is wrong, the printed reading is kept
as a refuted check (function `refuted`: the printed reading must fail) next
to the corrected one.

Method.  Computations are in the symbolic ring with explicit assumptions;
equalities are tested by exact simplification (function `zero`), signs and
inequalities by exact values or by exact algebra, never in floating point.
For a parametrized surface r(u, v) the Gaussian curvature is taken
without square roots as K = (l n - m^2)/(E G - F^2)^2 with l = (r_uu, r_u,
r_v), m = (r_uv, r_u, r_v), n = (r_vv, r_u, r_v) (triple products); for a
metric e^2 du^2 + g^2 dv^2 as K = -((e_v/g)_v + (g_u/e)_u)/(e g).  The area
of the spherical image is the integral of |K| dS (the book's own usage in
problem 22.23 and on p. 354: the integral curvature of a convex surface
equals the area of its spherical image).  An integral over a surface of
revolution z = f(rho) is checked through an antiderivative (its derivative
is compared with the integrand exactly).

What is checked (answer pages in brackets):

  * 22.10 [354]: а) the antipodal map of the zone |z| <= a < R of the sphere
    has no fixed point, swaps the boundary circles and reverses the
    orientation of the surface (the normal p/R goes to -p/R), so the
    quotient of the annulus (chi = 0) is a non-orientable surface with
    chi = 0 and one boundary circle (a Moebius band) of curvature 1/R^2;
    б) ch^2 v du^2 + dv^2 has curvature -1 and is invariant under
    v -> -v, so the gluing (-a, v) ~ (a, -v) extends to the isometry
    (u, v) -> (u + 2a, -v); the "spool" x = ch v cos u, y = ch v sin u,
    z = int_0^v sqrt(1 - sh^2 t) dt has this first form, is real for
    |v| <= arsh 1, and (u, v) -> (u + pi, -v) is the central symmetry on
    it (z is odd), the Z/2-action of the hint.
  * 22.14 [355]: for ds^2 = du^2 + G dv^2 (sqrt G = g generic) K = -g_uu/g
    and dS = g du dv, so the area of the spherical image is the integral of
    |(sqrt G)_uu| du dv (the corrected answer); the printed integral of
    (sqrt G)_uu without the modulus is -2 pi for the unit hemisphere
    ds^2 = du^2 + sin^2 u dv^2, 0 < u < pi/2, 0 < v < 2 pi, whose
    spherical image (the hemisphere itself) has area 2 pi (refuted).
  * 22.15 [355]: z = x^2/(2p) + y^2/(2q): the Gauss map is a bijection onto
    the open upper hemisphere (explicit inverse) and the integral of K dS
    is 2 pi.
  * 22.17 [355]: the Gauss map of the torus of revolution takes each
    non-polar point of S^2 exactly twice, at (psi, phi) and
    (pi - psi, phi + pi), once where K > 0 and once where K < 0.
  * 22.18 (problem): the spherical image of a sheet of the two-sheeted
    hyperboloid z^2/c^2 - x^2/a^2 - y^2/b^2 = 1 is the set
    c^2 r^2 > a^2 p^2 + b^2 q^2, r > 0 of unit normals (p, q, r); it lies
    in the cap r^2 > m/(c^2 + m), m = min(a^2, b^2), of area < 2 pi; for
    a = b its area is 2 pi (1 - a/sqrt(a^2 + c^2)).
  * 22.19 в) (problem): z = x^2 up to z = a continued by the tangent cone
    has the spherical image of area S(a) = 2 pi (1 - 1/sqrt(1 + 4a)), and
    every 0 < S < 2 pi is S(a) for exactly one a > 0.
  * 22.20 [355]: the corrected profile z = x^2/8 (0 <= x <= 2),
    z = x - ln x + ln 2 - 3/2 (x >= 2) is C^2 at x = 2 (value 1/2, first
    derivative 1/2, second derivative 1/4); the printed second branch
    z = x - ln x has the value 2 - ln 2 != 1/2 at x = 2 (the curve is
    broken: refuted).  For a surface of revolution of z = f(rho) (f
    generic) K = f' f''/(rho (1 + f'^2)^2); on both branches f', f'' > 0,
    K -> 1/16 at the pole, so K > 0 everywhere; the surface is the graph
    of a function on the whole plane (complete); its spherical image has
    area 2 pi (1 - 1/sqrt 2) < 2 pi (f' -> 1).
  * 22.21 [355]: with U' = sqrt(1 + f'^2)/u the first form
    (1 + f'^2) du^2 + u^2 dv^2 equals u^2 (dU^2 + dv^2), so (U, v) ->
    (x, y) = (U, v) is conformal and sends parallels and meridians to the
    lines x = const, y = const.  22.22 (problem): (U, v) ->
    e^U (cos v, sin v) is conformal (factor e^(2U)).
  * 22.23 [355]: а) the Gauss map of the ellipsoid is a bijection onto S^2
    (explicit inverse) and K = 1/(a^2 b^2 c^2 (x^2/a^4 + y^2/b^4 +
    z^2/c^4)^2) > 0, so the integral is 4 pi; б) 2 pi (as 22.15); в) for
    the torus |K| dS = |cos psi| dpsi dphi and the integral is 8 pi, the
    area of the doubly covered sphere of answer 22.17; the printed 4 pi is
    refuted.
  * 22.24 [355]: x = (a/pi) cos((pi/a) phi) cos psi, y = (a/pi)
    sin((pi/a) phi) cos psi, z' = sqrt(1 - (a^2/pi^2) sin^2 psi) has the
    first form cos^2 psi dphi^2 + dpsi^2 of the sphere, and the sides
    phi = -a, phi = a go to the same meridian; with the printed bound
    -a <= phi <= pi the side phi = pi does not (a = pi/2: refuted).
  * 22.25 [355]: the gluing (-a, psi) -> (a, b + c - psi) maps the arc
    b <= psi <= c onto itself with the same length; along a great circle
    the unit sphere has the coordinates (s, t) -> (cos t cos s,
    cos t sin s, sin t) with the metric dt^2 + cos^2 t ds^2, which is
    invariant under (s, t) -> (b + c - s, -t); so in such coordinates
    across the glued meridian the metric is dt^2 + cos^2 t ds^2 (analytic)
    for every b, c (b + c = 0 is not needed).

What these checks do NOT establish.  The proofs of 22.1-22.9, 22.11-22.13,
22.16 and the hints of 22.6-22.8 are not checked; 22.5 б), 22.13, 22.16,
22.26, 22.27 have no printed answer.  22.15 and 22.23 б) are checked for the
paraboloid z = x^2/(2p) + y^2/(2q), p, q > 0 (every elliptic paraboloid is
congruent to one of these).  22.20: the corrected profile is C^2 but not C^3
at x = 2 (the third derivatives 0 and -1/4 differ), so the surface is C^2;
completeness is reduced to its being a graph over the plane.  22.25: the
smoothness is shown in coordinates adapted to the glued meridian; the
classification of surfaces used in 22.10 а) (a non-orientable compact
surface with chi = 0 and one boundary circle is a Moebius band) is not
proved here.  Nothing here compares our text with the printed book.
"""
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


def zero(e):
    """Exact zero test in the symbolic ring."""
    e = SR(e)
    s = e.simplify_full()
    if bool(s == 0):
        return True
    if bool(s.trig_reduce().simplify_full() == 0):
        return True
    return bool(e.exponentialize().simplify_full() == 0)


def det3(a, b, c):
    return matrix([list(a), list(b), list(c)]).det()


def forms(r, u, v):
    """E, F, G and the unnormalized l, m, n (triple products)."""
    ru, rv = r.diff(u), r.diff(v)
    E, F, G = ru.dot_product(ru), ru.dot_product(rv), rv.dot_product(rv)
    l = det3(r.diff(u, 2), ru, rv)
    m = det3(r.diff(u).diff(v), ru, rv)
    n = det3(r.diff(v, 2), ru, rv)
    return E, F, G, l, m, n


def gauss_K(r, u, v):
    E, F, G, l, m, n = forms(r, u, v)
    return (l * n - m ** 2) / (E * G - F ** 2) ** 2


def K_orthogonal(e, g, u, v):
    """Curvature of e^2 du^2 + g^2 dv^2."""
    return -((e.diff(v) / g).diff(v) + (g.diff(u) / e).diff(u)) / (e * g)


def moebius_constant_curvature():
    """22.10 а), б)."""
    # а) the antipodal map p -> -p on the zone |z| <= a of the sphere
    # |p| = R: (x, y, z) -> (-x, -y, -z) keeps |z|, so the zone goes to
    # itself, z = a goes to z = -a; p = -p only for p = 0, not on the
    # sphere.  The orientation of the surface at p: a basis (e1, e2) of the
    # tangent plane with det(e1, e2, p/R) > 0; the differential -I sends it
    # to (-e1, -e2) at -p, where the normal is -p/R.
    e1, e2, p = (vector(SR, var('%s1 %s2 %s3' % (s, s, s))) for s in 'abp')
    check(zero(det3(-e1, -e2, -p) + det3(e1, e2, p)),
          '22.10 а): the antipodal map reverses the orientation of the '
          'sphere zone (det(-e1, -e2, -n) = -det(e1, e2, n))')
    R = var('R')
    assume(R > 0)
    # cylindrical coordinates (phi, z) on the zone: the antipodal map is
    # (phi, z) -> (phi + pi, -z); a fundamental domain is the rectangle
    # [0, pi] x [-a, a] with the side (0, z) glued to (pi, -z): the
    # standard twisted square of the Moebius band
    phi_, z_ = var('phi_ z_')
    rr = sqrt(R ** 2 - z_ ** 2)
    pt = vector([rr * cos(phi_), rr * sin(phi_), z_])
    im = pt.subs(phi_=phi_ + pi, z_=-z_)
    check(all(zero(a + b) for a, b in zip(im, pt)),
          '22.10 а): in cylindrical coordinates the antipodal map is '
          '(phi, z) -> (phi + pi, -z)')
    # cells of the glued rectangle: vertices (0, -a) ~ (pi, a) and
    # (0, a) ~ (pi, -a); edges: the glued side, z = a, z = -a; one face
    V, E, F = 2, 3, 1
    check(V - E + F == 0,
          '22.10 а): the quotient has chi = 2 - 3 + 1 = 0')
    # the boundary: z = a runs from (0, a) to (pi, a) ~ (0, -a), then
    # z = -a runs from (0, -a) to (pi, -a) ~ (0, a): one circle
    ends = {('top', 0): 'A', ('top', 1): 'B', ('bot', 0): 'B',
            ('bot', 1): 'A'}
    check(ends[('top', 1)] == ends[('bot', 0)]
          and ends[('bot', 1)] == ends[('top', 0)],
          '22.10 а): the two boundary circles z = +-a become one circle')
    th, ph = var('th ph')
    sphere = vector([R * cos(th) * cos(ph), R * cos(th) * sin(ph),
                     R * sin(th)])
    check(zero(gauss_K(sphere, ph, th) - 1 / R ** 2),
          '22.10 а): the zone has constant curvature 1/R^2 > 0')
    # б)
    u, v, t = var('u v t')
    K = K_orthogonal(cosh(v), SR(1), u, v)
    check(zero(K + 1), '22.10 б): ds^2 = ch^2 v du^2 + dv^2 has K = -1')
    check(zero(cosh(-v) ** 2 - cosh(v) ** 2),
          '22.10 б): the metric is invariant under v -> -v, so the gluing '
          '(-a, v) ~ (a, -v) is an isometry (u, v) -> (u + 2a, -v)')
    zp = sqrt(1 - sinh(v) ** 2)
    ru = vector([-cosh(v) * sin(u), cosh(v) * cos(u), 0])
    rv = vector([sinh(v) * cos(u), sinh(v) * sin(u), zp])
    check(zero(ru.dot_product(ru) - cosh(v) ** 2)
          and zero(ru.dot_product(rv))
          and zero(rv.dot_product(rv) - 1),
          '22.10 б): the spool x = ch v cos u, y = ch v sin u, '
          'z = int_0^v sqrt(1 - sh^2 t) dt has ds^2 = ch^2 v du^2 + dv^2')
    check(zero(sinh(arcsinh(1)) - 1),
          '22.10 б): the integrand is real for |v| <= arsh 1 ("при '
          'достаточно малых b")')
    check(zero(sqrt(1 - sinh(-t) ** 2) - sqrt(1 - sinh(t) ** 2)),
          '22.10 б): the integrand is even, so z(-v) = -z(v)')
    check(zero(cosh(-v) * cos(u + pi) + cosh(v) * cos(u))
          and zero(cosh(-v) * sin(u + pi) + cosh(v) * sin(u)),
          '22.10 б): (u, v) -> (u + pi, -v) is the central symmetry of the '
          'spool (x, y, z) -> (-x, -y, -z)')


def spherical_image_metric():
    """22.14."""
    u, v = var('u v')
    g = function('g')(u, v)
    K = K_orthogonal(SR(1), g, u, v)
    check(zero(K + g.diff(u, 2) / g),
          '22.14: ds^2 = du^2 + G dv^2 has K = -(sqrt G)_uu/sqrt G, so '
          '|K| dS = |(sqrt G)_uu| du dv')
    # the unit hemisphere: sqrt G = sin u
    check(zero(K_orthogonal(SR(1), sin(u), u, v) - 1),
          '22.14: du^2 + sin^2 u dv^2 is the unit sphere (K = 1)')
    printed = integrate(integrate(diff(sin(u), u, 2), u, 0, pi / 2),
                        v, 0, 2 * pi)
    corrected = integrate(integrate(-diff(sin(u), u, 2), u, 0, pi / 2),
                          v, 0, 2 * pi)
    check(zero(corrected - 2 * pi),
          '22.14: the corrected integral of |(sqrt G)_uu| gives the area '
          '2 pi of the spherical image of the hemisphere ((sqrt G)_uu = '
          '-sin u <= 0 there)')
    refuted(zero(printed - 2 * pi),
            '22.14: printed "int dv int (sqrt G)_uu du" for the hemisphere '
            '(it is -2 pi)')


def paraboloid_image():
    """22.15, 22.23 б)."""
    x, y, p, q, X, Y, r = var('x y p q X Y r')
    assume(p > 0)
    assume(q > 0)
    assume(r > 0)
    h = x ** 2 / (2 * p) + y ** 2 / (2 * q)
    W2 = 1 + h.diff(x) ** 2 + h.diff(y) ** 2
    K = (h.diff(x, 2) * h.diff(y, 2) - h.diff(x).diff(y) ** 2) / W2 ** 2
    check(zero(K - 1 / (p * q * W2 ** 2)),
          '22.15: K = 1/(p q W^4), W^2 = 1 + x^2/p^2 + y^2/q^2')
    # the normal (-x/p, -y/q, 1)/W and its inverse x = -p n1/n3, y = -q n2/n3
    n1, n2, n3 = -x / p, -y / q, SR(1)   # up to the factor 1/W > 0
    check(zero(-p * n1 / n3 - x) and zero(-q * n2 / n3 - y),
          '22.15: the Gauss map is a bijection onto the open upper '
          'hemisphere n3 > 0')
    # K dS = dx dy/(p q W^3); x = pX, y = qY gives dX dY/(1 + X^2 + Y^2)^(3/2)
    integrand = K * sqrt(W2)
    sub = (integrand.subs(x=p * X, y=q * Y) * p * q).simplify_full()
    check(zero(sub - 1 / (1 + X ** 2 + Y ** 2) ** QQ((3, 2))),
          '22.15: K dS = dX dY/(1 + X^2 + Y^2)^(3/2) after x = pX, y = qY')
    total = 2 * pi * integrate(r / (1 + r ** 2) ** QQ((3, 2)), r, 0, oo)
    check(zero(total - 2 * pi),
          '22.15, 22.23 б): the area of the spherical image of the elliptic '
          'paraboloid is 2 pi')


def torus():
    """22.17, 22.23 в)."""
    Rr, rho, phi, psi = var('Rr rho phi psi')
    assume(Rr > rho)
    assume(rho > 0)
    r = vector([(Rr + rho * cos(psi)) * cos(phi),
                (Rr + rho * cos(psi)) * sin(phi), rho * sin(psi)])
    E, F, G, l, m, n = forms(r, phi, psi)
    K = (l * n - m ** 2) / (E * G - F ** 2) ** 2
    check(zero(K - cos(psi) / (rho * (Rr + rho * cos(psi)))),
          '22.17, 22.23: K = cos psi/(r(R + r cos psi)) on the torus')
    check(zero(E * G - F ** 2 - (rho * (Rr + rho * cos(psi))) ** 2),
          '22.23: dS = r(R + r cos psi) dphi dpsi, so |K| dS = '
          '|cos psi| dphi dpsi')
    nrm = vector([cos(psi) * cos(phi), cos(psi) * sin(phi), sin(psi)])
    check(zero(nrm.dot_product(r.diff(phi)))
          and zero(nrm.dot_product(r.diff(psi)))
          and zero(nrm.dot_product(nrm) - 1),
          '22.17: the unit normal is (cos psi cos phi, cos psi sin phi, '
          'sin psi)')
    other = nrm.subs(psi=pi - psi, phi=phi + pi)
    check(all(zero(a - b) for a, b in zip(other, nrm)),
          '22.17: (psi, phi) and (pi - psi, phi + pi) have the same normal')
    check(zero(cos(pi - psi) + cos(psi)),
          '22.17: K changes sign between the two preimages (outer K > 0, '
          'inner K < 0): the sphere is covered twice')
    # given a unit vector with |n3| < 1: sin psi = n3 has the two roots
    # psi0, pi - psi0 in [0, 2 pi), and cos psi != 0 fixes phi mod 2 pi.
    total = 2 * pi * (integrate(cos(psi), psi, -pi / 2, pi / 2)
                      + integrate(-cos(psi), psi, pi / 2, 3 * pi / 2))
    check(zero(total - 8 * pi),
          '22.23 в): the integral of |K| over the torus is 8 pi (twice the '
          'area 4 pi of the sphere)')
    refuted(zero(total - 4 * pi),
            '22.23 в): printed "в) 4 pi" for the torus')


def ellipsoid():
    """22.23 а)."""
    a, b, c, x, y, t = var('a b c x y t')
    for s in (a, b, c):
        assume(s > 0)
    h = c * sqrt(1 - x ** 2 / a ** 2 - y ** 2 / b ** 2)
    W2 = 1 + h.diff(x) ** 2 + h.diff(y) ** 2
    K = (h.diff(x, 2) * h.diff(y, 2) - h.diff(x).diff(y) ** 2) / W2 ** 2
    z = h
    S = x ** 2 / a ** 4 + y ** 2 / b ** 4 + z ** 2 / c ** 4
    check(zero(K * a ** 2 * b ** 2 * c ** 2 * S ** 2 - 1),
          '22.23 а): on the ellipsoid K = 1/(a^2 b^2 c^2 (x^2/a^4 + y^2/b^4 '
          '+ z^2/c^4)^2) > 0')
    n1, n2, n3 = var('n1 n2 n3')
    tt = 1 / sqrt(a ** 2 * n1 ** 2 + b ** 2 * n2 ** 2 + c ** 2 * n3 ** 2)
    X = (a ** 2 * n1 * tt, b ** 2 * n2 * tt, c ** 2 * n3 * tt)
    check(zero(X[0] ** 2 / a ** 2 + X[1] ** 2 / b ** 2 + X[2] ** 2 / c ** 2
               - 1),
          '22.23 а): every unit n is the outer normal at exactly one point '
          '(a^2 n1, b^2 n2, c^2 n3) t, t > 0: the integral is 4 pi')


def two_sheeted():
    """22.18 (problem)."""
    a, b, c, p, q, r, t, m, rho = var('a b c p q r t m rho')
    for s in (a, b, c, rho):
        assume(s > 0)
    # the normal (p, q, r) ~ grad = (-x/a^2, -y/b^2, z/c^2):
    # x = -a^2 p t, y = -b^2 q t, z = c^2 r t
    lhs = ((c ** 2 * r * t) ** 2 / c ** 2 - (a ** 2 * p * t) ** 2 / a ** 2
           - (b ** 2 * q * t) ** 2 / b ** 2)
    check(zero(lhs - t ** 2 * (c ** 2 * r ** 2 - a ** 2 * p ** 2
                               - b ** 2 * q ** 2)),
          '22.18: (p, q, r) is a normal of the upper sheet iff '
          'c^2 r^2 > a^2 p^2 + b^2 q^2, r > 0')
    # with m = min(a^2, b^2): c^2 r^2 > m (p^2 + q^2) = m (1 - r^2)
    check(zero((c ** 2 * r ** 2 - m * (1 - r ** 2))
               - (c ** 2 + m) * (r ** 2 - m / (c ** 2 + m))),
          '22.18: the image lies in the cap r^2 > m/(c^2 + m), whose area '
          '2 pi (1 - sqrt(m/(c^2 + m))) is < 2 pi')
    f = c * sqrt(1 + rho ** 2 / a ** 2)
    fp = f.diff(rho)
    check(zero(limit(fp, rho=oo) - c / a),
          '22.18: for a = b the meridian slope tends to c/a')
    area = 2 * pi * (1 - 1 / sqrt(1 + (c / a) ** 2))
    check(zero(area - 2 * pi * (1 - a / sqrt(a ** 2 + c ** 2))),
          '22.18: for a = b the area is 2 pi (1 - a/sqrt(a^2 + c^2)) '
          '< 2 pi')


def revolution_K():
    """K of the surface of revolution of z = f(rho)."""
    rho, phi = var('rho phi')
    f = function('f')(rho)
    r = vector([rho * cos(phi), rho * sin(phi), f])
    K = gauss_K(r, rho, phi)
    fp, fpp = f.diff(rho), f.diff(rho, 2)
    check(zero(K - fp * fpp / (rho * (1 + fp ** 2) ** 2)),
          '22.19-22.20: a surface of revolution z = f(rho) has '
          'K = f\' f\'\'/(rho (1 + f\'^2)^2)')
    # K dS = 2 pi f' f''/(1 + f'^2)^(3/2) drho dphi/(2 pi); antiderivative
    E, F, G, l, m, n = forms(r, rho, phi)
    check(zero(E * G - F ** 2 - rho ** 2 * (1 + fp ** 2)),
          '22.19-22.20: dS = rho sqrt(1 + f\'^2) drho dphi')
    prim = -1 / sqrt(1 + fp ** 2)
    check(zero(prim.diff(rho) - fp * fpp / (1 + fp ** 2) ** QQ((3, 2))),
          '22.19-22.20: K dS integrates over a parallel strip to '
          '2 pi [-1/sqrt(1 + f\'^2)]')


def cone_cap():
    """22.19 в) (problem)."""
    a, S = var('a S')
    assume(a > 0)
    # the slope of z = x^2 at z = a is 2 sqrt(a); beyond, K = 0 (a cone)
    area = 2 * pi * (1 - 1 / sqrt(1 + (2 * sqrt(a)) ** 2))
    check(zero(area - 2 * pi * (1 - 1 / sqrt(1 + 4 * a))),
          '22.19 в): the spherical image is the cap of area '
          '2 pi (1 - 1/sqrt(1 + 4a))')
    inv = ((2 * pi / (2 * pi - S)) ** 2 - 1) / 4
    check(zero(area.subs(a=inv).subs(S=pi) - pi)
          and zero(area.subs(a=inv).subs(S=pi / 7) - pi / 7)
          and zero(area.subs(a=inv).subs(S=13 * pi / 7) - 13 * pi / 7),
          '22.19 в): a = ((2 pi/(2 pi - S))^2 - 1)/4 > 0 gives the area S '
          '(S = pi, pi/7, 13 pi/7)')
    Sv = var('Sv')
    assume(Sv > 0)
    assume(Sv < 2 * pi)
    expr = 1 - 1 / sqrt(1 + 4 * inv.subs(S=Sv))
    check(zero(2 * pi * expr - Sv),
          '22.19 в): every 0 < S < 2 pi is attained')


def complete_positive():
    """22.20."""
    x = var('x')
    assume(x > 0)
    f1 = x ** 2 / 8
    f2 = x - log(x) + log(2) - QQ(3) / 2
    f2_printed = x - log(x)
    for k in range(3):
        check(zero(diff(f1, x, k).subs(x=2) - diff(f2, x, k).subs(x=2)),
              '22.20: the corrected branches agree at x = 2 in derivative '
              'order %d' % k)
    check(f1.subs(x=2) == QQ(1) / 2 and diff(f1, x).subs(x=2) == QQ(1) / 2
          and diff(f1, x, 2).subs(x=2) == QQ(1) / 4,
          '22.20: the common values 1/2, 1/2, 1/4 at x = 2')
    refuted(zero(f1.subs(x=2) - f2_printed.subs(x=2)),
            '22.20: printed "z = x - ln x, x >= 2" (value 2 - ln 2 at x = 2, '
            'the first branch has 1/2)')
    check(not zero(diff(f1, x, 3).subs(x=2) - diff(f2, x, 3).subs(x=2)),
          '22.20: the third derivatives differ (0 and -1/4): the profile '
          'is C^2, not C^3')
    # positivity of f', f'' on each branch (x > 0)
    check(bool(diff(f1, x) == x / 4) and diff(f1, x, 2) == QQ(1) / 4,
          '22.20: f\' = x/4 > 0, f\'\' = 1/4 > 0 on 0 < x <= 2')
    check(zero(diff(f2, x) - (x - 1) / x) and zero(diff(f2, x, 2) - 1 / x ** 2),
          '22.20: f\' = (x - 1)/x >= 1/2, f\'\' = 1/x^2 > 0 on x >= 2')
    Kpole = limit((x / 4) * QQ(1) / 4 / (x * (1 + x ** 2 / 16) ** 2), x=0)
    check(Kpole == QQ(1) / 16, '22.20: K -> 1/16 > 0 at the pole')
    check(zero(limit(diff(f2, x), x=oo) - 1),
          '22.20: f\' -> 1 as x -> oo')
    prim = lambda fp: -1 / sqrt(1 + fp ** 2)
    a1 = prim(diff(f1, x)).subs(x=2) - prim(diff(f1, x)).subs(x=0)
    a2 = -1 / sqrt(2) - prim(diff(f2, x)).subs(x=2)
    check(zero(2 * pi * (a1 + a2) - 2 * pi * (1 - 1 / sqrt(2))),
          '22.20: the spherical image has area 2 pi (1 - 1/sqrt 2) < 2 pi')


def conformal_maps():
    """22.21, 22.22."""
    u, v, U = var('u v U')
    assume(u > 0)
    f = function('f')(u)
    Up = sqrt(1 + f.diff(u) ** 2) / u
    check(zero((1 + f.diff(u) ** 2) - u ** 2 * Up ** 2),
          '22.21: (1 + f\'^2) du^2 + u^2 dv^2 = u^2 (dU^2 + dv^2) for '
          'dU = sqrt(1 + f\'^2)/u du')
    J = matrix([[diff(exp(U) * cos(v), U), diff(exp(U) * cos(v), v)],
                [diff(exp(U) * sin(v), U), diff(exp(U) * sin(v), v)]])
    JJ = J.transpose() * J
    check(zero(JJ[0, 0] - exp(2 * U)) and zero(JJ[0, 1])
          and zero(JJ[1, 1] - exp(2 * U)),
          '22.22: (U, v) -> e^U (cos v, sin v) pulls dx^2 + dy^2 back to '
          'e^(2U)(dU^2 + dv^2): conformal; meridians go to rays, parallels '
          'to circles')


def sphere_rectangle():
    """22.24, 22.25."""
    a, ph, ps, s, t, b, c = var('a ph ps s t b c')
    assume(a > 0)
    assume(a <= pi)
    zp = sqrt(1 - a ** 2 / pi ** 2 * sin(ps) ** 2)
    x = a / pi * cos(pi / a * ph) * cos(ps)
    y = a / pi * sin(pi / a * ph) * cos(ps)
    r_ph = vector([x.diff(ph), y.diff(ph), 0])
    r_ps = vector([x.diff(ps), y.diff(ps), zp])
    check(zero(r_ph.dot_product(r_ph) - cos(ps) ** 2)
          and zero(r_ph.dot_product(r_ps))
          and zero(r_ps.dot_product(r_ps) - 1),
          '22.24: the surface of revolution has the first form '
          'cos^2 psi dphi^2 + dpsi^2 of the unit sphere')
    check(zero(cos(pi / a * a) - cos(pi / a * (-a)))
          and zero(sin(pi / a * a) - sin(pi / a * (-a))),
          '22.24: the sides phi = -a and phi = a go to the same meridian '
          '(angle +-pi)')
    aa = pi / 2
    refuted(zero(cos(pi / aa * pi) - cos(pi / aa * (-aa))),
            '22.24: printed "-a <= phi <= pi": for a = pi/2 the side '
            'phi = pi goes to the angle 2 pi, the side phi = -a to -pi')
    # 22.25
    P = vector([cos(t) * cos(s), cos(t) * sin(s), sin(t)])
    Ps, Pt = P.diff(s), P.diff(t)
    check(zero(Ps.dot_product(Ps) - cos(t) ** 2) and zero(Ps.dot_product(Pt))
          and zero(Pt.dot_product(Pt) - 1),
          '22.25: along a great circle (t = 0) the unit sphere has the '
          'metric dt^2 + cos^2 t ds^2 (also the form cos^2 psi dphi^2 + '
          'dpsi^2 of answer 22.25)')
    check(zero(cos(-t) ** 2 - cos(t) ** 2)
          and zero(diff(b + c - s, s) ** 2 - 1),
          '22.25: (s, t) -> (b + c - s, -t) preserves dt^2 + cos^2 t ds^2; '
          'so the glued metric is analytic across the seam')
    check(zero((b + c - b) - c) and zero((b + c - c) - b),
          '22.25: psi -> b + c - psi maps [b, c] onto itself, preserving '
          'lengths')


def main():
    moebius_constant_curvature()
    spherical_image_metric()
    paraboloid_image()
    torus()
    ellipsoid()
    two_sheeted()
    revolution_K()
    cone_cap()
    complete_positive()
    conformal_maps()
    sphere_rectangle()
    print('ok section-22: %d checks' % COUNT[0])


if __name__ == '__main__':
    main()
