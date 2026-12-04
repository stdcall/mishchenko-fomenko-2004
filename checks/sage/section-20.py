"""Section 20 (Gaussian and mean curvature): problems on printed pages
150-157, answers on printed pages 343-354.

Run: sage -python checks/sage/section-20.py

The book's mean curvature is H = (EN + GL - 2MF)/(EG - F^2), the sum of the
principal curvatures (answers 20.6, 20.7, 20.13).  Every expected value is
a literal read off the printed page; where the printed reading is wrong it
stays here as a `refuted` check next to the corrected value.

Gaussian curvature of a metric is computed independently of the printed
formulas, from the Christoffel symbols and the Riemann tensor (tested on the
unit sphere).  Space curves are handled in their Frenet frame v, n, b with
v' = k n, n' = -k v + kappa b, b' = -kappa n (k, kappa arbitrary functions of
the arc length s).

Checked (problem or answer number in brackets):

* [20.1-20.4] the printed derivatives, normals and second forms of the two
  hyperboloids, the paraboloid, the cylinder and the cone; the printed
  reading of 20.1 б) with L = -ac/sqrt(...) is refuted.
* [20.5] the right conoid: printed E, F, G, L, M, N and
  K = -f'^2/(u^2 + f'^2)^2 < 0.
* [20.6, 20.7] the surfaces of binormals and of principal normals: every
  printed intermediate vector and coefficient, K and H; the printed
  readings r_su = -k n and M = -kappa/sqrt(...) in 20.6 are refuted.
* [20.8] for the torus of revolution the integral of K dS is 0 and the
  integral of H dS is 4 pi^2 a (radii a > b).
* [20.9] printed E, F, G, n, L, M, N, the curvature-line determinant
  -M(G dv^2 - E du^2), and the first integrals
  u sqrt(a^2 + b^2 + v^2) +- v sqrt(a^2 + b^2 + u^2) = const (the printed
  reading with v^2 under both roots is refuted).
* [20.10, 20.11] the helicoid's printed coefficients and curvature lines
  v = +-ln(u + sqrt(a^2 + u^2)) + C; the printed catenoid is isometric to the
  helicoid with the same (u, v), its second form is
  -a du^2/(u^2 + a^2) + a dv^2, and it vanishes on the images of the
  curvature lines.
* [20.12] the moulding surface: printed E, F, G, the normal, L, M = 0, N.
* [20.13, 20.14] the tubes about a plane and a space curve: printed
  r_s, r_phi, E, F, G, the normal, L, M, N, K, H and the factorization of
  the curvature-line determinant a(1 - ak cos phi)(dphi + kappa ds) ds.
* [20.15] the surface of Enneper type: printed r_u, r_v (the printed
  reading with r_u, r_v interchanged is refuted), E = G, F = 0, the normal,
  L = N = 0, M = 2, the determinant 2(3u^2 + 3v^2 + 1/3)^2 (du^2 - dv^2).
* [20.16-20.19] the formula for orthogonal coordinates (generic E(u, v),
  G(u, v)), K = -(sqrt G)_uu/sqrt G, K = -Laplace(ln B)/(2B) and K = -1 for
  du^2 + e^(2u) dv^2.
* [20.23] the profiles k ch s, k sh s, e^(-s) give curvature -1.
* [20.24] the area elements of the surfaces of revolution: the printed
  H(u, eps) satisfies the area equation; the base point must be u = a
  (the printed h(0) + int_0^u is undefined e.g. for r = u, h = ln u on
  [1, 2]; refuted), and then H(u, 1) = h(u) where h' >= 0.  For the torus
  the family of the answer does not close up (refuted); tori with radii
  A, B, AB = ab, parallels mapped by b(a p + b sin p) = B(A q + B sin q),
  keep the area element.
* [20.26] for a central quadric and a paraboloid the bordered Hessian has
  constant sign on the surface.
* [20.27, 20.28] the Weierstrass representation: E - G - 2iF is the sum of
  the squares F_k'^2, Lambda^2 = sum |F_k'|^2/2; under F -> e^(it) F the
  metric and the normal direction are unchanged.
* [20.30] the printed family M_t is Re(e^(-it) F(e^(it) w)) for
  F = (w - 4w^3/3, -i(w + 4w^3/3), 2w^2); the metric (1 + 4u^2 + 4v^2)^2
  (du^2 + dv^2) does not depend on t; the coordinates are harmonic, so M_t
  is minimal; M_(t + pi) is the mirror image of M_t in the plane z = 0.
* [20.38] K = 2e^(2u^2) for e^(-2u^2)(du^2 + dv^2); the path v = 0 has
  length sqrt(pi); K dS = 2 du dv (the printed reading with integrand
  2e^(2u^2) is refuted).
* [20.39-20.41] the three metrics have constant curvature K.
* [20.43] orthogonal surfaces of revolution have opposite curvatures.

Not established here: proofs left to the reader (20.20, 20.25, 20.29,
20.31-20.37), the completeness questions of 20.39-20.41 and the embeddings
of 20.42 (no printed answers), and 20.21, 20.22 (no printed answers).  For
20.24 the area equation is checked; that the family is smooth and closed
is not (it fails when h' changes sign, e.g. for the torus).
"""
from sage.all import (
    I, QQ, SR, PolynomialRing, diff, exp, function, integrate, limit, log,
    matrix, pi, sqrt, var,
)
from sage.all import cos as Cos, cosh as Ch, sin as Sin, sinh as Sh

COUNT = [0]


def check(condition, label):
    """The book's statement (or our corrected reading) holds."""
    assert bool(condition), label
    COUNT[0] += 1


def refuted(condition, label):
    """The printed reading must fail: it is kept as a refuted check."""
    assert not bool(condition), 'printed reading unexpectedly holds: ' + label
    COUNT[0] += 1


def zero(expr):
    """An exact symbolic expression simplifies to zero."""
    e = SR(expr).simplify_full()
    if bool(e == 0):
        return True
    e = e.simplify_trig().simplify_full()
    if bool(e == 0):
        return True
    return bool(SR(expr).expand().simplify_full() == 0)


def vzero(vec):
    return all(zero(c) for c in vec)


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def cross(a, b):
    return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2],
            a[0] * b[1] - a[1] * b[0])


def sub(a, b):
    return tuple(x - y for x, y in zip(a, b))


def gauss_curvature(g, X):
    """K of the metric matrix g in coordinates X, from the Riemann tensor:
    K = <R(d0, d1) d1, d0>/det g."""
    gi = g.inverse()
    n = 2
    Gam = [[[sum(gi[k, l] * (diff(g[l, j], X[i]) + diff(g[l, i], X[j])
                             - diff(g[i, j], X[l])) for l in range(n)) / 2
             for j in range(n)] for i in range(n)] for k in range(n)]

    def Riem(l, i, j, k):  # R(d_j, d_k) d_i = R^l_ijk d_l
        return (diff(Gam[l][k][i], X[j]) - diff(Gam[l][j][i], X[k])
                + sum(Gam[m][k][i] * Gam[l][j][m] - Gam[m][j][i] * Gam[l][k][m]
                      for m in range(n)))
    num = sum(g[0, l] * Riem(l, 1, 0, 1) for l in range(n))
    return num / g.det()


def metric_K(E, F, G, u, v):
    return gauss_curvature(matrix(SR, [[E, F], [F, G]]), [u, v])


def forms(r, u, v):
    ru = [diff(x, u) for x in r]
    rv = [diff(x, v) for x in r]
    return ru, rv


# ---------------------------------------------------------------- frames

s = var('s')
kf = function('k')(s)
tf = function('kappa')(s)


def fd(vec):
    """d/ds of cv v + cn n + cb b in the Frenet frame."""
    cv, cn, cb = vec
    return (diff(cv, s) - cn * kf,
            diff(cn, s) + cv * kf - cb * tf,
            diff(cb, s) + cn * tf)


# ---------------------------------------------------------------- 20.1-20.5

def second_forms():
    u, v, a, c, k, R = var('u v a c k R')
    assumptions = []
    # 20.1 а)
    r = (a * Ch(u) * Cos(v), a * Ch(u) * Sin(v), c * Sh(u))
    ru, rv = forms(r, u, v)
    check(vzero(sub(ru, (a * Sh(u) * Cos(v), a * Sh(u) * Sin(v), c * Ch(u))))
          and vzero(sub(cross(ru, rv), (-a * c * Ch(u) ** 2 * Cos(v),
                                        -a * c * Ch(u) ** 2 * Sin(v),
                                        a ** 2 * Ch(u) * Sh(u)))),
          '20.1 а) r_u and r_u x r_v')
    W = sqrt(c ** 2 * Ch(u) ** 2 + a ** 2 * Sh(u) ** 2)
    check(zero(dot(cross(ru, rv), cross(ru, rv)) - (a * Ch(u) * W) ** 2),
          '20.1 а) |r_u x r_v| = a ch u sqrt(c^2 ch^2 u + a^2 sh^2 u)')
    n = tuple(x / W for x in (-c * Ch(u) * Cos(v), -c * Ch(u) * Sin(v),
                              a * Sh(u)))
    L = dot([diff(x, u, 2) for x in r], n)
    M = dot([diff(diff(x, u), v) for x in r], n)
    N = dot([diff(x, v, 2) for x in r], n)
    check(zero(L + a * c / W) and zero(M) and zero(N - a * c * Ch(u) ** 2 / W),
          '20.1 а) II = ac/sqrt(c^2 ch^2 u + a^2 sh^2 u)(-du^2 + ch^2 u dv^2)')
    # 20.1 б)
    r = (a * Sh(u) * Cos(v), a * Sh(u) * Sin(v), c * Ch(u))
    ru, rv = forms(r, u, v)
    check(vzero(sub(cross(ru, rv), (-a * c * Sh(u) ** 2 * Cos(v),
                                    -a * c * Sh(u) ** 2 * Sin(v),
                                    a ** 2 * Ch(u) * Sh(u)))),
          '20.1 б) r_u x r_v')
    W = sqrt(a ** 2 * Ch(u) ** 2 + c ** 2 * Sh(u) ** 2)
    n = tuple(x / W for x in (-c * Sh(u) * Cos(v), -c * Sh(u) * Sin(v),
                              a * Ch(u)))
    L = dot([diff(x, u, 2) for x in r], n)
    M = dot([diff(diff(x, u), v) for x in r], n)
    N = dot([diff(x, v, 2) for x in r], n)
    check(zero(L - a * c / W) and zero(M) and zero(N - a * c * Sh(u) ** 2 / W),
          '20.1 б) II = ac/sqrt(a^2 ch^2 u + c^2 sh^2 u)(du^2 + sh^2 u dv^2)')
    refuted(zero(L + a * c / W), '20.1 б) printed reading L = -ac/sqrt(...)')
    # 20.2
    r = (u * Cos(v), u * Sin(v), u ** 2)
    ru, rv = forms(r, u, v)
    W = sqrt(1 + 4 * u ** 2)
    check(vzero(sub(cross(ru, rv), (-2 * u ** 2 * Cos(v), -2 * u ** 2 * Sin(v),
                                    u))),
          '20.2 r_u x r_v = (-2u^2 cos v, -2u^2 sin v, u)')
    n = tuple(x / W for x in (-2 * u * Cos(v), -2 * u * Sin(v), 1))
    L = dot([diff(x, u, 2) for x in r], n)
    M = dot([diff(diff(x, u), v) for x in r], n)
    N = dot([diff(x, v, 2) for x in r], n)
    check(zero(L - 2 / W) and zero(M) and zero(N - 2 * u ** 2 / W),
          '20.2 II = 2/sqrt(1 + 4u^2)(du^2 + u^2 dv^2)')
    # 20.3
    r = (R * Cos(v), R * Sin(v), u)
    ru, rv = forms(r, u, v)
    n = (-Cos(v), -Sin(v), 0)
    check(vzero(sub(cross(ru, rv), (-R * Cos(v), -R * Sin(v), 0)))
          and zero(dot([diff(x, u, 2) for x in r], n))
          and zero(dot([diff(diff(x, u), v) for x in r], n))
          and zero(dot([diff(x, v, 2) for x in r], n) - R),
          '20.3 II = R dv^2')
    # 20.4
    r = (u * Cos(v), u * Sin(v), k * u)
    ru, rv = forms(r, u, v)
    W = sqrt(1 + k ** 2)
    n = tuple(x / W for x in (-k * Cos(v), -k * Sin(v), 1))
    check(vzero(sub(cross(ru, rv), (-k * u * Cos(v), -k * u * Sin(v), u)))
          and zero(dot([diff(x, u, 2) for x in r], n))
          and zero(dot([diff(diff(x, u), v) for x in r], n))
          and zero(dot([diff(x, v, 2) for x in r], n) - k * u / W),
          '20.4 II = k u dv^2/sqrt(1 + k^2)')
    # 20.5
    f = function('f')(v)
    fp = diff(f, v)
    r = (u * Cos(v), u * Sin(v), f)
    ru, rv = forms(r, u, v)
    E, F, G = dot(ru, ru), dot(ru, rv), dot(rv, rv)
    W = sqrt(u ** 2 + fp ** 2)
    n = tuple(x / W for x in (fp * Sin(v), -fp * Cos(v), u))
    L = dot([diff(x, u, 2) for x in r], n)
    M = dot([diff(diff(x, u), v) for x in r], n)
    N = dot([diff(x, v, 2) for x in r], n)
    check(zero(E - 1) and zero(F) and zero(G - u ** 2 - fp ** 2)
          and vzero(sub(cross(ru, rv), (fp * Sin(v), -fp * Cos(v), u))),
          '20.5 E = 1, F = 0, G = u^2 + f\'^2, r_u x r_v')
    check(zero(L) and zero(M + fp / W) and zero(N - u * diff(f, v, 2) / W),
          '20.5 L = 0, M = -f\'/sqrt(u^2 + f\'^2), N = u f\'\'/sqrt(...)')
    K = (L * N - M ** 2) / (E * G - F ** 2)
    check(zero(K + fp ** 2 / (u ** 2 + fp ** 2) ** 2),
          '20.5 K = -f\'^2/(u^2 + f\'^2)^2 < 0')


def ruled_frenet():
    u = var('u')
    k, t = kf, tf
    kd, td = diff(k, s), diff(t, s)
    # 20.6: r = rho + u b
    rs = (1, -u * t, 0)   # v - u kappa n, from b' = -kappa n
    check(vzero(sub(rs, tuple(x + u * y for x, y in
                              zip((1, 0, 0), fd((0, 0, 1)))))),
          '20.6 r_s = v - u kappa n')
    ru = (0, 0, 1)
    E, F, G = dot(rs, rs), dot(rs, ru), dot(ru, ru)
    check(zero(E - 1 - u ** 2 * t ** 2) and zero(F) and zero(G - 1),
          '20.6 E = 1 + u^2 kappa^2, F = 0, G = 1')
    cr = cross(rs, ru)
    check(vzero(sub(cr, (-u * t, -1, 0))), '20.6 r_s x r_u = -n - u kappa v')
    W = sqrt(1 + u ** 2 * t ** 2)
    m = tuple(x / W for x in cr)
    rss = fd(rs)
    check(vzero(sub(rss, (u * k * t, k - u * td, -u * t ** 2))),
          '20.6 r_ss = u k kappa v + (k - u kappa\') n - u kappa^2 b')
    rsu = (0, -t, 0)
    check(vzero(sub(rsu, tuple(diff(x, u) for x in rs))),
          '20.6 r_su = -kappa n')
    refuted(vzero(sub(tuple(diff(x, u) for x in rs), (0, -k, 0))),
            '20.6 printed reading r_su = -k n')
    L, M, N = dot(rss, m), dot(rsu, m), 0
    check(zero(L + (k * u ** 2 * t ** 2 + k - u * td) / W)
          and zero(M - t / W),
          '20.6 L = -(k u^2 kappa^2 + k - u kappa\')/sqrt(...), '
          'M = kappa/sqrt(1 + u^2 kappa^2)')
    refuted(zero(M + t / W), '20.6 printed reading M = -kappa/sqrt(...)')
    K = (L * N - M ** 2) / (E * G - F ** 2)
    H = (E * N + G * L - 2 * M * F) / (E * G - F ** 2)
    check(zero(K + t ** 2 / (1 + u ** 2 * t ** 2) ** 2),
          '20.6 K = -kappa^2/(1 + u^2 kappa^2)^2')
    check(zero(H + (k + k * u ** 2 * t ** 2 - u * td) / W ** 3),
          '20.6 H = -(k + k u^2 kappa^2 - u kappa\')/(1 + u^2 kappa^2)^(3/2)')
    # 20.7: r = rho + u n
    rs = tuple(x + u * y for x, y in zip((1, 0, 0), fd((0, 1, 0))))
    check(vzero(sub(rs, (1 - k * u, 0, u * t))),
          '20.7 r_s = (1 - ku) v + u kappa b')
    ru = (0, 1, 0)
    E, F, G = dot(rs, rs), dot(rs, ru), dot(ru, ru)
    check(zero(E - (1 - k * u) ** 2 - u ** 2 * t ** 2) and zero(F)
          and zero(G - 1), '20.7 E, F = 0, G = 1')
    cr = cross(rs, ru)
    check(vzero(sub(cr, (-u * t, 0, 1 - k * u))),
          '20.7 r_s x r_u = -u kappa v + (1 - ku) b')
    W = sqrt((1 - k * u) ** 2 + u ** 2 * t ** 2)
    m = tuple(x / W for x in cr)
    rss = fd(rs)
    check(vzero(sub(rss, (-kd * u, k - k ** 2 * u - t ** 2 * u, td * u))),
          '20.7 r_ss = -k\' u v + (k - k^2 u - kappa^2 u) n + kappa\' u b')
    rsu = tuple(diff(x, u) for x in rs)
    check(vzero(sub(rsu, (-k, 0, t))), '20.7 r_su = -k v + kappa b')
    L, M, N = dot(rss, m), dot(rsu, m), 0
    check(zero(L - ((kd * t - k * td) * u ** 2 + td * u) / W)
          and zero(M - t / W), '20.7 L and M = kappa/sqrt(...)')
    K = (L * N - M ** 2) / (E * G - F ** 2)
    H = (E * N + G * L - 2 * M * F) / (E * G - F ** 2)
    check(zero(K + t ** 2 / W ** 4), '20.7 K = -kappa^2/(...)^2')
    check(zero(H - ((kd * t - k * td) * u ** 2 + td * u) / W ** 3),
          '20.7 H = ((k\' kappa - k kappa\') u^2 + kappa\' u)/(...)^(3/2)')


def torus_integrals():
    phi, th, a, b = var('phi th a b')
    # torus ((a + b cos phi) cos th, (a + b cos phi) sin th, b sin phi)
    K = Cos(phi) / (b * (a + b * Cos(phi)))
    H = 1 / b + Cos(phi) / (a + b * Cos(phi))
    dS = b * (a + b * Cos(phi))
    r = ((a + b * Cos(phi)) * Cos(th), (a + b * Cos(phi)) * Sin(th),
         b * Sin(phi))
    ru, rv = forms(r, phi, th)
    E, F, G = dot(ru, ru), dot(ru, rv), dot(rv, rv)
    check(zero(metric_K(E, F, G, phi, th) - K)
          and zero(E * G - F ** 2 - dS ** 2),
          '20.8 torus: K = cos phi/(b(a + b cos phi)), dS = b(a + b cos phi)')
    # principal curvatures 1/b and cos phi/(a + b cos phi) (outer normal)
    n = (Cos(phi) * Cos(th), Cos(phi) * Sin(th), Sin(phi))
    L = -dot([diff(x, phi, 2) for x in r], n)
    N = -dot([diff(x, th, 2) for x in r], n)
    M = -dot([diff(diff(x, phi), th) for x in r], n)
    check(zero((E * N + G * L - 2 * M * F) / (E * G - F ** 2) - H),
          '20.8 torus: H = 1/b + cos phi/(a + b cos phi)')
    IK = integrate(integrate((K * dS).simplify_full(), phi, 0, 2 * pi), th, 0,
                   2 * pi)
    IH = integrate(integrate((H * dS).simplify_full(), phi, 0, 2 * pi), th, 0,
                   2 * pi)
    check(zero(IK), '20.8 integral of K dS over the torus is 0')
    check(zero(IH - 4 * pi ** 2 * a), '20.8 integral of H dS is 4 pi^2 a != 0')


def curvature_lines_paraboloid():
    u, v, a, b = var('u v a b')
    du, dv = var('du dv')
    r = (a / 2 * (u - v), b / 2 * (u + v), u * v / 2)
    ru, rv = forms(r, u, v)
    E, F, G = dot(ru, ru), dot(ru, rv), dot(rv, rv)
    check(zero(E - (a ** 2 + b ** 2 + v ** 2) / 4)
          and zero(F - (b ** 2 - a ** 2 + u * v) / 4)
          and zero(G - (a ** 2 + b ** 2 + u ** 2) / 4),
          '20.9 E, F, G')
    cr = cross(ru, rv)
    check(vzero(sub(cr, (b * (u - v) / 4, -a * (u + v) / 4, a * b / 2))),
          '20.9 r_u x r_v = (b(u - v), -a(u + v), 2ab)/4')
    D = sqrt(a ** 2 * (u + v) ** 2 + b ** 2 * (u - v) ** 2
             + 4 * a ** 2 * b ** 2)
    check(zero(4 * 4 * dot(cr, cr) - D ** 2), '20.9 |4 r_u x r_v| = sqrt(...)')
    n = (b * (u - v) / D, -a * (u + v) / D, 2 * a * b / D)
    L = dot([diff(x, u, 2) for x in r], n)
    M = dot([diff(diff(x, u), v) for x in r], n)
    N = dot([diff(x, v, 2) for x in r], n)
    check(zero(L) and zero(M - a * b / D) and zero(N), '20.9 L = N = 0, '
          'M = ab/sqrt(...)')
    det = matrix(SR, [[dv ** 2, -du * dv, du ** 2], [E, F, G], [L, M, N]]).det()
    check(zero(det + M * (G * dv ** 2 - E * du ** 2))
          and zero(det - a * b * ((a ** 2 + b ** 2 + v ** 2) * du ** 2
                                  - (a ** 2 + b ** 2 + u ** 2) * dv ** 2)
                   / (4 * D)),
          '20.9 the curvature-line determinant')
    c2 = a ** 2 + b ** 2
    for sgn in (1, -1):
        Phi = u * sqrt(c2 + v ** 2) + sgn * v * sqrt(c2 + u ** 2)
        # along du/dv = -sgn sqrt(c2 + u^2)/sqrt(c2 + v^2) Phi is constant
        check(zero(diff(Phi, u) * (-sgn) * sqrt(c2 + u ** 2)
                   + diff(Phi, v) * sqrt(c2 + v ** 2)),
              '20.9 u sqrt(a^2 + b^2 + v^2) %s v sqrt(a^2 + b^2 + u^2) is a '
              'first integral' % ('+' if sgn == 1 else '-'))
    Phi = u * sqrt(c2 + v ** 2) + v * sqrt(c2 + v ** 2)
    refuted(zero(diff(Phi, u) * (-1) * sqrt(c2 + u ** 2)
                 + diff(Phi, v) * sqrt(c2 + v ** 2)),
            '20.9 printed reading with sqrt(a^2 + b^2 + v^2) twice')


def helicoid_catenoid():
    u, v, a = var('u v a')
    r = (u * Cos(v), u * Sin(v), a * v)
    ru, rv = forms(r, u, v)
    E, F, G = dot(ru, ru), dot(ru, rv), dot(rv, rv)
    cr = cross(ru, rv)
    W = sqrt(a ** 2 + u ** 2)
    n = tuple(x / W for x in cr)
    L = dot([diff(x, u, 2) for x in r], n)
    M = dot([diff(diff(x, u), v) for x in r], n)
    N = dot([diff(x, v, 2) for x in r], n)
    check(zero(E - 1) and zero(F) and zero(G - a ** 2 - u ** 2) and zero(L)
          and zero(M + a / W) and zero(N),
          '20.10 E = 1, F = 0, G = a^2 + u^2, L = N = 0, '
          'M = -a/sqrt(a^2 + u^2)')
    for sgn in (1, -1):
        vv = sgn * log(u + W)
        check(zero(diff(vv, u) ** 2 - 1 / (a ** 2 + u ** 2)),
              '20.10 v = %sln(u + sqrt(a^2 + u^2)) + C solves '
              'du^2 = (a^2 + u^2) dv^2' % ('+' if sgn == 1 else '-'))
    # 20.11
    rc = (W * Cos(v), W * Sin(v), a * log(u + W))
    ru, rv = forms(rc, u, v)
    Ec, Fc, Gc = dot(ru, ru), dot(ru, rv), dot(rv, rv)
    check(zero(Ec - 1) and zero(Fc) and zero(Gc - a ** 2 - u ** 2),
          '20.11 the printed catenoid has the helicoid metric in (u, v)')
    nc = tuple(x / sqrt(dot(cross(ru, rv), cross(ru, rv)))
               for x in cross(ru, rv))
    Lc = dot([diff(x, u, 2) for x in rc], nc)
    Mc = dot([diff(diff(x, u), v) for x in rc], nc)
    Nc = dot([diff(x, v, 2) for x in rc], nc)
    sgn = 1 if zero(Nc - a) else -1   # orientation of the printed form
    check(zero(sgn * Lc + a / (u ** 2 + a ** 2)) and zero(Mc)
          and zero(sgn * Nc - a),
          '20.11 catenoid II = -a du^2/(u^2 + a^2) + a dv^2')
    check(zero(-a / (u ** 2 + a ** 2) + a * (1 / W) ** 2),
          '20.11 II vanishes on dv = +-du/sqrt(a^2 + u^2)')


def moulding_and_tubes():
    u, ph, a = var('u ph a')
    k = kf
    kd = diff(k, s)
    f, g = function('f')(u), function('g')(u)
    fp, gp = diff(f, u), diff(g, u)
    # 20.12: plane curve (kappa = 0), a = b, v x a = -n
    pl = lambda vec: tuple(x.subs({tf: 0}) for x in vec)
    fdp = lambda vec: pl(fd(vec))
    r_s = tuple(x + y for x, y in
                zip((1, 0, 0), tuple(g * c for c in fdp((0, -1, 0)))))
    r_u = (0, -gp, fp)
    check(vzero(sub(r_s, (1 + k * g, 0, 0))), '20.12 r_s = (1 + kg) v')
    E, F, G = dot(r_s, r_s), dot(r_s, r_u), dot(r_u, r_u)
    check(zero(E - (1 + k * g) ** 2) and zero(F)
          and zero(G - fp ** 2 - gp ** 2),
          '20.12 E, F = 0, G')
    cr = cross(r_s, r_u)
    check(vzero(sub(cr, (0, -(1 + k * g) * fp, -(1 + k * g) * gp))),
          '20.12 r_s x r_u = -(1 + kg) g\' a - (1 + kg) f\' n')
    W = sqrt(fp ** 2 + gp ** 2)
    m = (0, -fp / W, -gp / W)
    rss = fdp(r_s)
    rsu = tuple(diff(x, u) for x in r_s)
    ruu = tuple(diff(x, u) for x in r_u)
    check(vzero(sub(rss, (kd * g, k * (1 + k * g), 0)))
          and vzero(sub(rsu, (k * gp, 0, 0))),
          '20.12 r_ss = k\' g v + k(1 + kg) n, r_su = k g\' v')
    L, M, N = dot(rss, m), dot(rsu, m), dot(ruu, m)
    check(zero(L + k * fp * (1 + k * g) / W) and zero(M)
          and zero(N - (fp * diff(g, u, 2) - diff(f, u, 2) * gp) / W),
          '20.12 L, M = 0, N: the coordinate lines are curvature lines')
    # 20.13 / 20.14: r = rho + a n cos phi + a b sin phi
    ds_, dph = var('ds_ dph')
    for plane in (True, False):
        t = 0 if plane else tf
        D = (lambda vec: tuple(x.subs({tf: 0}) for x in fd(vec))) if plane \
            else fd
        off = (0, a * Cos(ph), a * Sin(ph))
        r_s = tuple(x + y for x, y in zip((1, 0, 0), D(off)))
        r_p = tuple(diff(x, ph) for x in off)
        E, F, G = dot(r_s, r_s), dot(r_s, r_p), dot(r_p, r_p)
        q = 1 - a * k * Cos(ph)
        cr = cross(r_s, r_p)
        m = (0, -Cos(ph), -Sin(ph))
        rss, rsp = D(r_s), tuple(diff(x, ph) for x in r_s)
        rpp = tuple(diff(x, ph) for x in r_p)
        L, M, N = dot(rss, m), dot(rsp, m), dot(rpp, m)
        if plane:
            check(vzero(sub(r_s, (q, 0, 0)))
                  and vzero(sub(r_p, (0, -a * Sin(ph), a * Cos(ph)))),
                  '20.13 r_s = v(1 - ak cos phi), r_phi')
            check(zero(E - q ** 2) and zero(F) and zero(G - a ** 2)
                  and vzero(sub(cr, (0, -a * q * Cos(ph), -a * q * Sin(ph)))),
                  '20.13 E, F, G, r_s x r_phi = -a(1 - ak cos phi)(n cos phi '
                  '+ b sin phi)')
            check(vzero(sub(rss, (-a * kd * Cos(ph), k * q, 0)))
                  and vzero(sub(rsp, (a * k * Sin(ph), 0, 0))),
                  '20.13 r_ss, r_s phi')
            check(zero(L + k * q * Cos(ph)) and zero(M) and zero(N - a),
                  '20.13 L = -k(1 - ak cos phi) cos phi, M = 0, N = a')
            K = (L * N - M ** 2) / (E * G - F ** 2)
            H = (E * N + G * L - 2 * M * F) / (E * G - F ** 2)
            check(zero(K + k * Cos(ph) / (a * q)),
                  '20.13 б) K = -k cos phi/(a(1 - ak cos phi))')
            check(zero(H - (1 - 2 * a * k * Cos(ph)) / (a * q)),
                  '20.13 в) H = (1 - 2ak cos phi)/(a(1 - ak cos phi))')
            check(zero(E * N - G * L - a * q),
                  '20.13 г) EN - GL = a(1 - ak cos phi): lines s, phi = const')
        else:
            check(vzero(sub(r_s, (q, -a * t * Sin(ph), a * t * Cos(ph)))),
                  '20.14 r_s = v(1 - ak cos phi) - n a kappa sin phi + '
                  'b a kappa cos phi')
            check(zero(E - q ** 2 - a ** 2 * t ** 2) and zero(F - a ** 2 * t)
                  and zero(G - a ** 2), '20.14 E, F = a^2 kappa, G = a^2')
            check(vzero(sub(cr, (0, -a * q * Cos(ph), -a * q * Sin(ph)))),
                  '20.14 r_s x r_phi = '
                  '-a(1 - ak cos phi)(n cos phi + b sin phi)')
            check(vzero(sub(rss, (-a * kd * Cos(ph) + a * k * t * Sin(ph),
                                  -a * diff(t, s) * Sin(ph) + k * q
                                  - a * t ** 2 * Cos(ph),
                                  a * diff(t, s) * Cos(ph)
                                  - a * t ** 2 * Sin(ph))))
                  and vzero(sub(rsp, (a * k * Sin(ph), -a * t * Cos(ph),
                                      -a * t * Sin(ph)))),
                  '20.14 r_ss, r_s phi')
            check(zero(L - (a * t ** 2 - k * Cos(ph)
                            + a * k ** 2 * Cos(ph) ** 2))
                  and zero(M - a * t) and zero(N - a),
                  '20.14 L = a kappa^2 - k cos phi + a k^2 cos^2 phi, '
                  'M = a kappa, N = a')
            det = matrix(SR, [[dph ** 2, -ds_ * dph, ds_ ** 2], [E, F, G],
                              [L, M, N]]).det()
            check(zero(det - a * q * (dph + t * ds_) * ds_),
                  '20.14 determinant = a(1 - ak cos phi)(dphi + kappa ds) ds')


def enneper_lines():
    u, v, du, dv = var('u v du dv')
    r = (u * (3 * v ** 2 - u ** 2 - QQ(1) / 3), v * (3 * u ** 2 - v ** 2
                                                     - QQ(1) / 3), 2 * u * v)
    ru, rv = forms(r, u, v)
    pru = (3 * v ** 2 - 3 * u ** 2 - QQ(1) / 3, 6 * u * v, 2 * v)
    prv = (6 * u * v, 3 * u ** 2 - 3 * v ** 2 - QQ(1) / 3, 2 * u)
    check(vzero(sub(ru, pru)) and vzero(sub(rv, prv)),
          '20.15 r_u, r_v as printed')
    refuted(vzero(sub(rv, pru)), '20.15 printed reading r_v = (3v^2 - 3u^2 '
            '- 1/3, 6uv, 2v)')
    E, F, G = dot(ru, ru), dot(ru, rv), dot(rv, rv)
    Q = 3 * u ** 2 + 3 * v ** 2 + QQ(1) / 3
    check(zero(E - Q ** 2) and zero(F) and zero(G - Q ** 2),
          '20.15 E = G = (3u^2 + 3v^2 + 1/3)^2, F = 0')
    cr = cross(ru, rv)
    check(vzero(sub(cr, (6 * u ** 2 * v + 6 * v ** 3 + QQ(2) / 3 * v,
                         6 * u ** 3 + 6 * u * v ** 2 + QQ(2) / 3 * u,
                         (QQ(1) / 3 + 3 * u ** 2 + 3 * v ** 2)
                         * (QQ(1) / 3 - 3 * u ** 2 - 3 * v ** 2))))
          and zero(dot(cr, cr) - Q ** 4),
          '20.15 r_u x r_v and its length (3u^2 + 3v^2 + 1/3)^2')
    n = (2 * v / Q, 2 * u / Q, (QQ(1) / 3 - 3 * u ** 2 - 3 * v ** 2) / Q)
    L = dot([diff(x, u, 2) for x in r], n)
    M = dot([diff(diff(x, u), v) for x in r], n)
    N = dot([diff(x, v, 2) for x in r], n)
    check(zero(L) and zero(M - 2) and zero(N), '20.15 L = N = 0, M = 2')
    det = matrix(SR, [[dv ** 2, -du * dv, du ** 2], [E, F, G], [L, M, N]]).det()
    check(zero(det - 2 * Q ** 2 * (du ** 2 - dv ** 2)),
          '20.15 determinant 2(3u^2 + 3v^2 + 1/3)^2 (du^2 - dv^2): u +- v = '
          'const')


def curvature_formulas():
    u, v, th, ph = var('u v th ph')
    check(zero(metric_K(1, 0, Sin(th) ** 2, th, ph) - 1),
          'the curvature routine gives 1 on the unit sphere')
    E, G = function('E')(u, v), function('G')(u, v)
    printed = -1 / (2 * sqrt(E * G)) * (diff(diff(E, v) / sqrt(E * G), v)
                                        + diff(diff(G, u) / sqrt(E * G), u))
    check(zero(metric_K(E, 0, G, u, v) - printed),
          '20.16 K = -1/(2 sqrt(EG)){(E_v/sqrt(EG))_v + (G_u/sqrt(EG))_u}')
    check(zero(metric_K(1, 0, G, u, v) + diff(sqrt(G), u, 2) / sqrt(G)),
          '20.17 K = -(sqrt G)_uu/sqrt G')
    B = function('B')(u, v)
    check(zero(metric_K(B, 0, B, u, v)
               + (diff(log(B), u, 2) + diff(log(B), v, 2)) / (2 * B)),
          '20.18 K = -Laplace(ln B)/(2B)')
    check(zero(metric_K(1, 0, exp(2 * u), u, v) + 1), '20.19 K = -1')
    # 20.23: unit-speed profiles rho(s), K = -rho''/rho
    kk = var('kk')
    for name, rho in [('spool', kk * Ch(s)), ('top', kk * Sh(s)),
                      ('pseudosphere', exp(-s))]:
        check(zero(metric_K(1, 0, rho ** 2, s, v) + 1),
              '20.23 Minding %s: profile radius %s gives K = -1' % (name, rho))
    # 20.38
    lam = exp(-2 * u ** 2)
    K38 = metric_K(lam, 0, lam, u, v)
    check(zero(K38 - 2 * exp(2 * u ** 2)), '20.38 K = 2 e^(2u^2) > 0')
    check(zero(K38 * lam - 2), '20.38 K dS = 2 du dv: the integral is infinite')
    refuted(zero(K38 * lam - 2 * exp(2 * u ** 2)),
            '20.38 printed reading K dS = 2 e^(2u^2) du dv')
    check(zero(integrate(sqrt(lam), u, 0, SR('oo')) * 2 - sqrt(pi)),
          '20.38 the path v = 0 to both ends has length sqrt(pi)')
    # 20.39-20.41 (radial conformal factors)
    r, Kc, A, Bc, a = var('r Kc A Bc a')

    def K_radial(lam_r):
        lap = diff(log(lam_r), r, 2) + diff(log(lam_r), r) / r
        return -lap / (2 * lam_r)
    check(zero(K_radial(1 / (-Kc * r ** 2 * (A + log(1 / r)) ** 2)) - Kc),
          '20.39 a) curvature K')
    check(zero(K_radial(a ** 2 * r ** (2 * a - 2)
                        / (1 - (-Kc / 4) * r ** (2 * a)) ** 2) - Kc),
          '20.40 a) curvature K')
    lam41 = a ** 2 / (r * sqrt(-Kc) * (A * Sin(a * log(r))
                                        + Bc * Cos(a * log(r)))) ** 2
    K41 = K_radial(lam41)
    check(zero((K41 - Kc).subs(Bc=sqrt(1 - A ** 2))),
          '20.41 a) curvature K when A^2 + B^2 = 1')
    # 20.43: z = f(rho) and z = g(rho), g' = -1/f'
    rho = var('rho')
    f = function('f')(rho)
    fp = diff(f, rho)
    Kf = metric_K(1 + fp ** 2, 0, rho ** 2, rho, v)
    check(zero(Kf - fp * diff(f, rho, 2) / (rho * (1 + fp ** 2) ** 2)),
          '20.43 K of z = f(rho) is f\'f\'\'/(rho(1 + f\'^2)^2)')
    gp = -1 / fp
    Kg = gp * diff(gp, rho) / (rho * (1 + gp ** 2) ** 2)
    check(zero(Kg + Kf), '20.43 the orthogonal surface has curvature -K')


def area_bending():
    u, eps, t = var('u eps t')
    r, h = function('r')(u), function('h')(u)
    rp, hp = diff(r, u), diff(h, u)
    Hp = sqrt((1 - eps ** 4) * rp ** 2 + hp ** 2) / eps
    R = eps * r
    check(zero((R * sqrt(diff(R, u) ** 2 + Hp ** 2)) ** 2
               - (r * sqrt(rp ** 2 + hp ** 2)) ** 2),
          '20.24 R = eps r, H\' = sqrt((1 - eps^4) r\'^2 + h\'^2)/eps keep the '
          'area element')
    check(zero(Hp.subs(eps=1) ** 2 - hp ** 2),
          '20.24 at eps = 1, H\'^2 = h\'^2 (so H = h only where h\' >= 0)')
    # base point: the surface is given for a <= u <= b.  For r = u,
    # h = ln u on [1, 2] (h' > 0) the base point a = 1 gives
    # H(u, 1) = h(1) + int_1^u dt/t = h(u); the printed h(0) and int_0^u
    # are undefined there (ln 0, a divergent integral).
    s_ = var('s_')
    prim = integrate(1 / t, t)                  # an antiderivative of 1/t
    check(zero(diff(prim, t) - 1 / t)
          and zero(log(QQ(1)) + prim.subs(t=u) - prim.subs(t=1) - log(u)),
          '20.24 base point u = a: H(u, 1) = h(u) for h = ln u on [1, 2]')
    tail = limit(prim.subs(t=u) - prim.subs(t=s_), s_=0, dir='+')
    refuted(not tail.is_infinity(),
            '20.24 printed h(0) + int_0^u: int_0^u dt/t diverges')
    # the torus r = a + b cos u, h = b sin u (a > b > 0): at eps = 1 the
    # integrand is |h'| = b |cos u|, so H(2pi, 1) - H(0, 1) = 4b while
    # h(2pi) - h(0) = 0: the family neither passes through the torus nor
    # closes up
    uu = var('uu')
    gap = integrate(abs(Cos(uu)), uu, 0, 2 * pi)
    check(gap == 4, '20.24 torus: int_0^2pi |cos u| du = 4')
    refuted(gap == 0, '20.24 torus: the family of the answer closes up')
    # tori with radii A, B, AB = ab: the area element is B(A + B cos q) dq
    # dtheta, and the parallel map b(a p + b sin p) = B(A q + B sin q)
    # preserves it (A > B for B near b)
    a_, b_, B_, p_, q_ = var('a_ b_ B_ p_ q_')
    A_ = a_ * b_ / B_
    lhs = b_ * (a_ * p_ + b_ * Sin(p_))
    rhs = B_ * (A_ * q_ + B_ * Sin(q_))
    tor = lambda A, B, q: (A + B * Cos(q), B * Sin(q))
    rA, hA = tor(A_, B_, q_)
    check(zero(rA ** 2 * (diff(rA, q_) ** 2 + diff(hA, q_) ** 2)
               - (B_ * (A_ + B_ * Cos(q_))) ** 2)
          and zero(diff(lhs, p_) - b_ * (a_ + b_ * Cos(p_)))
          and zero(diff(rhs, q_) - B_ * (A_ + B_ * Cos(q_)))
          and zero(lhs.subs(p_=2 * pi) - rhs.subs(q_=2 * pi)),
          '20.24 torus: tori with AB = ab and the parallels mapped by '
          'b(a p + b sin p) = B(A q + B sin q) keep the area element')


def quadric_types():
    x, y, z, A, B, C, p, q = var('x y z A B C p q')

    def bordered(Fq):
        grad = [diff(Fq, w) for w in (x, y, z)]
        Hm = matrix(SR, [[diff(Fq, w1, w2) for w2 in (x, y, z)]
                         for w1 in (x, y, z)])
        Mb = Hm.augment(matrix(SR, 3, 1, grad)).stack(
            matrix(SR, 1, 4, grad + [0]))
        return Mb.det()
    Fc = x ** 2 / A + y ** 2 / B + z ** 2 / C - 1
    bc = bordered(Fc)
    check(zero(bc.subs(z=sqrt(C * (1 - x ** 2 / A - y ** 2 / B)))
               + 16 / (A * B * C)),
          '20.26 central quadric: bordered Hessian = -16/(ABC) on the surface')
    Fp = x ** 2 / p + y ** 2 / q - 2 * z
    check(zero(bordered(Fp) + 16 / (p * q)),
          '20.26 paraboloid: bordered Hessian = -16/(pq), constant')


def weierstrass():
    R = PolynomialRing(QQ, 'p1,p2,p3,q1,q2,q3,c,s')
    p1, p2, p3, q1, q2, q3, c, sn = R.gens()
    J = R.ideal([c ** 2 + sn ** 2 - 1])
    P, Q = (p1, p2, p3), (q1, q2, q3)      # F_k' = p_k + i q_k
    E = dot(P, P)                          # x_u = Re F' = p
    G = dot(Q, Q)                          # x_v = -Im F' = -q
    F = -dot(P, Q)
    # sum F_k'^2 = (E - G) - 2iF: real and imaginary parts
    check(sum(p ** 2 - q ** 2 for p, q in zip(P, Q)) == E - G
          and sum(2 * p * q for p, q in zip(P, Q)) == -2 * F,
          '20.27 а) sum F_k\'^2 = E - G - 2iF: conformal iff sum F_k\'^2 = 0')
    check(E + G == sum(p ** 2 + q ** 2 for p, q in zip(P, Q)),
          '20.27 б) E + G = sum |F_k\'|^2, so Lambda^2 = sum |F_k\'|^2/2')
    # 20.28: F' -> e^(it) F' = (c p - s q) + i (s p + c q)
    Pt = tuple(c * p - sn * q for p, q in zip(P, Q))
    Qt = tuple(sn * p + c * q for p, q in zip(P, Q))
    # E_t - G_t - 2i F_t = e^(2it)(E - G - 2iF): zero stays zero
    Et, Gt, Ft = dot(Pt, Pt), dot(Qt, Qt), -dot(Pt, Qt)
    check(J.reduce((Et - Gt) - ((c ** 2 - sn ** 2) * (E - G) + 2 * c * sn
                                * 2 * F)) == 0
          and J.reduce(-2 * Ft - (2 * c * sn * (E - G)
                                  - (c ** 2 - sn ** 2) * 2 * F)) == 0,
          '20.28 б) sum (e^(it) F_k\')^2 = e^(2it) sum F_k\'^2: conformal '
          'harmonic coordinates stay, the surfaces stay minimal')
    check(J.reduce(Et + Gt - (E + G)) == 0,
          '20.28 а) Lambda^2 = (E + G)/2 is unchanged: an isometric family')
    nt = cross(Pt, Qt)
    n0 = cross(P, Q)
    check(all(J.reduce(a - b) == 0 for a, b in zip(nt, n0)),
          '20.28 в) Re F\' x Im F\' (the normal direction) is unchanged')


def enneper_family():
    R = PolynomialRing(QQ, 'u,v,c,s')
    u, v, c, sn = R.gens()
    J = R.ideal([c ** 2 + sn ** 2 - 1])
    c2, s2 = c ** 2 - sn ** 2, 2 * c * sn
    X3 = QQ(4) / 3 * u ** 3 - 4 * u * v ** 2
    Y3 = 4 * u ** 2 * v - QQ(4) / 3 * v ** 3
    x = u - X3 * c2 + Y3 * s2
    y = v + X3 * s2 + Y3 * c2
    z = 2 * (u ** 2 - v ** 2) * c - 4 * u * v * sn
    # Re(e^(-it) F(e^(it) w)), computed with real and imaginary parts
    Rc = PolynomialRing(R, 'ii').quotient(PolynomialRing(R, 'ii').gen() ** 2
                                          + 1, 'ii')
    ii = Rc.gen()
    w = u + ii * v
    et, emt = c + ii * sn, c - ii * sn
    W = et * w
    Fs = [W - QQ(4) / 3 * W ** 3, -ii * (W + QQ(4) / 3 * W ** 3), 2 * W ** 2]
    re = [list((emt * f).lift())[0] if (emt * f).lift().degree() >= 0 else 0
          for f in Fs]
    check(all(J.reduce(a - b) == 0 for a, b in zip(re, (x, y, z))),
          '20.30 M_t = Re(e^(-it) F(e^(it) w)), F = (w - 4w^3/3, '
          '-i(w + 4w^3/3), 2w^2)')
    rr = (x, y, z)
    ru = [f.derivative(u) for f in rr]
    rv = [f.derivative(v) for f in rr]
    E, F, G = dot(ru, ru), dot(ru, rv), dot(rv, rv)
    lam = (1 + 4 * u ** 2 + 4 * v ** 2) ** 2
    check(J.reduce(E - lam) == 0 and J.reduce(F) == 0
          and J.reduce(G - lam) == 0,
          '20.30 metric (1 + 4u^2 + 4v^2)^2 (du^2 + dv^2) for every t: '
          'an isometric deformation')
    check(all(f.derivative(u, 2) + f.derivative(v, 2) == 0 for f in rr),
          '20.30 x, y, z harmonic in conformal coordinates: M_t is minimal')
    flip = {c: -c, sn: -sn}
    check(x.subs(flip) == x and y.subs(flip) == y and z.subs(flip) == -z,
          '20.30 M_(t + pi) is the mirror image of M_t in z = 0')


def main():
    second_forms()
    ruled_frenet()
    torus_integrals()
    curvature_lines_paraboloid()
    helicoid_catenoid()
    moulding_and_tubes()
    enneper_lines()
    curvature_formulas()
    area_bending()
    quadric_types()
    weierstrass()
    enneper_family()
    print('ok section-20: %d checks' % COUNT[0])


if __name__ == '__main__':
    main()
