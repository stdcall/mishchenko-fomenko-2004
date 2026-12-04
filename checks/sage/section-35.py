r"""Exact checks of § 35 "The simplest variational problems" (Sage).

Run: sage -python checks/sage/section-35.py (plain asserts; do not use -O).
The last line of the output is "ok section-35: N checks".

Book: A. S. Mishchenko, Yu. P. Solov'ev, A. T. Fomenko, Sbornik zadach po
differentsial'noi geometrii i topologii, 2nd ed., Fizmatlit, 2004: § 35,
pp. 233-236 (problems 35.1-35.11), answers pp. 387-389.  Pages are the
printed pages.  Expected values are the book's, written below as literals
read off the printed pages; our Typst source is not parsed.  Where the
book is wrong, the printed reading stays as a refuted check beside the
corrected one.

Conventions.  E[gamma] = int_0^1 g(gamma', gamma') dt, L[gamma] =
int_0^1 |gamma'| dt.  Euler-Lagrange expressions are computed with jet
variables (position x, velocity p, acceleration a; d/dt = p d/dx + a d/dp)
for metrics given by generic symbolic functions.  Mean curvature of a
surface r(u, v) in R^3: H = (EN - 2FM + GL)/(2(EG - F^2)) with the unit
normal r_u x r_v/|r_u x r_v|.  In C^n = R^(2n) the coordinates are
z_k = x_k + i y_k, ordered (x_1, y_1, ..., x_n, y_n); J is multiplication
by i; forms are evaluated with (dx ^ dy)(e_x, e_y) = 1, computed in Sage's
exterior algebra over QQ(i) (a k-form on k vectors = sum of coefficients
times minors).

What is checked:

  * 35.1 (answer p. 387): for generic metrics in dimensions 2 and 3 the
    Euler-Lagrange expression of g_ij p^i p^j equals 2(g_kl a^l +
    Gamma_k,ij p^i p^j): the extremals of E are the geodesics.
  * 35.2: for generic 2-dimensional metrics, with Q = g(p, p),
    EL(sqrt Q) = EL(Q)/(2 sqrt Q) - (dQ/dp) Q'/(4 Q^(3/2)) and
    sum p^k EL(Q)_k = dQ/dt: an extremal of E has constant speed and is
    an extremal of L; an extremal of L parametrized proportionally to arc
    length is an extremal of E.
  * 35.3, 35.4 (answers p. 387): for a generic function f of m = 2, 3, 4
    variables the Euler-Lagrange expression of W = sqrt(1 + |grad f|^2)
    is, up to sign, sum_i d_i(f_i/W) = ((1 + |grad f|^2) Delta f -
    f_i f_j f_ij)/W^3 = tr(g^(-1) Hess f)/W (g the induced metric), the
    trace of the second fundamental form; for m = 2 it is 2H.  So
    extremality is H = 0.
  * 35.5 (answer p. 387): E - L^2 = int (|gamma'| - L)^2 dt for |gamma'| =
    2t; the circle (cos 2 pi t, sin 2 pi t) in R^2 has L^2 = E = 4 pi^2
    but is not a geodesic (refutes the printed "equality iff gamma is a
    geodesic"); the segment (t^2, 0) has L^2 = 1 < E = 4/3: equality iff
    the speed is constant, i.e. t is proportional to arc length.
  * 35.6: ((E + G)/2)^2 - (EG - F^2) = ((E - G)/2)^2 + F^2, so
    sqrt(EG - F^2) <= (E + G)/2.
  * 35.7 (answer p. 387): in isothermal coordinates Delta r = 2 E H N for
    the unit sphere (stereographic), the catenoid and Enneper's surface;
    the last two have H = 0 and harmonic r.
  * 35.8 (answer p. 387): r = (u, v, u^2 - v^2) is harmonic (Delta r = 0)
    and H(1, 0) != 0.
  * 35.9 (pp. 235, 387-388): dz ^ dzbar = -2i dx ^ dy, so the printed
    omega = sum dz^k ^ dzbar^k is imaginary and Omega = omega^r/r! takes
    the value (-2i)^r on an orthonormal basis of a complex r-plane
    (refuted for r = 1, 2); with the corrected omega = (i/2) sum dz^k ^
    dzbar^k = sum dx^k ^ dy^k the value is 1.  Omega(w_1, ..., w_2r) =
    Pf(omega(w_i, w_j)) and Pf^2 = det (the printed sqrt(det g_ij) up to
    sign) for generic vectors, r = 1, 2 (n = 2, 3) and r = 3 (n = 3).
    Wirtinger: on 40 rational orthonormal frames of R^4 and R^6 (r = 1, 2)
    |Omega| <= 1, with |Omega| = 1 exactly on the frames spanning complex
    subspaces (built from rational unitary matrices).  The realification
    H^R = (S A; -A S) is Re(z^T H wbar) for H = S + iA (generic, n = 2).
  * 35.10 (answer p. 389): for a generic function F of 3 variables,
    div(grad F/|grad F|) = (|grad F|^2 Delta F - F_i F_j F_ij)/|grad F|^3
    (the mean curvature of the levels), and for F = z - f(x, y) it is
    -sum d_i(f_i/W) (35.3): extremals of J have minimal levels.
  * 35.11: for n = 1 + x^2 + 2y^2 the integral lines of grad n are the
    parabolas y = c x^2, and the parabola y = x^2 is a geodesic neither of
    n (dx^2 + dy^2) nor of n^2 (dx^2 + dy^2) (normal component of the
    covariant acceleration 2 != 0 at (1, 1)): the printed statement is
    refuted.  For n = n(x) the integral lines y = const are geodesics of
    both metrics.  If the rays are the integral lines of grad psi for an
    eikonal psi with |grad psi| = n (here psi = x y, n^2 = x^2 + y^2, the
    ray x^2 - y^2 = 1), the ray is a geodesic of n^2 (dx^2 + dy^2) and not
    of n (dx^2 + dy^2).

What these checks do NOT establish.  Problems 35.1-35.7, 35.9, 35.10 ask
for proofs; the checks above verify their decisive identities for generic
data (the dimensions listed) and examples, not the proofs.  The Wirtinger
inequality is sampled, not proved; 35.9 б), в) (Stokes, Kähler manifolds)
are not checked; 35.11 is only refuted, the corrected statement (Fermat's
principle: light rays are geodesics of n^2 (dx^2 + dy^2)) is a definition
of the rays and is not checked.  Nothing here compares our text with the
printed book.
"""
from itertools import combinations
from random import Random

from sage.all import (
    QQ, SR, ExteriorAlgebra, PolynomialRing, QuadraticField, cos, cosh,
    diff, function, identity_matrix, integrate, matrix, pi, sin, sinh, sqrt,
    var, vector,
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


# ---------------------------------------------------------------------------
# 35.1, 35.2: action and length.

def jets(n):
    X = [var('x%d' % i) for i in range(n)]
    P = [var('p%d' % i) for i in range(n)]
    A = [var('a%d' % i) for i in range(n)]

    def Dt(e):
        return sum(P[k] * diff(e, X[k]) + A[k] * diff(e, P[k])
                   for k in range(n))
    return X, P, A, Dt


def generic_metric(X):
    n = len(X)
    g = [[None] * n for _ in range(n)]
    for i in range(n):
        for j in range(i, n):
            g[i][j] = g[j][i] = function('g%d%d' % (i, j))(*X)
    return g


def action_geodesics():
    for n in (2, 3):
        X, P, A, Dt = jets(n)
        g = generic_metric(X)
        L = sum(g[i][j] * P[i] * P[j] for i in range(n) for j in range(n))
        ok = True
        for k in range(n):
            el = Dt(diff(L, P[k])) - diff(L, X[k])
            gamma = sum((diff(g[k][j], X[i]) + diff(g[k][i], X[j])
                         - diff(g[i][j], X[k])) / 2 * P[i] * P[j]
                        for i in range(n) for j in range(n))
            geo = 2 * (sum(g[k][l] * A[l] for l in range(n)) + gamma)
            ok = ok and zero(el - geo)
        check(ok, '35.1 n = %d: Euler-Lagrange of E = geodesic equations'
              % n)


def length_action():
    X, P, A, Dt = jets(2)
    g = generic_metric(X)
    Q = sum(g[i][j] * P[i] * P[j] for i in range(2) for j in range(2))
    ok = True
    for k in range(2):
        el_q = Dt(diff(Q, P[k])) - diff(Q, X[k])
        el_l = Dt(diff(sqrt(Q), P[k])) - diff(sqrt(Q), X[k])
        rest = el_q / (2 * sqrt(Q)) - diff(Q, P[k]) * Dt(Q) / (
            4 * Q ** (QQ(3) / 2))
        ok = ok and zero(el_l - rest)
    check(ok, '35.2 EL(L) = EL(E)/(2 sqrt Q) - (dQ/dp) Q\'/(4 Q^(3/2))')
    energy = sum(P[k] * (Dt(diff(Q, P[k])) - diff(Q, X[k]))
                 for k in range(2))
    check(zero(energy - Dt(Q)),
          '35.2 sum p^k EL(E)_k = dQ/dt: extremals of E have constant speed')


# ---------------------------------------------------------------------------
# 35.3, 35.4, 35.10: minimal graphs and levels.

def graph_divergence(m):
    X = [var('y%d' % i) for i in range(m)]
    f = function('f')(*X)
    fi = [diff(f, x) for x in X]
    W = sqrt(1 + sum(c ** 2 for c in fi))
    div = sum(diff(fi[i] / W, X[i]) for i in range(m))
    hess = matrix(SR, m, m, lambda i, j: diff(f, X[i], X[j]))
    grad = vector(SR, fi)
    numerator = (W ** 2 * sum(hess[i, i] for i in range(m))
                 - grad * hess * grad)
    g = identity_matrix(SR, m) + grad.column() * grad.row()
    ginv = identity_matrix(SR, m) - grad.column() * grad.row() / W ** 2
    return X, f, fi, W, div, hess, numerator, g, ginv


def minimal_graphs():
    for m in (2, 3, 4):
        X, f, fi, W, div, hess, numerator, g, ginv = graph_divergence(m)
        Lg = sqrt(1 + sum(c ** 2 for c in fi))
        check(zero(g * ginv - identity_matrix(SR, m)),
              '35.4 m = %d: inverse of the induced metric' % m)
        trace = sum((ginv * hess)[i, i] for i in range(m)) / W
        check(zero(div - numerator / W ** 3) and zero(div - trace)
              and zero(Lg - W),
              '35.3, 35.4 m = %d: EL of the area = tr(g^-1 h)' % m)
        if m == 2:
            fx, fy = fi
            E, F, G = 1 + fx ** 2, fx * fy, 1 + fy ** 2
            L2, M2, N2 = [hess[i, j] / W for i, j in ((0, 0), (0, 1),
                                                      (1, 1))]
            H = (E * N2 - 2 * F * M2 + G * L2) / (2 * (E * G - F ** 2))
            check(zero(div - 2 * H),
                  '35.3 EL of the area of a graph = 2H')


def gradient_levels():
    X = list(var('x y z'))
    F = function('F')(*X)
    grad = vector(SR, [diff(F, x) for x in X])
    norm = sqrt(grad * grad)
    div = sum(diff(grad[i] / norm, X[i]) for i in range(3))
    hess = matrix(SR, 3, 3, lambda i, j: diff(F, X[i], X[j]))
    lap = sum(hess[i, i] for i in range(3))
    check(zero(div - (norm ** 2 * lap - grad * hess * grad) / norm ** 3),
          '35.10 div(grad F/|grad F|) = mean curvature numerator of levels')
    x, y, z = X
    f = function('f')(x, y)
    Fz = z - f
    gz = vector(SR, [diff(Fz, w) for w in X])
    nz = sqrt(gz * gz)
    divz = sum(diff(gz[i] / nz, X[i]) for i in range(3))
    W = sqrt(1 + diff(f, x) ** 2 + diff(f, y) ** 2)
    graph = diff(diff(f, x) / W, x) + diff(diff(f, y) / W, y)
    check(zero(divz + graph),
          '35.10 F = z - f: div(grad F/|grad F|) = -EL of the area of f')


# ---------------------------------------------------------------------------
# 35.5, 35.6.

def length_action_inequality():
    t = var('t')

    def L_E(curve):
        vel = [diff(c, t) for c in curve]
        speed2 = sum(c ** 2 for c in vel).simplify_full()
        speed = sqrt(speed2).simplify_full()
        return (integrate(speed, t, 0, 1), integrate(speed2, t, 0, 1),
                speed)

    circle = [cos(2 * pi * t), sin(2 * pi * t)]
    L, E, speed = L_E(circle)
    acc = [diff(c, t, 2) for c in circle]
    check(zero(L ** 2 - E) and zero(L - 2 * pi),
          '35.5 circle: L^2 = E = 4 pi^2')
    refuted(all(zero(a) for a in acc),
            '35.5 "equality iff geodesic": the circle is not a geodesic')
    check(zero(diff(speed, t)),
          '35.5 corrected: equality with constant speed')
    segment = [t ** 2, 0]
    L, E, speed = L_E(segment)
    check(L == 1 and E == QQ(4) / 3 and L ** 2 < E
          and zero(E - L ** 2 - integrate((speed - L) ** 2, t, 0, 1)),
          '35.5 (t^2, 0): L^2 = 1 < E = 4/3 = 1 + int (|g\'| - L)^2')

    E_, F_, G_ = var('E F G')
    check(zero(((E_ + G_) / 2) ** 2 - (E_ * G_ - F_ ** 2)
               - (((E_ - G_) / 2) ** 2 + F_ ** 2)),
          '35.6 ((E + G)/2)^2 - (EG - F^2) = ((E - G)/2)^2 + F^2 >= 0')


# ---------------------------------------------------------------------------
# 35.7, 35.8.

def surface_data(r, a, b):
    ru = vector(SR, [diff(c, a) for c in r])
    rv = vector(SR, [diff(c, b) for c in r])
    E, F, G = ru * ru, ru * rv, rv * rv
    n = ru.cross_product(rv)
    N = n / sqrt(n * n)
    L = vector(SR, [diff(c, a, 2) for c in r]) * N
    M = vector(SR, [diff(diff(c, a), b) for c in r]) * N
    Nn = vector(SR, [diff(c, b, 2) for c in r]) * N
    H = (E * Nn - 2 * F * M + G * L) / (2 * (E * G - F ** 2))
    lap = vector(SR, [diff(c, a, 2) + diff(c, b, 2) for c in r])
    return E, F, G, N, H, lap


def harmonic_coordinates():
    a, b = var('a b')
    surfaces = {
        'sphere': [2 * a / (1 + a ** 2 + b ** 2),
                   2 * b / (1 + a ** 2 + b ** 2),
                   (a ** 2 + b ** 2 - 1) / (1 + a ** 2 + b ** 2)],
        'catenoid': [cosh(a) * cos(b), cosh(a) * sin(b), a],
        'Enneper': [a - a ** 3 / 3 + a * b ** 2, b - b ** 3 / 3 + b * a ** 2,
                    a ** 2 - b ** 2],
    }
    for name, r in surfaces.items():
        E, F, G, N, H, lap = surface_data(r, a, b)
        check(zero(E - G) and zero(F), '35.7 %s: isothermal' % name)
        check(all(zero(lap[i] - 2 * E * H * N[i]) for i in range(3)),
              '35.7 %s: Delta r = 2 E H N' % name)
        if name != 'sphere':
            check(zero(H) and all(zero(c) for c in lap),
                  '35.7 %s: H = 0 and r harmonic' % name)
        else:
            check(zero(H ** 2 - 1), '35.7 sphere: H = +-1, not harmonic')
    # 35.8
    r = [a, b, a ** 2 - b ** 2]
    E, F, G, N, H, lap = surface_data(r, a, b)
    check(all(zero(c) for c in lap), '35.8 r = (u, v, u^2 - v^2) harmonic')
    check(not zero(H.subs({a: 1, b: 0})), '35.8 H(1, 0) != 0')


# ---------------------------------------------------------------------------
# 35.9: Wirtinger.

K = QuadraticField(-1, 'i')
I = K.gen()


def omega_forms(n):
    """dx_k, dy_k in the exterior algebra over QQ(i) on R^(2n)."""
    Ext = ExteriorAlgebra(K, ['e%d' % j for j in range(2 * n)])
    e = Ext.gens()
    dx = [e[2 * k] for k in range(n)]
    dy = [e[2 * k + 1] for k in range(n)]
    return Ext, dx, dy


def evaluate(form, vectors):
    """A k-form on k vectors (columns): sum of coefficient x minor."""
    W = matrix(vectors).transpose()
    total = 0
    for mono, coeff in form.monomial_coefficients().items():
        rows = sorted(mono)
        if len(rows) != len(vectors):
            continue
        total += coeff * W.matrix_from_rows(rows).det()
    return total


def power(form, r):
    out = form.parent().one()
    for _ in range(r):
        out = out * form
    return out


def J(w):
    """Multiplication by i in the coordinates (x_1, y_1, ...)."""
    out = []
    for k in range(len(w) // 2):
        out += [-w[2 * k + 1], w[2 * k]]
    return vector(w.base_ring(), out)


def gram(form2, ws):
    m = len(ws)
    return matrix(K, m, m, lambda i, j: evaluate(form2, [ws[i], ws[j]]))


def wirtinger():
    # dz ^ dzbar = -2i dx ^ dy.
    Ext, dx, dy = omega_forms(1)
    dz, dzb = dx[0] + I * dy[0], dx[0] - I * dy[0]
    check(dz * dzb == -2 * I * dx[0] * dy[0], '35.9 dz ^ dzbar = -2i dx ^ dy')
    # Printed and corrected omega on complex orthonormal frames.
    for n in (1, 2, 3):
        Ext, dx, dy = omega_forms(n)
        printed = sum((dx[k] + I * dy[k]) * (dx[k] - I * dy[k])
                      for k in range(n))
        corrected = I / 2 * printed
        check(corrected == sum(dx[k] * dy[k] for k in range(n)),
              '35.9 n = %d: (i/2) sum dz ^ dzbar = sum dx ^ dy' % n)
        for r in range(1, n + 1):
            frame = []
            for k in range(r):
                w = vector(K, [1 if j == 2 * k else 0 for j in range(2 * n)])
                frame += [w, J(w)]
            fact = 1
            for j in range(1, r + 1):
                fact *= j
            val_c = evaluate(power(corrected, r), frame) / fact
            val_p = evaluate(power(printed, r), frame) / fact
            check(val_c == 1, '35.9 n = %d, r = %d: corrected Omega = 1 on '
                  'a complex r-plane' % (n, r))
            refuted(val_p == 1 or abs(val_p) <= 1,
                    '35.9 n = %d, r = %d: printed Omega = %s' % (n, r, val_p))
    # Omega = Pf(omega(w_i, w_j)), Pf^2 = det, generic vectors.
    rng = Random(35)
    for n, r in ((2, 1), (2, 2), (3, 2), (3, 3)):
        Ext, dx, dy = omega_forms(n)
        om = sum(dx[k] * dy[k] for k in range(n))
        ok = True
        for _ in range(4):
            ws = [vector(K, [rng.randint(-9, 9) for _ in range(2 * n)])
                  for _ in range(2 * r)]
            fact = 1
            for j in range(1, r + 1):
                fact *= j
            Om = evaluate(power(om, r), ws) / fact
            Gm = gram(om, ws)
            ok = ok and Om == Gm.pfaffian() and Om ** 2 == Gm.det()
        check(ok, '35.9 n = %d, r = %d: Omega = Pf(omega(w_i, w_j)), '
              'Pf^2 = det' % (n, r))
    # Wirtinger on orthonormal frames.
    for n in (2, 3):
        Ext, dx, dy = omega_forms(n)
        om = sum(dx[k] * dy[k] for k in range(n))
        E = identity_matrix(QQ, 2 * n)
        ok_real, ok_cplx, strict = True, True, True
        for trial in range(20):
            A = matrix(QQ, 2 * n, 2 * n, 0)
            for i, j in combinations(range(2 * n), 2):
                A[i, j] = QQ(rng.randint(-6, 6)) / rng.randint(1, 4)
                A[j, i] = -A[i, j]
            Q = (E - A) * (E + A).inverse()
            assert Q * Q.transpose() == E
            for r in range(1, n):
                ws = [vector(K, Q.column(j)) for j in range(2 * r)]
                Om = gram(om, ws).pfaffian()
                span = matrix(K, ws + [J(w) for w in ws]).rank()
                ok_real = ok_real and abs(Om) <= 1
                strict = strict and ((abs(Om) == 1) == (span == 2 * r))
            # unitary from a skew-Hermitian matrix over QQ(i)
            B = matrix(K, n, n, 0)
            for i in range(n):
                B[i, i] = I * rng.randint(-5, 5)
                for j in range(i + 1, n):
                    B[i, j] = rng.randint(-5, 5) + I * rng.randint(-5, 5)
                    B[j, i] = -B[i, j].conjugate()
            En = identity_matrix(K, n)
            U = (En - B) * (En + B).inverse()
            assert U * U.conjugate_transpose() == En
            for r in range(1, n + 1):
                ws = []
                for j in range(r):
                    col = U.column(j)
                    w = vector(K, sum(([c.real(), c.imag()] for c in col),
                                      []))
                    ws += [w, J(w)]
                assert gram_euclid(ws) == identity_matrix(K, 2 * r)
                Om = gram(om, ws).pfaffian()
                ok_cplx = ok_cplx and Om == 1
        check(ok_real, '35.9 n = %d: |Omega| <= 1 on 20 orthonormal frames'
              % n)
        check(strict, '35.9 n = %d: |Omega| = 1 iff the plane is complex '
              '(sampled)' % n)
        check(ok_cplx, '35.9 n = %d: Omega = 1 on complex frames from 20 '
              'unitary matrices' % n)
    # Realification H^R = (S A; -A S) of H = S + iA, z^T H wbar.
    n = 2
    names = (['s00', 's01', 's11', 'a01'] + ['x%d' % k for k in range(n)]
             + ['y%d' % k for k in range(n)] + ['u%d' % k for k in range(n)]
             + ['v%d' % k for k in range(n)])
    R = PolynomialRing(K, names)
    gv = dict(zip(names, R.gens()))
    S = matrix(R, [[gv['s00'], gv['s01']], [gv['s01'], gv['s11']]])
    A = matrix(R, [[0, gv['a01']], [-gv['a01'], 0]])
    Hm = S + I * A
    xs = vector(R, [gv['x%d' % k] for k in range(n)])
    ys = vector(R, [gv['y%d' % k] for k in range(n)])
    us = vector(R, [gv['u%d' % k] for k in range(n)])
    vs = vector(R, [gv['v%d' % k] for k in range(n)])
    z = xs + I * ys
    wbar = us - I * vs
    val = z * Hm * wbar
    real = (val + val.map_coefficients(lambda c: c.conjugate())) / 2
    HR = matrix.block([[S, A], [-A, S]])
    lhs = vector(R, list(xs) + list(ys)) * HR * vector(R, list(us)
                                                      + list(vs))
    check(real == lhs, '35.9 H^R = (S A; -A S) represents Re z^T H wbar')


def gram_euclid(ws):
    m = len(ws)
    return matrix(K, m, m, lambda i, j: ws[i] * ws[j])


# ---------------------------------------------------------------------------
# 35.11: gradient lines of n and geodesics.

def normal_acceleration(lam, curve, t, x, y):
    """<gamma'' + Gamma(gamma', gamma'), J gamma'> for g = lam (dx^2 + dy^2)
    along the curve (exact)."""
    X = [x, y]
    g = matrix(SR, [[lam, 0], [0, lam]])
    ginv = g.inverse()
    Gam = [[[sum(ginv[k, m] * (diff(g[m, i], X[j]) + diff(g[m, j], X[i])
                                - diff(g[i, j], X[m])) / 2 for m in range(2))
             for j in range(2)] for i in range(2)] for k in range(2)]
    sub = {x: curve[0], y: curve[1]}
    vel = [diff(comp, t) for comp in curve]
    acc = [diff(curve[k], t, 2)
           + sum(SR(Gam[k][i][j]).subs(sub) * vel[i] * vel[j]
                 for i in range(2) for j in range(2))
           for k in range(2)]
    return acc[0] * (-vel[1]) + acc[1] * vel[0]


def refraction():
    x, y, t, c = var('x y t c')
    n = 1 + x ** 2 + 2 * y ** 2
    grad = [diff(n, x), diff(n, y)]
    # tangent (1, 2cx) of y = c x^2 is parallel to grad n on the curve
    para = (grad[0] * 2 * c * x - grad[1]).subs({y: c * x ** 2})
    check(zero(para), '35.11 the integral lines of grad n are y = c x^2')
    curve = [t, t ** 2]
    for name, lam in (('n', n), ('n^2', n ** 2)):
        val = normal_acceleration(lam, curve, t, x, y).subs({t: 1})
        refuted(zero(val),
                '35.11 y = x^2 is a geodesic of %s (dx^2 + dy^2)' % name)
        check(zero(val - 2),
              '35.11 normal covariant acceleration 2 at (1, 1) for %s' % name)
    m = 1 + x ** 2
    for name, lam in (('n', m), ('n^2', m ** 2)):
        val = normal_acceleration(lam, [t, 3 + 0 * t], t, x, y)
        check(zero(val), '35.11 n = 1 + x^2: y = const is a geodesic of %s'
              % name)
    # Rays as the integral lines of grad psi for an eikonal psi,
    # |grad psi| = n: psi = x y, n^2 = x^2 + y^2, the ray x^2 - y^2 = 1.
    psi = x * y
    curve = [cosh(t), sinh(t)]
    sub = {x: curve[0], y: curve[1]}
    gpsi = [diff(psi, x).subs(sub), diff(psi, y).subs(sub)]
    vel = [diff(comp, t) for comp in curve]
    check(zero(vel[0] * gpsi[1] - vel[1] * gpsi[0]),
          '35.11 psi = x y: x^2 - y^2 = 1 is an integral line of grad psi')
    n2 = diff(psi, x) ** 2 + diff(psi, y) ** 2
    check(zero(normal_acceleration(n2, curve, t, x, y)),
          '35.11 psi = x y: the ray is a geodesic of n^2 (dx^2 + dy^2)')
    val = normal_acceleration(sqrt(n2), curve, t, x, y).subs({t: 0})
    refuted(zero(val),
            '35.11 psi = x y: the ray is a geodesic of n (dx^2 + dy^2)')


def main():
    action_geodesics()
    length_action()
    minimal_graphs()
    gradient_levels()
    length_action_inequality()
    harmonic_coordinates()
    wirtinger()
    refraction()
    print('ok section-35: %d checks' % COUNT[0])


if __name__ == '__main__':
    main()
