r"""Exact checks of Section 30 "Transformation groups" (Sage, GAP via
libgap with the package HAP).

Run: sage -python checks/sage/section-30.py (plain asserts; do not use -O).
The last line of the output is "ok section-30: N checks".

Book: A. S. Mishchenko, Yu. P. Solov'ev, A. T. Fomenko, Sbornik zadach po
differentsial'noi geometrii i topologii, 2nd ed., Fizmatlit, Moscow, 2004,
Section 30 (problems 30.1-30.39, pp. 198-204; answers pp. 372-373).  Pages
are the printed pages.  The expected values are the book's: matrices,
points and formulas written below as literals read off the printed page;
our Typst source is not parsed.  Where the book is wrong, the printed
reading is kept as a refuted check (function `refuted`: the printed reading
must fail) next to the corrected one.

Method.  Rotations are exact matrices: the rotation about a unit axis u by
an angle with cosine c and sine s is c E + s [u]x + (1 - c) u u^T (right
hand rule); a symbolic angle is the pair (c, s) in the ring
QQ[c, s]/(c^2 + s^2 - 1).  Quaternions are 4 x 4 real matrices of left and
right multiplication (basis 1, i, j, k).  Group homology of cyclic groups
is computed by HAP (GroupHomology).  No floating point is used.

What is checked:

  * 30.8, 30.9 a)-в) (p. 199, no printed answer): for A = alpha + j beta the
    matrix of x -> A x on H = C^2 (right complex structure, basis 1, j)
    is (alpha, -conj beta; beta, conj alpha), in SU(2) for |A| = 1, and
    A -> L_A is multiplicative (a): x -> A x B is orthogonal of
    determinant |A|^4 |B|^4 (b), and A x B = x for all x only for
    (A, B) = (1, 1), (-1, -1) (c: S^3 x S^3 / Z_2).
  * 30.10 (pp. 199-200): the printed A_z, A_y, A_x are orthogonal, of
    determinant 1, fix e_z, e_y, e_x and are one-parameter groups ("Ясно,
    что это матрицы поворотов"); A_z and A_x turn by -phi, A_y by +phi
    (the logged question; no claim depends on the sign).  For all six
    choices A_i(phi) A_j(theta) A_i(psi), i != j, the left-invariant
    Jacobian of (phi, theta, psi) is +-sin theta, for the six navigation
    choices A_i A_j A_k it is +-cos theta (30.10 б), 30.11 б)).
  * 30.12 (p. 201): (1 + A)(1 - A)^-1 is in SO(3) for a generic skew
    matrix A and for the four printed matrices; its axis is the kernel of
    A and the cosine of its angle is (1 - |w|^2)/(1 + |w|^2), i.e.
    tan(phi/2) = |w| (a) w = (-3, -2, 1), b) (1, -3, -1), c) (2, -2, 2),
    d) (2, 1, 3)).
  * 30.15 a), b) (pp. 201-202, no printed answer): unitary n x n
    matrices (n = 2, 3, 4) have sum |u_ij|^2 = n (the sphere of radius
    sqrt n); Re tr(X Y^*) is invariant under left and right unitary
    multiplication and on su(2), su(3) equals -1/(2n) times the Killing
    form.
  * 30.19 (p. 202, no printed answer): the Cayley matrix
    C = (1, -i; 1, i) conjugates SL(2, R) into SU(1, 1); M and -M give the
    same map; Ad(SL(2, R)) preserves the Killing form of sl(2, R), of
    signature (2, 1) = dx^2 + dy^2 - dt^2, and Ad(-M) = Ad(M).
  * 30.21 (answer p. 372): the frame (x, v, x x v) of a point and a unit
    velocity has determinant |x|^2 |v|^2 - (x, v)^2 = 1 (the state space
    is SO(3)); SO(3) = S^3 / +-1 (quaternion conjugation, kernel +-1) and
    pi_1(RP^3) = Z_2.  A rotation by phi has trace 1 + 2 cos phi; the
    half-turns (trace -1) are not rotations by an angle with
    -pi < phi < pi (with t = tan(phi/2), which runs over R exactly for
    -pi < phi < pi, tr = -1 becomes 4 = 0): the printed range is
    refuted, -pi <= phi <= pi (each half-turn diag(1, -1, -1) needs
    phi = +-pi).
  * 30.22 (answer p. 372): rolling the ball (radius 1) so that the lower
    contact point moves by d turns it about e_z x d by |d| (no slip at
    the contact point).  Along the printed rectangle (0, 0), (pi/2, 0),
    (pi/2, phi), (0, phi), (0, 0) the first three sides give the rotation
    by phi about -e_z and the whole contour gives R(e_x, phi) R(-e_z, phi),
    which fixes e_x only for sin phi = 0: the printed "повернется на угол
    phi вокруг оси, проходящей через его центр параллельно оси Ox" is
    refuted (phi = pi/2, pi/3 and symbolically); the analogous contour
    along Oy gives R(-e_y, psi) R(e_z, psi).  The derivatives at 0 of the
    two families and their bracket span so(3), so the closed contours give
    all of SO(3), the answer's conclusion.
  * 30.30 (p. 203), 30.37 (p. 204) (no printed answer): for generic 3 x 3
    curves x(s) = E + s xi + s^2 X2, y(s) = E + s eta + s^2 Y2 the product
    x y x^-1 y^-1 is E + s^2 (xi eta - eta xi) + O(s^3), so
    d/dt x(sqrt t) y(sqrt t) x^-1(sqrt t) y^-1(sqrt t) at 0 is the matrix
    commutator.
  * 30.39 (p. 204, answer pp. 372-373): with the usual meaning of
    "эффективно" (only e acts trivially) the printed problem is false:
    Z_k (k = 2, ..., 6) acts on R^2 linearly (conjugate to rotations),
    faithfully, fixing 0 (refuted); for a free action (the answer's
    definition "если gx = x для некоторого x, то g = e") the answer's
    argument works:
    H_n(Z_k; Z) = Z_k for odd n and 0 for even n > 0 (k = 2, ..., 6,
    n <= 12, HAP), nonzero in infinitely many degrees, while R^n/Z_k is
    an n-manifold.

Not checked: 30.1-30.7, 30.9 г) (only n = 3: 30.21), 30.10 а), в), г), 30.11
а), в), 30.13, 30.14, 30.15 в), 30.16-30.18, 30.20, 30.23-30.29, 30.31-30.36,
30.38 (proofs, classifications and computations without a printed answer).
The answers 30.21, 30.22, 30.39 are the only answers of the section.

What these checks do NOT establish.  The family checks are exact for the
listed sizes (n <= 4, k <= 6, homology degrees <= 12); the infinite
nonvanishing of H_*(Z_k) is the standard periodic resolution, here
confirmed in these degrees.  The rolling model (rotation about e_z x d by
|d|) is the kinematics of rolling without slipping on the lower plane;
that the closed contours give all of SO(3) uses that a path-connected
subgroup is a Lie subgroup whose Lie algebra contains the tangent vectors
of its curves.  Nothing here compares our text with the printed book.
"""
from itertools import permutations

from sage.all import (
    AA, QQ, CyclotomicField, QuadraticField, PolynomialRing, identity_matrix,
    libgap, matrix, simplicial_complexes, vector,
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


def cross_matrix(R, u):
    return matrix(R, [[0, -u[2], u[1]], [u[2], 0, -u[0]],
                      [-u[1], u[0], 0]])


def rotation(R, u, c, s):
    """Rotation about the unit vector u, angle with cosine c and sine s."""
    u = vector(R, u)
    return (c * identity_matrix(R, 3) + s * cross_matrix(R, u)
            + (1 - c) * u.column() * u.row())


def quaternion_matrices(R, a):
    """Matrices of x -> a x and x -> x a on H = R^4 (basis 1, i, j, k)."""
    a0, a1, a2, a3 = a
    L = matrix(R, [[a0, -a1, -a2, -a3], [a1, a0, -a3, a2],
                   [a2, a3, a0, -a1], [a3, -a2, a1, a0]])
    Rm = matrix(R, [[a0, -a1, -a2, -a3], [a1, a0, a3, -a2],
                    [a2, -a3, a0, a1], [a3, a2, -a1, a0]])
    return L, Rm


# ---------------------------------------------------------------------
# 30.8, 30.9: quaternions, SU(2) and SO(4).

def problem_30_8_9():
    K = QuadraticField(-1, 'I')
    I = K.gen()
    R = PolynomialRing(K, 'a0,a1,a2,a3,b0,b1,b2,b3')
    a = R.gens()[:4]
    b = R.gens()[4:]

    def su2(q):
        # q = alpha + j beta, alpha = q0 + q1 i, beta = q2 - q3 i.
        al, be = q[0] + q[1] * I, q[2] - q[3] * I
        alc, bec = q[0] - q[1] * I, q[2] + q[3] * I
        return matrix(R, [[al, -bec], [be, alc]])

    def qmul(p, q):
        return (p[0] * q[0] - p[1] * q[1] - p[2] * q[2] - p[3] * q[3],
                p[0] * q[1] + p[1] * q[0] + p[2] * q[3] - p[3] * q[2],
                p[0] * q[2] - p[1] * q[3] + p[2] * q[0] + p[3] * q[1],
                p[0] * q[3] + p[1] * q[2] - p[2] * q[1] + p[3] * q[0])

    na = sum(c ** 2 for c in a)
    M = su2(a)
    Mh = matrix(R, [[M[1, 1], -M[0, 1]], [-M[1, 0], M[0, 0]]])
    check(M.det() == na and M * Mh == na * identity_matrix(R, 2)
          and Mh == matrix(R, [[a[0] - a[1] * I, a[2] + a[3] * I],
                               [-a[2] + a[3] * I, a[0] + a[1] * I]]),
          '30.9 a): L_A = (alpha, -conj beta; beta, conj alpha) in SU(2)')
    check(su2(qmul(a, b)) == su2(a) * su2(b),
          '30.9 a): A -> L_A is a homomorphism H^* -> GL(2, C)')
    # The quaternion product agrees with the matrices of left mult.
    Rq = PolynomialRing(QQ, 'a0,a1,a2,a3,b0,b1,b2,b3')
    qa, qb = Rq.gens()[:4], Rq.gens()[4:]
    La, _ = quaternion_matrices(Rq, qa)
    _, Rb = quaternion_matrices(Rq, qb)
    Lab, _ = quaternion_matrices(Rq, qmul(qa, qb))
    Lb, _ = quaternion_matrices(Rq, qb)
    check(La * Lb == Lab, '30.9: L_A L_B = L_(AB)')
    nqa = sum(c ** 2 for c in qa)
    nqb = sum(c ** 2 for c in qb)
    T = La * Rb
    check(T.transpose() * T == nqa * nqb * identity_matrix(Rq, 4)
          and T.det() == nqa ** 2 * nqb ** 2,
          '30.9 b): x -> A x B is orthogonal of determinant 1 (|A|=|B|=1)')
    S = PolynomialRing(QQ, 'p0,p1,p2,p3,q0,q1,q2,q3')
    p, q = S.gens()[:4], S.gens()[4:]
    Lp, _ = quaternion_matrices(S, p)
    _, Rq_ = quaternion_matrices(S, q)
    eqs = list((Lp * Rq_ - identity_matrix(S, 4)).list())
    eqs += [sum(c ** 2 for c in p) - 1, sum(c ** 2 for c in q) - 1]
    J = S.ideal(eqs).radical()
    check(J == S.ideal([p[1], p[2], p[3], q[1], q[2], q[3], p[0] - q[0],
                        q[0] ** 2 - 1]),
          '30.9 c): A x B = x for all x iff (A, B) = +-(1, 1)')


# ---------------------------------------------------------------------
# 30.10, 30.11: the printed matrices and Euler angles.

def angle_ring(names):
    gens = []
    for n in names:
        gens += ['c' + n, 's' + n]
    P = PolynomialRing(QQ, gens)
    rels = [P.gen(2 * i) ** 2 + P.gen(2 * i + 1) ** 2 - 1
            for i in range(len(names))]
    Q = P.quotient(rels)
    return P, Q


def printed_A(axis, c, s, R):
    """The matrices A_z, A_y, A_x of 30.10 as printed (p. 199)."""
    if axis == 'z':
        return matrix(R, [[c, s, 0], [-s, c, 0], [0, 0, 1]])
    if axis == 'y':
        return matrix(R, [[c, 0, s], [0, 1, 0], [-s, 0, c]])
    return matrix(R, [[1, 0, 0], [0, c, s], [0, -s, c]])


def d_printed_A(axis, c, s, R):
    """Derivative in the angle (c' = -s, s' = c)."""
    if axis == 'z':
        return matrix(R, [[-s, c, 0], [-c, -s, 0], [0, 0, 0]])
    if axis == 'y':
        return matrix(R, [[-s, 0, c], [0, 0, 0], [-c, 0, -s]])
    return matrix(R, [[0, 0, 0], [0, -s, c], [0, -c, -s]])


def problem_30_10_11():
    P, Q = angle_ring(['f'])
    c, s = Q.gens()
    E = identity_matrix(Q, 3)
    P2, Q2 = angle_ring(['f', 'g'])
    c1, s1, c2, s2 = Q2.gens()
    axes = {'x': 0, 'y': 1, 'z': 2}
    for ax in 'zyx':
        A = printed_A(ax, c, s, Q)
        e = vector(Q, [1 if i == axes[ax] else 0 for i in range(3)])
        A1 = printed_A(ax, c1, s1, Q2)
        A2 = printed_A(ax, c2, s2, Q2)
        A12 = printed_A(ax, c1 * c2 - s1 * s2, s1 * c2 + c1 * s2, Q2)
        check(A.transpose() * A == E and A.det() == 1 and A * e == e
              and A1 * A2 == A12,
              '30.10: A_%s is a one-parameter group of rotations about '
              'the axis %s' % (ax, ax))
    u = {'x': (1, 0, 0), 'y': (0, 1, 0), 'z': (0, 0, 1)}
    check(printed_A('z', c, s, Q) == rotation(Q, u['z'], c, -s)
          and printed_A('x', c, s, Q) == rotation(Q, u['x'], c, -s)
          and printed_A('y', c, s, Q) == rotation(Q, u['y'], c, s),
          '30.10: A_z, A_x turn by -phi, A_y by +phi (sign convention)')
    # Jacobians of Euler and navigation angles.
    P3, Q3 = angle_ring(['f', 't', 'p'])
    cf, sf, ct, st, cp, sp = Q3.gens()

    def jacobian_det(i, j, k):
        A = [printed_A(i, cf, sf, Q3), printed_A(j, ct, st, Q3),
             printed_A(k, cp, sp, Q3)]
        dA = [d_printed_A(i, cf, sf, Q3), d_printed_A(j, ct, st, Q3),
              d_printed_A(k, cp, sp, Q3)]
        G = A[0] * A[1] * A[2]
        rows = []
        for m in range(3):
            parts = list(A)
            parts[m] = dA[m]
            W = G.transpose() * (parts[0] * parts[1] * parts[2])
            rows.append([W[2, 1], W[0, 2], W[1, 0]])
        return matrix(Q3, rows).det()

    for i, j in permutations('xyz', 2):
        d = jacobian_det(i, j, i)
        check(d == st or d == -st,
              '30.10 б): Euler angles A_%s A_%s A_%s: Jacobian +-sin theta'
              % (i, j, i))
    for i, j, k in permutations('xyz', 3):
        d = jacobian_det(i, j, k)
        check(d == ct or d == -ct,
              '30.11 б): navigation angles A_%s A_%s A_%s: Jacobian '
              '+-cos theta' % (i, j, k))


# ---------------------------------------------------------------------
# 30.12: the Cayley transform.

def problem_30_12():
    R = PolynomialRing(QQ, 'a,b,c')
    a, b, c = R.gens()
    A = matrix(R, [[0, a, b], [-a, 0, c], [-b, -c, 0]])
    E = identity_matrix(R, 3)
    D = (E - A).det()
    w2 = a ** 2 + b ** 2 + c ** 2
    check(D == 1 + w2, '30.12: det(1 - A) = 1 + |w|^2 > 0')
    Ominus = (E - A).adjugate()          # D (1 - A)^-1
    N = (E + A) * Ominus                 # D O
    check(N.transpose() * N == D ** 2 * E and N.det() == D ** 3
          and (E + A) * (E - A) == (E - A) * (E + A),
          '30.12: (1 + A)(1 - A)^-1 is in SO(3) for skew A')
    w = vector(R, [c, -b, a])
    check(A * w == 0 and N * w == D * w,
          '30.12: the axis is w = (a23, -a13, a12), the kernel of A')
    check(N.trace() == D + 2 * (1 - w2),
          '30.12: tr O = 1 + 2 (1 - |w|^2)/(1 + |w|^2)')
    printed = {
        'а': matrix(QQ, [[0, 1, 2], [-1, 0, -3], [-2, 3, 0]]),
        'б': matrix(QQ, [[0, -1, 3], [1, 0, 1], [-3, -1, 0]]),
        'в': matrix(QQ, [[0, 2, 2], [-2, 0, 2], [-2, -2, 0]]),
        'г': matrix(QQ, [[0, 3, -1], [-3, 0, 2], [1, -2, 0]]),
    }
    axes = {'а': (-3, -2, 1), 'б': (1, -3, -1), 'в': (2, -2, 2),
            'г': (2, 1, 3)}
    E3 = identity_matrix(QQ, 3)
    for key, M in printed.items():
        O = (E3 + M) * (E3 - M).inverse()
        v = vector(QQ, axes[key])
        n2 = v.dot_product(v)
        check(M.transpose() == -M and O.transpose() * O == E3
              and O.det() == 1 and M * v == 0 and O * v == v
              and O.trace() == 1 + 2 * (1 - n2) / (1 + n2),
              '30.12 %s): O in SO(3), axis %s, cos phi = %s'
              % (key, axes[key], (1 - n2) / (1 + n2)))


# ---------------------------------------------------------------------
# 30.15, 30.19: unitary groups, SL(2, R).

def problem_30_15_19():
    K = QuadraticField(-1, 'I')
    I = K.gen()

    def star(M):
        return M.conjugate_transpose()

    for n in (2, 3, 4):
        H0 = matrix(K, n, n, lambda r, s: (r + 1) + (2 * s + 1) * I + r * s)
        H = (H0 - star(H0)) / 2              # skew-Hermitian
        E = identity_matrix(K, n)
        U = (E + H) * (E - H).inverse()
        check(U * star(U) == E and (U * star(U)).trace() == n
              and sum(x * x.conjugate() for x in U.list()) == n,
              '30.15 a): U(%d) lies on the sphere of radius sqrt %d'
              % (n, n))
        V = U * U
        X = H
        Y = matrix(K, n, n, lambda r, s: I if r == s else 0)
        lhs = (U * X * V * star(U * Y * V)).trace()
        check(lhs == (X * star(Y)).trace(),
              '30.15 b): tr(X Y^*) is bi-invariant (n = %d)' % n)
    # Killing form of su(n) is -2n Re tr(X Y^*) (n = 2, 3).
    for n in (2, 3):
        basis = []
        for r in range(n):
            for s in range(r + 1, n):
                M1 = matrix(K, n, n, 0)
                M1[r, s], M1[s, r] = 1, -1
                M2 = matrix(K, n, n, 0)
                M2[r, s], M2[s, r] = I, I
                basis += [M1, M2]
        for r in range(n - 1):
            M3 = matrix(K, n, n, 0)
            M3[r, r], M3[r + 1, r + 1] = I, -I
            basis.append(M3)
        dim = len(basis)
        coords = matrix(QQ, [[c for x in B.list() for c in (x[0], x[1])]
                             for B in basis])

        def coord(M):
            v = vector(QQ, [c for x in M.list() for c in (x[0], x[1])])
            return coords.solve_left(v)

        ad = [matrix(QQ, [coord(X * B - B * X) for B in basis]).transpose()
              for X in basis]
        ok = True
        for p in range(dim):
            for q in range(dim):
                kill = (ad[p] * ad[q]).trace()
                re_tr = (basis[p] * star(basis[q])).trace()[0]
                ok = ok and kill == -2 * n * re_tr
        check(ok, '30.15 b): Killing form of su(%d) = -%d Re tr(X Y^*)'
              % (n, 2 * n))
    # 30.19: Cayley conjugation SL(2, R) -> SU(1, 1).
    R = PolynomialRing(K, 'a,b,c,d')
    a, b, c, d = R.gens()
    C = matrix(R, [[1, -I], [1, I]])
    M = matrix(R, [[a, b], [c, d]])
    N = C * M * C.adjugate() / C.det()
    conj = R.hom([a, b, c, d], R, base_map=K.hom([-I]))
    check(N[1, 0] == conj(N[0, 1]) and N[1, 1] == conj(N[0, 0])
          and N.det() == a * d - b * c,
          '30.19: C M C^-1 = (alpha, beta; conj beta, conj alpha), det 1')
    check(C * (-M) * C.adjugate() / C.det() == -N,
          '30.19: M and -M give the same fractional-linear map')
    # Ad on sl(2, R) preserves the Killing form, signature (2, 1).
    S = PolynomialRing(QQ, 'a,b,c,d')
    a, b, c, d = S.gens()
    Q = S.quotient([a * d - b * c - 1])
    a, b, c, d = Q.gens()
    Hm = matrix(Q, [[1, 0], [0, -1]])
    Em = matrix(Q, [[0, 1], [0, 0]])
    Fm = matrix(Q, [[0, 0], [1, 0]])
    basis = [Hm, Em + Fm, Em - Fm]
    M = matrix(Q, [[a, b], [c, d]])
    Minv = matrix(Q, [[d, -b], [-c, a]])

    def coords(X):
        return [X[0, 0], (X[0, 1] + X[1, 0]) / 2, (X[0, 1] - X[1, 0]) / 2]

    Ad = matrix(Q, [coords(M * B * Minv) for B in basis]).transpose()
    Bk = matrix(QQ, 3, 3, lambda p, q: 4 * (basis[p] * basis[q]).trace()
                .lift().constant_coefficient())
    check(Bk == matrix(QQ, [[8, 0, 0], [0, 8, 0], [0, 0, -8]]),
          '30.19: Killing form of sl(2, R) = diag(8, 8, -8): '
          'dx^2 + dy^2 - dt^2')
    BkQ = Bk.change_ring(Q)
    check(Ad.transpose() * BkQ * Ad == BkQ,
          '30.19: Ad(M) preserves the form (SL(2, R)/Z_2 -> SO(2, 1))')
    Ad_minus = matrix(Q, [coords((-M) * B * (-Minv)) for B in basis])
    check(Ad_minus.transpose() == Ad, '30.19: Ad(-M) = Ad(M)')


# ---------------------------------------------------------------------
# 30.21, 30.22: phase space of a point on S^2; the rolling ball.

def problem_30_21_22():
    R = PolynomialRing(QQ, 'x1,x2,x3,v1,v2,v3')
    x = vector(R, R.gens()[:3])
    v = vector(R, R.gens()[3:])
    y = x.cross_product(v)
    F = matrix(R, [x, v, y]).transpose()
    check(F.det() == x.dot_product(x) * v.dot_product(v)
          - x.dot_product(v) ** 2,
          '30.21: det(x, v, x x v) = |x|^2 |v|^2 - (x, v)^2 = 1: SO(3)')
    S = PolynomialRing(QQ, 'q0,q1,q2,q3')
    q = S.gens()
    Lq, _ = quaternion_matrices(S, q)
    _, Rqb = quaternion_matrices(S, (q[0], -q[1], -q[2], -q[3]))
    C = Lq * Rqb
    nq = sum(c ** 2 for c in q)
    C3 = C.submatrix(1, 1, 3, 3)
    check(C3.transpose() * C3 == nq ** 2 * identity_matrix(S, 3)
          and C3.det() == nq ** 3,
          '30.21: q -> (x -> q x q^-1) maps S^3 to SO(3)')
    eqs = list((C3 - identity_matrix(S, 3)).list()) + [nq - 1]
    check(S.ideal(eqs).radical() == S.ideal([q[1], q[2], q[3],
                                             q[0] ** 2 - 1]),
          '30.21: its kernel is +-1: SO(3) = S^3/+-1 = RP^3')
    G = simplicial_complexes.RealProjectiveSpace(3).fundamental_group()
    check(sorted(int(d) for d in G.abelian_invariants()) == [2],
          '30.21: pi_1(RP^3) = Z_2')
    # Angle range: a rotation by phi has trace 1 + 2 cos phi.
    P, Q = angle_ring(['f'])
    c, s = Q.gens()
    check(rotation(Q, (0, 0, 1), c, s).trace() == 1 + 2 * c,
          '30.21: tr R(u, phi) = 1 + 2 cos phi')
    half_turn = matrix(QQ, [[1, 0, 0], [0, -1, 0], [0, 0, -1]])
    check(half_turn.trace() == -1 and half_turn.det() == 1
          and half_turn.transpose() * half_turn == identity_matrix(QQ, 3),
          '30.21: the half-turn about e_x is in SO(3), trace -1')
    Rt = PolynomialRing(QQ, 't')
    t = Rt.gen()
    # cos phi = (1 - t^2)/(1 + t^2), t = tan(phi/2) in R <=> |phi| < pi.
    eq = Rt((1 + 2 * (1 - t ** 2) / (1 + t ** 2) + 1) * (1 + t ** 2))
    check(eq == 4, '30.21: tr = -1 with t = tan(phi/2) reads 4 = 0')
    refuted(len(eq.roots(AA)) > 0,
            '30.21: half-turns are rotations with -pi < phi < pi')
    check(rotation(QQ, (1, 0, 0), -1, 0) == half_turn,
          '30.21: phi = +-pi (cos phi = -1) gives the half-turns')
    # 30.22: rolling; the contact point moves by d, the ball turns about
    # e_z x d by |d| (radius 1).
    ez = vector(QQ, [0, 0, 1])
    vel = vector(QQ, [1, 0, 0])
    omega = ez.cross_product(vel)
    check(vel + omega.cross_product(-ez) == 0,
          '30.22: omega = e_z x v: the contact point does not slip')
    ex, ey = (1, 0, 0), (0, 1, 0)
    mex, mey, mez = (-1, 0, 0), (0, -1, 0), (0, 0, -1)
    quarter = (0, 1)                     # cos, sin of pi/2
    L1 = rotation(Q, ey, *quarter)       # (0,0) -> (pi/2, 0)
    L2 = rotation(Q, mex, c, s)          # (pi/2,0) -> (pi/2, phi)
    L3 = rotation(Q, mey, *quarter)      # (pi/2,phi) -> (0, phi)
    L4 = rotation(Q, ex, c, s)           # (0,phi) -> (0, 0)
    check(L3 * L2 * L1 == rotation(Q, mez, c, s),
          '30.22: the first three sides give R(-e_z, phi)')
    total = L4 * L3 * L2 * L1
    check(total == rotation(Q, ex, c, s) * rotation(Q, mez, c, s),
          '30.22: the contour gives R(e_x, phi) R(-e_z, phi)')
    fixed = total * vector(Q, ex) - vector(Q, ex)
    I = P.ideal([f.lift() for f in fixed] + [P.gen(0) ** 2 + P.gen(1) ** 2
                                             - 1])
    check(P.gen(1) in I.radical(),
          '30.22: R(e_x, phi) R(-e_z, phi) fixes e_x only if sin phi = 0')
    for (cv, sv, name) in ((0, 1, 'pi/2'),):
        Tm = (rotation(QQ, ex, cv, sv) * rotation(QQ, mez, cv, sv))
        refuted(Tm * vector(QQ, ex) == vector(QQ, ex),
                '30.22: rotation about an axis parallel to Ox (phi = %s)'
                % name)
    K3 = QuadraticField(3, 'r3')
    r3 = K3.gen()
    Tm = rotation(K3, ex, K3(1) / 2, r3 / 2) * rotation(K3, mez, K3(1) / 2,
                                                        r3 / 2)
    refuted(Tm * vector(K3, ex) == vector(K3, ex),
            '30.22: rotation about an axis parallel to Ox (phi = pi/3)')
    # The analogous contour (0,0), (0,pi/2), (psi,pi/2), (psi,0), (0,0).
    M1 = rotation(Q, mex, *quarter)
    M2 = rotation(Q, ey, c, s)
    M3 = rotation(Q, ex, *quarter)
    M4 = rotation(Q, mey, c, s)
    check(M4 * M3 * M2 * M1 == rotation(Q, mey, c, s)
          * rotation(Q, (0, 0, 1), c, s),
          '30.22: the contour along Oy gives R(-e_y, psi) R(e_z, psi)')
    u1 = vector(QQ, [1, 0, -1])          # d/dphi of R(e_x)R(-e_z) at 0
    u2 = vector(QQ, [0, -1, 1])          # d/dpsi of R(-e_y)R(e_z) at 0
    check(matrix(QQ, [u1, u2, u1.cross_product(u2)]).rank() == 3,
          '30.22: the two families generate so(3): all of SO(3)')


# ---------------------------------------------------------------------
# 30.30, 30.37: the bracket through x(sqrt t) y(sqrt t) x^-1 y^-1.

def problem_30_30():
    names = ['%s%d%d' % (p, i, j) for p in 'abuv' for i in range(3)
             for j in range(3)]
    R = PolynomialRing(QQ, names + ['s'], order='degrevlex')
    g = R.gens()
    s = g[-1]
    xi = matrix(R, 3, 3, g[0:9])
    eta = matrix(R, 3, 3, g[9:18])
    X2 = matrix(R, 3, 3, g[18:27])
    Y2 = matrix(R, 3, 3, g[27:36])
    E = identity_matrix(R, 3)
    x = E + s * xi + s ** 2 * X2
    y = E + s * eta + s ** 2 * Y2
    xinv = E - s * xi + s ** 2 * (xi * xi - X2)   # mod s^3
    yinv = E - s * eta + s ** 2 * (eta * eta - Y2)

    def trunc(M):
        return M.apply_map(lambda f: sum(
            cf * mon for cf, mon in zip(f.coefficients(), f.monomials())
            if mon.degree(s) < 3))

    check(trunc(x * xinv) == E and trunc(y * yinv) == E,
          '30.30: x^-1 = E - s xi + s^2 (xi^2 - X2) mod s^3')
    q = trunc(trunc(trunc(x * y) * xinv) * yinv)
    check(q == E + s ** 2 * (xi * eta - eta * xi),
          '30.30, 30.37: x y x^-1 y^-1 = E + s^2 [xi, eta] + O(s^3)')


# ---------------------------------------------------------------------
# 30.39: finite groups acting on R^n.

def problem_30_39():
    # Z_k acts on R^2 linearly by the companion matrix of
    # z^2 - 2 cos(2 pi/k) z + 1 (conjugate over R to the rotation by
    # 2 pi/k; its entries are real numbers of QQ(zeta_k)).
    effective_found = []
    for k in range(2, 7):
        Kk = CyclotomicField(k)
        zeta = Kk.gen()
        E = identity_matrix(Kk, 2)
        Rm = matrix(Kk, [[0, -1], [1, zeta + zeta ** -1]]) if k > 2 else -E
        powers = [Rm ** j for j in range(1, k + 1)]
        ok = (powers[-1] == E and all(P != E for P in powers[:-1])
              and Rm * vector(Kk, [0, 0]) == 0
              and (zeta + zeta ** -1).conjugate() == zeta + zeta ** -1)
        check(ok, '30.39: Z_%d acts on R^2 faithfully, fixing 0' % k)
        effective_found.append(ok)
    refuted(not any(effective_found),
            '30.39 as printed: no finite group acts effectively on R^n')
    assert libgap.LoadPackage('hap'), 'hap'
    for k in range(2, 7):
        Ck = libgap.CyclicGroup(k)
        ok = True
        for n in range(1, 13):
            H = [int(d) for d in libgap.GroupHomology(Ck, n)]
            ok = ok and (H == [k] if n % 2 == 1 else H == [])
        check(ok, '30.39: H_n(Z_%d; Z) = Z_%d (n odd), 0 (n even), n <= 12'
              % (k, k))


def main():
    problem_30_8_9()
    problem_30_10_11()
    problem_30_12()
    problem_30_15_19()
    problem_30_21_22()
    problem_30_30()
    problem_30_39()
    print('ok section-30: %d checks' % COUNT[0])


if __name__ == '__main__':
    main()
