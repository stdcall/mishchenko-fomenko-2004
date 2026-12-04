r"""Exact checks of Section 7 "Manifolds" (Sage).

Run: sage -python checks/sage/section-07.py (plain asserts; do not use -O).
The last line of the output is "ok section-07: N checks".

Book: A. S. Mishchenko, Yu. P. Solov'ev, A. T. Fomenko, Sbornik zadach po
differentsial'noi geometrii i topologii, 2nd ed., Fizmatlit, Moscow, 2004,
Section 7 (problems pp. 51-61, answers pp. 288-296).  Pages are the printed
pages.  The expected values are the book's: formulas, numbers and yes/no
answers written below as literals read off the printed page; our Typst
source is not parsed.  Where the book is wrong, the printed reading is kept
as a refuted check (function `refuted`: the printed reading must fail) next
to the corrected one.  Polynomial identities are checked in polynomial
rings over QQ, QQ(i) or QQ(sqrt 3), modulo the ideal of the defining
equations where the identity holds only on a variety (normal form with
respect to a Groebner basis); rational identities in fraction fields; the
symbolic ring only for trigonometric parametrizations.  No floating point
is used.

What is checked:

  * 7.1 (answer p. 288): for n <= 4 the 2n + 2 charts U_k^(+-) (all
    coordinates but x_k) cover S^n, their inverses land on S^n, and the
    transition from U_k^+ to U_l^+ has Jacobian determinant -x_l/x_k (up
    to the sign of the ordering), nonzero on the overlap; the two-chart
    atlas of the answer ("two charts"): the stereographic charts from the
    two poles, inverse to their parametrizations, with transition
    u -> u/|u|^2 on the overlap;
  * 7.3 (answer p. 288): the charts x_k^(i) of RP^n; for all n <= 6 and
    i < j the corrected transition formulas x_k^(i) = x_k^(j)/x_(i+1)^(j)
    (k <= i), x_(k+1)^(j)/x_(i+1)^(j) (i < k < j), 1/x_(i+1)^(j) (k = j),
    x_k^(j)/x_(i+1)^(j) (k > j); the printed formulas are refuted exactly at
    k = j and k = j + 1 for all n <= 5, i < j < n (for j = n the printed
    list names the nonexistent x_(n+1)^(j)), and hold at every other k.
    The identities are rational, so they hold over CC as well (7.4);
  * 7.8 (p. 52): the corrected pair y = eps x/sqrt(eps^2 - |x|^2),
    x = eps y/sqrt(eps^2 + |y|^2) is mutually inverse between the ball
    |x| < eps and R^n (radial maps: a rational identity in eps^2, |x|^2,
    |y|^2, valid for every n); the printed pair is refuted twice: with the
    printed mixed signs (n = 2, eps = 1, x = (1/2, 1/2)) and, after the sign
    fix alone, with eps = 2 (n = 1, x = 1);
  * 7.9 (answer p. 288): the stereographic projection from (0, 0, 1) to the
    tangent plane z = -1 and its inverse are mutually inverse on S^2 minus
    the pole, and the Jacobian of the inverse has rank 2 everywhere
    (EG - F^2 = (16/(u^2 + v^2 + 4)^2)^2 > 0);
  * 7.12 (p. 289): the rank of the Jacobi matrix of (x, 0) is 1;
  * 7.15 (decisive step of the hint, p. 289): the unit normal of the
    standard torus in its angle coordinates;
  * 7.17: on |z| = |w| on S^3 the induced metric is (dphi^2 + dpsi^2)/2;
    the maps between {|z| <= |w|} and S^1 x D^2 are mutually inverse;
  * 7.18: the Veronese map is even, injective modulo +-1 (the six products
    x^2, ..., xz are linear in x_1, ..., x_5 and x^2 + y^2 + z^2) and an
    immersion: |dF(w)|^2 = |w|^2/3 for w tangent to S^2;
  * 7.19 (p. 289): O(2) is the union of two circles (the minimal primes of
    its ideal);
  * 7.20 (hint, p. 289): the axis-angle matrices are in SO(3), with
    R(u, pi) = R(-u, pi) and R(-u, -theta) = R(u, theta);
  * 7.22-7.26, 7.28-7.31: the identities behind the problems (unit tangent
    vectors as the complex quadric, the frame (p, v, p x v) in SO(3),
    det(A + E) = 4(1 + cos theta) on SO(3) and the half-turns 2uu^T - E,
    the parametrization of the conic, SU(2) = S^3, sum a_ij^2 = n on O(n),
    the complex circle and C minus 0; the point of 7.30 lies in SO(3), the
    vector of 7.31 is tangent);
  * 7.35 (p. 291): "а) Да; б) нет" - the triangle is a cycle, the two
    triangles have a vertex of degree 4;
  * 7.38 (p. 291): x^3 is a smooth increasing bijection with f'(0) = 0;
  * 7.42: the charts x^(2k - 1) are pairwise incompatible and the
    manifolds (R, A_k) are diffeomorphic (k, l <= 4);
  * 7.57 (pp. 56-57, answer p. 291): the band surfaces of two rings glued
    crosswise with p and q half-twists, as ribbon graphs with one vertex
    and two interlaced bands: (even, even) torus with a hole, (odd, odd)
    projective plane with two holes, otherwise Klein bottle with a hole;
    the twist counts read off Figs. 47-51 agree with items а)-д);
    Fig. 120 (p. 289): the gluing of RP^2 makes the side c of square 2
    point down (the printed upward arrow refuted);
  * 7.59 (answer p. 291, Fig. 123): on the torus tilted so that the
    meridian circles in the section are two radii apart in height the
    height function has exactly four critical points: a maximum 2a, a
    minimum -2a and two saddles at height 0, so the slab between the
    planes +-eps (0 < eps < 2a) has Euler characteristic -2 and is the
    torus without the two discs around the extrema; 7.59, 7.60, 7.62: the
    surfaces named have Euler characteristic -2, as the band graphs with
    two vertices of degree 4 drawn in Figs. 54, 55, 57;
  * 7.64, 7.65 (p. 292): in the surface group of genus 3 the classes a and
    ab (and the pairs a, b and a, ab) have different images in the
    abelianization, even up to inversion.

Not checked (no computable answer): 7.2, 7.4 (references to 7.1, 7.3),
7.5, 7.10, 7.14, 7.16, 7.27, 7.34, 7.37, 7.41, 7.43 (hints; 7.43 relies on
7.8, checked), 7.51, 7.58, 7.60, 7.66 (answers by figures); the problems
without answers (7.6, 7.7, 7.11, 7.13, 7.21, 7.32, 7.33, 7.36,
7.39, 7.40, 7.44-7.50, 7.52-7.56, 7.61, 7.63, 7.67-7.70) beyond the
identities listed above.

What these checks do NOT establish.  The topological statements
(homeomorphisms, minimality of atlases, orientability, isotopies) are
reduced to the identities stated; Morse-theoretic and classification
arguments are not formalized.  The ribbon-graph model of 7.57 counts
half-twists modulo 2 and assumes the crosswise (interlaced) gluing of the
figures; the boundary counts of the surfaces of Figs. 54, 55, 57 are not
read off the drawings.  Ranges (n <= 4, 5, 6; k, l <= 4) are exactly
those stated.  Nothing here compares our text with the printed book.
"""
from sage.all import (
    AA, QQ, SR, Graph, PolynomialRing, QuadraticField, assume, cos, diff,
    libgap, matrix, oo, pi, sin, sqrt, var, vector,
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
    """Exact zero test in the symbolic ring (trigonometric expressions)."""
    return bool(SR(e).simplify_full() == 0)


def in_ideal(I, p):
    return I.reduce(p) == 0


def frac_in_ideal(I, f):
    """A rational function vanishes on V(I): its numerator lies in I."""
    return I.reduce(I.ring()(f.numerator())) == 0


# ---------------------------------------------------------------------------
# 7.1, 7.3, 7.8, 7.9: atlases and charts.

def sphere_atlas():
    for n in range(1, 5):
        R = PolynomialRing(QQ, ['y%d' % i for i in range(n)] + ['w'])
        ys, w = list(R.gens()[:n]), R.gens()[n]
        # U_k^+-: coordinates y = (x_j, j != k); x_k = w with
        # w^2 = 1 - |y|^2 (w > 0 on U_k^+, w < 0 on U_k^-).
        I = R.ideal([w ** 2 - (1 - sum(t ** 2 for t in ys))])
        check(in_ideal(I, sum(t ** 2 for t in ys) + w ** 2 - 1),
              '7.1: the inverse of the chart U_k^+- lands on S^%d' % n)
        # Transition U_k -> U_l (l != k): drop y_l, insert x_k = w(y).
        # dw/dy_j = -y_j/w; the Jacobian determinant over Frac(R).
        F = R.fraction_field()
        for l in range(n):
            rows = []
            for j in range(n):
                if j == l:
                    rows.append([F(-t) / F(w) for t in ys])
                else:
                    rows.append([F(1) if m == j else F(0) for m in range(n)])
            dt = matrix(F, rows).det()
            check(dt == -F(ys[l]) / F(w),
                  '7.1: transition U_k -> U_l on S^%d has det -x_l/x_k, '
                  'nonzero on the overlap x_l != 0' % n)
        # Every point of S^n lies in some U_k^+-: sum x_k^2 = 1 > 0.
    # The two stereographic charts: sigma_N(x) = x'/(1 - x_0),
    # sigma_S(x) = x'/(1 + x_0); inverse of sigma_N:
    # u -> ((|u|^2 - 1)/(|u|^2 + 1), 2u/(|u|^2 + 1)).
    for n in range(1, 5):
        R = PolynomialRing(QQ, ['u%d' % i for i in range(n)])
        F = R.fraction_field()
        us = [F(t) for t in R.gens()]
        r2 = sum(t ** 2 for t in us)
        x0 = (r2 - 1) / (r2 + 1)
        xs = [2 * t / (r2 + 1) for t in us]
        check(x0 ** 2 + sum(t ** 2 for t in xs) == 1,
              '7.1: the inverse stereographic chart lands on S^%d' % n)
        check(all(xs[i] / (1 - x0) == us[i] for i in range(n)),
              '7.1: sigma_N inverts its parametrization (n = %d)' % n)
        check(all(xs[i] / (1 + x0) == us[i] / r2 for i in range(n)),
              '7.1: "Минимальный атлас содержит две карты": the transition '
              'sigma_S o sigma_N^(-1) is u/|u|^2, smooth for u != 0 '
              '(n = %d)' % n)


def projective_charts():
    def chart(xs, i, n):
        """x_k^(i), k = 1, ..., n (list index k - 1), p. 288."""
        return ([xs[k - 1] / xs[i] for k in range(1, i + 1)]
                + [xs[k] / xs[i] for k in range(i + 1, n + 1)])

    def corrected(cj, i, j, n, k):
        d = cj[i]                           # x_(i+1)^(j), list index i
        if k <= i:
            return cj[k - 1] / d
        if k < j:
            return cj[k] / d                # x_(k+1)^(j)
        if k == j:
            return 1 / d
        return cj[k - 1] / d                # x_k^(j)

    def printed(cj, i, j, n, k):
        """«…, x_j^(i) = x_(j+1)^(j)/x_(i+1)^(j), x_(j+1)^(i) = 1/x_(i+1)^(j),
        x_(j+2)^(i) = x_(j+2)^(j)/x_(i+1)^(j), …» (j < n)."""
        d = cj[i]
        if k <= i:
            return cj[k - 1] / d
        if k <= j:
            return cj[k] / d                # x_(k+1)^(j)
        if k == j + 1:
            return 1 / d
        return cj[k - 1] / d

    for n in range(1, 7):
        R = PolynomialRing(QQ, ['x%d' % i for i in range(n + 1)])
        F = R.fraction_field()
        xs = [F(t) for t in R.gens()]
        ok = True
        for i in range(n + 1):
            for j in range(i + 1, n + 1):
                ci, cj = chart(xs, i, n), chart(xs, j, n)
                ok = ok and cj[i] == xs[i] / xs[j]
                ok = ok and all(ci[k - 1] == corrected(cj, i, j, n, k)
                                for k in range(1, n + 1))
        check(ok, '7.3 corrected: the transition formulas from the j-th to '
                  'the i-th chart of RP^%d, all i < j' % n)
        if n > 5:
            continue
        for i in range(n + 1):
            for j in range(i + 1, n):
                ci, cj = chart(xs, i, n), chart(xs, j, n)
                good = [k for k in range(1, n + 1)
                        if ci[k - 1] == printed(cj, i, j, n, k)]
                check(set(good) == set(range(1, n + 1)) - {j, j + 1},
                      '7.3 printed: right except at k = j, j + 1 '
                      '(n = %d, i = %d, j = %d)' % (n, i, j))
                refuted(ci[j - 1] == printed(cj, i, j, n, j)
                        or ci[j] == printed(cj, i, j, n, j + 1),
                        '7.3 printed: x_j^(i) = x_(j+1)^(j)/x_(i+1)^(j), '
                        'x_(j+1)^(i) = 1/x_(i+1)^(j) '
                        '(n = %d, i = %d, j = %d)' % (n, i, j))
    # The example n = 3, i = 0, j = 2 of the log.
    R = PolynomialRing(QQ, 'x0,x1,x2,x3')
    F = R.fraction_field()
    x0, x1, x2, x3 = [F(t) for t in R.gens()]
    c0 = [x1 / x0, x2 / x0, x3 / x0]
    c2 = [x0 / x2, x1 / x2, x3 / x2]
    check(c0[1] == 1 / c2[0] and c0[2] == c2[2] / c2[0],
          '7.3, n = 3, i = 0, j = 2: x_2^(0) = 1/x_1^(2), '
          'x_3^(0) = x_3^(2)/x_1^(2)')
    refuted(c0[1] == c2[2] / c2[0],
            '7.3 printed, n = 3, i = 0, j = 2: x_2^(0) = x_3^(2)/x_1^(2)')


def ball_and_space():
    # The maps are radial: y = lam(|x|^2) x, x = mu(|y|^2) y.  With
    # X = |x|^2 < eps^2 and Y = |y|^2 the corrected pair is
    # lam^2 = eps^2/(eps^2 - X), mu^2 = eps^2/(eps^2 + Y), lam, mu > 0.
    R = PolynomialRing(QQ, 'e2,X,Y')
    F = R.fraction_field()
    e2, X, Y = [F(t) for t in R.gens()]
    lam2 = e2 / (e2 - X)
    mu2 = e2 / (e2 + Y)
    # y -> x -> y: X = mu^2 Y, then lam(X) mu(Y) = 1.
    check(lam2.subs(X=mu2 * Y) * mu2 == 1,
          '7.8 corrected: x = eps y/sqrt(eps^2 + |y|^2) followed by '
          'y = eps x/sqrt(eps^2 - |x|^2) is the identity of R^n')
    check(mu2.subs(Y=lam2 * X) * lam2 == 1,
          '7.8 corrected: y(x) followed by x(y) is the identity of the '
          'ball |x| < eps')
    check(e2 - mu2 * Y == e2 ** 2 / (e2 + Y),
          '7.8: |x(y)|^2 = eps^2 - eps^4/(eps^2 + |y|^2) < eps^2: the image '
          'is the open ball of radius eps')
    # The printed pair: y = x/sqrt(eps^2 - |x|^2),
    # x = y/sqrt(eps^2 + (y^1)^2 - ... - (y^n)^2).
    xa = [AA(1) / 2, AA(1) / 2]
    ya = [t / (1 - sum(s ** 2 for s in xa)).sqrt() for t in xa]
    back = [t / (1 + ya[0] ** 2 - ya[1] ** 2).sqrt() for t in ya]
    refuted(back == xa,
            '7.8 printed: x^k = y^k/sqrt(eps^2 + (y^1)^2 - ... - (y^n)^2) '
            'inverts the first formula (n = 2, eps = 1, x = (1/2, 1/2))')
    eps, x1 = AA(2), AA(1)
    y1 = x1 / (eps ** 2 - x1 ** 2).sqrt()
    refuted(y1 / (eps ** 2 + y1 ** 2).sqrt() == x1,
            '7.8 printed with the signs fixed: x = y/sqrt(eps^2 + |y|^2) '
            'inverts y = x/sqrt(eps^2 - |x|^2) (n = 1, eps = 2, x = 1)')
    y1 = eps * x1 / (eps ** 2 - x1 ** 2).sqrt()
    check(eps * y1 / (eps ** 2 + y1 ** 2).sqrt() == x1,
          '7.8 corrected, the same point (n = 1, eps = 2, x = 1): '
          'y = 2/sqrt 3 and back to x = 1')


def stereographic_tangent_plane():
    R = PolynomialRing(QQ, 'u,v')
    F = R.fraction_field()
    u, v = [F(t) for t in R.gens()]
    q = u ** 2 + v ** 2 + 4
    P = [4 * u / q, 4 * v / q, (u ** 2 + v ** 2 - 4) / q]
    check(sum(t ** 2 for t in P) == 1 and P[2] != 1,
          '7.9: the inverse projection lands on S^2 minus the pole (0, 0, 1)')
    check(2 * P[0] / (1 - P[2]) == u and 2 * P[1] / (1 - P[2]) == v,
          '7.9: (2x/(1 - z), 2y/(1 - z)) inverts it (the plane z = -1)')
    S = PolynomialRing(QQ, 'x,y,z')
    x, y, z = S.gens()
    I = S.ideal([x ** 2 + y ** 2 + z ** 2 - 1])
    FS = S.fraction_field()
    uu, vv = 2 * FS(x) / (1 - FS(z)), 2 * FS(y) / (1 - FS(z))
    qq = uu ** 2 + vv ** 2 + 4
    back = [4 * uu / qq - x, 4 * vv / qq - y, (uu ** 2 + vv ** 2 - 4) / qq - z]
    check(all(frac_in_ideal(I, t) for t in back),
          '7.9: the projection followed by its inverse is the identity on '
          'S^2 minus the pole')
    Pu = [t.derivative(R.gens()[0]) for t in P]
    Pv = [t.derivative(R.gens()[1]) for t in P]
    E = sum(t ** 2 for t in Pu)
    G = sum(t ** 2 for t in Pv)
    Fm = sum(s * t for s, t in zip(Pu, Pv))
    check(E == G and E == 16 / q ** 2 and Fm == 0,
          '7.9: the inverse is conformal with factor 16/(u^2 + v^2 + 4)^2, '
          'so its Jacobian has rank 2 everywhere ("ранг матрицы Якоби")')


# ---------------------------------------------------------------------------
# 7.12, 7.15, 7.17, 7.18, 7.38, 7.42: maps.

def maps():
    x, y = var('x y', domain='real')
    J = matrix(SR, [[diff(f, t) for t in (x, y)] for f in (x, SR(0))])
    check(J.rank() == 1, '7.12: "Ранг равен 1"')

    phi, psi = var('phi psi', domain='real')
    Rr, a = var('Rr a', domain='positive')
    r = vector(SR, [(Rr + a * cos(psi)) * cos(phi),
                    (Rr + a * cos(psi)) * sin(phi), a * sin(psi)])
    N = vector(SR, [cos(phi) * cos(psi), sin(phi) * cos(psi), sin(psi)])
    check(zero(N.dot_product(diff(r, phi))) and zero(N.dot_product(
        diff(r, psi))) and zero(N.dot_product(N) - 1),
          '7.15: the Gauss map of the torus is '
          '(cos phi cos psi, sin phi cos psi, sin psi), smooth in the angle '
          'coordinates')

    # 7.17 б): z = e^(i phi)/sqrt 2, w = e^(i psi)/sqrt 2 in R^4.
    M = vector(SR, [cos(phi), sin(phi), cos(psi), sin(psi)]) / sqrt(2)
    Mp, Mq = diff(M, phi), diff(M, psi)
    check(zero(M.dot_product(M) - 1) and zero(Mp.dot_product(Mp) - 1 / 2)
          and zero(Mp.dot_product(Mq)) and zero(Mq.dot_product(Mq) - 1 / 2),
          '7.17 а), б): |z| = |w| on S^3 is the torus (phi, psi) with the '
          'constant metric (dphi^2 + dpsi^2)/2, locally Euclidean')
    # 7.17 в): (z, w) -> (w/|w|, z/|w|) and back (u, zeta) ->
    # (zeta, u)/sqrt(1 + |zeta|^2), zeta = rho e^(i al), u = e^(i th).
    rho, al, th = var('rho al th', domain='real')
    assume(rho >= 0)
    k = 1 / sqrt(1 + rho ** 2)
    zz = vector(SR, [rho * cos(al), rho * sin(al)]) * k
    ww = vector(SR, [cos(th), sin(th)]) * k
    nz2, nw2 = zz.dot_product(zz), ww.dot_product(ww)
    check(zero(nz2 + nw2 - 1) and zero(nz2 / nw2 - rho ** 2),
          '7.17 в): the inverse map lands on S^3 with |z|/|w| = |zeta|, so '
          '|zeta| <= 1 gives |z| <= |w|')
    check(zero(ww[0] / sqrt(nw2) - cos(th)) and zero(ww[1] / sqrt(nw2)
                                                     - sin(th))
          and zero(zz[0] / sqrt(nw2) - rho * cos(al)),
          '7.17 в): (w/|w|, z/|w|) recovers (u, zeta): {|z| <= |w|} is '
          'S^1 x D^2')

    # 7.18: the Veronese surface over QQ(sqrt 3).
    K = QuadraticField(3, 'r3')
    r3 = K.gen()
    S = PolynomialRing(K, 'x,y,z,w1,w2,w3')
    X, Y, Z, w1, w2, w3 = S.gens()
    Fv = [X * Y / r3, Y * Z / r3, X * Z / r3, (X ** 2 - Y ** 2) / (2 * r3),
          (X ** 2 + Y ** 2 - 2 * Z ** 2) / 6]
    check(all(f(-X, -Y, -Z, w1, w2, w3) == f for f in Fv),
          '7.18: the Veronese map is even, so it is defined on RP^2')
    # The six products as linear combinations of x_1, ..., x_5 and
    # x^2 + y^2 + z^2: the coefficient matrix is invertible.
    mons = [X ** 2, Y ** 2, Z ** 2, X * Y, Y * Z, X * Z]
    rows = [[f.monomial_coefficient(m) for m in mons]
            for f in Fv + [X ** 2 + Y ** 2 + Z ** 2]]
    check(matrix(K, rows).det() != 0,
          '7.18: x^2, ..., xz are recovered from the point of the surface, '
          'hence xx^T and the line through (x, y, z): the map is injective '
          'on RP^2')
    I = S.ideal([X ** 2 + Y ** 2 + Z ** 2 - 1, X * w1 + Y * w2 + Z * w3])
    dF = [sum(f.derivative(t) * wt for t, wt in zip((X, Y, Z), (w1, w2, w3)))
          for f in Fv]
    check(in_ideal(I, sum(t ** 2 for t in dF)
                   - (w1 ** 2 + w2 ** 2 + w3 ** 2) / 3),
          '7.18: |dF(w)|^2 = |w|^2/3 for w tangent to S^2: an immersion, '
          'hence (RP^2 compact) a smooth embedding')

    # 7.38: f(x) = x^3.
    R = PolynomialRing(QQ, 'p,q')
    p, q = R.gens()
    check(p ** 3 - q ** 3 == (p - q) * ((p + q / 2) ** 2 + 3 * q ** 2 / 4)
          and diff(x ** 3, x).subs(x=0) == 0,
          '7.38: x^3 is strictly increasing and onto (a smooth '
          'homeomorphism) with f\'(0) = 0, so its inverse x^(1/3) is not '
          'differentiable at 0')

    # 7.42: phi_k(x) = x^(2k - 1); for y > 0 (odd extension to y < 0).
    t = var('t', domain='positive')
    for kk in range(1, 5):
        for ll in range(1, 5):
            if kk == ll:
                continue
            e = QQ(2 * ll - 1) / (2 * kk - 1)
            # phi_l o phi_k^(-1)(y) = y^e; one of y^e, y^(1/e) has the
            # difference quotient y^(e - 1) or y^(1/e - 1) unbounded at 0+.
            ex = min(e, 1 / e) - 1
            check(ex < 0 and (t ** ex).limit(t=0, dir='+') == oo,
                  '7.42: the charts x^%d and x^%d are not compatible'
                  % (2 * kk - 1, 2 * ll - 1))
            # h = phi_l^(-1) o phi_k: (R, A_k) -> (R, A_l) is the identity
            # in the charts: phi_l(h(phi_k^(-1)(y))) = y.
            h = t ** (QQ(2 * kk - 1) / (2 * ll - 1))
            check(zero((h ** (2 * ll - 1)).subs(
                t=t ** (QQ(1) / (2 * kk - 1))) - t),
                  '7.42: (R, A_%d) and (R, A_%d) are diffeomorphic' % (kk, ll))


# ---------------------------------------------------------------------------
# 7.19-7.31: matrix groups and quadrics.

def groups():
    R = PolynomialRing(QQ, 'a,b,c,d')
    a, b, c, d = R.gens()
    A = matrix(R, [[a, b], [c, d]])
    M = A.transpose() * A - 1
    I = R.ideal([M[0, 0], M[0, 1], M[1, 1]])
    comps = I.minimal_associated_primes()
    want = {R.ideal([d - a, c + b, a ** 2 + b ** 2 - 1]),
            R.ideal([d + a, c - b, a ** 2 + b ** 2 - 1])}
    check(len(comps) == 2 and set(comps) == want and I.radical() == I,
          '7.19: O(2) is the union of two circles (rotations and '
          'reflections, a^2 + b^2 = 1): "объединению двух экземпляров S^1"')

    # 7.20, 7.24: the axis-angle (Rodrigues) matrices.
    S = PolynomialRing(QQ, 'u1,u2,u3,c,s')
    u1, u2, u3, cc, ss = S.gens()
    J = S.ideal([u1 ** 2 + u2 ** 2 + u3 ** 2 - 1, cc ** 2 + ss ** 2 - 1])
    u = matrix(S, 3, 1, [u1, u2, u3])
    Ux = matrix(S, [[0, -u3, u2], [u3, 0, -u1], [-u2, u1, 0]])
    E = matrix.identity(S, 3)

    def rot(cv, sv, uu, Uxx):
        return cv * E + sv * Uxx + (1 - cv) * uu * uu.transpose()

    Rm = rot(cc, ss, u, Ux)
    check(all(in_ideal(J, t) for t in (Rm.transpose() * Rm - E).list())
          and in_ideal(J, Rm.det() - 1)
          and all(in_ideal(J, t) for t in (Rm * u - u).list()),
          '7.20: R(u, theta) = cos theta E + sin theta [u] + (1 - cos theta) '
          'uu^T is a rotation about u')
    check(rot(cc, -ss, -u, -Ux) == Rm
          and rot(-1, 0, u, Ux) == rot(-1, 0, -u, -Ux),
          '7.20: R(-u, -theta) = R(u, theta), R(u, pi) = R(-u, pi): the ball '
          'of radius pi with antipodal boundary points identified, RP^3')
    check(in_ideal(J, (Rm + E).det() - 4 * (1 + cc)),
          '7.24: det(A + E) = 4(1 + cos theta) on SO(3): the subset of 7.24 '
          'is the half-turns 2uu^T - E')
    T = PolynomialRing(QQ, 'u1,u2,u3,w1,w2,w3')
    v1, v2, v3, w1, w2, w3 = T.gens()
    It = T.ideal([v1 ** 2 + v2 ** 2 + v3 ** 2 - 1, v1 * w1 + v2 * w2 + v3 * w3])
    uu = matrix(T, 3, 1, [v1, v2, v3])
    ww = matrix(T, 3, 1, [w1, w2, w3])
    dH = ww * uu.transpose() + uu * ww.transpose()
    check(in_ideal(It, sum(t ** 2 for t in dH.list())
                   - 2 * (w1 ** 2 + w2 ** 2 + w3 ** 2)),
          '7.24: u -> 2uu^T - E is even and immersive on S^2 (|d|^2 = '
          '8|w|^2), an embedding of RP^2')

    # 7.22: x = u + iv in C^n.
    for n in range(2, 6):
        P = PolynomialRing(QQ, ['u%d' % i for i in range(n)]
                           + ['v%d' % i for i in range(n)])
        us, vs = P.gens()[:n], P.gens()[n:]
        re = sum(s ** 2 - t ** 2 for s, t in zip(us, vs))
        im = sum(2 * s * t for s, t in zip(us, vs))
        nn = sum(s ** 2 + t ** 2 for s, t in zip(us, vs))
        uu2, vv2 = sum(s ** 2 for s in us), sum(t ** 2 for t in vs)
        uv = sum(s * t for s, t in zip(us, vs))
        check(uu2 == (nn + re) / 2 and vv2 == (nn - re) / 2 and uv == im / 2,
              '7.22: sum x_k^2 = 0, sum |x_k|^2 = 2 iff |u| = |v| = 1, '
              '(u, v) = 0 (n = %d)' % n)

    # 7.23: (p, v) -> (p, v, p x v) in SO(3).
    T = PolynomialRing(QQ, 'p1,p2,p3,v1,v2,v3')
    p1, p2, p3, v1, v2, v3 = T.gens()
    It = T.ideal([p1 ** 2 + p2 ** 2 + p3 ** 2 - 1,
                  v1 ** 2 + v2 ** 2 + v3 ** 2 - 1, p1 * v1 + p2 * v2 + p3 * v3])
    cr = [p2 * v3 - p3 * v2, p3 * v1 - p1 * v3, p1 * v2 - p2 * v1]
    Mf = matrix(T, [[p1, v1, cr[0]], [p2, v2, cr[1]], [p3, v3, cr[2]]])
    check(all(in_ideal(It, t)
              for t in (Mf.transpose() * Mf - matrix.identity(T, 3)).list())
          and in_ideal(It, Mf.det() - 1),
          '7.23: (p, v, p x v) is in SO(3); its first two columns give back '
          '(p, v)')

    # 7.25: [s : t] -> (s^2 - t^2 : i(s^2 + t^2) : 2st) over QQ(i).
    Ki = QuadraticField(-1, 'i')
    ii = Ki.gen()
    T = PolynomialRing(Ki, 's,t')
    s, t = T.gens()
    pt = [s ** 2 - t ** 2, ii * (s ** 2 + t ** 2), 2 * s * t]
    check(sum(e ** 2 for e in pt) == 0
          and pt[0] - ii * pt[1] == 2 * s ** 2
          and pt[0] + ii * pt[1] == -2 * t ** 2 and pt[2] == 2 * s * t,
          '7.25: CP^1 -> the conic x_1^2 + x_2^2 + x_3^2 = 0; s^2, st, t^2 '
          'are recovered from the point, so it is a bijection onto the '
          'conic (smooth: its gradient vanishes only at 0)')

    # 7.26: SU(2) in real coordinates.
    S8 = PolynomialRing(QQ, 'a1,a2,b1,b2,c1,c2,d1,d2')
    a1, a2, b1, b2, c1, c2, d1, d2 = S8.gens()

    def mul(x, y):
        return (x[0] * y[0] - x[1] * y[1], x[0] * y[1] + x[1] * y[0])

    U = [[(a1, a2), (c1, c2)], [(b1, b2), (d1, d2)]]
    eqs = []
    for i in range(2):
        for j in range(2):
            re = sum(mul((U[k][i][0], -U[k][i][1]), U[k][j])[0]
                     for k in range(2))
            im = sum(mul((U[k][i][0], -U[k][i][1]), U[k][j])[1]
                     for k in range(2))
            eqs += [re - (1 if i == j else 0), im]
    dt = mul(U[0][0], U[1][1])
    dt2 = mul(U[0][1], U[1][0])
    eqs += [dt[0] - dt2[0] - 1, dt[1] - dt2[1]]
    Isu = S8.ideal(eqs)
    rad = Isu.radical()
    check(all(in_ideal(rad, f) for f in (c1 + b1, c2 - b2, d1 - a1, d2 + a2))
          and in_ideal(rad, a1 ** 2 + a2 ** 2 + b1 ** 2 + b2 ** 2 - 1),
          '7.26: SU(2) = {((a, -conj b), (b, conj a)) : |a|^2 + |b|^2 = 1}, '
          'the sphere S^3')

    # 7.28: O(n) through the Cayley transform of a generic skew matrix.
    for n in range(2, 5):
        names = ['k%d%d' % (i, j) for i in range(n) for j in range(i + 1, n)]
        P = PolynomialRing(QQ, names)
        Fq = P.fraction_field()
        Km = matrix(Fq, n, n)
        g = iter(P.gens())
        for i in range(n):
            for j in range(i + 1, n):
                Km[i, j] = next(g)
                Km[j, i] = -Km[i, j]
        En = matrix.identity(Fq, n)
        Aq = (En - Km) * (En + Km).inverse()
        check(Aq.transpose() * Aq == En
              and sum(e ** 2 for e in Aq.list()) == n,
              '7.28: sum a_ij^2 = tr A^T A = n on O(%d): the sphere of '
              'radius sqrt n' % n)

    # 7.29: X = {z_1^2 + z_2^2 = 1} and C minus 0.
    T = PolynomialRing(Ki, 'w').fraction_field()
    w = T.gen()
    z1, z2 = (w + 1 / w) / 2, (w - 1 / w) / (2 * ii)
    check(z1 ** 2 + z2 ** 2 == 1 and z1 + ii * z2 == w
          and z1 - ii * z2 == 1 / w,
          '7.29: (z_1, z_2) -> z_1 + i z_2 identifies X with C minus 0, '
          'the cylinder S^1 x R')

    # 7.30, 7.31: the data of the problems.
    K = QuadraticField(3, 'r3')
    r3 = K.gen()
    A0 = matrix(K, [[r3 / 2, QQ(1) / 2, 0], [-QQ(1) / 2, r3 / 2, 0],
                    [0, 0, 1]])
    check(A0.transpose() * A0 == 1 and A0.det() == 1,
          '7.30: the given matrix lies in SO(3)')
    K2 = QuadraticField(2, 'r2')
    r2 = K2.gen()
    check(vector(K2, [r2, r2, 2]).dot_product(
        vector(K2, [-1 / r2, 1 / r2, 0])) == 0,
          '7.31: (sqrt 2, sqrt 2, 2) is tangent to S^2 at '
          '(-1/sqrt 2, 1/sqrt 2, 0)')


# ---------------------------------------------------------------------------
# 7.35, 7.57-7.65: topology.

def band_boundaries(twist_a, twist_b, interlaced=True):
    """Boundary circles of a disc with two bands.

    The disc boundary carries the attaching intervals [0, 1], [2, 3], [4, 5],
    [6, 7] in this cyclic order, joined by the arcs 1-2, 3-4, 5-6, 7-0.  The
    band A joins [0, 1] to [4, 5] (interlaced) or to [2, 3]; B the other two.
    An untwisted band joins the endpoints crosswise (0-5, 1-4: the annulus),
    a band with an odd number of half-twists straight (0-4, 1-5: the Moebius
    band).  Returns the number of boundary circles."""
    arcs = [(1, 2), (3, 4), (5, 6), (7, 0)]
    ends = [(0, 1), (4, 5), (2, 3), (6, 7)] if interlaced else \
        [(0, 1), (2, 3), (4, 5), (6, 7)]

    def sides(e, f, odd):
        return [(e[0], f[0]), (e[1], f[1])] if odd else \
            [(e[0], f[1]), (e[1], f[0])]

    edges = arcs + sides(ends[0], ends[1], twist_a % 2) \
        + sides(ends[2], ends[3], twist_b % 2)
    g = Graph(edges, multiedges=True, loops=False)
    assert all(g.degree(v) == 2 for v in g.vertices())
    return g.connected_components_number()


def surface_type(twist_a, twist_b, interlaced=True):
    b = band_boundaries(twist_a, twist_b, interlaced)
    chi = 1 - 2                         # one disc, two bands
    if twist_a % 2 == 0 and twist_b % 2 == 0:
        return ('orientable', (2 - chi - b) // 2, b)   # genus, holes
    return ('nonorientable', 2 - chi - b, b)            # cross-caps, holes


def topology():
    tri = Graph([(0, 1), (1, 2), (2, 0)])
    two = Graph([(0, 1), (1, 2), (2, 0), (0, 3), (3, 4), (4, 0)])
    check(tri.is_connected() and all(tri.degree(v) == 2 for v in tri)
          and max(two.degree()) == 4,
          '7.35: "а) Да" (the triangle is a closed cycle, a circle); '
          '"б) нет" (the common vertex has 4 branches)')

    TORUS_HOLE = ('orientable', 1, 1)
    PROJ_TWO_HOLES = ('nonorientable', 1, 2)
    KLEIN_HOLE = ('nonorientable', 2, 1)
    check(surface_type(0, 0) == TORUS_HOLE,
          '7.57 а): Fig. 47, two untwisted rings: torus with a hole')
    check(surface_type(1, 1) == PROJ_TWO_HOLES,
          '7.57 б): Fig. 48, two Moebius bands: RP^2 with two holes '
          '(= Moebius band with a hole)')
    check(surface_type(2, 0) == TORUS_HOLE,
          '7.57 в): Fig. 49, one ring with two half-twists: torus with a hole')
    check(surface_type(1, 0) == KLEIN_HOLE,
          '7.57 г): Fig. 50, one half-twist: Klein bottle with a hole')
    check(surface_type(2, 1) == KLEIN_HOLE,
          '7.57 д): Fig. 51, two and one half-twists: Klein bottle with a hole')
    seen = set()
    for p in range(6):
        for q in range(6):
            st = surface_type(p, q)
            want = (TORUS_HOLE if p % 2 == 0 and q % 2 == 0 else
                    PROJ_TWO_HOLES if p % 2 == 1 and q % 2 == 1 else
                    KLEIN_HOLE)
            check(st == want, '7.57 е): p = %d, q = %d' % (p, q))
            seen.add(st)
    check(seen == {TORUS_HOLE, PROJ_TWO_HOLES, KLEIN_HOLE},
          '7.57 е): "Ответ зависит от четности чисел p и q. Могут получиться '
          'только три поверхности из пунктов а), б) и г)"')
    check(band_boundaries(0, 0, interlaced=False) == 3,
          '7.57 (control): two rings glued side by side, not crosswise, give '
          'three boundary circles (a disc with two holes)')

    # Fig. 120: the square of RP^2; the left side a goes up, (0, t), the
    # right side a goes down, (1, 1 - t), and (0, t) ~ (1, 1 - t).  The
    # side c of square 3 is the bottom third of the left side, t in
    # [0, 1/3], going up; its partner is the top third of the right side,
    # the side c of square 2.
    t = var('t')
    partner_y = 1 - t
    check(bool(partner_y.subs(t=0) == 1) and bool(partner_y.subs(t=QQ(1) / 3)
                                                  == QQ(2) / 3)
          and diff(partner_y, t) < 0,
          'Fig. 120: the side c of square 2 is glued to c of square 3 and '
          'points down')
    refuted(diff(partner_y, t) > 0,
            'Fig. 120 printed: the arrow of the side c of square 2 points up')

    # 7.59: the torus with axis e_3, radii R > a > 0, tilted so that the
    # height is h = s (R + a cos psi) cos phi + c a sin psi, s = a/R,
    # c = sqrt(1 - s^2).
    phi, psi = var('phi psi', domain='real')
    Rr, a = var('Rr a', domain='positive')
    assume(Rr > a)
    s = a / Rr
    c = sqrt(Rr ** 2 - a ** 2) / Rr
    h = s * (Rr + a * cos(psi)) * cos(phi) + c * a * sin(psi)
    centre = s * Rr * cos(phi)  # the height of (R cos phi, R sin phi, 0)
    check(zero(centre.subs(phi=0) - a) and zero(centre.subs(phi=pi) + a),
          '7.59: the centres of the two circles of the axial section lie at '
          'heights a and -a: two radii apart, as drawn in Fig. 123')
    grad = [diff(h, phi), diff(h, psi)]
    hess = matrix(SR, [[diff(g, v) for v in (phi, psi)] for g in grad])
    crit = [  # (cos phi, sin phi, cos psi, sin psi, h, kind)
        (1, 0, s, c, 2 * a, 'max'),
        (1, 0, -s, -c, 0, 'saddle'),
        (-1, 0, -s, c, 0, 'saddle'),
        (-1, 0, s, -c, -2 * a, 'min'),
    ]

    def at(e, cp, sp, cq, sq):
        return SR(e).subs({cos(phi): cp, sin(phi): sp, cos(psi): cq,
                           sin(psi): sq})

    for cp, sp, cq, sq, hv, kind in crit:
        ok = zero(cq ** 2 + sq ** 2 - 1)
        ok = ok and all(zero(at(g, cp, sp, cq, sq)) for g in grad)
        ok = ok and zero(at(h, cp, sp, cq, sq) - hv)
        H = hess.apply_map(lambda e: at(e, cp, sp, cq, sq))
        ok = ok and zero(H[0, 1]) and zero(H[1, 0])
        hpp = (H[0, 0] * Rr ** 2 / a).simplify_full()
        hqq = (H[1, 1] / a).simplify_full()
        # The signs of the Hessian follow from R > a > 0.
        if kind == 'max':
            ok = ok and zero(hpp + (Rr ** 2 + a ** 2)) and zero(hqq + 1)
        elif kind == 'min':
            ok = ok and zero(hpp - (Rr ** 2 + a ** 2)) and zero(hqq - 1)
        else:
            ok = ok and zero(hpp * hqq + (Rr ** 2 - a ** 2))
        check(ok, '7.59: %s of the height at height %s' % (kind, hv))
    # There are no other critical points: dh/dphi = -s (R + a cos psi)
    # sin phi = 0 forces sin phi = 0; then dh/dpsi = 0 reads
    # c cos psi = +-s sin psi, which with cos^2 + sin^2 = 1 has exactly
    # the two solutions listed for each of phi = 0, pi.
    P = PolynomialRing(QQ, 'C,S,s2')
    C, Sn, s2 = P.gens()
    Ip = P.ideal([(1 - s2) * C ** 2 - s2 * Sn ** 2, C ** 2 + Sn ** 2 - 1])
    check(in_ideal(Ip, C ** 2 - s2),
          '7.59: dh/dpsi = 0 (squared: c^2 cos^2 psi = s^2 sin^2 psi) and '
          'cos^2 + sin^2 = 1 give cos psi = +-s: exactly four critical '
          'points')
    # Morse count: the slab |h| <= eps contains the two saddles (index 1)
    # only, so chi(slab) = -2; {h >= eps} and {h <= -eps} contain one
    # extremum each and are discs.  The slab is the torus (chi = 0)
    # without two discs; orientable with b = 2 circles, genus
    # (2 - chi - b)/2 = 1.
    chi = {'T2': 0, 'KL': 0, 'RP2': 1}
    chi_slab = 2 * (-1)
    check(chi_slab == chi['T2'] - 2 and (2 - chi_slab - 2) / 2 == 1,
          '7.59: the slab between the planes +-eps: chi = -2, orientable, '
          'two boundary circles, genus 1: "тору с двумя дырками"')
    graph_chi = 2 - 4                   # two vertices of degree 4
    check(graph_chi == chi['T2'] - 2 == chi['KL'] - 2 == chi['RP2'] - 3,
          '7.59, 7.60, 7.62: the band graphs of Figs. 54, 55, 57 (two '
          'vertices of degree 4) have chi = -2, as T^2, KL minus two discs '
          'and RP^2 minus three discs')
    check(1 - 2 == chi['T2'] - 1 == chi['KL'] - 1 == chi['RP2'] - 2,
          '7.57: one disc with two bands has chi = -1, as T^2, KL minus a '
          'disc and RP^2 minus two discs')

    # 7.64, 7.65: the surface group of genus 3 and its abelianization.
    Fg = libgap.FreeGroup(6)
    g = Fg.GeneratorsOfGroup()
    rel = libgap.One(Fg)
    for k in range(3):
        rel = rel * libgap.Comm(g[2 * k], g[2 * k + 1])
    G = libgap.FactorGroupFpGroupByRels(Fg, [rel])
    check(list(libgap.AbelianInvariants(G)) == [0] * 6,
          '7.64: the abelianization of the surface group of genus 3 is Z^6')
    # The relator has exponent sum 0 in every generator, so the
    # abelianization Z^6 is the vector of exponent sums.

    def ab(word):
        return tuple(int(libgap.ExponentSumWord(word, x)) for x in g)

    check(all(e == 0 for e in ab(rel)),
          '7.64: the relator lies in the commutator subgroup')
    ea, eb, eab = ab(g[0]), ab(g[1]), ab(g[0] * g[1])

    def neg(e):
        return tuple(-x for x in e)

    check(eab not in (ea, neg(ea)),
          '7.64: a and a b (either orientation) are not conjugate, so the '
          'curves are not homotopic on the fixed surface: '
          '"разные элементы в фундаментальной группе"')
    classes = {frozenset((e, neg(e))) for e in (ea, eb)}
    classes2 = {frozenset((e, neg(e))) for e in (ea, eab)}
    check(classes != classes2,
          '7.65: the pairs a, b and a, a b are different pairs of classes')


def main():
    sphere_atlas()
    projective_charts()
    ball_and_space()
    stereographic_tangent_plane()
    maps()
    groups()
    topology()
    print('ok section-07: %d checks' % COUNT[0])


if __name__ == '__main__':
    main()
