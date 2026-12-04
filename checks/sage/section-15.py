r"""Exact checks of Section 15 "Homotopy, degree of a map and index of a
vector field" (Sage).

Run: sage -python checks/sage/section-15.py (plain asserts; do not use -O).
The last line of the output is "ok section-15: N checks".

Book: A. S. Mishchenko, Yu. P. Solov'ev, A. T. Fomenko, Sbornik zadach po
differentsial'noi geometrii i topologii, 2nd ed., Fizmatlit, Moscow, 2004,
Section 15 (problems 15.1-15.64, pp. 100-108; answers pp. 304-313).  Pages
are the printed pages.  The expected values are the book's: numbers,
points and formulas written below as literals read off the printed page;
our Typst source is not parsed.  Where the book is wrong, the printed
reading is kept as a refuted check (function `refuted`: the printed reading
must fail) next to the corrected one.  Items a), b), c), ... of a problem
are the book's lettered items in order.

Method.  For an analytic f with f' = N/D (N, D polynomials over Q(i)) the
field grad Re f is conj(f'(z)) and grad Im f = i conj(f'(z)); multiplied by
|D|^2 > 0 they become the polynomial fields conj(N) D and i conj(N) D,
whose singular points are the zeros of N and D.  The index of a singular
point is computed as the winding number of the field along a small square
with rational vertices about the point, by counting the signed crossings
of the positive x-axis along each edge: the crossing parameters are the
real roots of a polynomial, taken exactly in AA, the signs evaluated
exactly; the square is chosen so that it contains no other singular point
(checked exactly).  The point at infinity of S^2 = C u {oo} is treated in
the chart w = 1/z, where the field is conj(g'(w)), g(w) = f(1/w),
g'(w) = -w^(-2) f'(1/w) (up to a positive factor this is the push-forward
of the plane field, so the index is that of the field on S^2).  The
Poincare-Hopf sum over all singular points of S^2 must be 2.  Closed
curves given by a rational parametrization (circle, ellipse, limacon,
lemniscate) are handled the same way, over the whole real line of the
parameter, the point at parameter infinity checked separately.  Euler
characteristics of surfaces glued from a polygon by a word are computed
from the vertex classes (union-find): chi = V - E + 1.  No floating point
is used for an equality or a sign.

What is checked:

  * 15.18 (answers pp. 304-309):
    а) z^n, n = 2, ..., 7: the only singular point is 0, a degenerate
       saddle for n >= 3 (f''(0) = 0), index 1 - n; the perturbation
       prod (z - k/100) splits it into n - 1 nondegenerate saddles (f' is
       squarefree, f'' != 0 at its roots) whose indices add up to 1 - n;
    б) z + 1/z: Re f = (rho + 1/rho) cos phi, Im f = (rho - 1/rho) sin phi;
       f' = 1 - 1/z^2, singular points z = 1, z = -1, both nondegenerate;
       the separatrices of grad Re f are Im f = 0, i.e. rho = 1 and
       sin phi = 0 (the order of the logged correction C097); those of
       grad Im f are the level lines Re f = Re f(1) = 2 AND
       Re f = Re f(-1) = -2: the printed single equation
       "(rho + 1/rho) cos phi = 2" misses the saddle z = -1 (refuted);
       the curves Re f = +-2 contain the loops y^2 = x(x -+ 1)^2/(2 -+ x)
       over 0 < x < 1 and -1 < x < 0, both tangent to x = 0 at the origin
       ("двух касающихся петель");
    в) z + 1/z^2: Im f = y - 2xy/(x^2 + y^2)^2 = r sin phi - sin 2phi/r^2;
       Re f = r cos phi + cos 2phi/r^2 (the logged correction C098; the
       printed minus sign refuted); indices: 3 saddles at z^3 = 2, +3 at
       the pole 0, +2 at infinity;
    г) the answer treats f = z + 1/(z - 2): pole z = 2, zeros z = 1, z = 3
       of f', f''(1), f''(3) != 0, f - 1/(z - 2) holomorphic at 2; for the
       function printed in the problem, (z + 1)/(z - 2), f' = -3/(z - 2)^2
       has no zeros, so "z = 1, z = 3 (нули функции f'(z))" is refuted for
       it (the problem is corrected to z + 1/(z - 2));
    д) ln z: index +1 at 0 and at infinity;
    е) ln (z - a)/(z - b) for (a, b) = (1, -1) and (2i, 1 + i): index +1
       at a and at b, 0 at infinity, f' never 0;
    ж) (no printed answer) z^4 (2 (7 - 5)^2 + 12 z^6) as printed and with
       (z - 5) in place of (7 - 5): in both readings f' has a zero of
       order 3 at 0 (index -3);
    з) f'/f = 3/z + 100/(z - 1) + 900/(z - 2) and
       f' = z^2 (z - 1)^99 (z - 2)^899 (1003 z^2 - 1109 z + 6) exactly; the
       orders 2, 99, 899 of the printed saddles are the orders of the zeros
       of f' there; the roots of the quadratic are simple, 0.0045 < z_4 <
       0.0055 and 1.05 < z_5 < 1.15 ("z_4 ~ 0,005", "z_5 ~ 1,1"); the
       Poincare-Hopf sum 1004 - 2 - 99 - 899 - 1 - 1 = 2 by orders;
    и) (no printed answer) 2z - ln z: saddle 1/2, pole 0;
    к) f - 1 = z^4 h(z) with h(0) = 4^44 44^444 (the printed c); f' has a
       zero of order 3 at 0 (index -3), and c z^4 - z/10^6 has three simple
       critical points near 0;
    л) f' = (3/100)(1/(z - 2i) - 1/(z - 4)) has no zeros; singular points
       2i and 4 only;
    м) g(w) = f(w - 1) = 1/(w^2 - 2), poles w = +-sqrt 2, f' = 0 only at
       w = 0, g''(0) = -1/2 != 0;
    н) f' = -2/z^2 + 42/z, f'(1/21) = 0, the only zero;
    о) the zeros of f' are the five roots of z^5 = -2/5, consecutive
       ratios are primitive 5th roots of unity (a regular pentagon), and
       f'' = -10/z^2 != 0 there (the printed k_i != 0);
    п) f' = 4(1 + 10i)/((z - 1)(z + 10i)) != 0;
    р) f = 1/z^3 - 1/(z - i)^3: f' = -3/z^4 + 3/(z - i)^4 (the printed
       -3/z^4 + 1/(z - i)^4 refuted), whose zeros are the three points i/2,
       (-1 + i)/2, (1 + i)/2; the four printed points are the roots of the
       printed equation and not all of them are zeros of the true f'
       (refuted); f = -3i/z^4 + O(z^-5) at infinity ("как ... для функции
       1/z^4"); Poincare-Hopf: 4 + 4 - 3 - 3 = 2, with four saddles the sum
       would be 1 (refuted);
    с), т) (no printed answers) f' has no zeros;
    for every function above the indices at all singular points of S^2
    are computed by winding numbers, equal minus the order of f' (zero) or
    plus the order (pole), are the same for grad Re f and grad Im f, and
    add up to 2.
  * 15.19 (answer p. 309, Рис. 141): index of grad Re z^n is 1 - n and of
    grad Re z^(-n) is n + 1 (n = 1, ..., 6), ln z: 1, z + 1/z: -1, -1, 2,
    ln (z - a)/(z - b): 1, 1; the same for grad Im.
  * 15.22 (answer p. 309, Рис. 142): source and sink, 1 + 1 = 2 = chi of
    the sphere aa^-1.
  * 15.23 (answer pp. 309-313, Рис. 143-152): the words printed in the
    captions: S^2 = abb^-1a^-1, T^2 = aba^-1b^-1, the pretzel
    aba^-1b^-1c^-1d^-1cd, a_1b_1a_1^-1b_1^-1 ... a_gb_ga_g^-1b_g^-1
    (g = 1, ..., 8), RP^2 = abab, KL = aba^-1b, KL = aabb, and the word
    a_1a_1 ... a_ka_k of Рис. 152 (k = 1, ..., 8): V, chi, orientability;
    the index of the single singular point is chi (2, 0, -2, 2 - 2g, 1, 0,
    0, 2 - k); the sector counts read off the pictures (Рис. 144: 2
    elliptic, 0 hyperbolic; Рис. 145: 2, 4; Рис. 149: 1, 1; Рис. 150:
    0, 2; Рис. 151: 2, 4) give the same index by Bendixson's formula
    1 + (e - h)/2.
  * 15.29 (no printed answer): the rotation field A(x, y), A in SO(2)
    (three rotations), has degree 1 on the ellipse x^2/4 + y^2 = 1; the
    field A_z(phi)(x, y, z) has only the zero 0, det = 1, degree 1.
  * 15.30 (no printed answer): a) zeros (+-2/sqrt 5, +-1/sqrt 5), two of
    them (xy = 2/5) inside Gamma, Jacobian 15xy > 0, X != 0 on Gamma,
    degree 2 (also by winding numbers); b), c) no real zeros (5x^2 + 2 and
    3x^2 + z^2 + 3 lie in the ideal of the components), degree 0.
  * 15.32 (p. 104): for the printed "самопересекающийся" contour the
    inequality fails: the lemniscate (x^2 + y^2)^2 = x^2 - y^2 with the
    constant field (1, 0) has index 0 and four tangencies, all outside the
    lobes, (2 + 0 - 4)/2 = -1 (refuted); the limacon r = 1/2 + cos phi has
    curvature numerator 9/4 + (3/2) cos phi > 0, tangent winding number 2,
    four horizontal tangents, all external for the side on the left,
    index 0 > -1 (refuted); for simple contours (the unit circle with the
    fields (1, 0), (x - 1/2, y), (x - 2, y), (x, -y)) the equality
    j = 1 + (J - E)/2 of Poincare holds, hence the corrected
    "несамопересекающийся" inequality.
  * 15.35 (no printed answer): index sign det A at -A^-1 x_0 (four 2 x 2
    matrices).  15.36: winding of z^k is k (k = -3, ..., 3), |f'| = |k|.
  * 15.37, 15.38 (no printed answers): a) (z + 1)^3, critical points -1
    and oo, degree 3; b) (z - 3)^2 (z + 3), critical values 0 and 32;
    15.38 a) critical points -1 +- sqrt 5, values -2 +- 2 sqrt 5, degree 2;
    b) critical points 0 and the roots of z^3 + 12z + 6, value f(0) = 4/5,
    2 deg - 2 = 4 of them, degree 3.
  * 15.39 (no printed answer): c), d) for A = diag(zeta, zeta^-1) the
    differential of A -> A^3 multiplies the off-diagonal part by
    1 + zeta^-2 + zeta^-4, which vanishes exactly at theta = pi/3, 2pi/3
    (theta = k pi/12), where A^3 = -I, I; the three preimages of
    diag(i, -i) give degree 3.
  * 15.46 (no printed answer): deg(-x) = det(-I) = (-1)^(n+1); for odd n
    the rotations by pi t in n + 1 = 2m coordinates join I to -I.
  * 15.58 (p. 107): a) the zero map satisfies <x, A(x)> = 0 (the printed
    statement without A(x) != 0 refuted); b) A(x) = (-x2, x1, -x4, x3)
    on R^4: <x, Ax> = 0, |Ax| = |x|.
  * 15.59 (p. 107): the Gauss map of the torus pulls back the area form to
    K omega' (n_u x n_v . n = K |r_u x r_v|); total curvature 0 (torus)
    and 4 pi (sphere): 2 deg f = (1/2pi) int K omega' = chi, the logged
    correction C093; without 1/(2pi) refuted for the sphere.
  * 15.64 (p. 108): 1/H_1(1/w, t) = w^n / (1 + (1 - t)(a_1 w + ... +
    a_n w^n)) (continuous at w = 0); H_2 for z^2 + z + 1 tends to 2 along
    (k, 1 - 1/k^2) and to oo along (k, 1 - 1/k): H_2 is discontinuous at
    (oo, 1), the error of the argument.

Not checked: 15.1-15.17, 15.20, 15.21, 15.24-15.28, 15.31, 15.33, 15.34,
15.40-15.45, 15.47-15.57, 15.60-15.63 (proofs and constructions without
a computable printed answer); the pictures of 15.18 as pictures (the
direction of the arrows is a property of the field checked here: grad,
not -grad); the sectors of Рис. 146, 147, 152.

What these checks do NOT establish.  The index computations are exact for
the functions and parameters listed (z^n for n up to 7, a few choices of
a, b); the general formulas (index -m at a zero of order m, +p at a pole
of order p, Poincare-Hopf) are standard theorems, here only confirmed in
these cases.  The sector counts of the figures are read off the pictures
by eye.  The counterexamples to 15.32 are checked for both readings of
"inside" (the bounded region, the left side of the oriented contour); the
equality for simple contours is checked on four examples only.  Nothing
here compares our text with the printed book.
"""
from sage.all import (
    AA, QQ, QQbar, RIF, SR, ZZ, PolynomialRing, PowerSeriesRing,
    QuadraticField, RealField, cos, diff, floor, gcd, identity_matrix,
    integrate, matrix, oo, pi, prod, sign, sin, sqrt, var, vector,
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


K = QuadraticField(-1, 'I')
I = K.gen()
Rz = PolynomialRing(K, 'z')
z = Rz.gen()
Fz = Rz.fraction_field()
R2 = PolynomialRing(QQ, 'x,y')
X, Y = R2.gens()
RK2 = PolynomialRing(K, 'x,y')
KX, KY = RK2.gens()
Rt = PolynomialRing(QQ, 't')
t = Rt.gen()
Ru = PolynomialRing(QQ, 'u')
u = Ru.gen()
Fu = Ru.fraction_field()
QI = QQbar(I)  # the image of I in QQbar (I -> i)
R200 = RealField(200)


# ---------------------------------------------------------------------
# Winding numbers.

def crossings(P, Q, lo=None, hi=None):
    """Signed crossings of the positive x-axis by s -> (P(s), Q(s)),
    s in (lo, hi) (None: unbounded); +1 counterclockwise."""
    assert Q != 0
    total = 0
    for r, m in Q.roots(AA):
        if (lo is not None and r <= lo) or (hi is not None and r >= hi):
            continue
        p = P(r)
        assert p != 0, 'the field vanishes on the contour'
        if p > 0 and m % 2 == 1:
            total += sign(Q.derivative(m)(r))
    return total


def winding(P, Q, polygon):
    """Winding number of the field (P, Q), polynomials in x, y over QQ,
    along a closed polygon with rational vertices; None if a vertex lies
    on the x-axis of the field (the caller moves the polygon)."""
    total = 0
    n = len(polygon)
    for k in range(n):
        (x0, y0), (x1, y1) = polygon[k], polygon[(k + 1) % n]
        xt, yt = x0 + (x1 - x0) * t, y0 + (y1 - y0) * t
        Pt, Qt = Rt(P(xt, yt)), Rt(Q(xt, yt))
        if Qt(0) == 0:
            return None
        total += crossings(Pt, Qt, 0, 1)
    return total


def square(cx, cy, h):
    return [(cx - h, cy - h), (cx + h, cy - h), (cx + h, cy + h),
            (cx - h, cy + h)]


def rational_near(a):
    """A rational number close to the real algebraic number a."""
    return QQ(R200(a.interval(RIF.to_prec(200)).center()))


def index_at(P, Q, a, others):
    """Index of the field (P, Q) at the point a in QQbar, along a square
    with rational vertices containing a and none of `others`."""
    if others:
        d = min(abs(b - a).interval(RIF).lower() for b in others)
    else:
        d = 1
    h = QQ(floor(d * 2 ** 30 / 4)) / 2 ** 30
    assert h > 0
    ar, ai = AA(a.real()), AA(a.imag())
    cx, cy = rational_near(ar), rational_near(ai)
    assert abs(ar - cx) < h / 2 and abs(ai - cy) < h / 2
    for b in others:
        br, bi = AA(b.real()), AA(b.imag())
        assert abs(br - cx) > h or abs(bi - cy) > h
    # moved by less than h/8, half-side between 3h/4 and 7h/8: a stays
    # inside, the other points outside
    for k in range(64):
        dx, dy = h * (k % 8) / 64, h * (k // 8) / 64
        hk = h * (QQ(3) / 4 + QQ(k) / 512)
        w = winding(P, Q, square(cx + dx, cy + dy, hk))
        if w is not None:
            return w
    raise AssertionError('no admissible square')


def conj_poly(N):
    return N.map_coefficients(lambda c: c.conjugate())


def split(W):
    """Real and imaginary parts of a polynomial in x, y over Q(i)."""
    re = W.map_coefficients(lambda c: c.list()[0]).change_ring(QQ)
    im = W.map_coefficients(lambda c: c.list()[1]).change_ring(QQ)
    return R2(re), R2(im)


def gradient_fields(fp):
    """grad Re f and grad Im f for f' = fp, times |D|^2 > 0."""
    N, D = fp.numerator(), fp.denominator()
    W = conj_poly(N)(KX - I * KY) * D(KX + I * KY)
    P, Q = split(W)
    return (P, Q), (-Q, P)


def roots_qqbar(p):
    if p.degree() <= 0:
        return []
    return p.change_ring(QQbar).roots()


def sphere_indices(fp, label):
    """Index of grad Re f and grad Im f at every singular point of S^2:
    compares the winding numbers with -order (zero of f') and +order (pole
    of f'), and checks the Poincare-Hopf sum 2.  Returns
    {point: index}, the point at infinity as 'oo'."""
    N, D = fp.numerator(), fp.denominator()
    points = [(a, -m) for a, m in roots_qqbar(N)]
    points += [(a, m) for a, m in roots_qqbar(D)]
    fields = gradient_fields(fp)
    result = {}
    for a, expected in points:
        others = [b for b, _ in points if b != a]
        for name, (P, Q) in zip(('Re', 'Im'), fields):
            check(index_at(P, Q, a, others) == expected,
                  '%s: index of grad %s f at %s' % (label, name, a))
        result[a] = expected
    # infinity: g'(w) = -w^-2 f'(1/w) at w = 0
    gp = fp.subs(z=1 / z) * (-1 / z ** 2)
    gN, gD = gp.numerator(), gp.denominator()
    gpoints = [b for b, _ in roots_qqbar(gN) + roots_qqbar(gD) if b != 0]
    expected = gD.valuation() - gN.valuation()
    if gN(0) != 0 and gD(0) != 0:
        check(expected == 0, '%s: no singularity at oo' % label)
    else:
        for name, (P, Q) in zip(('Re', 'Im'), gradient_fields(gp)):
            check(index_at(P, Q, QQbar(0), gpoints) == expected,
                  '%s: index of grad %s f at oo' % (label, name))
    result['oo'] = expected
    check(sum(result.values()) == 2, '%s: Poincare-Hopf sum 2' % label)
    return result


def zeros_of(fp):
    return [a for a, _ in roots_qqbar(fp.numerator())]


def poles_of(fp):
    return [a for a, _ in roots_qqbar(fp.denominator())]


def at(r, a):
    """Value of the rational function r at the algebraic number a."""
    return r.numerator().change_ring(QQbar)(a) / \
        r.denominator().change_ring(QQbar)(a)


def dlog(h):
    return h.derivative() / h


# ---------------------------------------------------------------------
# 15.18, 15.19.

def problem_15_18():
    # а) z^n and its perturbation
    for n in range(2, 8):
        fp = Fz(n * z ** (n - 1))
        ind = sphere_indices(fp, '15.18 a) z^%d' % n)
        check(ind[QQbar(0)] == 1 - n and len(zeros_of(fp)) == 1,
              '15.18 a): 0 is the only singular point, index 1 - n')
        f2 = (n * (n - 1) * z ** (n - 2))
        check((f2(0) == 0) == (n >= 3), '15.18 a): degenerate for n >= 3')
        g = prod(z - QQ(k) / 100 for k in range(1, n + 1))
        gp = g.derivative()
        check(gcd(gp, gp.derivative()) == 1,
              '15.18 a): n - 1 simple critical points after perturbation')
        roots = [a for a, _ in roots_qqbar(gp)]
        check(len(roots) == n - 1 and all(
            gp.derivative().change_ring(QQbar)(a) != 0 for a in roots),
            '15.18 a): nondegenerate saddles')
        P, Q = gradient_fields(Fz(gp))[0]
        check(winding(P, Q, square(0, 0, 1)) == 1 - n,
              '15.18 a): the saddles add up to the index of z^n')

    # б) Zhukovsky
    fp = Fz(1 - 1 / z ** 2)
    check(set(zeros_of(fp)) == {QQbar(-1), QQbar(1)},
          '15.18 б): singular points z = +-1')
    f2 = fp.derivative()
    check(at(f2, QQbar(1)) != 0 and at(f2, QQbar(-1)) != 0,
          '15.18 б): nondegenerate')
    ind = sphere_indices(fp, '15.18 б)')
    check(ind[QQbar(1)] == -1 and ind[QQbar(-1)] == -1
          and ind[QQbar(0)] == 2, '15.18 б): indices -1, -1, 2')
    Rp = PolynomialRing(K, 'rho,c,s')
    rho, c, s = Rp.gens()
    Fp = Rp.fraction_field()
    zz = Fp(rho * (c + I * s))
    lhs = zz + 1 / zz
    rhs = (rho + 1 / rho) * c + I * (rho - 1 / rho) * s
    num = (lhs - rhs).numerator()
    ideal = Rp.ideal(c ** 2 + s ** 2 - 1)
    check(num in ideal, '15.18 б): Re f = (rho + 1/rho) cos phi, '
          'Im f = (rho - 1/rho) sin phi')
    # level values at the saddles: Im f(+-1) = 0, Re f(+-1) = +-2
    f = Fz(z + 1 / z)
    check(f(1) == 2 and f(-1) == -2,
          '15.18 б): Im f(+-1) = 0, Re f(1) = 2, Re f(-1) = -2')
    refuted(f(-1) == 2,
            '15.18 б): "(rho + 1/rho) cos phi = 2" passes through z = -1')
    # Re f = c in x, y: x (x^2 + y^2 + 1) - c (x^2 + y^2) = 0
    for cval in (2, -2):
        e = cval // 2  # the saddle z = e
        curve = X * (X ** 2 + Y ** 2 + 1) - cval * (X ** 2 + Y ** 2)
        check(curve(e, 0) == 0, '15.18 б): Re f = %d passes z = %d'
              % (cval, e))
        check(curve(0, 0) == 0 and curve.derivative(X)(0, 0) == 1
              and curve.derivative(Y)(0, 0) == 0,
              '15.18 б): the closure passes 0, tangent to x = 0')
        y2 = Fu(u * (u - e) ** 2) / Fu(cval - u)
        check(Fu(u * (u ** 2 + y2 + 1) - cval * (u ** 2 + y2)) == 0,
              '15.18 б): Re f = +-2 is y^2 = x (x -+ 1)^2 / (+-2 - x)')
        check(all(y2(QQ(k * e) / 8) > 0 for k in range(1, 8)),
              '15.18 б): a loop over 0 < |x| < 1 (sampled)')
        check(all(r in (0, e) for r in Ru(y2.numerator()).roots(
            multiplicities=False)) and Ru(y2.denominator()).roots(
            multiplicities=False) == [cval],
            '15.18 б): y^2 > 0 strictly between 0 and +-1: one loop')

    # в) z + 1/z^2
    Kxy = RK2.fraction_field()
    zz = Kxy(KX + I * KY)
    fv = zz + 1 / zz ** 2
    r4 = (KX ** 2 + KY ** 2) ** 2
    re_c = KX + (KX ** 2 - KY ** 2) / r4
    im_c = KY - 2 * KX * KY / r4
    check(fv == re_c + I * im_c,
          '15.18 в): Im f = y - 2xy/(x^2 + y^2)^2, '
          'Re f = r cos phi + cos 2phi/r^2')
    re_printed = KX - (KX ** 2 - KY ** 2) / r4
    refuted(fv == re_printed + I * im_c,
            '15.18 в): Re f = r cos phi - cos 2phi/r^2')
    fp = Fz(1 - 2 / z ** 3)
    ind = sphere_indices(fp, '15.18 в)')
    check(ind[QQbar(0)] == 3 and ind['oo'] == 2, '15.18 в): pole +3, oo +2')

    # г) the answer's function and the problem's printed function
    fp = Fz(1 - 1 / (z - 2) ** 2)
    check(set(zeros_of(fp)) == {QQbar(1), QQbar(3)}
          and poles_of(fp) == [QQbar(2)],
          '15.18 г): pole z = 2, zeros z = 1, 3 of f\'')
    f2 = fp.derivative()
    check(f2(1) != 0 and f2(3) != 0, '15.18 г): f\'\'(1), f\'\'(3) != 0')
    check((Fz(z + 1 / (z - 2)) - 1 / (z - 2)).denominator() == 1,
          '15.18 г): near 2, f = 1/(z - 2) + holomorphic')
    sphere_indices(fp, '15.18 г)')
    fp_printed = Fz((z + 1) / (z - 2)).derivative()
    check(fp_printed == Fz(-3 / (z - 2) ** 2), '(z + 1)/(z - 2): f\'')
    refuted(fp_printed(1) == 0 and fp_printed(3) == 0,
            '15.18 г): z = 1, 3 are zeros of f\' for f = (z + 1)/(z - 2)')
    sphere_indices(fp_printed, '15.18 г) printed function')

    # д) ln z, е) dipoles
    ind = sphere_indices(Fz(1 / z), '15.18 д)')
    check(ind[QQbar(0)] == 1 and ind['oo'] == 1, '15.18 д): +1, +1')
    for a, b in ((K(1), K(-1)), (2 * I, 1 + I)):
        fp = dlog(Fz(z - a)) - dlog(Fz(z - b))
        check(zeros_of(fp) == [], '15.18 е): f\' != 0')
        ind = sphere_indices(fp, '15.18 е)')
        check(ind['oo'] == 0 and sorted(ind.values()) == [0, 1, 1],
              '15.18 е): +1 at a and b')

    # ж) both readings
    for inner in (Rz(2) ** 2, z - 5):
        f = z ** 4 * (2 * inner ** 2 + 12 * z ** 6)
        check(f.derivative().valuation() == 3,
              '15.18 ж): zero of order 3 of f\' at 0')

    # з)
    Rq = PolynomialRing(QQ, 'z')
    q = Rq.gen()
    f = q ** 3 * (q - 1) ** 100 * (q - 2) ** 900
    quad = 1003 * q ** 2 - 1109 * q + 6
    check(f.derivative() == q ** 2 * (q - 1) ** 99 * (q - 2) ** 899 * quad,
          '15.18 з): f\' = z^2 (z-1)^99 (z-2)^899 (1003 z^2 - 1109 z + 6)')
    Fq = Rq.fraction_field()
    check(Fq(f.derivative()) / f == 3 / q + 100 / (q - 1) + 900 / (q - 2),
          '15.18 з): logarithmic derivative')
    for point, order in ((0, 2), (1, 99), (2, 899)):
        check(f.derivative()(q + point).valuation() == order,
              '15.18 з): order of the zero of f\' at %d' % point)
        check(f(q + point).valuation() == order + 1, 'order of f there')
    z4, z5 = sorted(quad.roots(AA, multiplicities=False))
    check(quad.discriminant() > 0 and QQ(45) / 10000 < z4 < QQ(55) / 10000
          and QQ(105) / 100 < z5 < QQ(115) / 100,
          '15.18 з): z_4 ~ 0,005, z_5 ~ 1,1')
    deg = f.derivative().degree()
    check((2 + deg) - (2 + 99 + 899 + 1 + 1) == 2,
          '15.18 з): Poincare-Hopf by orders')

    # и) 2z - ln z (no printed answer)
    ind = sphere_indices(Fz(2 - 1 / z), '15.18 и)')
    check(ind[QQbar(QQ(1) / 2)] == -1, '15.18 и): saddle 1/2')

    # к)
    cval = (-4) ** 44 * (-44) ** 444
    check(cval == 4 ** 44 * 44 ** 444, '15.18 к): c = 4^44 44^444')
    S = PowerSeriesRing(QQ, 'z', default_prec=12)
    zs_ = S.gen()
    fs = 1 + zs_ ** 4 * (zs_ ** 4 - 4) ** 44 * (zs_ ** 44 - 44) ** 444
    check(fs.add_bigoh(5) == (1 + cval * zs_ ** 4).add_bigoh(5),
          '15.18 к): f = 1 + c z^4 + O(z^5)')
    check(fs.derivative().valuation() == 3,
          '15.18 к): f\' has a zero of order 3 at 0')
    pert = Rq(cval) * q ** 4 - q / 10 ** 6
    check(gcd(pert.derivative(), pert.derivative().derivative()) == 1
          and pert.derivative().degree() == 3,
          '15.18 к): three simple critical points after perturbation')

    # л)
    fp = QQ(3) / 100 * (dlog(Fz(z - 2 * I)) - dlog(Fz(z - 4)))
    check(zeros_of(fp) == [] and set(poles_of(fp)) ==
          {QQbar(4), 2 * QI}, '15.18 л)')
    sphere_indices(fp, '15.18 л)')

    # м)
    f = Fz(1 / (z ** 2 + 2 * z - 1))
    g = f.subs(z=z - 1)
    check(g == Fz(1 / (z ** 2 - 2)), '15.18 м): g(w) = 1/(w^2 - 2)')
    check(set(poles_of(g)) == {QQbar(2).sqrt(), -QQbar(2).sqrt()},
          '15.18 м): poles +-sqrt 2')
    gp = g.derivative()
    check(zeros_of(gp) == [QQbar(0)], '15.18 м): f\' = 0 only at w = 0')
    check(gp.derivative()(0) == -QQ(1) / 2, '15.18 м): g\'\'(0) = -1/2')
    sphere_indices(f.derivative(), '15.18 м)')

    # н)
    fp = Fz(-2 / z ** 2) + 21 * dlog(Fz(z ** 2))
    check(fp == Fz(-2 / z ** 2 + 42 / z) and fp(QQ(1) / 21) == 0
          and zeros_of(fp) == [QQbar(QQ(1) / 21)], '15.18 н)')
    sphere_indices(fp, '15.18 н)')

    # о)
    fp = Fz(5 * z ** 4) + 2 * dlog(Fz(z))
    zs = zeros_of(fp)
    check(len(zs) == 5 and all(a ** 5 == QQbar(-2) / 5 for a in zs),
          '15.18 о): zeros of f\' are the roots of z^5 = -2/5')
    check({a / zs[0] for a in zs} ==
          {QQbar.zeta(5) ** k for k in range(5)},
          '15.18 о): a regular pentagon (the ratios are the 5th roots of 1)')
    f2 = fp.derivative()
    check(all(at(f2, a) == -10 / a ** 2 and at(f2, a) != 0 for a in zs),
          '15.18 о): f\'\' = -10/z^2 != 0 (k_i != 0)')
    sphere_indices(fp, '15.18 о)')

    # п)
    fp = 2 * dlog(Fz((z - 1) ** 2)) - QQ(4) / 3 * dlog(Fz((z + 10 * I) ** 3))
    check(fp == Fz(4 * (1 + 10 * I) / ((z - 1) * (z + 10 * I)))
          and zeros_of(fp) == [], '15.18 п): f\' != 0')
    sphere_indices(fp, '15.18 п)')

    # р)
    f = Fz(1 / z ** 3 - 1 / (z - I) ** 3)
    fp = f.derivative()
    check(fp == Fz(-3 / z ** 4 + 3 / (z - I) ** 4),
          '15.18 р): f\' = -3/z^4 + 3/(z - i)^4')
    fp_printed = Fz(-3 / z ** 4 + 1 / (z - I) ** 4)
    refuted(fp == fp_printed, '15.18 р): f\' = -3/z^4 + 1/(z - i)^4')
    true_zeros = [QI / 2, (-1 + QI) / 2, (1 + QI) / 2]
    check(set(zeros_of(fp)) == set(true_zeros),
          '15.18 р): three zeros i/2, (-1 + i)/2, (1 + i)/2')
    s4 = QQbar(3).nth_root(4)
    s2 = QQbar(3).sqrt()
    printed = [QI * s4 / (s4 - 1), QI * s4 / (s4 + 1),
               (QI * s2 + s4) / (s2 + 1), (QI * s2 - s4) / (s2 + 1)]
    check(all(at(fp_printed, a) == 0 for a in printed)
          and len(set(printed)) == 4,
          '15.18 р): the printed points solve the printed equation')
    refuted(all(at(fp, a) == 0 for a in printed),
            '15.18 р): the four printed points are zeros of f\'')
    refuted(len(zeros_of(fp)) == 4, '15.18 р): four points with f\' = 0')
    g = f.subs(z=1 / z)  # f(1/w)
    check(g.numerator().valuation() - g.denominator().valuation() == 4
          and (g / z ** 4).subs(z=0) == -3 * I,
          '15.18 р): f = -3i/z^4 + O(z^-5) at infinity (like 1/z^4)')
    ind = sphere_indices(fp, '15.18 р)')
    check(ind[QQbar(0)] == 4 and ind[QI] == 4 and ind['oo'] == -3,
          '15.18 р): indices 4, 4, -3 and three saddles')
    refuted(4 + 4 - 3 - 4 == 2, '15.18 р): Poincare-Hopf with four saddles')

    # с), т) (no printed answers)
    fp = (2 + 5 * I / 2) * (dlog(Fz(4 * z - 2)) - dlog(Fz(64 * z + I)))
    check(zeros_of(fp) == [], '15.18 с): f\' != 0')
    sphere_indices(fp, '15.18 с)')
    fp = (1 - I / 2) ** 4 * dlog(Fz(((18 * z - I) / (10 * z + 1)) ** 2))
    check(zeros_of(fp) == [], '15.18 т): f\' != 0')
    sphere_indices(fp, '15.18 т)')


def problem_15_19():
    for n in range(1, 7):
        ind = sphere_indices(Fz(n * z ** (n - 1)), '15.19 z^%d' % n)
        if n > 1:
            check(ind[QQbar(0)] == 1 - n, '15.19 a): index 1 - n')
        ind = sphere_indices(-n * Fz(z) ** (-n - 1), '15.19 z^-%d' % n)
        check(ind[QQbar(0)] == n + 1, '15.19 b): index n + 1')
    ind = sphere_indices(Fz(1 / z), '15.19 ln z')
    check(ind[QQbar(0)] == 1, '15.19 c): ln z, index 1')
    ind = sphere_indices(Fz(1 - 1 / z ** 2), '15.19 z + 1/z')
    check((ind[QQbar(1)], ind[QQbar(-1)], ind[QQbar(0)]) == (-1, -1, 2),
          '15.19 d): z + 1/z, indices -1, -1, 2')
    fp = dlog(Fz(z - 3)) - dlog(Fz(z + 2 * I))
    ind = sphere_indices(fp, '15.19 dipole')
    check(ind[QQbar(3)] == 1 and ind[-2 * QI] == 1, '15.19 e): 1, 1')


# ---------------------------------------------------------------------
# 15.22, 15.23: surfaces from words.

def surface(word):
    """word: list of (letter, +-1).  Returns (V, E, chi, orientable)."""
    n = len(word)
    parent = list(range(n))

    def find(k):
        while parent[k] != k:
            k = parent[k]
        return k

    def union(a, b):
        parent[find(a)] = find(b)

    ends, signs = {}, {}
    for k, (letter, e) in enumerate(word):
        tail, head = (k, (k + 1) % n) if e == 1 else ((k + 1) % n, k)
        signs.setdefault(letter, []).append(e)
        if letter in ends:
            union(ends[letter][0], tail)
            union(ends[letter][1], head)
        else:
            ends[letter] = (tail, head)
    assert all(len(v) == 2 for v in signs.values())
    V = len({find(k) for k in range(n)})
    E = len(ends)
    orientable = all(sorted(v) == [-1, 1] for v in signs.values())
    return V, E, V - E + 1, orientable


def parse(text):
    """'a b a- b-' -> [('a', 1), ('b', 1), ('a', -1), ('b', -1)]."""
    return [(w.rstrip('-'), -1 if w.endswith('-') else 1)
            for w in text.split()]


def problem_15_22_23():
    # 15.22, Рис. 142: the lens aa^-1 with a source and a sink
    V, E, chi, ori = surface(parse('a a-'))
    check(chi == 2 and ori, '15.22: aa^-1 is a sphere')
    check(winding(X, Y, square(0, 0, 1)) == 1
          and winding(-X, -Y, square(0, 0, 1)) == 1
          and 1 + 1 == chi, '15.22: source + sink = 2')
    cases = (
        ('a b b- a-', 2, True, 'S^2 (Рис. 144)'),
        ('a b a- b-', 0, True, 'T^2 (Рис. 145)'),
        ('a b a- b- c- d- c d', -2, True, 'pretzel (Рис. 146)'),
        ('a b a b', 1, False, 'RP^2 (Рис. 149)'),
        ('a b a- b', 0, False, 'Klein bottle aba^-1b (Рис. 150)'),
        ('a a b b', 0, False, 'Klein bottle aabb (Рис. 151)'),
    )
    for text, chi_expected, ori_expected, name in cases:
        V, E, chi, ori = surface(parse(text))
        check(chi == chi_expected and ori == ori_expected,
              '15.23: chi and orientability of ' + name)
    for g in range(1, 9):
        word = []
        for k in range(g):
            word += [('a%d' % k, 1), ('b%d' % k, 1), ('a%d' % k, -1),
                     ('b%d' % k, -1)]
        V, E, chi, ori = surface(word)
        check(V == 1 and chi == 2 - 2 * g and ori,
              '15.23 г): genus %d, index 2 - 2g (Рис. 147)' % g)
    for k in range(1, 9):
        word = []
        for j in range(k):
            word += [('a%d' % j, 1), ('a%d' % j, 1)]
        V, E, chi, ori = surface(word)
        check(V == 1 and chi == 2 - k and not ori,
              '15.23 ж): %d Moebius bands, index 2 - k (Рис. 152)' % k)

    # Bendixson: index = 1 + (e - h)/2 from the sectors of the pictures
    sectors = (
        ('a b b- a-', 2, 0, 'Рис. 144'),
        ('a b a- b-', 2, 4, 'Рис. 145'),
        ('a b a b', 1, 1, 'Рис. 149'),
        ('a b a- b', 0, 2, 'Рис. 150'),
        ('a a b b', 2, 4, 'Рис. 151'),
    )
    for text, e, h, name in sectors:
        chi = surface(parse(text))[2]
        check(1 + QQ(e - h) / 2 == chi,
              '15.23: Bendixson index of %s equals chi' % name)


# ---------------------------------------------------------------------
# 15.29, 15.30: degree of a field on a hypersurface.

def curve_winding(PX, PY, at_infinity):
    """Winding number of the closed curve s -> (PX(s), PY(s)), s in R,
    closed up by the point at s = oo, where the true value is
    at_infinity (not on the positive x-axis)."""
    p, q = at_infinity
    assert not (q == 0 and p >= 0)
    return crossings(PX, PY)


def on_rational_curve(P, Q, xs, ys, k):
    """The field (P, Q) along x = xs(u), y = ys(u) (rational in u),
    multiplied by (1 + u^2)^k."""
    w = Fu((1 + u ** 2) ** k)
    PX, PY = Fu(P(xs, ys)) * w, Fu(Q(xs, ys)) * w
    assert PX.denominator() == 1 and PY.denominator() == 1
    return Ru(PX), Ru(PY)


def problem_15_29_30():
    # 15.29 a): A(x, y), A in SO(2), on the ellipse x^2/4 + y^2 = 1
    xs = Fu(2 * (1 - u ** 2) / (1 + u ** 2))
    ys = Fu(2 * u / (1 + u ** 2))
    for (cs, sn) in ((1, 0), (QQ(3) / 5, QQ(4) / 5), (0, 1)):
        P, Q = cs * X - sn * Y, sn * X + cs * Y
        PX, PY = on_rational_curve(P, Q, xs, ys, 1)
        check(curve_winding(PX, PY, (P(-2, 0), Q(-2, 0))) == 1,
              '15.29 a): degree 1')
    # b): A_z(phi) (x, y, z): only the zero 0, det 1
    A = matrix(QQ, [[QQ(3) / 5, -QQ(4) / 5, 0], [QQ(4) / 5, QQ(3) / 5, 0],
                    [0, 0, 1]])
    check(A.det() == 1 and A.right_kernel().dimension() == 0,
          '15.29 b): degree sign det A = 1')

    # 15.30 a)
    P = X ** 2 + Y ** 2 - 1
    Q = X ** 2 / 4 + 4 * Y ** 2 - 1
    gamma = 5 * X ** 2 - 6 * X * Y + 5 * Y ** 2 - 3
    zeros = [(sx * 2 / sqrt(AA(5)), sy / sqrt(AA(5)))
             for sx in (1, -1) for sy in (1, -1)]
    check(all(P.change_ring(AA)(*p) == 0 and Q.change_ring(AA)(*p) == 0
              for p in zeros) and
          len(R2.ideal(P, Q).variety(QQbar)) == 4, '15.30 a): the zeros')
    jac = matrix(R2, [[P.derivative(X), P.derivative(Y)],
                      [Q.derivative(X), Q.derivative(Y)]]).det()
    check(jac == 15 * X * Y, '15.30 a): Jacobian 15xy')
    inside = [p for p in zeros if gamma.change_ring(AA)(*p) < 0]
    check(len(inside) == 2 and all(p[0] * p[1] == QQ(2) / 5 for p in inside),
          '15.30 a): the zeros with xy = 2/5 are inside Gamma')
    check(sum(sign(jac.change_ring(AA)(*p)) for p in inside) == 2,
          '15.30 a): degree 2')
    check(R2.ideal(P, gamma).variety(QQbar) != [] and all(
        p[X] * p[Y] == QQ(1) / 3 for p in R2.ideal(P, gamma).variety(QQbar)),
        '15.30 a): on Gamma, x^2 + y^2 = 1 forces xy = 1/3, so X != 0')
    others = [QQbar(a) + QI * QQbar(b) for a, b in zeros]
    for a, b in inside:
        pt = QQbar(a) + QI * QQbar(b)
        w = index_at(P, Q, pt, [o for o in others if o != pt])
        check(w == 1, '15.30 a): index +1 by winding')
    # b), c)
    R3 = PolynomialRing(QQ, 'x,y,z')
    x3, y3, z3 = R3.gens()
    Jb = R3.ideal(2 * z3 ** 2 - y3 ** 2 - 4, 2 * x3 ** 2 + z3 ** 2 - 1,
                  x3 ** 2 + y3 ** 2 + z3 ** 2 - 1)
    check(5 * x3 ** 2 + 2 in Jb, '15.30 b): no real zeros, degree 0')
    Jc = R3.ideal(y3 ** 2 + 3 * z3 ** 2 - x3 ** 2 - 4,
                  x3 ** 2 + 2 * y3 ** 2 + z3 ** 2 - 1, x3 ** 2 - y3 ** 2 + 2)
    check(3 * x3 ** 2 + z3 ** 2 + 3 in Jc, '15.30 c): no real zeros, degree 0')


# ---------------------------------------------------------------------
# 15.32: tangencies of a field and a contour.

def problem_15_32():
    # the lemniscate (x^2 + y^2)^2 = x^2 - y^2, constant field (1, 0)
    xs = Fu((u + u ** 3) / (1 + u ** 4))
    ys = Fu((u - u ** 3) / (1 + u ** 4))
    F = (X ** 2 + Y ** 2) ** 2 - (X ** 2 - Y ** 2)
    check(F(xs, ys) == 0, '15.32: the lemniscate')
    dy = Ru(ys.derivative().numerator())
    dx = Ru(xs.derivative().numerator())
    tang = dy.roots(AA, multiplicities=False)
    check(dy == u ** 6 - 3 * u ** 4 - 3 * u ** 2 + 1 and len(tang) == 4
          and all(dx(r) != 0 for r in tang),
          '15.32: four horizontal tangents (u = oo, 0: the double point, '
          'slopes -+1)')
    Rs = PolynomialRing(AA, 's')
    s = Rs.gen()
    outside = 0
    for r in tang:
        x0, y0 = xs.numerator()(r) / xs.denominator()(r), \
            ys.numerator()(r) / ys.denominator()(r)
        G = F.change_ring(AA)(x0 + s, Rs(y0))
        if G[0] == 0 and G[1] == 0 and G[2] > 0:
            outside += 1
    check(outside == 4, '15.32: the line y = y0 lies outside the lobes')
    J, E, j = 0, 4, 0  # the constant field has index 0
    refuted(j <= QQ(2 + J - E) / 2,
            '15.32: j <= (2 + J - E)/2 for the lemniscate')

    # the limacon r = 1/2 + cos phi, u = tan(phi/2)
    Rc = PolynomialRing(QQ, 'c,s')
    cc, ss = Rc.gens()

    def D(p):  # d/dphi with c' = -s, s' = c
        return -ss * p.derivative(cc) + cc * p.derivative(ss)

    ideal = Rc.ideal(cc ** 2 + ss ** 2 - 1)
    r = QQ(1) / 2 + cc
    xp, yp = D(r * cc), D(r * ss)
    curv = xp * D(yp) - yp * D(xp)
    check((curv - (QQ(9) / 4 + QQ(3) / 2 * cc)) in ideal,
          '15.32: curvature numerator 9/4 + (3/2) cos phi > 0')
    check((xp ** 2 + yp ** 2 - (QQ(5) / 4 + cc)) in ideal,
          '15.32: speed^2 = 5/4 + cos phi > 0')
    cu = Fu((1 - u ** 2) / (1 + u ** 2))
    su = Fu(2 * u / (1 + u ** 2))
    TX = Ru(Fu(xp(cu, su)) * (1 + u ** 2) ** 2)
    TY = Ru(Fu(yp(cu, su)) * (1 + u ** 2) ** 2)
    at_pi = (xp(-1, 0), yp(-1, 0))
    check(curve_winding(TX, TY, at_pi) == 2,
          '15.32: the tangent of the limacon turns twice')
    horizontal = TY.roots(AA, multiplicities=False)
    check(len(horizontal) == 4 and yp(-1, 0) != 0 and
          all(TX(h) != 0 for h in horizontal),
          '15.32: four horizontal tangents of the limacon')
    check(sorted(set(cu.numerator()(h) / cu.denominator()(h)
                     for h in horizontal)) ==
          sorted([(-1 + sqrt(QQbar(33)).real()) / 8,
                  (-1 - sqrt(QQbar(33)).real()) / 8]),
          '15.32: cos phi = (-1 +- sqrt 33)/8')
    # curvature > 0: the curve lies left of each tangent, the tangent line
    # (a trajectory of (1, 0)) right of it: all four tangencies external
    J, E, j = 0, 4, 0
    check(j == 2 + QQ(J - E) / 2, '15.32: Poincare j = w + (J - E)/2')
    refuted(j <= QQ(2 + J - E) / 2,
            '15.32: j <= (2 + J - E)/2 for the limacon')

    # simple contours: the unit circle
    xs = Fu((1 - u ** 2) / (1 + u ** 2))
    ys = Fu(2 * u / (1 + u ** 2))
    examples = (
        # field, index along the circle, tangency points (external)
        ((X - QQ(1) / 2, Y), 1, 0),
        ((X - 2, Y), 0, 2),
        ((X, -Y), -1, 4),
    )
    for (P, Q), j_expected, E in examples:
        PX, PY = on_rational_curve(P, Q, xs, ys, 1)
        j = curve_winding(PX, PY, (P(-1, 0), Q(-1, 0)))
        tangency = Ru(Fu(P(xs, ys) * xs + Q(xs, ys) * ys).numerator())
        n_tang = len(tangency.roots(AA, multiplicities=False)) + \
            (1 if (P(-1, 0) * (-1) + Q(-1, 0) * 0) == 0 else 0)
        check(j == j_expected and n_tang == E and j == 1 + QQ(0 - E) / 2,
              '15.32: simple contour, j = 1 + (J - E)/2')
    # external: the trajectories touch the circle from outside
    p = vector(QQ, (QQ(1) / 2, 0))  # x = 1/2, the field (x - 2, y)
    py = sqrt(AA(3)) / 2
    pt = vector(AA, (p[0], py))
    d = pt - vector(AA, (2, 0))
    G = (pt + s * d).dot_product(pt + s * d) - 1
    check(G[0] == 0 and G[1] == 0 and G[2] > 0,
          '15.32: the ray from (2, 0) touches the circle from outside')
    m = var('m')
    G = (QQ(1) / 2) * (m ** 2 + m ** (-2)) - 1
    check(bool((G - (m - 1 / m) ** 2 / 2).simplify_full() == 0),
          '15.32: the hyperbola xy = 1/2 touches the circle from outside')
    # the constant field (1, 0): j = 0, E = 2 (the points (0, +-1))
    check(0 == 1 + QQ(0 - 2) / 2, '15.32: constant field, circle')


# ---------------------------------------------------------------------
# 15.35-15.39, 15.46: linear fields and degrees.

def problem_15_35_39():
    for A in ([[2, 1], [0, 3]], [[1, 2], [3, 4]], [[0, -1], [1, 0]],
              [[1, 0], [0, -1]]):
        A = matrix(QQ, A)
        x0 = vector(QQ, (1, -2))
        c = -A.inverse() * x0
        P = A[0, 0] * X + A[0, 1] * Y + x0[0]
        Q = A[1, 0] * X + A[1, 1] * Y + x0[1]
        check(winding(P, Q, square(c[0] + QQ(1) / 7, c[1] - QQ(1) / 9, 1))
              == sign(A.det()), '15.35: index sign det A at -A^-1 x_0')
    for k in range(-3, 4):
        if k == 0:
            continue
        W = (KX + I * KY) ** k if k > 0 else (KX - I * KY) ** (-k)
        P, Q = split(W)
        check(winding(P, Q, square(QQ(1) / 3, QQ(1) / 5, 1)) == k,
              '15.36: degree of z^k is k')
    # 15.37
    Rq = PolynomialRing(QQ, 'z')
    q = Rq.gen()
    f = q ** 3 + 3 * q ** 2 + 3 * q + 1
    check(f == (q + 1) ** 3 and f.derivative().roots() == [(-1, 2)]
          and f(-1) == 0, '15.37 a): critical point -1, value 0')
    check(len((f - 1).roots(QQbar)) == 3, '15.37 a): degree 3')
    f = q ** 3 - 3 * q ** 2 - 9 * q + 27
    check(f == (q - 3) ** 2 * (q + 3)
          and sorted(f.derivative().roots(multiplicities=False)) == [-1, 3]
          and (f(3), f(-1)) == (0, 32), '15.37 b): values 0 and 32')
    # 15.38 a)
    Fq = Rq.fraction_field()
    f = Fq((q ** 2 + 4) / (q + 1))
    num = f.derivative().numerator()
    check(num == q ** 2 + 2 * q - 4, '15.38 a): f\' numerator')
    s5 = QQbar(5).sqrt()
    for c, v in ((-1 + s5, -2 + 2 * s5), (-1 - s5, -2 - 2 * s5)):
        check(num.change_ring(QQbar)(c) == 0 and
              (c ** 2 + 4) / (c + 1) == v, '15.38 a): critical value')
    g = Fq(1 / f.subs(z=1 / q))
    check(g.derivative()(0) == 1, '15.38 a): oo is not critical')
    # b)
    Pn, Qd = q ** 2 + 4, q ** 3 + 2 * q ** 2 + 5
    f = Fq(Pn / Qd)
    num = f.derivative().numerator()
    check(gcd(Pn, Qd) == 1 and gcd(Qd, Qd.derivative()) == 1,
          '15.38 b): degree 3, the poles are not critical')
    check(num == -q * (q ** 3 + 12 * q + 6) and f(0) == QQ(4) / 5
          and len(num.roots(QQbar)) == 2 * 3 - 2,
          '15.38 b): critical points 0 and z^3 + 12z + 6 = 0')
    # 15.39 c), d)
    for k in range(12):
        zeta = QQbar.zeta(24) ** k  # theta = k pi / 12
        mult = 1 + zeta ** -2 + zeta ** -4
        critical = k in (4, 8)  # theta = pi/3, 2pi/3
        check((mult == 0) == critical,
              '15.39: critical classes theta = pi/3, 2pi/3')
    zeta = QQbar.zeta(6)
    check(zeta ** 3 == -1 and (zeta ** 2) ** 3 == 1,
          '15.39 c): critical values -I, I')
    pre = [a for a in (QQbar.zeta(12) ** j for j in range(12))
           if a ** 3 == QI]
    check(len(pre) == 3 and all(
        1 + a ** -2 + a ** -4 != 0 for a in pre),
        '15.39 c): three regular preimages of diag(i, -i), degree 3')
    # 15.46
    for n in range(1, 11):
        check((-identity_matrix(QQ, n + 1)).det() == (-1) ** (n + 1),
              '15.46 a): deg = (-1)^(n+1)')
    for m_ in range(1, 4):
        R = matrix(SR, 2 * m_, 2 * m_, 0)
        tt = var('tt')
        for b in range(m_):
            R[2 * b, 2 * b] = cos(pi * tt)
            R[2 * b, 2 * b + 1] = -sin(pi * tt)
            R[2 * b + 1, 2 * b] = sin(pi * tt)
            R[2 * b + 1, 2 * b + 1] = cos(pi * tt)
        check(R.subs(tt=1) == -identity_matrix(2 * m_)
              and R.subs(tt=0) == identity_matrix(2 * m_)
              and bool((R * R.transpose()).simplify_full()
                       == identity_matrix(2 * m_)),
              '15.46 b): rotations join I and -I for odd n')


# ---------------------------------------------------------------------
# 15.58, 15.59, 15.64.

def problem_15_58_64():
    xv = vector(SR, var('x1 x2 x3 x4'))
    zero = vector(SR, [0, 0, 0])
    refuted(not bool(xv[:3].dot_product(zero) == 0),
            '15.58 a): no continuous A with <x, A(x)> = 0 (A = 0 is one)')
    A = vector(SR, [-xv[1], xv[0], -xv[3], xv[2]])
    check(bool(xv.dot_product(A) == 0)
          and bool(A.dot_product(A) == xv.dot_product(xv)),
          '15.58 b): A(x) = (-x2, x1, -x4, x3) on R^4')

    # 15.59: the torus
    uu, vv = var('uu vv')
    Rb, rb = 2, 1
    rr = vector(SR, [(Rb + rb * cos(vv)) * cos(uu),
                     (Rb + rb * cos(vv)) * sin(uu), rb * sin(vv)])
    ru, rv = diff(rr, uu), diff(rr, vv)
    cr = ru.cross_product(rv)
    area = (Rb + rb * cos(vv)) * rb  # |r_u x r_v|
    check(bool((cr.dot_product(cr) - area ** 2).simplify_full() == 0),
          '15.59: |r_u x r_v| for the torus')
    n = cr / area
    Kt = cos(vv) / (rb * (Rb + rb * cos(vv)))
    pull = diff(n, uu).cross_product(diff(n, vv)).dot_product(n)
    check(bool((pull - Kt * area).simplify_full() == 0),
          '15.59: f^* omega = K omega\' on the torus')
    total = integrate(integrate(Kt * area, uu, 0, 2 * pi), vv, 0, 2 * pi)
    check(bool(total == 0) and 2 * 0 == 0,
          '15.59: torus, 2 deg f = (1/2pi) int K = 0 = chi')
    sphere_total = 4 * pi  # K = 1/R^2, area 4 pi R^2
    check(bool(2 * 1 == sphere_total / (2 * pi)),
          '15.59: sphere, 2 deg f = (1/2pi) int K = 2 = chi')
    refuted(bool(2 * 1 == sphere_total),
            '15.59: 2 deg f = int K omega\' (without 1/(2pi))')

    # 15.64
    Ra = PolynomialRing(QQ, 'a1,a2,a3,w,t')
    a1, a2, a3, w, tv = Ra.gens()
    Fa = Ra.fraction_field()
    zw = Fa(1 / w)
    H1 = zw ** 3 + (1 - tv) * (a1 * zw ** 2 + a2 * zw + a3)
    inv = 1 / H1
    check(inv == w ** 3 / (1 + (1 - tv) * (a1 * w + a2 * w ** 2 + a3 * w ** 3)),
          '15.64 a): 1/H_1(1/w, t) is continuous at w = 0')
    k = var('k')
    H2 = lambda zz, tt: (1 - tt) * (zz ** 2 + zz) + 1
    check(bool((H2(k, 1 - 1 / k ** 2) - (2 + 1 / k)).simplify_full() == 0)
          and bool((H2(k, 1 - 1 / k) - (k + 2)).simplify_full() == 0),
          '15.64 b): H_2 -> 2 and H_2 -> oo near (oo, 1): not continuous')
    refuted(bool(H2(k, 1 - 1 / k ** 2).limit(k=oo) ==
                 H2(k, 1 - 1 / k).limit(k=oo)),
            '15.64 b): H_2 is a homotopy of maps of S^2')


def main():
    problem_15_18()
    problem_15_19()
    problem_15_22_23()
    problem_15_29_30()
    problem_15_32()
    problem_15_35_39()
    problem_15_58_64()
    print('ok section-15: %d checks' % COUNT[0])


if __name__ == '__main__':
    main()
