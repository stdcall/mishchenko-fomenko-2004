r"""Exact checks of § 29 "Vector fields" and its answers (Sage).

Run: sage -python checks/sage/section-29.py (plain asserts; do not use -O).
The last line of the output is "ok section-29: N checks".

Book: A. S. Mishchenko, Yu. P. Solov'ev, A. T. Fomenko, Sbornik zadach po
differentsial'noi geometrii i topologii, 2nd ed., Fizmatlit, 2004: § 29,
pp. 193-198 (problems 29.1-29.36), answers pp. 369-372.  Pages are the
printed pages.  Expected values are the book's, written below as literals
read off the printed pages; our Typst source is not parsed.  Where the book
is wrong, the printed reading stays as a refuted check beside the corrected
one.

Conventions.  The derivative of f at P "in the direction of a curve" is
<grad f, t> for a unit tangent t of the curve at P; the book does not fix
the orientation, so a printed value is accepted if it equals the derivative
along one of the two unit tangents (where the orientation is fixed by a
parameter, as in 29.3 г), д), it is the direction of increasing t).
rot(P, Q, R) = (R_y - Q_z, P_z - R_x, Q_x - P_y).  Numbers with radicals are
compared in QQbar; identities in generic functions are decided in the
symbolic ring (Sage differentiation, exact simplification) or in
polynomial rings over QQ.

What is checked:

  * 29.1 3 sqrt 2/5, 29.2 1/4 (answer p. 369).
  * 29.3 а) 0, в) 0, г) -2.  б): the printed (2 sqrt 3/3)(sqrt 2 + 3) is
    refuted and equals the derivative along the unit normal of the ellipse;
    the corrected 2 sqrt 3/3 is the derivative along the tangent.  д): the
    printed pi a^2/sqrt(a + R^2) is refuted; the corrected
    4 pi a^2/((4R^2 + pi^2 a^2) sqrt(a^2 + R^2)) holds for all a, R > 0.
  * 29.5: the printed <grad f, grad g> is refuted (f = x, g = 2x); the
    corrected <grad f, grad g>/|grad g| is the derivative along the unit
    vector of grad g, for generic f, g.
  * 29.6, 29.7: for v = w x (r - r0) with constant w, r0: div v = 0,
    rot v = 2w; rot(Y x X) = 2Y for X = (x, y, z) and constant Y.
  * 29.8, 29.9: rot grad F = 0 and Delta(FG) = F Delta G + G Delta F +
    2 <grad F, grad G> for generic functions F, G of (x, y, z).
  * 29.10: the rotor of each answer а)-з) equals the right-hand side; the
    printed е), ж), з) (p. 369) are refuted.
  * 29.15: for unit quaternions q the fields qi, qj, qk are tangent to S^3
    and orthonormal; q(t) = q0 (cos t + i sin t) is an integral curve of
    q -> qi (no printed answer beyond the hint).
  * 29.20: for a generic cubic f(z) = u + iv: Cauchy-Riemann, f' = u_x -
    i u_y, |grad u|^2 = |grad v|^2 = |f'|^2, so the zeros of grad Re f,
    grad Im f and f' coincide.
  * 29.21: for A = (-1, 0), B = (1, 0) the angle AxB has tg = 2y/(x^2 +
    y^2 - 1), a function of the circle x^2 + y^2 - 2cy - 1 = 0 through A, B
    containing x; hence the level lines are these arcs and grad f is
    normal to them.
  * 29.22: the printed rot v = dP/dy - dQ/dx is refuted (v = (-y, x)); the
    corrected Q_x - P_y is the third component of rot(P, Q, 0).  The final
    formula f = int_0^x P(x, y) dx + int_0^y Q(0, y) dy recovers a generic
    polynomial potential; the printed int_0^x P(x, y) dy is refuted.  For
    a = Re g, b = Im g (g a generic polynomial in z): v = grad a, v' =
    (-Q, P) = grad b, div v = rot v' = 0 and the printed Cauchy-Riemann
    relations a_x = b_y = P, a_y = -b_x = Q.
  * 29.32: with the corrected blocks (0 1; -1 0), Ax is the field
    (x1, -x0, x3, -x2), A^2 = -E, A is skew (trajectories stay on S^3) and
    z1 = x1 + i x0, z2 = x3 + i x2 satisfy z' = iz, i.e. e^(At) acts as
    diag(e^(it), e^(it)); with the printed blocks (0 -1; 1 0) the field is
    -v and z' = -iz, refuted.
  * 29.33: df/dzbar = ((u_x - v_y) + i(v_x + u_y))/2, so df/dzbar = 0 is
    the Cauchy-Riemann system.

What these checks do NOT establish.  29.4 and the problems without printed
answers or with proofs only (29.11-29.14, 29.16-29.19, 29.23-29.31,
29.34-29.36) are not checked; the hints 29.11, 29.25 are not checked;
29.20 and 29.33 are checked on a generic cubic, not for every holomorphic
function; 29.21 is checked for one normalized pair A, B (every pair is
similar to it).  Nothing here compares our text with the printed book.
"""
from sage.all import (
    QQ, QQbar, SR, PolynomialRing, QuaternionAlgebra, assume, cos, diff,
    exp, function, integrate, ln, matrix, pi, sin, sqrt, var, vector,
    atan, identity_matrix,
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


x, y, z, t = var('x y z t')


def grad(f, vs=(x, y, z)):
    return vector(SR, [diff(f, v) for v in vs])


def rot(F):
    P, Q, R = F
    return vector(SR, [diff(R, y) - diff(Q, z), diff(P, z) - diff(R, x),
                       diff(Q, x) - diff(P, y)])


def div(F):
    return diff(F[0], x) + diff(F[1], y) + diff(F[2], z)


def qb(e):
    """An exact algebraic number from a closed symbolic constant."""
    return QQbar(SR(e))


def along_tangent(value, g, tangent):
    """value equals +-<g, tangent/|tangent|> (both numbers exact)."""
    n2 = sum(qb(c) ** 2 for c in tangent)
    d = sum(qb(a) * qb(b) for a, b in zip(g, tangent)) / n2.sqrt()
    return value == d or value == -d


# ---------------------------------------------------------------------------
# 29.1-29.3: derivatives along curves.

def directional_derivatives():
    # 29.1: f = ln(x^2 + y^2), P = (1, 2), y^2 = 4x.
    f = ln(x ** 2 + y ** 2)
    P = {x: 1, y: 2}
    F = y ** 2 - 4 * x
    tg = [diff(F, y).subs(P), -diff(F, x).subs(P)]
    g = [diff(f, v).subs(P) for v in (x, y)]
    check(along_tangent(qb(3 * sqrt(2) / 5), g, tg), '29.1 3 sqrt 2/5')

    # 29.2: f = arctg(y/x), P = (2, -2), x^2 + y^2 - 4x = 0.
    f = atan(y / x)
    P = {x: 2, y: -2}
    F = x ** 2 + y ** 2 - 4 * x
    check(F.subs(P) == 0, '29.2 P lies on the circle')
    tg = [diff(F, y).subs(P), -diff(F, x).subs(P)]
    g = [diff(f, v).subs(P) for v in (x, y)]
    check(along_tangent(qb(QQ(1) / 4), g, tg), '29.2 1/4')

    # 29.3 а): f = x^2 + y^2 on x^2 + y^2 = 5: f is constant on the curve.
    f = x ** 2 + y ** 2
    P = {x: 1, y: 2}
    tg = [4, -2]
    g = [diff(f, v).subs(P) for v in (x, y)]
    check(along_tangent(qb(0), g, tg), '29.3 а) 0')

    # 29.3 б): f = 2xy + y^2, P = (sqrt 2, 1), x^2/4 + y^2/2 = 1.
    f = 2 * x * y + y ** 2
    P = {x: sqrt(2), y: 1}
    F = x ** 2 / 4 + y ** 2 / 2 - 1
    check(zero(F.subs(P)), '29.3 б) P lies on the ellipse')
    normal = [diff(F, x).subs(P), diff(F, y).subs(P)]
    tg = [normal[1], -normal[0]]
    g = [diff(f, v).subs(P) for v in (x, y)]
    printed = qb(2 * sqrt(3) / 3 * (sqrt(2) + 3))
    refuted(along_tangent(printed, g, tg),
            '29.3 б) (2 sqrt 3/3)(sqrt 2 + 3) along the curve')
    check(along_tangent(printed, g, normal),
          '29.3 б) the printed value is the derivative along the normal')
    check(along_tangent(qb(2 * sqrt(3) / 3), g, tg),
          '29.3 б) corrected 2 sqrt 3/3')

    # 29.3 в): f = x^2 - y^2 on x^2 - y^2 = 9 at (5, 4).
    f = x ** 2 - y ** 2
    P = {x: 5, y: 4}
    check(f.subs(P) == 9, '29.3 в) P lies on the hyperbola')
    tg = [8, 10]
    g = [diff(f, v).subs(P) for v in (x, y)]
    check(along_tangent(qb(0), g, tg), '29.3 в) 0')

    # 29.3 г): f = ln(xy + yz + xz), P = (0, 1, 1) = gamma(pi/2),
    # gamma = (cos t, sin t, 1); direction of increasing t.
    f = ln(x * y + y * z + x * z)
    gam = vector(SR, [cos(t), sin(t), 1])
    t0 = pi / 2
    P = dict(zip((x, y, z), gam.subs(t=t0)))
    check(P == {x: 0, y: 1, z: 1}, '29.3 г) gamma(pi/2) = P')
    vel = diff(gam, t).subs(t=t0)
    val = (grad(f).subs(P) * vel) / vel.norm()
    check(zero(val - (-2)), '29.3 г) -2')

    # 29.3 д): f = ln(x^2 + y^2 + z^2), P = (0, R, pi a/2) = gamma(pi/2),
    # gamma = (R cos t, R sin t, a t), a, R > 0.
    a, R = var('a R')
    assume(a > 0)
    assume(R > 0)
    f = ln(x ** 2 + y ** 2 + z ** 2)
    gam = vector(SR, [R * cos(t), R * sin(t), a * t])
    P = dict(zip((x, y, z), gam.subs(t=t0)))
    vel = diff(gam, t).subs(t=t0)
    val = (grad(f).subs(P) * vel) / sqrt(vel * vel)
    corrected = 4 * pi * a ** 2 / ((4 * R ** 2 + pi ** 2 * a ** 2)
                                   * sqrt(a ** 2 + R ** 2))
    check(zero(val - corrected), '29.3 д) corrected value')
    printed = pi * a ** 2 / sqrt(a + R ** 2)
    # At a = R = 1 both are positive; compare the squares as rational
    # functions of an indeterminate p in place of the transcendental pi.
    p = var('p')
    Fp = PolynomialRing(QQ, 'p').fraction_field()
    sq = [Fp(SR((e ** 2).subs({a: 1, R: 1}).subs({pi: p})).simplify_full())
          for e in (val, printed)]
    check(sq[0] == Fp(16 * p ** 2 / (2 * (4 + p ** 2) ** 2)),
          '29.3 д) value^2 at a = R = 1')
    refuted(sq[0] == sq[1], '29.3 д) pi a^2/sqrt(a + R^2) at a = R = 1')


# ---------------------------------------------------------------------------
# 29.5-29.9: field identities.

def field_identities():
    # 29.5: printed <grad f, grad g>, refuted for f = x, g = 2x (the
    # derivative of x along the unit vector e1 is 1).
    refuted(grad(x) * grad(2 * x) == 1, '29.5 <grad f, grad g>')
    F = function('F')(x, y, z)
    G = function('G')(x, y, z)
    u = grad(G) / grad(G).norm()
    check(zero(grad(F) * u - grad(F) * grad(G) / grad(G).norm()),
          '29.5 corrected <grad f, grad g>/|grad g|')

    # 29.6, 29.7: rigid rotation v = w x (r - r0).
    w = vector(SR, var('w1 w2 w3'))
    r0 = vector(SR, var('p1 p2 p3'))
    r = vector(SR, [x, y, z])
    v = w.cross_product(r - r0)
    check(zero(div(v)), '29.6 а) div v = 0')
    check(all(zero(c) for c in rot(v) - 2 * w), '29.6 б) rot v = 2w')
    Y = vector(SR, var('c1 c2 c3'))
    check(all(zero(c) for c in rot(Y.cross_product(r)) - 2 * Y),
          '29.7 rot(Y x X) = 2Y')

    # 29.8, 29.9.
    check(all(zero(c) for c in rot(grad(F))), '29.8 rot grad F = 0')

    def lap(h):
        return sum(diff(h, s, 2) for s in (x, y, z))
    check(zero(lap(F * G) - F * lap(G) - G * lap(F) - 2 * grad(F) * grad(G)),
          '29.9 Delta(FG)')


# ---------------------------------------------------------------------------
# 29.10: rot X = Y.

def rot_equation():
    rhs = {
        'а': (1, 1, 1),
        'б': (2 * y, 2 * z, 0),
        'в': (0, 0, exp(x) - exp(y)),
        'г': (6 * y ** 2, 6 * z, 6 * x),
        'д': (3 * y ** 2, -3 * x ** 2, -(y ** 2 + 2 * x)),
        'е': (0, 2 * cos(x * z), 0),
        'ж': (-y / (x ** 2 + y ** 2), x / (x ** 2 + y ** 2), 0),
        'з': (y * exp(x ** 2), 2 * y * z,
              -(2 * x * y * z * exp(x ** 2) + z ** 2)),
    }
    # Answers, p. 369, а)-д) as printed; е)-з) corrected.
    answer = {
        'а': (0, x, y - x),
        'б': (0, 0, y ** 2 - 2 * x * z),
        'в': (0, exp(x) - x * exp(y), 0),
        'г': (0, 3 * x ** 2, 2 * y ** 3 - 6 * x * z),
        'д': (0, -x * (x + y ** 2), x ** 3 + y ** 3),
        'е': (sin(x * z) / x, 0, -sin(x * z) / z),
        'ж': (x * z / (x ** 2 + y ** 2), y * z / (x ** 2 + y ** 2), -1),
        'з': (0, -(x * z ** 2 + y * z * exp(x ** 2)), -2 * x * y * z),
    }
    for k in answer:
        diffs = rot(vector(SR, answer[k])) - vector(SR, rhs[k])
        check(all(zero(c) for c in diffs), '29.10 %s) rot X = Y' % k)
    printed = {
        'е': (0, x * z ** 2 + y * z * exp(x ** 2), -2 * x * y * z),
        'ж': (sin(x * z) / x, 0, -sin(x * z) / y),
        'з': (x * z / (x ** 2 + y ** 2), y * z / (x ** 2 + z ** 2), -1),
    }
    for k in printed:
        diffs = rot(vector(SR, printed[k])) - vector(SR, rhs[k])
        refuted(all(zero(c) for c in diffs), '29.10 %s) printed answer' % k)


# ---------------------------------------------------------------------------
# 29.15: three fields on S^3.

def quaternion_fields():
    R4 = PolynomialRing(QQ, 'q0,q1,q2,q3')
    H = QuaternionAlgebra(R4.fraction_field(), -1, -1)
    I, J, K = H.gens()
    q = sum(c * b for c, b in zip(R4.gens(), [1, I, J, K]))

    def coords(h):
        return vector(list(h))
    norm = sum(c ** 2 for c in R4.gens())
    fields = [coords(q * u) for u in (I, J, K)]
    pos = coords(q)
    check(all(f * pos == 0 for f in fields), '29.15 qi, qj, qk tangent')
    gram = matrix([[f * g for g in fields] for f in fields])
    check(gram == norm * identity_matrix(3),
          '29.15 qi, qj, qk orthonormal on |q| = 1')
    # Integral curve q0 (cos t + i sin t) of q -> qi.
    Hs = QuaternionAlgebra(SR, -1, -1)
    Is = Hs.gens()[0]
    a = var('a0 a1 a2 a3')
    q0 = sum(c * b for c, b in zip(a, [1, Is, Hs.gens()[1], Hs.gens()[2]]))
    curve = q0 * (cos(t) + Is * sin(t))
    lhs = [diff(c, t) for c in list(curve)]
    rhs = list(curve * Is)
    check(all(zero(l - r) for l, r in zip(lhs, rhs)),
          '29.15 q(t) = q0 e^(it) solves q\' = qi')


# ---------------------------------------------------------------------------
# 29.20, 29.33: holomorphic functions.

def generic_cubic():
    """f(z) = sum_(k <= 3) (a_k + i b_k) z^k, z = X + iY: the ring, X, Y,
    u = Re f, v = Im f and Re f', Im f' (f' = sum k c_k z^(k-1))."""
    names = ['a%d' % k for k in range(4)] + ['b%d' % k for k in range(4)]
    R = PolynomialRing(QQ, names + ['X', 'Y'])
    gens = R.gens()
    A, B = gens[:4], gens[4:8]
    X, Y = gens[8], gens[9]
    # z^k = re_k + i im_k
    re, im = [R(1)], [R(0)]
    for _ in range(3):
        re, im = re + [re[-1] * X - im[-1] * Y], im + [re[-1] * Y
                                                      + im[-1] * X]
    u = sum(A[k] * re[k] - B[k] * im[k] for k in range(4))
    v = sum(A[k] * im[k] + B[k] * re[k] for k in range(4))
    du = sum(k * (A[k] * re[k - 1] - B[k] * im[k - 1]) for k in range(1, 4))
    dv = sum(k * (A[k] * im[k - 1] + B[k] * re[k - 1]) for k in range(1, 4))
    return R, X, Y, u, v, du, dv


def holomorphic():
    R, X, Y, u, v, du, dv = generic_cubic()
    check(u.degree(X) == 3 and v.degree(Y) == 3, '29.20 generic cubic')
    ux, uy = u.derivative(X), u.derivative(Y)
    vx, vy = v.derivative(X), v.derivative(Y)
    check(ux == vy and uy == -vx, '29.20 Cauchy-Riemann for a generic cubic')
    check(du == ux and dv == -uy, '29.20 f\' = u_x - i u_y')
    check(ux ** 2 + uy ** 2 == du ** 2 + dv ** 2
          and vx ** 2 + vy ** 2 == du ** 2 + dv ** 2,
          '29.20 |grad Re f|^2 = |grad Im f|^2 = |f\'|^2')
    # 29.33 for a generic (non-holomorphic) pair u, v: d/dzbar of u + iv.
    P = PolynomialRing(QQ, ['c%d' % k for k in range(20)] + ['X', 'Y'])
    cs = P.gens()[:20]
    Xp, Yp = P.gens()[20], P.gens()[21]
    mons = [Xp ** i * Yp ** j for i in range(4) for j in range(4 - i)]
    U = sum(c * m for c, m in zip(cs[:10], mons))
    V = sum(c * m for c, m in zip(cs[10:], mons))
    # (d/dx + i d/dy)(U + iV)/2 = ((U_x - V_y) + i(V_x + U_y))/2
    # Real and imaginary parts of (d/dx + i d/dy)(U + iV)/2, expanded
    # with i^2 = -1 in QQ[i][...]:
    Pi = PolynomialRing(QQ, 'ii').quotient('ii^2 + 1', 'i')
    ii = Pi.gen()
    S = P.change_ring(Pi)
    fz = (S(U).derivative(S(Xp)) + ii * S(U).derivative(S(Yp))
          + ii * S(V).derivative(S(Xp))
          + ii ** 2 * S(V).derivative(S(Yp))) / 2
    re_part = P(fz.map_coefficients(lambda c: c.lift()[0], QQ))
    im_part = P(fz.map_coefficients(lambda c: c.lift()[1], QQ))
    check(2 * re_part == U.derivative(Xp) - V.derivative(Yp)
          and 2 * im_part == V.derivative(Xp) + U.derivative(Yp),
          '29.33 df/dzbar = ((u_x - v_y) + i(v_x + u_y))/2: vanishing is '
          'the Cauchy-Riemann system')


# ---------------------------------------------------------------------------
# 29.21: the angle AxB.

def angle_field():
    F = PolynomialRing(QQ, 'X,Y').fraction_field()
    X, Y = F.gens()
    A, B = (-1, 0), (1, 0)
    dA = (A[0] - X, A[1] - Y)
    dB = (B[0] - X, B[1] - Y)
    dot_ = dA[0] * dB[0] + dA[1] * dB[1]
    cross_ = dA[0] * dB[1] - dA[1] * dB[0]
    check(cross_ / dot_ == 2 * Y / (X ** 2 + Y ** 2 - 1),
          '29.21 tg(angle AxB) = 2y/(x^2 + y^2 - 1)')
    c = (X ** 2 + Y ** 2 - 1) / (2 * Y)
    check(X ** 2 + Y ** 2 - 2 * c * Y - 1 == 0
          and 1 + c ** 2 - (A[0] ** 2 + (A[1] - c) ** 2) == 0
          and 1 + c ** 2 - (B[0] ** 2 + (B[1] - c) ** 2) == 0,
          '29.21 x lies on the circle through A, B with centre (0, c), '
          'and tg f = 1/c')
    # grad f = (dot grad cross - cross grad dot)/(dot^2 + cross^2) is
    # normal to that circle: parallel to (x, y - c).
    gx = (dot_ * cross_.derivative(X) - cross_ * dot_.derivative(X))
    gy = (dot_ * cross_.derivative(Y) - cross_ * dot_.derivative(Y))
    check(gx * (Y - c) - gy * X == 0, '29.21 grad f normal to the arcs')


# ---------------------------------------------------------------------------
# 29.22: irrotational and incompressible plane flows.

def potential_flow():
    # Sign of rot.
    P, Q = -y, x
    rot3 = rot(vector(SR, [P, Q, 0]))[2]
    check(rot3 == diff(Q, x) - diff(P, y), '29.22 rot(P, Q, 0)_3 = Q_x - P_y')
    refuted(rot3 == diff(P, y) - diff(Q, x), '29.22 printed P_y - Q_x')
    # The final formula for f.
    cs = var(' '.join('k%d' % i for i in range(15)))
    mons = [x ** i * y ** j for i in range(5) for j in range(5 - i)]
    Fpot = sum(c * m for c, m in zip(cs, mons))
    P, Q = diff(Fpot, x), diff(Fpot, y)
    s = var('s')
    f = (integrate(P.subs(x=s), s, 0, x)
         + integrate(Q.subs(x=0, y=s), s, 0, y))
    check(zero(diff(f, x) - P) and zero(diff(f, y) - Q),
          '29.22 f = int_0^x P dx + int_0^y Q(0, y) dy')
    # Printed: int_0^x P(x, y) dy, refuted on F = x^2 y.
    P1, Q1 = 2 * x * y, x ** 2
    fp = (integrate(P1.subs(y=s), s, 0, x)
          + integrate(Q1.subs(x=0, y=s), s, 0, y))
    refuted(zero(diff(fp, x) - P1) and zero(diff(fp, y) - Q1),
            '29.22 printed int_0^x P(x, y) dy')
    # Complex potential: a = Re g, b = Im g for a generic cubic g.
    R, X, Y, a_, b_, _, _ = generic_cubic()
    P, Q = a_.derivative(X), a_.derivative(Y)
    check(P.derivative(X) + Q.derivative(Y) == 0, '29.22 div v = 0')
    check((-Q).derivative(Y) - P.derivative(X) == 0,
          '29.22 rot v\' = 0 for v\' = (-Q, P)')
    check(b_.derivative(X) == -Q and b_.derivative(Y) == P,
          '29.22 v\' = grad b, i.e. a_x = b_y = P, a_y = -b_x = Q')


# ---------------------------------------------------------------------------
# 29.32: the Hopf field.

def hopf_field():
    R = PolynomialRing(QQ, 'x0,x1,x2,x3')
    xs = vector(R, R.gens())
    v = vector(R, [xs[1], -xs[0], xs[3], -xs[2]])
    blk = matrix(QQ, [[0, 1], [-1, 0]])
    A = matrix.block_diagonal([blk, blk])
    Ap = matrix.block_diagonal([-blk, -blk])  # printed (0 -1; 1 0)
    check(A * xs == v, '29.32 corrected A: Ax = (x1, -x0, x3, -x2)')
    refuted(Ap * xs == v, '29.32 printed A gives the field v')
    check(Ap * xs == -v, '29.32 printed A gives -v')
    check(A ** 2 == -identity_matrix(4) and A.transpose() == -A,
          '29.32 A^2 = -E, A skew: e^(At) = cos t E + sin t A in SO(4)')

    # z1 = x1 + i x0, z2 = x3 + i x2; z' = (dx1 + i dx0, dx3 + i dx2).
    def z_and_dz(M):
        dx = M * xs
        z = [(xs[1], xs[0]), (xs[3], xs[2])]
        dz = [(dx[1], dx[0]), (dx[3], dx[2])]
        return z, dz

    def times_i(w, sign):
        return (-sign * w[1], sign * w[0])
    z, dz = z_and_dz(A)
    check(all(dz[k] == times_i(z[k], 1) for k in range(2)),
          '29.32 corrected: z\' = iz, trajectories (e^(it) z1, e^(it) z2)')
    z, dz = z_and_dz(Ap)
    refuted(all(dz[k] == times_i(z[k], 1) for k in range(2)),
            '29.32 printed A: z\' = iz')
    check(all(dz[k] == times_i(z[k], -1) for k in range(2)),
          '29.32 printed A: z\' = -iz')


def main():
    directional_derivatives()
    field_identities()
    rot_equation()
    quaternion_fields()
    holomorphic()
    angle_field()
    potential_flow()
    hopf_field()
    print('ok section-29: %d checks' % COUNT[0])


if __name__ == '__main__':
    main()
