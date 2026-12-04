r"""Exact checks of Section 12 "The curvature tensor" (Sage).

Run: sage -python checks/sage/section-12.py (plain asserts; do not use -O).
The last line of the output is "ok section-12: N checks".

Book: A. S. Mishchenko, Yu. P. Solov'ev, A. T. Fomenko, Sbornik zadach po
differentsial'noi geometrii i topologii, 2nd ed., Fizmatlit, Moscow, 2004,
Section 12 (problems pp. 80-84, answers p. 302).  Pages are the printed
pages.  The expected values are the book's: formulas written below as
literals read off the printed page; our Typst source is not parsed.  Where
the book is wrong, the printed reading is kept as a refuted check
(function `refuted`: the printed reading must fail) next to the corrected
one.  Symbolic checks use the symbolic ring with arbitrary functions,
polynomial rings over QQ with symbolic jets at a point, or explicit
metrics; no floating point is used.  Items a), b), c), ... of a problem
are the book's lettered items in order.

Conventions (those of problems 12.6, 12.7, 12.24).  R(X, Y)Z =
nabla_X nabla_Y Z - nabla_Y nabla_X Z - nabla_[X, Y] Z, nabla_(d_i) d_j =
Gamma^k_ij d_k, R(d_i, d_j) d_k = R^l_kij d_l with
R^l_kij = d_i Gamma^l_jk - d_j Gamma^l_ik + Gamma^l_im Gamma^m_jk -
Gamma^l_jm Gamma^m_ik; R_ijkl = <R(d_i, d_j) d_k, d_l> = g_lm R^m_kij;
the Ricci tensor R_jk = R^i_kij (positive on the sphere), the scalar
curvature R = g^jk R_jk; the sectional curvature
sigma(P) = <R(e_1, e_2) e_2, e_1>.

What is checked:

  * 12.5 (p. 302): R = -(1/lambda) Delta ln lambda for an arbitrary
    lambda(x, y) (R the scalar curvature, = 2K);
  * 12.6 (p. 81): a) sigma does not depend on the basis of P (an
    arbitrary change of basis multiplies <R(e_1, e_2) e_2, e_1> by the
    square of its determinant); b) (corrected reading: dim M = 2; the
    printed "n = 2" contradicts the hypothesis n > 2 on the ambient R^n)
    for an arbitrary metric E du^2 + G dv^2 sigma equals the Gaussian
    curvature (Liouville's formula); the claims do not use an embedding in
    R^n;
  * 12.7 (p. 81): a), b) on S^n of radius r in angular coordinates,
    n = 2, 3, 4, R(X, Y)Z = (1/r^2)(<Y, Z>X - <X, Z>Y); c) the corrected
    metric 4(dy_1^2 + ... + dy_n^2)/(1 + K(y_1^2 + ... + y_n^2))^2 has
    R(X, Y)Z = K(<Y, Z>X - <X, Z>Y), n = 2, 3, 4; the printed denominator
    1 + K(y_1^2 + ... + y_n^2)^2 refuted at n = 2 (non-constant
    curvature);
  * 12.8 (p. 302): a) the six printed Christoffel symbols of
    du^2 + G(u, v) dv^2, b) K = -(sqrt G)_uu/sqrt G, G arbitrary;
  * 12.9 (p. 302): K = -omega_uv/sin omega, omega arbitrary;
  * 12.10 (p. 82): a) in dimension 2 R_ij = (R/2) g_ij; b) the printed
    identity for every algebraic curvature tensor in dimension 3 (a
    generic symmetric form on Lambda^2 and a generic metric at a point,
    with R_mk = g^ln R_lmnk); the identity is linear in the tensor, so it
    holds whatever the sign convention, as long as R_mk is this
    contraction;
  * 12.11, 12.17 (pp. 82-83): a) the contracted Bianchi identity
    nabla^i (R_ij - (1/2) R g_ij) = 0 at a point, for metrics with
    g(0) = I, dg(0) = 0 and arbitrary 2- and 3-jets there (normal
    coordinates are such), dimensions 3 and 4; b) R_ij - (1/2) R g_ij = 0
    in dimension 2;
  * 12.12 (p. 82; no printed answer): our values: the torsion X x Y and the
    curvature (1/4)(X x Y) x Z of nabla_X Y + (1/2) X x Y;
  * 12.13 (p. 82): for a symmetric connection in the plane with
    Gamma^k_ij(x) = A^k_ij + B^k_ijl x^l (arbitrary A, B) and the
    coordinate square, the transport tau around x -> f(t, 0) -> f(t, t) ->
    f(0, t) -> x satisfies tau^-1 Z - Z = t^2 R(X, Y)Z + O(t^3) (the
    printed sign);
  * 12.14 (p. 82; no printed answer): our values R_1212 = 0, 0,
    -a^2 cos^2 theta (the last is +a^2 cos^2 theta with the other common
    order of indices);
  * 12.19, 12.20 (p. 83): for the curvature tensor K(<Y, Z>X - <X, Z>Y),
    n = 3, ..., 6: R_ij = (n - 1)K g_ij, R = n(n - 1)K;
  * 12.22 (p. 83): for 2 du^1 du^4 + (u^4)^2 (du^2)^2 + 2 du^2 du^3 the
    covariant derivative of the curvature tensor vanishes, the Ricci tensor
    vanishes, and the curvature tensor does not;
  * 12.23 (p. 83): a counterexample: on S^2 x R (d theta^2 +
    sin^2 theta d phi^2 + dz^2, dimension 3) nabla R = 0, but the sectional
    curvature is 1 on the plane (d_theta, d_phi) and 0 on (d_theta, d_z),
    so the curvature is not constant;
  * 12.24 (p. 83): for a graph z = f(x, y) with an arbitrary 3-jet at a
    point, R_ijkl = K(g_il g_jk - g_ik g_jl) there, K = (LN - M^2)/(EG -
    F^2) computed from the second fundamental form.

Not checked: 12.1-12.4, 12.15, 12.16, 12.18, 12.21, 12.25 (proofs or no
printed answers; 12.2 and 12.4 are covered in substance by 12.7 and the
values of 12.14), 12.6 c) (the surface of geodesics).

What these checks do NOT establish.  Jet checks prove the identities at a
point for all jets of the stated order, which suffices because each
identity is pointwise in these jets; 12.7 is checked for n <= 4, 12.19 for
n <= 6, the Bianchi identity for n = 3, 4; the counterexample of 12.23
refutes the statement as printed, it says nothing about which extra
hypothesis the authors meant.  Nothing here compares our text with the
printed book.
"""
import itertools

from sage.all import (
    QQ, SR, PolynomialRing, assume, cos, function, ln, matrix, sin,
    sqrt, var, vector,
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


def christoffel(g, X, inv=None):
    n = len(X)
    gi = g.inverse() if inv is None else inv
    return [[[sum(gi[k, l] * (g[l, j].diff(X[i]) + g[l, i].diff(X[j])
                              - g[i, j].diff(X[l])) / 2 for l in range(n))
              for j in range(n)] for i in range(n)] for k in range(n)]


def riemann(G, X):
    """Rm[l][k][i][j] = R^l_kij."""
    n = len(X)
    return [[[[G[l][j][k].diff(X[i]) - G[l][i][k].diff(X[j])
               + sum(G[l][i][m] * G[m][j][k] - G[l][j][m] * G[m][i][k]
                     for m in range(n))
               for j in range(n)] for i in range(n)] for k in range(n)]
            for l in range(n)]


def ricci(Rm, n):
    return [[sum(Rm[i][k][i][j] for i in range(n)) for k in range(n)]
            for j in range(n)]


def constant_curvature_is(Rm, g, K, n, label):
    ok = True
    for l, k, i, j in itertools.product(range(n), repeat=4):
        expected = K * (g[j, k] * (1 if l == i else 0)
                        - g[i, k] * (1 if l == j else 0))
        if not zero(Rm[l][k][i][j] - expected):
            ok = False
            break
    check(ok, label)


def gauss_curvature(g, X):
    """sigma = <R(d_1, d_2) d_2, d_1>/det g in dimension 2."""
    G = christoffel(g, X)
    Rm = riemann(G, X)
    r1221 = sum(g[0, m] * Rm[m][1][0][1] for m in range(2))
    return r1221 / g.det()


def two_dimensional():
    """12.5, 12.6 b), 12.8, 12.9, 12.10 a), 12.11 b), 12.14."""
    x, y, u, v = var('x y u v')
    lam = function('lam')(x, y)
    g = matrix(SR, [[lam, 0], [0, lam]])
    G = christoffel(g, [x, y])
    Rm = riemann(G, [x, y])
    Ric = ricci(Rm, 2)
    Rs = sum(g.inverse()[j, k] * Ric[j][k] for j in range(2)
             for k in range(2))
    lap = ln(lam).diff(x, 2) + ln(lam).diff(y, 2)
    check(zero(Rs + lap / lam), '12.5: R = -(1/lambda) Delta ln lambda')
    # 12.10 a), 12.11 b): R_ij = (R/2) g_ij
    check(all(zero(Ric[j][k] - Rs / 2 * g[j, k]) for j in range(2)
              for k in range(2)), '12.10 a): R_ij = (R/2) g_ij (conformal)')
    # 12.6 b): E du^2 + G dv^2, sigma = K (Liouville)
    E, Gf = function('E')(u, v), function('G')(u, v)
    g = matrix(SR, [[E, 0], [0, Gf]])
    W = sqrt(E * Gf)
    K = -((E.diff(v) / W).diff(v) + (Gf.diff(u) / W).diff(u)) / (2 * W)
    check(zero(gauss_curvature(g, [u, v]) - K),
          '12.6 b): sigma = Gaussian curvature (E du^2 + G dv^2)')
    G = christoffel(g, [u, v])
    Rm = riemann(G, [u, v])
    Ric = ricci(Rm, 2)
    Rs = sum(g.inverse()[j, k] * Ric[j][k] for j in range(2)
             for k in range(2))
    check(all(zero(Ric[j][k] - Rs / 2 * g[j, k]) for j in range(2)
              for k in range(2)),
          '12.10 a), 12.11 b): R_ij - (R/2) g_ij = 0 (E du^2 + G dv^2)')
    # 12.8: du^2 + G dv^2
    g = matrix(SR, [[1, 0], [0, Gf]])
    G = christoffel(g, [u, v])
    Gu, Gv = Gf.diff(u), Gf.diff(v)
    printed = {(0, 0, 0): 0, (0, 0, 1): 0, (1, 0, 0): 0,
               (1, 0, 1): Gu / (2 * Gf), (0, 1, 1): -Gu / 2,
               (1, 1, 1): Gv / (2 * Gf)}
    for (k, i, j), val in printed.items():
        check(zero(G[k][i][j] - val) and zero(G[k][j][i] - val),
              '12.8 a): Gamma^%d_%d%d' % (k + 1, i + 1, j + 1))
    check(zero(gauss_curvature(g, [u, v]) + sqrt(Gf).diff(u, 2) / sqrt(Gf)),
          '12.8 b): K = -(sqrt G)_uu/sqrt G')
    # 12.9: du^2 + 2 cos omega du dv + dv^2
    om = function('omega')(u, v)
    g = matrix(SR, [[1, cos(om)], [cos(om), 1]])
    check(zero(gauss_curvature(g, [u, v]) + om.diff(u, v) / sin(om)),
          '12.9: K = -omega_uv/sin omega')
    # 12.14 (our values)
    a, th, ph = var('a theta phi')
    for gm, val, lab in (
            (matrix(SR, [[1, 0], [0, u**2]]), 0, 'a)'),
            (matrix(SR, [[1, 0], [0, -u**2]]), 0, 'b)'),
            (matrix(SR, [[a**2, 0], [0, a**2 * cos(th)**2]]),
             -a**2 * cos(th)**2, 'c)')):
        X = [u, v] if lab != 'c)' else [th, ph]
        Rm = riemann(christoffel(gm, X), X)
        r1212 = sum(gm[1, m] * Rm[m][0][0][1] for m in range(2))
        check(zero(r1212 - val), '12.14 %s: R_1212 (our value)' % lab)


def sectional_basis():
    """12.6 a): sigma(P) does not depend on the basis."""
    a, b, c, d, s = var('a b c d s')
    # an algebraic curvature tensor on the plane P: T(e_i, e_j, e_k, e_l)
    # = s eps_ij eps_lk (antisymmetric in i, j and in k, l)
    eps = [[0, 1], [-1, 0]]

    def T(X, Y, Z, W):
        return s * sum(X[i] * Y[j] * Z[k] * W[l] * eps[i][j] * eps[l][k]
                       for i in range(2) for j in range(2)
                       for k in range(2) for l in range(2))

    e1, e2 = vector([a, b]), vector([c, d])
    check(zero(T(e1, e2, e2, e1) - (a * d - b * c)**2 * T(
        vector([1, 0]), vector([0, 1]), vector([0, 1]), vector([1, 0]))),
        '12.6 a): sigma changes by det^2 = 1 for orthonormal bases')


def spheres():
    """12.7 a)-c)."""
    r, K = var('r K')
    assume(r > 0)
    for n in (2, 3, 4):
        th = list(var(' '.join('t%d' % i for i in range(n))))
        diag = []
        f = r**2
        for i in range(n):
            diag.append(f)
            f = f * sin(th[i])**2
        g = matrix(SR, n, n, lambda i, j: diag[i] if i == j else 0)
        Rm = riemann(christoffel(g, th), th)
        constant_curvature_is(Rm, g, 1 / r**2, n,
                              '12.7 a), b): S^%d of radius r' % n)
        y = list(var(' '.join('y%d' % i for i in range(n))))
        s = sum(yi**2 for yi in y)
        c = 4 / (1 + K * s)**2
        g = matrix(SR, n, n, lambda i, j: c if i == j else 0)
        gi = matrix(SR, n, n, lambda i, j: 1 / c if i == j else 0)
        Rm = riemann(christoffel(g, y, gi), y)
        constant_curvature_is(Rm, g, K, n,
                              '12.7 c): corrected metric, n = %d' % n)
    y1, y2 = var('y0 y1')
    s = y1**2 + y2**2
    c = 4 / (1 + K * s**2)
    g = matrix(SR, [[c, 0], [0, c]])
    sig = gauss_curvature(g, [y1, y2])
    refuted(zero(sig.diff(y1)),
            '12.7 c): printed 4/(1 + K (y_1^2 + y_2^2)^2): constant curvature')


def algebraic_identities():
    """12.10 b), 12.19, 12.20."""
    n = 3
    gs = var(' '.join('g%d%d' % (i, j) for i in range(n)
                      for j in range(i, n)))
    it = iter(gs)
    g = matrix(SR, n, n)
    for i in range(n):
        for j in range(i, n):
            g[i, j] = g[j, i] = next(it)
    gi = g.inverse()
    pairs = [(0, 1), (0, 2), (1, 2)]
    S = matrix(SR, 3, 3)
    ss = var(' '.join('s%d%d' % (a, b) for a in range(3)
                      for b in range(a, 3)))
    it = iter(ss)
    for a in range(3):
        for b in range(a, 3):
            S[a, b] = S[b, a] = next(it)

    def pidx(i, j):
        if i == j:
            return None, 0
        if (i, j) in pairs:
            return pairs.index((i, j)), 1
        return pairs.index((j, i)), -1

    def T(l, m, nn, k):
        A, sa = pidx(l, m)
        B, sb = pidx(nn, k)
        if A is None or B is None:
            return 0
        return sa * sb * S[A, B]

    Ric = [[sum(gi[l, nn] * T(l, m, nn, k) for l in range(n)
                for nn in range(n)) for k in range(n)] for m in range(n)]
    Rs = sum(gi[m, k] * Ric[m][k] for m in range(n) for k in range(n))
    ok = True
    for l, m, nn, k in itertools.product(range(n), repeat=4):
        rhs = (g[l, nn] * Ric[m][k] - g[l, k] * Ric[m][nn]
               - g[m, nn] * Ric[l][k] + g[m, k] * Ric[l][nn]
               - (g[l, nn] * g[m, k] - g[l, k] * g[m, nn]) * Rs / 2)
        if not zero(T(l, m, nn, k) - rhs):
            ok = False
            break
    check(ok, '12.10 b): the identity for a generic curvature tensor, n = 3')
    # Bianchi identity of the generic tensor holds automatically (n = 3)
    check(all(zero(T(l, m, nn, k) + T(l, nn, k, m) + T(l, k, m, nn))
              for l, m, nn, k in itertools.product(range(n), repeat=4)),
          '12.10 b): the generic tensor satisfies the Bianchi identity')
    # 12.19, 12.20: R^l_kij = K(g_jk delta^l_i - g_ik delta^l_j)
    K = var('K')
    for n in (3, 4, 5, 6):
        g = matrix(SR, n, n, lambda i, j: 1 if i == j else 0)
        # a non-diagonal positive definite metric at the point
        gq = matrix(QQ, n, n, lambda i, j: n if i == j else 1)
        for gm in (g, gq):
            Rm = lambda l, k, i, j: K * (gm[j, k] * (l == i)
                                         - gm[i, k] * (l == j))
            Ric = matrix(SR, n, n, lambda j, k: sum(Rm(i, k, i, j)
                                                   for i in range(n)))
            Rs = sum((gm.inverse() * Ric).diagonal())
            check(zero_matrix(Ric - (n - 1) * K * gm)
                  and zero(Rs - n * (n - 1) * K),
                  '12.19, 12.20: Ric = (n - 1)K g, R = n(n - 1)K, n = %d' % n)


def zero_matrix(M):
    return all(zero(e) for e in M.list())


def bianchi_jets():
    """12.11 a), 12.17 at a point with g(0) = I, dg(0) = 0."""
    for n in (3, 4):
        names = []
        quad = [a for a in itertools.combinations_with_replacement(
            range(n), 2)]
        cub = [a for a in itertools.combinations_with_replacement(
            range(n), 3)]
        pairs = [(i, j) for i in range(n) for j in range(i, n)]
        for (i, j) in pairs:
            names += ['c%d%d_%s' % (i, j, ''.join(map(str, a))) for a in quad]
            names += ['d%d%d_%s' % (i, j, ''.join(map(str, a))) for a in cub]
        xs = ['x%d' % i for i in range(n)]
        Rc = PolynomialRing(QQ, names)
        Rg = PolynomialRing(Rc, xs)
        X = Rg.gens()
        C = dict(zip(names, [Rg(c) for c in Rc.gens()]))

        def mono(a):
            p = Rg(1)
            for i in a:
                p *= X[i]
            return p

        h = matrix(Rg, n, n)
        for (i, j) in pairs:
            p = sum(C['c%d%d_%s' % (i, j, ''.join(map(str, a)))] * mono(a)
                    for a in quad)
            p += sum(C['d%d%d_%s' % (i, j, ''.join(map(str, a)))] * mono(a)
                     for a in cub)
            h[i, j] = h[j, i] = p

        def trunc(p, d):
            """Keep the monomials of degree <= d in the coordinates."""
            return Rg({e: c for e, c in Rg(p).dict().items() if sum(e) <= d})

        def val(p):
            ds = [sum(e) for e in Rg(p).dict()]
            return min(ds) if ds else 10**6

        def tmul(a, b, d):
            """a b up to degree d (the factors truncated first: exact)."""
            va, vb = val(a), val(b)
            if va + vb > d:
                return Rg(0)
            return trunc(trunc(a, d - vb) * trunc(b, d - va), d)

        one = matrix(Rg, n, n, 1)
        g = one + h
        gi = one - h          # exact up to degree 3
        D = lambda p, i: Rg(p).derivative(X[i])
        half = QQ(1) / 2
        G = [[[sum(tmul(gi[k, l], D(g[l, j], i) + D(g[l, i], j)
                        - D(g[i, j], l), 2) for l in range(n)) * half
               for j in range(n)] for i in range(n)] for k in range(n)]
        Rm = [[[[trunc(D(G[l][j][k], i) - D(G[l][i][k], j), 1)
                 + sum(tmul(G[l][i][m], G[m][j][k], 1)
                       - tmul(G[l][j][m], G[m][i][k], 1) for m in range(n))
                 for j in range(n)] for i in range(n)] for k in range(n)]
              for l in range(n)]
        Ric = [[sum(Rm[i][k][i][j] for i in range(n)) for k in range(n)]
               for j in range(n)]
        Rs = sum(tmul(gi[j, k], Ric[j][k], 1) for j in range(n)
                 for k in range(n))
        Ein = [[Ric[i][j] - tmul(Rs, g[i, j], 1) * half for j in range(n)]
               for i in range(n)]
        ok = True
        for j in range(n):
            div = sum(tmul(gi[i, k], D(Ein[i][j], k)
                           - sum(tmul(G[m][k][i], Ein[m][j], 0)
                                 + tmul(G[m][k][j], Ein[i][m], 0)
                                 for m in range(n)), 0)
                      for i in range(n) for k in range(n))
            if Rg(div).constant_coefficient() != 0:
                ok = False
        check(ok, '12.11 a), 12.17: nabla^i (R_ij - R g_ij/2) = 0, n = %d'
              % n)
        # the curvature at 0 is not identically zero (the check is not
        # vacuous)
        check(Rg(Rm[0][1][0][1]).constant_coefficient() != 0,
              '12.11 a): R(0) != 0 for generic jets, n = %d' % n)


def cross_connection():
    """12.12 (our values): Gamma^k_ij = (1/2) eps_ijk in R^3."""
    from sage.all import Permutation
    x = list(var('x0 x1 x2'))

    def eps(i, j, k):
        if len({i, j, k}) < 3:
            return 0
        return Permutation([i + 1, j + 1, k + 1]).sign()

    G = [[[SR(eps(i, j, k)) / 2 for j in range(3)] for i in range(3)]
         for k in range(3)]
    Xv, Yv, Zv = [vector(var(' '.join('%s%d' % (c, i) for i in range(3))))
                  for c in 'XYZ']

    def cross(p, q):
        return vector([p[1] * q[2] - p[2] * q[1], p[2] * q[0] - p[0] * q[2],
                       p[0] * q[1] - p[1] * q[0]])

    nab = vector([sum(G[k][i][j] * Xv[i] * Yv[j] for i in range(3)
                      for j in range(3)) for k in range(3)])
    check(all(zero(e) for e in nab - cross(Xv, Yv) / 2),
          '12.12: Gamma^k_ij = eps_ijk/2 gives (1/2) X x Y')
    tors = vector([sum((G[k][i][j] - G[k][j][i]) * Xv[i] * Yv[j]
                       for i in range(3) for j in range(3))
                   for k in range(3)])
    check(all(zero(e) for e in tors - cross(Xv, Yv)), '12.12: torsion X x Y')
    Rm = riemann(G, x)
    RXYZ = vector([sum(Rm[l][k][i][j] * Xv[i] * Yv[j] * Zv[k]
                       for i in range(3) for j in range(3) for k in range(3))
                   for l in range(3)])
    check(all(zero(e) for e in RXYZ - cross(cross(Xv, Yv), Zv) / 4),
          '12.12: curvature (1/4)(X x Y) x Z')


def holonomy_square():
    """12.13: tau^-1 Z - Z = t^2 R(X, Y)Z + O(t^3)."""
    names = []
    for k in range(2):
        for i in range(2):
            for j in range(i, 2):
                names.append('A%d%d%d' % (k, i, j))
                names += ['B%d%d%d%d' % (k, i, j, l) for l in range(2)]
    Rp = PolynomialRing(QQ, names + ['Z0', 'Z1', 't', 's'])
    V = dict(zip(names, Rp.gens()))
    Z = [Rp('Z0'), Rp('Z1')]
    t, s = Rp('t'), Rp('s')
    A = {}
    B = {}
    for k in range(2):
        for i in range(2):
            for j in range(2):
                a, b = min(i, j), max(i, j)
                A[(k, i, j)] = V['A%d%d%d' % (k, a, b)]
                for l in range(2):
                    B[(k, i, j, l)] = V['B%d%d%d%d' % (k, a, b, l)]

    def Gam(k, i, j, pt):
        return A[(k, i, j)] + sum(B[(k, i, j, l)] * pt[l] for l in range(2))

    def trunc_t(p, d):
        """Drop the terms of total degree > d in t and s."""
        ti, si = Rp.gens().index(t), Rp.gens().index(s)
        return Rp({e: c for e, c in p.dict().items() if e[ti] + e[si] <= d})

    def transport(xi0, start, w):
        """Transport along start + s w, s in [0, t]: Picard iteration
        xi(s) = xi0 - int_0^s Gamma(w, xi); three steps are exact up to
        order 2; returns xi(t) up to order 2 in t."""
        xi = list(xi0)
        for _ in range(3):
            pt = [start[l] + s * w[l] for l in range(2)]
            xi = [trunc_t(xi0[k] - sum(Gam(k, i, j, pt) * w[i] * xi[j]
                                       for i in range(2) for j in range(2))
                          .integral(s), 2) for k in range(2)]
        return [trunc_t(c.subs({s: t}), 2) for c in xi]

    legs = [((0, 0), (1, 0)), ((t, 0), (0, 1)), ((t, t), (-1, 0)),
            ((0, t), (0, -1))]
    xi = Z
    for start, w in legs:
        xi = transport(xi, start, w)
    # tau Z = Z + t C_1 Z + t^2 C_2 Z + O(t^3)
    coeff = [[c.coefficient({t: p}) for c in xi] for p in range(3)]
    check(coeff[0] == Z, '12.13: tau Z = Z + O(t)')
    check(all(c == 0 for c in coeff[1]), '12.13: no term of order t')
    pt0 = [0, 0]
    Rv = []
    for l in range(2):
        v = 0
        for k in range(2):
            v += Z[k] * (B[(l, 1, k, 0)] - B[(l, 0, k, 1)]
                         + sum(Gam(l, 0, m, pt0) * Gam(m, 1, k, pt0)
                               - Gam(l, 1, m, pt0) * Gam(m, 0, k, pt0)
                               for m in range(2)))
        Rv.append(v)
    # tau^-1 Z - Z = -t^2 C_2 Z + O(t^3)
    check(all(-coeff[2][l] == Rv[l] for l in range(2)),
          '12.13: tau^-1 Z - Z = t^2 R(X, Y)Z + O(t^3)')
    check(any(Rv[l] != 0 for l in range(2)), '12.13: R(X, Y)Z != 0 here')


def covariant_derivative_of_riemann(Rm, G, X):
    n = len(X)
    for m, l, k, i, j in itertools.product(range(n), repeat=5):
        e = (SR(Rm[l][k][i][j]).diff(X[m])
             + sum(G[l][m][p] * Rm[p][k][i][j] - G[p][m][k] * Rm[l][p][i][j]
                   - G[p][m][i] * Rm[l][k][p][j] - G[p][m][j] * Rm[l][k][i][p]
                   for p in range(n)))
        if not zero(e):
            return False
    return True


def parallel_curvature():
    """12.22, 12.23."""
    u = list(var('u1 u2 u3 u4'))
    g = matrix(SR, 4, 4)
    g[0, 3] = g[3, 0] = 1
    g[1, 1] = u[3]**2
    g[1, 2] = g[2, 1] = 1
    G = christoffel(g, u)
    Rm = riemann(G, u)
    check(covariant_derivative_of_riemann(Rm, G, u),
          '12.22: nabla R = 0')
    Ric = ricci(Rm, 4)
    check(all(zero(Ric[j][k]) for j in range(4) for k in range(4)),
          '12.22: Ricci = 0')
    check(any(not zero(Rm[l][k][i][j]) for l, k, i, j in
              itertools.product(range(4), repeat=4)), '12.22: R != 0')
    # 12.23: S^2 x R
    th, ph, z = var('theta phi z')
    X = [th, ph, z]
    g = matrix(SR, [[1, 0, 0], [0, sin(th)**2, 0], [0, 0, 1]])
    G = christoffel(g, X)
    Rm = riemann(G, X)
    check(covariant_derivative_of_riemann(Rm, G, X),
          '12.23: nabla R = 0 on S^2 x R')

    def sigma(i, j):
        num = sum(g[i, m] * Rm[m][j][i][j] for m in range(3))
        return num / (g[i, i] * g[j, j] - g[i, j]**2)

    s1, s2 = sigma(0, 1), sigma(0, 2)
    check(zero(s1 - 1) and zero(s2), '12.23: sigma = 1 and 0 on S^2 x R')
    refuted(zero(s1 - s2), '12.23: printed claim (constant curvature)')


def surface_components():
    """12.24 on a graph with an arbitrary 3-jet at a point."""
    x, y = var('x y')
    f10, f01, f20, f11, f02, f30, f21, f12, f03 = var(
        'f10 f01 f20 f11 f02 f30 f21 f12 f03')
    F = (f10 * x + f01 * y + (f20 * x**2 + 2 * f11 * x * y + f02 * y**2) / 2
         + (f30 * x**3 + 3 * f21 * x**2 * y + 3 * f12 * x * y**2
            + f03 * y**3) / 6)
    r = vector([x, y, F])
    X = [x, y]
    J = [r.diff(c) for c in X]
    g = matrix(SR, 2, 2, lambda i, j: J[i] * J[j])
    Rm = riemann(christoffel(g, X), X)
    at0 = {x: 0, y: 0}
    m = vector([-F.diff(x), -F.diff(y), 1])
    L, M, N = [(r.diff(a).diff(b) * m) for (a, b) in ((x, x), (x, y), (y, y))]
    # unit normal m/|m|: (LN - M^2)/|m|^2 over EG - F^2 = |m|^2
    K = ((L * N - M**2) / (m * m)**2).subs(at0)
    g0 = g.subs(at0)
    ok = True
    for i, j, k, l in itertools.product(range(2), repeat=4):
        Rijkl = sum(g[l, p] * Rm[p][k][i][j] for p in range(2)).subs(at0)
        if not zero(Rijkl - K * (g0[i, l] * g0[j, k] - g0[i, k] * g0[j, l])):
            ok = False
    check(ok, '12.24: R_ijkl = K(g_il g_jk - g_ik g_jl), arbitrary 3-jet')


def main():
    two_dimensional()
    sectional_basis()
    spheres()
    algebraic_identities()
    bianchi_jets()
    cross_connection()
    holonomy_square()
    parallel_curvature()
    surface_components()
    print('ok section-12: %d checks' % COUNT[0])


if __name__ == '__main__':
    main()
