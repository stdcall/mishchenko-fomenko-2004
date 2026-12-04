r"""Exact checks of Section 11 "Geodesics on two-dimensional surfaces" (Sage).

Run: sage -python checks/sage/section-11.py (plain asserts; do not use -O).
The last line of the output is "ok section-11: N checks".

Book: A. S. Mishchenko, Yu. P. Solov'ev, A. T. Fomenko, Sbornik zadach po
differentsial'noi geometrii i topologii, 2nd ed., Fizmatlit, Moscow, 2004,
Section 11 (problems pp. 74-80, answers pp. 300-302).  Pages are the
printed pages.  The expected values are the book's: formulas written below
as literals read off the printed page; our Typst source is not parsed.
Where the book is wrong, the printed reading is kept as a refuted check
(function `refuted`: the printed reading must fail) next to the corrected
one.  Items a), b), ... of a problem are the book's lettered items in order.
Symbolic checks use the symbolic ring with arbitrary functions or symbolic
jets at a point; no floating point is used.

Conventions.  Gamma^k_ij as in Section 10.  A curve on which the second
coordinate is a function y(x) of the first is a geodesic (after
reparametrization) iff y'' + Gamma^2(w, w) - y' Gamma^1(w, w) = 0 with
w = (1, y'), Gamma^k(w, w) = Gamma^k_ij w^i w^j (the elimination of the
second derivative of the parameter).  Geodesic curvature is defined up to
sign by the orientation: values are compared through their squares,
k_g^2 |r'|^6 |m|^2 = (m, r', r'')^2 with an unnormalized normal m, or
k_g^2 |x'|^6 = g (x'^1 (x''^2 + Gamma^2) - x'^2 (x''^1 + Gamma^1))^2 with
g = det(g_ij) in intrinsic terms.

What is checked:

  * 11.7 (p. 300): for a graph z = F(x, y) and a curve (x(t), y(t)),
    with arbitrary 2-jets of F and of the curve at a point, the triple
    product (r_x x r_y, r', r'') equals g (x'(y'' + Gamma^2) -
    y'(x'' + Gamma^1)) there, so |(m, r', r'')| with the unit normal m and
    natural parameter is the geodesic curvature; the printed chain
    <v x m, v'> = -<m x r', r''>;
  * 11.16 (pp. 300-301): the printed m, the expansion of the determinant,
    phi' phi'' + f' f'' = 0 for a unit-speed directrix, v = c_1 u + c_2
    satisfies the geodesic equation, cos theta = c_1/sqrt(1 + c_1^2);
  * 11.18, 11.19 (p. 301): the printed geodesics of the cone
    x^2 + y^2 = z^2 (metric 2 dz^2 + z^2 dv^2) and of a cone u rho(v) with
    |rho| = |rho'| = 1 (metric du^2 + u^2 dv^2);
  * 11.20 (p. 76; the answer on p. 301 gives no value): on the development
    a line r = d/sin(theta - theta_a) returns to the same point of a
    generatrix after the angle k alpha iff it meets the generatrix at the
    angle (pi - k alpha)/2, which needs k alpha < pi; k = 1 is the printed
    (pi - alpha)/2; for alpha < pi/2 also k = 2 is possible, so the printed
    uniqueness for all alpha < pi is refuted (alpha = pi/3) and the
    corrected range is pi/2 <= alpha < pi (sample values of alpha; the
    general case is the inequality k alpha < pi);
  * 11.21 (p. 76): on v(du^2 + dv^2) the parabolas (u - c)^2 = 4a(v - a)
    are geodesics;
  * 11.22 (p. 301): v' = C/sqrt((u^2 + h^2)(u^2 + h^2 - C^2)) satisfies the
    geodesic equation of du^2 + (u^2 + h^2) dv^2 (the helicoid, 10.21);
  * 11.23 (pp. 301-302): the printed Christoffel symbols of
    (phi(u) + psi(v))(du^2 + dv^2); the two printed equations are the two
    geodesic equations with u taken as an affine parameter; their printed
    combination is the correct equation for v(u); multiplied by
    -v'/(1 + v'^2)^2 it equals d/du((psi - phi v'^2)/(1 + v'^2)) (so the
    two are equivalent where v' != 0); the first integral gives the printed
    equation of the problem; on u(du^2 + dv^2) the geodesic
    v = 2 sqrt(u - 1) violates the second printed equation, and the two
    printed equations together have no solution (so they are not the
    equations of the geodesics; the result is not affected);
  * 11.25 (p. 77): v = pi is a geodesic of (u^2 + cos v + 2)(du^2 + dv^2);
  * 11.26 (pp. 77, 302): x^2 (d phi^2 + d tau^2) with tau' =
    sqrt(x'^2 + z'^2)/x is the metric of the surface (rho = x is the
    distance to the axis), the printed geodesic equations for the corrected
    metric rho^2 (d phi^2 + d tau^2); with the printed rho (d phi^2 +
    d tau^2) the coefficient 2 rho'/rho is refuted;
  * 11.27, 11.28 (p. 77): the radius of geodesic curvature of a parallel is
    the tangent segment of the meridian to the axis; G phi' is constant
    along a geodesic (Clairaut);
  * 11.30 (p. 77): the printed parametrization lies on
    16 a^2 (x^2 + y^2) = z^2 (2a^2 - z^2); the metric is
    (a^2/16)((2 + sin u)^2 du^2 + cos^2 u dv^2); by Clairaut
    dv/du = c(2 + sin u)/(cos u sqrt(cos^2 u - c^2)); between the turning
    points v grows by exactly 2 pi (an exact antiderivative after
    w = sin u, the odd part integrating to 0), so every geodesic other than
    a meridian closes after one oscillation of u;
  * 11.35 (p. 302): a/(a^2 + h^2) on the helicoid and 0 on the cylinder;
  * 11.36, 11.37 (p. 302): sh v/(sqrt 2 ch^2 v) and 1;
  * 11.39 (p. 78): for an arbitrary surface (a graph with arbitrary 3-jet
    at a point) and an arbitrary direction the Frenet torsion of the
    geodesic equals the formula with the corrected denominator
    sqrt(EG - F^2)(E du^2 + 2F du dv + G dv^2); on the cylinder
    (a cos u, a sin u, v) the helix u = t, v = ct has torsion c/(a^2 + c^2)
    and the printed denominator (EG - F^2)(...) is refuted at a = 2;
  * 11.40 (p. 302): 0 for meridians, f'/(f sqrt(1 + f'^2)) for parallels
    (arbitrary f);
  * 11.41 (p. 302): for arbitrary E(u, v), G(u, v) the lines v = const
    have (1/sqrt(EG)) d sqrt(E)/dv and the lines u = const the corrected
    (1/sqrt(EG)) d sqrt(G)/du; the printed d sqrt(G)/dv refuted in polar
    coordinates;
  * 11.45 b) (p. 79): the corrected rectangle (0, 0), (2, 0), (0, 1),
    (2, 1) (the printed (1, 0) refuted: three collinear points) and the
    parallelogram give the lattices Z(2, 0) + Z(0, 1) and
    Z(2, 0) + Z(1, 1); their reduced Gram forms x^2 + 4y^2 and
    2x^2 + 2y^2 differ, so the lattices are not congruent and the flat
    tori are not isometric.

Not checked: 11.20 beyond the development computation, 11.29 (hint),
11.1-11.6, 11.8-11.15, 11.17, 11.24, 11.31-11.34, 11.38, 11.42-11.44,
11.45 a), c), d), 11.46-11.55 (proofs, qualitative problems or no printed
answers).  That isometric flat tori have congruent lattices (11.45 b)) is
the standard lifting argument, used, not checked.

What these checks do NOT establish.  Identities with arbitrary functions
or jets hold wherever the written expressions are defined; the closedness
of the geodesics in 11.30 rests on Clairaut's relation and the exact value
of one definite integral, the oscillation of u between the turning points
is not checked.  Nothing here compares our text with the printed book.
"""
from sage.all import (
    QQ, SR, BinaryQF, arctan, assume, cos, cosh, function, matrix, pi, sin,
    sinh, sqrt, var, vector,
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
    e = SR(e)
    s = e.simplify_full()
    if bool(s == 0):
        return True
    if bool(s.trig_reduce().simplify_full() == 0):
        return True
    return bool(e.exponentialize().simplify_full() == 0)


def christoffel(g, X):
    n = len(X)
    gi = g.inverse()
    return [[[sum(gi[k, l] * (g[l, j].diff(X[i]) + g[l, i].diff(X[j])
                              - g[i, j].diff(X[l])) / 2 for l in range(n))
              for j in range(n)] for i in range(n)] for k in range(n)]


def gq(G, k, w):
    return sum(G[k][i][j] * w[i] * w[j] for i in range(2) for j in range(2))


def pregeodesic(g, X, y, yp, ypp):
    """Residual of y'' + Gamma^2(w, w) - y' Gamma^1(w, w), w = (1, y'), on
    the curve X[1] = y(X[0]); y, yp, ypp are expressions in X[0]."""
    G = christoffel(g, X)
    w = (1, yp)
    r = ypp + gq(G, 1, w) - yp * gq(G, 0, w)
    return SR(r).subs({X[1]: y})


def cross(p, q):
    return vector([p[1] * q[2] - p[2] * q[1], p[2] * q[0] - p[0] * q[2],
                   p[0] * q[1] - p[1] * q[0]])


def det3(a, b, c):
    return matrix([list(a), list(b), list(c)]).det()


def metric_of(r, X):
    J = [r.diff(x) for x in X]
    return matrix(SR, [[J[i] * J[j] for j in range(len(X))]
                       for i in range(len(X))])


def kg_square_is(r, X, curve, t, k, label):
    """(m, c', c'')^2 = k^2 |c'|^6 |m|^2 on the curve c(t) = r(X(t)),
    m = r_1 x r_2 (not normalized)."""
    m = cross(r.diff(X[0]), r.diff(X[1])).subs(
        {X[0]: curve[0], X[1]: curve[1]})
    c = r.subs({X[0]: curve[0], X[1]: curve[1]})
    c1, c2 = c.diff(t), c.diff(t, 2)
    lhs = det3(m, c1, c2)**2
    rhs = k**2 * (c1 * c1)**3 * (m * m)
    check(zero(lhs - rhs), label)


def kg_intrinsic(g, X, curve, t):
    """g (x'(y'' + Gamma^2) - y'(x'' + Gamma^1))^2 and |x'|^6."""
    G = christoffel(g, X)
    sub = {X[0]: curve[0], X[1]: curve[1]}
    d1 = [SR(c).diff(t) for c in curve]
    d2 = [SR(c).diff(t, 2) for c in curve]
    a1 = d2[0] + SR(gq(G, 0, d1)).subs(sub)
    a2 = d2[1] + SR(gq(G, 1, d1)).subs(sub)
    gg = g.subs(sub)
    num = gg.det() * (d1[0] * a2 - d1[1] * a1)**2
    speed2 = sum(gg[i, j] * d1[i] * d1[j] for i in range(2)
                 for j in range(2))
    return num, speed2**3


def geodesic_curvature_formula():
    """11.7 on an arbitrary graph and an arbitrary curve.  The identity is
    pointwise in the 2-jets of F and of the curve, so it is checked at the
    origin for arbitrary 2-jets (symbolic coefficients)."""
    x, y, t = var('x y t')
    f10, f01, f20, f11, f02, p, q, p2, q2 = var(
        'f10 f01 f20 f11 f02 p q p2 q2')
    F = f10 * x + f01 * y + (f20 * x**2 + 2 * f11 * x * y + f02 * y**2) / 2
    r = vector([x, y, F])
    xt, yt = p * t + p2 * t**2 / 2, q * t + q2 * t**2 / 2
    sub = {x: xt, y: yt}
    m = cross(r.diff(x), r.diff(y)).subs(sub)
    c = r.subs(sub)
    c1, c2 = c.diff(t), c.diff(t, 2)
    g = metric_of(r, [x, y])
    G = christoffel(g, [x, y])
    d1 = [xt.diff(t), yt.diff(t)]
    d2 = [xt.diff(t, 2), yt.diff(t, 2)]
    a1 = d2[0] + SR(gq(G, 0, d1)).subs(sub)
    a2 = d2[1] + SR(gq(G, 1, d1)).subs(sub)
    check(zero((det3(m, c1, c2) - g.det().subs(sub)
                * (d1[0] * a2 - d1[1] * a1)).subs(t=0)),
          '11.7: (r_x x r_y, r\', r\'\') = g (x\'(y\'\' + G^2) - y\'(...))')
    # the printed chain: <v x m, v'> = -<m x r', r''> for v = r'
    check(zero(cross(c1, m) * c2 + cross(m, c1) * c2),
          '11.7: <v x m, v\'> = -<m x r\', r\'\'>')


def cylinder_geodesics():
    """11.16."""
    u, c1, c2 = var('u c_1 c_2')
    kap = function('kappa')(u)
    # a unit-speed directrix: f' = cos kappa, phi' = sin kappa
    fp, pp = cos(kap), sin(kap)
    fpp, ppp = fp.diff(u), pp.diff(u)
    vfun = function('v')(u)
    vp, vpp = vfun.diff(u), vfun.diff(u, 2)
    M = matrix(SR, [[pp, -fp, 0], [fp, pp, vp], [fpp, ppp, vpp]])
    check(zero(M.det() - ((pp**2 + fp**2) * vpp - (pp * ppp + fp * fpp) * vp)),
          '11.16: the determinant expansion')
    check(zero(pp * ppp + fp * fpp), '11.16: phi\' phi\'\' + f\' f\'\' = 0')
    m = cross(vector([fp, pp, 0]), vector([0, 0, 1]))
    check(zero(m[0] - pp) and zero(m[1] + fp) and zero(m[2]),
          '11.16: m = phi\' e_1 - f\' e_2')
    # the metric is du^2 + dv^2: v = c_1 u + c_2 is a geodesic
    g = matrix(SR, [[fp**2 + pp**2, 0], [0, 1]])
    vv = var('vv')
    check(zero(pregeodesic(g, [u, vv], c1 * u + c2, c1, 0)),
          '11.16: v = c_1 u + c_2')
    rho_u = vector([fp, pp, c1])
    check(zero(rho_u * rho_u - (1 + c1**2)) and zero(rho_u[2] - c1),
          '11.16: cos theta = c_1/sqrt(1 + c_1^2)')


def cone_geodesics():
    """11.18, 11.19, 11.20."""
    v, z, C, C1 = var('v z C C_1')
    # 11.18: (z cos v, z sin v, z), coordinates (v, z): z = z(v)
    r = vector([z * cos(v), z * sin(v), z])
    g = metric_of(r, [v, z])
    check(zero(g[0, 0] - z**2) and zero(g[0, 1]) and zero(g[1, 1] - 2),
          '11.18: the metric 2 dz^2 + z^2 dv^2')
    for sgn in (1, -1):
        zz = C / sin((C1 + sgn * v) / sqrt(2))
        check(zero(pregeodesic(g, [v, z], zz, zz.diff(v), zz.diff(v, 2))),
              '11.18: z = C/sin((C_1 %s v)/sqrt 2)' % ('+-'[sgn < 0]))
    # 11.19: r = u rho(v), |rho| = |rho'| = 1, so E = 1, F = 0, G = u^2
    u = var('u')
    g = matrix(SR, [[u**2, 0], [0, 1]])   # coordinates (v, u)
    uu = C1 / sin(C - v)
    check(zero(pregeodesic(g, [v, u], uu, uu.diff(v), uu.diff(v, 2))),
          '11.19: u = C_1/sin(C - v)')
    # 11.20: development; line r = d/sin(theta - theta_a); the points at
    # polar angles theta and theta + k alpha have equal r iff
    # sin(s) = sin(s + k alpha), s = theta - theta_a in (0, pi - k alpha)
    s, al = var('s alpha')
    for k in (1, 2):
        ka = k * al
        check(zero(sin(s) - sin(s + ka) + 2 * cos(s + ka / 2) * sin(ka / 2)),
              '11.20: sin s - sin(s + k alpha) = -2 cos(s + k alpha/2) '
              'sin(k alpha/2), k = %d' % k)
        s0 = (pi - ka) / 2
        check(zero(cos(s0 + ka / 2)),
              '11.20: s = (pi - k alpha)/2, k = %d' % k)

    # the loop after k turns exists iff 0 < s0 and s0 + k alpha < pi, i.e.
    # iff k alpha < pi: for alpha = pi/3 there are two loops (k = 1, 2)
    def loops(a):
        return [k for k in range(1, 10)
                if 0 < (pi - k * a) / 2 and (pi - k * a) / 2 + k * a < pi]

    refuted(loops(pi / 3) == [1],
            '11.20: printed: one loop for every alpha < pi (alpha = pi/3)')
    check(all(loops(a) == [1] for a in (pi / 2, 2 * pi / 3, 3 * pi / 4,
                                        99 * pi / 100)),
          '11.20: corrected: one loop for pi/2 <= alpha < pi (samples)')
    check(loops(pi) == [] and loops(3 * pi / 2) == [],
          '11.20: no loops for alpha >= pi (samples)')
    # the angle with the generatrix at s is s (tan psi = r/(dr/dtheta))
    rr = 1 / sin(s)
    check(zero(rr / rr.diff(s) + sin(s) / cos(s)),
          '11.20: |tan psi| = tan s on the line r = d/sin s')


def parabolas_and_helicoid():
    """11.21, 11.22, 11.25."""
    u, v, a, c, h, C = var('u v a c h C')
    assume(a > 0)
    g = matrix(SR, [[v, 0], [0, v]])
    vv = a + (u - c)**2 / (4 * a)
    check(zero(pregeodesic(g, [u, v], vv, vv.diff(u), vv.diff(u, 2))),
          '11.21: (u - c)^2 = 4a(v - a)')
    g = matrix(SR, [[1, 0], [0, u**2 + h**2]])
    vp = C / sqrt((u**2 + h**2) * (u**2 + h**2 - C**2))
    check(zero(pregeodesic(g, [u, v], 0, vp, vp.diff(u))),
          '11.22: v\' = C/sqrt((u^2 + h^2)(u^2 + h^2 - C^2))')
    lam = u**2 + cos(v) + 2
    G = christoffel(matrix(SR, [[lam, 0], [0, lam]]), [u, v])
    check(zero(G[1][0][0].subs(v=pi)), '11.25: Gamma^2_11 = 0 on v = pi')
    check(zero(pregeodesic(matrix(SR, [[lam, 0], [0, lam]]), [u, v], pi,
                           0, 0)), '11.25: v = pi is a geodesic')


def liouville():
    """11.23."""
    u, v, a = var('u v a')
    ph, ps = function('phi')(u), function('psi')(v)
    phu, psv = ph.diff(u), ps.diff(v)
    lam = ph + ps
    G = christoffel(matrix(SR, [[lam, 0], [0, lam]]), [u, v])
    printed = {(0, 0, 0): phu / (2 * lam), (0, 0, 1): psv / (2 * lam),
               (0, 1, 1): -phu / (2 * lam), (1, 0, 0): -psv / (2 * lam),
               (1, 0, 1): phu / (2 * lam), (1, 1, 1): psv / (2 * lam)}
    for (k, i, j), val in printed.items():
        check(zero(G[k][i][j] - val) and zero(G[k][j][i] - val),
              '11.23: Gamma^%d_%d%d' % (k + 1, i + 1, j + 1))
    p, q = var('p q')   # p = v', q = v''
    w = (1, p)
    # u affine: u'' = 0 gives Gamma^1(w, w) = 0 and v'' + Gamma^2(w, w) = 0
    eq1 = 2 * (ps + ph) * q - (psv - 2 * phu * p - psv * p**2)
    eq2 = phu + 2 * psv * p - phu * p**2
    check(zero(eq1 - 2 * lam * (q + gq(G, 1, w))),
          '11.23: printed first equation = v\'\' + Gamma^2(w, w) = 0')
    check(zero(eq2 - 2 * lam * gq(G, 0, w)),
          '11.23: printed second equation = Gamma^1(w, w) = 0')
    comb = 2 * (ps + ph) * q - (psv - phu * p + psv * p**2 - phu * p**3)
    check(zero(comb - (eq1 - p * eq2)),
          '11.23: the printed combination (second times v\' added)')
    check(zero(comb - 2 * lam * (q + gq(G, 1, w) - p * gq(G, 0, w))),
          '11.23: the combination is the geodesic equation of v(u)')
    # d/du((psi - phi v'^2)/(1 + v'^2)) along v(u)
    vf = function('vf')(u)
    psi_on = ps.subs(v=vf)
    Q = (psi_on - ph * vf.diff(u)**2) / (1 + vf.diff(u)**2)
    dQ = Q.diff(u)
    pv, qv = vf.diff(u), vf.diff(u, 2)
    comb_on = comb.subs(v=vf).subs({p: pv, q: qv})
    check(zero(dQ + pv * comb_on / (1 + pv**2)**2),
          '11.23: dQ/du = -v\' (combined equation)/(1 + v\'^2)^2')
    # the first integral Q = a gives v'^2 = (psi - a)/(phi + a)
    p2 = (ps - a) / (ph + a)
    check(zero((ps - ph * p2) / (1 + p2) - a),
          '11.23: Q = a for du/sqrt(phi + a) = dv/sqrt(psi - a)')
    # counterexample to the separate equations: phi = u, psi = 0
    lam0 = u
    g0 = matrix(SR, [[lam0, 0], [0, lam0]])
    vv = 2 * sqrt(u - 1)
    assume(u > 1)
    check(zero(pregeodesic(g0, [u, v], vv, vv.diff(u), vv.diff(u, 2))),
          '11.23: v = 2 sqrt(u - 1) is a geodesic of u(du^2 + dv^2)')
    e2 = 1 - vv.diff(u)**2      # second printed equation, phi = u, psi = 0
    refuted(zero(e2), '11.23: printed second equation along this geodesic')
    # the two printed equations together: the second gives v' = +-1, so
    # v'' = 0, and then the first, 2u v'' = -2v', fails
    # (phi = u, psi = 0: phi' = 1, psi' = 0 in eq1 and eq2)
    e1 = 2 * u * q - (0 - 2 * 1 * p - 0 * p**2)
    check(all(zero((1 - p**2).subs(p=sg)) for sg in (1, -1)),
          '11.23: the second printed equation gives v\' = +-1')
    refuted(any(zero(e1.subs(p=sg, q=0)) for sg in (1, -1)),
            '11.23: printed system (solutions with v\' = +-1, v\'\' = 0)')


def revolution():
    """11.26, 11.27, 11.28, 11.40."""
    t, ph, tau = var('t phi tau')
    x, z = function('x')(t), function('z')(t)
    r = vector([x * cos(ph), x * sin(ph), z])
    g = metric_of(r, [t, ph])
    taup = sqrt(x.diff(t)**2 + z.diff(t)**2) / x
    # ds^2 = E dt^2 + x^2 dphi^2 = x^2 (dphi^2 + dtau^2), dtau = taup dt
    check(zero(g[0, 0] - x**2 * taup**2) and zero(g[0, 1])
          and zero(g[1, 1] - x**2),
          '11.26: x^2 (dphi^2 + dtau^2), rho = x')
    rho = function('rho')(tau)
    Gm = christoffel(matrix(SR, [[rho**2, 0], [0, rho**2]]), [ph, tau])
    rp = rho.diff(tau)
    check(zero(2 * Gm[0][0][1] - 2 * rp / rho) and zero(Gm[0][0][0])
          and zero(Gm[0][1][1]),
          '11.26: phi\'\' + 2 rho\'/rho phi\' tau\' = 0')
    check(zero(Gm[1][1][1] - rp / rho) and zero(Gm[1][0][0] + rp / rho)
          and zero(Gm[1][0][1]),
          '11.26: tau\'\' + rho\'/rho (tau\'^2 - phi\'^2) = 0')
    Gp = christoffel(matrix(SR, [[rho, 0], [0, rho]]), [ph, tau])
    refuted(zero(2 * Gp[0][0][1] - 2 * rp / rho),
            '11.26: printed metric rho (dphi^2 + dtau^2)')
    # 11.27: k_g of a parallel: G_t/(2 G sqrt E); radius x sqrt E/x'
    E = g[0, 0]
    kg2 = g[1, 1].diff(t)**2 / (4 * g[1, 1]**2 * E)
    s = var('s')
    # a parallel t = t0, phi = s: x' = (0, 1), x'' = 0
    t0 = var('t0')
    gg = g.subs(t=t0)
    G = christoffel(g, [t, ph])
    a1 = SR(gq(G, 0, (0, 1))).subs(t=t0)
    kg2_int = gg.det() * a1**2 / gg[1, 1]**3
    check(zero(kg2_int - kg2.subs(t=t0)), '11.27: k_g^2 of a parallel')
    lam = -x / x.diff(t)       # x + lam x' = 0: the tangent meets the axis
    seg2 = lam**2 * (x.diff(t)**2 + z.diff(t)**2)
    check(zero(seg2 * kg2 - 1), '11.27: R_g = tangent segment to the axis')
    # 11.28: G phi' is constant along a geodesic
    ts, ps_ = function('ts')(s), function('ps')(s)
    Gs = [[[SR(G[k][i][j]).subs(t=ts) for j in range(2)] for i in range(2)]
          for k in range(2)]
    phdd = -sum(Gs[1][i][j] * [ts.diff(s), ps_.diff(s)][i]
                * [ts.diff(s), ps_.diff(s)][j] for i in range(2)
                for j in range(2))
    expr = (g[1, 1].subs(t=ts) * ps_.diff(s)).diff(s)
    expr = expr.subs({ps_.diff(s, 2): phdd})
    check(zero(expr), '11.28: d/ds (G phi\') = 0 along geodesics')
    # 11.40: (f(u) cos v, f(u) sin v, u)
    u, v = var('u v')
    f = function('f')(u)
    rr = vector([f * cos(v), f * sin(v), u])
    u0 = var('u0')
    fp0 = f.diff(u).subs(u=u0)
    kpar = fp0 / (f.subs(u=u0) * sqrt(1 + fp0**2))
    kg_square_is(rr, [u, v], [u0, t], t, kpar,
                 '11.40: parallels f\'/(f sqrt(1 + f\'^2))')
    v0 = var('v0')
    kg_square_is(rr, [u, v], [t, v0], t, 0, '11.40: meridians 0')


def tannery_pear():
    """11.30."""
    u, v, a, c, w = var('u v a c w')
    assume(a > 0)
    rad = a / 4 * cos(u)
    z = a * (sin(u / 2) - cos(u / 2))
    check(zero(16 * a**2 * rad**2 - z**2 * (2 * a**2 - z**2)),
          '11.30: the parametrization lies on the surface')
    r = vector([rad * cos(v), rad * sin(v), z])
    g = metric_of(r, [u, v])
    check(zero(g[0, 0] - a**2 / 16 * (2 + sin(u))**2) and zero(g[0, 1])
          and zero(g[1, 1] - a**2 / 16 * cos(u)**2),
          '11.30: (a^2/16)((2 + sin u)^2 du^2 + cos^2 u dv^2)')
    # Clairaut: sqrt(G) sin(angle with the meridian) = (a/4) c, i.e.
    # G v' = (a/4) c |r'| gives dv/du = c sqrt(E)/(sqrt G sqrt(G/(a^2/16)
    # - c^2)) = c (2 + sin u)/(cos u sqrt(cos^2 u - c^2))
    vp = c * (2 + sin(u)) / (cos(u) * sqrt(cos(u)**2 - c**2))
    E, G = g[0, 0], g[1, 1]
    # sin(angle) = sqrt(G) v'/sqrt(E + G v'^2): equals c/cos u
    check(zero(G * vp**2 / (E + G * vp**2) - c**2 / cos(u)**2),
          '11.30: Clairaut cos u sin(angle) = c')
    check(zero(pregeodesic(matrix(SR, [[E, 0], [0, G]]), [u, v], 0, vp,
                           vp.diff(u))),
          '11.30: this v(u) satisfies the geodesic equation')
    # with w = sin u: the even part 2c dw/((1 - w^2) sqrt(k^2 - w^2)),
    # k^2 = 1 - c^2; the odd part c w dw/(...) integrates to 0 over (-k, k)
    k = var('k')
    assume(k > 0, k < 1, c > 0, w > -k, w < k)
    even = c / ((1 - w**2) * sqrt(k**2 - w**2))
    odd = c * w / ((1 - w**2) * sqrt(k**2 - w**2))
    # dv = (dv/du) dw/cos u; with cos^2 u = 1 - w^2, sin u = w:
    integrand = c * (2 + w) / ((1 - w**2) * sqrt(1 - w**2 - c**2))
    check(zero(vp / cos(u) - integrand.subs(w=sin(u))),
          '11.30: dv/dw = (dv/du)/cos u at w = sin u')
    check(zero(integrand.subs(c=sqrt(1 - k**2)) - (2 * even + odd).subs(
        c=sqrt(1 - k**2))), '11.30: dv = (2 even + odd) dw')
    check(zero(odd.subs(w=-w) + odd), '11.30: the odd part is odd')
    F = arctan(c * w / sqrt(k**2 - w**2))
    check(zero((F.diff(w) - even).subs(c=sqrt(1 - k**2))),
          '11.30: d/dw arctan(c w/sqrt(k^2 - w^2)) = c/((1 - w^2) '
          'sqrt(k^2 - w^2))')
    # F -> +-pi/2 at w -> +-k, so int_(-k)^k even dw = pi and the growth
    # of v between the turning points is 2 pi
    check(bool(F.subs(c=sqrt(1 - k**2)).limit(w=k, dir='-') == pi / 2)
          and bool(F.subs(c=sqrt(1 - k**2)).limit(w=-k, dir='+') == -pi / 2),
          '11.30: F(k-) = pi/2, F(-k+) = -pi/2; Delta v = 2 pi')


def curvature_values():
    """11.35, 11.36, 11.37, 11.41."""
    u, v, t, a, h = var('u v t a h')
    assume(a > 0, h > 0)
    hel = vector([u * cos(v), u * sin(v), h * v])
    kg_square_is(hel, [u, v], [a, t], t, a / (a**2 + h**2),
                 '11.35 a): a/(a^2 + h^2) on the helicoid')
    cyl = vector([a * cos(v), a * sin(v), u])
    kg_square_is(cyl, [u, v], [h * t, t], t, 0, '11.35 b): 0 on the cylinder')
    hel1 = vector([u * cos(v), u * sin(v), v])
    kg_square_is(hel1, [u, v], [sinh(t), t], t,
                 sinh(t) / (sqrt(2) * cosh(t)**2),
                 '11.36: sh v/(sqrt 2 ch^2 v)')
    from sage.all import log
    g = matrix(SR, [[1, 0], [0, cosh(u)**2]])
    num, den = kg_intrinsic(g, [u, v], [t, log(cosh(t))], t)
    check(zero(num - den), '11.37: k_g = 1 on v = ln ch u')
    # 11.41
    E, G = function('E')(u, v), function('G')(u, v)
    g = matrix(SR, [[E, 0], [0, G]])
    u0, v0 = var('u0 v0')
    num, den = kg_intrinsic(g, [u, v], [t, v0], t)
    k1 = (sqrt(E).diff(v) / sqrt(E * G)).subs({u: t, v: v0})
    check(zero(num - k1**2 * den), '11.41: lines v = const')
    num, den = kg_intrinsic(g, [u, v], [u0, t], t)
    k2 = (sqrt(G).diff(u) / sqrt(E * G)).subs({u: u0, v: t})
    check(zero(num - k2**2 * den), '11.41: lines u = const, d sqrt(G)/du')
    # printed d sqrt(G)/dv: polar coordinates E = 1, G = u^2, circle u = 2
    gp = matrix(SR, [[1, 0], [0, u**2]])
    num, den = kg_intrinsic(gp, [u, v], [2, t], t)
    kp = (sqrt(u**2).diff(v) / sqrt(u**2)).subs(u=2)
    check(zero(num - den / 4), '11.41: the circle of radius 2 has k_g = 1/2')
    refuted(zero(num - kp**2 * den), '11.41: printed d sqrt(G)/dv')


def geodesic_torsion():
    """11.39: torsion of a geodesic."""
    x, y, s, p, q = var('x y s p q')
    names = ['f10', 'f01', 'f20', 'f11', 'f02', 'f30', 'f21', 'f12', 'f03']
    f10, f01, f20, f11, f02, f30, f21, f12, f03 = var(' '.join(names))
    F = (f10 * x + f01 * y + (f20 * x**2 + 2 * f11 * x * y + f02 * y**2) / 2
         + (f30 * x**3 + 3 * f21 * x**2 * y + 3 * f12 * x * y**2
            + f03 * y**3) / 6)
    r = vector([x, y, F])
    g = metric_of(r, [x, y])
    G = christoffel(g, [x, y])
    at0 = {x: 0, y: 0}
    w = [p, q]
    G0 = [[[SR(G[k][i][j]).subs(at0) for j in range(2)] for i in range(2)]
          for k in range(2)]
    dG0 = [[[[SR(G[k][i][j]).diff([x, y][l]).subs(at0) for l in range(2)]
             for j in range(2)] for i in range(2)] for k in range(2)]
    x2 = [-sum(G0[k][i][j] * w[i] * w[j] for i in range(2) for j in range(2))
          for k in range(2)]
    x3 = [-sum(dG0[k][i][j][l] * w[l] * w[i] * w[j] for i in range(2)
               for j in range(2) for l in range(2))
          - 2 * sum(G0[k][i][j] * x2[i] * w[j] for i in range(2)
                    for j in range(2)) for k in range(2)]
    cx = p * s + x2[0] * s**2 / 2 + x3[0] * s**3 / 6
    cy = q * s + x2[1] * s**2 / 2 + x3[1] * s**3 / 6
    c = r.subs({x: cx, y: cy})
    d1, d2, d3 = [c.diff(s, k).subs(s=0) for k in (1, 2, 3)]
    b = cross(d1, d2)
    torsion = det3(d1, d2, d3) / (b * b)
    E, Fm, Gm = [SR(e).subs(at0) for e in (g[0, 0], g[0, 1], g[1, 1])]
    mt = cross(r.diff(x), r.diff(y))
    Lt, Mt, Nt = [SR(r.diff(a).diff(b_) * mt).subs(at0)
                  for (a, b_) in ((x, x), (x, y), (y, y))]
    numer = ((Lt * Fm - Mt * E) * p**2 + (Lt * Gm - Nt * E) * p * q
             + (Mt * Gm - Nt * Fm) * q**2)
    # L = Lt/W, W = sqrt(EG - F^2): the corrected formula has
    # -kappa = numer/W / (W (E p^2 + 2F pq + G q^2))
    quad = E * p**2 + 2 * Fm * p * q + Gm * q**2
    check(zero(torsion + numer / ((E * Gm - Fm**2) * quad)),
          '11.39: torsion of the geodesic (arbitrary 3-jet, direction)')
    # the cylinder (a cos u, a sin u, v), helix u = t, v = c t
    u, v, t, a, cc = var('u v t a cc')
    cyl = vector([a * cos(u), a * sin(u), v])
    hel = cyl.subs({u: t, v: cc * t})
    h1, h2, h3 = hel.diff(t), hel.diff(t, 2), hel.diff(t, 3)
    tors = det3(h1, h2, h3) / (cross(h1, h2) * cross(h1, h2))
    check(zero(tors - cc / (a**2 + cc**2)), '11.39: helix torsion')
    gc = metric_of(cyl, [u, v])
    mt = cross(cyl.diff(u), cyl.diff(v))
    W = sqrt(mt * mt)
    L, M, N = [(cyl.diff(a_).diff(b_) * mt) / W
               for (a_, b_) in ((u, u), (u, v), (v, v))]
    E, Fm, Gm = gc[0, 0], gc[0, 1], gc[1, 1]
    du, dv = 1, cc
    numer = ((L * Fm - M * E) * du**2 + (L * Gm - N * E) * du * dv
             + (M * Gm - N * Fm) * dv**2)
    quad = E * du**2 + 2 * Fm * du * dv + Gm * dv**2
    assume(a > 0)
    check(zero(-numer / (sqrt(E * Gm - Fm**2) * quad) - tors),
          '11.39: corrected sqrt(EG - F^2) on the helix')
    refuted(zero((-numer / ((E * Gm - Fm**2) * quad) - tors).subs(a=2)),
            '11.39: printed (EG - F^2) on the helix, a = 2')


def flat_tori():
    """11.45 b)."""
    pts = [(0, 0), (2, 0), (1, 0), (2, 1)]
    col = matrix(QQ, [[1, pts[0][0], pts[0][1]], [1, pts[1][0], pts[1][1]],
                      [1, pts[2][0], pts[2][1]]]).det()
    refuted(col != 0, '11.45 b): printed vertices (0,0), (2,0), (1,0) are '
            'not collinear')
    rect = [(0, 0), (2, 0), (0, 1), (2, 1)]
    e1 = vector(QQ, rect[1]) - vector(QQ, rect[0])
    e2 = vector(QQ, rect[2]) - vector(QQ, rect[0])
    check(e1 * e2 == 0 and vector(QQ, rect[3]) == e1 + e2,
          '11.45 b): corrected rectangle')
    f1, f2 = vector(QQ, (2, 0)), vector(QQ, (1, 1))
    check(vector(QQ, (3, 1)) == f1 + f2, '11.45 b): the parallelogram')
    Q1 = BinaryQF([e1 * e1, 2 * (e1 * e2), e2 * e2])
    Q2 = BinaryQF([f1 * f1, 2 * (f1 * f2), f2 * f2])
    check(Q1.discriminant() == Q2.discriminant(), '11.45 b): equal areas')
    check(Q1.reduced_form() == BinaryQF([1, 0, 4])
          and Q2.reduced_form() == BinaryQF([2, 0, 2]),
          '11.45 b): reduced forms x^2 + 4y^2, 2x^2 + 2y^2')
    check(not Q1.is_equivalent(Q2, proper=False),
          '11.45 b): the lattices are not congruent')


def main():
    geodesic_curvature_formula()
    cylinder_geodesics()
    cone_geodesics()
    parabolas_and_helicoid()
    liouville()
    revolution()
    tannery_pear()
    curvature_values()
    geodesic_torsion()
    flat_tori()
    print('ok section-11: %d checks' % COUNT[0])


if __name__ == '__main__':
    main()
