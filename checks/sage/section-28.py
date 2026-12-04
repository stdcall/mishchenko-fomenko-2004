r"""Exact checks of § 28 "Curvature tensor" (Sage).  § 28 has no printed
answers; its computable claims are checked.

Run: sage -python checks/sage/section-28.py (plain asserts; do not use -O).
The last line of the output is "ok section-28: N checks".

Book: A. S. Mishchenko, Yu. P. Solov'ev, A. T. Fomenko, Sbornik zadach po
differentsial'noi geometrii i topologii, 2nd ed., Fizmatlit, 2004: § 28,
pp. 190-193 (problems 28.1-28.24).  Pages are the printed pages.  Expected
values are the book's, written below as literals read off the printed
pages; our Typst source is not parsed.  Where the book is wrong, the printed
reading stays as a refuted check beside the corrected one.

Conventions (those of the course by A. S. Mishchenko and A. T. Fomenko that
the book accompanies, ch. 5).  Christoffel symbols are written with the
direction first: nabla_(d_k) d_j = Gamma^i_kj d_i, as in 28.12
(omega^i_j = Gamma^i_kj du^k).  The curvature tensor R^i_(j,kl) is the
component of R(d_k, d_l) d_j, R(X, Y) = nabla_X nabla_Y - nabla_Y nabla_X -
nabla_[X,Y]; R_(ij,kl) = g_ia R^a_(j,kl); the Ricci tensor R_jl = R^i_(j,il)
and R = g^jl R_jl (the unit sphere has R_jl = (n - 1) g_jl).  The torsion
is T^p_lk = Gamma^p_lk - Gamma^p_kl (the components of T(d_l, d_k)).  A
generic connection or metric is represented by its 2-jet (or 3-jet) at a
point with independent indeterminates as coefficients, so an identity
checked this way holds for every connection (metric) in that dimension:
pointwise curvature identities depend only on these jets.

What is checked:

  * 28.1 (no printed answer): with the metric <X, Y> = tr X Y^T of § 27
    and R(X, Y)Z = -[[X, Y], Z]/4 (27.15 г)), the scalar curvature of SO(n)
    is n(n - 1)(n - 2)/8 for n = 2, ..., 6 (computed here).
  * 28.3: the space of tensors R_(ij,kl) skew in ij and in kl with the
    first Bianchi identity has dimension n^2(n^2 - 1)/12, n = 2, ..., 5.
  * 28.5 а), б): the printed Weyl tensor C_lmnk (with g = E, by
    GL(n)-equivariance, on a basis of the curvature tensors, and for one
    non-diagonal g) has the symmetries of R and g^ln C_lmnk = 0, N = 3, 4,
    5; for N = 3 it vanishes; the N(N + 1)/2 conditions are independent
    (the Ricci map is onto the symmetric tensors).  For a metric of
    constant curvature C = 0.
  * 28.5 в): the printed claim "metrics with equal Weyl tensors are
    conformally equivalent" is refuted: the Weyl tensor of every
    3-dimensional metric vanishes (above), while the Cotton tensor
    C_ijk = nabla_k P_ij - nabla_j P_ik, P = Ric - R g/4, vanishes for
    every metric e^(2 sigma) (dx^2 + dy^2 + dz^2) (generic sigma) and not
    for the metric dx^2 + dy^2 + (dz - x dy)^2; the latter is therefore not
    conformally flat, even locally, though its Weyl tensor equals that of
    the Euclidean metric.  The corrected statement (conformally equivalent
    metrics have equal Weyl tensors C^n_mlk) is checked for g and
    (1 + x^2 + yzw) g, g = diag(1 + y^2, 1 + x^2, 1 + w^2, 1 + xz), N = 4,
    where C != 0.
  * 28.6: n^2(n^2 - 1)/12 - n(n - 1)/2 = n(n - 1)(n - 2)(n + 3)/12; the
    printed n(n - 1)(n - 2)(n - 3)/12 is refuted (0 at n = 3, while б)
    lists three independent scalars); for one curvature tensor R in each
    n = 3, 4, 5 the infinitesimal action of so(n) is injective, so generic
    O(n)-orbits have dimension n(n - 1)/2; for n = 3 the scalars R,
    R_ij R^ij, det R_ij/det g_ij are functionally independent (Jacobian in
    the Ricci eigenvalues).
  * 28.10: Gaussian curvatures 0, 1/a^2, -1/a^2 of а)-в) (constant, as
    stated; the values are computed here).
  * 28.11: nabla_[l R^i_(k m]j) = S^p_[lk R^i_(m]pj) for a generic
    connection with torsion S^p_lk = Gamma^p_lk - Gamma^p_kl, n = 3, 4
    (the book's index order: R^i_kmj is the component of R(d_k, d_m) d_j);
    with the opposite sign of S it fails.
  * 28.12, 28.13: Cartan's equations Omega = d omega + omega ^ omega with
    R computed from the operator definition, and d Omega = Omega ^ omega -
    omega ^ Omega, for a generic connection (with torsion), n = 2, 3, 4
    (the second for n = 3, 4).
  * 28.14, 28.15: for a generic torsion-free connection, n = 3, 4, the
    coordinates x' = (x - x0) + Gamma(O)(x - x0)(x - x0)/2 have Gamma'(O) = 0;
    in coordinates with Gamma(O) = 0 the printed formulas for R^h_(ij.k)(O)
    and nabla_l R^h_(ij.k)(O) hold.
  * 28.16 а): the printed Bianchi identity for a generic torsion-free
    connection, n = 3, 4.  б) (with the corrected d/dx^m): nabla_l R^l_m =
    (1/2) dR/dx^m for three explicit non-diagonal metrics, n = 3.
  * 28.17: for g = H1^2 dq1^2 + H2^2 dq2^2 + H3^2 dq3^2 with generic H_i:
    R_(12,12) = -H1 H2 L1, R_(23,23) = -H2 H3 L2, R_(31,31) = -H3 H1 L3,
    R_(12,13) = -H1 M1, R_(23,21) = -H2 M2, R_(31,32) = -H3 M3, where L_i,
    M_i are the left minus right sides of the six relations (with the
    corrected d/dq); these six components determine R in dimension 3, so the
    relations are equivalent to flatness.  The relations hold for
    cylindrical, spherical, parabolic cylindrical, elliptic cylindrical,
    paraboloidal, prolate and oblate spheroidal coordinates (orthogonality
    and H_i = |dr/dq_i| computed from the coordinate maps).  The printed
    d/ds q^i has no mathematical reading and is not kept as a check.
  * 28.19: the counterexample to the second claim for complete
    non-compact manifolds: (dx^2 + dy^2 + dt^2)/t^2 has constant curvature
    -1 and is invariant under the translations (x, y) -> (x + 1, y),
    (x, y + 1), which commute and generate a free action of Z^2; Z^2 is not
    contained in a cyclic group.
  * 28.21 а): the counterexample in odd dimension: the rotation
    diag(R(2 pi/3), R(2 pi/3)) of R^4 and its square have no eigenvalue 1,
    so Z_3 acts freely and isometrically on S^3; the lens space S^3/Z_3 of
    curvature 1 has |pi_1| = 3, so it is neither S^3 nor RP^3.
  * 28.23 а) (no printed answer; computed here): yes, away from the great
    circle through x and y.  With the classical formula tan(E/2) =
    (x, y, z)/(1 + x.y + y.z + z.x) for the oriented area of a spherical
    triangle (checked on the octant triangle, E = pi/2), the area is
    harmonic in stereographic coordinates of z, for x = e1 and every y on
    the equator (rational parametrization); the Laplace-Beltrami operator
    of S^2 is a positive multiple of the flat one in these coordinates.

What these checks do NOT establish.  General dimensions (only the listed
n); the proofs of 28.2, 28.4, 28.7-28.9, 28.18-28.24; 28.23 б), в) are
not computed, and the spherical area formula used for а) is not proved
here; 28.16 б) only on three metrics; 28.5 в) (corrected) only on one
pair of metrics; 28.6 а) rests on the orbit-counting argument (only the
generic orbit dimension is computed); the theorems behind 28.19 and 28.21
(Preissmann's theorem, the classification of spherical space forms) are
not proved here.  Nothing here compares our text with the printed book.
"""
from itertools import permutations, product

from sage.all import (
    QQ, SR, Permutation, PolynomialRing, QuadraticField, assume, atan2, cos,
    cosh, diagonal_matrix, diff, exp, function, identity_matrix, matrix, pi,
    randint, set_random_seed, sin, sinh, sqrt, tan, var, vector,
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


def zero(expr):
    return bool(SR(expr).simplify_full() == 0)


def sign(p):
    return Permutation([i + 1 for i in p]).sign()


# ---------------------------------------------------------------------------
# Riemannian geometry of an explicit metric (entries in a ring with
# derivations D(f, i)).

class Metric:
    def __init__(self, g, D):
        self.n = n = g.nrows()
        self.g = g
        self.gi = g.inverse()
        self.D = D
        gi = self.gi
        self.Gam = [[[sum(gi[k, l] * (D(g[j, l], i) + D(g[i, l], j)
                                      - D(g[i, j], l)) for l in range(n)) / 2
                      for j in range(n)] for i in range(n)] for k in range(n)]
        G = self.Gam
        rng = range(n)
        # R^a_(b,cd)
        self.R = {}
        for a, b, c, d in product(rng, repeat=4):
            if c >= d:
                continue
            v = (D(G[a][d][b], c) - D(G[a][c][b], d)
                 + sum(G[a][c][e] * G[e][d][b] - G[a][d][e] * G[e][c][b]
                       for e in rng))
            self.R[a, b, c, d] = v
            self.R[a, b, d, c] = -v
        for a, b, c in product(rng, repeat=3):
            self.R[a, b, c, c] = 0
        self.Rl = {(a, b, c, d): sum(g[a, e] * self.R[e, b, c, d]
                                     for e in rng)
                   for a, b, c, d in product(rng, repeat=4)}
        self.Ric = matrix([[sum(self.R[i, j, i, l] for i in rng)
                            for l in rng] for j in rng])
        self.scal = sum(gi[j, l] * self.Ric[j, l] for j in rng for l in rng)

    def nabla2(self, T):
        """Covariant derivative of a (0, 2) tensor: (i, j, k) ->
        nabla_k T_ij."""
        n, G, D = self.n, self.Gam, self.D
        return {(i, j, k): D(T[i, j], k)
                - sum(G[a][k][i] * T[a, j] + G[a][k][j] * T[i, a]
                      for a in range(n))
                for i, j, k in product(range(n), repeat=3)}

    def weyl(self):
        """The printed C_lmnk (28.5 а), p. 190)."""
        return weyl_tensor(self.Rl, self.Ric, self.scal, self.g, self.n)

    def weyl_up(self):
        """C^l_(mnk) = g^lp C_pmnk."""
        C = self.weyl()
        n = self.n
        return {(l, m, a, k): sum(self.gi[l, p] * C[p, m, a, k]
                                  for p in range(n))
                for l, m, a, k in product(range(n), repeat=4)}


def weyl_tensor(Rl, Ric, scal, g, N):
    C = {}
    for l, m, a, k in product(range(N), repeat=4):
        n_ = a
        C[l, m, n_, k] = (
            Rl[l, m, n_, k]
            - (g[l, n_] * Ric[m, k] - g[l, k] * Ric[m, n_]
               - g[m, n_] * Ric[l, k] + g[m, k] * Ric[l, n_]) / (N - 2)
            + scal / ((N - 1) * (N - 2))
            * (g[l, n_] * g[m, k] - g[l, k] * g[m, n_]))
    return C


def frac_metric(names, entries):
    F = PolynomialRing(QQ, names).fraction_field()
    X = F.gens()
    g = matrix(F, entries(*X))
    return Metric(g, lambda f, i: f.derivative(X[i])), X


# ---------------------------------------------------------------------------
# 28.1: scalar curvature of SO(n).

def so_scalar():
    for n in range(2, 7):
        basis = []
        for i in range(n):
            for j in range(i + 1, n):
                E = matrix(QQ, n, n)
                E[i, j], E[j, i] = 1, -1
                basis.append(E)          # |E|^2 = tr E E^T = 2

        def ip(X, Y):
            return (X * Y.transpose()).trace()
        check(all(ip(A, B) == (2 if A is B else 0) for A in basis
                  for B in basis), '28.1 orthogonal basis of so(%d)' % n)
        # S = sum_(a,b) <R(e_a, e_b) e_b, e_a> = (1/4) sum |[e_a, e_b]|^2,
        # e_a = E_a/sqrt 2.
        S = sum(ip(A * B - B * A, A * B - B * A) for A in basis
                for B in basis) / 4 / 4
        check(S == QQ(n * (n - 1) * (n - 2)) / 8,
              '28.1 scalar curvature of SO(%d) = n(n-1)(n-2)/8' % n)


# ---------------------------------------------------------------------------
# 28.3, 28.5 а), б), 28.6: algebraic curvature tensors.

def curvature_space(n):
    """Basis of the tensors R_ijkl skew in ij, in kl, with the first
    Bianchi identity R_ijkl + R_iklj + R_iljk = 0."""
    idx = list(product(range(n), repeat=4))
    pos = {t: k for k, t in enumerate(idx)}
    rows = []

    def row(terms):
        r = [0] * len(idx)
        for c, t in terms:
            r[pos[t]] += c
        rows.append(r)
    for i, j, k, l in idx:
        row([(1, (i, j, k, l)), (1, (j, i, k, l))])
        row([(1, (i, j, k, l)), (1, (i, j, l, k))])
        row([(1, (i, j, k, l)), (1, (i, k, l, j)), (1, (i, l, j, k))])
    M = matrix(QQ, rows)
    K = M.right_kernel().basis()
    return [{t: v[pos[t]] for t in idx} for v in K]


def random_combination(B):
    """A random integer combination of the basis tensors B."""
    cs = [randint(-5, 5) for _ in B]
    return {t: sum(c * b[t] for c, b in zip(cs, B)) for t in B[0]}


def ricci_of(Rl, gi, n):
    Ric = matrix(QQ, n, n, lambda m, k: sum(gi[l, a] * Rl[l, m, a, k]
                                            for l in range(n)
                                            for a in range(n)))
    scal = sum(gi[m, k] * Ric[m, k] for m in range(n) for k in range(n))
    return Ric, scal


def has_curvature_symmetries(C, n):
    rng = range(n)
    return all(C[i, j, k, l] == -C[j, i, k, l]
               and C[i, j, k, l] == -C[i, j, l, k]
               and C[i, j, k, l] == C[k, l, i, j]
               and C[i, j, k, l] + C[i, k, l, j] + C[i, l, j, k] == 0
               for i, j, k, l in product(rng, repeat=4))


def algebraic_curvature():
    dims = {}
    for n in range(2, 6):
        B = curvature_space(n)
        dims[n] = B
        check(len(B) == n ** 2 * (n ** 2 - 1) / 12,
              '28.3 dimension n^2(n^2-1)/12, n = %d' % n)
    set_random_seed(2004)
    for N in (3, 4, 5):
        B = dims[N]
        E = identity_matrix(QQ, N)
        ricci_rank = matrix(QQ, [[ricci_of(R, E, N)[0][m, k]
                                  for m in range(N) for k in range(m, N)]
                                 for R in B]).rank()
        check(ricci_rank == N * (N + 1) / 2,
              '28.5 б) N(N+1)/2 independent conditions, N = %d' % N)
        ok_sym, ok_trace, all_zero = True, True, True
        for R in B:
            Ric, scal = ricci_of(R, E, N)
            C = weyl_tensor(R, Ric, scal, E, N)
            ok_sym = ok_sym and has_curvature_symmetries(C, N)
            ok_trace = ok_trace and all(
                sum(C[l, m, l, k] for l in range(N)) == 0
                for m in range(N) for k in range(N))
            all_zero = all_zero and all(c == 0 for c in C.values())
        check(ok_sym, '28.5 б) C has the symmetries of R (g = E), N = %d' % N)
        check(ok_trace, '28.5 б) C^l_mlk = 0 (g = E), N = %d' % N)
        if N == 3:
            check(all_zero, '28.5 the Weyl tensor vanishes for N = 3')
        else:
            check(not all_zero, '28.5 C != 0 for some R, N = %d' % N)
        # One non-diagonal metric g and a random curvature tensor for it.
        A = matrix(QQ, N, N, lambda i, j: randint(-3, 3))
        g = A * A.transpose() + identity_matrix(QQ, N)
        gi = g.inverse()
        R0 = random_combination(B)
        # Lower with g: B consists of tensors with the symmetries, any
        # combination is a curvature tensor for any metric.
        Ric, scal = ricci_of(R0, gi, N)
        C = weyl_tensor(R0, Ric, scal, g, N)
        check(has_curvature_symmetries(C, N)
              and all(sum(gi[l, a] * C[l, m, a, k] for l in range(N)
                          for a in range(N)) == 0
                      for m in range(N) for k in range(N)),
              '28.5 б) symmetries and g^ln C_lmnk = 0 for a non-diagonal g, '
              'N = %d' % N)
        # Constant curvature K: R_lmnk = K(g_ln g_mk - g_lk g_mn).
        Rc = {(l, m, a, k): 7 * (g[l, a] * g[m, k] - g[l, k] * g[m, a])
              for l, m, a, k in product(range(N), repeat=4)}
        Ric, scal = ricci_of(Rc, gi, N)
        check(Ric == 7 * (N - 1) * g, '28.5 constant curvature: Ric = (N-1)Kg')
        C = weyl_tensor(Rc, Ric, scal, g, N)
        check(all(c == 0 for c in C.values()),
              '28.5 C = 0 for constant curvature, N = %d' % N)

    # 28.6.
    nn = var('nn')
    check(((nn ** 2 * (nn ** 2 - 1) / 12 - nn * (nn - 1) / 2)
           - nn * (nn - 1) * (nn - 2) * (nn + 3) / 12).expand() == 0,
          '28.6 а) n^2(n^2-1)/12 - n(n-1)/2 = n(n-1)(n-2)(n+3)/12')
    printed = lambda k: k * (k - 1) * (k - 2) * (k - 3) / 12
    corrected = lambda k: k * (k - 1) * (k - 2) * (k + 3) / 12
    check(corrected(3) == 3, '28.6 а) corrected count 3 at n = 3, as in б)')
    refuted(printed(3) == 3, '28.6 а) printed n(n-1)(n-2)(n-3)/12 at n = 3')
    for n in (3, 4, 5):
        B = dims[n]
        R0 = random_combination(B)
        gens = []
        for i in range(n):
            for j in range(i + 1, n):
                Agen = matrix(QQ, n, n)
                Agen[i, j], Agen[j, i] = 1, -1
                gens.append(Agen)
        rows = []
        for Agen in gens:
            act = []
            for i, j, k, l in product(range(n), repeat=4):
                act.append(-sum(Agen[p, i] * R0[p, j, k, l]
                                + Agen[p, j] * R0[i, p, k, l]
                                + Agen[p, k] * R0[i, j, p, l]
                                + Agen[p, l] * R0[i, j, k, p]
                                for p in range(n)))
            rows.append(act)
        check(matrix(QQ, rows).rank() == n * (n - 1) / 2,
              '28.6 а) so(%d) acts with trivial stabilizer on R' % n)
    l1, l2, l3 = var('l1 l2 l3')
    inv = [l1 + l2 + l3, l1 ** 2 + l2 ** 2 + l3 ** 2, l1 * l2 * l3]
    J = matrix(SR, [[diff(f, v) for v in (l1, l2, l3)] for f in inv]).det()
    check(zero(J - 2 * (l1 - l2) * (l1 - l3) * (l2 - l3))
          or zero(J + 2 * (l1 - l2) * (l1 - l3) * (l2 - l3)),
          '28.6 б) R, R_ij R^ij, det R_ij/det g_ij independent (Jacobian)')


# ---------------------------------------------------------------------------
# 28.5 в): Weyl and Cotton tensors.

def cotton(M):
    n = M.n
    P = M.Ric - M.scal * M.g / 4
    dP = M.nabla2(P)
    return {(i, j, k): dP[i, j, k] - dP[i, k, j]
            for i, j, k in product(range(n), repeat=3)}


def weyl_and_cotton():
    # Conformally flat metrics in dimension 3 have zero Cotton tensor.
    xs = var('x y z')
    s = function('sigma')(*xs)
    g = exp(2 * s) * identity_matrix(SR, 3)
    M = Metric(g, lambda f, i: diff(f, xs[i]))
    C = cotton(M)
    check(all(zero(c) for c in C.values()),
          '28.5 в) Cotton tensor of e^(2 sigma) delta vanishes (generic '
          'sigma)')
    # The metric dx^2 + dy^2 + (dz - x dy)^2.
    Mn, X = frac_metric('x,y,z', lambda x, y, z: [[1, 0, 0],
                                                    [0, 1 + x ** 2, -x],
                                                    [0, -x, 1]])
    W = Mn.weyl()
    check(all(c == 0 for c in W.values()), '28.5 в) Weyl tensor of the '
          'metric dx^2 + dy^2 + (dz - x dy)^2 is 0, as for the Euclidean one')
    Cn = cotton(Mn)
    check(any(c != 0 for c in Cn.values()),
          '28.5 в) its Cotton tensor is not 0: not conformally flat')
    refuted(all(c == 0 for c in Cn.values()),
            '28.5 в) printed: equal Weyl tensors imply conformal '
            'equivalence (with the Euclidean metric)')
    # Corrected: conformal invariance of C^n_mlk, N = 4, on one example.
    ent = lambda x, y, z, w: diagonal_matrix([1 + y ** 2, 1 + x ** 2,
                                              1 + w ** 2, 1 + x * z])
    M1, X = frac_metric('x,y,z,w', ent)
    M2, X2 = frac_metric('x,y,z,w', lambda x, y, z, w:
                         (1 + x ** 2 + y * z * w) * ent(x, y, z, w))
    C1 = M1.weyl_up()
    C2 = M2.weyl_up()
    check(any(c != 0 for c in C1.values()), '28.5 в) example has C != 0')
    check(all(C1[t] == C2[t] for t in C1),
          '28.5 в) corrected: C^n_mlk of g and lambda g coincide (N = 4)')


# ---------------------------------------------------------------------------
# 28.10.

def constant_curvature():
    u, a = var('u a')
    assume(a != 0)
    # ds^2 = du^2 + G dv^2 with sqrt G = 1, cos(u/a), ch(u/a):
    # K = -(sqrt G)_uu/sqrt G.
    for label, sg, K in [('а', SR(1), 0), ('б', cos(u / a), 1 / a ** 2),
                         ('в', cosh(u / a), -1 / a ** 2)]:
        Kc = -diff(sg, u, 2) / sg
        check(zero(Kc - K), '28.10 %s) K = %s' % (label, K))


# ---------------------------------------------------------------------------
# Generic connections by jets.

def generic_connection(n, symmetric, order=2):
    """Gamma^a_bc(x) = A + B x + C x x/2 with independent coefficients
    (symmetric in b, c if requested); returns ring, x, Gamma."""
    names, keys = [], []
    pairs = [(b, c) for b in range(n) for c in range(n)
             if not symmetric or b <= c]
    for a, (b, c) in product(range(n), pairs):
        keys.append((a, b, c))
    monos = [()]
    for d in range(n):
        monos.append((d,))
    if order >= 2:
        for d in range(n):
            for e in range(d, n):
                monos.append((d, e))
    for (a, b, c) in keys:
        for m in monos:
            names.append('g_%d_%d_%d_%s' % (a, b, c, ''.join(map(str, m))))
    R = PolynomialRing(QQ, names + ['x%d' % i for i in range(n)])
    X = R.gens()[-n:]
    V = dict(zip(names, R.gens()))
    Gam = {}
    for (a, b, c) in keys:
        val = R(0)
        for m in monos:
            coef = V['g_%d_%d_%d_%s' % (a, b, c, ''.join(map(str, m)))]
            term = coef
            for d in m:
                term *= X[d]
            if len(m) == 2 and m[0] == m[1]:
                term /= 2
            val += term
        Gam[a, b, c] = val
        if symmetric:
            Gam[a, c, b] = val
    return R, X, Gam


def curvature_of(Gam, X, n):
    """R^i_(j,km) = component of R(d_k, d_m) d_j (direction first)."""
    Rm = {}
    for i, j, k, m in product(range(n), repeat=4):
        Rm[i, j, k, m] = (Gam[i, m, j].derivative(X[k])
                          - Gam[i, k, j].derivative(X[m])
                          + sum(Gam[i, k, p] * Gam[p, m, j]
                                - Gam[i, m, p] * Gam[p, k, j]
                                for p in range(n)))
    return Rm


def at0(f, X):
    return f.subs({x: 0 for x in X})


def nabla_R_at0(Gam, Rm, X, n):
    """nabla_l R^i_(j,km) at x = 0, keyed (l, i, j, k, m)."""
    G0 = {t: at0(v, X) for t, v in Gam.items()}
    R0 = {t: at0(v, X) for t, v in Rm.items()}
    out = {}
    for l, i, j, k, m in product(range(n), repeat=5):
        v = at0(Rm[i, j, k, m].derivative(X[l]), X)
        v += sum(G0[i, l, p] * R0[p, j, k, m] for p in range(n))
        v -= sum(G0[p, l, j] * R0[i, p, k, m] + G0[p, l, k] * R0[i, j, p, m]
                 + G0[p, l, m] * R0[i, j, k, p] for p in range(n))
        out[l, i, j, k, m] = v
    return out, G0, R0


def bianchi_with_torsion():
    for n in (3, 4):
        R, X, Gam = generic_connection(n, symmetric=False)
        Rm = curvature_of(Gam, X, n)
        dR, G0, R0 = nabla_R_at0(Gam, Rm, X, n)
        T = {(p, l, k): G0[p, l, k] - G0[p, k, l]
             for p, l, k in product(range(n), repeat=3)}

        def alt3(f, l, k, m):
            return sum(sign(s) * f(*[(l, k, m)[t] for t in s])
                       for s in permutations(range(3))) / 6
        ok_book, ok_opp = True, True
        for i, j in product(range(n), repeat=2):
            for l, k, m in product(range(n), repeat=3):
                lhs = alt3(lambda a, b, c: dR[a, i, j, b, c], l, k, m)
                rhs = alt3(lambda a, b, c: sum(T[p, a, b] * R0[i, j, c, p]
                                               for p in range(n)), l, k, m)
                # R^i_(m p j) in the book's order is our R0[i, j, m, p].
                ok_book = ok_book and lhs == rhs
                ok_opp = ok_opp and lhs == -rhs
        check(ok_book, '28.11 nabla_[l R^i_km]j = S^p_[lk R^i_m]pj, '
              'S = torsion, n = %d' % n)
        refuted(ok_opp, '28.11 the identity with -S, n = %d' % n)


def cartan_structure():
    for n in (2, 3, 4):
        R, X, Gam = generic_connection(n, symmetric=False)
        Rm = curvature_of(Gam, X, n)

        # R from the operator definition on coordinate fields:
        # nabla_U V = (U^a d_a V^c + U^a V^b Gamma^c_ab) d_c.
        def nab(U, V):
            return [sum(U[a] * V[c].derivative(X[a]) for a in range(n))
                    + sum(U[a] * V[b] * Gam[c, a, b] for a in range(n)
                          for b in range(n)) for c in range(n)]
        e = [[R(int(a == b)) for b in range(n)] for a in range(n)]
        ok = True
        for k, m, j in product(range(n), repeat=3):
            v = [p - q for p, q in zip(nab(e[k], nab(e[m], e[j])),
                                       nab(e[m], nab(e[k], e[j])))]
            ok = ok and all(v[i] == Rm[i, j, k, m] for i in range(n))
        check(ok, '28.12 R(d_k, d_m) d_j from the definition, n = %d' % n)
        # Forms as dicts {sorted index tuple: coefficient}.
        omega = {(i, j): {(k,): Gam[i, k, j] for k in range(n)}
                 for i, j in product(range(n), repeat=2)}
        Omega = {(i, j): {(k, m): Rm[i, j, k, m] for k in range(n)
                          for m in range(k + 1, n)}
                 for i, j in product(range(n), repeat=2)}
        ok = True
        for i, j in product(range(n), repeat=2):
            rhs = add_forms(d_form(omega[i, j], X),
                            *[wedge(omega[i, p], omega[p, j])
                              for p in range(n)])
            ok = ok and same_form(rhs, Omega[i, j])
        check(ok, '28.12 Omega = d omega + omega ^ omega, n = %d' % n)
        if n >= 3:
            # A pointwise identity in the generic jet: compare at x = 0.
            def zero_at(f):
                return {k: at0(v, X) for k, v in f.items()}
            om0 = {k: zero_at(f) for k, f in omega.items()}
            Om0 = {k: zero_at(f) for k, f in Omega.items()}
            ok = True
            for i, j in product(range(n), repeat=2):
                lhs = zero_at(d_form(Omega[i, j], X))
                rhs = add_forms(*([wedge(Om0[i, p], om0[p, j])
                                   for p in range(n)]
                                  + [scale(wedge(om0[i, p], Om0[p, j]), -1)
                                     for p in range(n)]))
                ok = ok and same_form(lhs, rhs)
            check(ok, '28.13 d Omega = Omega ^ omega - omega ^ Omega, n = %d'
                  % n)


def sort_sign(idx):
    idx = list(idx)
    if len(set(idx)) < len(idx):
        return 0, None
    s = sign(sorted(range(len(idx)), key=lambda t: idx[t]))
    return s, tuple(sorted(idx))


def add_forms(*fs):
    out = {}
    for f in fs:
        for k, v in f.items():
            out[k] = out.get(k, 0) + v
    return out


def scale(f, c):
    return {k: c * v for k, v in f.items()}


def wedge(f, h):
    out = {}
    for a, u in f.items():
        for b, v in h.items():
            s, key = sort_sign(a + b)
            if s:
                out[key] = out.get(key, 0) + s * u * v
    return out


def d_form(f, X):
    out = {}
    for a, u in f.items():
        for i in range(len(X)):
            s, key = sort_sign((i,) + a)
            if s:
                out[key] = out.get(key, 0) + s * u.derivative(X[i])
    return out


def same_form(f, h):
    keys = set(f) | set(h)
    return all(f.get(k, 0) == h.get(k, 0) for k in keys)


# ---------------------------------------------------------------------------
# 28.14-28.16 а): geodesic coordinates and Bianchi.

def geodesic_coordinates():
    for n in (3, 4):
        geodesic_coordinates_n(n)


def geodesic_coordinates_n(n):
    # 28.14: Gamma(O) generic symmetric, O = 0 (x0 = 0 by translation).
    names = ['G_%d_%d_%d' % (a, b, c) for a in range(n) for b in range(n)
             for c in range(b, n)]
    S = PolynomialRing(QQ, names + ['x%d' % i for i in range(n)])
    X = S.gens()[-n:]
    V = dict(zip(names, S.gens()))
    G = {(a, b, c): V['G_%d_%d_%d' % (a, min(b, c), max(b, c))]
         for a, b, c in product(range(n), repeat=3)}
    xp = [X[k] + sum(G[k, i, j] * X[i] * X[j] for i in range(n)
                     for j in range(n)) / 2 for k in range(n)]
    check(all(at0(f, X) == 0 for f in xp),
          '28.14 O has zero new coordinates, n = %d' % n)
    J = matrix(S, n, n, lambda k, i: at0(xp[k].derivative(X[i]), X))
    check(J == identity_matrix(S, n), '28.14 dx\'/dx = E at O, n = %d' % n)
    Ji = J.inverse()
    # d^2 x^a/dx'^i dx'^j at O = -(J^-1) d^2 x'/dx dx (J^-1)(J^-1).
    H = {(b, c, d): at0(xp[b].derivative(X[c]).derivative(X[d]), X)
         for b, c, d in product(range(n), repeat=3)}
    sec = {(a, i, j): -sum(Ji[a, b] * H[b, c, d] * Ji[c, i] * Ji[d, j]
                           for b in range(n) for c in range(n)
                           for d in range(n))
           for a, i, j in product(range(n), repeat=3)}
    Gp = {(k, i, j): sum(J[k, a] * (sum(G[a, b, c] * Ji[b, i] * Ji[c, j]
                                        for b in range(n) for c in range(n))
                                    + sec[a, i, j]) for a in range(n))
          for k, i, j in product(range(n), repeat=3)}
    check(all(v == 0 for v in Gp.values()),
          '28.14 the new Christoffel symbols vanish at O, n = %d' % n)

    # 28.15, 28.16 а): generic symmetric connection with Gamma(0) = 0.
    R, X, Gam = generic_connection(n, symmetric=True)
    Gam = {t: v - at0(v, X) for t, v in Gam.items()}
    Rm = curvature_of(Gam, X, n)
    dR, G0, R0 = nabla_R_at0(Gam, Rm, X, n)
    # R^h_(ij.k) = component of R(d_j, d_k) d_i = Rm[h, i, j, k].
    ok1 = all(R0[h, i, j, k] == at0(Gam[h, k, i].derivative(X[j])
                                    - Gam[h, j, i].derivative(X[k]), X)
              for h, i, j, k in product(range(n), repeat=4))
    check(ok1, '28.15 R^h_ij.k(O) = dGamma^h_ki/dx^j - dGamma^h_ji/dx^k, '
          'n = %d' % n)
    ok2 = all(dR[l, h, i, j, k]
              == at0(Gam[h, k, i].derivative(X[j]).derivative(X[l])
                     - Gam[h, j, i].derivative(X[k]).derivative(X[l]), X)
              for l, h, i, j, k in product(range(n), repeat=5))
    check(ok2, '28.15 nabla_l R^h_ij.k(O) = second derivatives of Gamma, '
          'n = %d' % n)
    # 28.16 а) for a generic torsion-free connection (Gamma(0) arbitrary).
    R, X, Gam = generic_connection(n, symmetric=True)
    Rm = curvature_of(Gam, X, n)
    dR, G0, R0 = nabla_R_at0(Gam, Rm, X, n)
    ok3 = all(dR[m, a, i, k, l] + dR[l, a, i, m, k] + dR[k, a, i, l, m] == 0
              for a, i, k, l, m in product(range(n), repeat=5))
    check(ok3, '28.16 а) nabla_m R^n_ikl + nabla_l R^n_imk + nabla_k R^n_ilm '
          '= 0, n = %d' % n)


def contracted_bianchi():
    metrics = [
        lambda x, y, z: [[1 + x ** 2, x * y, 0], [x * y, 1 + z ** 2, y],
                         [0, y, 2 + x]],
        lambda x, y, z: [[1, 0, x], [0, 1 + y ** 2, 0], [x, 0, 3]],
        lambda x, y, z: [[2 + y * z, 1, 0], [1, 1 + x ** 2, z],
                         [0, z, 1 + y]],
    ]
    for t, ent in enumerate(metrics):
        M, X = frac_metric('x,y,z', ent)
        n = 3
        Rmix = M.gi * M.Ric      # R^l_m = g^la R_am
        G = M.Gam
        ok = True
        for m in range(n):
            div = sum(Rmix[l, m].derivative(X[l]) for l in range(n))
            div += sum(G[l][l][p] * Rmix[p, m] for l in range(n)
                       for p in range(n))
            div -= sum(G[p][l][m] * Rmix[l, p] for l in range(n)
                       for p in range(n))
            ok = ok and div == M.scal.derivative(X[m]) / 2
        check(ok, '28.16 б) nabla_l R^l_m = (1/2) dR/dx^m, metric %d'
              % (t + 1))


# ---------------------------------------------------------------------------
# 28.17: Lamé relations.

def lame_expressions(H, D):
    H1, H2, H3 = H

    def L(a, b, c):
        Ha, Hb, Hc = H[a], H[b], H[c]
        return (D(D(Hb, a) / Ha, a) + D(D(Ha, b) / Hb, b)
                + D(Ha, c) * D(Hb, c) / Hc ** 2)

    def M(a, b, c):
        # d^2 H_a/dq^b dq^c = (1/H_c) dH_c/dq^b dH_a/dq^c
        #                     + (1/H_b) dH_a/dq^b dH_b/dq^c
        Ha, Hb, Hc = H[a], H[b], H[c]
        return (D(D(Ha, b), c) - D(Hc, b) * D(Ha, c) / Hc
                - D(Ha, b) * D(Hb, c) / Hb)
    # The six printed relations, in the printed order.
    return [L(0, 1, 2), L(1, 2, 0), L(2, 0, 1),
            M(0, 1, 2), M(1, 2, 0), M(2, 0, 1)]


def lame():
    q = var('q1 q2 q3')
    H = [function('H%d' % (i + 1))(*q) for i in range(3)]

    def D(f, i):
        return diff(f, q[i])
    M = Metric(diagonal_matrix(SR, [h ** 2 for h in H]), D)
    L1, L2, L3, M1, M2, M3 = lame_expressions(H, D)
    Rl = M.Rl
    pairs = [((0, 1, 0, 1), -H[0] * H[1] * L1),
             ((1, 2, 1, 2), -H[1] * H[2] * L2),
             ((2, 0, 2, 0), -H[2] * H[0] * L3), ((0, 1, 0, 2), -H[0] * M1),
             ((1, 2, 1, 0), -H[1] * M2), ((2, 0, 2, 1), -H[2] * M3)]
    for idx, val in pairs:
        check(zero(Rl[idx] - val), '28.17 R_%s in terms of the Lamé '
              'relations' % ''.join(str(i + 1) for i in idx))
    # In dimension 3 the pairs of index pairs {ab, cd} (a < b, c < d) of
    # the six components above are all six: they determine R.
    pp = [(0, 1), (0, 2), (1, 2)]
    covered = set(frozenset([tuple(sorted(i[:2])), tuple(sorted(i[2:]))])
                  for i, _ in pairs)
    check(covered == set(frozenset([p1, p2]) for p1 in pp for p2 in pp),
          '28.17 the six components determine the curvature tensor')

    # Coordinate systems.
    u, v, w = var('u v w')
    for s in (u, v, w):
        assume(s > 0)
    a = var('a')
    assume(a > 0)
    systems = {
        'cylindrical': [u * cos(v), u * sin(v), w],
        'spherical': [u * sin(v) * cos(w), u * sin(v) * sin(w), u * cos(v)],
        'parabolic cylindrical': [(u ** 2 - v ** 2) / 2, u * v, w],
        'elliptic cylindrical': [a * cosh(u) * cos(v), a * sinh(u) * sin(v),
                                 w],
        'paraboloidal': [u * v * cos(w), u * v * sin(w),
                         (v ** 2 - u ** 2) / 2],
        'prolate spheroidal': [a * sinh(u) * sin(v) * cos(w),
                               a * sinh(u) * sin(v) * sin(w),
                               a * cosh(u) * cos(v)],
        'oblate spheroidal': [a * cosh(u) * cos(v) * cos(w),
                              a * cosh(u) * cos(v) * sin(w),
                              a * sinh(u) * sin(v)],
    }
    qs = (u, v, w)
    for name, r in systems.items():
        r = vector(SR, r)
        cols = [diff(r, s) for s in qs]
        orth = all(zero(cols[i] * cols[j]) for i in range(3)
                   for j in range(i + 1, 3))
        check(orth, '28.17 %s coordinates are orthogonal' % name)
        Hs = [sqrt((c * c).simplify_full()).canonicalize_radical()
              for c in cols]
        rel = lame_expressions(Hs, lambda f, i: diff(f, qs[i]))
        check(all(zero(e.canonicalize_radical()) for e in rel),
              '28.17 the six relations in %s coordinates' % name)


# ---------------------------------------------------------------------------
# 28.19, 28.21: counterexamples.

def counterexamples():
    # 28.19: upper half-space (dx^2 + dy^2 + dt^2)/t^2.
    M, X = frac_metric('x,y,t', lambda x, y, t:
                       diagonal_matrix([1 / t ** 2] * 3))
    g = M.g
    ok = all(M.Rl[i, j, k, l] == -(g[i, k] * g[j, l] - g[i, l] * g[j, k])
             for i, j, k, l in product(range(3), repeat=4))
    check(ok, '28.19 (dx^2 + dy^2 + dt^2)/t^2 has constant curvature -1')
    check(all(e.derivative(X[0]) == 0 and e.derivative(X[1]) == 0
              for e in g.list()),
          '28.19 the unit translations in x and y are isometries')
    v1, v2 = vector(QQ, [1, 0]), vector(QQ, [0, 1])
    check(matrix([v1, v2]).det() != 0,
          '28.19 Z^2 = <a, b> acts freely; a, b are not powers of one '
          'element (independent translation vectors)')
    # 28.21 а): lens space L(3, 1).
    K = QuadraticField(3, 's3')
    s3 = K.gen()
    Rt = matrix(K, [[-1 / K(2), -s3 / 2], [s3 / 2, -1 / K(2)]])
    gmat = matrix.block_diagonal([Rt, Rt])
    E = identity_matrix(K, 4)
    check(gmat ** 3 == E and gmat * gmat.transpose() == E
          and gmat.det() == 1, '28.21 g in SO(4), g^3 = E')
    check((gmat - E).det() != 0 and (gmat ** 2 - E).det() != 0,
          '28.21 g, g^2 have no eigenvalue 1: Z_3 acts freely on S^3')


def triangle_area():
    def excess(a, b, c):
        num = matrix(SR, [a, b, c]).det()
        return 2 * atan2(num, 1 + a * b + b * c + c * a)
    e = [vector(SR, r) for r in identity_matrix(QQ, 3).rows()]
    E = excess(*e)
    check(zero(tan(E / 2) - 1) and zero(E - pi / 2),
          '28.23 the area formula on the octant triangle: pi/2')
    u, v, s = var('u v s', domain='real')
    r2 = u ** 2 + v ** 2
    z = vector(SR, [2 * u, 2 * v, r2 - 1]) / (1 + r2)
    check(zero(z * z - 1), '28.23 stereographic parametrization of S^2')
    y = vector(SR, [(1 - s ** 2) / (1 + s ** 2), 2 * s / (1 + s ** 2), 0])
    f = excess(e[0], y, z)
    check(zero(diff(f, u, 2) + diff(f, v, 2)),
          '28.23 а) the area of the triangle x y z is harmonic in z')


def main():
    so_scalar()
    algebraic_curvature()
    weyl_and_cotton()
    constant_curvature()
    bianchi_with_torsion()
    cartan_structure()
    geodesic_coordinates()
    contracted_bianchi()
    lame()
    counterexamples()
    triangle_area()
    print('ok section-28: %d checks' % COUNT[0])


if __name__ == '__main__':
    main()
