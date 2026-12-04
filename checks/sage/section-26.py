r"""Exact checks of § 26 "Tensor analysis" (Sage).  § 26 has no printed
answers; its computable claims are checked.

Run: sage -python checks/sage/section-26.py (plain asserts; do not use -O).
The last line of the output is "ok section-26: N checks".

Book: A. S. Mishchenko, Yu. P. Solov'ev, A. T. Fomenko, Sbornik zadach po
differentsial'noi geometrii i topologii, 2nd ed., Fizmatlit, 2004: § 26,
pp. 183-186 (problems 26.1-26.32).  Pages are the printed pages.  Expected
values are the book's, written below as literals read off the printed
pages; our Typst source is not parsed.  Where the book is wrong, the printed
reading stays as a refuted check beside the corrected one.

Conventions.  Alternation and symmetrization carry the factor 1/k!.  The
pullback and the Lie derivative are those of the passage on pp. 184-185:
(phi^* T) has, in the coordinates x o phi, the components T o phi; in the
standard coordinates of U this is (d phi)^(-1) T(phi) for vectors and
(d phi)^T xi(phi) for covectors (26.19, 26.20, checked below from the
coordinate change).  L_X T = d/dt (phi_t^* T) at t = 0; only the 1-jet
phi_t(P) = P + t X(P) + O(t^2) of the flow enters, so it is computed
modulo t^2.  Fields have independent indeterminate coefficients (generic
quadratic polynomials) on R^3; phi(u) = (u1, u2 + u1^2, u3 + u1 u2) is a
polynomial diffeomorphism with polynomial inverse.

What is checked:

  * 26.1: dim Lambda^k(V1 + V2) = sum dim Lambda^i V1 dim Lambda^j V2 and
    the same for S^k, dim V1, dim V2 <= 5, all k.
  * 26.2: the three alternations agree for a generic (1, 1) tensor T,
    p = 2, 3, n = 3.
  * 26.3: the printed implication is refuted for a tensor v that is not
    skew-symmetric (v = e1 ^ e2 ^ e3 + e4 (x) e4 (x) e5, components 0,
    +-1: the first expression is 0, the second has the component
    1/4); for skew-symmetric v (the corrected
    statement) v^[i1i2i3 v^j1]j2j3 = (5/4)(v^[i1i2i3 v^j1j2]j3 -
    v^[i1i2i3 v^j1j3]j2) identically, n = 6; a component involves at most
    six index values, so this holds for every n.
  * 26.4: yes: for T symmetric in i, j the cubic form vanishes identically
    only if T_ijk + T_jki + T_kij = 0 (n = 2, 3, 4; linear algebra).
  * 26.5: the u with symmetric part s_(a delta^g_b) are exactly those with
    u(v, v) parallel to v for all v (n = 2, 3).
  * 26.6: dim Lambda^2(Lambda^2 V) - dim Lambda^4 V = n(n - 1)(n - 2)(n +
    3)/12 > 0 for n > 2.
  * 26.7: tr Lambda^q A is (-1)^q times the coefficient of x^(n - q) in
    det(xE - A) (generic A, n = 3, 4), so all traces 0 means char. poly x^n.
  * 26.8: Lambda^(n-1) A has rank n, 1, 0 for rank A = n, n - 1, <= n - 2
    (n = 3, 4, 5).
  * 26.9: A = P D P^(-1) gives A (x) A = (P (x) P)(D (x) D)(P (x) P)^(-1),
    and the same for k = 3 (generic P, D, n = 2).
  * 26.10, 26.11: ranks 1 and 2 for independent a, b (n = 3); a_i b_j has
    vanishing 2 x 2 minors, and a tensor with vanishing 2 x 2 minors and a
    nonzero entry is a_i b_j (constructed from a row and a column).
  * 26.12, 26.13: the symmetrization and alternation formulas, generic T,
    n = 3.
  * 26.14 (no printed answer): one multiplication and contractions give 1
    tensor of valence 5, 6 of valence 3 and 6 of valence 1, pairwise
    distinct for random a, b (computed here).
  * 26.15-26.17: the only solution of the linear conditions is 0 (26.15 а),
    б), 26.16, n = 2, 3, 4); for 26.17 the tensors with T(u, ..., u) = 0
    are exactly those with T_((i1...im)) = 0 (m = 2, 3, n = 2, 3).
  * 26.19-26.22: the pullback in the coordinates x o phi agrees with the
    formulas of 26.19, 26.20; contraction is preserved; [phi^* X,
    phi^* Y] = phi^* [X, Y] for generic X, Y.
  * 26.24-26.32: from the flow definition, for generic fields and forms
    on R^3: L_X f = X f; the formulas of 26.27 а), б); L_X Y = [X, Y]; the
    Leibniz rule and commutation with contraction; the component formula
    for type (1, 1) and (0, 2) (26.29); d L_X = L_X d, L_X = i_X d +
    d i_X and [L_X, i_Y] = i_[X,Y], [L_X, L_Y] = L_[X,Y] on 1- and
    2-forms.

What these checks do NOT establish.  26.1 as an isomorphism (only
dimensions); the general statements beyond the listed n, p, k, m; 26.7 and
26.8 beyond the listed sizes (the identities used are classical); 26.10
assumes a, b independent (implicit in the book); the Lie-derivative
statements only for polynomial fields of degree <= 2 on R^3 and forms of
degree <= 2.  Nothing here compares our text with the printed book.
"""
from itertools import (
    combinations, combinations_with_replacement, permutations, product,
)

from sage.all import (
    QQ, Permutation, PolynomialRing, binomial, factorial,
    matrix, random_matrix, set_random_seed, var, vector,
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


def sgn(p):
    return Permutation([i + 1 for i in p]).sign()


def alt(f, idx):
    k = len(idx)
    return sum(sgn(p) * f(*[idx[p[i]] for i in range(k)])
               for p in permutations(range(k))) / factorial(k)


def sym(f, idx):
    k = len(idx)
    return sum(f(*[idx[p[i]] for i in range(k)])
               for p in permutations(range(k))) / factorial(k)


def kernel_dim(rows, ncols):
    if not rows:
        return ncols
    return ncols - matrix(QQ, rows).rank()


# ---------------------------------------------------------------------------
# 26.1-26.17: algebra.

def dimensions():
    ok_l, ok_s = True, True
    for n1, n2 in product(range(6), repeat=2):
        for k in range(n1 + n2 + 1):
            ok_l = ok_l and binomial(n1 + n2, k) == sum(
                binomial(n1, i) * binomial(n2, k - i) for i in range(k + 1))
        for k in range(8):
            ok_s = ok_s and binomial(n1 + n2 + k - 1, k) == sum(
                binomial(n1 + i - 1, i) * binomial(n2 + k - i - 1, k - i)
                for i in range(k + 1))
    check(ok_l, '26.1 dimensions of Lambda^k(V1 + V2)')
    check(ok_s, '26.1 dimensions of S^k(V1 + V2)')


def alternation_products():
    n = 3
    R = PolynomialRing(QQ, ['t%d%d' % (i, j) for i in range(n)
                            for j in range(n)])
    T = matrix(R, n, n, R.gens())       # T[i, j] = T^i_j
    for p in (2, 3):
        ok = True
        for I, J in product(product(range(n), repeat=p), repeat=2):
            def prod_(upper, lower):
                out = R(1)
                for a, b in zip(upper, lower):
                    out *= T[a, b]
                return out
            up = alt(lambda *u: prod_(u, J), I)
            both = alt(lambda *u: alt(lambda *l: prod_(u, l), J), I)
            low = alt(lambda *l: prod_(I, l), J)
            ok = ok and up == both == low
        check(ok, '26.2 alternation of products, p = %d' % p)


def index_shift():
    # Printed reading, v not skew: v = e1 ^ e2 ^ e3 + e4 e4 e5 (indices
    # 0..4 here).
    n = 5

    def v(a, b, c):
        t = (a, b, c)
        val = QQ(0)
        if sorted(t) == [0, 1, 2]:
            s = sorted(range(3), key=lambda k: t[k])
            val += sgn(s)
        if t == (3, 3, 4):
            val += 1
        return val

    def A(a, b, c, d, e, f):
        return alt(lambda a, b, c, d, e: v(a, b, c) * v(d, e, f),
                   (a, b, c, d, e))

    def B(a, b, c, d, e, f):
        return alt(lambda a, b, c, d: v(a, b, c) * v(d, e, f), (a, b, c, d))
    A_zero = all(A(*t) == 0 for t in product(range(n), repeat=6)
                 if len(set(t[:5])) == 5)
    check(A_zero, '26.3 v^[i1i2i3 v^j1j2]j3 = 0 for v = e1^e2^e3 + e4e4e5')
    check(B(0, 1, 2, 3, 3, 4) == QQ(1) / 4,
          '26.3 v^[i1i2i3 v^j1]j2j3 has the component 1/4')
    refuted(A_zero and B(0, 1, 2, 3, 3, 4) == 0,
            '26.3 printed: the implication for an arbitrary tensor v')

    # Skew v, n = 6: the identity.
    n = 6
    trip = list(combinations(range(n), 3))
    R = PolynomialRing(QQ, ['v%d%d%d' % t for t in trip])
    V = dict(zip(trip, R.gens()))

    def w(a, b, c):
        t = (a, b, c)
        if len(set(t)) < 3:
            return R(0)
        s = sorted(range(3), key=lambda k: t[k])
        return sgn(s) * V[tuple(sorted(t))]
    A5 = {}
    for S in combinations(range(n), 5):
        for f in range(n):
            A5[S, f] = alt(lambda a, b, c, d, e: w(a, b, c) * w(d, e, f), S)

    def Askew(a, b, c, d, e, f):
        t = (a, b, c, d, e)
        if len(set(t)) < 5:
            return R(0)
        s = sorted(range(5), key=lambda k: t[k])
        return sgn(s) * A5[tuple(sorted(t)), f]
    ok = True
    for S in combinations(range(n), 4):
        for e, f in product(range(n), repeat=2):
            b = alt(lambda a, b_, c, d: w(a, b_, c) * w(d, e, f), S)
            ok = ok and b == QQ(5) / 4 * (Askew(*S, e, f) - Askew(*S, f, e))
    check(ok, '26.3 for skew v: B = (5/4)(A^..j2]j3 - A^..j3]j2), n = 6')


def cubic_forms():
    for n in (2, 3, 4):
        idx = list(product(range(n), repeat=3))
        pos = {t: k for k, t in enumerate(idx)}
        rows = []
        for i, j, k in idx:                       # T_ijk = T_jik
            r = [0] * len(idx)
            r[pos[i, j, k]] += 1
            r[pos[j, i, k]] -= 1
            rows.append(r)
        # cubic form: coefficient of each monomial u^a u^b u^c.
        for m in combinations_with_replacement(range(n), 3):
            r = [0] * len(idx)
            for t in set(permutations(m)):
                r[pos[t]] += 1
            rows.append(r)
        K = matrix(QQ, rows).right_kernel()
        ok = all(b[pos[i, j, k]] + b[pos[j, k, i]] + b[pos[k, i, j]] == 0
                 for b in K.basis() for i, j, k in idx)
        check(ok, '26.4 yes: T_ijk + T_jki + T_kij = 0, n = %d' % n)
        # 26.16: T^h_ij symmetric with T(u, u) = 0 is zero.
        rows = []
        idx2 = list(product(range(n), repeat=3))   # (h, i, j)
        for h, i, j in idx2:
            r = [0] * len(idx2)
            r[pos[h, i, j]] += 1
            r[pos[h, j, i]] -= 1
            rows.append(r)
        for h in range(n):
            for m in combinations_with_replacement(range(n), 2):
                r = [0] * len(idx2)
                for t in set(permutations(m)):
                    r[pos[(h,) + t]] += 1
                rows.append(r)
        check(kernel_dim(rows, len(idx2)) == 0, '26.16 T^h_ij = 0, n = %d' % n)
        # 26.15 а), б) (h is a spectator: 3-index tensors).
        for label, s in (('а', 1), ('б', -1)):
            rows = []
            for i, j, k in idx:
                r = [0] * len(idx)
                r[pos[i, j, k]] += 1
                r[pos[i, k, j]] += 1
                rows.append(r)
                r = [0] * len(idx)
                r[pos[i, j, k]] += 1
                r[pos[j, k, i]] += 1
                r[pos[k, i, j]] += 1
                rows.append(r)
                r = [0] * len(idx)
                r[pos[i, j, k]] += 1
                r[pos[j, i, k]] -= s
                rows.append(r)
            check(kernel_dim(rows, len(idx)) == 0,
                  '26.15 %s) T = 0, n = %d' % (label, n))


def symmetric_part():
    for m, n in product((2, 3), (2, 3)):
        idx = list(product(range(n), repeat=m))
        pos = {t: k for k, t in enumerate(idx)}
        form_rows = []
        for mono in combinations_with_replacement(range(n), m):
            r = [0] * len(idx)
            for t in set(permutations(mono)):
                r[pos[t]] += 1
            form_rows.append(r)
        sym_rows = []
        for t in idx:
            r = [0] * len(idx)
            for p in permutations(range(m)):
                key = tuple(t[p[i]] for i in range(m))
                r[pos[key]] += QQ(1) / factorial(m)
            sym_rows.append(r)
        K1 = matrix(QQ, form_rows).right_kernel()
        K2 = matrix(QQ, sym_rows).right_kernel()
        check(K1 == K2, '26.17 T(u,...,u) = 0 iff T_((i1...im)) = 0, '
              'm = %d, n = %d' % (m, n))


def symmetrized_delta():
    for n in (2, 3):
        idx = [(g, a, b) for g in range(n) for a in range(n)
               for b in range(a, n)]          # symmetric part u^g_(ab)
        C = PolynomialRing(QQ, ['u%d_%d%d' % t for t in idx])
        U = dict(zip(idx, C.gens()))
        R = PolynomialRing(C, ['x%d' % i for i in range(n)])
        x = R.gens()
        Q = [sum(U[g, min(a, b), max(a, b)] * x[a] * x[b] for a in range(n)
                 for b in range(n)) for g in range(n)]
        # The hypothesis says u(v, v) is parallel to v for every v:
        # Q^g x^d - Q^d x^g = 0 identically.
        rows = []
        for g, d in product(range(n), repeat=2):
            e = Q[g] * x[d] - Q[d] * x[g]
            for c in e.coefficients():
                rows.append([c.monomial_coefficient(U[t]) for t in idx])
        K = matrix(QQ, rows).right_kernel()
        check(K.dimension() == n,
              '26.5 the solutions form an n-dimensional space, n = %d' % n)
        sols = []
        for s_ in range(n):
            sols.append(vector(QQ, [QQ(int(a == s_) * int(b == g)
                                       + int(b == s_) * int(a == g)) / 2
                                    for g, a, b in idx]))
        check(all(v in K for v in sols) and matrix(sols).rank() == n,
              '26.5 the solutions are u_(ab)^g = s_(a delta_b)^g, n = %d' % n)


def compound(A, q):
    """The matrix of Lambda^q A in the basis e_I, I increasing."""
    n = A.nrows()
    S = list(combinations(range(n), q))
    return matrix(A.base_ring(), len(S), len(S),
                  lambda a, b: A.matrix_from_rows_and_columns(
                      list(S[a]), list(S[b])).det())


def exterior_powers():
    nn = var('nn')
    N = nn * (nn - 1) / 2
    diff_ = (N * (N - 1) / 2 - nn * (nn - 1) * (nn - 2) * (nn - 3) / 24
             - nn * (nn - 1) * (nn - 2) * (nn + 3) / 12)
    check(diff_.expand() == 0, '26.6 dim Lambda^2(Lambda^2 V) - dim '
          'Lambda^4 V = n(n-1)(n-2)(n+3)/12')
    check(all(binomial(binomial(n, 2), 2) != binomial(n, 4)
              for n in range(3, 30))
          and binomial(binomial(2, 2), 2) == binomial(2, 4),
          '26.6 the dimensions differ exactly for n > 2 (n < 30)')
    for n in (3, 4):
        R = PolynomialRing(QQ, ['a%d%d' % (i, j) for i in range(n)
                                for j in range(n)])
        A = matrix(R, n, n, R.gens())
        cp = A.charpoly()
        check(all(compound(A, q).trace()
                  == (-1) ** q * cp[n - q] for q in range(1, n + 1)),
              '26.7 tr Lambda^q A = (-1)^q [x^(n-q)] det(xE - A), n = %d' % n)
    set_random_seed(26)
    for n in (3, 4, 5):
        ranks = []
        for r in (n, n - 1, n - 2):
            A = random_matrix(QQ, n, n, algorithm='echelonizable', rank=r)
            ranks.append(compound(A, n - 1).rank())
        check(ranks == [n, 1, 0], '26.8 rank Lambda^(n-1) A = n, 1, 0, '
              'n = %d' % n)
    R = PolynomialRing(QQ, 'p0,p1,p2,p3,d0,d1')
    p0, p1, p2, p3, d0, d1 = R.gens()
    F = R.fraction_field()
    P = matrix(F, [[p0, p1], [p2, p3]])
    D = matrix(F, [[d0, 0], [0, d1]])
    A = P * D * P.inverse()
    check(A.tensor_product(A) == P.tensor_product(P) * D.tensor_product(D)
          * P.tensor_product(P).inverse(), '26.9 A (x) A = (P (x) P)(D (x) '
          'D)(P (x) P)^-1')
    A3 = A.tensor_product(A).tensor_product(A)
    P3 = P.tensor_product(P).tensor_product(P)
    D3 = D.tensor_product(D).tensor_product(D)
    check(A3 == P3 * D3 * P3.inverse() and D3.is_diagonal(),
          '26.9 the same for A^(x)3')


def ranks():
    R = PolynomialRing(QQ, 'a0,a1,a2,b0,b1,b2')
    F = R.fraction_field()
    a, b = vector(F, F.gens()[:3]), vector(F, F.gens()[3:])
    M1 = matrix(F, 3, 3, lambda i, j: a[i] * b[j])
    M2 = matrix(F, 3, 3, lambda i, j: a[i] * b[j] + a[j] * b[i])
    check(M1.rank() == 1 and M2.rank() == 2, '26.10 ranks 1 and 2')
    M3 = matrix(F, 3, 3, lambda i, j: 2 * a[i] * a[j])
    check(M3.rank() == 1, '26.10 for b = a the second tensor has rank 1 '
          '(independence of a, b is needed)')
    check(all(m == 0 for m in M1.minors(2)), '26.11 2 x 2 minors of a_i b_j')
    M = matrix(QQ, [[2, 4, -6], [1, 2, -3], [-3, -6, 9]])
    check(all(m == 0 for m in M.minors(2)), '26.11 sample with zero minors')
    i0, j0 = 0, 0
    col = M.column(j0)
    row = M.row(i0) / M[i0, j0]
    check(M == col.column() * row.row(), '26.11 it is a_i b_j')


def cyclic_formulas():
    n = 3
    idx = list(product(range(n), repeat=3))
    R = PolynomialRing(QQ, ['t%d%d%d' % t for t in idx])
    T0 = dict(zip(idx, R.gens()))
    Ts = {(i, j, k): T0[i, j, k] + T0[j, i, k] for i, j, k in idx}
    Ta = {(i, j, k): T0[i, j, k] - T0[j, i, k] for i, j, k in idx}
    check(all(sym(lambda a, b, c: Ts[a, b, c], t)
              == (Ts[t] + Ts[t[1], t[2], t[0]] + Ts[t[2], t[0], t[1]]) / 3
              for t in idx), '26.12 T_(ijk) for T symmetric in i, j')
    check(all(alt(lambda a, b, c: Ta[a, b, c], t)
              == (Ta[t] + Ta[t[1], t[2], t[0]] + Ta[t[2], t[0], t[1]]) / 3
              for t in idx), '26.13 T_[ijk] for T skew in i, j')


def contraction_count():
    n = 3
    set_random_seed(14)
    a = random_matrix(QQ, n, n)
    b = {t: QQ.random_element(num_bound=50) for t in
         product(range(n), repeat=3)}
    # Valence 5: a (x) b.  Valence 3: contract a lower index of a (0 or 1)
    # with an upper index of b (0, 1, 2).  Valence 1: contract both.
    v3 = []
    for la, ub in product(range(2), range(3)):
        T = {}
        for free_a, f1, f2 in product(range(n), repeat=3):
            s = 0
            for c in range(n):
                ia = [0, 0]
                ia[la], ia[1 - la] = c, free_a
                ib = [None] * 3
                ib[ub] = c
                rest = [p for p in range(3) if p != ub]
                ib[rest[0]], ib[rest[1]] = f1, f2
                s += a[ia[0], ia[1]] * b[tuple(ib)]
            T[free_a, f1, f2] = s
        v3.append(T)
    v1 = []
    for u0, u1 in permutations(range(3), 2):
        free = [p for p in range(3) if p not in (u0, u1)][0]
        T = {}
        for f in range(n):
            s = 0
            for c0, c1 in product(range(n), repeat=2):
                ib = [None] * 3
                ib[u0], ib[u1], ib[free] = c0, c1, f
                s += a[c0, c1] * b[tuple(ib)]
            T[f] = s
        v1.append(T)
    distinct = (len(set(tuple(sorted(T.items())) for T in v3)) == 6
                and len(set(tuple(sorted(T.items())) for T in v1)) == 6)
    check(len(v3) == 6 and len(v1) == 6 and distinct,
          '26.14 1 tensor of valence 5, 6 of valence 3, 6 of valence 1')


# ---------------------------------------------------------------------------
# 26.19-26.32: pullbacks and Lie derivatives on R^3.

N = 3
MONOS = [(0, 0, 0), (1, 0, 0), (0, 1, 0), (0, 0, 1), (2, 0, 0), (0, 2, 0),
         (0, 0, 2), (1, 1, 0), (1, 0, 1), (0, 1, 1)]
# Coefficients: X^i, Y^i (vectors), f (function), xi_i (1-form),
# w_ij (i < j, 2-form), o_ij (all i, j: a (0, 2) tensor and (1, 1)).
NAMES = []
for i in range(N):
    for m in range(len(MONOS)):
        NAMES += ['X%d_%d' % (i, m), 'Y%d_%d' % (i, m), 'xi%d_%d' % (i, m)]
for m in range(len(MONOS)):
    NAMES.append('f_%d' % m)
for i, j in product(range(N), repeat=2):
    for m in range(len(MONOS)):
        NAMES.append('o%d%d_%d' % (i, j, m))
        if i < j:
            NAMES.append('w%d%d_%d' % (i, j, m))
RING = PolynomialRing(QQ, NAMES + ['x0', 'x1', 'x2', 't'])
G = dict(zip(NAMES, RING.gens()))
x = RING.gens()[-4:-1]
t = RING.gens()[-1]


def poly(prefix):
    return sum(G['%s_%d' % (prefix, k)] * x[0] ** m[0] * x[1] ** m[1]
               * x[2] ** m[2] for k, m in enumerate(MONOS))


Xf = [poly('X%d' % i) for i in range(N)]
Yf = [poly('Y%d' % i) for i in range(N)]
FF = poly('f')
XI = [poly('xi%d' % i) for i in range(N)]
OM = {(i, j): poly('o%d%d' % (i, j)) for i, j in product(range(N), repeat=2)}
W2 = {}
for i, j in product(range(N), repeat=2):
    if i < j:
        W2[i, j] = poly('w%d%d' % (i, j))
        W2[j, i] = -W2[i, j]
    elif i == j:
        W2[i, j] = RING(0)


def D(h, k):
    return h.derivative(x[k])


def subs_pt(h, pt):
    return h.subs({x[k]: pt[k] for k in range(N)})


def first(h, X):
    """The coefficient of t in h(x + t X): with phi_t(P) = P + t X(P) +
    O(t^2), h(phi_t) = h + t first(h, X) + O(t^2)."""
    e = subs_pt(h, [x[k] + t * X[k] for k in range(N)])
    return e.coefficient({t: 1}) if e != 0 else RING(0)


def flowed(h, X):
    """h(phi_t) modulo t^2 as a pair (value at t = 0, coefficient of t)."""
    return (h, first(h, X))


def mul(u, v):
    """Product of pairs a + t b modulo t^2 (values of a product at phi_t
    are products of values)."""
    return (u[0] * v[0], u[0] * v[1] + u[1] * v[0])


def add(*us):
    return (sum(u[0] for u in us), sum(u[1] for u in us))


def jac(X):
    """d phi_t = E + t DX + O(t^2)."""
    return matrix(RING, N, N, lambda i, j: D(X[i], j))


def lie_vector(X, Y):
    """Y given by pairs Y(phi_t); (phi_t^* Y) = (E + t DX)^(-1) Y(phi_t)
    = Y + t (Y1 - DX Y) + O(t^2)."""
    J1 = jac(X)
    return [Y[i][1] - sum(J1[i, k] * Y[k][0] for k in range(N))
            for i in range(N)]


def lie_covariant(X, T, q):
    """T: dict over q-tuples of pairs T_K(phi_t).  (phi_t^* T)_I =
    sum_K T_K(phi_t) prod_s (d phi_t)[k_s, i_s]; its coefficient of t."""
    J1 = jac(X)
    out = {}
    for idx in product(range(N), repeat=q):
        val = T[idx][1]
        for p_ in range(q):
            for a_ in range(N):
                kdx = idx[:p_] + (a_,) + idx[p_ + 1:]
                val += T[kdx][0] * J1[a_, idx[p_]]
        out[idx] = val
    return out


def lie_mixed(X, T):
    """(1, 1) tensor of pairs T[i, j] = T^i_j(phi_t): the coefficient of t
    in (E + t DX)^(-1) T(phi_t) (E + t DX)."""
    J1 = jac(X)
    T0 = matrix(RING, N, N, lambda i, j: T[i, j][0])
    T1 = matrix(RING, N, N, lambda i, j: T[i, j][1])
    M = T1 - J1 * T0 + T0 * J1
    return {(i, j): M[i, j] for i, j in product(range(N), repeat=2)}


def flow_cov(T, X):
    return {k: flowed(v, X) for k, v in T.items()}


def bracket(X, Y):
    return [sum(X[k] * D(Y[i], k) - Y[k] * D(X[i], k) for k in range(N))
            for i in range(N)]


def as_dict1(xi):
    return {(i,): xi[i] for i in range(N)}


def d_cov(T, q):
    """Exterior derivative of a q-form given by all components."""
    out = {}
    for idx in product(range(N), repeat=q + 1):
        s_ = RING(0)
        for p_ in range(q + 1):
            rest = idx[:p_] + idx[p_ + 1:]
            s_ += (-1) ** p_ * D(T[rest], idx[p_])
        out[idx] = s_
    return out


def i_cov(X, T, q):
    return {idx: sum(X[k] * T[(k,) + idx] for k in range(N))
            for idx in product(range(N), repeat=q - 1)}


def L_formula(Z, T, q):
    """The component formula of 26.27 б), 26.29 for covariant tensors."""
    return {idx: sum(Z[k] * D(T[idx], k) for k in range(N))
            + sum(T[idx[:p_] + (k,) + idx[p_ + 1:]] * D(Z[k], idx[p_])
                  for p_ in range(q) for k in range(N))
            for idx in product(range(N), repeat=q)}


def lie_derivatives():
    X = Xf
    # 26.26 L_X f = X f.
    Lf = lie_covariant(X, {(): flowed(FF, X)}, 0)[()]
    check(Lf == sum(X[k] * D(FF, k) for k in range(N)), '26.26 L_X f = X f')
    # 26.27 а), б).
    for i in range(N):
        dxi = {(j,): (RING(int(i == j)), RING(0)) for j in range(N)}
        L = lie_covariant(X, dxi, 1)
        check(all(L[(k,)] == D(X[i], k) for k in range(N)),
              '26.27 а) L_X dx^%d = dX^%d/dx^k dx^k' % (i + 1, i + 1))
    xi = as_dict1(XI)
    Lxi = lie_covariant(X, flow_cov(xi, X), 1)
    check(all(Lxi[(i,)] == sum(X[k] * D(XI[i], k) + XI[k] * D(X[k], i)
                               for k in range(N)) for i in range(N)),
          '26.27 б) L_X xi')
    # 26.28.
    Yt = [flowed(h, X) for h in Yf]
    LY = lie_vector(X, Yt)
    check(LY == bracket(X, Yf), '26.28 L_X Y = [X, Y]')
    # 26.24 Leibniz for Y (x) xi, 26.25 contraction.
    xit = [flowed(h, X) for h in XI]
    TS = {(i, j): mul(Yt[i], xit[j]) for i, j in product(range(N), repeat=2)}
    LTS = lie_mixed(X, TS)
    check(all(LTS[i, j] == LY[i] * XI[j] + Yf[i] * Lxi[(j,)]
              for i, j in product(range(N), repeat=2)),
          '26.24 L_X(Y (x) xi) = L_X Y (x) xi + Y (x) L_X xi')
    contr = {(): add(*[mul(Yt[k], xit[k]) for k in range(N)])}
    check(lie_covariant(X, contr, 0)[()] == sum(LTS[k, k] for k in range(N)),
          '26.25 L_X commutes with contraction')
    # 26.29: (1, 1) and (0, 2).
    LO = lie_mixed(X, flow_cov(OM, X))
    check(all(LO[i, j] == sum(X[k] * D(OM[i, j], k) - OM[k, j] * D(X[i], k)
                              + OM[i, k] * D(X[k], j) for k in range(N))
              for i, j in product(range(N), repeat=2)),
          '26.29 L_X T^i_j = X^k d_k T^i_j - T^k_j d_k X^i + T^i_k d_j X^k')
    LO2 = lie_covariant(X, flow_cov(OM, X), 2)
    check(LO2 == L_formula(X, OM, 2),
          '26.29 L_X T_ij = X^k d_k T_ij + T_kj d_i X^k + T_ik d_j X^k')
    # Forms: the 1-form XI, the 2-form W2 (all components).
    for T, q in [(xi, 1), (W2, 2)]:
        LT = lie_covariant(X, flow_cov(T, X), q)
        if q == 2:
            check(all(LT[i, j] == -LT[j, i]
                      for i, j in product(range(N), repeat=2)),
                  '26.29 L_X of a 2-form is a 2-form')
        dT = d_cov(T, q)
        check(d_cov(LT, q) == lie_covariant(X, flow_cov(dT, X), q + 1),
              '26.30 d L_X = L_X d on %d-forms' % q)
        idT = i_cov(X, dT, q + 1)
        diT = d_cov(i_cov(X, T, q), q - 1)
        check(all(LT[k] == idT[k] + diT[k] for k in LT),
              '26.31 L_X = i_X d + d i_X on %d-forms' % q)
        # i_Y T at phi_t: sum_k Y^k(phi_t) T_kI(phi_t).
        Tt = flow_cov(T, X)
        iYt = {idx: add(*[mul(Yt[k], Tt[(k,) + idx]) for k in range(N)])
               for idx in product(range(N), repeat=q - 1)}
        LiY = lie_covariant(X, iYt, q - 1)
        iLT = i_cov(Yf, LT, q)
        iXY = i_cov(bracket(X, Yf), T, q)
        check(all(LiY[k] - iLT[k] == iXY[k] for k in LiY),
              '26.32 [L_X, i_Y] = i_[X,Y] on %d-forms' % q)
        # [L_X, L_Y] = L_[X,Y]: L_Y T by the formula checked above (26.27
        # б), 26.29), L_X (L_Y T) from the definition.
        LYt = {idx: add(*([mul(Yt[k], flowed(D(T[idx], k), X))
                           for k in range(N)]
                          + [mul(Tt[idx[:p_] + (k,) + idx[p_ + 1:]],
                                 flowed(D(Yf[k], idx[p_]), X))
                             for p_ in range(q) for k in range(N)]))
               for idx in product(range(N), repeat=q)}
        LXLY = lie_covariant(X, LYt, q)
        LYLX = L_formula(Yf, LT, q)
        LXY = L_formula(bracket(X, Yf), T, q)
        check(all(LXLY[k] - LYLX[k] == LXY[k] for k in LXLY),
              '26.32 [L_X, L_Y] = L_[X,Y] on %d-forms' % q)


def pullbacks():
    u = x
    phi = [u[0], u[1] + u[0] ** 2, u[2] + u[0] * u[1]]
    psi = [u[0], u[1] - u[0] ** 2, u[2] - u[0] * (u[1] - u[0] ** 2)]
    check([subs_pt(h, psi) for h in phi] == list(u)
          and [subs_pt(h, phi) for h in psi] == list(u),
          '26.19 phi is a diffeomorphism with polynomial inverse')
    J = matrix(RING, N, N, lambda i, j: D(phi[i], j))
    check(J.det() == 1, '26.19 det d phi = 1')
    Ji = J.adjugate()
    # Coordinates y = x o phi on U: the field sum T^i(phi) d/dy^i has
    # standard components (d phi)^-1 T(phi): d/dy^i = sum_k (dy/du)^-1_ki
    # d/du^k.  The covector T_i(phi) dy^i has components (d phi)^T T(phi).
    def pb_vec(X):
        Xp = vector(RING, [subs_pt(h, phi) for h in X])
        return list(Ji * Xp)

    def pb_cov(xi):
        xp = vector(RING, [subs_pt(h, phi) for h in xi])
        return list(J.transpose() * xp)
    # 26.19/26.20 from the coordinate change: d/dy^i are the columns of Ji;
    # dy^i = d(phi^i).
    dy = [[D(phi[i], k) for k in range(N)] for i in range(N)]
    check(all(sum(dy[i][k] * Ji[k, j] for k in range(N)) == int(i == j)
              for i, j in product(range(N), repeat=2)),
          '26.19 dy^i(d/dy^j) = delta: d/dy^j = columns of (d phi)^-1')
    Xp = pb_vec(Xf)
    check(all(sum(dy[i][k] * Xp[k] for k in range(N)) == subs_pt(Xf[i], phi)
              for i in range(N)), '26.19 phi^* X has the components X o phi '
          'in the coordinates x o phi')
    xip = pb_cov(XI)
    check(all(xip[k] == sum(subs_pt(XI[i], phi) * dy[i][k] for i in range(N))
              for k in range(N)), '26.20 phi^* xi = (d phi)^* xi(phi)')
    check(sum(Xp[k] * xip[k] for k in range(N))
          == subs_pt(sum(Xf[k] * XI[k] for k in range(N)), phi),
          '26.21 pullback commutes with contraction')
    Yp = pb_vec(Yf)
    check(bracket(Xp, Yp) == pb_vec(bracket(Xf, Yf)),
          '26.22 [phi^* X, phi^* Y] = phi^* [X, Y]')


def main():
    dimensions()
    alternation_products()
    index_shift()
    cubic_forms()
    symmetric_part()
    symmetrized_delta()
    exterior_powers()
    ranks()
    cyclic_formulas()
    contraction_count()
    pullbacks()
    lie_derivatives()
    print('ok section-26: %d checks' % COUNT[0])


if __name__ == '__main__':
    main()
