r"""Exact checks of Section 6 "Second quadratic form, Gaussian and mean
curvatures" (Sage).

Run: sage -python checks/sage/section-06.py (plain asserts; do not use -O).
The last line of the output is "ok section-06: N checks".

Book: A. S. Mishchenko, Yu. P. Solov'ev, A. T. Fomenko, Sbornik zadach po
differentsial'noi geometrii i topologii, 2nd ed., Fizmatlit, Moscow, 2004,
Section 6 (problems 6.1-6.52, pp. 45-51; answers pp. 269-287).  Pages are
the printed pages.  The expected values are the book's: formulas written
below as literals read off the printed page; our Typst source is not
parsed.  Where the book is wrong, the printed reading is kept as a refuted
check (function `refuted`: the printed reading must fail) next to the
corrected one.  Items a), b), c), ... of a problem are the book's
lettered items in order.

Conventions of the book, used as stated: L = <r_uu, n>, M = <r_uv, n>,
N = <r_vv, n> with n = [r_u, r_v]/|[r_u, r_v]|; K = (LN - M^2)/(EG - F^2);
the mean curvature is the SUM of the principal curvatures (p. 45),
H = (EN + GL - 2FM)/(EG - F^2).  A printed root |[r_u, r_v]| is a positive
symbol where needed, its square checked separately.  The Frenet frame of
6.7 is used through coordinates in v, n, b with v' = k n,
n' = -k v + kappa b, b' = -kappa n.  Implicit differentiation (6.9) uses
formal jets: F_x, ..., F_zz are independent variables of a polynomial ring
over QQ.  Identities between the forms (6.17-6.30, 6.45) are identities of
rational functions of generic E, F, G, L, M, N.  No floating point is used.

What is checked:

  * 6.1 (pp. 269-273): for a)-f) (sphere, ellipsoid of revolution, torus,
    catenoid, the surface e), helicoid) every printed r_u, r_v,
    [r_u, r_v], |[r_u, r_v]|, n, r_uu, r_uv, r_vv, L, M, N and the answer;
    in e) both radicands (the printed cos^2 u cos^2 u + cos^2 u sin^2 u +
    sin^2 u and the corrected one with cos^2 v, sin^2 v) equal 1, so the
    slip does not change the value; g) xyz = a^3: the derivatives of f,
    sqrt(1 + f_x^2 + f_y^2), L, M, N and the answer;
  * 6.2, 6.3 (pp. 45-46): the second form of a plane vanishes, that of a
    sphere of radius R is -I/R (n = r/R), in arbitrary parametrizations;
  * 6.4 (pp. 273-275) for arbitrary x(u), rho(u): a) all printed vectors,
    I, L, M, N; b) K in both printed forms, d^2 rho/dx^2 and
    K = -x'^4/(rho (x'^2 + rho'^2)^2) d^2 rho/dx^2; c) the printed chain for
    x', x'', x'^2 + 1 = a^2/u^2, x' x'' = -a^2/u^3, K = -1/a^2 (both
    signs); d) H in both printed forms; e) H for x = u, the derivative of
    rho'' rho - rho'^2 - 1 = 0, rho rho'' - rho'^2 = k^2 (A^2 - B^2) for
    rho = A ch ku + B sh ku, and rho = (1/k) ch(k(u - u_0));
  * 6.5 (p. 46): rotating a parabola about its directrix gives the constant
    ratio -1/2 of the principal curvatures (no answer printed);
  * 6.7 (pp. 275-276): r_s, I, [r_s, r_u] = -ku b, m = -b, r_ss with the
    coefficient k + k_s u of n (the printed 1 + k_s u refuted),
    L = -k u kappa, M = N = 0, K = 0, H = -kappa/(k u);
  * 6.8 a) (p. 276) for an arbitrary f(x, y): every printed quantity, K and
    H; the reading of H without the factor 2 (p. 277) refuted;
  * 6.9 (pp. 277-279): the chain for f_xx, f_xy, f_yy against implicit
    differentiation, 1 + f_x^2 + f_y^2, the expansion of
    f_xx f_yy - f_xy^2 with the corrected terms 2 F_xy F_zz F_x F_y F_z^2,
    F_yz^2 F_x^2, 2 F_xy F_yz F_x F_z (each printed reading refuted), the
    bordered determinant, K; the four printed lines for the numerator of H
    equal the corrected left-hand side with 2 f_x f_y f_xy (the printed one
    without 2 refuted); H through the Hessian for F_z > 0; the sphere of
    radius 3 as an example;
  * 6.10 (p. 279): every printed quantity, the answer, and u = a sh(z/a)
    gives a catenoid (shifted along the axis by a ln a);
  * 6.11 (pp. 279-280): the helicoid lies on y = x tg(z/a), E, ..., N, K,
    H = 0, lambda = +-a/(u^2 + a^2), R_1,2 = +-(x^2 + y^2 + a^2)/a;
  * 6.12, 6.13 (pp. 280-281): every printed quantity, 1/R_1 = 0,
    1/R_2 = 1/(sqrt 2 u); K = -1/(1 + 2u^2)^2, H = 2(1 + u^2)/(1 + 2u^2)^(3/2);
  * 6.14 (p. 281): every printed quantity with the corrected r_v and third
    component of [r_u, r_v] (the printed ones refuted), K, H = 0;
  * 6.17, 6.45 (p. 281; p. 50): III = H II - K I, gamma_ij = b_ik b_jl g^kl,
    g^ij gamma_ij = H^2 - 2K; 6.18, 6.46: III + K I = H II;
  * 6.19 (p. 47): on r = rho(s) + u e(s) with arbitrary rho, e: r_uu = 0,
    so N = 0 and K = -M^2/(EG - F^2) <= 0; the surface z = x^3 y, ruled by
    the lines x = c, has K = -9x^4/(1 + 9x^4 y^2 + x^6)^2, zero on the
    ruling x = 0 and negative elsewhere: the printed "either K = 0
    everywhere or K < 0 everywhere" is refuted;
  * 6.20 (p. 282): M |[r_s, r_u]| = <e', rho', e> does not depend on u and
    |[r_s, r_u]|^2 is quadratic in u with leading coefficient |[e', e]|^2,
    so K -> 0 along a ruling when [e', e] != 0;
  * 6.21 (p. 282): the printed quantities, H = 0;
  * 6.22 (pp. 282-284): the Weingarten formulas (b, c) = -I^-1 (L, M),
    (d, e) = -I^-1 (M, N) on an arbitrary graph z = f(x, y);
    <n_u, n_u>, <n_u, n_v>, <n_v, n_v> in the printed fractions and
    regroupings and the corrected LH - EK, MH - FK, NH - GK (the printed
    division by EG - F^2 refuted on a sphere of radius 2); E*, ..., N* of
    the answer, also computed directly for rho = r + a n of
    z = x^2 + xy + 2y^2 + x^3 at two points;
  * 6.23-6.25 (p. 284): E*G* - F*^2 = (1 - aH + a^2 K)^2 (EG - F^2) (6.23
    has no printed answer: the parallel surface is regular where
    1 - aH + a^2 K != 0), K* = K/(1 - aH + a^2 K),
    H* = (H - 2aK)/(1 - aH + a^2 K); the same in principal curvatures,
    k_i* = k_i/(1 - a k_i);
  * 6.27 (p. 285, a hint): k_1* - k_2* = (k_1 - k_2)/(1 - aH + a^2 K), so
    umbilics correspond also where K = 0, which the hint (through
    6.26 a) leaves out;
  * 6.26 (pp. 284-285): a) with the printed intermediate line; b) the
    corrected a = H/(2K) gives H* = 0 (the printed 2H/K refuted on a
    sphere of radius 2); c) K* = H^2 for a = 1/H; d) the corrected
    numerator H - 2 sqrt K gives -sqrt K (the printed H - sqrt K refuted);
  * 6.28 (pp. 285-286): isothermal coordinates, a = 1/H:
    E*G* - F*^2 = K^2 Lambda^4/H^4, E* + G* = (1 - 2K/H^2) Lambda^2;
  * 6.29, 6.36 (p. 286): E^2 (EG - F^2)^2 (H^2 - 4K) is a sum of squares
    that vanishes iff II is proportional to I; H^2 = 4K at umbilics;
  * 6.30, 6.47 (p. 286): H = tr I^-1 II = II(e_1, e_1) + II(e_2, e_2) for
    every I-orthonormal pair;
  * 6.33 (p. 287): the printed chain, the cases theta = 0 and pi, and the
    identity on a pair of graphs through a common curve (our example);
  * 6.39 (p. 49): for an arbitrary r(u, v) <Delta r, r_u> =
    (E - G)_u/2 + F_v and <Delta r, r_v> = F_u + (G - E)_v/2, so in
    isothermal coordinates Delta r = (L + N) n = H Lambda^2 n (corrected);
    on the unit sphere (cos v/ch u, sin v/ch u, th u): n = -r, H = 2,
    Delta r = H Lambda^2 n and the printed -H Lambda^2 n refuted; reversing
    n changes the sign of H;
  * 6.42 (p. 287): the corrected profile with 1 + C + 2r has
    1 + z'^2 = -1/(C + 2r) (the printed 1 + 2C + 2r refuted at C = -1/2,
    r = 1/10); for ds^2 = -dr^2/(C + 2r) + r^2 dphi^2, K = 1/r and
    |grad K|^2 = -C K^4 - 2K^3, so different C give non-isometric surfaces;
  * 6.48 (p. 50): sum_j cos^2(phi + j pi/m) = m/2 for m = 2, ..., 12
    (exact, in cyclotomic fields), hence k_1 + ... + k_m = mH/2; the claim
    fails for m = 1;
  * 6.52 (pp. 50-51): (1/pi) int_0^(2 pi) k(phi) d phi = H by Euler's
    formula;
  * 6.31, 6.32 (p. 49; no answers printed): our values 2/(21 sqrt 17) and
    11; the printed equation z = 2z^2 + 9y^2 of 6.32 would give 9.

Not checked: 6.6, 6.8 b), 6.15, 6.16 (no answers printed),
6.34, 6.35, 6.37, 6.38, 6.40, 6.43, 6.44, 6.50, 6.51 (qualitative or
"find" problems without a printed result; 6.40 is the case H = 0 of 6.39),
6.41 and 6.49 (hints only),
6.28 beyond the two formulas (the classification of surfaces of constant
positive curvature is quoted, not proved), the remaining part of 6.4 c)
(the local isometry with the Lobachevsky plane).

What these checks do NOT establish.  An identity with arbitrary functions
or generic coefficients holds wherever the written expressions are defined
(denominators such as EG - F^2 and 1 - aH + a^2 K nonzero); the
cyclotomic check of 6.48 covers m <= 12 only; numerical parameters are
single refuting cases.  Nothing here compares our text with the printed
book.
"""
from sage.all import (
    QQ, SR, CyclotomicField, PolynomialRing, arctan, assume, cos, cosh,
    function, integrate, ln, matrix, pi, sin, sinh, sqrt, tan, var, vector,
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


def zero_half(e):
    """Exact zero test after the substitution u = 2w and the expansion of
    the trigonometric functions of 2w (for ln tg(u/2))."""
    return zero(SR(e).subs(u=2 * w).trig_expand())


def vzero(vec):
    return all(zero(c) for c in vec)


def vdiff(w, x):
    return vector(SR, [SR(c).diff(x) for c in w])


def cross(p, q):
    return vector([p[1] * q[2] - p[2] * q[1], p[2] * q[0] - p[0] * q[2],
                   p[0] * q[1] - p[1] * q[0]])


def frame_data(r, x, y, norm):
    """r_x, r_y, [r_x, r_y], n = [r_x, r_y]/norm and E, F, G, L, M, N, where
    norm is the printed |[r_x, r_y]| (its square is checked separately)."""
    rx, ry = vdiff(r, x), vdiff(r, y)
    c = cross(rx, ry)
    n = c / norm
    rxx, rxy, ryy = vdiff(rx, x), vdiff(rx, y), vdiff(ry, y)
    return dict(ru=rx, rv=ry, c=c, n=n, ruu=rxx, ruv=rxy, rvv=ryy,
                E=rx.dot_product(rx), F=rx.dot_product(ry),
                G=ry.dot_product(ry), L=rxx.dot_product(n),
                M=rxy.dot_product(n), N=ryy.dot_product(n))


def derivs(d, ru, rv, ruu, ruv, rvv, test=None):
    """The printed r_u, r_v, r_uu, r_uv, r_vv (lists of components)."""
    test = test or zero
    return all(test(p - q) for key, val in
               (('ru', ru), ('rv', rv), ('ruu', ruu), ('ruv', ruv),
                ('rvv', rvv))
               for p, q in zip(d[key], val))


def KH(d):
    E, F, G, L, M, N = (d[k] for k in 'EFGLMN')
    den = E * G - F ** 2
    return (L * N - M ** 2) / den, (E * N + G * L - 2 * F * M) / den


u, v, s, w, x, y, z = var('u v s w x y z', domain='real')
a, b, c, R, k = var('a b c R k', domain='positive')


# ---------------------------------------------------------------------------
# 6.1-6.3: second forms.

def second_forms():
    # a) sphere; -pi/2 < u < pi/2, so cos u > 0.
    assume(cos(u) > 0)
    r = vector(SR, [R * cos(u) * cos(v), R * cos(u) * sin(v), R * sin(u)])
    d = frame_data(r, u, v, R ** 2 * cos(u))
    check(vzero(d['ru'] - vector(SR, [-R * sin(u) * cos(v), -R * sin(u)
                                      * sin(v), R * cos(u)]))
          and vzero(d['rv'] - vector(SR, [-R * cos(u) * sin(v),
                                          R * cos(u) * cos(v), 0])),
          '6.1 a): r_u, r_v')
    check(vzero(d['c'] - vector(SR, [-R ** 2 * cos(u) ** 2 * cos(v),
                                     -R ** 2 * cos(u) ** 2 * sin(v),
                                     -R ** 2 * cos(u) * sin(u)]))
          and zero(d['c'].dot_product(d['c']) - R ** 4 * cos(u) ** 2),
          '6.1 a): [r_u, r_v] and |[r_u, r_v]| = R^2 cos u')
    check(vzero(d['n'] + vector(SR, [cos(u) * cos(v), cos(u) * sin(v),
                                     sin(u)])),
          '6.1 a): n = (-cos u cos v, -cos u sin v, -sin u)')
    check(vzero(d['ruu'] + R * vector(SR, [cos(u) * cos(v), cos(u) * sin(v),
                                           sin(u)]))
          and vzero(d['ruv'] - vector(SR, [R * sin(u) * sin(v),
                                           -R * sin(u) * cos(v), 0]))
          and vzero(d['rvv'] + vector(SR, [R * cos(u) * cos(v),
                                           R * cos(u) * sin(v), 0])),
          '6.1 a): r_uu, r_uv, r_vv')
    check(zero(d['L'] - R) and zero(d['M']) and zero(d['N']
                                                    - R * cos(u) ** 2),
          '6.1 a): II = R du^2 + R cos^2 u dv^2')

    # b) ellipsoid of revolution; the root symbol Sb = sqrt(c^2 cos^2 u +
    # a^2 sin^2 u).
    Sb = var('Sb', domain='positive')
    Sb2 = c ** 2 * cos(u) ** 2 + a ** 2 * sin(u) ** 2
    r = vector(SR, [a * cos(u) * cos(v), a * cos(u) * sin(v), c * sin(u)])
    d = frame_data(r, u, v, a * cos(u) * Sb)
    check(vzero(d['c'] - vector(SR, [-a * c * cos(u) ** 2 * cos(v),
                                     -a * c * cos(u) ** 2 * sin(v),
                                     -a ** 2 * cos(u) * sin(u)]))
          and zero(d['c'].dot_product(d['c']) - a ** 2 * cos(u) ** 2 * Sb2),
          '6.1 b): [r_u, r_v] and |[r_u, r_v]| = a cos u sqrt(c^2 cos^2 u + '
          'a^2 sin^2 u)')
    check(vzero(d['n'] + vector(SR, [c * cos(u) * cos(v), c * cos(u) * sin(v),
                                     a * sin(u)]) / Sb),
          '6.1 b): n')
    check(derivs(d, [-a * sin(u) * cos(v), -a * sin(u) * sin(v), c * cos(u)],
                 [-a * cos(u) * sin(v), a * cos(u) * cos(v), 0],
                 [-a * cos(u) * cos(v), -a * cos(u) * sin(v), -c * sin(u)],
                 [a * sin(u) * sin(v), -a * sin(u) * cos(v), 0],
                 [-a * cos(u) * cos(v), -a * cos(u) * sin(v), 0]),
          '6.1 b): r_u, r_v, r_uu, r_uv, r_vv')
    check(zero((d['L'] - a * c / Sb).subs(Sb=sqrt(Sb2))) and zero(d['M'])
          and zero((d['N'] - a * c * cos(u) ** 2 / Sb).subs(Sb=sqrt(Sb2))),
          '6.1 b): L = ac/sqrt(...), M = 0, N = ac cos^2 u/sqrt(...)')

    # c) torus, a > b.
    assume(a > b)
    r = vector(SR, [(a + b * cos(u)) * cos(v), (a + b * cos(u)) * sin(v),
                    b * sin(u)])
    d = frame_data(r, u, v, b * (a + b * cos(u)))
    m = vector(SR, [-cos(u) * cos(v), -cos(u) * sin(v), -sin(u)])
    check(vzero(d['c'] - b * (a + b * cos(u)) * m)
          and zero(d['c'].dot_product(d['c']) - (b * (a + b * cos(u))) ** 2)
          and vzero(d['n'] - m),
          '6.1 c): [r_u, r_v] = b(a + b cos u)(-cos u cos v, -cos u sin v, '
          '-sin u), n')
    ab = a + b * cos(u)
    check(derivs(d, [-b * sin(u) * cos(v), -b * sin(u) * sin(v), b * cos(u)],
                 [-ab * sin(v), ab * cos(v), 0],
                 [-b * cos(u) * cos(v), -b * cos(u) * sin(v), -b * sin(u)],
                 [b * sin(u) * sin(v), -b * sin(u) * cos(v), 0],
                 [-ab * cos(v), -ab * sin(v), 0]),
          '6.1 c): r_u, r_v, r_uu, r_uv, r_vv')
    check(zero(d['L'] - b) and zero(d['M'])
          and zero(d['N'] - (a + b * cos(u)) * cos(u)),
          '6.1 c): II = b du^2 + (a + b cos u) cos u dv^2')

    # d) catenoid (a ch(u/a) cos v, a ch(u/a) sin v, u).
    ch, sh = cosh(u / a), sinh(u / a)
    r = vector(SR, [a * ch * cos(v), a * ch * sin(v), u])
    d = frame_data(r, u, v, a * ch ** 2)
    check(vzero(d['c'] - vector(SR, [-a * ch * cos(v), -a * ch * sin(v),
                                     a * ch * sh]))
          and zero(d['c'].dot_product(d['c']) - a ** 2 * ch ** 2
                   * (cos(v) ** 2 + sin(v) ** 2 + sh ** 2))
          and zero(a ** 2 * ch ** 2 * (1 + sh ** 2) - a ** 2 * ch ** 4),
          '6.1 d): [r_u, r_v] and |[r_u, r_v]| = a ch(u/a) sqrt(cos^2 v + '
          'sin^2 v + sh^2(u/a)) = a ch^2(u/a)')
    check(vzero(d['n'] - vector(SR, [-cos(v), -sin(v), sh]) / ch),
          '6.1 d): n = (1/ch(u/a))(-cos v, -sin v, sh(u/a))')
    check(derivs(d, [sh * cos(v), sh * sin(v), 1],
                 [-a * ch * sin(v), a * ch * cos(v), 0],
                 [ch * cos(v) / a, ch * sin(v) / a, 0],
                 [-sh * sin(v), sh * cos(v), 0],
                 [-a * ch * cos(v), -a * ch * sin(v), 0]),
          '6.1 d): r_u, r_v, r_uu, r_uv, r_vv')
    check(zero(d['L'] + 1 / a) and zero(d['M']) and zero(d['N'] - a),
          '6.1 d): II = -(1/a) du^2 + a dv^2')

    # e) the pseudosphere, 0 < u < pi/2.  d/du ln tg(u/2) = 1/sin u is
    # simplified after u = 2w (function `zero_half`).
    r = vector(SR, [a * sin(u) * cos(v), a * sin(u) * sin(v),
                    a * (ln(tan(u / 2)) + cos(u))])
    d = frame_data(r, u, v, a ** 2 * cos(u))
    check(derivs(d, [a * cos(u) * cos(v), a * cos(u) * sin(v),
                     -a * sin(u) + a / sin(u)],
                 [-a * sin(u) * sin(v), a * sin(u) * cos(v), 0],
                 [-a * sin(u) * cos(v), -a * sin(u) * sin(v),
                  -a * cos(u) - a * cos(u) / sin(u) ** 2],
                 [-a * cos(u) * sin(v), a * cos(u) * cos(v), 0],
                 [-a * sin(u) * cos(v), -a * sin(u) * sin(v), 0],
                 test=zero_half),
          '6.1 e): r_u (third component -a sin u + a/sin u), r_v, r_uu, '
          'r_uv, r_vv')
    cpr = [a ** 2 * sin(u) ** 2 * cos(v) - a ** 2 * cos(v),
           a ** 2 * sin(u) ** 2 * sin(v) - a ** 2 * sin(v),
           a ** 2 * cos(u) * sin(u)]
    cfin = [-a ** 2 * cos(u) ** 2 * cos(v), -a ** 2 * cos(u) ** 2 * sin(v),
            a ** 2 * cos(u) * sin(u)]
    check(all(zero_half(p - q) and zero(q - t)
              for p, q, t in zip(d['c'], cpr, cfin)),
          '6.1 e): [r_u, r_v] in both printed forms')
    corr = (cos(u) ** 2 * cos(v) ** 2 + cos(u) ** 2 * sin(v) ** 2
            + sin(u) ** 2)
    printed = (cos(u) ** 2 * cos(u) ** 2 + cos(u) ** 2 * sin(u) ** 2
               + sin(u) ** 2)
    check(zero_half(d['c'].dot_product(d['c']) - a ** 4 * cos(u) ** 2 * corr)
          and zero(corr - 1),
          '6.1 e) corrected: |[r_u, r_v]| = a^2 cos u sqrt(cos^2 u cos^2 v + '
          'cos^2 u sin^2 v + sin^2 u) = a^2 cos u')
    check(zero(printed - 1),
          '6.1 e) printed radicand cos^2 u cos^2 u + cos^2 u sin^2 u + '
          'sin^2 u also equals 1: the slip does not change the value')
    check(all(zero_half(cmp) for cmp in d['n'] - vector(
              SR, [-cos(u) * cos(v), -cos(u) * sin(v), sin(u)])),
          '6.1 e): n = (-cos u cos v, -cos u sin v, sin u)')
    check(zero_half(d['L'] + a * cos(u) / sin(u))
          and zero_half(d['M']) and zero_half(d['N'] - a * cos(u) * sin(u)),
          '6.1 e): II = -a ctg u du^2 + a cos u sin u dv^2')

    # f) helicoid.
    r = vector(SR, [u * cos(v), u * sin(v), a * v])
    Q = sqrt(u ** 2 + a ** 2)
    d = frame_data(r, u, v, Q)
    check(vzero(d['c'] - vector(SR, [a * sin(v), -a * cos(v), u]))
          and zero(d['c'].dot_product(d['c']) - Q ** 2),
          '6.1 f): [r_u, r_v] = (a sin v, -a cos v, u), |.| = sqrt(u^2 + a^2)')
    check(derivs(d, [cos(v), sin(v), 0], [-u * sin(v), u * cos(v), a],
                 [0, 0, 0], [-sin(v), cos(v), 0],
                 [-u * cos(v), -u * sin(v), 0])
          and vzero(d['n'] - vector(SR, [a * sin(v), -a * cos(v), u]) / Q),
          '6.1 f): r_u, r_v, r_uu, r_uv, r_vv, n')
    check(zero(d['L']) and zero(d['M'] + a / Q) and zero(d['N']),
          '6.1 f): II = -2a du dv/sqrt(u^2 + a^2)')

    # g) xyz = a^3: f = a^3/(xy); the root symbol S = sqrt(x^4 y^4 +
    # a^6 x^2 + a^6 y^2).
    f = a ** 3 / (x * y)
    fx, fy = f.diff(x), f.diff(y)
    fxx, fxy, fyy = f.diff(x, 2), f.diff(x, y), f.diff(y, 2)
    check(zero(fx + a ** 3 / (x ** 2 * y)) and zero(fy + a ** 3 / (x * y ** 2))
          and zero(fxx - 2 * a ** 3 / (x ** 3 * y))
          and zero(fxy - a ** 3 / (x ** 2 * y ** 2))
          and zero(fyy - 2 * a ** 3 / (x * y ** 3)),
          '6.1 g): f_x, f_y, f_xx, f_xy, f_yy')
    S2 = x ** 4 * y ** 4 + a ** 6 * x ** 2 + a ** 6 * y ** 2
    check(zero((1 + fx ** 2 + fy ** 2) - S2 / (x ** 2 * y ** 2) ** 2),
          '6.1 g): sqrt(1 + f_x^2 + f_y^2) = sqrt(x^4 y^4 + a^6 x^2 + '
          'a^6 y^2)/(x^2 y^2)')
    S = var('S', domain='positive')
    W = S / (x ** 2 * y ** 2)
    check(zero(fxx / W - 2 * a ** 3 * y / (x * S))
          and zero(fxy / W - a ** 3 / S)
          and zero(fyy / W - 2 * a ** 3 * x / (y * S)),
          '6.1 g): L, M, N, i.e. II = 2a^3/S (y/x dx^2 + dx dy + x/y dy^2)')

    # 6.2: a plane p0 + X(u, v) e1 + Y(u, v) e2, n = e3.
    X, Y = function('X')(u, v), function('Y')(u, v)
    r = vector(SR, [X, Y, 0])
    check(all(zero(vector(SR, [0, 0, 1]).dot_product(w2))
              for w2 in (vdiff(vdiff(r, u), u), vdiff(vdiff(r, u), v),
                         vdiff(vdiff(r, v), v))),
          '6.2: the second form of a plane vanishes in any parametrization')
    # 6.3: r = R e(u, v), |e| = 1, n = e = r/R: <r_ij, n> = -<r_i, r_j>/R.
    al, be = function('al')(u, v), function('be')(u, v)
    r = R * vector(SR, [cos(al) * cos(be), cos(al) * sin(be), sin(al)])
    n = r / R
    ru, rv = vdiff(r, u), vdiff(r, v)
    check(zero(vdiff(ru, u).dot_product(n) + ru.dot_product(ru) / R)
          and zero(vdiff(ru, v).dot_product(n) + ru.dot_product(rv) / R)
          and zero(vdiff(rv, v).dot_product(n) + rv.dot_product(rv) / R),
          '6.3: II = -I/R on a sphere of radius R in any parametrization')


# ---------------------------------------------------------------------------
# 6.4, 6.5: surfaces of revolution.

def revolution():
    xf, rf = function('xf')(u), function('rf')(u)
    phi = var('phi', domain='real')
    Wr = var('Wr', domain='positive')       # sqrt(x'^2 + rho'^2)
    x1, x2, r1, r2 = xf.diff(u), xf.diff(u, 2), rf.diff(u), rf.diff(u, 2)
    W2 = x1 ** 2 + r1 ** 2
    r = vector(SR, [xf, rf * cos(phi), rf * sin(phi)])
    d = frame_data(r, u, phi, rf * Wr)
    check(zero(d['E'] - W2) and zero(d['F']) and zero(d['G'] - rf ** 2),
          '6.4 a): I = diag(x\'^2 + rho\'^2, rho^2)')
    check(vzero(d['c'] - vector(SR, [rf * r1, -rf * x1 * cos(phi),
                                     -rf * x1 * sin(phi)]))
          and zero(d['c'].dot_product(d['c']) - rf ** 2 * W2),
          '6.4 a): [r_u, r_phi] = (rho rho\', -rho x\' cos phi, '
          '-rho x\' sin phi), |.| = rho sqrt(x\'^2 + rho\'^2)')
    check(derivs(d, [x1, r1 * cos(phi), r1 * sin(phi)],
                 [0, -rf * sin(phi), rf * cos(phi)],
                 [x2, r2 * cos(phi), r2 * sin(phi)],
                 [0, -r1 * sin(phi), r1 * cos(phi)],
                 [0, -rf * cos(phi), -rf * sin(phi)])
          and vzero(d['n'] - vector(SR, [r1, -x1 * cos(phi),
                                         -x1 * sin(phi)]) / Wr),
          '6.4 a): r_u, r_phi, r_uu, r_uphi, r_phiphi, n')
    check(zero(d['L'] - (x2 * r1 - x1 * r2) / Wr) and zero(d['M'])
          and zero(d['N'] - rf * x1 / Wr),
          '6.4 a): L = (x"rho\' - x\'rho")/sqrt(...), M = 0, '
          'N = rho x\'/sqrt(...)')
    Kc = ((d['L'] * d['N'] - d['M'] ** 2)
          / (d['E'] * d['G'] - d['F'] ** 2)).subs(Wr=sqrt(W2))
    check(zero(Kc - rf * x1 * (x2 * r1 - x1 * r2) / (rf ** 2 * W2 ** 2))
          and zero(Kc - x1 * (x2 * r1 - x1 * r2) / (rf * W2 ** 2)),
          '6.4 b): K in both printed forms')
    rho_xx = (r1 / x1).diff(u) / x1
    check(zero(rho_xx - (r2 * x1 - r1 * x2) / x1 ** 3)
          and zero(Kc + x1 ** 4 / (rf * W2 ** 2) * rho_xx),
          '6.4 b): d^2 rho/dx^2 = (rho" x\' - rho\' x")/x\'^3 and '
          'K = -x\'^4/(rho (x\'^2 + rho\'^2)^2) d^2 rho/dx^2')
    Hc = ((d['E'] * d['N'] + d['G'] * d['L'] - 2 * d['F'] * d['M'])
          / (d['E'] * d['G'] - d['F'] ** 2)).subs(Wr=sqrt(W2))
    check(zero(Hc - (rf * x1 * W2 + rf ** 2 * (x2 * r1 - x1 * r2))
               / (rf ** 2 * W2 ** (QQ(3) / 2)))
          and zero(Hc - (x1 * W2 + rf * (x2 * r1 - x1 * r2))
                   / (rf * W2 ** (QQ(3) / 2))),
          '6.4 d): H in both printed forms')

    # c) the pseudosphere rho = u, x = +-(a ln((a + sqrt(a^2 - u^2))/u)
    # - sqrt(a^2 - u^2)), 0 < u < a.
    assume(u > 0, u < a)
    q = sqrt(a ** 2 - u ** 2)
    for sg in (1, -1):
        xp = sg * (a * ln((a + q) / u) - q)
        d1 = xp.diff(u)
        f1 = sg * (-a / u + a / (a + q) * (-u) / q + u / q)
        f2 = sg * (-a / u + u / (a + q))
        f3 = sg * (-a / u + u / (a ** 2 - (a ** 2 - u ** 2)) * (a - q))
        check(zero_pos(d1 - f1) and zero_pos(f1 - f2) and zero_pos(f2 - f3)
              and zero_pos(f3 + sg * q / u),
              '6.4 c): x\' in the printed chain, = -+ sqrt(a^2 - u^2)/u '
              '(sign %+d)' % sg)
        d2 = d1.diff(u)
        check(zero_pos(d2 - sg * (1 / q + q / u ** 2))
              and zero_pos(d1 ** 2 + 1 - a ** 2 / u ** 2)
              and zero_pos(d1 * d2 + 1 / u + (a ** 2 - u ** 2) / u ** 3)
              and zero_pos(d1 * d2 + a ** 2 / u ** 3),
              '6.4 c): x", x\'^2 + 1 = a^2/u^2, x\'x" = -a^2/u^3 (sign %+d)'
              % sg)
        # K of b) with rho = u, rho' = 1, rho" = 0
        Kps = d1 * (d2 * 1 - d1 * 0) / (u * (d1 ** 2 + 1) ** 2)
        check(zero_pos(Kps - d1 * d2 / (u * (d1 ** 2 + 1) ** 2))
              and zero_pos(Kps + 1 / a ** 2),
              '6.4 c): K = x\'x"/(u(x\'^2 + 1)^2) = -1/a^2 (sign %+d)' % sg)

    # e) x = u: H of d) with x' = 1, x" = 0.
    Hu = (1 * (1 + r1 ** 2) + rf * (0 * r1 - 1 * r2)) \
        / (rf * (1 + r1 ** 2) ** (QQ(3) / 2))
    check(zero(Hu - (1 + r1 ** 2 - rf * r2)
               / (rf * (1 + r1 ** 2) ** (QQ(3) / 2))),
          '6.4 e): for x = u, H = (1 + rho\'^2 - rho rho")/(rho (1 + '
          'rho\'^2)^(3/2))')
    ode = r2 * rf - r1 ** 2 - 1
    check(zero(ode.diff(u) - (rf.diff(u, 3) * rf + r2 * r1 - 2 * r2 * r1)),
          '6.4 e): differentiating rho" rho - rho\'^2 - 1 = 0')
    A, B = var('A B', domain='real')
    rho = A * cosh(k * u) + B * sinh(k * u)
    check(zero(rho * rho.diff(u, 2) - rho.diff(u) ** 2
               - k ** 2 * ((A ** 2 - B ** 2) * cosh(k * u) ** 2
                           + (B ** 2 - A ** 2) * sinh(k * u) ** 2))
          and zero(rho * rho.diff(u, 2) - rho.diff(u) ** 2
                   - k ** 2 * (A ** 2 - B ** 2)),
          '6.4 e): rho rho" - rho\'^2 = k^2 (A^2 - B^2) for '
          'rho = A ch ku + B sh ku')
    u0 = var('u0', domain='real')
    sol = cosh(k * (u - u0)) / k
    check(zero(sol - (cosh(k * u0) * cosh(k * u) - sinh(k * u0)
                      * sinh(k * u)) / k)
          and zero(sol * sol.diff(u, 2) - sol.diff(u) ** 2 - 1),
          '6.4 e): rho = (1/k) ch(k(u - u_0)) solves the equation (H = 0)')

    # 6.5: the parabola with focus (0, p) and directrix the x-axis, rotated
    # about its directrix: rho(x) = (x^2 + p^2)/(2p).
    p = var('p', domain='positive')
    rp = (u ** 2 + p ** 2) / (2 * p)
    check(zero((u ** 2 + (rp - p) ** 2) - rp ** 2),
          '6.5: (u, (u^2 + p^2)/(2p)) is equidistant from the focus and the '
          'axis of rotation')
    r = vector(SR, [u, rp * cos(phi), rp * sin(phi)])
    Wp = sqrt(1 + rp.diff(u) ** 2)
    d = frame_data(r, u, phi, rp * Wp)
    k1, k2 = d['L'] / d['E'], d['N'] / d['G']      # F = M = 0
    check(zero(d['F']) and zero(d['M']) and zero_pos(k1 / k2 + QQ(1) / 2),
          '6.5: the principal curvatures have the constant ratio -1/2')


# ---------------------------------------------------------------------------
# 6.7: the tangent developable, in the Frenet frame.

def tangent_developable():
    kk, ka = function('kk')(s), function('ka')(s)

    def fd(X):
        x1, x2, x3 = X
        return vector(SR, [x1.diff(s) - kk * x2,
                           x2.diff(s) + kk * x1 - ka * x3,
                           x3.diff(s) + ka * x2])

    uu = var('uu', domain='positive')
    rs = vector(SR, [1, 0, 0]) + uu * fd(vector(SR, [SR(1), 0, 0]))
    ru = vector(SR, [1, 0, 0])
    check(vzero(rs - vector(SR, [1, kk * uu, 0])),
          '6.7: r_s = v + k u n, r_u = v')
    E, F, G = rs.dot_product(rs), rs.dot_product(ru), ru.dot_product(ru)
    check(zero(E - 1 - kk ** 2 * uu ** 2) and zero(F - 1) and zero(G - 1),
          '6.7: I = (1 + k^2 u^2, 1; 1, 1)')
    cc = cross(rs, ru)
    check(vzero(cc - vector(SR, [0, 0, -kk * uu])),
          '6.7: [r_s, r_u] = -k u b, |.| = k u, m = -b')
    m = vector(SR, [0, 0, -1])
    rss = fd(rs)
    check(vzero(rss - vector(SR, [-kk ** 2 * uu, kk + kk.diff(s) * uu,
                                  uu * kk * ka])),
          '6.7 corrected: r_ss = -k^2 u v + (k + k_s u) n + u k kappa b')
    refuted(zero(rss[1] - (1 + kk.diff(s) * uu)),
            '6.7 printed: the coefficient 1 + k_s u of n in r_ss')
    rsu = vdiff(rs, uu)
    check(vzero(rsu - vector(SR, [0, kk, 0])), '6.7: r_su = k n, r_uu = 0')
    L, M, N = rss.dot_product(m), rsu.dot_product(m), 0
    check(zero(L + kk * uu * ka) and zero(M),
          '6.7: L = -k u kappa, M = N = 0')
    K = (L * N - M ** 2) / (E * G - F ** 2)
    H = (E * N + G * L - 2 * F * M) / (E * G - F ** 2)
    check(zero(K) and zero(H + ka / (kk * uu))
          and zero(H - (-kk * uu * ka) / (kk ** 2 * uu ** 2 + 1 - 1)),
          '6.7: K = 0, H = -k u kappa/(k^2 u^2 + 1 - 1) = -kappa/(k u)')


# ---------------------------------------------------------------------------
# 6.8, 6.9: graphs and implicit surfaces.

def graphs_and_implicit():
    f = function('f')(x, y)
    fx, fy = f.diff(x), f.diff(y)
    fxx, fxy, fyy = f.diff(x, 2), f.diff(x, y), f.diff(y, 2)
    W = sqrt(1 + fx ** 2 + fy ** 2)
    r = vector(SR, [x, y, f])
    d = frame_data(r, x, y, W)
    check(vzero(d['c'] - vector(SR, [-fx, -fy, 1]))
          and zero(d['E'] - 1 - fx ** 2) and zero(d['F'] - fx * fy)
          and zero(d['G'] - 1 - fy ** 2),
          '6.8: I = (1 + f_x^2, f_x f_y; f_x f_y, 1 + f_y^2), '
          '[r_x, r_y] = (-f_x, -f_y, 1)')
    check(zero(d['L'] - fxx / W) and zero(d['M'] - fxy / W)
          and zero(d['N'] - fyy / W), '6.8: L, M, N')
    K, H = KH(d)
    check(zero(K - (fxx * fyy - fxy ** 2) / (1 + fx ** 2 + fy ** 2) ** 2),
          '6.8: K = (f_xx f_yy - f_xy^2)/(1 + f_x^2 + f_y^2)^2')
    Hnum = (1 + fx ** 2) * fyy + (1 + fy ** 2) * fxx - 2 * fx * fy * fxy
    check(zero(H - Hnum / W ** 3),
          '6.8: H = ((1 + f_x^2) f_yy + (1 + f_y^2) f_xx - 2 f_x f_y f_xy)'
          '/(1 + f_x^2 + f_y^2)^(3/2)')
    refuted(zero(H - (Hnum + fx * fy * fxy) / W ** 3),
            '6.9 printed (p. 277): the numerator ... - f_x f_y f_xy of H')

    # 6.9: jets of F; z = f(x, y) with f_x = -F_x/F_z, f_y = -F_y/F_z.
    Rj = PolynomialRing(QQ, 'Fx,Fy,Fz,Fxx,Fxy,Fxz,Fyy,Fyz,Fzz')
    Fx, Fy, Fz, Fxx, Fxy, Fxz, Fyy, Fyz, Fzz = Rj.gens()
    Kf = Rj.fraction_field()
    gx, gy = -Kf(Fx) / Fz, -Kf(Fy) / Fz
    # implicit differentiation of F(x, y, f(x, y)) = 0, twice
    ixx = -(Fxx + 2 * Fxz * gx + Fzz * gx ** 2) / Kf(Fz)
    ixy = -(Fxy + Fxz * gy + Fyz * gx + Fzz * gx * gy) / Kf(Fz)
    iyy = -(Fyy + 2 * Fyz * gy + Fzz * gy ** 2) / Kf(Fz)
    zx = gx
    l1 = -(Fxx + Fxz * zx) / Kf(Fz) + Fx * (Fxz + Fzz * zx) / Kf(Fz) ** 2
    l2 = -(Fxx - Fxz * (Fx / Kf(Fz))) / Kf(Fz) \
        + Fx * (Fxz - Fzz * (Fx / Kf(Fz))) / Kf(Fz) ** 2
    pxx = -(Fxx * Fz ** 2 - 2 * Fxz * Fx * Fz + Fzz * Fx ** 2) / Kf(Fz) ** 3
    pxy = -(Fxy * Fz ** 2 - Fxz * Fy * Fz - Fyz * Fx * Fz
            + Fzz * Fx * Fy) / Kf(Fz) ** 3
    pyy = -(Fyy * Fz ** 2 - 2 * Fyz * Fy * Fz + Fzz * Fy ** 2) / Kf(Fz) ** 3
    check(l1 == l2 == pxx == ixx,
          '6.9: f_xx, the printed chain of three expressions')
    check(pxy == ixy and pyy == iyy, '6.9: f_xy, f_yy')
    check(1 + gx ** 2 + gy ** 2 == (Fx ** 2 + Fy ** 2 + Fz ** 2) / Kf(Fz) ** 2,
          '6.9: 1 + f_x^2 + f_y^2 = (F_x^2 + F_y^2 + F_z^2)/F_z^2')
    P = Fxx * Fz ** 2 - 2 * Fxz * Fx * Fz + Fzz * Fx ** 2
    Qy = Fyy * Fz ** 2 - 2 * Fyz * Fy * Fz + Fzz * Fy ** 2
    Sq = Fxy * Fz ** 2 - Fxz * Fy * Fz - Fyz * Fx * Fz + Fzz * Fx * Fy
    hess = pxx * pyy - pxy ** 2
    check(hess == (P * Qy - Sq ** 2) / Kf(Fz) ** 6,
          '6.9: f_xx f_yy - f_xy^2 = (1/F_z^6)((...)(...) - (...)^2)')
    first = (Fxx * Fyy * Fz ** 4 + 4 * Fxz * Fyz * Fx * Fy * Fz ** 2
             + Fzz ** 2 * Fx ** 2 * Fy ** 2 - 2 * Fxx * Fyz * Fy * Fz ** 3
             - 2 * Fxz * Fyy * Fx * Fz ** 3 + Fxx * Fzz * Fy ** 2 * Fz ** 2
             + Fyy * Fzz * Fx ** 2 * Fz ** 2
             - 2 * Fxz * Fzz * Fx * Fy ** 2 * Fz
             - 2 * Fyz * Fzz * Fx ** 2 * Fy * Fz)
    check(first == P * Qy, '6.9 (p. 277): the expanded product')
    second_common = (Fxy ** 2 * Fz ** 4 + Fxz ** 2 * Fy ** 2 * Fz ** 2
                     + Fyz ** 2 * Fx ** 2 * Fz ** 2
                     + Fzz ** 2 * Fx ** 2 * Fy ** 2
                     - 2 * Fxy * Fxz * Fy * Fz ** 3
                     - 2 * Fxy * Fyz * Fx * Fz ** 3
                     - 2 * Fxz * Fzz * Fx * Fy ** 2 * Fz
                     - 2 * Fyz * Fzz * Fx ** 2 * Fy * Fz
                     + 2 * Fxz * Fyz * Fx * Fy * Fz ** 2)
    second = second_common + 2 * Fxy * Fzz * Fx * Fy * Fz ** 2
    second_pr = second_common + 2 * Fxy * Fzz * Fx ** 2 * Fy ** 2 * Fz ** 2
    check(second == Sq ** 2,
          '6.9 corrected: the square contains 2 F_xy F_zz F_x F_y F_z^2')
    refuted(second_pr == Sq ** 2,
            '6.9 printed: 2 F_xy F_zz F_x^2 F_y^2 F_z^2 in the square')
    common = (Fxx * Fyy * Fz ** 2 + Fxx * Fzz * Fy ** 2 + Fyy * Fzz * Fx ** 2
              - Fxy ** 2 * Fz ** 2 - Fxz ** 2 * Fy ** 2
              + 2 * Fxz * Fyz * Fx * Fy + 2 * Fxy * Fxz * Fy * Fz
              - 2 * Fxx * Fyz * Fy * Fz - 2 * Fxz * Fyy * Fx * Fz
              - 2 * Fxy * Fzz * Fx * Fy)
    third = common - Fyz ** 2 * Fx ** 2 + 2 * Fxy * Fyz * Fx * Fz
    check(hess == third / Kf(Fz) ** 4,
          '6.9 corrected: the last bracket with - F_yz^2 F_x^2 and '
          '+ 2 F_xy F_yz F_x F_z')
    refuted(hess == (common - Fyz * Fx ** 2 + 2 * Fxy * Fyz * Fx * Fz)
            / Kf(Fz) ** 4,
            '6.9 printed (p. 277): - F_yz F_x^2')
    refuted(hess == (common - Fyz ** 2 * Fx ** 2 + 2 * Fxy * Fxz * Fx * Fz)
            / Kf(Fz) ** 4,
            '6.9 printed (p. 278): + 2 F_xy F_xz F_x F_z')
    D4 = matrix(Rj, [[Fxx, Fxy, Fxz, Fx], [Fxy, Fyy, Fyz, Fy],
                     [Fxz, Fyz, Fzz, Fz], [Fx, Fy, Fz, 0]]).det()
    check(third == -D4, '6.9: = -(1/F_z^4) times the bordered determinant')
    grad2 = Fx ** 2 + Fy ** 2 + Fz ** 2
    Kimp = hess / (1 + gx ** 2 + gy ** 2) ** 2
    check(Kimp == -D4 / Kf(grad2) ** 2,
          '6.9: K = -det(...)/(F_x^2 + F_y^2 + F_z^2)^2')
    num = (1 + gx ** 2) * pyy + (1 + gy ** 2) * pxx - 2 * gx * gy * pxy
    h1 = -((Fx ** 2 + Fz ** 2) * Qy + (Fy ** 2 + Fz ** 2) * P
           - 2 * Fx * Fy * Sq) / Kf(Fz) ** 5
    h2 = -(Fyy * Fx ** 2 * Fz ** 2 - 2 * Fyz * Fx ** 2 * Fy * Fz
           + Fzz * Fx ** 2 * Fy ** 2 + Fxx * Fy ** 2 * Fz ** 2
           - 2 * Fxz * Fx * Fy ** 2 * Fz + Fzz * Fx ** 2 * Fy ** 2
           + (Fxx + Fyy) * Fz ** 4 - 2 * (Fxz * Fx + Fyz * Fy) * Fz ** 3
           + Fzz * (Fx ** 2 + Fy ** 2) * Fz ** 2
           - 2 * (Fxy * Fx * Fy * Fz ** 2 - Fxz * Fx * Fy ** 2 * Fz
                  - Fyz * Fx ** 2 * Fy * Fz + Fzz * Fx ** 2 * Fy ** 2)) \
        / Kf(Fz) ** 5
    h3 = -((Fyy + Fzz) * Fx ** 2 + (Fxx + Fzz) * Fy ** 2
           + (Fxx + Fyy) * Fz ** 2 - 2 * Fxy * Fx * Fy - 2 * Fxz * Fx * Fz
           - 2 * Fyz * Fy * Fz) / Kf(Fz) ** 3
    Qf = (Fxx * Fx ** 2 + Fyy * Fy ** 2 + Fzz * Fz ** 2 + 2 * Fxy * Fx * Fy
          + 2 * Fxz * Fx * Fz + 2 * Fyz * Fy * Fz)
    tr = Fxx + Fyy + Fzz
    h4 = -(tr * grad2 - Qf) / Kf(Fz) ** 3
    check(num == h1 == h2 == h3 == h4,
          '6.9 corrected: the numerator with 2 f_x f_y f_xy equals each of '
          'the four printed lines (p. 278)')
    num_pr = (1 + gx ** 2) * pyy + (1 + gy ** 2) * pxx - gx * gy * pxy
    refuted(num_pr == h1,
            '6.9 printed (p. 278): (1 + f_x^2) f_yy + (1 + f_y^2) f_xx '
            '- f_x f_y f_xy equals the right-hand side')
    # F_z > 0: (1 + f_x^2 + f_y^2)^(3/2) = |grad F|^3/F_z^3, so
    # H |grad F|^3 = num F_z^3.
    check(num * Fz ** 3 == -tr * grad2 + Qf,
          '6.9: H = -(F_xx + F_yy + F_zz)/|grad F| + H(grad F, grad F)'
          '/|grad F|^3 (F_z > 0); for F_z < 0 the sign changes')
    # example: F = x^2 + y^2 + z^2 - 9 at (0, 0, 3): grad F = (0, 0, 6),
    # the Hessian 2E, |grad F| = 6.
    ex = {Fx: 0, Fy: 0, Fz: 6, Fxx: 2, Fxy: 0, Fxz: 0, Fyy: 2, Fyz: 0,
          Fzz: 2}
    check(Kf(-D4.subs(ex)) / grad2.subs(ex) ** 2 == QQ(1) / 9
          and (-tr * grad2 + Qf).subs(ex) / QQ(6) ** 3 == -QQ(2) / 3,
          '6.9 example: the sphere of radius 3 has K = 1/9 and, for the '
          'outer normal grad F/|grad F|, H = -2/3')


# ---------------------------------------------------------------------------
# 6.10-6.14, 6.21: explicit surfaces.

def explicit_surfaces():
    Q = sqrt(u ** 2 + a ** 2)
    # 6.10
    r = vector(SR, [Q * cos(v), Q * sin(v), a * ln(u + Q)])
    d = frame_data(r, u, v, Q)
    check(vzero(d['ru'] - vector(SR, [u * cos(v) / Q, u * sin(v) / Q, a / Q]))
          and vzero(d['rv'] - vector(SR, [-Q * sin(v), Q * cos(v), 0])),
          '6.10: r_u, r_v')
    check(vzero(d['c'] - vector(SR, [-a * cos(v), -a * sin(v), u]))
          and zero(d['c'].dot_product(d['c']) - Q ** 2),
          '6.10: [r_u, r_v] = (-a cos v, -a sin v, u), |.| = sqrt(u^2 + a^2)')
    check(vzero(d['ruu'] - vector(SR, [a ** 2 * cos(v), a ** 2 * sin(v),
                                       -a * u]) / Q ** 3)
          and vzero(d['ruv'] - vector(SR, [-u * sin(v), u * cos(v), 0]) / Q)
          and vzero(d['rvv'] + vector(SR, [cos(v) * Q, sin(v) * Q, 0])),
          '6.10: r_uu, r_uv, r_vv')
    check(zero(d['L'] - (-a * cos(v) * a ** 2 * cos(v) + (-a * sin(v))
                         * a ** 2 * sin(v) + u * (-a * u)) / Q ** 4)
          and zero(d['L'] + a / Q ** 2) and zero(d['M'])
          and zero(d['N'] - a),
          '6.10: II = -a/(u^2 + a^2) du^2 + a dv^2')
    zz = var('zz', domain='real')
    sub = r.subs(u=a * sinh(zz / a))
    check(zero_pos((sub[0] - a * cosh(zz / a) * cos(v)).exponentialize())
          and zero_pos((sub[2] - zz - a * ln(a)).exponentialize()),
          '6.10: u = a sh(z/a) gives (a ch(z/a) cos v, a ch(z/a) sin v, '
          'z + a ln a), a catenoid')

    # 6.11, 6.21: the helicoid.
    r = vector(SR, [u * cos(v), u * sin(v), a * v])
    check(zero(r[1] - r[0] * tan(r[2] / a)),
          '6.11: (u cos v, u sin v, av) lies on y = x tg(z/a)')
    d = frame_data(r, u, v, Q)
    K, H = KH(d)
    check(zero(d['E'] - 1) and zero(d['F']) and zero(d['G'] - a ** 2 - u ** 2)
          and zero(d['L']) and zero(d['M'] + a / Q) and zero(d['N']),
          '6.11, 6.21: E = 1, F = 0, G = a^2 + u^2, L = 0, '
          'M = -a/sqrt(u^2 + a^2), N = 0')
    check(zero_pos(K + a ** 2 / Q ** 4) and zero(H),
          '6.11, 6.21: K = -a^2/(u^2 + a^2)^2, H = 0')
    lam = a / (u ** 2 + a ** 2)
    check(zero_pos(lam ** 2 - H * lam + K) and zero_pos(lam ** 2 + H * lam + K)
          and zero(1 / lam - (x ** 2 + y ** 2 + a ** 2).subs(
              x=u * cos(v), y=u * sin(v)) / a),
          '6.11: lambda = +-a/(u^2 + a^2), R_1,2 = +-(x^2 + y^2 + a^2)/a')

    # 6.12: (cos v - u sin v, sin v + u cos v, u + v), u > 0.
    r = vector(SR, [cos(v) - u * sin(v), sin(v) + u * cos(v), u + v])
    d = frame_data(r, u, v, u * sqrt(2))
    check(vzero(d['ru'] - vector(SR, [-sin(v), cos(v), 1]))
          and vzero(d['rv'] - vector(SR, [-u * cos(v) - sin(v),
                                          -u * sin(v) + cos(v), 1])),
          '6.12: r_u, r_v')
    check(zero(d['E'] - 2) and zero(d['F'] - 2) and zero(d['G'] - 2 - u ** 2),
          '6.12: E = 2, F = 2, G = 2 + u^2')
    check(vzero(d['c'] - vector(SR, [u * sin(v), -u * cos(v), u]))
          and zero(d['c'].dot_product(d['c']) - 2 * u ** 2)
          and vzero(d['n'] - vector(SR, [sin(v), -cos(v), 1]) / sqrt(2)),
          '6.12: [r_u, r_v] = (u sin v, -u cos v, u), |.| = u sqrt 2, n')
    check(vzero(d['ruv'] + vector(SR, [cos(v), sin(v), 0]))
          and vzero(d['rvv'] - vector(SR, [u * sin(v) - cos(v),
                                           -u * cos(v) - sin(v), 0])),
          '6.12: r_uv, r_vv')
    K, H = KH(d)
    check(zero(d['L']) and zero(d['M']) and zero(d['N'] - u / sqrt(2))
          and zero(K) and zero(H - u * sqrt(2) / (2 * (2 + u ** 2) - 4))
          and zero(H - 1 / (sqrt(2) * u)),
          '6.12: L = M = 0, N = u/sqrt 2, K = 0, H = 1/(sqrt 2 u)')
    check(zero(H ** 2 - H * H + K),
          '6.12: 1/R_1 = 0, 1/R_2 = 1/(sqrt 2 u) are the roots of '
          'lambda^2 - H lambda + K')

    # 6.13: (u cos v, u sin v, u + v).
    r = vector(SR, [u * cos(v), u * sin(v), u + v])
    Wq = sqrt(1 + 2 * u ** 2)
    d = frame_data(r, u, v, Wq)
    check(zero(d['E'] - 2) and zero(d['F'] - 1) and zero(d['G'] - 1 - u ** 2),
          '6.13: E = 2, F = 1, G = 1 + u^2')
    check(vzero(d['c'] - vector(SR, [sin(v) - u * cos(v),
                                     -cos(v) - u * sin(v), u]))
          and zero(d['c'].dot_product(d['c']) - Wq ** 2),
          '6.13: [r_u, r_v], |.| = sqrt(1 + 2u^2)')
    K, H = KH(d)
    check(zero(d['L']) and zero(d['M'] + 1 / Wq)
          and zero(d['N'] - u ** 2 / Wq),
          '6.13: L = 0, M = -1/sqrt(1 + 2u^2), N = u^2/sqrt(1 + 2u^2)')
    check(zero(K + 1 / (1 + 2 * u ** 2) ** 2)
          and zero_pos(H - (2 * u ** 2 + 2) / Wq ** 3)
          and zero_pos(H - 2 * (1 + u ** 2) / Wq ** 3),
          '6.13: K = -1/(1 + 2u^2)^2, H = 2(1 + u^2)/(1 + 2u^2)^(3/2)')

    # 6.14.
    r = vector(SR, [3 * u + 3 * u * v ** 2 - u ** 3,
                    v ** 3 - 3 * v - 3 * u ** 2 * v, 3 * (u ** 2 - v ** 2)])
    P2 = u ** 2 + v ** 2 + 1
    d = frame_data(r, u, v, 9 * P2 ** 2)
    check(vzero(d['ru'] - vector(SR, [3 + 3 * v ** 2 - 3 * u ** 2, -6 * u * v,
                                      6 * u])),
          '6.14: r_u')
    rv_c = vector(SR, [6 * u * v, 3 * v ** 2 - 3 * u ** 2 - 3, -6 * v])
    rv_p = vector(SR, [6 * u * v, 3 * v ** 3 - 3 * u ** 2 - 3, -6 * v])
    check(vzero(d['rv'] - rv_c),
          '6.14 corrected: r_v = (6uv, 3v^2 - 3u^2 - 3, -6v)')
    refuted(vzero(d['rv'] - rv_p),
            '6.14 printed: r_v = (6uv, 3v^3 - 3u^2 - 3, -6v)')
    check(zero(d['E'] - 9 * ((1 + v ** 2 - u ** 2) ** 2 + 4 * u ** 2 * v ** 2
                             + 4 * u ** 2)) and zero(d['E'] - 9 * P2 ** 2)
          and zero(d['F'] - 9 * ((1 - u ** 2 + v ** 2) * 2 * u * v
                                 + (-2 * u * v) * (v ** 2 - u ** 2 - 1)
                                 - 4 * u * v)) and zero(d['F'])
          and zero(d['G'] - 9 * (4 * u ** 2 * v ** 2
                                 + (u ** 2 - v ** 2 + 1) ** 2 + 4 * v ** 2))
          and zero(d['G'] - 9 * P2 ** 2),
          '6.14: E = G = 9(u^2 + v^2 + 1)^2, F = 0, with the printed '
          'intermediate forms')
    cc = 9 * vector(SR, [2 * u * P2, 2 * v * P2, (u ** 2 + v ** 2) ** 2 - 1])
    check(vzero(d['c'] - cc),
          '6.14 corrected: [r_u, r_v] = 9(2u(...), 2v(...), '
          '(u^2 + v^2)^2 - 1)')
    refuted(zero(d['c'][2] - 9 * ((u ** 2 + v ** 2) - 1)),
            '6.14 printed: the third component 9((u^2 + v^2)^1 - 1)')
    check(zero(d['c'].dot_product(d['c']) - 81 * P2 ** 4)
          and vzero(d['n'] - vector(SR, [2 * u, 2 * v, u ** 2 + v ** 2 - 1])
                    / P2),
          '6.14: |[r_u, r_v]| = 9(u^2 + v^2 + 1)^2, n')
    check(vzero(d['ruu'] - vector(SR, [-6 * u, -6 * v, 6]))
          and vzero(d['ruv'] - vector(SR, [6 * v, -6 * u, 0]))
          and vzero(d['rvv'] - vector(SR, [6 * u, 6 * v, -6])),
          '6.14: r_uu, r_uv, r_vv')
    K, H = KH(d)
    check(zero(d['L'] + 6) and zero(d['M']) and zero(d['N'] - 6),
          '6.14: L = -6, M = 0, N = 6')
    check(zero(K + 36 / (81 * P2 ** 4)) and zero(K + 4 / (9 * P2 ** 4))
          and zero(H) and zero(d['E'] * d['N'] + d['G'] * d['L']
                               - (9 * P2 ** 2 * (-6) + 9 * P2 ** 2 * 6)),
          '6.14: K = -4/(9(u^2 + v^2 + 1)^4), H = 0 (the corrected numerator '
          '9(...)^2(-6) + 9(...)^2 6; without the factors 9 it is also 0)')


# ---------------------------------------------------------------------------
# 6.17-6.20, 6.22-6.30, 6.45, 6.47: identities between the forms.

def form_identities():
    Rg = PolynomialRing(QQ, 'E,F,G,L,M,N,a')
    E, F, G, L, M, N, aa = Rg.gens()
    Kf = Rg.fraction_field()
    I1 = matrix(Kf, [[E, F], [F, G]])
    II = matrix(Kf, [[L, M], [M, N]])
    den = Kf(E * G - F ** 2)
    K = (L * N - M ** 2) / den
    H = (E * N + G * L - 2 * F * M) / den
    A = I1.inverse() * II                    # the shape operator
    check(A.trace() == H and A.det() == K,
          '6.30, 6.47: H = tr I^-1 II = g^ij b_ij, K = det I^-1 II')
    # Weingarten (verified below on an arbitrary graph):
    # (n_u, n_v) = -(I^-1 II)^T in the basis r_u, r_v, so
    # <n_i, n_j> = (II I^-1 II)_ij.
    bc = -I1.inverse() * vector(Kf, [L, M])
    de = -I1.inverse() * vector(Kf, [M, N])
    nn = matrix(Kf, [[bc * I1 * bc, bc * I1 * de],
                     [de * I1 * bc, de * I1 * de]])
    check(nn == II * I1.inverse() * II,
          '6.22, 6.45 a): <n_i, n_j> = b_ik b_jl g^kl')
    check(nn[0, 0] == (E * M ** 2 - 2 * F * L * M + G * L ** 2) / den
          and nn[0, 1] == (E * M * N - F * L * N - F * M ** 2
                           + G * L * M) / den
          and nn[1, 1] == (E * N ** 2 - 2 * F * M * N + G * M ** 2) / den,
          '6.22: the printed fractions for <n_u, n_u>, <n_u, n_v>, '
          '<n_v, n_v>')
    check(nn[0, 0] == (G * L ** 2 + E * L * N - 2 * F * L * M + E * M ** 2
                       - E * L * N) / den
          and nn[0, 0] == (L * (G * L + E * N - 2 * F * M)
                           - E * (L * N - M ** 2)) / den
          and nn[0, 1] == (M * (G * L + E * N - 2 * F * M)
                           - F * (L * N - M ** 2)) / den
          and nn[1, 1] == (N * (G * L + E * N - 2 * F * M)
                           - G * (L * N - M ** 2)) / den,
          '6.22: the printed regroupings')
    check(nn[0, 0] == L * H - E * K and nn[0, 1] == M * H - F * K
          and nn[1, 1] == N * H - G * K,
          '6.22 corrected: <n_u, n_u> = LH - EK, <n_u, n_v> = MH - FK, '
          '<n_v, n_v> = NH - GK')
    sph = {E: 4, F: 0, G: 4, L: 2, M: 0, N: 2}     # sphere of radius 2
    refuted((nn[0, 0] - (L * H - E * K) / den).subs(sph) == 0,
            '6.22 printed: <n_u, n_u> = (LH - EK)/(EG - F^2) (sphere of '
            'radius 2 in the coordinates of E = G = 4)')
    check(nn == H * II - K * I1,
          '6.17: III = H II - K I (Cayley-Hamilton for I^-1 II)')
    check(((I1.inverse() * nn).trace() == H ** 2 - 2 * K),
          '6.45 b): g^ij gamma_ij = H^2 - 2K')
    check(nn + K * I1 == H * II,
          '6.18, 6.46: III + K I = H II, so III = -K I when H = 0 (the '
          'spherical map is conformal), and III proportional to I forces '
          'H = 0 or II proportional to I')

    # 6.22: E*, ..., N* from E* = E - 2aL + a^2 <n_u, n_u>,
    # L* = L - a <n_u, n_u> (rho = r + a n, n* = n).
    Es = E - 2 * aa * L + aa ** 2 * nn[0, 0]
    Fs = F - 2 * aa * M + aa ** 2 * nn[0, 1]
    Gs = G - 2 * aa * N + aa ** 2 * nn[1, 1]
    Ls, Ms, Ns = L - aa * nn[0, 0], M - aa * nn[0, 1], N - aa * nn[1, 1]
    check(Es == (1 - aa ** 2 * K) * E + aa * (aa * H - 2) * L
          and Fs == (1 - aa ** 2 * K) * F + aa * (aa * H - 2) * M
          and Gs == (1 - aa ** 2 * K) * G + aa * (aa * H - 2) * N,
          '6.22: E* = (1 - a^2 K) E + a(aH - 2) L, and F*, G* alike')
    check(Ls == aa * K * E + (1 - aa * H) * L
          and Ms == aa * K * F + (1 - aa * H) * M
          and Ns == aa * K * G + (1 - aa * H) * N,
          '6.22: L* = aKE + (1 - aH) L, and M*, N* alike')
    dens = Es * Gs - Fs ** 2
    Ks = (Ls * Ns - Ms ** 2) / dens
    Hs = (Es * Ns + Gs * Ls - 2 * Fs * Ms) / dens
    q = 1 - aa * H + aa ** 2 * K
    check(Ks == K / q, '6.24: K* = K/(1 - aH + a^2 K)')
    check(Hs == (H - 2 * aa * K) / q, '6.25: H* = (H - 2aK)/(1 - aH + a^2 K)')
    check(dens == q ** 2 * den,
          '6.22-6.23: E*G* - F*^2 = (1 - aH + a^2 K)^2 (EG - F^2)')
    check((Hs ** 2 - 4 * Ks) / Ks ** 2 == (H ** 2 - 4 * K) / K ** 2
          and (Hs ** 2 - 4 * Ks) / Ks ** 2
          == ((H - 2 * aa * K) ** 2 - 4 * K * q) / K ** 2
          and (Hs ** 2 - 4 * Ks) / Ks ** 2
          == (H ** 2 - 4 * aa * K * H + 4 * aa ** 2 * K ** 2
              - 4 * (K - aa * K * H + aa ** 2 * K ** 2)) / K ** 2,
          '6.26 a): (H*^2 - 4K*)/K*^2 = (H^2 - 4K)/K^2 with the printed line')
    check(Hs.subs({aa: H / (2 * K)}) == 0,
          '6.26 b) corrected: a = H/(2K) gives H* = 0')
    refuted(Hs.subs({aa: 2 * H / K}).subs(sph) == 0,
            '6.26 b) printed: rho = r + (2H/K) n is minimal (the sphere of '
            'radius 2)')
    check(Ks.subs({aa: 1 / H}) == H ** 2, '6.26 c): a = 1/H gives K* = H^2')

    # 6.24, 6.25, 6.27 in the principal curvatures: k_i* = k_i/(1 - a k_i).
    Rk = PolynomialRing(QQ, 'k1,k2,a')
    p1, p2, ak = Rk.gens()
    Fk = Rk.fraction_field()
    s1, s2 = p1 / Fk(1 - ak * p1), p2 / Fk(1 - ak * p2)
    Hk, Kk_ = p1 + p2, p1 * p2
    qk = 1 - ak * Hk + ak ** 2 * Kk_
    check(s1 * s2 == Kk_ / qk and s1 + s2 == (Hk - 2 * ak * Kk_) / qk
          and s1 - s2 == (p1 - p2) / qk,
          '6.24, 6.25, 6.27: the principal curvatures k_i/(1 - a k_i) give '
          'K*, H*, and k_1* - k_2* = (k_1 - k_2)/(1 - aH + a^2 K): umbilics '
          'correspond also where K = 0 (the hint through 6.26 a) needs '
          'K != 0)')

    # 6.26 d): a = 1/sqrt K, in the principal curvatures k1, k2 > 0 with
    # K = t^2 (t = sqrt K).
    Rt = PolynomialRing(QQ, 'k1,t')
    k1, t = Rt.gens()
    Ft = Rt.fraction_field()
    k2 = Ft(t ** 2) / k1
    Hh, Kk = k1 + k2, t ** 2
    at = 1 / Ft(t)
    Hst = (Hh - 2 * at * Kk) / (1 - at * Hh + at ** 2 * Kk)
    check(Hst == -t and (Hh - 2 * t) / (1 - Hh / t + Kk / t ** 2) == -t,
          '6.26 d) corrected: H* = (H - 2 sqrt K)/(1 - H/sqrt K + K/(sqrt '
          'K)^2) = -sqrt K')
    refuted((Hh - t) / (1 - Hh / t + Kk / t ** 2) == -t,
            '6.26 d) printed: (H - sqrt K)/(1 - H/sqrt K + K/(sqrt K)^2) '
            '= -sqrt K')

    # 6.28: isothermal coordinates E = G = Lam2, F = 0; a = 1/H.
    Rl = PolynomialRing(QQ, 'Lam2,L,M,N')
    Lam2, Ll, Mm, Nn = Rl.gens()
    Fl = Rl.fraction_field()
    Hl = (Ll + Nn) / Fl(Lam2)
    Kl = (Ll * Nn - Mm ** 2) / Fl(Lam2) ** 2
    al = 1 / Hl
    Esl = (1 - al ** 2 * Kl) * Lam2 + al * (al * Hl - 2) * Ll
    Fsl = al * (al * Hl - 2) * Mm
    Gsl = (1 - al ** 2 * Kl) * Lam2 + al * (al * Hl - 2) * Nn
    check(Esl * Gsl - Fsl ** 2 == Kl ** 2 * Lam2 ** 2 / Hl ** 4
          and Esl + Gsl == (1 - 2 * Kl / Hl ** 2) * Lam2,
          '6.28: E*G* - F*^2 = K^2 Lambda^4/H^4, E* + G* = (1 - 2K/H^2) '
          'Lambda^2')
    check((1 - 2 * Kl / Hl ** 2) * Hl ** 2
          == (Hl ** 2 - 4 * Kl) + 2 * Kl,
          '6.28: 1 - 2K/H^2 = ((H^2 - 4K) + 2K)/H^2 > 0 for K > 0 (6.29)')

    # 6.29, 6.36: E^2 (EG - F^2)^2 (H^2 - 4K) is a sum of squares.
    lhs = E ** 2 * den ** 2 * (H ** 2 - 4 * K)
    sos = ((E * (E * N - G * L) - 2 * F * (E * M - F * L)) ** 2
           + 4 * (E * G - F ** 2) * (E * M - F * L) ** 2)
    check(lhs == sos,
          '6.29: E^2 (EG - F^2)^2 (H^2 - 4K) = (E(EN - GL) - 2F(EM - FL))^2 '
          '+ 4(EG - F^2)(EM - FL)^2 >= 0, zero iff II = (L/E) I')
    um = {L: aa * E, M: aa * F, N: aa * G}
    check((H ** 2 - 4 * K).subs(um) == 0 and K.subs(um) == aa ** 2,
          '6.29, 6.36: at an umbilic (II = lambda I) H^2 = 4K = 4 lambda^2')

    # 6.30: an arbitrary I-orthonormal basis e_i = J^-1 (rotation), I = J^T J.
    Rq = PolynomialRing(QQ, 'j11,j12,j22,L,M,N,c,s')
    j11, j12, j22, L2, M2, N2, cc, ss = Rq.gens()
    Fq = Rq.fraction_field()
    J = matrix(Fq, [[j11, j12], [0, j22]])
    Iq = J.transpose() * J
    IIq = matrix(Fq, [[L2, M2], [M2, N2]])
    Ji = J.inverse()
    e1 = Ji * vector(Fq, [cc, ss])
    e2 = Ji * vector(Fq, [-ss, cc])
    Hq = (Iq.inverse() * IIq).trace()
    one = cc ** 2 + ss ** 2                  # = 1 for an orthonormal pair
    check(e1 * Iq * e1 == one and e2 * Iq * e2 == one and e1 * Iq * e2 == 0
          and e1 * IIq * e1 + e2 * IIq * e2 == one * Hq,
          '6.30: II(e_1, e_1) + II(e_2, e_2) = (c^2 + s^2) tr I^-1 II = H for '
          'every I-orthonormal pair e_1, e_2 (I = J^T J, generic J, II)')


# ---------------------------------------------------------------------------
# 6.19, 6.20: ruled surfaces.

def ruled():
    # r = rho(s) + u e(s) with arbitrary rho, e: r_uu = 0, so N = 0 and
    # K = -M^2/(EG - F^2) <= 0.
    rho = vector(SR, [function('p%d' % i)(s) for i in range(3)])
    e = vector(SR, [function('e%d' % i)(s) for i in range(3)])
    r = rho + u * e
    ru = vdiff(r, u)
    check(vzero(vdiff(ru, u)),
          '6.19: r_uu = 0 on a ruled surface, so N = 0, K = -M^2/(EG - F^2)')
    rs = vdiff(r, s)
    cc = cross(rs, ru)
    Mnum = vdiff(rs, u).dot_product(cc)      # M |[r_s, r_u]|
    de = vdiff(e, s)
    trip = matrix(SR, [de, vdiff(rho, s), e]).det()
    check(zero(Mnum - trip),
          '6.20: M |[r_s, r_u]| = <e\', rho\', e> does not depend on u')
    q2 = cc.dot_product(cc)
    top = cross(de, e).dot_product(cross(de, e))
    check(zero(q2.diff(u, 3)) and zero(q2.diff(u, 2) / 2 - top),
          '6.20: |[r_s, r_u]|^2 is quadratic in u with leading coefficient '
          '|[e\', e]|^2, so K = -<e\', rho\', e>^2/|[r_s, r_u]|^4 -> 0')

    # 6.19: z = x^3 y, ruled by the lines x = c (direction (0, 1, c^3)).
    f = x ** 3 * y
    c0, t0 = var('c0 t0', domain='real')
    check(zero(f.subs(x=c0, y=t0) - c0 ** 3 * t0),
          '6.19: z = x^3 y contains the lines (c, t, c^3 t)')
    fx, fy = f.diff(x), f.diff(y)
    K = (f.diff(x, 2) * f.diff(y, 2) - f.diff(x, y) ** 2) \
        / (1 + fx ** 2 + fy ** 2) ** 2
    check(zero(K + 9 * x ** 4 / (1 + 9 * x ** 4 * y ** 2 + x ** 6) ** 2),
          '6.19: K = -9x^4/(1 + 9x^4 y^2 + x^6)^2')
    check(zero(K.subs(x=0)) and bool(K.subs(x=1, y=0) < 0)
          and zero(K.subs(x=1, y=0) + QQ(9) / 4),
          '6.19: K = 0 on the ruling x = 0 and K(1, 0) = -9/4 < 0')
    both = (zero(K.subs(x=0, y=1)) and zero(K.subs(x=1, y=0))) or \
        (bool(K.subs(x=0, y=1) < 0) and bool(K.subs(x=1, y=0) < 0))
    refuted(both,
            '6.19 printed: either K = 0 everywhere or K < 0 everywhere')


# ---------------------------------------------------------------------------
# 6.22: the Weingarten formulas and the parallel surface on examples.

def weingarten_examples():
    f = function('f')(x, y)
    W = sqrt(1 + f.diff(x) ** 2 + f.diff(y) ** 2)
    r = vector(SR, [x, y, f])
    d = frame_data(r, x, y, W)
    n = d['n']
    I1 = matrix(SR, [[d['E'], d['F']], [d['F'], d['G']]])
    for var_, row in ((x, (d['L'], d['M'])), (y, (d['M'], d['N']))):
        bc = -I1.inverse() * vector(SR, row)
        check(vzero(vdiff(n, var_) - bc[0] * d['ru'] - bc[1] * d['rv']),
              '6.22: n_%s = b r_u + c r_v with (b, c) = -I^-1 (L or M, M or N)'
              ' for an arbitrary graph z = f(x, y)' % var_)

    # the parallel surface rho = r + a n of a concrete graph, directly
    aa = var('aa', domain='positive')
    g = x ** 2 + x * y + 2 * y ** 2 + x ** 3
    Wg = sqrt(1 + g.diff(x) ** 2 + g.diff(y) ** 2)
    r = vector(SR, [x, y, g])
    d = frame_data(r, x, y, Wg)
    K, H = KH(d)
    rho = r + aa * d['n']
    pt = {x: 0, y: 0}
    rx, ry = vdiff(rho, x), vdiff(rho, y)
    Es, Fs, Gs = (rx.dot_product(rx), rx.dot_product(ry), ry.dot_product(ry))
    Ls = vdiff(rx, x).dot_product(d['n'])
    Ms = vdiff(rx, y).dot_product(d['n'])
    Ns = vdiff(ry, y).dot_product(d['n'])
    val = lambda e: SR(e).subs(pt)
    q = 1 - aa * H + aa ** 2 * K
    check(zero(val(Es - ((1 - aa ** 2 * K) * d['E'] + aa * (aa * H - 2)
                         * d['L'])))
          and zero(val(Fs - ((1 - aa ** 2 * K) * d['F'] + aa * (aa * H - 2)
                             * d['M'])))
          and zero(val(Gs - ((1 - aa ** 2 * K) * d['G'] + aa * (aa * H - 2)
                             * d['N'])))
          and zero(val(Ls - (aa * K * d['E'] + (1 - aa * H) * d['L'])))
          and zero(val(Ms - (aa * K * d['F'] + (1 - aa * H) * d['M'])))
          and zero(val(Ns - (aa * K * d['G'] + (1 - aa * H) * d['N']))),
          '6.22: E*, ..., N* computed directly for z = x^2 + xy + 2y^2 + x^3 '
          'at the origin')
    pt = {x: 1, y: 2}
    check(zero_pos(val(Es - ((1 - aa ** 2 * K) * d['E'] + aa * (aa * H - 2)
                             * d['L'])))
          and zero_pos(val(Ms - (aa * K * d['F'] + (1 - aa * H) * d['M']))),
          '6.22: E*, M* for the same graph at (1, 2)')
    pt = {x: 0, y: 0}
    Ksd = (Ls * Ns - Ms ** 2) / (Es * Gs - Fs ** 2)
    check(zero(val(Ksd - K / q)),
          '6.24: K* = K/(1 - aH + a^2 K) directly at the origin')


# ---------------------------------------------------------------------------
# 6.33: two surfaces through a curve.

def intersecting():
    Ra = PolynomialRing(QQ, 'k,a,b,c')
    kk, aa, bb, cc = Ra.gens()
    l1 = kk * aa + kk * bb * cc
    l2 = kk * aa * cc + kk * bb
    lhs = l1 ** 2 + l2 ** 2 - 2 * l1 * l2 * cc
    mid = kk ** 2 * (aa ** 2 * (1 + cc ** 2 - 2 * cc ** 2)
                     + 2 * aa * bb * (2 * cc - (1 + cc ** 2) * cc)
                     + bb ** 2 * (1 + cc ** 2 - 2 * cc ** 2))
    check(lhs == mid
          and mid == kk ** 2 * (1 - cc ** 2) * (aa ** 2 + 2 * aa * bb * cc
                                               + bb ** 2),
          '6.33: lambda_1^2 + lambda_2^2 - 2 lambda_1 lambda_2 cos theta = '
          'k^2 sin^2 theta (a^2 + 2ab cos theta + b^2), the printed chain')
    check((l1 - l2).subs({cc: 1}) == 0 and lhs.subs({cc: 1}) == 0
          and lhs.subs({cc: -1}) == 0
          and (l1 + l2).subs({cc: -1}) == 0,
          '6.33: theta = 0 (lambda_1 = lambda_2) and theta = pi '
          '(lambda_1 = -lambda_2) give 0 = 0')
    # An example (ours): M1: z = -ka x^2 - mu y^2, M2: z = -ka x^2 - mu y^2
    # - sg x through the curve x = 0, z = -mu y^2, at the origin.
    ka, mu, sg = var('ka mu sg', domain='positive')
    tt = var('tt', domain='real')
    gam = vector(SR, [0, tt, -mu * tt ** 2])
    g2 = vdiff(vdiff(gam, tt), tt).subs(tt=0)
    kcur = sqrt(g2.dot_product(g2))          # |gamma''| at t = 0, |gamma'| = 1
    n1 = vector(SR, [0, 0, 1])
    n2 = vector(SR, [sg, 0, 1]) / sqrt(1 + sg ** 2)
    lam1, lam2 = g2.dot_product(n1), g2.dot_product(n2)
    cth = n1.dot_product(n2)
    check(zero_pos(kcur ** 2 * (1 - cth ** 2)
                   - (lam1 ** 2 + lam2 ** 2 - 2 * lam1 * lam2 * cth)),
          '6.33: the identity for two graphs through (0, t, -mu t^2)')


# ---------------------------------------------------------------------------
# 6.39: Delta r in isothermal coordinates.

def isothermal():
    X = [function('X%d' % i)(u, v) for i in range(3)]
    r = vector(SR, X)
    ru, rv = vdiff(r, u), vdiff(r, v)
    lap = vdiff(ru, u) + vdiff(rv, v)
    E, F, G = ru.dot_product(ru), ru.dot_product(rv), rv.dot_product(rv)
    check(zero(lap.dot_product(ru) - (E.diff(u) / 2 + F.diff(v)
                                      - G.diff(u) / 2))
          and zero(lap.dot_product(rv) - (F.diff(u) - E.diff(v) / 2
                                          + G.diff(v) / 2)),
          '6.39: <Delta r, r_u> = (E - G)_u/2 + F_v, <Delta r, r_v> = '
          'F_u + (G - E)_v/2: no tangential part when E = G, F = 0')
    Lam2, L, M, N = var('Lam2 L M N')
    H = (Lam2 * N + Lam2 * L - 0 * M) / (Lam2 ** 2)
    check(zero(H * Lam2 - (L + N)),
          '6.39: for E = G = Lambda^2, F = 0, H Lambda^2 = L + N = '
          '<Delta r, n>, so Delta r = H Lambda^2 n')
    # the unit sphere in isothermal coordinates
    r = vector(SR, [cos(v) / cosh(u), sin(v) / cosh(u), sinh(u) / cosh(u)])
    d = frame_data(r, u, v, 1 / cosh(u) ** 2)
    lap = d['ruu'] + d['rvv']
    K, H = KH(d)
    L2 = 1 / cosh(u) ** 2
    check(zero(d['E'] - L2) and zero(d['F']) and zero(d['G'] - L2)
          and zero(d['c'].dot_product(d['c']) - L2 ** 2),
          '6.39 example: the unit sphere (cos v/ch u, sin v/ch u, th u), '
          'Lambda^2 = 1/ch^2 u')
    check(vzero(d['n'] + r) and zero(H - 2) and vzero(lap - H * L2 * d['n']),
          '6.39 corrected: n = -r, H = 2, Delta r = H Lambda^2 n')
    refuted(vzero(lap + H * L2 * d['n']),
            '6.39 printed: Delta r = -H Lambda^2 n (the unit sphere)')
    Kn, Hn = KH(dict(d, L=-d['L'], M=-d['M'], N=-d['N']))
    check(zero(Hn + H) and zero(Kn - K),
          '6.39: replacing n by -n changes the sign of H, so H n and the '
          'sign of Delta r = H Lambda^2 n do not depend on the choice of n')


# ---------------------------------------------------------------------------
# 6.42: the family with K = 1/r.

def equal_curvature():
    C = var('C', domain='real')
    sg = var('sg', domain='positive')
    # w = C + 2r = -1/(1 + sg^2) runs over (-1, 0); then
    # sqrt(-(1 + w)/w) = sg and sqrt(-w(1 + w)) = sg/(1 + sg^2).
    w = -1 / (1 + sg ** 2)
    r = (w - C) / 2
    check(zero(-(1 + w) / w - sg ** 2)
          and zero(-w * (1 + w) - (sg / (1 + sg ** 2)) ** 2),
          '6.42: the substitution C + 2r = -1/(1 + s^2), s > 0')
    zc = (arctan(sg) - sg / (1 + sg ** 2)) / 2
    zr = zc.diff(sg) / r.diff(sg)
    check(zero(zr - sg) and zero(1 + zr ** 2 + 1 / w),
          '6.42 corrected: z = (arctg sqrt(-(1 + C + 2r)/(C + 2r)) - '
          'sqrt(-(C + 2r)(1 + C + 2r)))/2 has 1 + z\'^2 = -1/(C + 2r)')
    # printed: 1 + 2C + 2r in both roots; at C = -1/2, r = 1/10.
    rr = var('rr', domain='positive')
    Cp = -QQ(1) / 2
    ww = Cp + 2 * rr
    zp = (arctan(sqrt(-(1 + 2 * Cp + 2 * rr) / ww))
          - sqrt(-ww * (1 + 2 * Cp + 2 * rr))) / 2
    zpd = zp.diff(rr).subs(rr=QQ(1) / 10)
    target = (-(1 + Cp + 2 * rr) / ww).subs(rr=QQ(1) / 10)
    check(zero(target - QQ(7) / 3), 'arithmetic: -(1 + C + 2r)/(C + 2r) = 7/3')
    refuted(zero(zpd ** 2 - target),
            '6.42 printed: z with 1 + 2C + 2r (C = -1/2, r = 1/10)')
    # the metric -dr^2/(C + 2r) + r^2 dphi^2 and K = 1/r: with E(r), G = r^2
    # K = -(1/(2 sqrt(EG))) d/dr (G_r/sqrt(EG)); here sqrt(-w) = p > 0.
    p = var('p', domain='positive')
    rp = (-p ** 2 - C) / 2                    # r as a function of p
    ddr = lambda e: e.diff(p) / rp.diff(p)
    sqEG = rp / p                             # sqrt(E G) = r/sqrt(-w)
    K = -1 / (2 * sqEG) * ddr(2 * rp / sqEG)
    check(zero(K - 1 / rp), '6.42: K = 1/r for ds^2 = -dr^2/(C + 2r) + '
          'r^2 dphi^2')
    # |grad K|^2 = g^rr K_r^2 = -(C + 2r)/r^4 = -C K^4 - 2K^3
    gK2 = p ** 2 * ddr(1 / rp) ** 2
    Kv = 1 / rp
    check(zero(gK2 - (-C * Kv ** 4 - 2 * Kv ** 3)),
          '6.42: |grad K|^2 = -C K^4 - 2K^3: an isometry preserving K would '
          'preserve C, so different C give non-isometric surfaces')


# ---------------------------------------------------------------------------
# 6.48, 6.52: normal curvatures.

def normal_curvatures():
    for m in range(2, 13):
        Kc = CyclotomicField(4 * m)
        zeta = Kc.gen()                       # e^(2 pi i/(4m))
        Rc = PolynomialRing(Kc, 'c0,s0')
        c0, s0 = Rc.gens()
        tot = Rc(0)
        for j in range(m):
            # cos(j pi/m) and sin(j pi/m) in QQ(zeta), zeta^2 = e^(i pi/m)
            ej = zeta ** (2 * j)
            cj = (ej + ej ** -1) / 2
            sj = (ej - ej ** -1) / (2 * zeta ** m)     # zeta^m = i
            tot += (c0 * cj - s0 * sj) ** 2
        check(tot == Rc(QQ(m) / 2) * (c0 ** 2 + s0 ** 2),
              '6.48: sum_j cos^2(phi + j pi/m) = m/2 (m = %d), so '
              'k_1 + ... + k_m = (k1 + k2) m/2 = mH/2' % m)
    c1, s1 = var('c1 s1', domain='real')
    check(not zero(c1 ** 2 - (c1 ** 2 + s1 ** 2) / 2),
          '6.48: for m = 1 the "sum" is k(phi), not H/2 (m >= 2 is needed)')
    k1, k2, ph = var('k1 k2 ph', domain='real')
    check(zero(integrate(k1 * cos(ph) ** 2 + k2 * sin(ph) ** 2, ph, 0, 2 * pi)
               / pi - (k1 + k2)),
          '6.52: (1/pi) int_0^(2 pi) k(phi) d phi = k1 + k2 = H')


def normal_sections():
    """6.31, 6.32: no printed answers; the values are ours."""
    def kn(f, pt, du):
        r = vector(SR, [x, y, f])
        d = frame_data(r, x, y,
                       sqrt(1 + f.diff(x) ** 2 + f.diff(y) ** 2))
        I1 = matrix(SR, [[d['E'], d['F']], [d['F'], d['G']]]).subs(pt)
        II = matrix(SR, [[d['L'], d['M']], [d['M'], d['N']]]).subs(pt)
        du = vector(SR, du)
        return (du * II * du) / (du * I1 * du)

    # 6.31: z = x^2 at (2, 2, 4) along (x, x^2/2, x^2): tangent (1, 2, 4).
    check(zero_pos(kn(x ** 2, {x: 2, y: 2}, [1, 2]) - 2 / (21 * sqrt(17))),
          '6.31 (our value): k = 2/(21 sqrt 17) for n = (-f_x, -f_y, 1)/|.|')
    # 6.32: the corrected z = 2x^2 + 9y^2 and the printed z = 2z^2 + 9y^2
    # (an elliptic cylinder; its branch through 0 is
    # z = (1 - sqrt(1 - 72 y^2))/4), at 0 in the direction (1, 1).
    zpr = (1 - sqrt(1 - 72 * y ** 2)) / 4
    check(zero_pos(2 * zpr ** 2 + 9 * y ** 2 - zpr),
          '6.32: (1 - sqrt(1 - 72 y^2))/4 solves z = 2z^2 + 9y^2')
    check(zero(kn(2 * x ** 2 + 9 * y ** 2, {x: 0, y: 0}, [1, 1]) - 11)
          and zero(kn(zpr + 0 * x, {x: 0, y: 0}, [1, 1]) - 9),
          '6.32 (our values): k = 11 for z = 2x^2 + 9y^2; the printed '
          'z = 2z^2 + 9y^2 would give 9')


def main():
    second_forms()
    revolution()
    tangent_developable()
    graphs_and_implicit()
    explicit_surfaces()
    form_identities()
    ruled()
    weingarten_examples()
    intersecting()
    isothermal()
    equal_curvature()
    normal_curvatures()
    normal_sections()
    print('ok section-06: %d checks' % COUNT[0])


if __name__ == '__main__':
    main()
