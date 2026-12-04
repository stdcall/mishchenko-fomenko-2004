r"""Exact checks of Section 8 "Tensors" (Sage).

Run: sage -python checks/sage/section-08.py (plain asserts; do not use -O).
The last line of the output is "ok section-08: N checks".

Book: A. S. Mishchenko, Yu. P. Solov'ev, A. T. Fomenko, Sbornik zadach po
differentsial'noi geometrii i topologii, 2nd ed., Fizmatlit, Moscow, 2004,
Section 8 (problems pp. 62-65, answers p. 297).  Pages are the printed
pages.  The expected values are the book's: valences and formulas written
below as literals read off the printed page; our Typst source is not
parsed.  Where the book is wrong, the printed reading is kept as a refuted
check (function `refuted`: the printed reading must fail) next to the
corrected one.  Tensors over a space V of dimension n are arrays of
rationals; V^(x)k is QQ^(n^k) with the index tuples in lexicographic order,
a permutation acts by permuting the indices, Alt and Sym are the averages
of sgn(s) s and of s over the symmetric group.  A change of basis is
e'_b = P^j_b e_j, i.e. x = P y for the coordinates: a (p, q)-tensor gets p
factors P^(-1) and q factors P.  Matrices with independent entries are
generic matrices over the fraction field of QQ[entries]; arbitrary
functions are symbolic functions.  No floating point is used.

What is checked:

  * 8.1 (answer p. 297, "а) (0, 1); б) (0, 2); в) (1, 1); г) (0, 2)"):
    the gradient of an arbitrary function f(x^1, x^2) under the change
    x^1 = y^1 + (y^2)^2, x^2 = y^2 + (y^1)^3 transforms as a (0, 1)-tensor;
    the Hessian transforms as a (0, 2)-tensor up to the term
    (df/dx^k) d^2 x^k/dy dy, which vanishes where grad f = 0, and fails to
    be a tensor at a point where grad f != 0 (f = x^1); the matrix of an
    operator and of a bilinear form in the basis e' (from the definition)
    obey the (1, 1)- and (0, 2)-laws (n = 2, 3, generic);
  * 8.2-8.6: delta^i_j is invariant, delta_ij is not (P = (1 1; 0 1));
    the inverse of a (2, 0)-tensor obeys the (0, 2)-law; J^T g J is
    symmetric, nondegenerate and positive definite with g; swapping the
    upper and lower index of e_1 (x) e^2 and the derivative of df are not
    tensorial (explicit counterexamples);
  * 8.8 (answer p. 297, "dim V_n^m = k^(n + m)"): the rank of Sage's
    module of tensors of type (m, n) over V = QQ^k, for k <= 4 and
    m + n <= 3;
  * 8.9-8.12 (n = dim V = 2, 3; k = 2, 3 indices, and k = 4 for n = 2):
    T = Sym T + Alt T and Sym, Alt are complementary on V (x) V; with
    three indices symmetric and skew tensors do not span V^(x)3, and
    e_1 (x) e_1 (x) e_2 (n = 2) is not such a sum; Alt and Sym are
    projectors; Alt + Sym = 1 exactly for k = 2; e_1 (x) e_2 (x) e_1 -
    e_2 (x) e_1 (x) e_1 lies in both kernels; every permutation of indices
    commutes with Alt and Sym; Alt Sym = Sym Alt = 0; the theory text of
    p. 64: A^(x)k commutes with Alt and Sym, so Lambda^(x)k A and
    S^(x)k A map Lambda^(x)k V and S^(x)k V into themselves.  In 8.10
    "n > 2" is read as the number of indices; for dim V = 1 the sum
    Alt + Sym is 1 for every k (checked for k = 3), so the statement
    needs dim V >= 2;
  * 8.16: in an arbitrary basis (generic 3 x 3) the mixed product has the
    components det(e_1, e_2, e_3) eps_ijk and obeys the (0, 3)-law, and the
    components c^k_ij of the vector product are g^(kl) m_ijl;
  * 8.20: a v + b v^T = 0 is preserved by changes of coordinates, and
    (a^2 - b^2) v_ij is a combination of the equations;
  * 8.21: if g P and g Q are symmetric, then g(PQ + QP) is symmetric and
    g(PQ - QP) is skew (n = 2, 3, generic);
  * 8.22: g(grad f, w) = df(w), hence grad f is orthogonal to the level
    surfaces (n = 2, 3, generic);
  * 8.23: N(fX, Y) = N(X, fY) = f N(X, Y) and N(Y, X) = -N(X, Y) on R^2 for
    arbitrary A, X, Y, f: N is a tensor of type (1, 2);
  * 8.26 (p. 64): with omega != 0, for n <= 5, all p and three nonzero
    omega, the kernel of xi -> xi ^ omega on Lambda^p equals
    omega ^ Lambda^(p - 1); the printed statement without omega != 0 is
    refuted by omega = 0, xi = e^1;
  * 8.27, 8.28: T_ijk symmetric in (i, j) and skew in (j, k) vanishes
    (n <= 4, the solution space is 0); a_ij b^ij = 0 (n <= 5, generic).

Not checked (no printed answer): 8.7, 8.13-8.15, 8.17-8.19, 8.24, 8.25,
8.29-8.37 (computational problems without answers).

What these checks do NOT establish.  Identities with generic matrices hold
for all matrices of the stated size where the denominators do not vanish;
statements about all n or all k are checked only for the dimensions
listed.  8.26 for an arbitrary nonzero omega follows from the cases
checked only through the transitivity of GL(V) on nonzero covectors.
Nothing here compares our text with the printed book.
"""
from itertools import permutations, product

from sage.all import (
    QQ, SR, FiniteRankFreeModule, Permutation, PolynomialRing, diff,
    factorial, function, matrix, var, vector,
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
    return bool(SR(e).simplify_full() == 0)


def generic(n, name):
    """A generic n x n matrix over the fraction field of QQ[entries]."""
    names = ['%s%d%d' % (name, i, j) for i in range(n) for j in range(n)]
    R = PolynomialRing(QQ, names)
    F = R.fraction_field()
    return matrix(F, n, n, [F(t) for t in R.gens()])


def generic_sym(n, names_prefix, F, gens):
    M = matrix(F, n, n)
    for i in range(n):
        for j in range(i, n):
            M[i, j] = M[j, i] = next(gens)
    return M


# ---------------------------------------------------------------------------
# 8.1-8.8: transformation laws.

def laws():
    y1, y2, X1, X2 = var('y1 y2 X1 X2')
    f = function('f')
    x1, x2 = y1 + y2 ** 2, y2 + y1 ** 3
    J = matrix(SR, [[diff(x1, y1), diff(x1, y2)], [diff(x2, y1), diff(x2, y2)]])
    F = f(x1, x2)
    at = {X1: x1, X2: x2}
    grad_x = vector(SR, [diff(f(X1, X2), X1).subs(at),
                         diff(f(X1, X2), X2).subs(at)])
    grad_y = vector(SR, [diff(F, y1), diff(F, y2)])
    check(all(zero(e) for e in grad_y - J.transpose() * grad_x),
          '8.1 а): dF/dy^a = (dx^i/dy^a) df/dx^i, the (0, 1)-law')
    H_x = matrix(SR, 2, 2, lambda i, j: diff(f(X1, X2), [X1, X2][i],
                                             [X1, X2][j]).subs(at))
    H_y = matrix(SR, 2, 2, lambda a, b: diff(F, [y1, y2][a], [y1, y2][b]))
    extra = sum(grad_x[k] * matrix(SR, 2, 2, lambda a, b: diff(
        [x1, x2][k], [y1, y2][a], [y1, y2][b])) for k in range(2))
    check(all(zero(e) for e in (H_y - J.transpose() * H_x * J - extra).list()),
          '8.1 б): the Hessian obeys the (0, 2)-law up to '
          '(df/dx^k) d^2x^k/dy^a dy^b, zero "в точках, где градиент функции '
          'f равен нулю"')
    # f = x^1: H_x = 0, grad f = (1, 0) != 0, but H_y = diag(0, 2).
    Hy1 = matrix(SR, 2, 2, lambda a, b: diff(x1, [y1, y2][a], [y1, y2][b]))
    check(Hy1 != 0,
          '8.1 б), 8.6: for f = x^1 the Hessian is 0 in x and not 0 in y: '
          'away from critical points d_i d_j f is not a tensor')
    for n in (2, 3):
        P = generic(n, 'p')
        Fq = P.base_ring()
        C = matrix(Fq, n, n, lambda i, j: Fq(QQ(i + 2 * j + 1) * (i - j + 2)))
        B = matrix(Fq, n, n, lambda i, j: Fq(QQ(3 * i - j + 1)))
        # Operator: A e_j = C^i_j e_i; new basis e'_b = P^j_b e_j.  Its
        # matrix C' is defined by A e'_b = C'^a_b e'_a, i.e. P C' = C P.
        Cn = P.solve_right(C * P)
        check(Cn == P.inverse() * C * P,
              '8.1 в): the matrix of an operator obeys the (1, 1)-law '
              '(n = %d)' % n)
        Bn = matrix(Fq, n, n, lambda a, b: (P.column(a) * B
                                            * P.column(b)))
        check(Bn == P.transpose() * B * P and Bn != P.inverse() * B * P,
              '8.1 г): the matrix of a bilinear form obeys the (0, 2)-law, '
              'not the (1, 1)-law (n = %d)' % n)
        Id = matrix.identity(Fq, n)
        check(P.inverse() * Id * P == Id,
              '8.2: delta^i_j is a (1, 1)-tensor (n = %d)' % n)
    P = matrix(QQ, [[1, 1], [0, 1]])
    check(P.transpose() * P != 1,
          '8.2: delta_ij = 1 for i = j in every basis is not a (0, 2)-tensor '
          '(the basis e_1, e_1 + e_2)')
    for n in (2, 3):
        names = (['p%d%d' % (i, j) for i in range(n) for j in range(n)]
                 + ['s%d%d' % (i, j) for i in range(n) for j in range(i, n)])
        R = PolynomialRing(QQ, names)
        Fq = R.fraction_field()
        g = iter(Fq(t) for t in R.gens())
        P = matrix(Fq, n, n, [next(g) for _ in range(n * n)])
        xi = generic_sym(n, 's', Fq, g)
        Pi = P.inverse()
        xi_new = Pi * xi * Pi.transpose()           # (2, 0)-law
        check(xi_new.inverse() == P.transpose() * xi.inverse() * P,
              '8.3: eta = xi^(-1) obeys the (0, 2)-law (n = %d)' % n)
        gg = xi
        g_new = P.transpose() * gg * P
        w = vector(Fq, [Fq(k + 1) for k in range(n)])
        check(g_new.transpose() == g_new
              and g_new.det() == P.det() ** 2 * gg.det()
              and w * g_new * w == (P * w) * gg * (P * w),
              '8.4: J^T g J is symmetric, det = (det J)^2 det g != 0 and '
              'v^T (J^T g J) v = (Jv)^T g (Jv) > 0 (n = %d)' % n)
    # 8.5: T = e_1 (x) e^2, T^1_2 = 1; the swapped array S^i_j = T^j_i.
    T = matrix(QQ, [[0, 1], [0, 0]])
    P = matrix(QQ, [[1, 1], [0, 1]])
    check((P.inverse() * T * P).transpose() != P.inverse() * T.transpose() * P,
          '8.5: swapping the upper and lower index of e_1 (x) e^2 does not '
          'commute with the change to e_1, e_1 + e_2')
    # 8.8: the rank of the module of tensors of type (m, n) over V.
    for k in range(1, 5):
        V = FiniteRankFreeModule(QQ, k, name='V')
        for m in range(4):
            for nn in range(4 - m):
                check(V.tensor_module(m, nn).rank() == k ** (nn + m),
                      '8.8: dim V_n^m = k^(n + m) (k = %d, m = %d, n = %d)'
                      % (k, m, nn))


# ---------------------------------------------------------------------------
# 8.9-8.12: symmetrization and alternation.

def perm_matrix(n, k, s):
    """(s T)_(i_1 ... i_k) = T_(i_s(1) ... i_s(k)); s a tuple of 0..k-1."""
    idx = list(product(range(n), repeat=k))
    pos = {t: m for m, t in enumerate(idx)}
    M = matrix(QQ, len(idx), len(idx))
    for m, t in enumerate(idx):
        M[m, pos[tuple(t[s[r]] for r in range(k))]] = 1
    return M


def sign(s):
    return Permutation([i + 1 for i in s]).sign()


def alt_sym(n, k):
    perms = list(permutations(range(k)))
    mats = {s: perm_matrix(n, k, s) for s in perms}
    Alt = sum(sign(s) * mats[s] for s in perms) / factorial(k)
    Sym = sum(mats[s] for s in perms) / factorial(k)
    return Alt, Sym, mats


def basis_tensor(n, idx):
    k = len(idx)
    v = vector(QQ, n ** k)
    v[sum(idx[r] * n ** (k - 1 - r) for r in range(k))] = 1
    return v


def symmetric_skew():
    for n in (2, 3):
        for k in (2, 3, 4):
            if n == 3 and k == 4:
                continue
            Alt, Sym, mats = alt_sym(n, k)
            one = matrix.identity(QQ, n ** k)
            check(Alt ** 2 == Alt and Sym ** 2 == Sym,
                  '8.10: Alt and Sym are projectors (n = %d, k = %d)' % (n, k))
            if k == 2:
                check(Alt + Sym == one and Alt * Sym == 0,
                      '8.9: T = Sym T + Alt T uniquely for two indices '
                      '(n = %d)' % n)
            else:
                check(Alt + Sym != one,
                      '8.10: Alt + Sym != 1 for k = %d > 2 (n = %d)' % (k, n))
            check(all(m * Alt == Alt * m and m * Sym == Sym * m
                      for m in mats.values()),
                  '8.11: permutations of indices commute with Alt and Sym '
                  '(n = %d, k = %d)' % (n, k))
            check(Alt * Sym == 0 and Sym * Alt == 0,
                  '8.12: Alt Sym = Sym Alt = 0 (n = %d, k = %d)' % (n, k))
            A = matrix(QQ, n, n, lambda i, j: (i + 1) * (j + 2) - (i == j) * 3
                       + i ** 2)
            Ak = A
            for _ in range(k - 1):
                Ak = Ak.tensor_product(A)
            check(Ak * Alt == Alt * Ak and Ak * Sym == Sym * Ak,
                  'p. 64: A^(x)%d commutes with Alt and Sym, so it maps '
                  'Lambda^(x)k V and S^(x)k V into themselves (n = %d)'
                  % (k, n))
        Alt, Sym, _ = alt_sym(n, 3)
        Tk = basis_tensor(n, (0, 1, 0)) - basis_tensor(n, (1, 0, 0))
        check(Alt * Tk == 0 and Sym * Tk == 0 and Tk != 0,
              '8.10: e_1 (x) e_2 (x) e_1 - e_2 (x) e_1 (x) e_1 lies in the '
              'kernels of Alt and Sym (n = %d, k = 3)' % n)
        check(Alt.rank() + Sym.rank() < n ** 3,
              '8.9: symmetric and skew tensors with three indices do not '
              'span V^(x)3 (n = %d)' % n)
    Alt, Sym, _ = alt_sym(2, 3)
    T3 = basis_tensor(2, (0, 0, 1))
    span = Sym.column_space() + Alt.column_space()
    check(T3 not in span,
          '8.9: e_1 (x) e_1 (x) e_2 (n = 2) is not a sum of a symmetric and a '
          'skew tensor')
    Alt, Sym, _ = alt_sym(1, 3)
    check(Alt + Sym == 1,
          '8.10, scope: for dim V = 1 Alt + Sym = 1 also for k = 3, so "n > 2" '
          'there is the number of indices and dim V >= 2 is needed')


# ---------------------------------------------------------------------------
# 8.16, 8.20-8.23: identities.

def eps3(i, j, k):
    return sign((i, j, k)) if len({i, j, k}) == 3 else 0


def identities():
    B = generic(3, 'b')                   # columns: the basis vectors
    Fq = B.base_ring()
    e = [B.column(i) for i in range(3)]

    def cross(p, q):
        return vector(Fq, [p[1] * q[2] - p[2] * q[1], p[2] * q[0] - p[0] * q[2],
                           p[0] * q[1] - p[1] * q[0]])

    m = {(i, j, k): matrix(Fq, [e[i], e[j], e[k]]).det()
         for i in range(3) for j in range(3) for k in range(3)}
    check(all(m[t] == B.det() * eps3(*t) for t in m),
          '8.16: the mixed product has the components '
          'det(e_1, e_2, e_3) eps_ijk')
    P = matrix(QQ, [[1, 2, 0], [0, 1, -1], [1, 0, 1]])
    Bn = B * P
    en = [Bn.column(i) for i in range(3)]
    check(all(matrix(Fq, [en[a], en[b], en[c]]).det()
              == sum(P[i, a] * P[j, b] * P[k, c] * m[(i, j, k)]
                     for i in range(3) for j in range(3) for k in range(3))
              for a in range(3) for b in range(3) for c in range(3)),
          '8.16: the mixed product obeys the (0, 3)-law')
    g = B.transpose() * B
    gi = g.inverse()
    ok = True
    for i in range(3):
        for j in range(3):
            cvec = B.solve_right(cross(e[i], e[j]))      # c^k_ij
            ok = ok and all(cvec[k] == sum(gi[k, l] * m[(i, j, l)]
                                           for l in range(3))
                            for k in range(3))
    check(ok, '8.16: e_i x e_j = c^k_ij e_k with c^k_ij = g^(kl) m_ijl: the '
              'two tensors differ by raising the last index')

    # 8.20.
    for n in (2, 3):
        names = (['p%d%d' % (i, j) for i in range(n) for j in range(n)]
                 + ['v%d%d' % (i, j) for i in range(n) for j in range(n)]
                 + ['a', 'b'])
        R = PolynomialRing(QQ, names)
        Fq = R.fraction_field()
        gens = [Fq(t) for t in R.gens()]
        P = matrix(Fq, n, n, gens[:n * n])
        v = matrix(Fq, n, n, gens[n * n:2 * n * n])
        a, b = gens[-2:]
        vn = P.transpose() * v * P
        check(P.transpose() * (a * v + b * v.transpose()) * P
              == a * vn + b * vn.transpose(),
              '8.20: a v_ij + b v_ji = 0 holds in every coordinate system '
              '(n = %d)' % n)
        E = a * v + b * v.transpose()
        check((a ** 2 - b ** 2) * v == a * E - b * E.transpose(),
              '8.20: (a^2 - b^2) v_ij = a(a v_ij + b v_ji) - b(a v_ji + '
              'b v_ij), so v != 0 forces a = b or a = -b (n = %d)' % n)

    # 8.21, 8.22.
    for n in (2, 3):
        names = (['g%d%d' % (i, j) for i in range(n) for j in range(i, n)]
                 + ['s%d%d' % (i, j) for i in range(n) for j in range(i, n)]
                 + ['t%d%d' % (i, j) for i in range(n) for j in range(i, n)]
                 + ['d%d' % i for i in range(n)]
                 + ['w%d' % i for i in range(n)])
        R = PolynomialRing(QQ, names)
        Fq = R.fraction_field()
        it = iter(Fq(t) for t in R.gens())
        G = generic_sym(n, 'g', Fq, it)
        S1 = generic_sym(n, 's', Fq, it)
        S2 = generic_sym(n, 't', Fq, it)
        df = vector(Fq, [next(it) for _ in range(n)])
        w = vector(Fq, [next(it) for _ in range(n)])
        Pm, Qm = G.inverse() * S1, G.inverse() * S2   # g P, g Q symmetric
        L1, L2 = G * (Pm * Qm + Qm * Pm), G * (Pm * Qm - Qm * Pm)
        check(L1 == L1.transpose() and L2 == -L2.transpose(),
              '8.21: g(PQ + QP) is symmetric, g(PQ - QP) skew (n = %d)' % n)
        gradf = G.inverse() * df
        check(gradf * G * w == df * w,
              '8.22: g(grad f, w) = df(w) = 0 for w tangent to a level '
              'surface (n = %d)' % n)

    # 8.23: the Nijenhuis tensor on R^2.
    x, y = var('x y')
    co = (x, y)

    def fld(name):
        return vector(SR, [function('%s%d' % (name, i))(x, y) for i in (1, 2)])

    def bracket(X, Y):
        return vector(SR, [sum(X[j] * diff(Y[i], co[j])
                               - Y[j] * diff(X[i], co[j]) for j in range(2))
                           for i in range(2)])

    A = matrix(SR, 2, 2, lambda i, j: function('a%d%d' % (i, j))(x, y))
    X, Y = fld('X'), fld('Y')
    f = function('f')(x, y)

    def N(U, W):
        return (A * A * bracket(U, W) - A * bracket(A * U, W)
                - A * bracket(U, A * W) + bracket(A * U, A * W))

    base = N(X, Y)
    check(all(zero(t) for t in N(f * X, Y) - f * base)
          and all(zero(t) for t in N(X, f * Y) - f * base),
          '8.23: N(fX, Y) = N(X, fY) = f N(X, Y): N is a tensor field')
    check(all(zero(t) for t in N(Y, X) + base),
          '8.23: N(Y, X) = -N(X, Y): type (1, 2), skew in X, Y')


# ---------------------------------------------------------------------------
# 8.26-8.28.

def wedge_matrix(n, p, w):
    """The matrix of xi -> xi ^ w from Lambda^p to Lambda^(p + 1)."""
    from itertools import combinations
    src = list(combinations(range(n), p))
    dst = list(combinations(range(n), p + 1))
    pos = {t: m for m, t in enumerate(dst)}
    M = matrix(QQ, len(dst), len(src))
    for c, I in enumerate(src):
        for k in range(n):
            if k in I or w[k] == 0:
                continue
            sgn = (-1) ** sum(1 for i in I if i > k)
            M[pos[tuple(sorted(I + (k,)))], c] += sgn * w[k]
    return M


def exterior():
    for n in range(2, 6):
        omegas = [[1] + [0] * (n - 1), list(range(1, n + 1)),
                  [0] * (n - 2) + [2, -3]]
        for w in omegas:
            ok = True
            for p in range(1, n + 1):
                after = wedge_matrix(n, p, w)  # Lambda^p -> Lambda^(p+1)
                before = wedge_matrix(n, p - 1, w)  # Lambda^(p-1) -> Lambda^p
                ok = ok and (after.right_kernel()
                             == before.column_space())
            check(ok, '8.26 corrected (omega != 0): xi ^ omega = 0 iff xi = '
                      'omega ^ eta, all p (n = %d, omega = %s)' % (n, w))
    w0 = [0, 0]
    xi = vector(QQ, [1, 0])                         # e^1 in Lambda^1, n = 2
    refuted(wedge_matrix(2, 1, w0) * xi == 0
            and xi in wedge_matrix(2, 0, w0).column_space(),
            '8.26 printed, omega = 0: e^1 ^ 0 = 0, but e^1 != 0 ^ eta')

    for n in range(1, 5):
        idx = list(product(range(n), repeat=3))
        pos = {t: m for m, t in enumerate(idx)}
        rows = []
        for (i, j, k) in idx:
            r = [0] * len(idx)
            r[pos[(i, j, k)]] += 1
            r[pos[(j, i, k)]] -= 1          # T_ijk = T_jik
            rows.append(r)
            r = [0] * len(idx)
            r[pos[(i, j, k)]] += 1
            r[pos[(i, k, j)]] += 1          # T_ijk = -T_ikj
            rows.append(r)
        check(matrix(QQ, rows).right_kernel().dimension() == 0,
              '8.27: T_ijk = T_jik = -T_ikj forces T = 0 (n = %d)' % n)
    for n in range(2, 6):
        names = (['a%d%d' % (i, j) for i in range(n) for j in range(i, n)]
                 + ['b%d%d' % (i, j)
                    for i in range(n) for j in range(i + 1, n)])
        R = PolynomialRing(QQ, names)
        it = iter(R.gens())
        a = matrix(R, n, n)
        for i in range(n):
            for j in range(i, n):
                a[i, j] = a[j, i] = next(it)
        b = matrix(R, n, n)
        for i in range(n):
            for j in range(i + 1, n):
                b[i, j] = next(it)
                b[j, i] = -b[i, j]
        check(sum(a[i, j] * b[i, j] for i in range(n) for j in range(n)) == 0,
              '8.28: a_ij b^ij = 0 (n = %d)' % n)


def main():
    laws()
    symmetric_skew()
    identities()
    exterior()
    print('ok section-08: %d checks' % COUNT[0])


if __name__ == '__main__':
    main()
