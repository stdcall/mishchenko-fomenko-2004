r"""Exact checks of § 25 "Manifolds (additional problems)" and its answers
(Sage).

Run: sage -python checks/sage/section-25.py (plain asserts; do not use -O).
The last line of the output is "ok section-25: N checks".

Book: A. S. Mishchenko, Yu. P. Solov'ev, A. T. Fomenko, Sbornik zadach po
differentsial'noi geometrii i topologii, 2nd ed., Fizmatlit, 2004: § 25,
pp. 176-183 (problems 25.1-25.70), answers pp. 366-369.  Pages are the
printed pages.  Expected values are the book's, written below as literals
read off the printed pages; our Typst source is not parsed.  Where the book
is wrong, the printed reading stays as a refuted check beside the corrected
one.

Of the printed answers (25.17, 25.19, 25.24, 25.25, 25.50, 25.58) only
25.58 has a computable result; the others are pictures or topological
arguments.  The remaining computable claims of the problems are checked;
values the book asks for without printing them are computed here and
marked so.

What is checked:

  * 25.58 (answer p. 369): (x, y) -> (x^2, y^3) maps the regular line
    x = y, t -> (t, t), onto t -> (t^2, t^3), whose velocity vanishes at
    t = 0; the image satisfies y^2 = x^3 (the corrected reading); the
    printed y^3 = x^2 is refuted.
  * 25.1-25.3 (dimensions computed here): at rational points of the groups
    the defining maps det, X^T X, X^* X have differentials of full rank, so
    dim SL(n, R) = n^2 - 1, dim SL(n, C) = 2n^2 - 2 (real), dim SO(n) =
    n(n - 1)/2, dim U(n) = n^2, dim SU(n) = n^2 - 1, n = 2, 3, 4.  Points
    of SO(n), U(n) are Cayley transforms (E - A)(E + A)^(-1) of rational
    skew-symmetric (skew-Hermitian) A.
  * 25.31 (computed): all four pairs intersect transversally (the sums of
    tangent spaces are the whole space).
  * 25.32 (computed): the surfaces meet transversally for all a != 1 (for
    a < 1 they do not meet); at a = 1 the normals at (1, 0, 0) are
    parallel.  The 2 x 2 minors of the two gradients vanish only where
    z = 0 or x = y = 0, and on the intersection z^2 = (a - 1)/2,
    x^2 + y^2 = (a + 1)/2.
  * 25.33, 25.34 (computed): dim V_(n,k) = nk - k(k + 1)/2 (rank of
    X -> X^T X at a point, n <= 5), V_(n,1) and V_(n,n) have the
    dimensions of S^(n-1) and O(n); dim G_(n,k) = k(n - k) =
    dim V_(n,k) - dim O(k), G_(n,1) has the dimension of RP^(n-1).
  * 25.37-25.40: the dimension counts of the fibres: SO(n) -> S^(n-1)
    and U(n) -> S^(2n-1) with fibres SO(n - 1), U(n - 1); V_(n,k) ->
    V_(n,s) with fibre V_(n-s,k-s); O(n) -> G_(n,k) with fibre O(n - k) x
    O(k).  For SO(n), n = 3, 4, the first-column map has rank n - 1 on the
    tangent space at a Cayley point.
  * 25.44: the antipodal map of S^n is the restriction of -E_(n+1), of
    determinant (-1)^(n+1): it preserves the orientation exactly for odd n.
  * 25.66-25.68: for a generic holomorphic polynomial map f: C^2 -> C^2 of
    degree 2 the Cauchy-Riemann equations hold; the real Jacobi matrix
    consists of the blocks (Re J, -Im J; Im J, Re J) of the complex Jacobi
    matrix J (computed here: the relation asked for in 25.67), and its
    determinant is |det J|^2, so it vanishes exactly with det J.

What these checks do NOT establish.  The numbers of connected components
in 25.1-25.3; the topological statements (25.4-25.30, 25.35, 25.36,
25.41-25.43, 25.45-25.57, 25.59-25.65, 25.69, 25.70) and the answers given
as pictures or arguments; dimensions only at the listed points and n.
Nothing here compares our text with the printed book.
"""
from itertools import product

from sage.all import (
    QQ, PolynomialRing, QuadraticField, identity_matrix, matrix, var,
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


def image_curve():
    R = PolynomialRing(QQ, 't')
    t = R.gen()
    X, Y = t ** 2, t ** 3                  # image of (t, t)
    check((1, 1) != (0, 0), '25.58 the line t -> (t, t) is regular')
    vel = (X.derivative(), Y.derivative())
    check(vel[0](0) == 0 and vel[1](0) == 0,
          '25.58 the image curve has zero velocity at t = 0')
    check(Y ** 2 - X ** 3 == 0, '25.58 the image is y^2 = x^3')
    refuted(Y ** 3 - X ** 2 == 0, '25.58 printed: the image is y^3 = x^2')


# ---------------------------------------------------------------------------
# 25.1-25.3, 25.33-25.40: dimensions.

def skew(n, entries, K=QQ):
    A = matrix(K, n, n)
    it = iter(entries)
    for i in range(n):
        for j in range(i + 1, n):
            A[i, j] = next(it)
            A[j, i] = -A[i, j]
    return A


def cayley(A):
    E = identity_matrix(A.base_ring(), A.nrows())
    return (E - A) * (E + A).inverse()


def basis_matrices(n, K=QQ):
    out = []
    for i, j in product(range(n), repeat=2):
        E = matrix(K, n, n)
        E[i, j] = 1
        out.append(E)
    return out


def matrix_groups():
    Kc = QuadraticField(-1, 'i')
    I = Kc.gen()

    def re_im(z):
        z = Kc(z)
        return [QQ(z[0]), QQ(z[1])]

    for n in (2, 3, 4):
        # SL(n, R): d det at A is X -> det A tr(A^-1 X).
        # A point of SL(n, R): a product of unitriangular matrices.
        U = matrix(QQ, n, n, lambda i, j: int(i == j) + (i < j) * (i + 2 * j))
        L = matrix(QQ, n, n, lambda i, j: int(i == j) + (i > j) * (j - i - 1))
        A = U * L
        check(A.det() == 1, '25.1 the point is in SL(%d, R)' % n)
        rows = [[A.det() * (A.inverse() * X).trace()] for X in
                basis_matrices(n)]
        check(n * n - matrix(QQ, rows).rank() == n * n - 1,
              '25.1 dim SL(%d, R) = n^2 - 1' % n)
        # SL(n, C): the same functional is complex-linear and nonzero:
        # real rank 2.
        Uc = U.change_ring(Kc) + I * (U - identity_matrix(QQ, n))
        Ac = Uc * L.change_ring(Kc)
        check(Ac.det() == 1, '25.1 the point is in SL(%d, C)' % n)
        rows = []
        for X in basis_matrices(n, Kc):
            for c in (1, I):
                rows.append(re_im(Ac.det() * (Ac.inverse() * (c * X))
                                  .trace()))
        check(2 * n * n - matrix(QQ, rows).rank() == 2 * n * n - 2,
              '25.1 dim_R SL(%d, C) = 2n^2 - 2' % n)
        # SO(n): X -> g^T X + X^T g at a Cayley point g.
        k = n * (n - 1) // 2
        g = cayley(skew(n, [QQ(j + 1) / (j + 2) for j in range(k)]))
        check(g.transpose() * g == identity_matrix(QQ, n) and g.det() == 1,
              '25.2 Cayley point in SO(%d)' % n)
        rows = []
        for X in basis_matrices(n):
            M = g.transpose() * X + X.transpose() * g
            rows.append([M[i, j] for i in range(n) for j in range(i, n)])
        check(n * n - matrix(QQ, rows).rank() == n * (n - 1) / 2,
              '25.2 dim SO(%d) = n(n-1)/2' % n)
        # U(n), SU(n).
        H = skew(n, [QQ(j + 1) / (j + 3) + I * QQ(j) / 5 for j in range(k)],
                 Kc)
        for i in range(n):
            for j in range(i + 1, n):
                H[j, i] = -H[i, j].conjugate()
        for d in range(n):
            H[d, d] = I * QQ(d + 1) / 7
        u = cayley(H)

        def star(M):
            return M.apply_map(lambda z: z.conjugate()).transpose()
        check(u * star(u) == identity_matrix(Kc, n),
              '25.3 Cayley point in U(%d)' % n)
        rows = []
        rows_su = []
        for X in basis_matrices(n, Kc):
            for c in (1, I):
                Y = c * X
                M = star(u) * Y + star(Y) * u     # Hermitian
                r = []
                for i in range(n):
                    for j in range(i, n):
                        r += re_im(M[i, j]) if i < j else [re_im(M[i, j])[0]]
                rows.append(r)
                dd = (u.det() * (u.inverse() * Y).trace())
                rows_su.append(r + re_im(dd))
        rk = matrix(QQ, rows).rank()
        check(2 * n * n - rk == n * n, '25.3 dim U(%d) = n^2' % n)
        # SU(n) inside U(n): add the differential of det (its imaginary
        # part is the new condition on U(n)).
        rk_su = matrix(QQ, rows_su).rank()
        check(2 * n * n - rk_su == n * n - 1, '25.3 dim SU(%d) = n^2 - 1' % n)


def stiefel_grassmann():
    for n in range(1, 6):
        for k in range(1, n + 1):
            # A point of V_(n,k): the first k columns of a Cayley point.
            m = n * (n - 1) // 2
            g = cayley(skew(n, [QQ(j + 2) / (j + 5) for j in range(m)])) \
                if n > 1 else identity_matrix(QQ, 1)
            Y = g.matrix_from_columns(list(range(k)))
            rows = []
            for i, j in product(range(n), range(k)):
                X = matrix(QQ, n, k)
                X[i, j] = 1
                M = Y.transpose() * X + X.transpose() * Y
                rows.append([M[a, b] for a in range(k) for b in range(a, k)])
            dim = n * k - matrix(QQ, rows).rank()
            ok = dim == n * k - k * (k + 1) / 2
            check(ok, '25.33 dim V_(%d,%d) = nk - k(k+1)/2' % (n, k))
    nn, kk, ss = var('nn kk ss')

    def dimV(a, b):
        return a * b - b * (b + 1) / 2
    check((dimV(nn, 1) - (nn - 1)).expand() == 0
          and (dimV(nn, nn) - nn * (nn - 1) / 2).expand() == 0,
          '25.33 dim V_(n,1) = dim S^(n-1), dim V_(n,n) = dim O(n)')
    dimG = dimV(nn, kk) - kk * (kk - 1) / 2
    check((dimG - kk * (nn - kk)).expand() == 0,
          '25.34 dim G_(n,k) = dim V_(n,k) - dim O(k) = k(n - k)')
    check((dimG.subs(kk=1) - (nn - 1)).expand() == 0,
          '25.34 dim G_(n,1) = dim RP^(n-1)')
    check((nn * (nn - 1) / 2 - (nn - 1) - (nn - 1) * (nn - 2) / 2).expand()
          == 0, '25.37 dim SO(n) = dim S^(n-1) + dim SO(n-1)')
    check((nn ** 2 - (2 * nn - 1) - (nn - 1) ** 2).expand() == 0,
          '25.38 dim U(n) = dim S^(2n-1) + dim U(n-1)')
    check((dimV(nn, kk) - dimV(nn, ss) - dimV(nn - ss, kk - ss)).expand()
          == 0, '25.39 dim V_(n,k) = dim V_(n,s) + dim V_(n-s,k-s)')
    check((nn * (nn - 1) / 2 - kk * (nn - kk) - (nn - kk) * (nn - kk - 1) / 2
           - kk * (kk - 1) / 2).expand() == 0,
          '25.40 dim O(n) = dim G_(n,k) + dim O(n-k) + dim O(k)')
    # 25.37: rank of the first-column map on T_g SO(n) = g so(n).
    for n in (3, 4):
        m = n * (n - 1) // 2
        g = cayley(skew(n, [QQ(j + 1) / (j + 4) for j in range(m)]))
        tang = []
        for i in range(n):
            for j in range(i + 1, n):
                S = matrix(QQ, n, n)
                S[i, j], S[j, i] = 1, -1
                tang.append((g * S).column(0))
        check(matrix(QQ, tang).rank() == n - 1,
              '25.37 the first-column map SO(%d) -> S^(n-1) is regular at '
              'the point' % n)


def transversality():
    def spans_all(vectors, dim):
        return matrix(QQ, vectors).rank() == dim
    e = identity_matrix(QQ, 3).rows()
    check(spans_all([e[0], e[1], e[2]], 3), '25.31 а) xy-plane and z-axis')
    check(spans_all([e[0], e[1], (3, 2, 0), (0, 4, -1)], 3),
          '25.31 б) xy-plane and the plane <(3,2,0), (0,4,-1)>')
    for n in (1, 2, 3):
        E = identity_matrix(QQ, n)
        Z = matrix(QQ, n, n)
        V0 = matrix.block([[E, Z]]).rows()
        diag = matrix.block([[E, E]]).rows()
        check(spans_all(V0 + diag, 2 * n),
              '25.31 в) V x 0 and the diagonal, dim V = %d' % n)
        sym_ = [(M + M.transpose()).list() for M in basis_matrices(n)]
        skw = [(M - M.transpose()).list() for M in basis_matrices(n)]
        check(spans_all(sym_ + skw, n * n),
              '25.31 г) symmetric and skew-symmetric matrices, n = %d' % n)
    R = PolynomialRing(QQ, 'x,y,z,a')
    x, y, z, a = R.gens()
    g1 = (x, y, -z)                 # grad/2 of x^2 + y^2 - z^2
    g2 = (x, y, z)                  # grad/2 of x^2 + y^2 + z^2
    minors = matrix(R, [g1, g2]).minors(2)
    check(sorted(minors) == sorted([R(0), 2 * x * z, 2 * y * z]),
          '25.32 minors of the gradients: 0, 2xz, 2yz')
    # On the intersection z^2 = (a - 1)/2, x^2 + y^2 = (a + 1)/2.
    I = R.ideal([x ** 2 + y ** 2 - z ** 2 - 1, x ** 2 + y ** 2 + z ** 2 - a])
    check(2 * z ** 2 - (a - 1) in I and 2 * (x ** 2 + y ** 2) - (a + 1) in I,
          '25.32 the intersection: z^2 = (a-1)/2, x^2 + y^2 = (a+1)/2')
    check(matrix(QQ, [[1, 0, 0], [1, 0, 0]]).rank() == 1,
          '25.32 a = 1: parallel normals at (1, 0, 0), not transversal')


def antipodal():
    check(all((-identity_matrix(QQ, n + 1)).det() == (-1) ** (n + 1)
              for n in range(1, 12)),
          '25.44 det(-E_(n+1)) = (-1)^(n+1): RP^n orientable iff n odd')


def holomorphic():
    monos = [(0, 0), (1, 0), (0, 1), (2, 0), (1, 1), (0, 2)]
    coef = ['%s%d_%d' % (p, j, m) for p in 'ab' for j in range(2)
            for m in range(len(monos))]
    P = PolynomialRing(QQ, coef + ['x1', 'y1', 'x2', 'y2', 'ii', 'z1', 'z2'])
    G = dict(zip(coef, P.gens()))
    x1, y1, x2, y2, ii, z1, z2 = P.gens()[-7:]

    def split(h):
        h = h.reduce([ii ** 2 + 1])
        return h.coefficient({ii: 0}), h.coefficient({ii: 1})

    def sub(h):
        return h.subs({z1: x1 + ii * y1, z2: x2 + ii * y2})
    fs = [sum((G['a%d_%d' % (j, m)] + ii * G['b%d_%d' % (j, m)])
              * z1 ** e[0] * z2 ** e[1] for m, e in enumerate(monos))
          for j in range(2)]
    xs, ys, zs = (x1, x2), (y1, y2), (z1, z2)
    parts = [split(sub(f)) for f in fs]
    ok = all(u.derivative(xs[k]) == v.derivative(ys[k])
             and v.derivative(xs[k]) == -u.derivative(ys[k])
             for u, v in parts for k in range(2))
    check(ok, '25.66 Cauchy-Riemann equations')
    # Real Jacobi matrix: rows (u1, v1, u2, v2), columns (x1, y1, x2, y2).
    comps = [parts[0][0], parts[0][1], parts[1][0], parts[1][1]]
    cols = (x1, y1, x2, y2)
    JR = matrix(P, 4, 4, lambda r, c: comps[r].derivative(cols[c]))
    JC = [[split(sub(fs[j].derivative(zs[k]))) for k in range(2)]
          for j in range(2)]
    blocks = matrix(P, 4, 4)
    for j, k in product(range(2), repeat=2):
        re, im = JC[j][k]
        blocks[2 * j, 2 * k], blocks[2 * j, 2 * k + 1] = re, -im
        blocks[2 * j + 1, 2 * k], blocks[2 * j + 1, 2 * k + 1] = im, re
    check(JR == blocks, '25.67 real Jacobi matrix = blocks (Re J, -Im J; '
          'Im J, Re J) of the complex one')
    detC = split(sub(fs[0].derivative(z1) * fs[1].derivative(z2)
                     - fs[0].derivative(z2) * fs[1].derivative(z1)))
    check(JR.det() == detC[0] ** 2 + detC[1] ** 2,
          '25.67, 25.68 det J_R = |det J_C|^2')


def main():
    image_curve()
    matrix_groups()
    stiefel_grassmann()
    transversality()
    antipodal()
    holomorphic()
    print('ok section-25: %d checks' % COUNT[0])


if __name__ == '__main__':
    main()
