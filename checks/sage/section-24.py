r"""Exact checks of Section 24 "Lines on surfaces" and its answers (Sage).

Run: sage -python checks/sage/section-24.py (plain asserts; do not use -O).
The last line of the output is "ok section-24: N checks".

Book: A. S. Mishchenko, Yu. P. Solov'ev, A. T. Fomenko, Sbornik zadach po
differentsial'noi geometrii i topologii, 2nd ed., Fizmatlit, Moscow, 2004,
Section 24 (text and problems 24.1-24.69, pp. 168-176; answers pp.
360-366).  Pages are the printed pages.  The expected values are the
book's: formulas written below as literals read off the printed page; our
Typst source is not parsed.  Where the book is wrong, the printed reading
is kept as a refuted check (function `refuted`: the printed reading must
fail) next to the corrected one.

Conventions and method.  For a parametrized surface r(u, v) the script
uses E, F, G and the unnormalized coefficients l = (r_uu, r_u, r_v),
m = (r_uv, r_u, r_v), n = (r_vv, r_u, r_v) (triple products), so that
L = l/W, M = m/W, N = n/W, W^2 = EG - F^2; the equations of asymptotic
lines, conjugate directions and lines of curvature are homogeneous in
(L, M, N), so l, m, n may be used in them.  The mean curvature H is the
half-sum of the principal curvatures, (EN - 2FM + GL)/(2(EG - F^2)), as in
the answers to 24.18 and 24.56; the sum (the trace of I^-1 II) is used
where the book uses it (answer 24.26).  Symbolic computations are exact
(the symbolic ring with assumptions, or polynomial rings over Q); a
general identity is checked either with generic functions E(u, v), ... or
on generic jets: the Codazzi equations are verified at the origin for a
parametrization whose Taylor coefficients up to order 3 are independent
indeterminates (27 of them), the formulas for ruled surfaces
r(s) + t l(s) with r', r'', l, l', l'' at a point given by 15
indeterminates.  Solutions of differential equations are checked by
substitution.

What is checked (answer pages in brackets):

  * Text p. 169: the two equations of principal directions give
    (EM - FL) xi^2 + (EN - GL) xi eta + (FN - GM) eta^2 = 0, the expansion
    of the determinant with the first row eta^2, -xi eta, xi^2 (the logged
    correction C165, C166); with the printed row xi^2, -xi eta, eta^2 the
    right helicoid would get (u^2 + a^2) du^2 - dv^2 = 0 (refuted), the
    corrected one gives du^2 - (u^2 + a^2) dv^2 = 0 of answer 24.28.
  * 24.1 [360]: L = M = N on x = u + v, y = u^2 + v^2, z = 2uv (it lies on
    y + z = x^2); the family u^2 - c v^2 = c has c = u du/(v dv) and
    dv/du = (1 + v^2)/(uv); the conjugate direction is dv/du = -1
    (u + v = C1); with the printed "N du δu" (C168) it is not (refuted).
  * 24.3 [360]: on (u cos v, u^2 sin v, hv) the direction conjugate to the
    v-lines (u = const) is du/u = -(1/4) sin 2v dv, and
    u = C e^((1/8) cos 2v) solves it.
  * 24.4 [360-361]: on z = f(x, y), M is proportional to f_xy.
  * 24.5 [361]: for two quadratic forms on the plane "every pair of
    directions conjugate for II is orthogonal for I_1" is equivalent to the
    vanishing of L F1 - M E1, L G1 - N E1, M G1 - N F1, i.e. to
    L/E1 = M/F1 = N/G1 (the answer); the map of the elliptic paraboloid
    z = (x^2 + 2y^2)/2 onto the plane, (x, y) -> (x, sqrt 2 y), takes
    conjugate nets to orthogonal ones, while at the origin the first form
    dx^2 + dy^2 of the paraboloid is not proportional to its second form:
    the printed "первой квадратичной форме первой поверхности" is refuted,
    "другой поверхности" holds.
  * 24.6 [361]: the asymptotic directions of the hyperboloid satisfy the
    printed y^2 - 2xy y' + x^2 y'^2 = b^2 + a^2 y'^2; the Clairaut lines
    y = C x +- sqrt(b^2 + a^2 C^2) satisfy it and are tangent to the throat
    ellipse x^2/a^2 + y^2/b^2 = 1 (projections of the rulings).
  * 24.7 [361-362]: z = f(x) - f(y): f''(x) dx^2 - f''(y) dy^2 = 0;
    orthogonality of asymptotic directions is EN - 2FM + GL = 0 (also
    24.12, 24.60: it is H = 0), here f''(x)/(1 + f'(x)^2) =
    f''(y)/(1 + f'(y)^2); f' = tg(ax + b) and f = -(1/a) ln|cos(ax + b)|
    + c solve it; z = (1/a) ln|cos(ay + b)/cos(ax + b)| (C169; the printed
    order of the ratio refuted); the surface is minimal.
  * 24.8 [362]: z = x y^3 - y x^3: x y dx^2 + (x^2 - y^2) dx dy -
    x y dy^2 = (x dx - y dy)(x dy + y dx); through (1, 2, 6):
    x^2 - y^2 = -3, xy = 2.
  * 24.9 [362]: on the catenoid (a ch u cos v, a ch u sin v, au) the
    asymptotic lines are u + v = C1, u - v = C2.  24.10 [362]: on
    (u cos v, u sin v, av) L = N = 0; u-lines straight, v-lines helices.
  * 24.15 [362]: the midpoints of the chords of the helix: M = 0, L = -N,
    so du^2 - dv^2 = 0.  24.17: along γ the surface of principal normals
    has L = 0 in the direction of γ.
  * 24.18 [362-363]: in asymptotic coordinates K = -M^2/(EG - F^2),
    H = -FM/(EG - F^2), cos^2 phi = H^2/(H^2 - K), K = -H^2 tg^2 phi (with
    H the sum instead: cos^2 phi = H^2/(H^2 - 4K), K = -(H^2/4) tg^2 phi).
  * 24.19-24.22 [363]: (u cos v, u sin v, a cos λv): v = C1,
    u^2 = C2 sin λv; (3u + 3v, 3u^2 + 3v^2, 2u^3 + 2v^3): u +- v = C;
    z = y cos x: x = C1, y^2 sin x = C2; x = (a/2)(u + v),
    y = (b/2)(u - v), z = uv/2 lies on x^2/a^2 - y^2/b^2 = 2z with
    L = N = 0.  24.23: γ1, γ2 lie on z = x y^2 and are asymptotic.
  * 24.24 [363]: the Codazzi equations L_v - M_u = L Γ^1_12 +
    M(Γ^2_12 - Γ^1_11) - N Γ^2_11, M_v - N_u = L Γ^1_22 +
    M(Γ^2_22 - Γ^1_12) - N Γ^2_12 hold on generic 3-jets; for L = N = 0
    they are the two printed equations, the second with "+" before the
    bracket (C170; the printed "-" refuted); with K = -M^2/(EG - F^2)
    they give the two formulas of problem 24.24 for d ln|K|.
  * 24.25 [363]: by these formulas K = const iff E_v = G_u = 0 (C171), the
    Chebyshev condition; the printed E_u = G_v = 0 holds for
    E = 1 + v^2, F = 0, G = 1, where the opposite sides of a coordinate
    rectangle have different lengths (refuted).
  * 24.26 [363-364]: III = H II - K I with H the trace of I^-1 II
    (generic symmetric forms); in an asymptotic direction III/I = -K; the
    two asymptotic directions have geodesic torsions +-sqrt(-K).
  * 24.28-24.31, 24.33 [364]: the right helicoid: curvature lines
    du^2 - (u^2 + a^2) dv^2 = 0, solved by v = C -+ ln(u + sqrt(u^2 +
    a^2)); a general cylinder and a general cone have F = M = 0 in the
    coordinates (directrix, generator); on the sphere and the plane II is
    proportional to I; with F = M = 0 the principal curvatures are L/E,
    N/G.  24.42 (problem): the helicoid (a sh ρ cos v, a sh ρ sin v, av)
    and the catenoid (a ch ρ cos v, a ch ρ sin v, aρ) have the same first
    form, the asymptotic lines of each are the lines of curvature of the
    other (dρ dv = 0 and dρ^2 - dv^2 = 0).
  * 24.47 [364]: R(s) = r(s) - t(s) l(s) with t' = <l, r'> and |l| = 1
    is orthogonal to l: it is the new directrix (the printed "новая
    образующая" is corrected to "направляющая"); r + t l = R + τ l for
    τ = t + t(s).  24.48 [364]: E = G = 1.
  * 24.49 [364]: E = G = 1, F = M = 0 give a flat metric with vanishing
    Christoffel symbols, so Codazzi gives L = L(u), N = N(v), and Gauss
    LN = 0: a cylinder r = a(u) + v b; every cylinder over a plane curve
    with arc length u qualifies, e.g. over the catenary
    (arsh u, sqrt(1 + u^2)), whose mean curvature 1/(2(1 + u^2)) is not
    constant, so it is not a circular cylinder: the printed answer
    "Прямой круговой цилиндр" is refuted.
  * 24.52 [364]: for r(s) + t l(s): N = 0, M does not depend on t and
    K (EG - F^2)^2 = -(l', r', l)^2, EG - F^2 has the leading coefficient
    |l x l'|^2 in t, so K -> 0 along a generator unless l' || l.
  * 24.54 (problem): 2H (EG - F^2)^(3/2) = G l - 2F m is a polynomial of
    degree <= 2 in t, (EG - F^2)^3 has the t^6 coefficient |l x l'|^6, so
    H = const forces H = 0 or l' || l; for l' || l (a cylinder over a unit
    speed plane curve) H is half its curvature; the right circular
    cylinder is ruled with H = 1/(2R) != 0, neither a plane nor a helicoid
    (both H = 0): the printed exception list "плоскости и геликоида" is
    refuted, with the circular cylinder added it holds (minimal ruled
    surfaces are the plane and the helicoid by problem 24.53).
  * 24.56 [364-365]: а) case K = 0: for a developable ruled surface
    2H(EG - F^2) is linear in t ("A = 0"), so H = const != 0 forces l'
    = 0; case K != 0 (C173: F = M = 0): L = E(C2 -+ sqrt(H^2 - K)),
    N = G(C2 +- sqrt(H^2 - K)) solve 2H = L/E + N/G, K = LN/(EG), and the
    Codazzi equation reads L_v = H E_v; б) the printed rotation takes
    (R1 cos u1, R1 sin u1, R2 cos v1, R2 sin v1) to the point with u2, v2;
    the torus has the flat metric R1^2 du^2 + R2^2 dv^2; |z| = |w| on
    |z|^2 + |w|^2 = 1 is R1 = R2 = 1/sqrt 2; в) the Veronese map is even,
    its coordinates are 1/sqrt 6 times orthonormal coordinates of
    p p^T - I/3 (so it is injective on RP^2, lies on the sphere
    sum x_i^2 = 1/9, and rotations of R^3 act on it by isometries of R^5).
  * 24.66, 24.67 [366]: ds^2 = du^2 + 2 cos ω du dv + dv^2 has
    K = -ω_uv/sin ω, so K = -1 gives ω_uv = sin ω.  24.68 (problem):
    isometric and asymptotic coordinates give H = 0 and M = const by
    Codazzi.

What these checks do NOT establish.  The proofs of 24.2, 24.11-24.14,
24.16, 24.27, 24.32, 24.34-24.46, 24.50-24.51, 24.53, 24.55, 24.57-24.65,
24.69 are not checked (most have no printed answer; 24.44, 24.52, 24.64,
24.65, 24.67 have hints only).  The classification steps of 24.49 and
24.54 (a flat surface with L = L(u), N = N(v), LN = 0 is a cylinder;
Catalan's theorem 24.53) are stated, not proved here.  24.9 is checked in
the parametrization (a ch u cos v, a ch u sin v, au), in which the printed
answer holds; 24.56 в) does not check that every congruence of the
Veronese surface comes from a rotation.  Generic jets check identities
at one point for all values of the indeterminates, which is the general
case because the identities are local and coordinate-free in form.
Nothing here compares our text with the printed book.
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
    """E, F, G and l, m, n = W L, W M, W N."""
    ru, rv = r.diff(u), r.diff(v)
    E, F, G = ru.dot_product(ru), ru.dot_product(rv), rv.dot_product(rv)
    l = det3(r.diff(u, 2), ru, rv)
    m = det3(r.diff(u).diff(v), ru, rv)
    n = det3(r.diff(v, 2), ru, rv)
    return E, F, G, l, m, n


def christoffel(g, X):
    k = len(X)
    gi = g.inverse()
    return [[[sum(gi[a, b] * (g[b, j].diff(X[i]) + g[b, i].diff(X[j])
                              - g[i, j].diff(X[b])) / 2 for b in range(k))
              for j in range(k)] for i in range(k)] for a in range(k)]


def gauss_curvature(g, X):
    """K of a 2-dimensional metric via the Riemann tensor."""
    G = christoffel(g, X)
    Rm = [[[[G[a][j][b].diff(X[i]) - G[a][i][b].diff(X[j])
             + sum(G[a][i][c] * G[c][j][b] - G[a][j][c] * G[c][i][b]
                   for c in range(2))
             for j in range(2)] for i in range(2)] for b in range(2)]
          for a in range(2)]
    r1212 = sum(g[0, c] * Rm[c][1][0][1] for c in range(2))
    return r1212 / g.det()


def principal_equation(E, F, G, L, M, N, xi, eta):
    return (E * M - F * L) * xi ** 2 + (E * N - G * L) * xi * eta \
        + (F * N - G * M) * eta ** 2


# --------------------------------------------------------------------------

def text_determinant():
    E, F, G, L, M, N, x1, y1, x2, y2 = var('E F G L M N x1 y1 x2 y2')
    # the direction (x2, y2) I-orthogonal to (x1, y1)
    x2v, y2v = -(F * x1 + G * y1), E * x1 + F * y1
    cond = L * x1 * x2v + M * (x1 * y2v + x2v * y1) + N * y1 * y2v
    corrected = matrix([[y1 ** 2, -x1 * y1, x1 ** 2], [E, F, G],
                        [L, M, N]]).det()
    printed = matrix([[x1 ** 2, -x1 * y1, y1 ** 2], [E, F, G],
                      [L, M, N]]).det()
    check(zero(cond - principal_equation(E, F, G, L, M, N, x1, y1))
          and zero(corrected - cond),
          'text p. 169: eliminating (xi2, eta2) gives the determinant with '
          'the first row eta^2, -xi eta, xi^2 (C165, C166)')
    refuted(zero(printed - cond) or zero(printed + cond),
            'text p. 169: printed first row xi^2, -xi eta, eta^2')
    u, v, a, du, dv = var('u v a du dv')
    assume(a > 0)
    r = vector([u * cos(v), u * sin(v), a * v])
    Ee, Ff, Gg, l, m, n = forms(r, u, v)
    cor = matrix([[dv ** 2, -du * dv, du ** 2], [Ee, Ff, Gg],
                  [l, m, n]]).det()
    pr = matrix([[du ** 2, -du * dv, dv ** 2], [Ee, Ff, Gg],
                 [l, m, n]]).det()
    target = du ** 2 - (u ** 2 + a ** 2) * dv ** 2
    check(zero(cor / m - target),
          'text p. 169, 24.28: the corrected determinant gives '
          'du^2 - (u^2 + a^2) dv^2 = 0 on the right helicoid')
    refuted(zero(pr / m - target) or zero(pr / m + target),
            'text p. 169: the printed determinant on the right helicoid '
            '(it gives (u^2 + a^2) du^2 - dv^2)')


def conjugate_families():
    """24.1, 24.3, 24.4."""
    u, v, du, dv, c = var('u v du dv c')
    r = vector([u + v, u ** 2 + v ** 2, 2 * u * v])
    E, F, G, l, m, n = forms(r, u, v)
    check(zero(l - m) and zero(m - n) and not zero(l),
          '24.1: L = M = N on x = u + v, y = u^2 + v^2, z = 2uv')
    check(zero((r[0] ** 2) - r[1] - r[2]),
          '24.1: the surface lies on y + z = x^2')
    # family u^2 - c v^2 = c: 2u du - 2c v dv = 0
    cc = u * du / (v * dv)
    slope0 = (1 + v ** 2) / (u * v)
    check(zero((u ** 2 - cc * v ** 2 - cc).subs(du=1, dv=slope0)),
          '24.1: c = u du/(v dv), dv/du = (1 + v^2)/(uv)')
    slope = (1 + v ** 2) / (u * v)
    dU, dV = 1, slope
    # corrected condition: l du du' + m (du dv' + dv du') + n dv dv' = 0
    a, b = var('a b')        # (δu, δv)
    cond = l * dU * a + m * (dU * b + dV * a) + n * dV * b
    sol = solve(cond == 0, b)[0].rhs()
    check(zero(sol / a + 1),
          '24.1 [360]: the conjugate direction is δv/δu = -1, u + v = C1')
    printed = l * dU * a + m * (dU * b + dV * a) + n * dU * a
    sol_p = solve(printed == 0, b)[0].rhs()
    refuted(zero(sol_p / a + 1),
            '24.1: printed "N du δu" in the conjugacy condition (C168)')
    # 24.3
    h = var('h')
    assume(h != 0)
    r = vector([u * cos(v), u ** 2 * sin(v), h * v])
    E, F, G, l, m, n = forms(r, u, v)
    # conjugate to (du, dv) = (0, 1): m δu + n δv = 0
    check(zero(-n / m - (-(u / 4) * sin(2 * v))),
          '24.3 [360]: du/u = -(1/4) sin 2v dv for the direction conjugate '
          'to the v-lines')
    C = var('C')
    uu = C * exp(cos(2 * v) / 8)
    check(zero(uu.diff(v) / uu + sin(2 * v) / 4),
          '24.3: u = C e^((1/8) cos 2v) solves it')
    # 24.4
    x, y = var('x y')
    f = function('f')(x, y)
    r = vector([x, y, f])
    E, F, G, l, m, n = forms(r, x, y)
    check(zero(m - f.diff(x).diff(y)),
          '24.4 [360-361]: on z = f(x, y), M W = f_xy: the coordinate net '
          'is conjugate iff f_xy = 0, f = g(x) + h(y)')


def conjugate_to_orthogonal():
    """24.5."""
    L, M, N, E1, F1, G1, t = var('L M N E1 F1 G1 t')
    # the II-conjugate direction of (1, t), I_1-product with (1, t)
    cx, cy = -(M + N * t), L + M * t
    poly = (E1 * cx + F1 * (cy + t * cx) + G1 * t * cy).expand()
    coeffs = [poly.coefficient(t, k) for k in range(3)]
    minors = [L * F1 - M * E1, L * G1 - N * E1, M * G1 - N * F1]
    check(zero(coeffs[0] - minors[0]) and zero(coeffs[1] - minors[1])
          and zero(coeffs[2] - minors[2]),
          '24.5 [361]: every II-conjugate pair is I_1-orthogonal iff '
          'L F1 - M E1 = L G1 - N E1 = M G1 - N F1 = 0, i.e. '
          'L/E1 = M/F1 = N/G1')
    x, y = var('x y')
    f = (x ** 2 + 2 * y ** 2) / 2
    r = vector([x, y, f])
    E, F, G, l, m, n = forms(r, x, y)
    plane = vector([x, sqrt(2) * y, 0])
    Ep, Fp, Gp = (plane.diff(x).dot_product(plane.diff(x)),
                  plane.diff(x).dot_product(plane.diff(y)),
                  plane.diff(y).dot_product(plane.diff(y)))
    check(zero(l * Fp - m * Ep) and zero(l * Gp - n * Ep)
          and zero(m * Gp - n * Fp),
          '24.5: (x, y) -> (x, sqrt 2 y) maps the paraboloid z = (x^2 + '
          '2y^2)/2 to the plane taking conjugate nets to orthogonal ones; '
          'II of the paraboloid is proportional to I of the other surface')
    at0 = [e.subs(x=0, y=0) for e in (E, F, G, l, m, n)]
    E0, F0, G0, l0, m0, n0 = at0
    refuted(zero(l0 * F0 - m0 * E0) and zero(l0 * G0 - n0 * E0)
            and zero(m0 * G0 - n0 * F0),
            '24.5: printed "первой квадратичной форме первой поверхности": '
            'at the origin II = dx^2 + 2 dy^2 of the paraboloid is not '
            'proportional to its own I = dx^2 + dy^2')


def asymptotic_lines():
    """24.6-24.10, 24.15, 24.17."""
    x, y, a, b, c, p = var('x y a b c p')
    for s in (a, b, c):
        assume(s > 0)
    # 24.6: Hessian of the quadric on tangent directions (dx, dy, dz)
    dx, dy = var('dx dy')
    z2 = c ** 2 * (x ** 2 / a ** 2 + y ** 2 / b ** 2 - 1)
    # tangency: x dx/a^2 + y dy/b^2 - z dz/c^2 = 0, so (z dz)^2 is known
    zdz = c ** 2 * (x * dx / a ** 2 + y * dy / b ** 2)
    hess = (dx ** 2 / a ** 2 + dy ** 2 / b ** 2) * z2 - zdz ** 2 / c ** 2
    printed = (y ** 2 * dx ** 2 - 2 * x * y * dx * dy + x ** 2 * dy ** 2
               - b ** 2 * dx ** 2 - a ** 2 * dy ** 2)
    check(zero(hess * a ** 2 * b ** 2 / c ** 2 - printed),
          '24.6 [361]: asymptotic directions of the hyperboloid: '
          'y^2 - 2xy y\' + x^2 y\'^2 = b^2 + a^2 y\'^2')
    C1 = var('C1')
    for sgn in (1, -1):
        yy = C1 * x + sgn * sqrt(b ** 2 + a ** 2 * C1 ** 2)
        check(zero(printed.subs(y=yy, dx=1, dy=C1)),
              '24.6: y = C x %s sqrt(b^2 + a^2 C^2) solves the Clairaut '
              'equation' % ('+' if sgn > 0 else '-'))
        # tangent to the throat ellipse: the quadratic in x has a double root
        q = (x ** 2 / a ** 2 + yy ** 2 / b ** 2 - 1).expand()
        A2 = q.coefficient(x, 2)
        A1 = q.coefficient(x, 1)
        A0 = q.subs(x=0)
        check(zero(A1 ** 2 - 4 * A2 * A0),
              '24.6: these lines touch the throat ellipse (projections of '
              'the rulings)')
    # 24.7
    f = function('f')
    r = vector([x, y, f(x) - f(y)])
    E, F, G, l, m, n = forms(r, x, y)
    check(zero(m) and zero(l - diff(f(x), x, 2))
          and zero(n + diff(f(y), y, 2)),
          '24.7 [361]: f\'\'(x) dx^2 - f\'\'(y) dy^2 = 0')
    # orthogonality of the two asymptotic directions of l dx^2 + 2m dx dy
    # + n dy^2: for roots (xi_i, eta_i), xi1 xi2 : (xi1 eta2 + xi2 eta1) :
    # eta1 eta2 = n : -2m : l
    Ee, Ff, Gg, Ll, Mm, Nn, X = var('Ee Ff Gg Ll Mm Nn X')
    roots = [s.rhs() for s in solve(Ll * X ** 2 + 2 * Mm * X + Nn == 0, X)]
    xi1, xi2 = roots
    orth = Ee * xi1 * xi2 + Ff * (xi1 + xi2) + Gg
    check(len(roots) == 2
          and zero(orth - (Ee * Nn - 2 * Ff * Mm + Gg * Ll) / Ll),
          '24.7, 24.12, 24.60: the asymptotic directions (xi_i, 1) are '
          'orthogonal iff EN - 2FM + GL = 0, i.e. H = 0')
    cond = E * n - 2 * F * m + G * l
    fx, fy = f(x), f(y)
    target = ((1 + diff(fy, y) ** 2) * diff(fx, x, 2)
              - (1 + diff(fx, x) ** 2) * diff(fy, y, 2))
    check(zero(cond - target),
          '24.7: orthogonality is f\'\'(x)/(1 + f\'(x)^2) = '
          'f\'\'(y)/(1 + f\'(y)^2)')
    aa, bb, cc = var('aa bb cc')
    assume(aa != 0)
    fsol = lambda w: -log(cos(aa * w + bb)) / aa + cc
    check(zero(diff(fsol(x), x) - tan(aa * x + bb))
          and zero(diff(fsol(x), x, 2) / (1 + diff(fsol(x), x) ** 2) - aa),
          '24.7 [362]: f\' = tg(ax + b), f = -(1/a) ln|cos(ax + b)| + c, '
          'f\'\'/(1 + f\'^2) = a')
    zz = fsol(x) - fsol(y)
    # compare e^(a z) with the ratio under the logarithm
    eaz = exp(aa * zz).simplify_full()
    check(zero(eaz - cos(aa * y + bb) / cos(aa * x + bb)),
          '24.7: z = (1/a) ln|cos(ay + b)/cos(ax + b)| (C169)')
    refuted(zero(eaz - cos(aa * x + bb) / cos(aa * y + bb)),
            '24.7: printed z = (1/a) ln|cos(ax + b)/cos(ay + b)|')
    r = vector([x, y, zz])
    E, F, G, l, m, n = forms(r, x, y)
    check(zero(E * n - 2 * F * m + G * l),
          '24.7: the surface found is minimal (H = 0)')
    # 24.8
    r = vector([x, y, x * y ** 3 - y * x ** 3])
    E, F, G, l, m, n = forms(r, x, y)
    asym = l * dx ** 2 + 2 * m * dx * dy + n * dy ** 2
    printed = (x * y * dx ** 2 + (x ** 2 - y ** 2) * dx * dy
               - x * y * dy ** 2)
    check(zero(asym + 6 * printed)
          and zero(printed - (x * dx - y * dy) * (x * dy + y * dx)),
          '24.8 [362]: x y dx^2 + (x^2 - y^2) dx dy - x y dy^2 = '
          '(x dx - y dy)(x dy + y dx)')
    check(r[2].subs(x=1, y=2) == 6 and 1 - 4 == -3 and 1 * 2 == 2,
          '24.8: (1, 2, 6) is on the surface; x^2 - y^2 = -3, xy = 2 there')
    # 24.9, 24.10
    u, v = var('u v')
    r = vector([a * cosh(u) * cos(v), a * cosh(u) * sin(v), a * u])
    E, F, G, l, m, n = forms(r, u, v)
    check(zero(m) and zero(l + n) and not zero(l),
          '24.9 [362]: catenoid (a ch u cos v, a ch u sin v, au): '
          'du^2 - dv^2 = 0, u + v = C1, u - v = C2')
    r = vector([u * cos(v), u * sin(v), a * v])
    E, F, G, l, m, n = forms(r, u, v)
    check(zero(l) and zero(n) and not zero(m),
          '24.10 [362]: helicoid (u cos v, u sin v, av): L = N = 0, '
          'asymptotic lines u = C1, v = C2')
    check(zero(r.diff(u, 2).norm()),
          '24.10: the lines v = C2 are straight (r_uu = 0); u = C1 are '
          'helices (u cos v, u sin v, av)')
    # 24.15
    r = vector([a / 2 * (cos(u) + cos(v)), a / 2 * (sin(u) + sin(v)),
                b / 2 * (u + v)])
    E, F, G, l, m, n = forms(r, u, v)
    check(zero(m) and zero(l + n) and not zero(l),
          '24.15 [362]: midpoints of the chords of the helix: '
          'du^2 - dv^2 = 0, u + v = C1, u - v = C2')
    # 24.17: the surface of principal normals of the twisted cubic
    s, t = var('s t')
    g = vector([s, s ** 2, s ** 3])
    g1, g2 = g.diff(s), g.diff(s, 2)
    nrm = g1.dot_product(g1) * g2 - g1.dot_product(g2) * g1   # along n
    X = g + t * nrm
    E, F, G, l, m, n = forms(X, s, t)
    check(zero(l.subs(t=0)) and not zero(m.subs(t=0)),
          '24.17 [362]: along γ (t = 0) II(γ\', γ\') = 0 on the surface of '
          'principal normals (twisted cubic)')


def asymptotic_answers():
    """24.18-24.23."""
    E, F, G, M = var('E F G M')
    assume(E > 0)
    assume(G > 0)
    W2 = E * G - F ** 2
    K = -M ** 2 / W2
    H = (E * 0 - 2 * F * M + G * 0) / (2 * W2)
    check(zero(H + F * M / W2),
          '24.18 [363]: in asymptotic coordinates H = -FM/(EG - F^2), '
          'K = -M^2/(EG - F^2) (H the half-sum)')
    cos2 = F ** 2 / (E * G)
    check(zero(cos2 - H ** 2 / (H ** 2 - K)),
          '24.18: cos^2 phi = H^2/(H^2 - K)')
    check(zero(K + H ** 2 * (1 - cos2) / cos2),
          '24.18: K = -H^2 tg^2 phi')
    Hs = 2 * H
    check(zero(cos2 - Hs ** 2 / (Hs ** 2 - 4 * K))
          and zero(K + Hs ** 2 / 4 * (1 - cos2) / cos2),
          '24.18: with H the sum of the principal curvatures: '
          'cos^2 phi = H^2/(H^2 - 4K), K = -(H^2/4) tg^2 phi')
    u, v, a, lam, C = var('u v a lam C')
    assume(a != 0)
    assume(lam != 0)
    r = vector([u * cos(v), u * sin(v), a * cos(lam * v)])
    Ee, Ff, Gg, l, m, n = forms(r, u, v)
    check(zero(l) and zero(m - a * lam * sin(lam * v))
          and zero(n + a * lam ** 2 * u * cos(lam * v)),
          '24.19: L = 0, M ~ a λ sin λv, N ~ -a λ^2 u cos λv')
    uu = sqrt(C * sin(lam * v))
    asym = (l * uu.diff(v) ** 2 + 2 * m * uu.diff(v) + n).subs(u=uu)
    check(zero(asym),
          '24.19 [363]: v = C1 and u^2 = C2 sin λv are asymptotic')
    r = vector([3 * u + 3 * v, 3 * u ** 2 + 3 * v ** 2,
                2 * u ** 3 + 2 * v ** 3])
    Ee, Ff, Gg, l, m, n = forms(r, u, v)
    check(zero(m) and zero(l + n) and not zero(l),
          '24.20 [363]: du^2 - dv^2 = 0: u + v = C1, u - v = C2')
    x, y, b = var('x y b')
    r = vector([x, y, y * cos(x)])
    Ee, Ff, Gg, l, m, n = forms(r, x, y)
    check(zero(n) and not zero(m),
          '24.21: N = 0, so x = C1 is asymptotic')
    Cc = var('Cc')
    # y^2 sin x = C: dy/dx = -y cos x/(2 sin x)
    yp = -y * cos(x) / (2 * sin(x))
    check(zero(l + 2 * m * yp + n * yp ** 2)
          and zero(diff(y ** 2 * sin(x), x) + diff(y ** 2 * sin(x), y) * yp),
          '24.21 [363]: y^2 sin x = C2 is asymptotic')
    r = vector([a / 2 * (u + v), b / 2 * (u - v), u * v / 2])
    Ee, Ff, Gg, l, m, n = forms(r, u, v)
    assume(b != 0)
    check(zero(r[0] ** 2 / a ** 2 - r[1] ** 2 / b ** 2 - 2 * r[2])
          and zero(l) and zero(n),
          '24.22 [363]: x = (a/2)(u + v), y = (b/2)(u - v), z = uv/2 lies '
          'on x^2/a^2 - y^2/b^2 = 2z, L = N = 0')
    t = var('t')
    assume(t != 0)
    f = x * y ** 2
    hess = lambda X, d: (f.diff(x, 2) * d[0] ** 2
                         + 2 * f.diff(x).diff(y) * d[0] * d[1]
                         + f.diff(y, 2) * d[1] ** 2).subs(x=X[0], y=X[1])
    for g, name in ((vector([t, a, a ** 2 * t]), 'γ1'),
                    (vector([t, b / t ** 2, b ** 2 / t ** 3]), 'γ2')):
        check(zero(g[2] - f.subs(x=g[0], y=g[1]))
              and zero(hess(g, g.diff(t))),
              '24.23: %s lies on z = x y^2 and is asymptotic' % name)


def codazzi_jets():
    """24.24: the Codazzi equations on generic 3-jets at the origin."""
    monos = [(1, 0), (0, 1), (2, 0), (1, 1), (0, 2),
             (3, 0), (2, 1), (1, 2), (0, 3)]
    names = ['c%d_%d%d' % (k, i, j) for k in range(3) for (i, j) in monos]
    R = PolynomialRing(QQ, names + ['u', 'v'])
    u, v = R('u'), R('v')
    r = [sum(R('c%d_%d%d' % (k, i, j)) * u ** i * v ** j
             for (i, j) in monos) for k in range(3)]

    def d(p, w, k=1):
        for _ in range(k):
            p = p.derivative(w)
        return p

    def dot(a, b):
        return sum(x * y for x, y in zip(a, b))

    def det(a, b, c):
        return matrix(R, [a, b, c]).det()

    ru = [d(x, u) for x in r]
    rv = [d(x, v) for x in r]
    ruu = [d(x, u, 2) for x in r]
    ruv = [d(d(x, u), v) for x in r]
    rvv = [d(x, v, 2) for x in r]
    E, F, G = dot(ru, ru), dot(ru, rv), dot(rv, rv)
    l, m, n = det(ruu, ru, rv), det(ruv, ru, rv), det(rvv, ru, rv)
    at0 = lambda p: p.subs({u: 0, v: 0})
    g = [[E, F], [F, G]]
    gu = [[d(x, u) for x in row] for row in g]
    gv = [[d(x, v) for x in row] for row in g]
    dg = [gu, gv]
    g0 = [[at0(x) for x in row] for row in g]
    dg0 = [[[at0(x) for x in row] for row in mat] for mat in dg]
    W2 = g0[0][0] * g0[1][1] - g0[0][1] ** 2
    adj = [[g0[1][1], -g0[0][1]], [-g0[1][0], g0[0][0]]]

    def WG(a, i, j):
        """W^2 Γ^a_ij at the origin (a, i, j in 0, 1)."""
        return sum(adj[a][b] * (dg0[i][b][j] + dg0[j][b][i] - dg0[b][i][j])
                   for b in range(2)) / 2

    W2u = at0(d(E * G - F ** 2, u))
    W2v = at0(d(E * G - F ** 2, v))
    l0, m0, n0 = at0(l), at0(m), at0(n)
    lhs1 = (at0(d(l, v)) - at0(d(m, u))) * W2 - (l0 * W2v - m0 * W2u) / 2
    rhs1 = (l0 * WG(0, 0, 1) + m0 * (WG(1, 0, 1) - WG(0, 0, 0))
            - n0 * WG(1, 0, 0))
    lhs2 = (at0(d(m, v)) - at0(d(n, u))) * W2 - (m0 * W2v - n0 * W2u) / 2
    rhs2 = (l0 * WG(0, 1, 1) + m0 * (WG(1, 1, 1) - WG(0, 0, 1))
            - n0 * WG(1, 0, 1))
    check(lhs1 == rhs1 and lhs1 != 0,
          '24.24: Codazzi L_v - M_u = L Γ^1_12 + M(Γ^2_12 - Γ^1_11) - '
          'N Γ^2_11 on generic 3-jets')
    check(lhs2 == rhs2 and lhs2 != 0,
          '24.24: Codazzi M_v - N_u = L Γ^1_22 + M(Γ^2_22 - Γ^1_12) - '
          'N Γ^2_12 on generic 3-jets')


def codazzi_asymptotic():
    """24.24, 24.25 with generic functions."""
    u, v = var('u v')
    E, F, G, M = (function(s)(u, v) for s in ('E', 'F', 'G', 'M'))
    g = matrix(SR, [[E, F], [F, G]])
    Gm = christoffel(g, [u, v])
    W2 = E * G - F ** 2
    Eu, Ev, Fu, Fv, Gu, Gv = (E.diff(u), E.diff(v), F.diff(u), F.diff(v),
                              G.diff(u), G.diff(v))
    # with L = N = 0: M_u = M (Γ^1_11 - Γ^2_12), M_v = M (Γ^2_22 - Γ^1_12)
    first = (2 * F * (Ev - Fu) - (E * Gu - G * Eu)) / (2 * W2)
    second = -(2 * F * (Fv - Gu) - (E * Gv - G * Ev)) / (2 * W2)
    check(zero(Gm[0][0][0] - Gm[1][0][1] - first),
          '24.24 [363]: the first printed equation 2(EG - F^2) M_u - '
          '(2F(E_v - F_u) - (EG_u - GE_u)) M = 0')
    check(zero(Gm[1][1][1] - Gm[0][0][1] - second),
          '24.24: the second equation with "+": 2(EG - F^2) M_v + '
          '(2F(F_v - G_u) - (EG_v - GE_v)) M = 0 (C170)')
    refuted(zero(Gm[1][1][1] - Gm[0][0][1] + second),
            '24.24: printed "-" in the second equation')
    # d ln|K| = 2 dM/M - d(W^2)/W^2
    dlnK_u = 2 * (Gm[0][0][0] - Gm[1][0][1]) - W2.diff(u) / W2
    dlnK_v = 2 * (Gm[1][1][1] - Gm[0][0][1]) - W2.diff(v) / W2
    check(zero(dlnK_u - 2 * (F * Ev - E * Gu) / W2),
          '24.24 (problem): d ln|K|/du = 2(F E_v - E G_u)/(EG - F^2)')
    check(zero(dlnK_v - 2 * (F * Gu - G * Ev) / W2),
          '24.24 (problem): d ln|K|/dv = 2(F G_u - G E_v)/(EG - F^2)')
    # 24.25: the linear system in (E_v, G_u) has determinant F^2 - EG != 0
    e, f, gg = var('e f gg')
    Msys = matrix(SR, [[f, -e], [-gg, f]])
    check(zero(Msys.det() - (f ** 2 - e * gg)),
          '24.25 [363]: K = const iff F E_v - E G_u = F G_u - G E_v = 0, a '
          'system with determinant F^2 - EG != 0: E_v = G_u = 0 (C171)')
    # the Chebyshev condition: the u-side lengths do not depend on v
    vv = var('vv')
    side = lambda Ex, v0: integrate(sqrt(Ex.subs(v=v0)), u, 0, 1)
    Ebad = 1 + v ** 2
    refuted(zero(side(Ebad, 0) - side(Ebad, 1)),
            '24.25: printed "E_u = G_v = 0": E = 1 + v^2, G = 1 satisfy it, '
            'but the sides v = 0 and v = 1 of the coordinate square have '
            'lengths 1 and sqrt 2')
    Egood = 1 + u ** 2
    check(zero(side(Egood, 0) - side(Egood, 1)),
          '24.25: E = 1 + u^2, G = 1 (E_v = G_u = 0): equal opposite sides')


def beltrami_enneper():
    """24.26, 24.66, 24.67, 24.68."""
    e11, e12, e22, b11, b12, b22 = var('e11 e12 e22 b11 b12 b22')
    I = matrix(SR, [[e11, e12], [e12, e22]])
    II = matrix(SR, [[b11, b12], [b12, b22]])
    S = I.inverse() * II
    III = II * I.inverse() * II
    H, K = S.trace(), S.det()
    check(all(zero(x) for x in (III - H * II + K * I).list()),
          '24.26 [364]: III = H II - K I with H the trace of I^-1 II '
          '(Cayley-Hamilton)')
    k1, k2, th = var('k1 k2 th')
    # principal frame: II = diag(k1, k2); asymptotic t = (cos th, +-sin th)
    for sgn in (1, -1):
        tt = vector([cos(th), sgn * sin(th)])
        Jt = vector([-sgn * sin(th), cos(th)])
        tau = k1 * tt[0] * Jt[0] + k2 * tt[1] * Jt[1]
        if sgn == 1:
            tau_plus = tau
        else:
            tau_minus = tau
    # on the asymptotic direction k1 cos^2 + k2 sin^2 = 0
    k2v = -k1 * cos(th) ** 2 / sin(th) ** 2
    check(zero((tau_plus + tau_minus).subs(k2=k2v))
          and zero((tau_plus ** 2 + k1 * k2).subs(k2=k2v)),
          '24.26: the two asymptotic directions have geodesic torsions '
          '+-sqrt(-K): equal moduli, opposite signs, square |K|')
    # III/I = -K on an asymptotic direction
    x1, x2 = var('x1 x2')
    w = vector([x1, x2])
    IIw = w * II * w
    check(zero((w * III * w - H * IIw + K * (w * I * w))),
          '24.26: hence III/I = -K where II = 0')
    u, v = var('u v')
    om = function('om')(u, v)
    g = matrix(SR, [[1, cos(om)], [cos(om), 1]])
    Kc = gauss_curvature(g, [u, v])
    check(zero(Kc + om.diff(u).diff(v) / sin(om)),
          '24.66, 24.67 [366]: ds^2 = du^2 + 2 cos ω du dv + dv^2 has '
          'K = -ω_uv/sin ω; K = -1 is ω_uv = sin ω')
    lam = function('lam')(u, v)
    g = matrix(SR, [[lam, 0], [0, lam]])
    Gm = christoffel(g, [u, v])
    check(zero(Gm[0][0][0] - Gm[1][0][1]) and zero(Gm[1][1][1] - Gm[0][0][1]),
          '24.68: isometric coordinates (E = G, F = 0) with L = N = 0: '
          'Codazzi gives M_u = M_v = 0, M = const; H = (EN + GL)/2W^2 = 0')


def curvature_lines():
    """24.28-24.31, 24.33, 24.42."""
    u, v, a, C = var('u v a C')
    assume(a > 0)
    for sgn in (1, -1):
        vv = C - sgn * log(u + sqrt(u ** 2 + a ** 2))
        check(zero(1 - (u ** 2 + a ** 2) * vv.diff(u) ** 2),
              '24.28 [364]: v = C %s ln(u + sqrt(u^2 + a^2)) solves '
              'du^2 - (u^2 + a^2) dv^2 = 0' % ('-' if sgn > 0 else '+'))
    s, t = var('s t')
    c1, c2 = function('c1')(s), function('c2')(s)
    r = vector([c1, c2, t])
    E, F, G, l, m, n = forms(r, s, t)
    check(zero(F) and zero(m),
          '24.29 [364]: a cylinder (c1(s), c2(s), t): F = M = 0, the '
          'generators and the orthogonal sections are curvature lines')
    al, be = function('al')(s), function('be')(s)
    cvec = vector([sin(al) * cos(be), sin(al) * sin(be), cos(al)])
    r = t * cvec
    E, F, G, l, m, n = forms(r, s, t)
    check(zero(F) and zero(m),
          '24.30 [364]: a cone t c(s), |c| = 1: F = M = 0, the generators '
          'and the spheres t = const about the vertex give curvature lines')
    Rr = var('Rr')
    assume(Rr > 0)
    sph = vector([Rr * cos(v) * cos(u), Rr * cos(v) * sin(u), Rr * sin(v)])
    E, F, G, l, m, n = forms(sph, u, v)
    assume(cos(v) > 0)
    ratio = l / (E * Rr ** 2 * cos(v))
    check(zero(m / (Rr ** 2 * cos(v)) - ratio * F)
          and zero(n / (Rr ** 2 * cos(v)) - ratio * G)
          and not zero(ratio),
          '24.31 [364]: on the sphere II is proportional to I (on the '
          'plane II = 0)')
    Ee, Gg, Ll, Nn = var('Ee Gg Ll Nn')
    Sop = matrix(SR, [[Ee, 0], [0, Gg]]).inverse() \
        * matrix(SR, [[Ll, 0], [0, Nn]])
    check(set(Sop.eigenvalues()) == {Ll / Ee, Nn / Gg},
          '24.33: with F = M = 0 the principal curvatures are L/E, N/G')
    rho = var('rho')
    hel = vector([a * sinh(rho) * cos(v), a * sinh(rho) * sin(v), a * v])
    cat = vector([a * cosh(rho) * cos(v), a * cosh(rho) * sin(v), a * rho])
    fh = forms(hel, rho, v)
    fc = forms(cat, rho, v)
    check(all(zero(x - y) for x, y in zip(fh[:3], fc[:3])),
          '24.42: the helicoid (a sh ρ cos v, a sh ρ sin v, av) and the '
          'catenoid (a ch ρ cos v, a ch ρ sin v, aρ) have equal first forms')
    dr, dv = var('dr dv')
    asym_h = fh[3] * dr ** 2 + 2 * fh[4] * dr * dv + fh[5] * dv ** 2
    curv_c = principal_equation(*fc[:3], *fc[3:], dr, dv)
    asym_c = fc[3] * dr ** 2 + 2 * fc[4] * dr * dv + fc[5] * dv ** 2
    curv_h = principal_equation(*fh[:3], *fh[3:], dr, dv)
    def proportional(Q1, Q2):
        q1, q2 = Q1.subs(dr=1, dv=2), Q2.subs(dr=1, dv=2)
        return not zero(q2) and zero(Q1 * q2 - Q2 * q1)

    check(proportional(asym_h, curv_c) and proportional(asym_c, curv_h)
          and proportional(asym_h, dr * dv)
          and proportional(asym_c, dr ** 2 - dv ** 2),
          '24.42: asymptotic lines of each are the curvature lines of the '
          'other (dρ dv = 0 and dρ^2 - dv^2 = 0)')


def ruled_surfaces():
    """24.47-24.49, 24.52, 24.54, 24.56 а) case 1."""
    s, tau = var('s tau')
    al, be = function('al')(s), function('be')(s)
    lvec = vector([cos(al) * cos(be), cos(al) * sin(be), sin(al)])
    rvec = vector([function('r%d' % i)(s) for i in range(3)])
    tfun = function('tt')(s)
    Rvec = rvec - tfun * lvec
    expr = Rvec.diff(s).dot_product(lvec).subs(
        {tfun.diff(s): lvec.dot_product(rvec.diff(s))})
    check(zero(expr),
          '24.47 [364]: R = r - t(s) l with t\' = <l, r\'>, |l| = 1: '
          '<R\', l> = 0, R is the new directrix orthogonal to the '
          'generators')
    t = var('t')
    check(all(zero(a - b) for a, b in zip(rvec + t * lvec,
                                          Rvec + (t + tfun) * lvec)),
          '24.47: r + t l = R + τ l for τ = t + t(s)')
    # 24.48, 24.49
    u, v = var('u v')
    g = matrix(SR, [[1, 0], [0, 1]])
    Gm = christoffel(g, [u, v])
    check(all(zero(Gm[a][i][j]) for a in range(2) for i in range(2)
              for j in range(2)),
          '24.48, 24.49 [364]: E = G = 1 (natural parameters); with F = 0 '
          'the metric is flat with Γ = 0, so Codazzi gives L_v = 0, N_u = 0 '
          'and Gauss LN = 0')
    cyl = vector([arcsinh(u), sqrt(1 + u ** 2), v])
    E, F, G, l, m, n = forms(cyl, u, v)
    W = sqrt(E * G - F ** 2)
    Hc = (E * n - 2 * F * m + G * l) / (2 * W ** 3)
    check(zero(E - 1) and zero(F) and zero(G - 1) and zero(m),
          '24.49: the cylinder over the catenary (arsh u, sqrt(1 + u^2)) '
          'has E = G = 1, F = M = 0')
    refuted(zero(Hc.diff(u)),
            '24.49: printed "Прямой круговой цилиндр": this cylinder has '
            'H = 1/(2(1 + u^2)) up to sign, not constant')
    check(zero(Hc ** 2 - 1 / (4 * (1 + u ** 2) ** 2)),
          '24.49: its mean curvature is +-1/(2(1 + u^2))')
    # jets of a ruled surface r(s) + t l(s) at a point
    nm = ['p%d' % i for i in range(3)] + ['pp%d' % i for i in range(3)] \
        + ['q%d' % i for i in range(3)] + ['w%d' % i for i in range(3)] \
        + ['ww%d' % i for i in range(3)]
    Rg = PolynomialRing(QQ, nm + ['t'])
    tt_ = Rg('t')
    rp = vector(Rg, [Rg('p%d' % i) for i in range(3)])
    rpp = vector(Rg, [Rg('pp%d' % i) for i in range(3)])
    lv = vector(Rg, [Rg('q%d' % i) for i in range(3)])
    lp = vector(Rg, [Rg('w%d' % i) for i in range(3)])
    lpp = vector(Rg, [Rg('ww%d' % i) for i in range(3)])
    Xs, Xt = rp + tt_ * lp, lv
    Xss, Xst = rpp + tt_ * lpp, lp
    E = Xs.dot_product(Xs)
    F = Xs.dot_product(Xt)
    G = Xt.dot_product(Xt)
    l = matrix(Rg, [list(Xss), list(Xs), list(Xt)]).det()
    m = matrix(Rg, [list(Xst), list(Xs), list(Xt)]).det()
    W2 = E * G - F ** 2
    cr = lv.cross_product(lp)
    check(m == matrix(Rg, [list(lp), list(rp), list(lv)]).det()
          and m.degree(tt_) == 0,
          '24.52 [364]: N = 0 and M W = (l\', r\', l) does not depend on t')
    check(W2.degree(tt_) == 2
          and W2.coefficient({tt_: 2}) == cr.dot_product(cr),
          '24.52: EG - F^2 has degree 2 in t with the leading coefficient '
          '|l x l\'|^2, so K = -(l\', r\', l)^2/(EG - F^2)^2 -> 0 unless '
          'l\' || l; K = const forces K = 0 (developable)')
    P = G * l - 2 * F * m
    check(P.degree(tt_) <= 2 and (W2 ** 3).coefficient({tt_: 6})
          == cr.dot_product(cr) ** 3,
          '24.54: 2H (EG - F^2)^(3/2) = G l - 2F m has degree <= 2 in t, '
          '(EG - F^2)^3 the t^6 coefficient |l x l\'|^6: H = const forces '
          'H = 0 or l\' || l')
    # developable case of 24.56 а): l' = λ r' + μ l
    lam_, mu_ = var('lam_ mu_')
    Rh = PolynomialRing(QQ, nm + ['t', 'lam_', 'mu_'])
    tt2, la, mu = Rh('t'), Rh('lam_'), Rh('mu_')
    rp2 = vector(Rh, [Rh('p%d' % i) for i in range(3)])
    rpp2 = vector(Rh, [Rh('pp%d' % i) for i in range(3)])
    lv2 = vector(Rh, [Rh('q%d' % i) for i in range(3)])
    lpp2 = vector(Rh, [Rh('ww%d' % i) for i in range(3)])
    lp2 = la * rp2 + mu * lv2
    Xs2 = rp2 + tt2 * lp2
    l2 = matrix(Rh, [list(rpp2 + tt2 * lpp2), list(Xs2), list(lv2)]).det()
    m2 = matrix(Rh, [list(lp2), list(Xs2), list(lv2)]).det()
    W22 = Xs2.dot_product(Xs2) * lv2.dot_product(lv2) \
        - Xs2.dot_product(lv2) ** 2
    nu = rp2.cross_product(lv2)
    check(m2 == 0
          and l2 == (1 + la * tt2) * (rpp2 + tt2 * lpp2).dot_product(nu)
          and W22 == (1 + la * tt2) ** 2 * nu.dot_product(nu),
          '24.56 а) [365], K = 0: for a developable surface (l\' = λ r\' + '
          'μ l) 2H(EG - F^2) = |l|^2 <r\'\' + t l\'\', ν>/|ν| up to sign is '
          'linear in t, while EG - F^2 = (1 + λt)^2 |ν|^2; H = const != 0 '
          'forces λ = 0, then l\' = 0 (|l| = 1): a cylinder over a circle')
    # the circular cylinder, the plane and the helicoid
    Rr, a = var('Rr a')
    assume(Rr > 0)
    Hof = {}
    for surf, Hval, name in (
            (vector([Rr * cos(s), Rr * sin(s), t]), 1 / (2 * Rr),
             'right circular cylinder'),
            (vector([s, t, 0]), 0, 'plane'),
            (vector([t * cos(s), t * sin(s), a * s]), 0, 'helicoid')):
        E, F, G, l, m, n = forms(surf, s, t)
        Hs = (E * n - 2 * F * m + G * l) / (2 * (E * G - F ** 2)
                                            ** QQ((3, 2)))
        Hof[name] = Hs
        check(zero(Hs ** 2 - Hval ** 2),
              '24.54: the %s is ruled with constant |H| = %s'
              % (name, Hval))
    # the printed reading: a ruled surface with constant H is a plane or a
    # helicoid, both minimal; the circular cylinder would have H = 0
    refuted(zero(Hof['right circular cylinder']),
            '24.54: printed "за исключением плоскости и геликоида" (the '
            'right circular cylinder has constant H = 1/(2R) != 0)')


def extrinsic():
    """24.56 а) case 2, б), в)."""
    E, G, H, K = var('E G H K')
    assume(E > 0)
    assume(G > 0)
    for sgn in (1, -1):
        Ls = E * (H - sgn * sqrt(H ** 2 - K))
        Ns = G * (H + sgn * sqrt(H ** 2 - K))
        check(zero((Ls / E + Ns / G) / 2 - H)
              and zero(Ls * Ns / (E * G) - K),
              '24.56 а) [365]: L = E(C2 -+ sqrt(H^2 - K)), N = G(C2 +- '
              'sqrt(H^2 - K)) solve 2H = L/E + N/G, K = LN/(EG)')
    u, v = var('u v')
    Ef, Gf, Lf, Nf = (function(s)(u, v) for s in ('Ef', 'Gf', 'Lf', 'Nf'))
    Gm = christoffel(matrix(SR, [[Ef, 0], [0, Gf]]), [u, v])
    # Codazzi with F = M = 0: L_v = L Γ^1_12 - N Γ^2_11
    rhs = Lf * Gm[0][0][1] - Nf * Gm[1][0][0]
    check(zero(rhs - Ef.diff(v) * (Lf / Ef + Nf / Gf) / 2),
          '24.56 а): in curvature-line coordinates Codazzi reads '
          'L_v = H E_v (the printed L_v = C2 E_v)')
    al, be, u1, u2, v1, v2, R1, R2 = var('al be u1 u2 v1 v2 R1 R2')
    Rot = matrix(SR, [[cos(al), sin(al), 0, 0], [-sin(al), cos(al), 0, 0],
                      [0, 0, cos(be), sin(be)], [0, 0, -sin(be), cos(be)]])
    P1 = vector([R1 * cos(u1), R1 * sin(u1), R2 * cos(v1), R2 * sin(v1)])
    P2 = vector([R1 * cos(u2), R1 * sin(u2), R2 * cos(v2), R2 * sin(v2)])
    img = (Rot * P1).subs(al=u1 - u2, be=v1 - v2)
    check(all(zero(a - b) for a, b in zip(img, P2))
          and all(zero(x) for x in (Rot.transpose() * Rot
                                    - identity_matrix(4)).list()),
          '24.56 б) [365]: the printed rotation with α = u1 - u2, '
          'β = v1 - v2 is orthogonal and takes the point (u1, v1) to (u2, v2)')
    T = vector([R1 * cos(u), R1 * sin(u), R2 * cos(v), R2 * sin(v)])
    g = matrix(SR, [[T.diff(u).dot_product(T.diff(u)),
                     T.diff(u).dot_product(T.diff(v))],
                    [T.diff(v).dot_product(T.diff(u)),
                     T.diff(v).dot_product(T.diff(v))]])
    check(zero(g[0, 0] - R1 ** 2) and zero(g[0, 1])
          and zero(g[1, 1] - R2 ** 2),
          '24.56 б): the metric R1^2 du^2 + R2^2 dv^2 is flat')
    check(zero(2 * (1 / sqrt(2)) ** 2 - 1),
          '24.56 б): |z| = |w| on |z|^2 + |w|^2 = 1 gives R1 = R2 = 1/sqrt 2')
    x, y, z = var('x y z')
    ver = vector([x * y / sqrt(3), y * z / sqrt(3), x * z / sqrt(3),
                  (x ** 2 - y ** 2) / (2 * sqrt(3)),
                  (x ** 2 + y ** 2 - 2 * z ** 2) / 6])
    check(all(zero(a - a.subs(x=-x, y=-y, z=-z)) for a in ver),
          '24.56 в): the Veronese map is even (defined on RP^2)')
    s11, s22, s12, s13, s23 = var('s11 s22 s12 s13 s23')
    S = matrix(SR, [[s11, s12, s13], [s12, s22, s23],
                    [s13, s23, -s11 - s22]])
    coords = vector([S[0, 1] / sqrt(3), S[1, 2] / sqrt(3), S[0, 2] / sqrt(3),
                     (S[0, 0] - S[1, 1]) / (2 * sqrt(3)),
                     (S[0, 0] + S[1, 1] - 2 * S[2, 2]) / 6])
    check(zero(coords.dot_product(coords) - (S * S).trace() / 6),
          '24.56 в): the coordinates are an isometry (factor 1/sqrt 6) of '
          'the traceless symmetric matrices with the trace form')
    p = vector([x, y, z])
    S0 = p.column() * p.row() - identity_matrix(3) / 3
    c0 = vector([S0[0, 1] / sqrt(3), S0[1, 2] / sqrt(3), S0[0, 2] / sqrt(3),
                 (S0[0, 0] - S0[1, 1]) / (2 * sqrt(3)),
                 (S0[0, 0] + S0[1, 1] - 2 * S0[2, 2]) / 6])
    check(all(zero(a - b) for a, b in zip(c0, ver)),
          '24.56 в): the Veronese map is p -> coordinates of p p^T - I/3; '
          'p p^T determines +-p, so the map is injective on RP^2, and '
          'rotations of R^3 act by isometries of R^5 (constant geometry)')
    check(zero((ver.dot_product(ver)).subs(z=sqrt(1 - x ** 2 - y ** 2))
               - QQ(1) / 9),
          '24.56 в): the image lies on the sphere sum x_i^2 = 1/9')


def main():
    for group in (text_determinant, conjugate_families,
                  conjugate_to_orthogonal, asymptotic_lines,
                  asymptotic_answers, codazzi_jets, codazzi_asymptotic,
                  beltrami_enneper, curvature_lines, ruled_surfaces,
                  extrinsic):
        forget()            # the assumptions of one group only
        group()
    print('ok section-24: %d checks' % COUNT[0])


if __name__ == '__main__':
    main()
