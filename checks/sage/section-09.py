r"""Exact checks of Section 9 "Vector fields" (Sage).

Run: sage -python checks/sage/section-09.py (plain asserts; do not use -O).
The last line of the output is "ok section-09: N checks".

Book: A. S. Mishchenko, Yu. P. Solov'ev, A. T. Fomenko, Sbornik zadach po
differentsial'noi geometrii i topologii, 2nd ed., Fizmatlit, Moscow, 2004,
Section 9 (problems pp. 66-68, answers p. 297).  Pages are the printed
pages.  The expected values are the book's: numbers and formulas written
below as literals read off the printed page; our Typst source is not
parsed.  Where the book is wrong, the printed reading is kept as a refuted
check (function `refuted`: the printed reading must fail) next to the
corrected one.  The commutator is [X, Y] f = X(Y f) - Y(X f), in
coordinates [X, Y]^i = X^j d_j Y^i - Y^j d_j X^i (the convention under
which 9.12 holds as printed).  The derivative of f along a vector xi is
taken along the unit vector xi/|xi|, as the answers to 9.2 require.
Arbitrary functions and fields are symbolic functions; no floating point
is used.

What is checked:

  * 9.2 (answer p. 297): а) 3/sqrt 15; б) -7/sqrt 21; в) e^3/sqrt 3;
    г) -2/5;
  * 9.3 (answer p. 297): the derivative of 1/r along its gradient is |grad|
    = 1/r^2;
  * 9.4 (answer p. 297): the derivative of y z e^x along its gradient is
    e^x sqrt(y^2 z^2 + y^2 + z^2); the printed "1" is refuted (the value at
    (0, 1, 1) is sqrt 3), it holds only where e^(2x)(y^2 z^2 + y^2 + z^2)
    = 1, e.g. at (0, 1, 0);
  * 9.6-9.9 (p. 66): div(uX) = u div X + <X, grad u>, rot(uX) = u rot X -
    X x grad u, <u grad v, rot(u grad v)> = 0, div rot X = 0,
    rot rot X = grad div X - Delta X for arbitrary u, v, X on R^3;
  * 9.10 (p. 66): а)-д) for X = (x, y, z) away from 0, and phi = |X|^2/2;
  * 9.11 (hint, p. 297): [X, Y](fg) = f [X, Y] g + g [X, Y] f on R^2;
  * 9.12 (p. 67): [V_A, V_B] = -V_[A, B] for generic matrices, n = 2, 3, 4;
  * 9.13 (p. 67): for fields tangent to N = {z = 0} in R^3 (and to
    {z = w = 0} in R^4) [X, Y] is tangent to N and [X, Y]|N = [X|N, Y|N];
    without tangency the statement fails: X = d/dz, Y = z d/dx give
    [X, Y] = d/dx on N while the tangential parts of X and Y vanish there;
  * 9.14 (p. 67): both fields are tangent to S^3 (their commutator is 0:
    the two matrices commute; no answer is printed);
  * 9.15 (p. 67): with phi_t^* eta = (d phi_t)^(-1) eta(phi_t), for the
    flows of xi = d/dx + x d/dy and of xi = x^2 d/dx and an arbitrary eta
    on R^2, d/dt (phi_t^* eta - eta) at t = 0 equals [xi, eta]; for t != 0
    it does not (xi = x d/dx, eta = d/dx: -e^(-t) d/dx, refuted at t = 1);
    with the push-forward (d phi_t) eta(phi_t^(-1)) instead the sign is
    reversed;
  * 9.16 (p. 67): [f xi, g eta] = fg [xi, eta] - g eta(f) xi + f xi(g) eta
    on R^2 for arbitrary f, g, xi, eta.

Not checked: 9.1, 9.5 (definitions), 9.17 (hint, no computable answer),
9.18-9.21 (no printed answers; 9.20 is Kronecker's theorem).

What these checks do NOT establish.  The identities with symbolic
functions hold for all smooth functions in the stated dimension (R^2,
R^3, R^4 as listed); 9.13 is checked in coordinates adapted to N, which
exist locally for any submanifold, but only for the dimensions listed;
9.15 is checked for the flows listed (first order in t at t = 0 for an
arbitrary eta).  Nothing here compares our text with the printed book.
"""
from sage.all import (
    QQ, SR, PolynomialRing, assume, diff, exp, function, matrix, sqrt, var,
    vector,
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


def vzero(w):
    return all(zero(c) for c in w)


x, y, z = var('x y z', domain='real')
C3 = (x, y, z)


def grad(f, co=C3):
    return vector(SR, [diff(f, c) for c in co])


def div(X, co=C3):
    return sum(diff(X[i], co[i]) for i in range(len(co)))


def rot(X):
    return vector(SR, [diff(X[2], y) - diff(X[1], z),
                       diff(X[0], z) - diff(X[2], x),
                       diff(X[1], x) - diff(X[0], y)])


def cross(p, q):
    return vector(SR, [p[1] * q[2] - p[2] * q[1], p[2] * q[0] - p[0] * q[2],
                       p[0] * q[1] - p[1] * q[0]])


def bracket(X, Y, co):
    n = len(co)
    return vector(SR, [sum(X[j] * diff(Y[i], co[j]) - Y[j] * diff(X[i], co[j])
                           for j in range(n)) for i in range(n)])


def field(name, co):
    return vector(SR, [function('%s%d' % (name, i + 1))(*co)
                       for i in range(len(co))])


# ---------------------------------------------------------------------------
# 9.2-9.4: directional derivatives.

def directional():
    def dd(f, P, xi):
        xi = vector(SR, xi)
        g = grad(f, C3[:len(xi)]).subs(dict(zip(C3, P)))
        return g.dot_product(xi) / xi.norm()

    check(zero(dd(sqrt(x ** 2 + y ** 2 + z ** 2), (1, 1, 1), (2, 1, 0))
               - 3 / sqrt(15)), '9.2 а): 3/sqrt 15')
    check(zero(dd(x ** 2 * y + x * z ** 2 - 2, (1, 1, -1), (1, -2, 4))
               - (-7) / sqrt(21)), '9.2 б): -7/sqrt 21')
    check(zero(dd(x * exp(y) + y * exp(x) - z ** 2, (3, 0, 2), (1, 1, 1))
               - exp(3) / sqrt(3)), '9.2 в): e^3/sqrt 3')
    check(zero(dd(x / y - y / x, (1, 1), (3, 4)) - QQ(-2) / 5),
          '9.2 г): -2/5')

    assume(x ** 2 + y ** 2 + z ** 2 > 0)
    r = sqrt(x ** 2 + y ** 2 + z ** 2)
    g = grad(1 / r)
    check(zero((g.dot_product(g) / sqrt(g.dot_product(g)))
               .canonicalize_radical() - 1 / r ** 2),
          '9.3: "1/r^2"')

    f = y * z * exp(x)
    g = grad(f)
    along = g.dot_product(g) / sqrt(g.dot_product(g))
    corrected = exp(x) * sqrt(y ** 2 * z ** 2 + y ** 2 + z ** 2)
    check(zero(along ** 2 - corrected ** 2)
          and zero(along.subs(x=0, y=1, z=1) - sqrt(3)),
          '9.4 corrected: e^x sqrt(y^2 z^2 + y^2 + z^2)')
    refuted(zero(along.subs(x=0, y=1, z=1) - 1),
            '9.4 printed: "1" (the value at (0, 1, 1) is sqrt 3)')
    check(zero(along.subs(x=0, y=1, z=0) - 1)
          and zero(along.subs(x=0, y=0, z=1) - 1),
          '9.4: the printed 1 is the value at (0, 1, 0) and (0, 0, 1)')


# ---------------------------------------------------------------------------
# 9.6-9.10: vector analysis in R^3.

def vector_analysis():
    u = function('u')(x, y, z)
    v = function('v')(x, y, z)
    X = field('X', C3)
    check(zero(div(u * X) - (u * div(X) + X.dot_product(grad(u)))),
          '9.6: div(uX) = u div X + <X, grad u>')
    check(vzero(rot(u * X) - (u * rot(X) - cross(X, grad(u)))),
          '9.7: rot(uX) = u rot X - X x grad u')
    W = u * grad(v)
    check(zero(W.dot_product(rot(W))), '9.8: u grad v is orthogonal to its rot')
    check(zero(div(rot(X))), '9.9 а): div rot X = 0')
    lap = vector(SR, [sum(diff(X[i], c, 2) for c in C3) for i in range(3)])
    check(vzero(rot(rot(X)) - (grad(div(X)) - lap)),
          '9.9 б): rot rot X = grad div X - Delta X')

    R = vector(SR, [x, y, z])
    n2 = R.dot_product(R)
    Q = R / n2 ** (QQ(3) / 2)
    check(div(R) == 3 and rot(R) == 0, '9.10 а), б): div X = 3, rot X = 0')
    check(zero(div(Q)) and vzero(rot(Q)),
          '9.10 в), г): div, rot of X/|X|^3 vanish away from 0')
    check(vzero(grad(1 / sqrt(n2)) + Q), '9.10 д): grad 1/|X| = -X/|X|^3')
    check(vzero(grad(n2 / 2) - R), '9.10: X = grad phi with phi = |X|^2/2')


# ---------------------------------------------------------------------------
# 9.11-9.16: commutators.

def commutators():
    co = (x, y)
    X, Y = field('X', co), field('Y', co)
    f, g = function('f')(x, y), function('g')(x, y)

    def act(V, h):
        return sum(V[i] * diff(h, co[i]) for i in range(2))

    B = bracket(X, Y, co)
    check(zero(act(X, act(Y, f)) - act(Y, act(X, f)) - act(B, f)),
          '9.11: the operator X Y - Y X is the field [X, Y]')
    check(zero(act(B, f * g) - f * act(B, g) - g * act(B, f)),
          '9.11: [X, Y](fg) = f [X, Y] g + g [X, Y] f (Leibniz rule)')
    check(vzero(bracket(f * X, g * Y, co)
                - (f * g * B - g * act(Y, f) * X + f * act(X, g) * Y)),
          '9.16: [f xi, g eta] = fg [xi, eta] - g eta(f) xi + f xi(g) eta')

    for n in (2, 3, 4):
        names = (['a%d%d' % (i, j) for i in range(n) for j in range(n)]
                 + ['b%d%d' % (i, j) for i in range(n) for j in range(n)]
                 + ['x%d' % i for i in range(n)])
        R = PolynomialRing(QQ, names)
        gens = R.gens()
        A = matrix(R, n, n, gens[:n * n])
        Bm = matrix(R, n, n, gens[n * n:2 * n * n])
        p = vector(R, gens[2 * n * n:])
        VA, VB = A * p, Bm * p
        br = vector(R, [sum(VA[j] * VB[i].derivative(p[j])
                            - VB[j] * VA[i].derivative(p[j]) for j in range(n))
                        for i in range(n)])
        check(br == -(A * Bm - Bm * A) * p,
              '9.12: [V_A, V_B] = -V_[A, B] (n = %d)' % n)

    # 9.13: N = {z = 0} in R^3; X, Y tangent to N: third components z(...).
    co3 = (x, y, z)
    Xt = vector(SR, [function('p1')(*co3), function('p2')(*co3),
                     z * function('p3')(*co3)])
    Yt = vector(SR, [function('q1')(*co3), function('q2')(*co3),
                     z * function('q3')(*co3)])
    Bt = bracket(Xt, Yt, co3).subs(z=0)
    Br = bracket(Xt[:2].subs(z=0), Yt[:2].subs(z=0), (x, y))
    check(zero(Bt[2]) and vzero(Bt[:2] - Br),
          '9.13 (X, Y tangent to N = {z = 0} in R^3): [X, Y] is tangent to N '
          'and [X, Y]|N = [X|N, Y|N]')
    w = var('w', domain='real')
    co4 = (x, y, z, w)
    Xt = vector(SR, [function('p1')(*co4), function('p2')(*co4),
                     z * function('p3')(*co4) + w * function('p4')(*co4),
                     z * function('p5')(*co4) + w * function('p6')(*co4)])
    Yt = vector(SR, [function('q1')(*co4), function('q2')(*co4),
                     z * function('q3')(*co4) + w * function('q4')(*co4),
                     z * function('q5')(*co4) + w * function('q6')(*co4)])
    Bt = bracket(Xt, Yt, co4).subs(z=0, w=0)
    Br = bracket(Xt[:2].subs(z=0, w=0), Yt[:2].subs(z=0, w=0), (x, y))
    check(zero(Bt[2]) and zero(Bt[3]) and vzero(Bt[:2] - Br),
          '9.13 (X, Y tangent to N = {z = w = 0} in R^4): [X, Y]|N = '
          '[X|N, Y|N]')
    Xn = vector(SR, [0, 0, 1])
    Yn = vector(SR, [z, 0, 0])
    Bn = bracket(Xn, Yn, co3).subs(z=0)
    refuted(vzero(Bn[:2] - bracket(Xn[:2].subs(z=0), Yn[:2].subs(z=0),
                                   (x, y))),
            '9.13 printed, for all fields: X = d/dz, Y = z d/dx give '
            '[X, Y] = d/dx on N, while the tangential parts of X, Y vanish '
            'on N')

    # 9.14.
    R4 = PolynomialRing(QQ, 'x,y,z,w')
    px, py, pz, pw = R4.gens()
    P = vector(R4, [px, py, pz, pw])
    Xs = vector(R4, [py, -px, pw, -pz])
    Ys = vector(R4, [pz, pw, -px, -py])
    brs = vector(R4, [sum(Xs[j] * Ys[i].derivative(P[j])
                          - Ys[j] * Xs[i].derivative(P[j]) for j in range(4))
                      for i in range(4)])
    check(Xs * P == 0 and Ys * P == 0,
          '9.14: (y, -x, w, -z) and (z, w, -x, -y) are tangent to S^3')
    check(brs == 0,
          '9.14: their commutator is 0 (computed; the book prints no '
          'answer)')

    # 9.15.
    t = var('t', domain='real')
    eta = field('e', co)

    def pullback(flow):
        """(d phi_t)^(-1) eta(phi_t(p))."""
        Dphi = matrix(SR, 2, 2, lambda i, j: diff(flow[i], co[j]))
        e_at = eta.subs(dict(zip(co, flow)))
        return Dphi.inverse() * e_at

    for xi, flow, name in [
            (vector(SR, [1, x]), vector(SR, [x + t, y + t * x + t ** 2 / 2]),
             'd/dx + x d/dy'),
            (vector(SR, [x ** 2, 0]), vector(SR, [x / (1 - t * x), y]),
             'x^2 d/dx')]:
        check(vzero(diff(flow, t) - xi.subs(dict(zip(co, flow))))
              and vzero(flow.subs(t=0) - vector(SR, [x, y])),
              '9.15: phi_t is the flow of xi = %s' % name)
        d0 = diff(pullback(flow) - eta, t).subs(t=0)
        check(vzero(d0 - bracket(xi, eta, co)),
              '9.15 corrected: d/dt (phi_t^* eta - eta) at t = 0 is '
              '[xi, eta] (xi = %s, eta arbitrary)' % name)
        inv = flow.subs(t=-t)
        Dphi = matrix(SR, 2, 2, lambda i, j: diff(flow[i], co[j]))
        push = Dphi.subs(dict(zip(co, inv))) * eta.subs(dict(zip(co, inv)))
        check(vzero(diff(push, t).subs(t=0) + bracket(xi, eta, co)),
              '9.15: the push-forward (d phi_t) eta(phi_t^(-1)) gives '
              '-[xi, eta] (xi = %s): the formula needs the pull-back' % name)
    # xi = x d/dx, flow (e^t x, y); eta = d/dx: phi_t^* eta = e^(-t) d/dx.
    flow = vector(SR, [exp(t) * x, y])
    eta1 = vector(SR, [1, 0])
    Dphi = matrix(SR, 2, 2, lambda i, j: diff(flow[i], co[j]))
    pb = Dphi.inverse() * eta1
    br = bracket(vector(SR, [x, 0]), eta1, co)
    check(vzero(diff(pb, t).subs(t=0) - br) and vzero(br - vector(SR, [-1, 0])),
          '9.15: xi = x d/dx, eta = d/dx: [xi, eta] = -d/dx, the derivative '
          'at t = 0')
    refuted(vzero(diff(pb, t).subs(t=1) - br),
            '9.15 printed, without t = 0: at t = 1 the derivative is '
            '-e^(-1) d/dx')
    inv = vector(SR, [exp(-t) * x, y])
    push = Dphi * eta1.subs(dict(zip(co, inv)))
    check(vzero(diff(push, t).subs(t=0) + br),
          '9.15: with the push-forward the sign is reversed: the formula '
          'needs the pull-back phi_t^*')


def main():
    directional()
    vector_analysis()
    commutators()
    print('ok section-09: %d checks' % COUNT[0])


if __name__ == '__main__':
    main()
