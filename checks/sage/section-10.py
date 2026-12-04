r"""Exact checks of Section 10 "Connections and parallel transport" (Sage).

Run: sage -python checks/sage/section-10.py (plain asserts; do not use -O).
The last line of the output is "ok section-10: N checks".

Book: A. S. Mishchenko, Yu. P. Solov'ev, A. T. Fomenko, Sbornik zadach po
differentsial'noi geometrii i topologii, 2nd ed., Fizmatlit, Moscow, 2004,
Section 10 (problems pp. 68-73, answers pp. 297-299).  Pages are the
printed pages.  The expected values are the book's: formulas written below
as literals read off the printed page; our Typst source is not parsed.
Where the book is wrong, the printed reading is kept as a refuted check
(function `refuted`: the printed reading must fail) next to the corrected
one.  Items a), b), c), ... of a problem are the book's lettered items in
order.  Symbolic checks use the symbolic ring with explicit assumptions or
arbitrary functions; no floating point is used for equalities or signs (one
inequality of two cosines is proved with interval arithmetic).

Conventions.  Gamma^k_ij = g^kl (d_i g_lj + d_j g_li - d_l g_ij)/2, the
coordinates numbered as each answer says; parallel transport along x(t) is
d xi^k/dt + Gamma^k_ij (dx^i/dt) xi^j = 0.  For a diagonal metric the
components of a vector in the orthonormal frame e_i = d_i/sqrt(g_ii) are
sqrt(g_ii) xi^i; a rotation angle is measured in this frame, positive from
e_1 to e_2.

What is checked:

  * 10.12-10.15, 10.17-10.21 (pp. 297-298): every printed Christoffel
    symbol (all eight values in each case), from the metric of the problem;
    for 10.17, 10.18, 10.20, 10.21 the metric is computed from the printed
    parametrization (arbitrary f, g in 10.17, the metric du^2 + (u^2 + h^2)
    dv^2 printed in 10.21);
  * 10.24 (p. 298): a) the printed transport equations along a parallel
    and the printed general solution; b) the equations along a meridian,
    the corrected solution xi^1 = C_1, xi^2 = C_2/sin t (the printed
    xi^1 = C_1/sin t, xi^2 = C_2 refuted);
  * 10.27 (p. 299): for the graph z = f(x) rotated about the z axis,
    (x cos v, x sin v, f(x)), the vector transported once along a parallel
    turns by 2 pi/sqrt(1 + f'^2), so cos alpha is as printed; the axis is not
    named in the answer: for y = f(x) rotated about the x axis the angle is
    2 pi f'/sqrt(1 + f'^2) (our remark, also checked);
  * 10.29 (p. 299): on the helicoid (u cos v, u sin v, h v) the transport
    along u = a turns the vector by the corrected 2 pi a/sqrt(a^2 + h^2);
    the frame r_u, r_v is the same at v = 0 and v = 2 pi, so this is also
    the angle in space; the printed 2 pi/sqrt(1 + h^2) refuted at a = 2,
    h = 1 (interval arithmetic: the cosines differ);
  * 10.30 (p. 299): the printed transport equations on the half-plane
    (dx^2 + dy^2)/y^2 along x = x_0 and y = y_0 and their printed general
    solutions;
  * 10.36, 10.37 (p. 299): for a metric d theta^2 + f(theta)^2 d phi^2 in
    geodesic polar coordinates (f(0) = 0, f'(0) = 1, f arbitrary otherwise)
    the transport along theta = theta_0 turns the vector by -f'(theta_0) per
    unit of phi, along the meridians it keeps its frame components, and the
    loop pole - meridian phi = 0 - arc of the parallel to phi = Delta -
    meridian phi = Delta - pole turns it by Delta (1 - f'(theta_0)), which is
    the integral of the Gaussian curvature over the enclosed sector; on the
    unit sphere (f = sin) this is the area S of the sector and on the
    Lobachevsky plane (f = sh) it is -S; for the whole parallel the turn is
    -2 pi cos theta_0 = S - 2 pi and -2 pi ch theta_0 = -S - 2 pi.  So the
    corrected answers S = alpha (10.36) and -S = alpha (10.37), modulo 2 pi;
    the printed pi + S = alpha and pi - S = alpha refuted (they differ from
    the computed angle by pi);
  * 10.10 (p. 69): for an arbitrary metric E, F, G and functions phi, psi
    the angle between the curves phi = const and psi = const has
    cos theta = nabla(phi, psi)/sqrt(nabla phi nabla psi) (up to the sign
    fixed by the orientation of the curves);
  * 10.41 b) (p. 73): div grad f = g^ij (d_i d_j f - Gamma^k_ij d_k f) for an
    arbitrary metric in dimension 2;
  * 10.43 (p. 73): a)-d) for an arbitrary metric and arbitrary fields T^i,
    T^ij, A^ij = -A^ji: in dimension 2 all of them arbitrary functions, in
    dimension 3 at a point with arbitrary values and first derivatives there
    (the identities involve only these); with the corrected first equality
    Gamma^i_ij = (1/2) d_j ln g; the printed (1/(2g)) d_j ln g refuted in
    polar coordinates.

Not checked: 10.9, 10.25, 10.28 a), 10.31 (hints only), 10.16, 10.22,
10.23, 10.32-10.35, 10.38-10.40, 10.44-10.46 (no printed answers), the
proofs of 10.1-10.8, 10.11, 10.26, 10.28, 10.42.

What these checks do NOT establish.  Identities with arbitrary functions
hold wherever the written expressions are defined (nonvanishing
denominators, positive radicands); the arbitrary metric of 10.43 covers
dimensions 2 and 3 only; the holonomy computation of 10.36, 10.37 treats
the circles and sectors centred at a point (all positions of such loops,
since both surfaces are homogeneous), not arbitrary closed curves, for which
the same answer is the Gauss-Bonnet theorem.  Nothing here compares our
text with the printed book.
"""
from sage.all import (
    RIF, SR, assume, cos, cosh, cot, coth, function, integrate, ln, matrix,
    pi, sin, sinh, sqrt, tan, tanh, var, vector, ZZ,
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
    """Exact zero test in the symbolic ring (circular functions are also
    reduced, hyperbolic ones rewritten through exponentials if needed)."""
    e = SR(e)
    s = e.simplify_full()
    if bool(s == 0):
        return True
    if bool(s.trig_reduce().simplify_full() == 0):
        return True
    return bool(e.exponentialize().simplify_full() == 0)


def christoffel(g, X):
    """G[k][i][j] = Gamma^k_ij of the metric matrix g in coordinates X."""
    n = len(X)
    gi = g.inverse()
    return [[[sum(gi[k, l] * (g[l, j].diff(X[i]) + g[l, i].diff(X[j])
                              - g[i, j].diff(X[l])) / 2 for l in range(n))
              for j in range(n)] for i in range(n)] for k in range(n)]


def gamma_is(G, printed, label):
    """printed: dict {(k, i, j): value} with indices from 1 (Gamma^k_ij),
    covering all eight symbols of a two-dimensional metric."""
    for k in range(2):
        for i in range(2):
            for j in range(2):
                val = printed[(k + 1, i + 1, j + 1)]
                check(zero(G[k][i][j] - val),
                      '%s: Gamma^%d_%d%d' % (label, k + 1, i + 1, j + 1))


def sym(d):
    """Complete a dict of Gamma^k_ij by the symmetry in i, j."""
    out = dict(d)
    for (k, i, j), val in d.items():
        out[(k, j, i)] = val
    return out


def metric_of(r, X):
    J = [r.diff(x) for x in X]
    return matrix(SR, [[J[i] * J[j] for j in range(len(X))]
                       for i in range(len(X))])


def transport_matrix(G, xdot):
    """A with d xi/dt = A xi along a curve with velocity xdot."""
    n = len(xdot)
    return matrix(SR, [[-sum(G[k][i][j] * xdot[i] for i in range(n))
                        for j in range(n)] for k in range(n)])


def rot(t):
    return matrix(SR, [[cos(t), -sin(t)], [sin(t), cos(t)]])


def christoffel_answers():
    r, phi, u, v, x, y, th = var('r phi u v x y theta')
    a, h = var('a h')
    assume(r > 0, a > 0, h > 0)
    # 10.12: polar coordinates (r first, phi second)
    G = christoffel(matrix(SR, [[1, 0], [0, r**2]]), [r, phi])
    gamma_is(G, sym({(1, 1, 1): 0, (1, 1, 2): 0, (1, 2, 2): -r,
                     (2, 1, 1): 0, (2, 2, 2): 0, (2, 1, 2): 1 / r}), '10.12')
    # 10.13: lambda(u, v)(du^2 + dv^2)
    lam = function('lam')(u, v)
    lu, lv = lam.diff(u), lam.diff(v)
    G = christoffel(matrix(SR, [[lam, 0], [0, lam]]), [u, v])
    gamma_is(G, sym({(1, 1, 1): lu / (2 * lam), (1, 1, 2): lv / (2 * lam),
                     (1, 2, 2): -lu / (2 * lam), (2, 1, 1): -lv / (2 * lam),
                     (2, 1, 2): lu / (2 * lam), (2, 2, 2): lv / (2 * lam)}),
             '10.13')
    # 10.14 a): d theta^2 + sin^2 theta d phi^2
    G = christoffel(matrix(SR, [[1, 0], [0, sin(th)**2]]), [th, phi])
    gamma_is(G, sym({(1, 1, 1): 0, (1, 1, 2): 0,
                     (1, 2, 2): -sin(th) * cos(th), (2, 1, 1): 0,
                     (2, 2, 2): 0, (2, 1, 2): cot(th)}), '10.14 a)')
    # 10.14 b): 4(dx^2 + dy^2)/(1 + x^2 + y^2)^2
    D = 1 + x**2 + y**2
    c = 4 / D**2
    G = christoffel(matrix(SR, [[c, 0], [0, c]]), [x, y])
    gamma_is(G, sym({(1, 1, 1): -2 * x / D, (1, 1, 2): -2 * y / D,
                     (1, 2, 2): 2 * x / D, (2, 1, 1): 2 * y / D,
                     (2, 1, 2): -2 * x / D, (2, 2, 2): -2 * y / D}),
             '10.14 b)')
    # 10.14 c): 4(dr^2 + r^2 d phi^2)/(1 + r^2)^2
    c = 4 / (1 + r**2)**2
    G = christoffel(matrix(SR, [[c, 0], [0, c * r**2]]), [r, phi])
    gamma_is(G, sym({(1, 1, 1): -2 * r / (1 + r**2), (1, 1, 2): 0,
                     (1, 2, 2): (r**3 - r) / (1 + r**2), (2, 1, 1): 0,
                     (2, 1, 2): (1 - r**2) / (r * (1 + r**2)),
                     (2, 2, 2): 0}), '10.14 c)')
    # 10.15 a): (dx^2 + dy^2)/y^2
    G = christoffel(matrix(SR, [[1 / y**2, 0], [0, 1 / y**2]]), [x, y])
    gamma_is(G, sym({(1, 1, 2): -1 / y, (2, 1, 1): 1 / y, (2, 2, 2): -1 / y,
                     (1, 1, 1): 0, (1, 2, 2): 0, (2, 1, 2): 0}), '10.15 a)')
    # 10.15 b): 4(dx^2 + dy^2)/(1 - x^2 - y^2)^2
    D = 1 - x**2 - y**2
    c = 4 / D**2
    G = christoffel(matrix(SR, [[c, 0], [0, c]]), [x, y])
    gamma_is(G, sym({(1, 1, 1): 2 * x / D, (1, 1, 2): 2 * y / D,
                     (1, 2, 2): -2 * x / D, (2, 1, 1): -2 * y / D,
                     (2, 1, 2): 2 * x / D, (2, 2, 2): 2 * y / D}),
             '10.15 b)')
    # 10.15 c): 4(dr^2 + r^2 d phi^2)/(1 - r^2)^2
    c = 4 / (1 - r**2)**2
    G = christoffel(matrix(SR, [[c, 0], [0, c * r**2]]), [r, phi])
    gamma_is(G, sym({(1, 1, 1): 2 * r / (1 - r**2), (1, 1, 2): 0,
                     (1, 2, 2): -(r**3 + r) / (1 - r**2), (2, 1, 1): 0,
                     (2, 1, 2): (1 + r**2) / (r * (1 - r**2)),
                     (2, 2, 2): 0}), '10.15 c)')
    # 10.17: (f(u) cos v, f(u) sin v, g(u))
    f = function('f')(u)
    g = function('g')(u)
    fp, gp = f.diff(u), g.diff(u)
    gm = metric_of(vector([f * cos(v), f * sin(v), g]), [u, v])
    check(zero(gm[0, 0] - fp**2 - gp**2) and zero(gm[0, 1])
          and zero(gm[1, 1] - f**2), '10.17: metric')
    G = christoffel(gm, [u, v])
    gamma_is(G, sym({(1, 1, 1): (fp * f.diff(u, 2) + gp * g.diff(u, 2))
                     / (fp**2 + gp**2),
                     (1, 1, 2): 0, (1, 2, 2): -fp * f / (fp**2 + gp**2),
                     (2, 1, 1): 0, (2, 1, 2): fp / f, (2, 2, 2): 0}),
             '10.17')
    # 10.18: the pseudosphere (0 < u < pi/2)
    assume(u > 0, u < pi / 2)
    gm = metric_of(vector([a * sin(u) * cos(v), a * sin(u) * sin(v),
                           a * (ln(tan(u / 2)) + cos(u))]), [u, v])
    check(zero(gm[0, 0] - a**2 * cot(u)**2) and zero(gm[0, 1])
          and zero(gm[1, 1] - a**2 * sin(u)**2),
          '10.18: E = a^2 ctg^2 u, G = a^2 sin^2 u')
    G = christoffel(gm, [u, v])
    gamma_is(G, sym({(1, 1, 1): -1 / (cos(u) * sin(u)), (1, 1, 2): 0,
                     (1, 2, 2): -sin(u)**3 / cos(u), (2, 1, 1): 0,
                     (2, 1, 2): cot(u), (2, 2, 2): 0}), '10.18')
    # 10.19: du^2 + sh^2 u dv^2
    G = christoffel(matrix(SR, [[1, 0], [0, sinh(u)**2]]), [u, v])
    gamma_is(G, sym({(1, 1, 1): 0, (1, 1, 2): 0, (2, 1, 1): 0, (2, 2, 2): 0,
                     (1, 2, 2): -sinh(u) * cosh(u),
                     (2, 1, 2): coth(u)}), '10.19')
    # 10.20: the catenoid (a ch(u/a) cos v, a ch(u/a) sin v, u)
    gm = metric_of(vector([a * cosh(u / a) * cos(v),
                           a * cosh(u / a) * sin(v), u]), [u, v])
    G = christoffel(gm, [u, v])
    gamma_is(G, sym({(1, 1, 1): tanh(u / a) / a, (2, 1, 2): tanh(u / a) / a,
                     (1, 1, 2): 0, (2, 1, 1): 0, (2, 2, 2): 0,
                     (1, 2, 2): -a * tanh(u / a)}), '10.20')
    # 10.21: the helicoid (u cos v, u sin v, h v)
    gm = metric_of(vector([u * cos(v), u * sin(v), h * v]), [u, v])
    check(zero(gm[0, 0] - 1) and zero(gm[0, 1])
          and zero(gm[1, 1] - (u**2 + h**2)),
          '10.21: ds^2 = du^2 + (u^2 + h^2) dv^2')
    G = christoffel(gm, [u, v])
    gamma_is(G, sym({(1, 1, 1): 0, (1, 1, 2): 0, (2, 1, 1): 0, (2, 2, 2): 0,
                     (1, 2, 2): -u, (2, 1, 2): u / (u**2 + h**2)}), '10.21')


def transport_answers():
    th, phi, t, t0 = var('theta phi t theta_0')
    C1, C2 = var('C_1 C_2')
    assume(t0 > 0, t0 < pi / 2)
    G = christoffel(matrix(SR, [[1, 0], [0, sin(th)**2]]), [th, phi])
    # 10.24 a): theta = theta_0, phi = t; printed: d xi^1/dt -
    # sin th0 cos th0 xi^2 = 0, d xi^2/dt + ctg th0 xi^1 = 0
    A = transport_matrix([[[e.subs(theta=t0) for e in row] for row in Gk]
                          for Gk in G], [0, 1])
    printed = matrix(SR, [[0, sin(t0) * cos(t0)], [-cot(t0), 0]])
    check(all(zero(e) for e in (A - printed).list()),
          '10.24 a): the transport equations')
    xi = vector([-C1 * sin(t0) * cos(t * cos(t0) + C2),
                 C1 * sin(t * cos(t0) + C2)])
    check(all(zero(e) for e in (xi.diff(t) - A * xi)),
          '10.24 a): the printed general solution')
    # it is general: (xi^1(0)/(-sin th0), xi^2(0)) = C_1 (cos C_2, sin C_2)
    # b): theta = t, phi = phi_0; printed: d xi^1/dt = 0,
    # d xi^2/dt = -xi^2 ctg t
    A = transport_matrix([[[e.subs(theta=t) for e in row] for row in Gk]
                          for Gk in G], [1, 0])
    printed = matrix(SR, [[0, 0], [0, -cot(t)]])
    check(all(zero(e) for e in (A - printed).list()),
          '10.24 b): the transport equations')
    xi = vector([C1, C2 / sin(t)])
    check(all(zero(e) for e in (xi.diff(t) - A * xi)),
          '10.24 b): corrected xi^1 = C_1, xi^2 = C_2/sin t')
    xi = vector([C1 / sin(t), C2])
    refuted(all(zero(e.subs(C_1=1, C_2=1))
                for e in (xi.diff(t) - A * xi)),
            '10.24 b): printed xi^1 = C_1/sin t, xi^2 = C_2')
    # 10.30: the half-plane (dx^2 + dy^2)/y^2
    x, y, x0, y0 = var('x y x_0 y_0')
    assume(y0 > 0, t > 0)
    G = christoffel(matrix(SR, [[1 / y**2, 0], [0, 1 / y**2]]), [x, y])
    # a) x = x_0, y = t: d xi^i/dt - xi^i/t = 0, xi^i = C_i t
    A = transport_matrix([[[e.subs(x=x0, y=t) for e in row] for row in Gk]
                          for Gk in G], [0, 1])
    check(all(zero(e) for e in (A - matrix(SR, [[1 / t, 0], [0, 1 / t]]))
              .list()), '10.30 a): the transport equations')
    xi = vector([C1 * t, C2 * t])
    check(all(zero(e) for e in (xi.diff(t) - A * xi)),
          '10.30 a): xi = (C_1 t, C_2 t)')
    # b) x = t, y = y_0: d xi^1/dt - xi^2/y_0 = 0, d xi^2/dt + xi^1/y_0 = 0
    A = transport_matrix([[[e.subs(x=t, y=y0) for e in row] for row in Gk]
                          for Gk in G], [1, 0])
    check(all(zero(e) for e in (A - matrix(SR, [[0, 1 / y0], [-1 / y0, 0]]))
              .list()), '10.30 b): the transport equations')
    xi = vector([C1 * sin(t / y0 + C2), C1 * cos(t / y0 + C2)])
    check(all(zero(e) for e in (xi.diff(t) - A * xi)),
          '10.30 b): the printed general solution')


def revolution_parallel():
    """10.27: transport along a parallel of a surface of revolution."""
    x, v, x0, t = var('x v x_0 t')
    assume(x > 0, x0 > 0)
    f = function('f')
    # the graph z = f(x) rotated about the z axis
    gm = metric_of(vector([x * cos(v), x * sin(v), f(x)]), [x, v])
    G = christoffel(gm, [x, v])
    A = transport_matrix([[[e.subs(x=x0) for e in row] for row in Gk]
                          for Gk in G], [0, 1])
    fp = f(x).diff(x).subs(x=x0)
    s = sqrt(1 + fp**2)
    # orthonormal components (sqrt(E) xi^1, x0 xi^2) rotate with speed
    # -1/sqrt(1 + f'^2):  P A P^-1 = 1/s [[0, 1], [-1, 0]]
    P = matrix(SR, [[s, 0], [0, x0]])
    B = P * A * P.inverse()
    check(all(zero(e) for e in (B - matrix(SR, [[0, 1 / s], [-1 / s, 0]]))
              .list()), "10.27: rotation speed 1/sqrt(1 + f'^2) (z axis)")
    # the explicit solution: components R(-t/s) w0 solve w' = B w; after
    # t = 2 pi: turned by 2 pi/sqrt(1 + f'^2), so cos alpha as printed
    w = rot(-t / s) * vector([1, 0])
    check(all(zero(e) for e in (w.diff(t) - B * w)),
          "10.27: solution R(-t/sqrt(1 + f'^2))")
    w2 = w.subs(t=2 * pi)
    check(zero(w2[0] - cos(2 * pi / s)),
          "10.27: cos alpha = cos(2 pi/sqrt(1 + f'^2))")
    # the other axis: (x, f(x) cos v, f(x) sin v), parallel x = x0
    gm = metric_of(vector([x, f(x) * cos(v), f(x) * sin(v)]), [x, v])
    G = christoffel(gm, [x, v])
    A = transport_matrix([[[e.subs(x=x0) for e in row] for row in Gk]
                          for Gk in G], [0, 1])
    P = matrix(SR, [[s, 0], [0, f(x0)]])
    B = P * A * P.inverse()
    check(all(zero(e) for e in (B - matrix(SR, [[0, fp / s], [-fp / s, 0]]))
              .list()), "10.27 (remark): speed f'/sqrt(1 + f'^2) (x axis)")


def helicoid_helix():
    """10.29: transport along the helix u = a on the helicoid."""
    u, v, t, a, h = var('u v t a h')
    assume(a > 0, h > 0)
    r = vector([u * cos(v), u * sin(v), h * v])
    G = christoffel(metric_of(r, [u, v]), [u, v])
    A = transport_matrix([[[e.subs(u=a) for e in row] for row in Gk]
                          for Gk in G], [0, 1])
    s = sqrt(a**2 + h**2)
    P = matrix(SR, [[1, 0], [0, s]])
    B = P * A * P.inverse()
    check(all(zero(e) for e in (B - matrix(SR, [[0, a / s], [-a / s, 0]]))
              .list()), '10.29: rotation speed a/sqrt(a^2 + h^2)')
    w = rot(-a * t / s) * vector([1, 0])
    check(all(zero(e) for e in (w.diff(t) - B * w)),
          '10.29: solution R(-a t/sqrt(a^2 + h^2))')
    ru, rv = r.diff(u).subs(u=a), r.diff(v).subs(u=a)
    check(all(zero(e) for e in list(ru.subs(v=0) - ru.subs(v=2 * pi))
              + list(rv.subs(v=0) - rv.subs(v=2 * pi))),
          '10.29: the same frame r_u, r_v at v = 0 and v = 2 pi')
    w2 = w.subs(t=2 * pi)
    check(zero(w2[0] - cos(2 * pi * a / s)),
          '10.29: corrected angle 2 pi a/sqrt(a^2 + h^2)')
    # printed 2 pi/sqrt(1 + h^2) at a = 2, h = 1: cos(4 pi/sqrt 5) versus
    # cos(2 pi/sqrt 2); the intervals are disjoint
    c_true = (2 * RIF.pi() * 2 / RIF(5).sqrt()).cos()
    c_printed = (2 * RIF.pi() / RIF(2).sqrt()).cos()
    refuted(c_true.overlaps(c_printed),
            '10.29: printed 2 pi/sqrt(1 + h^2) (a = 2, h = 1)')


def holonomy_area():
    """10.36, 10.37: holonomy of circles and sectors in geodesic polar
    coordinates d theta^2 + f(theta)^2 d phi^2."""
    th, phi, t, t0, D = var('theta phi t theta_0 Delta')
    assume(t0 > 0, D > 0)
    f = function('f')
    G = christoffel(matrix(SR, [[1, 0], [0, f(th)**2]]), [th, phi])
    fp0 = f(th).diff(th).subs(theta=t0)
    # along the parallel theta = theta_0 (phi = t): orthonormal components
    # (xi^1, f xi^2) satisfy w' = B w, B = f'(theta_0) [[0, 1], [-1, 0]]
    A = transport_matrix([[[e.subs(theta=t0) for e in row] for row in Gk]
                          for Gk in G], [0, 1])
    P = matrix(SR, [[1, 0], [0, f(t0)]])
    B = P * A * P.inverse()
    check(all(zero(e) for e in (B - fp0 * matrix(SR, [[0, 1], [-1, 0]]))
              .list()), '10.36-37: rotation speed -f\'(theta_0)')
    w = rot(-fp0 * t) * vector([1, 0])
    check(all(zero(e) for e in (w.diff(t) - B * w)),
          '10.36-37: solution R(-f\'(theta_0) t) along the parallel')
    # along a meridian (theta = t): the frame components are constant
    A = transport_matrix([[[e.subs(theta=t) for e in row] for row in Gk]
                          for Gk in G], [1, 0])
    P = matrix(SR, [[1, 0], [0, f(t)]])
    B = P * A * P.inverse() + P.apply_map(lambda e: e.diff(t)) * P.inverse()
    check(all(zero(e) for e in B.list()),
          '10.36-37: frame components constant along meridians')
    # the sector loop: at the pole e_theta(phi), e_phi(phi) are the frame
    # turned by phi; the vector comes back turned by
    # Delta - Delta f'(theta_0) = integral of K = -f''/f over the sector
    turn = D - D * fp0
    K = -f(th).diff(th, 2) / f(th)
    d0 = f(th).diff(th).subs(theta=0)
    prim = integrate((K * f(th)).simplify_full(), th)
    integral = D * (prim.subs(theta=t0) - prim.subs(theta=0))
    check(zero(integral - D * (d0 - fp0)),
          '10.36-37: int K dA over the sector = Delta (f\'(0) - f\'(theta_0))')
    check(zero(turn - (D * (d0 - fp0)).subs({d0: 1})),
          '10.36-37: sector holonomy = int K dA (f\'(0) = 1)')
    # unit sphere: f = sin, K = 1, area of the sector S = Delta (1 - cos t0)
    turn_s = turn.substitute_function(f, sin).simplify_full()
    S = integrate(sin(th), th, 0, t0) * D
    check(zero(turn_s - S), '10.36: corrected alpha = S (sector)')
    refuted(((turn_s - (pi + S)) / (2 * pi)).simplify_full() in ZZ,
            '10.36: printed pi + S = alpha (sector)')
    # whole parallel: the frame comes back, the turn is -2 pi cos theta_0
    full = -2 * pi * cos(t0)
    Scap = 2 * pi * (1 - cos(t0))
    check(((full - Scap) / (2 * pi)).simplify_full() in ZZ,
          '10.36: corrected alpha = S mod 2 pi (parallel)')
    refuted(((full - (pi + Scap)) / (2 * pi)).simplify_full() in ZZ,
            '10.36: printed pi + S = alpha (parallel)')
    # the equator is a geodesic: no turn, the hemisphere has S = 2 pi
    check(full.subs({t0: pi / 2}) == 0 and Scap.subs({t0: pi / 2}) == 2 * pi,
          '10.36: the equator: turn 0 = S - 2 pi')
    # Lobachevsky plane: f = sh, K = -1, S = Delta (ch t0 - 1)
    turn_h = turn.substitute_function(f, sinh).simplify_full()
    S = integrate(sinh(th), th, 0, t0) * D
    check(zero(turn_h + S), '10.37: corrected alpha = -S (sector)')
    refuted(((turn_h - (pi - S)) / (2 * pi)).simplify_full() in ZZ,
            '10.37: printed pi - S = alpha (sector)')
    full = -2 * pi * cosh(t0)
    Scap = 2 * pi * (cosh(t0) - 1)
    check(((full + Scap) / (2 * pi)).simplify_full() in ZZ,
          '10.37: corrected alpha = -S mod 2 pi (circle)')
    refuted(((full - (pi - Scap)) / (2 * pi)).simplify_full() in ZZ,
            '10.37: printed pi - S = alpha (circle)')
    # the curvatures: +1 and -1
    check(zero(-sin(th).diff(th, 2) / sin(th) - 1)
          and zero(-sinh(th).diff(th, 2) / sinh(th) + 1),
          '10.36-37: K = 1 for sin, K = -1 for sh')


def level_curves_angle():
    """10.10: cos theta = nabla(phi, psi)/sqrt(nabla phi nabla psi)."""
    u, v = var('u v')
    E, F, G = [function(n)(u, v) for n in ('E', 'F', 'G')]
    p, q = function('p')(u, v), function('q')(u, v)
    g = matrix(SR, [[E, F], [F, G]])
    gi = g.inverse()
    dp = vector([p.diff(u), p.diff(v)])
    dq = vector([q.diff(u), q.diff(v)])
    # tangent vectors of the level curves: dp(t_p) = 0
    tp = vector([-dp[1], dp[0]])
    tq = vector([-dq[1], dq[0]])
    det = E * G - F**2
    check(zero(tp * g * tq - det * (dp * gi * dq))
          and zero(tp * g * tp - det * (dp * gi * dp))
          and zero(tq * g * tq - det * (dq * gi * dq)),
          '10.10: <t_p, t_q> = det(g) nabla(p, q) etc.')


def contraction_identities():
    """10.41 b), 10.43 a)-d) for an arbitrary metric.

    n = 2: all fields are arbitrary functions.  n = 3: the identities are
    pointwise in the 1-jets of g and of the fields, so they are checked at
    the origin for fields with arbitrary value and arbitrary first
    derivatives there (each field c + sum_k c_k x_k with symbolic c, c_k).
    """
    for n in (2, 3):
        X = list(var(' '.join('x%d' % i for i in range(n))))
        jet = n == 3

        def field(name):
            if not jet:
                return function(name)(*X)
            return var(name + 'c') + sum(var(name + 'd%d' % k) * X[k]
                                         for k in range(n))

        def at0(e):
            return SR(e).subs({x: 0 for x in X}) if jet else e

        g = matrix(SR, n, n)
        for i in range(n):
            for j in range(i, n):
                g[i, j] = g[j, i] = field('g%d%d' % (i, j))
        G = christoffel(g, X)
        dt = g.det()
        sg = sqrt(dt)
        # a): Gamma^i_ij = (1/2) d_j ln g = d_j ln sqrt g
        for j in range(n):
            tr = sum(G[i][i][j] for i in range(n))
            check(zero(at0(tr - ln(dt).diff(X[j]) / 2))
                  and zero(at0(tr - ln(sg).diff(X[j]))),
                  '10.43 a), n = %d, j = %d' % (n, j))
        # b): nabla_i T^i = (1/sqrt g) d_j (sqrt g T^j)
        T = [field('T%d' % i) for i in range(n)]
        div = sum(T[i].diff(X[i]) + sum(G[i][i][k] * T[k] for k in range(n))
                  for i in range(n))
        rhs = sum((sg * T[j]).diff(X[j]) for j in range(n)) / sg
        check(zero(at0(div - rhs)), '10.43 b), n = %d' % n)
        # c), d): nabla_i T^ij
        TT = [[field('S%d%d' % (i, j)) for j in range(n)] for i in range(n)]
        for j in range(n):
            cov = sum(TT[i][j].diff(X[i])
                      + sum(G[i][i][k] * TT[k][j] for k in range(n))
                      + sum(G[j][i][k] * TT[i][k] for k in range(n))
                      for i in range(n))
            rhs = (sum((sg * TT[i][j]).diff(X[i]) for i in range(n)) / sg
                   + sum(G[j][k][l] * TT[k][l] for k in range(n)
                         for l in range(n)))
            check(zero(at0(cov - rhs)), '10.43 c), n = %d, j = %d' % (n, j))
        AA = [[SR(0)] * n for _ in range(n)]
        for i in range(n):
            for k in range(i + 1, n):
                AA[i][k] = field('A%d%d' % (i, k))
                AA[k][i] = -AA[i][k]
        for j in range(n):
            cov = sum(AA[i][j].diff(X[i])
                      + sum(G[i][i][k] * AA[k][j] for k in range(n))
                      + sum(G[j][i][k] * AA[i][k] for k in range(n))
                      for i in range(n))
            rhs = sum((sg * AA[i][j]).diff(X[i]) for i in range(n)) / sg
            check(zero(at0(cov - rhs)), '10.43 d), n = %d, j = %d' % (n, j))
        if n == 2:
            # 10.41 b): div grad f = g^ij (d_i d_j f - Gamma^k_ij d_k f)
            f = function('f')(*X)
            gi = g.inverse()
            grad = [sum(gi[i, j] * f.diff(X[j]) for j in range(n))
                    for i in range(n)]
            divgrad = sum(grad[i].diff(X[i])
                          + sum(G[i][i][k] * grad[k] for k in range(n))
                          for i in range(n))
            lb = sum(gi[i, j] * (f.diff(X[i], X[j])
                                 - sum(G[k][i][j] * f.diff(X[k])
                                       for k in range(n)))
                     for i in range(n) for j in range(n))
            check(zero(divgrad - lb), '10.41 b): div grad = Laplace-Beltrami')
    # printed 10.43 a) with 1/(2g): polar coordinates, g = r^2
    r, phi = var('r phi')
    assume(r > 0)
    G = christoffel(matrix(SR, [[1, 0], [0, r**2]]), [r, phi])
    tr = G[0][0][0] + G[1][1][0]
    check(zero(tr - 1 / r), '10.43 a): polar coordinates, Gamma^i_ir = 1/r')
    refuted(zero(tr - ln(r**2).diff(r) / (2 * r**2)),
            '10.43 a): printed (1/(2g)) d_j ln g')


def main():
    christoffel_answers()
    transport_answers()
    revolution_parallel()
    helicoid_helix()
    holonomy_area()
    level_curves_angle()
    contraction_identities()
    print('ok section-10: %d checks' % COUNT[0])


if __name__ == '__main__':
    main()
