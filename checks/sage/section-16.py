r"""Exact checks of § 16 "Coordinate systems (additional problems)" and its
answers (Sage).

Run: sage -python checks/sage/section-16.py (plain asserts; do not use -O).
The last line of the output is "ok section-16: N checks".

Book: A. S. Mishchenko, Yu. P. Solov'ev, A. T. Fomenko, Sbornik zadach po
differentsial'noi geometrii i topologii, 2nd ed., Fizmatlit, 2004: § 16,
pp. 109-110 (problems 16.1-16.9), answers p. 314.  Pages are the printed
pages.  The expected values are the book's, written below as literals read
off the printed pages; our Typst source is not parsed.

Conventions.  An angle u enters through t = tg(u/2): cos u = (1 - t^2)/
(1 + t^2), sin u = 2t/(1 + t^2), dt/du = (1 + t^2)/2; a hyperbolic
argument u through p = e^u: ch u = (p + 1/p)/2, sh u = (p - 1/p)/2,
dp/du = p.  The radical sqrt((u1^2 - 1)(1 - u2^2)) of 16.3, 16.4 is a
variable S modulo the prime ideal S^2 = (u1^2 - 1)(1 - u2^2), with the
derivatives that relation gives.  Every identity is then one of rational
functions over QQ (or over QQ(i)), tested exactly.

A second-order operator is transformed by jets: a linear form in V and its
partial derivatives V_(i,j) = d^(i+j)V/du^i dv^j is a dictionary
{(i, j): coefficient}; with J = d(x, y)/d(u, v) and K = J^(-1),
d/dx = K[0,0] d/du + K[1,0] d/dv and d/dy = K[0,1] d/du + K[1,1] d/dv,
and d/du acts on a form by the product rule.  In 16.7 and 16.8 the
coordinates x, y are a logarithm and an argument; only their first
derivatives enter J, and these are rational in u, v and two auxiliary
variables L = Re ln zeta, T = Im ln zeta (zeta = z or (z - z1)/(z - z2)),
whose own derivatives are rational in u, v (checked in the symbolic ring).

What is checked:

  * 16.1-16.4 б), в) (answer p. 314): the Jacobian determinants
    -a^2/(ch u1 - cos u2)^2, c^3 sin u1/(ch u2 - cos u1)^3, c^3(u2^2 - u1^2),
    c^3 u1 u2 (u1^2 - u2^2)/sqrt((1 - u2^2)(u1^2 - 1)), each of the printed
    second determinants as the reciprocal of the first, and orthogonality
    (the Gram matrix J^T J is diagonal: "да" in all four).  16.2: the range
    0 <= u1 < pi of the corrected statement (printed "0 <= u1 < u2"): in the
    half-plane of x3 and rho = sqrt(x1^2 + x2^2) one has
    x3 + i rho = c (1 + s)/(1 - s) with s = e^(-u2) e^(i u1), so rho > 0
    exactly for sin u1 > 0, and each point with rho > 0 has one (u1, u2)
    with 0 < u1 < pi.
  * 16.5: the operator equals d^2V/dphi^2 + V in polar coordinates.
  * 16.6: v^2 times the transformed left-hand side is the printed
    V_uu + 2uv^2 V_u + 2v(1 - v^2) V_v + u^2 v^2 V; the maps
    (x, y) -> (xy, 1/y) and (u, v) -> (uv, 1/v) are mutually inverse
    (domain y != 0, range v != 0).
  * 16.7: Laplace operator (1/4 ln^2(u^2 + v^2) + arctg^2(v/u))(u^2 + v^2)
    (V_uu + V_vv).
  * 16.8: the printed coefficient (1/4 ln^2(|z - z1|^2/|z - z2|^2) +
    arctg^2(N/M)) |z - z1|^2 |z - z2|^2/|z2 - z1|^2 with
    N = (u - u2)(v - v1) - (u - u1)(v - v2),
    M = (u - u1)(u - u2) + (v - v1)(v - v2): M + iN is (z - z1) conj(z - z2),
    so arctg(N/M) is an argument of zeta.
  * 16.9: the coefficient 1/(9(u^2 + v^2)((u - 2)^2 + v^2)).

What these checks do NOT establish.  The coordinate surfaces and lines
(part а) of 16.1-16.4) and the points where the correspondence fails
(part б)) have no printed answer and are not checked; only the determinants
are.  In 16.7 and 16.8 the identities hold for any branch of the logarithm
with L, T its real and imaginary parts; the printed arctg(v/u) (resp.
arctg(N/M)) is the branch with |T| < pi/2, i.e. the half-plane u > 0 (resp.
M > 0); for other branches T differs by a multiple of pi.  Nothing here
compares our text with the printed book.
"""
from sage.all import (
    QQ, PolynomialRing, QuadraticField, atan, diff, ln,
    matrix, var,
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


def vanishes(I, f):
    """The numerator of the fraction f lies in the prime ideal I."""
    return I.reduce(f.numerator()) == 0


def make_D(F, rules):
    """The derivation of the fraction field F with D(g) = rules[name of g]
    (generators missing from rules are constants)."""
    gens = F.gens()

    def D(f):
        f = F(f)
        res = F(0)
        for g in gens:
            r = rules.get(str(g), 0)
            if r == 0:
                continue
            df = f.derivative(g)
            if df != 0:
                res += df * r
        return res
    return D


def angle(t):
    """cos and sin of u for t = tg(u/2)."""
    return (1 - t ** 2) / (1 + t ** 2), 2 * t / (1 + t ** 2)


def hyper(p):
    """ch and sh of u for p = e^u."""
    return (p + 1 / p) / 2, (p - 1 / p) / 2


def offdiag_zero(G, test):
    n = G.nrows()
    return all(test(G[i, j]) for i in range(n) for j in range(n) if i != j)


# ---------------------------------------------------------------------------
# 16.1-16.4: Jacobians and orthogonality.

def jacobians():
    # 16.1: u1 hyperbolic (p), u2 an angle (t), u3 = w.
    F = PolynomialRing(QQ, 'a,p,t,w').fraction_field()
    a, p, t, w = F.gens()
    D1 = make_D(F, {'p': p})
    D2 = make_D(F, {'t': (1 + t ** 2) / 2})
    D3 = make_D(F, {'w': 1})
    ch, sh = hyper(p)
    co, si = angle(t)
    X = [a * sh / (ch - co), a * si / (ch - co), w]
    J = matrix(F, [[D(xi) for D in (D1, D2, D3)] for xi in X])
    printed = -a ** 2 / (ch - co) ** 2
    check(J.det() == printed, '16.1 det = -a^2/(ch u1 - cos u2)^2')
    check(J.inverse().det() == -(ch - co) ** 2 / a ** 2,
          '16.1 det of the inverse = -(ch u1 - cos u2)^2/a^2')
    check(offdiag_zero(J.transpose() * J, lambda e: e == 0),
          '16.1 в) orthogonal')

    # 16.2: u1 an angle (t), u2 hyperbolic (p), u3 an angle (q).
    F = PolynomialRing(QQ, 'c,t,p,q').fraction_field()
    c, t, p, q = F.gens()
    D1 = make_D(F, {'t': (1 + t ** 2) / 2})
    D2 = make_D(F, {'p': p})
    D3 = make_D(F, {'q': (1 + q ** 2) / 2})
    ch, sh = hyper(p)
    co1, si1 = angle(t)
    co3, si3 = angle(q)
    den = ch - co1
    X = [c * si1 * co3 / den, c * si1 * si3 / den, c * sh / den]
    J = matrix(F, [[D(xi) for D in (D1, D2, D3)] for xi in X])
    check(J.det() == c ** 3 * si1 / den ** 3,
          '16.2 det = c^3 sin u1/(ch u2 - cos u1)^3')
    check(J.inverse().det() == den ** 3 / (c ** 3 * si1),
          '16.2 det of the inverse = (ch u2 - cos u1)^3/(c^3 sin u1)')
    check(offdiag_zero(J.transpose() * J, lambda e: e == 0),
          '16.2 в) orthogonal')

    # 16.2, range of u1: x3 + i rho = c (1 + s)/(1 - s), s = e^(-u2) e^(i u1).
    K = QuadraticField(-1, 'i')
    i = K.gen()
    FK = PolynomialRing(K, 'c,t,p').fraction_field()
    c, t, p = FK.gens()
    co1, si1 = angle(t)
    ch, sh = hyper(p)
    s = (co1 + i * si1) / p
    rho = c * si1 / (ch - co1)
    x3 = c * sh / (ch - co1)
    check(x3 + i * rho == c * (1 + s) / (1 - s),
          '16.2 x3 + i rho = c(1 + s)/(1 - s), s = e^(-u2 + i u1)')
    # Im((1 + s)/(1 - s)) = 2 Im s/|1 - s|^2: rho > 0 iff sin u1 > 0, and
    # s ranges over the open upper half-disc and half-plane bijectively in
    # (u1, u2) in (0, pi) x R.
    sb = (co1 - i * si1) / p
    check(((1 + s) / (1 - s) - (1 + sb) / (1 - sb)) / (2 * i)
          == 2 * (si1 / p) / ((1 - s) * (1 - sb)),
          '16.2 Im(c(1+s)/(1-s)) = 2c Im s/|1-s|^2: the range 0 < u1 < pi '
          '(corrected from the printed "0 <= u1 < u2")')

    # 16.3, 16.4: u1, u2 with S^2 = (u1^2 - 1)(1 - u2^2), u3 an angle (q).
    R = PolynomialRing(QQ, 'c,u1,u2,S,q')
    Id = R.ideal(R('S') ** 2 - (R('u1') ** 2 - 1) * (1 - R('u2') ** 2))
    F = R.fraction_field()
    c, u1, u2, S, q = F.gens()
    D1 = make_D(F, {'u1': 1, 'S': u1 * (1 - u2 ** 2) / S})
    D2 = make_D(F, {'u2': 1, 'S': -u2 * (u1 ** 2 - 1) / S})
    D3 = make_D(F, {'q': (1 + q ** 2) / 2})
    co3, si3 = angle(q)

    X = [c * u1 * u2, c * S * co3, c * S * si3]
    J = matrix(F, [[D(xi) for D in (D1, D2, D3)] for xi in X])
    d = J.det()
    check(vanishes(Id, d - c ** 3 * (u2 ** 2 - u1 ** 2)),
          '16.3 det = c^3 (u2^2 - u1^2)')
    check(vanishes(Id, J.inverse().det() - 1 / (c ** 3 * (u2 ** 2 - u1 ** 2))),
          '16.3 det of the inverse = 1/(c^3 (u2^2 - u1^2))')
    check(offdiag_zero(J.transpose() * J, lambda e: vanishes(Id, e)),
          '16.3 в) orthogonal')

    X = [c * u1 * u2 * si3, c * S, c * u1 * u2 * co3]
    J = matrix(F, [[D(xi) for D in (D1, D2, D3)] for xi in X])
    d = J.det()
    printed = c ** 3 * u1 * u2 * (u1 ** 2 - u2 ** 2) / S
    check(vanishes(Id, d - printed),
          '16.4 det = c^3 u1 u2 (u1^2 - u2^2)/sqrt((1 - u2^2)(u1^2 - 1))')
    check(vanishes(Id, J.inverse().det() - 1 / printed),
          '16.4 det of the inverse = sqrt(...)/(c^3 u1 u2 (u1^2 - u2^2))')
    check(offdiag_zero(J.transpose() * J, lambda e: vanishes(Id, e)),
          '16.4 в) orthogonal')


# ---------------------------------------------------------------------------
# Operators by jets.

def jet_ops(F, Du, Dv, xu, xv, yu, yv):
    """d/dx, d/dy on linear forms in the jets of V(u, v)."""
    K = matrix(F, [[xu, xv], [yu, yv]]).inverse()

    def shift(D, form, di, dj):
        out = {}
        for (i, j), c in form.items():
            dc = D(c)
            if dc != 0:
                out[(i, j)] = out.get((i, j), 0) + dc
            out[(i + di, j + dj)] = out.get((i + di, j + dj), 0) + c
        return out

    def comb(a, f, b, g):
        out = {}
        for key, c in f.items():
            out[key] = out.get(key, 0) + a * c
        for key, c in g.items():
            out[key] = out.get(key, 0) + b * c
        return out

    def dx(form):
        return comb(K[0, 0], shift(Du, form, 1, 0),
                    K[1, 0], shift(Dv, form, 0, 1))

    def dy(form):
        return comb(K[0, 1], shift(Du, form, 1, 0),
                    K[1, 1], shift(Dv, form, 0, 1))
    return dx, dy


def lin(*terms):
    """Sum of coefficient * form."""
    out = {}
    for a, f in terms:
        for key, c in f.items():
            out[key] = out.get(key, 0) + a * c
    return out


def same(f, g, test=None):
    keys = set(f) | set(g)
    diffs = [f.get(k, 0) - g.get(k, 0) for k in keys]
    if test is None:
        return all(e == 0 for e in diffs)
    return all(test(e) for e in diffs)


V0 = {(0, 0): 1}


def laplacian(F, Du, Dv, xu, xv, yu, yv):
    dx, dy = jet_ops(F, Du, Dv, xu, xv, yu, yv)
    return lin((1, dx(dx(V0))), (1, dy(dy(V0))))


def polar_operator():
    # 16.5: x = r cos phi, y = r sin phi, phi through t = tg(phi/2).
    F = PolynomialRing(QQ, 'r,t').fraction_field()
    r, t = F.gens()
    Dr = make_D(F, {'r': 1})
    Dp = make_D(F, {'t': (1 + t ** 2) / 2})
    co, si = angle(t)
    x, y = r * co, r * si
    dx, dy = jet_ops(F, Dr, Dp, Dr(x), Dp(x), Dr(y), Dp(y))
    Vx, Vy = dx(V0), dy(V0)
    E = lin((y ** 2, dx(Vx)), (-2 * x * y, dy(Vx)), (x ** 2, dy(Vy)),
            (-x, Vx), (-y, Vy), (1, V0))
    check(same(E, {(0, 2): F(1), (0, 0): F(1)}),
          '16.5 the operator is d^2V/dphi^2 + V')


def uv_equation():
    # 16.6: x = uv, y = 1/v.
    F = PolynomialRing(QQ, 'u,v').fraction_field()
    u, v = F.gens()
    Du = make_D(F, {'u': 1})
    Dv = make_D(F, {'v': 1})
    x, y = u * v, 1 / v
    dx, dy = jet_ops(F, Du, Dv, Du(x), Dv(x), Du(y), Dv(y))
    E = lin((1, dx(dx(V0))), (2 * x * y ** 2, dx(V0)),
            (2 * (y - y ** 3), dy(V0)), (x ** 2 * y ** 2, V0))
    printed = {(2, 0): F(1), (1, 0): 2 * u * v ** 2,
               (0, 1): 2 * v * (1 - v ** 2), (0, 0): u ** 2 * v ** 2}
    check(same(lin((v ** 2, E)), printed),
          '16.6 v^2 (transformed) = V_uu + 2uv^2 V_u + 2v(1 - v^2) V_v '
          '+ u^2 v^2 V')
    G = PolynomialRing(QQ, 'X,Y').fraction_field()
    X, Y = G.gens()
    U, W = X * Y, 1 / Y
    check((U * W, 1 / W) == (X, Y),
          '16.6 (x, y) -> (xy, 1/y) is inverted by (u, v) -> (uv, 1/v): '
          'domain y != 0, range v != 0')


def log_log():
    # 16.7: w = ln ln z; L = Re ln z = ln|z|, T = Im ln z = arg z.
    u_, v_ = var('u v')
    check(bool(diff(ln(u_ ** 2 + v_ ** 2) / 2, u_) == u_ / (u_ ** 2 + v_ ** 2))
          and bool(diff(atan(v_ / u_), u_)
                   == -v_ / (u_ ** 2 + v_ ** 2)) and
          bool((diff(atan(v_ / u_), v_) - u_ / (u_ ** 2 + v_ ** 2))
               .simplify_full() == 0),
          '16.7 the derivatives of ln|z| and arctg(v/u)')
    F = PolynomialRing(QQ, 'u,v,L,T').fraction_field()
    u, v, L, T = F.gens()
    q = u ** 2 + v ** 2
    Du = make_D(F, {'u': 1, 'L': u / q, 'T': -v / q})
    Dv = make_D(F, {'v': 1, 'L': v / q, 'T': u / q})
    m = L ** 2 + T ** 2

    # x = (1/2) ln(L^2 + T^2), y = arctg(T/L) (+ const).
    def xy_derivs(D):
        return (L * D(L) + T * D(T)) / m, (L * D(T) - T * D(L)) / m
    xu, yu = xy_derivs(Du)
    xv, yv = xy_derivs(Dv)
    check(xu == yv and xv == -yu, '16.7 Cauchy-Riemann for ln ln z')
    lap = laplacian(F, Du, Dv, xu, xv, yu, yv)
    coef = m * q
    check(same(lap, {(2, 0): coef, (0, 2): coef}),
          '16.7 Laplacian = (1/4 ln^2(u^2+v^2) + arctg^2(v/u))(u^2+v^2)'
          '(V_uu + V_vv)')


def log_log_ratio():
    # 16.8: w = ln ln zeta, zeta = (z - z1)/(z - z2).
    K = QuadraticField(-1, 'i')
    i = K.gen()
    P = PolynomialRing(K, 'u,v,u1,v1,u2,v2')
    u, v, u1, v1, u2, v2 = P.gens()
    z1, z2 = (u - u1) + i * (v - v1), (u - u2) + i * (v - v2)
    z2bar = (u - u2) - i * (v - v2)
    M = (u - u1) * (u - u2) + (v - v1) * (v - v2)
    N = (u - u2) * (v - v1) - (u - u1) * (v - v2)
    check(z1 * z2bar == M + i * N,
          '16.8 (z - z1) conj(z - z2) = M + iN with the printed M, N')

    u_, v_, a1, b1, a2, b2 = var('u v u1 v1 u2 v2')
    A_ = (u_ - a1) ** 2 + (v_ - b1) ** 2
    B_ = (u_ - a2) ** 2 + (v_ - b2) ** 2
    M_ = (u_ - a1) * (u_ - a2) + (v_ - b1) * (v_ - b2)
    N_ = (u_ - a2) * (v_ - b1) - (u_ - a1) * (v_ - b2)
    ok = True
    for w_, wn in ((u_, 'u'), (v_, 'v')):
        dL = (u_ - a1) / A_ - (u_ - a2) / B_ if wn == 'u' else \
            (v_ - b1) / A_ - (v_ - b2) / B_
        ok = ok and bool((diff(ln(A_ / B_) / 2, w_) - dL)
                         .simplify_full() == 0)
        dT = (M_ * diff(N_, w_) - N_ * diff(M_, w_)) / (A_ * B_)
        ok = ok and bool((diff(atan(N_ / M_), w_) - dT)
                         .simplify_full() == 0)
    check(ok, '16.8 the derivatives of ln|zeta| and arctg(N/M) '
          '(M^2 + N^2 = |z - z1|^2 |z - z2|^2)')

    F = PolynomialRing(QQ, 'u,v,u1,v1,u2,v2,L,T').fraction_field()
    u, v, u1, v1, u2, v2, L, T = F.gens()
    A = (u - u1) ** 2 + (v - v1) ** 2
    B = (u - u2) ** 2 + (v - v2) ** 2
    M = (u - u1) * (u - u2) + (v - v1) * (v - v2)
    N = (u - u2) * (v - v1) - (u - u1) * (v - v2)
    check(M ** 2 + N ** 2 == A * B, '16.8 M^2 + N^2 = AB')

    def rules(w):
        Dw = make_D(F, {w: 1})
        if w == 'u':
            dL = (u - u1) / A - (u - u2) / B
        else:
            dL = (v - v1) / A - (v - v2) / B
        dT = (M * Dw(N) - N * Dw(M)) / (A * B)
        return make_D(F, {w: 1, 'L': dL, 'T': dT})
    Du, Dv = rules('u'), rules('v')
    m = L ** 2 + T ** 2

    def xy_derivs(D):
        return (L * D(L) + T * D(T)) / m, (L * D(T) - T * D(L)) / m
    xu, yu = xy_derivs(Du)
    xv, yv = xy_derivs(Dv)
    check(xu == yv and xv == -yu, '16.8 Cauchy-Riemann')
    lap = laplacian(F, Du, Dv, xu, xv, yu, yv)
    coef = m * A * B / ((u2 - u1) ** 2 + (v2 - v1) ** 2)
    check(same(lap, {(2, 0): coef, (0, 2): coef}),
          '16.8 Laplacian = (1/4 ln^2(A/B) + arctg^2(N/M)) AB/'
          '((u2-u1)^2 + (v2-v1)^2) (V_uu + V_vv)')


def cubic():
    # 16.9: w = z^3 - 3z^2 + 1.
    K = QuadraticField(-1, 'i')
    i = K.gen()
    P = PolynomialRing(K, 'u,v')
    z = P.gen(0) + i * P.gen(1)
    w = z ** 3 - 3 * z ** 2 + 1
    R = PolynomialRing(QQ, 'u,v')
    re = R({e: c[0] for e, c in w.dict().items()})
    im = R({e: c[1] for e, c in w.dict().items()})
    check(P(re) + i * P(im) == w, '16.9 real and imaginary parts')
    F = R.fraction_field()
    u, v = F.gens()
    Du = make_D(F, {'u': 1})
    Dv = make_D(F, {'v': 1})
    x, y = F(re), F(im)
    lap = laplacian(F, Du, Dv, Du(x), Dv(x), Du(y), Dv(y))
    coef = 1 / (9 * (u ** 2 + v ** 2) * ((u - 2) ** 2 + v ** 2))
    check(same(lap, {(2, 0): coef, (0, 2): coef}),
          '16.9 Laplacian = (V_uu + V_vv)/(9(u^2+v^2)((u-2)^2+v^2))')


def main():
    jacobians()
    polar_operator()
    uv_equation()
    log_log()
    log_log_ratio()
    cubic()
    print('ok section-16: %d checks' % COUNT[0])


if __name__ == '__main__':
    main()
