r"""Exact checks of § 18 "Theory of curves (additional problems)" (Sage).

Run: sage -python checks/sage/section-18.py (plain asserts; do not use -O).
The last line of the output is "ok section-18: N checks".

Book: A. S. Mishchenko, Yu. P. Solov'ev, A. T. Fomenko, Sbornik zadach po
differentsial'noi geometrii i topologii, 2nd ed., Fizmatlit, 2004: § 18,
pp. 122-141 (problems 18.1-18.133), answers pp. 327-335.  Pages are the
printed pages.  The expected values are the book's, written below as
literals read off the printed pages; our Typst source is not parsed.  Where
the book is wrong, the printed reading is kept as a refuted check (function
`refuted`: the printed reading must fail) next to the corrected one.

Conventions.  The torsion is the book's: db/ds = -kappa n, so kappa =
(r', r'', r''')/|r' x r''|^2 in any parameter and k^2 = |r' x r''|^2/|r'|^6;
in the plane k = (r' x r'')/|r'|^3 with r' x r'' = x'y'' - y'x'', n = J v,
J(x, y) = (-y, x), and the centre of curvature is r + (|r'|^2/(r' x r''))
J r'.  An absolute value in a printed curvature or radius is compared
through squares.  cos, sin of a parameter (or of a fixed multiple of it)
are variables c, s modulo c^2 + s^2 = 1, ch, sh modulo ch^2 - sh^2 = 1,
e^t is a variable p with dp/dt = p, square roots are variables w with
w^2 = (radicand); then every identity is one of rational functions over QQ,
tested by reduction of the numerator modulo the ideal.  Formulas of the
Frenet apparatus are checked in a differential field: k, k', k'', ... and
kappa, kappa', ... are independent variables k0, k1, ... and x0, x1, ...;
a vector field is a triple of coefficients in the positively oriented frame
(v, n, b) and d/ds acts by the Frenet formulas (in the plane by v' = k n,
n' = -k v).  For a curve on the unit sphere the frame (e, t, g = e x t)
with e' = w t, t' = w(-e + lambda g), g' = -w lambda t (w the speed,
lambda the geodesic curvature) is used the same way.  Transcendental
relations (logarithms, angles) are checked in the symbolic ring with the
stated assumptions; strict inequalities between explicit constants are
certified by interval arithmetic (RIF).

What is checked (problem numbers; answers on pp. 327-335):

  * 18.1 (answer p. 327): for the epicycloid |r'|^3/|r' x r''| =
    4am(1 + m)|sin(t/2)|/(1 + 2m), for the conchoid (parametrized by y)
    (1 + x'^2)^(3/2)/|x''| = a(y^4 + 2by^3 + a^2b^2)^(3/2)/(y^3|2a^2b - y^3
    - 3by^2)|: the printed answers are radii of curvature, read as
    curvatures they are refuted; the printed "- 2by^3" is refuted.
  * 18.2: а) |cos x|; б) 1/6; в) 2/(a pi) (k = 1/(a|t|)); г) 3/(8a|sin(t/2)|).
    18.3: а), б) (exponent n for the printed k), в) 1/sqrt(1 + (ln a)^2).
    18.4 а) |sin x|/(1 + cos^2 x)^(3/2).  18.5: k = sqrt(1 + sin^2(t/2))/4.
  * 18.6 (answer p. 327): а), б) |r'| = 4a|cos t|, s = 4a sin t, R^2 =
    (16a^2/9) cos^2 t resp. 16a^2 cos^2 t, so s^2 + 9R^2 = 16a^2 resp.
    s^2 + R^2 = 16a^2; в) the tractrix has (ln tg(pi/4 + t/2))' = 1/cos t,
    |r'| = a tg t, R = a tg t, e^(s/a) = 1/cos t, so R^2 + a^2 =
    a^2 e^(2s/a) = a^2 e^(-2s'/a) with the arc s' = -s counted the other
    way; the printed problem "e^(-2s - a)" is refuted at the cusp.
  * 18.7 (no answer): the printed condition says the distance from O to
    the tangent line is a (Lagrange identity).  18.8: the tangent meets
    z = 0 at (cos t, sin t, 0).  18.9: P and Q are the centres of curvature
    at the vertices.  18.10 (p. 327): 9x - 27y - z + 7 = 0.  18.11: the
    plane cx - ay = bc - ad.  18.12: the plane 6x - 8y - z + 3 = 0, the
    normal (-31, -26, 22), the binormal (6, -8, -1).  18.13 (p. 328): the
    end of the segment 4k n lies in y = 1, its osculating plane is y = 1.
    18.14, 18.15 (p. 328): every printed line passes through the point with
    the right direction, every plane through the point with the right
    normal.
  * 18.17 (p. 328): the Frenet expansion gives d ~ (1/6) k kappa s^3 and
    d ~ (1/2) k s^2; the printed (1/2) k^2 s^2 is refuted.  18.18: R =
    (x/2) W^2 and 1/kappa = -(x/2) W^2, W = x^2/a^2 + a^2/(2x^2).  18.19:
    v = C e^(u ctg theta/sqrt(1 + k^2)) meets the generators at theta.
  * 18.20 (pp. 328-329): в) ((kappa/k) v + b)' = (kappa/k)' v; ж) |v/k +
    b/kappa|^2 = 1/k^2 + 1/kappa^2 (the printed sqrt(1/k + 1/kappa)
    refuted) and ((kappa v + k b)/sqrt(k^2 + kappa^2))' = (k'kappa -
    k kappa')(-k v + kappa b)/(k^2 + kappa^2)^(3/2); д), е) (v', v'', v''')
    = k^5 (kappa/k)', (b', b'', b''') = kappa^5 (k/kappa)' (also 18.24).
    18.21: k/kappa = -+a/h.  18.22: k = kappa and v + b = (1, 0, 1).
    18.23 (no answer): generalized helix iff 4b^4 = 9a^2c^2 (abc != 0).
  * 18.31: |r - (-1, 0, 0)| = 2.  18.32, 18.126-18.129 (no answers), 18.64,
    18.70 = 18.124 (no answers): the centre m = r + rho n + (rho'/kappa) b,
    rho = 1/k, has m' = ((rho'/kappa)' + kappa rho) b; a sphere forces
    this relation; rho = A cos sigma + B sin sigma satisfies it;
    (rho^2 + (rho'/kappa)^2)' = 2(rho'/kappa)((rho'/kappa)' + kappa rho);
    the forms of 18.127, 18.128 and d^2 rho/d sigma^2 + rho = 0 agree; the
    osculating sphere has contact of order 3 and radius^2 = R^2 + R'^2/kappa^2.
  * 18.111 (no answer): on the unit sphere kappa = lambda'/(1 + lambda^2)
    = (arctg lambda)', so the total torsion of a closed curve is 0.
    18.125: r' = (1/kappa) b x b' has torsion kappa, and conversely.
  * 18.33 (p. 329): r*' = v + a'n + a(-k v + kappa b); the cross products
    with n; their proportionality is ((1 - ak)/kappa)' = 0 (the printed
    "d/ds r" and the denominator "a - ak" refuted); в) the constant angle.
    18.34 б) (problem p. 127): the corrected r1 has |r1'| = 1 and r2 - r1 =
    (1/2)(-t, sqrt(1 - t^2)) is a common normal of length 1/2; for the
    printed pair |r2 - r1|^2 = (t^2/4)(2 - t^2) is not constant.  18.35
    (p. 330): rho'' (the printed one refuted), rho'' x n, coplanarity under
    ak + b kappa = 1.  18.36: a = 1/k, b = 0.  18.37 (no answer): r' =
    a e + c e x e' has ak + c kappa = 1.  18.39, 18.40 (pp. 330-331): the
    printed derivatives (in 18.40 the printed -lambda kappa' v refuted).
  * 18.42 (problem p. 128): if gamma1' = sigma b2 (natural parameter of
    gamma2), then b1 || v2, n1 || n2, k1 = |kappa2|/|sigma|, |kappa1| =
    k2/|sigma|, so k1 k2 = |kappa1 kappa2|; example: for the circular helix
    gamma2 and gamma1 = (-b cos t, -b sin t, a t)/c, c^2 = a^2 + b^2, the
    same holds, and the printed k1/k2 = |kappa2|/|kappa1| holds only for
    c = 1 (refuted).
  * 18.54 (p. 331): the involute r - s v has k* = sqrt(k^2 + kappa^2)/|sk|
    and kappa* = kappa^2 (k/kappa)'/(sk(k^2 + kappa^2)); so kappa* = 0 for
    a slope line (18.55).  18.56: the pedal formula.  18.57: the pedal of
    the helix and the hyperboloid.
  * 18.65 (p. 331): а) b = (-1, 0, 0), the plane x = 0 (the printed xOy
    refuted), centre (0, 1, 0), R = 1; б) the plane, centre (1/2, -3, 4),
    R^2 = 81/4.  18.66: the printed R and the radius 1/2 of the osculating
    sphere.  18.67: а) (a^2 + h^2)/a; б) (e^t + e^-t)^2 sqrt(1/2 + (e^t -
    e^-t)^2); в) 3 sqrt 2 e^t.  18.69: the centres (-(h^2/a) cos t,
    -(h^2/a) sin t, h t) lie on x^2 + y^2 = h^4/a^2 and rise by h per unit of
    t, i.e. the pitch is 2 pi h, as for the given helix (the printed "шаг 1"
    refuted).
  * 18.72 (p. 332): the coefficient of (t - t0)^3 of phi(t) is minus 1/6 of
    the printed determinant.  18.74-18.76 (p. 332): the printed caustics
    satisfy the envelope condition on the reflected rays (natural
    parameter); with oriented (r' x r), (r' x e), (r' x r'') and [r'] = J r'
    (r' turned by +pi/2, the notation of the answers to § 17) the
    parametric formulas equal the natural ones and give the printed
    formulas for y = f(x); with the printed absolute values they fail: the
    circle with the source at its centre (caustic (2, 0) instead of the
    centre) and the parabola y = x^2 under e = (0, -1) (instead of the
    focus (0, 1/4): (1, -1/4), and each absolute value alone fails for one
    of the two orientations).  18.77: r2' is orthogonal to v.
  * 18.78 (pp. 332-334): the evolutes and radii of а)-ж); the involutes of
    а) and ж) (s' = |r'|, the tangent of the involute is normal to r');
    г) with t' = t + pi; д) the cardioid (a/3)(1 + cos t) after phi = pi - t
    (the printed "cos^2 t" equals cos^2 phi under this substitution, so no
    refuted check); е) the involute through the vertex is the printed
    tractrix with cos t = -th(x/a); ж) the printed a(phi^2)/(phi^2 + 2)
    refuted.  18.79 (p. 334): the evolute (-a^phi ln a sin phi, a^phi ln a
    cos phi) and its rewriting; it is the spiral turned by pi/2 -
    ln(ln a)/ln a (a > 1), resp. -pi/2 - ln(-ln a)/ln a (0 < a < 1); the
    printed pi/2 is refuted for a = e^2.  18.80 и) (problem p. 132): the
    orbits of G are the spirals r = C e^phi; r = 2^phi is not an orbit.
  * 18.82 (p. 334).  18.83 (p. 334): R^2 = 64 r^2 sin^2(t/2), so R =
    8r|sin(t/2)| (the curve is traced for 0 <= t <= 6 pi).  18.84 (problem):
    the evolute of the Steiner curve is 3 times the curve turned by pi/3.
    18.85 (p. 334): the evolute (the printed sin^2(t/2), cos^2(t/2)
    refuted), its turn by pi/4 into 2R cos^3(t/4 + pi/4), ...; the problem's
    turn by pi/2 is refuted (the evolute is not on the axis-parallel
    astroid of size 2R).
  * 18.88, 18.89, 18.91 (p. 335): the evolute r + R n has r*' = R' n, so
    its arc is R + const and its radius R R' = (1/2)(R^2)'; R = C - s gives
    equal curvatures.  18.92, 18.123 (p. 335): rho' = (kappa/k) b, rho''
    (the printed one without b refuted), rho' x rho'' = (kappa^3/k^2) v,
    k* = k, kappa* = k^2/kappa, and gamma is the curve of centres of gamma*.
  * 18.94 (p. 335): the coefficient of h^3 of <r(t + h) - r(t), r' x r''>
    is (r', r'', r''')/6, so the limit is |(r', r'', r''')|/(6|r' x r''|),
    in the natural parameter k|kappa|/6; the printed formula without the
    absolute value is negative for (cos t, sin t, -t) (refuted).
  * 18.95 (no answer): tau_g^2 = -K in an asymptotic direction; the
    helicoid's helices have torsion^2 = -K.  18.96 (p. 335): on a surface
    of revolution M = 0 and N = f^2 g' != 0 where K < 0, so a parallel is
    never asymptotic.  18.97 е): r' = sin t (-1, 2 cos t) (cusps at t = 0,
    pi; no printed answer, see the docstring end).  18.118: R = h + h''.
    18.119 (problem p. 139): (1/2)(r x r') = (1/2) h |r'|, so the area is
    (1/2) of the integral of h ds; for a circle of radius 2 the printed
    (1/2) of the integral of h dt over 0 <= t <= 2 pi gives half the area
    (refuted).

What these checks do NOT establish.  Identities in a differential field
hold for arbitrary values of the curvatures and their derivatives at a
point; the existence of curves with given k(s), kappa(s) and of the frames
is used, not proved.  Limits and leading terms (18.17, 18.72, 18.94) are
read off the Taylor coefficients, the remainders are not estimated.  The
problems that ask for proofs without a printed answer (18.16, 18.25-18.30,
18.38, 18.41, 18.43-18.53, 18.58-18.63, 18.68, 18.71, 18.73, 18.80 а)-з),
18.81, 18.86, 18.87, 18.90, 18.93, 18.97-18.110, 18.112, 18.114-18.117,
18.120-18.122, 18.130-18.133) are checked only where an identity is noted
above; the answers 18.20 а), б), 18.24, 18.39, 18.40, 18.96, 18.110,
18.133 are arguments whose computable steps are checked here, the rest of
them is not.  18.97 has no printed answer; in е) the definition of the
rotation index leaves the sign of Delta theta = +-pi at the two cusps
open (the integral of k ds is 0, so the index could be -1, 0 or 1).
Nothing here compares our text with the printed book.
"""
from sage.all import (
    QQ, RIF, PolynomialRing, assume, cos, exp, forget, log, pi, sin, var,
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
    """Exact zero test in the symbolic ring."""
    return bool(e.simplify_full() == 0)


def ring(names, rels=None):
    """QQ(names) with the ideal of the relations rels(generators)."""
    R = PolynomialRing(QQ, names)
    F = R.fraction_field()
    gR = dict(zip(R.variable_names(), R.gens()))
    I = R.ideal(rels(gR) if rels else [R(0)])
    return I, F, {n: F(v) for n, v in gR.items()}


def vanishes(I, f):
    """The numerator of the fraction f lies in the ideal I."""
    return I.reduce(f.numerator()) == 0


def all_vanish(I, fs):
    return all(vanishes(I, f) for f in fs)


def make_D(F, rules):
    """The derivation of the fraction field F with D(g) = rules[name of g]."""
    gens = F.gens()

    def D(f):
        f = F(f)
        res = F(0)
        for g in gens:
            df = f.derivative(g)
            if df != 0:
                res += df * rules[str(g)]
        return res
    return D


def fsub(F, f, repl):
    """Substitute the values repl[name] for generators of F in f."""
    R = F.ring()
    vals = [repl.get(n, F(g)) for n, g in zip(R.variable_names(), R.gens())]
    f = F(f)
    return F(f.numerator()(*vals)) / F(f.denominator()(*vals))


def vsub(F, v, repl):
    return tuple(fsub(F, x, repl) for x in v)


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def cross(a, b):
    return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2],
            a[0] * b[1] - a[1] * b[0])


def det2(a, b):
    return a[0] * b[1] - a[1] * b[0]


def det3(a, b, c):
    return dot(a, cross(b, c))


def J(a):
    return (-a[1], a[0])


def add(a, b, t=1):
    return tuple(x + t * y for x, y in zip(a, b))


def scale(t, a):
    return tuple(t * x for x in a)


def Dvec(D, a):
    return tuple(D(x) for x in a)


def parallel(I, a, b):
    if len(a) == 2:
        return vanishes(I, det2(a, b))
    return all_vanish(I, cross(a, b))


def k2_kappa(d1, d2, d3):
    """k^2 and kappa from r', r'', r''' in any parameter."""
    c = cross(d1, d2)
    return dot(c, c) / dot(d1, d1) ** 3, det3(d1, d2, d3) / dot(c, c)


def plane_k2(d1, d2):
    return det2(d1, d2) ** 2 / dot(d1, d1) ** 3


def plane_R2(d1, d2):
    return dot(d1, d1) ** 3 / det2(d1, d2) ** 2


def centre2(r, d1, d2):
    """The centre of curvature of a plane curve."""
    return add(r, scale(dot(d1, d1) / det2(d1, d2), J(d1)))


def centre3(r, d1, d2):
    """r + R n for a space curve (rational in the derivatives)."""
    c = cross(d1, d2)
    return add(r, scale(dot(d1, d1) / dot(c, c), cross(c, d1)))


def osc_sphere_R2(D, d1, d2, d3):
    """R^2 + (dR/ds)^2/kappa^2 in any parameter (D = d/dt)."""
    c = cross(d1, d2)
    cc, vv = dot(c, c), dot(d1, d1)
    R2 = vv ** 3 / cc
    kap = det3(d1, d2, d3) / cc
    Rp2 = D(R2) ** 2 / (4 * R2 * vv)
    return R2 + Rp2 / kap ** 2


def frenet(extra='', extra_rules=None):
    """The Frenet differential field: k0.., x0.. and extra variables."""
    names = ['k%d' % i for i in range(7)] + ['x%d' % i for i in range(7)]
    if extra:
        names += extra.split(',')
    F = PolynomialRing(QQ, names).fraction_field()
    g = {n: v for n, v in zip(names, F.gens())}
    rules = {n: 0 for n in names}
    for i in range(6):
        rules['k%d' % i] = g['k%d' % (i + 1)]
        rules['x%d' % i] = g['x%d' % (i + 1)]
    if extra_rules:
        rules.update(extra_rules(g))
    return F, g, make_D(F, rules)


def frenet_dvec(D, k, x):
    def Dv(c):
        cv, cn, cb = c
        return (D(cv) - k * cn, D(cn) + k * cv - x * cb, D(cb) + x * cn)
    return Dv


def plane_dvec(D, k):
    def Dv(c):
        cv, cn = c
        return (D(cv) - k * cn, D(cn) + k * cv)
    return Dv


def sphere_dvec(D, w, lam):
    """Coefficients in the frame (e, t, g) of a curve e on the unit sphere."""
    def Dv(c):
        ce, ct, cg = c
        return (D(ce) - w * ct, D(ct) + w * ce - w * lam * cg,
                D(cg) + w * lam * ct)
    return Dv


def trig(names, extra=None):
    """QQ(names, c, s) with c^2 + s^2 = 1 (and extra relations)."""
    def rels(g):
        out = [g['c'] ** 2 + g['s'] ** 2 - 1]
        if extra:
            out += extra(g)
        return out
    return ring(names + ',c,s', rels)


# ---------------------------------------------------------------------------
# 18.1-18.6: curvature of plane curves, natural equations.

def plane_curvatures():
    # 18.1 а): C1, S1 = cos, sin of m t; C2, S2 = cos, sin of (1 + m) t
    I, F, g = ring('a,m,C1,S1,C2,S2', lambda g: [
        g['C1'] ** 2 + g['S1'] ** 2 - 1, g['C2'] ** 2 + g['S2'] ** 2 - 1])
    a, m, C1, S1, C2, S2 = (g[n] for n in ('a', 'm', 'C1', 'S1', 'C2', 'S2'))
    D = make_D(F, {'a': 0, 'm': 0, 'C1': -m * S1, 'S1': m * C1,
                   'C2': -(1 + m) * S2, 'S2': (1 + m) * C2})
    x = a * (1 + m) * C1 - a * m * C2
    y = a * (1 + m) * S1 - a * m * S2
    d1 = Dvec(D, (x, y))
    d2 = Dvec(D, d1)
    sin2 = (1 - C1 * C2 - S1 * S2) / 2   # sin^2(t/2), t = (1 + m)t - m t
    printed = (4 * a * m * (1 + m) / (1 + 2 * m)) ** 2 * sin2
    check(vanishes(I, plane_R2(d1, d2) - printed),
          '18.1 а) epicycloid: R = 4am(1 + m)|sin(t/2)|/(1 + 2m)')
    refuted(vanishes(I, plane_k2(d1, d2) - printed),
            '18.1 а) the printed value as the curvature k')

    # 18.1 б): x = w(b + y)/y, w = sqrt(a^2 - y^2)
    I, F, g = ring('a,b,y,w', lambda g: [g['w'] ** 2 - g['a'] ** 2
                                         + g['y'] ** 2])
    a, b, y, w = (g[n] for n in ('a', 'b', 'y', 'w'))
    D = make_D(F, {'a': 0, 'b': 0, 'y': 1, 'w': -y / w})
    x = w * (b + y) / y
    check(vanishes(I, x ** 2 * y ** 2 - (a ** 2 - y ** 2) * (b + y) ** 2),
          '18.1 б) x = sqrt(a^2 - y^2)(b + y)/y lies on the conchoid')
    x1 = D(x)
    x2 = D(x1)
    R2 = (1 + x1 ** 2) ** 3 / x2 ** 2
    den = y ** 6 * (2 * a ** 2 * b - y ** 3 - 3 * b * y ** 2) ** 2
    good = a ** 2 * (y ** 4 + 2 * b * y ** 3 + a ** 2 * b ** 2) ** 3 / den
    bad = a ** 2 * (y ** 4 - 2 * b * y ** 3 + a ** 2 * b ** 2) ** 3 / den
    check(vanishes(I, R2 - good),
          '18.1 б) R = a(y^4 + 2by^3 + a^2b^2)^(3/2)/(y^3|2a^2b - y^3 - '
          '3by^2|)')
    refuted(vanishes(I, R2 - bad), '18.1 б) printed y^4 - 2by^3 + a^2b^2')
    refuted(vanishes(I, 1 / R2 - good),
            '18.1 б) the corrected value as the curvature k')

    # 18.2
    I, F, g = trig('a,T')
    a, T, c, s = g['a'], g['T'], g['c'], g['s']
    D = make_D(F, {'a': 0, 'T': 1, 'c': -s, 's': c})
    y1 = -D(c) / c                     # (-ln cos x)'
    check(vanishes(I, plane_k2((1, y1), (0, D(y1))) - c ** 2),
          '18.2 а) y = -ln cos x: k = |cos x|')
    Q = PolynomialRing(QQ, 't')
    t = Q.gen()
    xx, yy = 3 * t ** 2, 3 * t - t ** 3
    d1 = (xx.derivative()(1), yy.derivative()(1))
    d2 = (xx.derivative(2)(1), yy.derivative(2)(1))
    check(plane_k2(d1, d2) == QQ(1) / 36, '18.2 б) k = 1/6 at t = 1')
    d1 = Dvec(D, (a * (c + T * s), a * (s - T * c)))
    d2 = Dvec(D, d1)
    check(vanishes(I, plane_k2(d1, d2) - 1 / (a ** 2 * T ** 2)),
          '18.2 в) k = 1/(a|t|)')
    tt, aa = var('t_, a_')
    check(zero((1 / (aa * tt) ** 2).subs(tt == pi / 2) - (2 / (aa * pi)) ** 2),
          '18.2 в) k = 2/(a pi) at t = pi/2')
    # г): c, s = cos, sin of t/2
    I, F, g = trig('a')
    a, c, s = g['a'], g['c'], g['s']
    D = make_D(F, {'a': 0, 'c': -s / 2, 's': c / 2})
    ct, st = c ** 2 - s ** 2, 2 * c * s
    c2t, s2t = ct ** 2 - st ** 2, 2 * ct * st
    d1 = Dvec(D, (a * (2 * ct - c2t), a * (2 * st - s2t)))
    d2 = Dvec(D, d1)
    check(vanishes(I, plane_k2(d1, d2) - 9 / (64 * a ** 2 * s ** 2)),
          '18.2 г) k = 3/(8a|sin(t/2)|)')

    # 18.3: polar curves r(phi), x = r cos phi, y = r sin phi
    def polar_k2(D, r, c, s):
        d1 = Dvec(D, (r * c, r * s))
        return plane_k2(d1, Dvec(D, d1))
    I, F, g = trig('a,f,n,P')
    a, f, n, P, c, s = (g[x] for x in ('a', 'f', 'n', 'P', 'c', 's'))
    D = make_D(F, {'a': 0, 'f': 1, 'n': 0, 'P': n * P / f, 'c': -s, 's': c})
    check(vanishes(I, polar_k2(D, a * f, c, s)
                   - (2 + f ** 2) ** 2 / (a ** 2 * (1 + f ** 2) ** 3)),
          '18.3 а) r = a phi: k = (2 + phi^2)/(a(1 + phi^2)^(3/2))')
    # б) P = phi^n (the printed exponent k), phi^(n - 1) = P/f
    check(vanishes(I, polar_k2(D, a * P, c, s)
                   - (n * (n + 1) + f ** 2) ** 2
                   / (a ** 2 * (P / f) ** 2 * (n ** 2 + f ** 2) ** 3)),
          '18.3 б) r = a phi^k: k = (k(k + 1) + phi^2)/(a phi^(k - 1)(k^2 '
          '+ phi^2)^(3/2))')
    I, F, g = trig('L,P')
    L, P, c, s = g['L'], g['P'], g['c'], g['s']
    D = make_D(F, {'L': 0, 'P': L * P, 'c': -s, 's': c})
    k2 = polar_k2(D, P, c, s)
    check(vanishes(I, k2 - 1 / (P ** 2 * (1 + L ** 2)))
          and fsub(F, 1 / (P ** 2 * (1 + L ** 2)), {'P': F(1)})
          == 1 / (1 + L ** 2),
          '18.3 в) r = a^phi, L = ln a: k = 1/(a^phi sqrt(1 + L^2)), at '
          'phi = 0 1/sqrt(1 + (ln a)^2)')

    # 18.4 а), 18.5
    I, F, g = trig('T')
    c, s = g['c'], g['s']
    check(vanishes(I, plane_k2((1, c), (0, -s)) - s ** 2 / (1 + c ** 2) ** 3),
          '18.4 а) y = sin x: k = |sin x|/(1 + cos^2 x)^(3/2)')
    T = g['T']
    D = make_D(F, {'T': 1, 'c': -s / 2, 's': c / 2})   # c, s of t/2
    r = (T - 2 * c * s, 1 - (c ** 2 - s ** 2), 4 * s)
    d1 = Dvec(D, r)
    d2 = Dvec(D, d1)
    k2, _ = k2_kappa(d1, d2, Dvec(D, d2))
    check(vanishes(I, k2 - (1 + s ** 2) / 16),
          '18.5 k = (1/4) sqrt(1 + sin^2(t/2))')

    # 18.6 а), б): c, s = cos t, sin t
    I, F, g = trig('a,T')
    a, T, c, s = g['a'], g['T'], g['c'], g['s']
    D = make_D(F, {'a': 0, 'T': 1, 'c': -s, 's': c})
    C2, S2 = c ** 2 - s ** 2, 2 * c * s
    C4, S4 = C2 ** 2 - S2 ** 2, 2 * C2 * S2
    arc = 4 * a * s
    d1 = Dvec(D, (a / 2 * (S4 + 2 * S2), -a / 2 * (C4 + 2 * C2)))
    d2 = Dvec(D, d1)
    R2 = plane_R2(d1, d2)
    check(vanishes(I, dot(d1, d1) - D(arc) ** 2)
          and vanishes(I, R2 - 16 * a ** 2 * c ** 2 / 9)
          and vanishes(I, arc ** 2 + 9 * R2 - 16 * a ** 2),
          '18.6 а) |r\'| = 4a cos t, s = 4a sin t, R = (4a/3)|cos t|: '
          's^2 + 9R^2 = 16a^2')
    d1 = Dvec(D, (a * (2 * T + S2), a * (2 - C2)))
    d2 = Dvec(D, d1)
    R2 = plane_R2(d1, d2)
    check(vanishes(I, dot(d1, d1) - D(arc) ** 2)
          and vanishes(I, R2 - 16 * a ** 2 * c ** 2)
          and vanishes(I, arc ** 2 + R2 - 16 * a ** 2),
          '18.6 б) the cycloid: s = 4a sin t, R = 4a|cos t|: s^2 + R^2 = '
          '16a^2')
    # в): ell = ln tg(pi/4 + t/2) = ln((1 + sin t)/cos t)
    I2, F2, g2 = trig('u')   # c, s of t/2
    c2, s2 = g2['c'], g2['s']
    check(vanishes(I2, (c2 + s2) / (c2 - s2)
                   - (1 + 2 * c2 * s2) / (c2 ** 2 - s2 ** 2)),
          '18.6 в) tg(pi/4 + t/2) = (1 + sin t)/cos t')
    q = (1 + s) / c
    check(vanishes(I, D(q) / q - 1 / c),
          '18.6 в) (ln tg(pi/4 + t/2))\' = 1/cos t')
    I, F, g = trig('a,ell')
    a, c, s = g['a'], g['c'], g['s']
    D = make_D(F, {'a': 0, 'ell': 1 / c, 'c': -s, 's': c})
    d1 = Dvec(D, (a * c, a * g['ell'] - a * s))
    d2 = Dvec(D, d1)
    R2 = plane_R2(d1, d2)
    speed = a * s / c                  # |r'| = a tg t, 0 < t < pi/2
    E = 1 / c                          # E = e^(s/a): E'/E = s'/a
    check(vanishes(I, dot(d1, d1) - speed ** 2)
          and vanishes(I, D(E) / E - speed / a)
          and vanishes(I, R2 - speed ** 2)
          and vanishes(I, R2 + a ** 2 - a ** 2 * E ** 2),
          '18.6 в) the tractrix: R = a tg t, R^2 + a^2 = a^2 e^(2s/a) = '
          'a^2 e^(-2s\'/a), s\' = -s')
    # at the cusp t = 0: s = 0, R = 0; the printed e^(-2s - a) needs
    # e^(-a) = 1
    check(fsub(F, speed ** 2, {'c': F(1), 's': F(0)}) == 0
          and fsub(F, E, {'c': F(1), 's': F(0)}) == 1,
          '18.6 в) at t = 0: R = 0, s = 0, R^2 + a^2 = a^2 = a^2 e^0')
    refuted(not (RIF(exp(-1)) < 1),
            '18.6 в) printed R^2 + a^2 = a^2 e^(-2s - a) at s = 0, a = 1')


# ---------------------------------------------------------------------------
# 18.7-18.15: tangents, Frenet lines and planes.

def lines_planes():
    G = PolynomialRing(QQ, 'x,y,z,x1,y1,z1')
    r, r1 = G.gens()[:3], G.gens()[3:]
    c = cross(r, r1)
    check(dot(r, r) * dot(r1, r1) - dot(r, r1) ** 2 == dot(c, c),
          '18.7 (|r|^2 - a^2)|dr|^2 = <r, dr>^2 iff |r x dr|^2/|dr|^2 = a^2: '
          'the tangent line is at distance a from O')

    I, F, g = trig('p')
    c, s, p = g['c'], g['s'], g['p']
    D = make_D(F, {'c': -s, 's': c, 'p': -p})
    r = ((s + c) / 2, (s - c) / 2, p)
    pt = add(r, Dvec(D, r))          # lambda = 1 gives z = 0
    check(pt[2] == 0 and vanishes(I, pt[0] ** 2 + pt[1] ** 2 - 1),
          '18.8 the tangent meets z = 0 at (cos t, sin t, 0)')

    F = PolynomialRing(QQ, 'a,b').fraction_field()
    a, b = F.gens()
    C = (a, b)
    P = add(C, scale(-b / a, (b, a)))
    Q = add(C, scale(-a / b, (b, a)))
    check(P[1] == 0 and P == centre2((a, F(0)), (F(0), b), (-a, F(0))),
          '18.9 P = (a - b^2/a, 0) is the centre of curvature at A')
    check(Q[0] == 0 and Q == centre2((F(0), b), (-a, F(0)), (F(0), -b)),
          '18.9 Q = (0, b - a^2/b) is the centre of curvature at B')

    Q = PolynomialRing(QQ, 'u')
    u = Q.gen()
    r = (u ** 2, u, u ** 3 - 20)
    d1 = tuple(x.derivative() for x in r)
    d2 = tuple(x.derivative() for x in d1)
    at = {u: 3}
    rA = tuple(x.subs(at) for x in r)
    nA = tuple(x.subs(at) for x in cross(d1, d2))
    check(rA == (9, 3, 7) and cross(nA, (9, -27, -1)) == (0, 0, 0)
          and dot((9, -27, -1), rA) + 7 == 0,
          '18.10 osculating plane 9x - 27y - z + 7 = 0 at A(9, 3, 7)')

    G = PolynomialRing(QQ, 'a,b,c,d,u')
    a, b, c, d, u = G.gens()
    r = (a * u + b, c * u + d, u ** 2)
    d1 = tuple(x.derivative(u) for x in r)
    d2 = tuple(x.derivative(u) for x in d1)
    check(cross(cross(d1, d2), (c, -a, 0)) == (0, 0, 0)
          and c * r[0] - a * r[1] - (b * c - a * d) == 0,
          '18.11 the osculating plane c x - a y = bc - ad for every u')

    Q = PolynomialRing(QQ, 't,lam')
    t, lam = Q.gens()
    r = (t ** 2, t, t ** 4)
    d1 = tuple(x.derivative(t) for x in r)
    d2 = tuple(x.derivative(t) for x in d1)
    e1 = {t: 1}
    p0 = tuple(Q(x).subs(e1) for x in r)
    v0 = tuple(Q(x).subs(e1) for x in d1)
    b0 = tuple(Q(x).subs(e1) for x in cross(d1, d2))
    n0 = cross(b0, v0)
    pn = (1 - 31 * lam, 1 - 26 * lam, 1 + 22 * lam)
    pb = (1 + 6 * lam, 1 - 8 * lam, 1 - lam)
    check(p0 == (1, 1, 1) and cross(b0, (6, -8, -1)) == (0, 0, 0)
          and dot((6, -8, -1), p0) + 3 == 0,
          '18.12 osculating plane 6x - 8y - z + 3 = 0')
    check(tuple(x.subs({lam: 0}) for x in pn) == p0
          and cross(tuple(x.derivative(lam) for x in pn), n0) == (0, 0, 0),
          '18.12 principal normal (1 - 31l, 1 - 26l, 1 + 22l)')
    check(tuple(x.subs({lam: 0}) for x in pb) == p0
          and cross(tuple(x.derivative(lam) for x in pb), b0) == (0, 0, 0),
          '18.12 binormal (1 + 6l, 1 - 8l, 1 - l)')

    # 18.13: c, s = cos, sin of t/2
    I, F, g = trig('T')
    T, c, s = g['T'], g['c'], g['s']
    D = make_D(F, {'T': 1, 'c': -s / 2, 's': c / 2})
    r = (T - 2 * c * s, 1 - (c ** 2 - s ** 2), 4 * s)
    d1 = Dvec(D, r)
    d2 = Dvec(D, d1)
    # 4k n = 4 ((r' x r'') x r')/|r'|^4
    rho = add(r, scale(4 / dot(d1, d1) ** 2, cross(cross(d1, d2), d1)))
    p1 = Dvec(D, rho)
    cc = cross(p1, Dvec(D, p1))
    check(vanishes(I, rho[1] - 1) and vanishes(I, cc[0])
          and vanishes(I, cc[2]) and not vanishes(I, cc[1]),
          '18.13 the end of the segment 4k n lies in y = 1, its osculating '
          'plane is y = 1')

    # 18.14: the helix
    I, F, g = trig('a,b,T,lam')
    a, b, T, lam, c, s = (g[n] for n in ('a', 'b', 'T', 'lam', 'c', 's'))
    D = make_D(F, {'a': 0, 'b': 0, 'T': 1, 'lam': 0, 'c': -s, 's': c})
    Dl = make_D(F, {'a': 0, 'b': 0, 'T': 0, 'lam': 1, 'c': 0, 's': 0})
    r = (a * c, a * s, b * T)
    d1 = Dvec(D, r)
    d2 = Dvec(D, d1)
    bb = cross(d1, d2)
    nn = cross(bb, d1)

    def line_ok(I, L, Dl, r, direction):
        L0 = vsub(F, L, {'lam': F(0)})
        return (all_vanish(I, add(L0, r, -1))
                and parallel(I, Dvec(Dl, L), direction))

    def plane_ok(I, coeffs, const, r, normal):
        return (vanishes(I, dot(coeffs, r) + const)
                and parallel(I, coeffs, normal))
    check(line_ok(I, (a * c - a * lam * s, a * s + a * lam * c,
                      b * (lam + T)), Dl, r, d1),
          '18.14 tangent')
    check(plane_ok(I, (a * s, -a * c, -b), b ** 2 * T, r, d1),
          '18.14 normal plane a x sin t - a y cos t - b z + b^2 t = 0')
    check(line_ok(I, (a * c + b * lam * s, a * s - b * lam * c,
                      b * T + a * lam), Dl, r, bb),
          '18.14 binormal')
    check(plane_ok(I, (b * s, -b * c, a), -a * b * T, r, bb),
          '18.14 osculating plane b x sin t - b y cos t + a z - abt = 0')
    check(line_ok(I, ((a + lam) * c, (a + lam) * s, b * T), Dl, r, nn),
          '18.14 principal normal')

    # 18.15 at t = 1
    Q = PolynomialRing(QQ, 't,lam')
    t, lam = Q.gens()
    r = (t ** 2, 1 - t, t ** 3)
    d1 = tuple(x.derivative(t) for x in r)
    d2 = tuple(x.derivative(t) for x in d1)
    p0 = tuple(Q(x).subs({t: 1}) for x in r)
    v0 = tuple(Q(x).subs({t: 1}) for x in d1)
    b0 = tuple(Q(x).subs({t: 1}) for x in cross(d1, d2))
    n0 = cross(b0, v0)

    def line1(L, direction):
        return (tuple(x.subs({lam: 0}) for x in L) == p0
                and cross(tuple(x.derivative(lam) for x in L), direction)
                == (0, 0, 0))
    check(p0 == (1, 0, 1), '18.15 r(1) = (1, 0, 1)')
    check(line1((1 + 2 * lam, -lam, 1 + 3 * lam), v0), '18.15 tangent')
    check(cross((2, -1, 3), v0) == (0, 0, 0)
          and dot((2, -1, 3), p0) - 5 == 0,
          '18.15 normal plane 2x - y + 3z - 5 = 0')
    check(line1((1 - 3 * lam, -3 * lam, 1 + lam), b0), '18.15 binormal')
    check(cross((3, 3, -1), b0) == (0, 0, 0)
          and dot((3, 3, -1), p0) - 2 == 0,
          '18.15 osculating plane 3x + 3y - z - 2 = 0')
    check(line1((1 - 8 * lam, 11 * lam, 1 + 9 * lam), n0),
          '18.15 principal normal')


# ---------------------------------------------------------------------------
# 18.17-18.24: deviations, radii, slope lines.

def slope_lines():
    F, g, D = frenet()
    k, x = g['k0'], g['x0']
    Dv = frenet_dvec(D, k, x)
    r1 = (F(1), F(0), F(0))
    r2 = Dv(r1)
    r3 = Dv(r2)
    check(r1[2] == 0 and r2[2] == 0 and r3[2] / 6 == k * x / 6,
          '18.17 а) <r(s) - r(0), b0> = (1/6) k kappa s^3 + O(s^4)')
    check(r1[1] == 0 and r2[1] / 2 == k / 2,
          '18.17 б) <r(s) - r(0), n0> = (1/2) k s^2 + O(s^3)')
    refuted(r2[1] / 2 == k ** 2 / 2, '18.17 б) printed (1/2) k0^2 s^2')

    F2 = PolynomialRing(QQ, 'a,x').fraction_field()
    a, xx = F2.gens()
    r = (xx, xx ** 3 / (3 * a ** 2), a ** 2 / (2 * xx))
    d1 = tuple(v.derivative(xx) for v in r)
    d2 = tuple(v.derivative(xx) for v in d1)
    d3 = tuple(v.derivative(xx) for v in d2)
    W = xx ** 2 / a ** 2 + a ** 2 / (2 * xx ** 2)
    k2, kap = k2_kappa(d1, d2, d3)
    check(1 / k2 == (xx / 2 * W ** 2) ** 2,
          '18.18 R = (x/2)(x^2/a^2 + a^2/(2x^2))^2')
    check(1 / kap == -xx / 2 * W ** 2,
          '18.18 torsion radius -(x/2)(x^2/a^2 + a^2/(2x^2))^2')

    I, F3, g3 = trig('C,kk,T,q,P', lambda g: [g['q'] ** 2 - 1 - g['kk'] ** 2])
    C, kk, T, q, P, c, s = (g3[n] for n in ('C', 'kk', 'T', 'q', 'P', 'c',
                                            's'))
    D3 = make_D(F3, {'C': 0, 'kk': 0, 'T': 0, 'q': 0, 'P': T / q * P,
                     'c': -s, 's': c})
    v = C * P
    r = (v * c, v * s, kk * v)
    d1 = Dvec(D3, r)
    gen = (c, s, kk)
    check(vanishes(I, r[0] ** 2 + r[1] ** 2 - r[2] ** 2 / kk ** 2)
          and vanishes(I, dot(d1, gen) ** 2 * (1 + T ** 2)
                       - T ** 2 * dot(d1, d1) * dot(gen, gen)),
          '18.19 v = C e^(u ctg theta/sqrt(1 + k^2)): the curve lies on the '
          'cone and cos^2 of the angle with the generators is cos^2 theta')

    # 18.20
    check(Dv((x / k, F(0), F(1))) == (D(x / k), 0, 0),
          '18.20 в) ((kappa/k) v + b)\' = (kappa/k)\' v')
    u = (1 / k, F(0), 1 / x)
    check(dot(u, u) == 1 / k ** 2 + 1 / x ** 2
          and scale(k * x, u) == (x, 0, k),
          '18.20 ж) |v/k + b/kappa|^2 = 1/k^2 + 1/kappa^2 and kappa k (v/k + '
          'b/kappa) = kappa v + k b')
    refuted(dot(u, u) == 1 / k + 1 / x,
            '18.20 ж) printed denominator sqrt(1/k + 1/kappa)')
    I4, F4, g4 = ring('k0,k1,x0,x1,q', lambda g: [
        g['q'] ** 2 - g['k0'] ** 2 - g['x0'] ** 2])
    k0, k1, x0, x1, q = (g4[n] for n in ('k0', 'k1', 'x0', 'x1', 'q'))
    D4 = make_D(F4, {'k0': k1, 'x0': x1, 'k1': 0, 'x1': 0,
                     'q': (k0 * k1 + x0 * x1) / q})
    Dv4 = frenet_dvec(D4, k0, x0)
    w = Dv4((x0 / q, F4(0), k0 / q))
    target = scale((k1 * x0 - k0 * x1) / q ** 3, (-k0, F4(0), x0))
    check(all_vanish(I4, add(w, target, -1)),
          '18.20 ж) ((kappa v + k b)/sqrt(k^2 + kappa^2))\' = (k\'kappa - k '
          'kappa\')(-k v + kappa b)/(k^2 + kappa^2)^(3/2): constant iff '
          'k/kappa is constant')
    v1 = Dv(r1)
    v2 = Dv(v1)
    v3 = Dv(v2)
    check(det3(v1, v2, v3) == k ** 5 * D(x / k),
          '18.20 д) (v\', v\'\', v\'\'\') = k^5 (kappa/k)\'')
    b1 = Dv((F(0), F(0), F(1)))
    b2 = Dv(b1)
    b3 = Dv(b2)
    check(det3(b1, b2, b3) == x ** 5 * D(k / x),
          '18.20 е), 18.24 (b\', b\'\', b\'\'\') = kappa^5 (k/kappa)\'')

    # 18.21: alpha', alpha'', alpha''' = A1, A2, A3
    I, F5, g5 = trig('a,h,A1,A2,A3')
    a, h, A1, A2, A3, c, s = (g5[n] for n in ('a', 'h', 'A1', 'A2', 'A3',
                                              'c', 's'))
    D5 = make_D(F5, {'a': 0, 'h': 0, 'A1': A2, 'A2': A3, 'A3': 0,
                     'c': -s * A1, 's': c * A1})
    d1 = (a * s, a * c, h)
    d2 = Dvec(D5, d1)
    k2, kap = k2_kappa(d1, d2, Dvec(D5, d2))
    check(vanishes(I, k2 - a ** 2 * A1 ** 2 / (a ** 2 + h ** 2) ** 2)
          and vanishes(I, kap + h * A1 / (a ** 2 + h ** 2)),
          '18.21 k = |a alpha\'|/(a^2 + h^2), kappa = -h alpha\'/(a^2 + h^2):'
          ' k/kappa = -+a/h is constant')

    F6 = PolynomialRing(QQ, 't').fraction_field()
    t = F6.gen()
    r = (t, t ** 2 / 3, 2 * t ** 3 / 27)
    check(r[0] ** 2 == 3 * r[1] and 2 * r[0] * r[1] == 9 * r[2],
          '18.22 (t, t^2/3, 2t^3/27) parametrizes x^2 = 3y, 2xy = 9z')
    d1 = tuple(v.derivative() for v in r)
    d2 = tuple(v.derivative() for v in d1)
    d3 = tuple(v.derivative() for v in d2)
    k2, kap = k2_kappa(d1, d2, d3)
    sp = 1 + 2 * t ** 2 / 9
    cc = cross(d1, d2)
    check(k2 == kap ** 2 and kap == (QQ(2) / 3) / sp ** 2,
          '18.22 k = kappa = (2/3)/(1 + 2t^2/9)^2')
    check(dot(d1, d1) == sp ** 2 and dot(cc, cc) == (QQ(2) / 3 * sp) ** 2
          and add(scale(1 / sp, d1), scale(1 / (QQ(2) / 3 * sp), cc))
          == (1, 0, 1),
          '18.22 v + b = (1, 0, 1)')

    G = PolynomialRing(QQ, 'a,b,c,t')
    a, b, c, t = G.gens()
    d1 = (a, 2 * b * t, 3 * c * t ** 2)
    d2 = (G(0), 2 * b, 6 * c * t)
    cc = cross(d1, d2)
    check(dot(cc, cc) - 4 * b ** 2 * dot(d1, d1)
          == 4 * t ** 2 * (9 * a ** 2 * c ** 2 - 4 * b ** 4)
          and det3(d1, d2, (0, 0, 6 * c)) == 12 * a * b * c,
          '18.23 (k/kappa)^2 = |r\' x r\'\'|^6/(144 a^2b^2c^2 |r\'|^6) is '
          'constant iff 4b^4 = 9a^2c^2 (abc != 0)')


# ---------------------------------------------------------------------------
# 18.31, 18.32, 18.64, 18.70, 18.111, 18.113, 18.124-18.129: spheres.

def spheres():
    I, F, g = trig('T')
    c, s = g['c'], g['s']
    D = make_D(F, {'T': 0, 'c': -s, 's': c})
    r = (-(c ** 2 - s ** 2), -2 * c, 2 * c * s)
    m = (-1, 0, 0)
    pm = add(r, m, -1)
    check(vanishes(I, dot(pm, Dvec(D, r))) and vanishes(I, dot(pm, pm) - 4),
          '18.31 (-1, 0, 0) lies in every normal plane, |r - m| = 2')

    # rho = 1/k with derivatives r0, r1, ...; kappa = x0, ...
    names = ','.join(['r%d' % i for i in range(5)]
                     + ['x%d' % i for i in range(5)] + ['A', 'B', 'cs', 'sn'])
    F = PolynomialRing(QQ, names).fraction_field()
    g = dict(zip(names.split(','), F.gens()))
    rules = {n: 0 for n in names.split(',')}
    for i in range(4):
        rules['r%d' % i] = g['r%d' % (i + 1)]
        rules['x%d' % i] = g['x%d' % (i + 1)]
    rules['cs'] = -g['sn'] * g['x0']
    rules['sn'] = g['cs'] * g['x0']
    D = make_D(F, rules)
    r0, r1, x0 = g['r0'], g['r1'], g['x0']
    Dv = frenet_dvec(D, 1 / r0, x0)
    relation = D(r1 / x0) + x0 * r0
    mprime = add((1, 0, 0), Dv((F(0), r0, r1 / x0)))
    check(mprime == (0, 0, relation),
          '18.32, 18.127 m = r + rho n + (rho\'/kappa) b has m\' = '
          '((rho\'/kappa)\' + kappa rho) b')
    Q = -r0
    S = D(Q) / x0                      # from P = 0: Q' = kappa S
    check(D(S) + x0 * Q == -relation,
          '18.32, 18.127 on a sphere (P = <r - m, v> = 0) <r - m, n> = '
          '-rho, <r - m, b> = -rho\'/kappa force (rho\'/kappa)\' + kappa rho '
          '= 0')
    rho = g['A'] * g['cs'] + g['B'] * g['sn']
    check(D(D(rho) / x0) + x0 * rho == 0,
          '18.32 rho = A cos sigma + B sin sigma, sigma\' = kappa, solves '
          'the relation: k (A cos sigma + B sin sigma) = 1')
    check(D(r0 ** 2 + (r1 / x0) ** 2) == 2 * (r1 / x0) * relation,
          '18.126, 18.70 = 18.124 (rho^2 + (rho\'/kappa)^2)\' = '
          '2 (rho\'/kappa)((rho\'/kappa)\' + kappa rho)')

    F, g, D = frenet()
    k, x = g['k0'], g['x0']
    e127 = x / k + D(D(1 / k) / x)
    e128 = x / k - D(D(k) / (x * k ** 2))
    rho = 1 / k
    rs = D(rho) / x
    check(e127 == e128 and D(rs) / x + rho == e127 / x,
          '18.127, 18.128, 18.129 the three forms agree: kappa/k + '
          '((1/kappa)(1/k)\')\' = 0 iff kappa/k = ((1/(kappa k^2)) k\')\' '
          'iff d^2 rho/d sigma^2 + rho = 0')

    # 18.64: the osculating sphere; P, Q, S = coefficients of r - m
    F, g, D = frenet('P,Q,S', lambda g: {
        'P': 1 + g['k0'] * g['Q'], 'Q': g['x0'] * g['S'] - g['k0'] * g['P'],
        'S': -g['x0'] * g['Q']})
    k, k1, x = g['k0'], g['k1'], g['x0']
    f = g['P'] ** 2 + g['Q'] ** 2 + g['S'] ** 2
    f1 = D(f)
    f2 = D(f1)
    f3 = D(f2)
    centre = {'P': F(0), 'Q': -1 / k, 'S': k1 / (k ** 2 * x)}
    check(f1 == 2 * g['P'] and all(fsub(F, e, centre) == 0
                                   for e in (f1, f2, f3)),
          '18.64 the sphere with centre r + R n + (R\'/kappa) b has contact '
          'of order 3')
    check(fsub(F, f, centre) == (1 / k) ** 2 + (D(1 / k) / x) ** 2,
          '18.64 its radius is sqrt(R^2 + R\'^2/kappa^2)')

    # 18.111: frame (e, t, g) of a unit speed curve on the unit sphere
    F = PolynomialRing(QQ, 'l0,l1,l2,l3').fraction_field()
    l0, l1, l2, l3 = F.gens()
    D = make_D(F, {'l0': l1, 'l1': l2, 'l2': l3, 'l3': 0})
    Dv = sphere_dvec(D, 1, l0)
    d1 = (F(0), F(1), F(0))
    d2 = Dv(d1)
    k2, kap = k2_kappa(d1, d2, Dv(d2))
    check(k2 == 1 + l0 ** 2 and kap == l1 / (1 + l0 ** 2),
          '18.111 on the unit sphere k^2 = 1 + lambda^2, kappa = '
          'lambda\'/(1 + lambda^2) = (arctg lambda)\': the total torsion of a '
          'closed curve is 0')

    # 18.125: e = b(t) of speed w on the unit sphere, r' = (1/K) b x b'
    names = ['w%d' % i for i in range(4)] + ['l%d' % i for i in range(4)]
    F = PolynomialRing(QQ, names + ['K']).fraction_field()
    g = dict(zip(names + ['K'], F.gens()))
    rules = {'K': 0, 'w3': 0, 'l3': 0}
    for i in range(3):
        rules['w%d' % i] = g['w%d' % (i + 1)]
        rules['l%d' % i] = g['l%d' % (i + 1)]
    D = make_D(F, rules)
    Dv = sphere_dvec(D, g['w0'], g['l0'])
    bprime = (F(0), g['w0'], F(0))
    d1 = scale(1 / g['K'], cross((F(1), F(0), F(0)), bprime))
    d2 = Dv(d1)
    k2, kap = k2_kappa(d1, d2, Dv(d2))
    cc = cross(d1, d2)
    check(kap == g['K'] and cc[1] == 0 and cc[2] == 0,
          '18.125 r\' = (1/kappa) b x b\' has binormal +-b and torsion kappa')
    F, g, D = frenet()
    Dv = frenet_dvec(D, g['k0'], g['x0'])
    bb = (F(0), F(0), F(1))
    check(scale(1 / g['x0'], cross(bb, Dv(bb))) == (1, 0, 0),
          '18.125 conversely (1/kappa) b x b\' = v for torsion kappa')


# ---------------------------------------------------------------------------
# 18.33-18.42: Bertrand curves and related pairs.

def bertrand():
    nvec = (0, 1, 0)
    F, g, D = frenet('al0,al1,a,Bc', lambda g: {'al0': g['al1']})
    k, k1, x, x1 = g['k0'], g['k1'], g['x0'], g['x1']
    a, al0, al1 = g['a'], g['al0'], g['al1']
    Dv = frenet_dvec(D, k, x)
    rs1 = add((1, 0, 0), Dv((F(0), al0, F(0))))
    check(rs1 == (1 - al0 * k, al1, al0 * x) and dot(rs1, nvec) == al1,
          '18.33 а) d/ds r* = v + a\' n + a(-k v + kappa b), <r*\', n> = a\'')
    rs1 = (1 - a * k, F(0), a * x)
    rs2 = Dv(rs1)
    check(rs2 == (D(1 - a * k), k * (1 - a * k) - a * x ** 2, a * x1),
          '18.33 б) d^2/ds^2 r* = k n(1 - ak) + v (1 - ak)\' + a kappa\' b - '
          'a kappa^2 n')
    c1 = cross(rs1, nvec)
    c2 = cross(rs2, nvec)
    check(c1 == (-a * x, 0, 1 - a * k) and c2 == (-a * x1, 0, -a * k1),
          '18.33 б) (d/ds r*) x n = (1 - ak) b - a kappa v, (d^2/ds^2 r*) '
          'x n = (1 - ak)\' b - a kappa\' v')
    refuted(cross((1, 0, 0), nvec) == c1,
            '18.33 б) printed "(d/ds r) x n" for the curve r')
    check(det2((c1[0], c1[2]), (c2[0], c2[2]))
          == -a * x ** 2 * D((1 - a * k) / x),
          '18.33 б) the two vectors are proportional iff ((1 - ak)/kappa)\' '
          '= 0')
    check(D(1 - a * k) / (1 - a * k) - a * x1 / (a * x)
          == x * D((1 - a * k) / x) / (1 - a * k),
          '18.33 б) (1 - ak)\'/(1 - ak) = a kappa\'/(a kappa) iff ((1 - ak)/'
          'kappa)\' = 0')
    # under the relation (1 - ak)/kappa = Bc: kappa = (1 - ak)/Bc
    Bc = g['Bc']
    xr = (1 - a * k) / Bc
    refuted(D(1 - a * k) / (a - a * k) - D(xr) / xr == 0,
            '18.33 б) printed denominator a - ak')
    check(D(1 - a * k) / (1 - a * k) - D(xr) / xr == 0
          and (1 - a * k) ** 2 / ((1 - a * k) ** 2 + a ** 2 * xr ** 2)
          == Bc ** 2 / (a ** 2 + Bc ** 2),
          '18.33 б), в) ak + b kappa = 1; cos^2 of the angle of the tangents '
          'is b^2/(a^2 + b^2)')

    # 18.34 б): A = arccos t, w = sqrt(1 - t^2)
    I, F2, g2 = ring('t,w,A', lambda g: [g['w'] ** 2 - 1 + g['t'] ** 2])
    t, w, A = g2['t'], g2['w'], g2['A']
    D2 = make_D(F2, {'t': 1, 'w': -t / w, 'A': -1 / w})
    r1 = scale(F2(1) / 2, (A - t * w, 1 - t ** 2))
    r2 = scale(F2(1) / 2, (A - t * w - t, 1 - t ** 2 + w))
    d = add(r2, r1, -1)
    check(vanishes(I, dot(Dvec(D2, r1), Dvec(D2, r1)) - 1)
          and vanishes(I, dot(d, d) - F2(1) / 4)
          and vanishes(I, dot(d, Dvec(D2, r1)))
          and vanishes(I, dot(d, Dvec(D2, r2))),
          '18.34 б) |r1\'| = 1, r2 - r1 = (1/2)(-t, sqrt(1 - t^2)) is normal '
          'to both curves, of length 1/2')
    dp = (-t / 2, t * w / 2)           # printed r2 - r1 (the 1/cos t cancels)
    refuted(vanishes(I, D2(dot(dp, dp))),
            '18.34 б) printed pair: |r2 - r1|^2 = (t^2/4)(2 - t^2) constant')

    # 18.35: rho = r + a n under ak + b kappa = 1
    F3, g3, D3 = frenet('a,Bc')
    a, Bc, k = g3['a'], g3['Bc'], g3['k0']
    x = (1 - a * k) / Bc
    Dv = frenet_dvec(D3, k, x)
    p1 = add((1, 0, 0), Dv((F3(0), a, F3(0))))
    p2 = Dv(p1)
    k1 = g3['k1']
    check(p1 == (1 - a * k, 0, a * x) and dot(p1, nvec) == 0,
          '18.35 d/ds rho = (1 - ak) v + a kappa b is orthogonal to n')
    check(p2 == (-a * k1, (1 - a * k) * k - a * x ** 2, a * D3(x)),
          '18.35 d^2/ds^2 rho = (1 - ak) k n - a k\' v + a kappa\' b - a '
          'kappa^2 n')
    refuted(p2 == ((1 - a * k) * k + a * k1, -a * x ** 2, a * D3(x)),
            '18.35 printed (1 - ak) k v + a k\' v + a kappa\' b - a kappa^2 n')
    check(cross(p2, nvec) == (-a * D3(x), 0, -a * k1)
          and det3(p1, p2, nvec) == 0
          and -a * k1 / (1 - a * k) == a * D3(x) / (a * x),
          '18.35 (d^2/ds^2 rho) x n = -a k\' b - kappa\' a v; rho\', rho\'\', '
          'n are coplanar; -ak\'/(1 - ak) = a kappa\'/(a kappa)')

    # 18.36: constant curvature K, a = 1/K, b = 0
    F4, g4, D4 = frenet('K')
    K, x = g4['K'], g4['x0']
    Dv = frenet_dvec(D4, K, x)
    p1 = add((1, 0, 0), Dv((F4(0), 1 / K, F4(0))))
    check(dot(p1, nvec) == 0 and det3(p1, Dv(p1), nvec) == 0,
          '18.36 a = 1/k, b = 0: r + n/k is a Bertrand mate')

    # 18.37: e of unit speed on the sphere, r' = a e + c e x e'
    F5 = PolynomialRing(QQ, 'l0,l1,l2,a,c').fraction_field()
    l0, l1, l2, a, c = F5.gens()
    D5 = make_D(F5, {'l0': l1, 'l1': l2, 'l2': 0, 'a': 0, 'c': 0})
    Dv = sphere_dvec(D5, 1, l0)
    d1 = (a, F5(0), c)
    d2 = Dv(d1)
    k2, kap = k2_kappa(d1, d2, Dv(d2))
    kk = (a - c * l0) / (a ** 2 + c ** 2)
    check(k2 == kk ** 2 and kap == (a * l0 + c) / (a ** 2 + c ** 2)
          and a * kk + c * kap == 1,
          '18.37 r\' = a e + c e x e\': k = |a - c lambda|/(a^2 + c^2), '
          'kappa = (a lambda + c)/(a^2 + c^2), a k + c kappa = 1')

    # 18.39: rho = r + lambda b
    F6, g6, D6 = frenet('l0,l1', lambda g: {'l0': g['l1']})
    k, x, l0, l1 = g6['k0'], g6['x0'], g6['l0'], g6['l1']
    Dv = frenet_dvec(D6, k, x)
    p1 = add((1, 0, 0), Dv((F6(0), F6(0), l0)))
    check(p1 == (1, -l0 * x, l1),
          '18.39 <b, d/ds rho> = lambda\': lambda is constant')
    p2 = Dv((F6(1), -l0 * x, F6(0)))
    check(p2 == (l0 * x * k, k - l1 * x - l0 * g6['x1'], -l0 * x ** 2),
          '18.39 d^2/ds^2 rho = k n - lambda\' kappa n - lambda kappa\' n + '
          'lambda kappa k v - lambda kappa^2 b, <rho\'\', b> = -lambda '
          'kappa^2')

    # 18.40: rho = r + lambda n
    p1 = add((1, 0, 0), Dv((F6(0), l0, F6(0))))
    check(p1 == (1 - l0 * k, l1, l0 * x),
          '18.40 d/ds rho = v + lambda(-k v + kappa b) + lambda\' n')
    F7, g7, D7 = frenet('L')
    k, k1, x, x1, L = g7['k0'], g7['k1'], g7['x0'], g7['x1'], g7['L']
    p2 = frenet_dvec(D7, k, x)((1 - L * k, F7(0), L * x))
    check(p2 == (-L * k1, k - L * k ** 2 - L * x ** 2, L * x1),
          '18.40 d^2/ds^2 rho = -lambda k\' v + (k - lambda k^2 - lambda '
          'kappa^2) n + lambda kappa\' b')
    refuted(p2 == (-L * x1, k - L * k ** 2 - L * x ** 2, L * x1),
            '18.40 printed -lambda kappa\' v')

    # 18.42: gamma2 = (a cos t, a sin t, b t), gamma1 = (-b cos t, -b sin t,
    # a t)/c, c^2 = a^2 + b^2
    I, F8, g8 = trig('a,b,cc,T', lambda g: [g['cc'] ** 2 - g['a'] ** 2
                                            - g['b'] ** 2])
    a, b, cc, T, c, s = (g8[n] for n in ('a', 'b', 'cc', 'T', 'c', 's'))
    D8 = make_D(F8, {'a': 0, 'b': 0, 'cc': 0, 'T': 1, 'c': -s, 's': c})

    def frame(r):
        d1 = Dvec(D8, r)
        d2 = Dvec(D8, d1)
        bb = cross(d1, d2)
        return d1, bb, cross(bb, d1), k2_kappa(d1, d2, Dvec(D8, d2))
    v2, b2, n2, (k22, kap2) = frame((a * c, a * s, b * T))
    v1, b1, n1, (k12, kap1) = frame(scale(1 / cc, (-b * c, -b * s, a * T)))
    check(parallel(I, v1, b2) and parallel(I, b1, v2)
          and parallel(I, n1, n2),
          '18.42 helices: tangents of gamma1 || binormals of gamma2, '
          'binormals of gamma1 || tangents of gamma2, normals parallel')
    check(vanishes(I, k12 * k22 - kap1 ** 2 * kap2 ** 2),
          '18.42 k1 k2 = |kappa1 kappa2|, i.e. k1/|kappa1| = |kappa2|/k2')
    refuted(vanishes(I, k12 * kap1 ** 2 - k22 * kap2 ** 2),
            '18.42 printed k1/k2 = |kappa2|/|kappa1| (holds only for '
            'a^2 + b^2 = 1)')
    # in general: gamma1' = sg b2 in the natural parameter of gamma2
    F9, g9, D9 = frenet('sg0,sg1', lambda g: {'sg0': g['sg1']})
    k, x, sg = g9['k0'], g9['x0'], g9['sg0']
    Dv = frenet_dvec(D9, k, x)
    d1 = (F9(0), F9(0), sg)
    d2 = Dv(d1)
    k12, kap1 = k2_kappa(d1, d2, Dv(d2))
    bb = cross(d1, d2)
    check(cross(bb, (1, 0, 0)) == (0, 0, 0)
          and cross(cross(bb, d1), (0, 1, 0)) == (0, 0, 0)
          and k12 == x ** 2 / sg ** 2 and kap1 ** 2 == k ** 2 / sg ** 2,
          '18.42 in general (gamma1\' = sigma b2): b1 || v2, n1 || n2, '
          'k1 = |kappa2|/|sigma|, |kappa1| = k2/|sigma|, so k1 k2 = '
          '|kappa1 kappa2|')


# ---------------------------------------------------------------------------
# 18.54-18.57, 18.65-18.69, 18.72, 18.77: involutes, pedals, spheres.

def involutes_spheres():
    F, g, D = frenet('S', lambda g: {'S': 1})
    k, x, S = g['k0'], g['x0'], g['S']
    Dv = frenet_dvec(D, k, x)
    p1 = add((1, 0, 0), Dv((-S, F(0), F(0))))
    p2 = Dv(p1)
    k2, kap = k2_kappa(p1, p2, Dv(p2))
    check(p1 == (0, -S * k, 0)
          and k2 == (k ** 2 + x ** 2) / (S ** 2 * k ** 2),
          '18.54 the involute r - s v: k* = sqrt(k^2 + kappa^2)/|sk|')
    check(kap == x ** 2 / (S * k * (k ** 2 + x ** 2)) * D(k / x),
          '18.54, 18.55 kappa* = kappa^2 (k/kappa)\'/(sk(k^2 + kappa^2)), '
          '0 for a slope line')
    F2, g2, D2 = frenet('a0,S', lambda g: {'S': 1})
    p1 = add((1, 0), plane_dvec(D2, g2['k0'])((g2['a0'] - g2['S'], F2(0))))
    check(p1[0] == 0,
          '18.77 r2 = r1 + (a0 - s) v has r2\' = (a0 - s) k n, orthogonal '
          'to v')

    G = PolynomialRing(QQ, 'x,y,z,x1,y1,z1').fraction_field()
    r, r1 = G.gens()[:3], G.gens()[3:]
    rho = add(r, scale(dot(r, r1) / dot(r1, r1), r1), -1)
    check(dot(rho, r1) == 0 and cross(add(rho, r, -1), r1) == (0, 0, 0),
          '18.56 the pedal rho = r - r\' <r, r\'>/|r\'|^2')
    I, F3, g3 = trig('a,h,T')
    a, h, T, c, s = (g3[n] for n in ('a', 'h', 'T', 'c', 's'))
    D3 = make_D(F3, {'a': 0, 'h': 0, 'T': 1, 'c': -s, 's': c})
    r = (a * c, a * s, h * T)
    d1 = Dvec(D3, r)
    rho = add(r, scale(dot(r, d1) / dot(d1, d1), d1), -1)
    m = h ** 2 * T / (a ** 2 + h ** 2)
    printed = (a * (c + m * s), a * (s - m * c),
               a ** 2 * h * T / (a ** 2 + h ** 2))
    check(all_vanish(I, add(rho, printed, -1))
          and vanishes(I, rho[0] ** 2 / a ** 2 + rho[1] ** 2 / a ** 2
                       - h ** 2 * rho[2] ** 2 / a ** 4 - 1),
          '18.57 the pedal of the helix and the hyperboloid')

    # 18.65 а): (t - sin t, 1 - cos t, sin t) at t = 0
    I, F4, g4 = trig('T')
    T, c, s = g4['T'], g4['c'], g4['s']
    D4 = make_D(F4, {'T': 1, 'c': -s, 's': c})
    r = (T - s, 1 - c, s)
    d1 = Dvec(D4, r)
    d2 = Dvec(D4, d1)
    at0 = {'T': F4(0), 'c': F4(1), 's': F4(0)}
    r0, d10, d20 = (vsub(F4, v, at0) for v in (r, d1, d2))
    b0 = cross(d10, d20)
    check(b0 == (-1, 0, 0) and dot(d10, d10) == 1 and dot(b0, b0) == 1,
          '18.65 а) b = (-1, 0, 0)')
    check(centre3(r0, d10, d20) == (0, 1, 0)
          and dot(d10, d10) ** 3 / dot(b0, b0) == 1 and r0 == (0, 0, 0),
          '18.65 а) centre (0, 1, 0), radius 1, the plane x = 0')
    refuted(cross(b0, (0, 0, 1)) == (0, 0, 0),
            '18.65 а) printed plane xOy as the osculating plane')
    # б): (2t, ln t, t^2) at t = 1; Lg = ln t
    F5 = PolynomialRing(QQ, 't,Lg').fraction_field()
    t, Lg = F5.gens()
    D5 = make_D(F5, {'t': 1, 'Lg': 1 / t})
    r = (2 * t, Lg, t ** 2)
    d1 = Dvec(D5, r)
    d2 = Dvec(D5, d1)
    at1 = {'t': F5(1), 'Lg': F5(0)}
    r0, d10, d20 = (vsub(F5, v, at1) for v in (r, d1, d2))
    bb = cross(d10, d20)
    check(centre3(r0, d10, d20) == (F5(1) / 2, -3, 4)
          and dot(d10, d10) ** 3 / dot(bb, bb) == F5(81) / 4
          and cross(bb, (2, -2, -1)) == (0, 0, 0)
          and dot((2, -2, -1), r0) - 3 == 0,
          '18.65 б) (x - 1/2)^2 + (y + 3)^2 + (z - 4)^2 = 81/4, 2x - 2y - z '
          '- 3 = 0')

    # 18.66
    F6 = PolynomialRing(QQ, 't').fraction_field()
    t = F6.gen()
    D6 = make_D(F6, {'t': 1})
    r = (t, t ** 2, t ** 3)
    d1 = Dvec(D6, r)
    d2 = Dvec(D6, d1)
    cc = cross(d1, d2)
    check(dot(d1, d1) ** 3 / dot(cc, cc)
          == (1 + 4 * t ** 2 + 9 * t ** 4) ** 3
          / (36 * t ** 4 + 36 * t ** 2 + 4),
          '18.66 R = (1 + 4t^2 + 9t^4)^(3/2)/(36t^4 + 36t^2 + 4)^(1/2)')
    check(fsub(F6, osc_sphere_R2(D6, d1, d2, Dvec(D6, d2)), {'t': F6(0)})
          == F6(1) / 4,
          '18.66 the osculating sphere at t = 0 has radius 1/2')

    # 18.67
    I, F7, g7 = trig('a,h,T')
    a, h, T, c, s = (g7[n] for n in ('a', 'h', 'T', 'c', 's'))
    D7 = make_D(F7, {'a': 0, 'h': 0, 'T': 1, 'c': -s, 's': c})
    r = (a * c, a * s, h * T)
    d1 = Dvec(D7, r)
    d2 = Dvec(D7, d1)
    check(vanishes(I, osc_sphere_R2(D7, d1, d2, Dvec(D7, d2))
                   - ((a ** 2 + h ** 2) / a) ** 2),
          '18.67 а) the helix: (a^2 + h^2)/a')
    # 18.69: the centres; R is constant, so the centre is r + R n
    m = centre3(r, d1, d2)
    check(all_vanish(I, add(m, (-(h ** 2 / a) * c, -(h ** 2 / a) * s,
                                h * T), -1))
          and vanishes(I, m[0] ** 2 + m[1] ** 2 - h ** 4 / a ** 2)
          and D7(m[2]) == h,
          '18.69 the centres (-(h^2/a) cos t, -(h^2/a) sin t, ht): a helix '
          'on x^2 + y^2 = h^4/a^2 rising by 2 pi h per turn, as the given '
          'one')
    refuted(not (RIF(2 * pi) > 1),
            '18.69 printed "шаг 1": for h = 1 the pitch is 2 pi > 1')
    I, F8, g8 = ring('T,p,q', lambda g: [g['q'] ** 2 - 2])
    T, p, q = g8['T'], g8['p'], g8['q']
    D8 = make_D(F8, {'T': 1, 'p': p, 'q': 0})
    r = (p, 1 / p, q * T)
    d1 = Dvec(D8, r)
    d2 = Dvec(D8, d1)
    check(vanishes(I, osc_sphere_R2(D8, d1, d2, Dvec(D8, d2))
                   - (p + 1 / p) ** 4 * (F8(1) / 2 + (p - 1 / p) ** 2)),
          '18.67 б) (e^t + e^-t)^2 sqrt(1/2 + (e^t - e^-t)^2)')
    I, F9, g9 = trig('p')
    p, c, s = g9['p'], g9['c'], g9['s']
    D9 = make_D(F9, {'p': p, 'c': -s, 's': c})
    r = (p * s, p * c, p)
    d1 = Dvec(D9, r)
    d2 = Dvec(D9, d1)
    check(vanishes(I, osc_sphere_R2(D9, d1, d2, Dvec(D9, d2)) - 18 * p ** 2),
          '18.67 в) 3 sqrt(2) e^t')

    # 18.72: jets of r at t0
    G = PolynomialRing(QQ, ['%s%d' % (v, i) for i in range(1, 5)
                            for v in 'xyz'] + ['h'])
    gens = G.gens()
    j = [gens[3 * i:3 * i + 3] for i in range(4)]
    h = gens[-1]
    delta = tuple(sum(h ** (i + 1) / factorial_(i + 1) * j[i][q]
                      for i in range(4)) for q in range(3))
    phi = det3(delta, j[0], j[1])
    co = [phi.coefficient({h: e}) for e in (1, 2, 3)]
    check(co[0] == 0 and co[1] == 0
          and co[2] == det3(j[2], j[0], j[1]) / 6
          and co[2] == -det3(j[2], j[1], j[0]) / 6,
          '18.72 phi(t) = -(1/6) |r\'\'\'; r\'\'; r\'| (t - t0)^3 + ...: the '
          'printed determinant vanishes, so the torsion is 0')


def factorial_(n):
    out = 1
    for i in range(2, n + 1):
        out *= i
    return out


# ---------------------------------------------------------------------------
# 18.74-18.76: caustics.

def caustics():
    # natural parameter: P = <r, v>, Q = <r, n>
    F = PolynomialRing(QQ, 'k0,k1,P,Q').fraction_field()
    k, k1, P, Q = F.gens()
    D = make_D(F, {'k0': k1, 'k1': 0, 'P': 1 + k * Q, 'Q': -k * P})
    Dv = plane_dvec(D, k)
    check(Dv((P, Q)) == (1, 0), '18.74 (P v + Q n)\' = v')
    d = (P, -Q)                    # the ray from O reflected in the tangent
    lam = Q / (2 * k * (P ** 2 + Q ** 2) + Q)
    mu = -lam
    check(det2(add((1, 0), scale(mu, Dv(d))), d) == 0
          and scale(lam, (-P, Q)) == scale(mu, d),
          '18.74 R = r + <r, n>/(2k|r|^2 + <r, n>)(<r, n> n - <r, v> v) lies '
          'on the reflected ray and on the envelope')
    I, F2, g2 = ring('k0,Ev,En', lambda g: [g['Ev'] ** 2 + g['En'] ** 2 - 1])
    k, Ev, En = g2['k0'], g2['Ev'], g2['En']
    D2 = make_D(F2, {'k0': 0, 'Ev': k * En, 'En': -k * Ev})
    Dv = plane_dvec(D2, k)
    d = (Ev, -En)
    mu = -En / (2 * k)
    check(vanishes(I, det2(add((1, 0), scale(mu, Dv(d))), d))
          and scale(En / (2 * k), (-Ev, En)) == scale(mu, d),
          '18.76 R = r + (<e, n>/(2k))(n <e, n> - v <e, v>) lies on the '
          'reflected ray and on the envelope')

    # any parameter: q = |r'|
    I, F3, g3 = ring('x,y,x1,y1,x2,y2,q,l,m', lambda g: [
        g['q'] ** 2 - g['x1'] ** 2 - g['y1'] ** 2,
        g['l'] ** 2 + g['m'] ** 2 - 1])
    x, y, x1, y1, x2, y2, q, l, m = (g3[n] for n in
                                     ('x', 'y', 'x1', 'y1', 'x2', 'y2', 'q',
                                      'l', 'm'))
    r, d1, d2, e = (x, y), (x1, y1), (x2, y2), (l, m)
    v = scale(1 / q, d1)
    n = scale(1 / q, J(d1))
    k = det2(d1, d2) / q ** 3
    P, Q = dot(r, v), dot(r, n)
    nat = add(r, scale(Q / (2 * k * dot(r, r) + Q),
                       add(scale(Q, n), scale(P, v), -1)))

    def f75(r, d1, d2, oriented=True):
        rc = det2(d1, r)
        ab = rc if oriented else abs(rc)
        return add(r, scale(rc / (2 * dot(r, r) * det2(d1, d2)
                                  + rc * dot(d1, d1)),
                            add(scale(ab, J(d1)), scale(dot(r, d1), d1),
                                -1)))
    check(all_vanish(I, add(nat, f75(r, d1, d2), -1)),
          '18.75 R = r + (r\' x r)/(2|r|^2(r\' x r\'\') + (r\' x r)|r\'|^2)'
          '((r\' x r)[r\'] - <r, r\'> r\') with oriented r\' x r and '
          '[r\'] = J r\'')
    circ = ((QQ(1), QQ(0)), (QQ(0), QQ(1)), (QQ(-1), QQ(0)))
    check(f75(*circ) == (0, 0),
          '18.75 the unit circle, source at its centre: the caustic is the '
          'centre')
    refuted(f75(*circ, oriented=False) == (0, 0),
            '18.75 printed |r\' x r| (gives (2, 0))')

    Ev, En = dot(e, v), dot(e, n)
    nat = add(r, scale(En / (2 * k), add(scale(En, n), scale(Ev, v), -1)))

    def f76(r, d1, d2, e, abs_num=False, abs_den=False):
        """abs_num, abs_den: the printed |r' x e| in the bracket and
        |r' x r''| in the denominator."""
        rc = det2(d1, e)
        c2 = det2(d1, d2)
        rc_in = abs(rc) if abs_num else rc
        c2 = abs(c2) if abs_den else c2
        return add(r, scale(rc / (2 * c2),
                            add(scale(rc_in, J(d1)), scale(dot(d1, e), d1),
                                -1)))
    check(all_vanish(I, add(nat, f76(r, d1, d2, e), -1)),
          '18.76 R = r + (r\' x e)/(2(r\' x r\'\'))((r\' x e)[r\'] - <r\', e> '
          'r\') with oriented values')
    F4 = PolynomialRing(QQ, 'x,f,f1,f2,l,m').fraction_field()
    x, f, f1, f2, l, m = F4.gens()
    Xp = (x - (m - l * f1) ** 2 / (2 * f2) * f1
          - (m - l * f1) * (l + m * f1) / (2 * f2))
    Yp = (f + (m - l * f1) ** 2 / (2 * f2)
          - (m - l * f1) * (l + m * f1) / (2 * f2) * f1)
    check(f76((x, f), (F4(1), f1), (F4(0), f2), (l, m)) == (Xp, Yp),
          '18.76 y = f(x): the printed X, Y')
    # y = x^2 at (1, 1), rays e = (0, -1): traced as (t, t^2) at t = 1 and
    # as (-t, t^2) at t = -1
    focus = (0, QQ(1) / 4)
    par = ((QQ(1), QQ(1)), (QQ(1), QQ(2)), (QQ(0), QQ(2)), (QQ(0), QQ(-1)))
    back = ((QQ(1), QQ(1)), (QQ(-1), QQ(-2)), (QQ(0), QQ(2)),
            (QQ(0), QQ(-1)))
    check(f76(*par) == focus and f76(*back) == focus,
          '18.76 y = x^2, e = (0, -1): the focus (0, 1/4) for both '
          'orientations')
    refuted(f76(*par, abs_num=True, abs_den=True) == focus,
            '18.76 printed |r\' x e|, |r\' x r\'\'| (gives (1, -1/4))')
    refuted(f76(*par, abs_num=True) == focus,
            '18.76 printed |r\' x e| in the bracket alone')
    refuted(f76(*back, abs_den=True) == focus,
            '18.76 printed |r\' x r\'\'| in the denominator alone (gives '
            '(2, 7/4))')


# ---------------------------------------------------------------------------
# 18.78-18.92: evolutes and involutes.

def evolutes():
    # а) the ellipse; Sa = arc, q = |r'|
    I, F, g = trig('a,b,Sa,q,Cc', lambda g: [
        g['q'] ** 2 - g['a'] ** 2 * g['s'] ** 2 - g['b'] ** 2 * g['c'] ** 2])
    a, b, Sa, q, Cc, c, s = (g[n] for n in ('a', 'b', 'Sa', 'q', 'Cc', 'c',
                                            's'))
    D = make_D(F, {'a': 0, 'b': 0, 'Cc': 0, 'Sa': q, 'c': -s, 's': c,
                   'q': (a ** 2 - b ** 2) * s * c / q})
    r = (a * c, b * s)
    d1 = Dvec(D, r)
    d2 = Dvec(D, d1)
    check(all_vanish(I, add(centre2(r, d1, d2),
                            ((a ** 2 - b ** 2) / a * c ** 3,
                             (b ** 2 - a ** 2) / b * s ** 3), -1)),
          '18.78 а) evolute of the ellipse')
    check(vanishes(I, plane_R2(d1, d2) - q ** 6 / (a * b) ** 2)
          and vanishes(I, dot(d1, d1) - q ** 2),
          '18.78 а) R = (a^2 sin^2 t + b^2 cos^2 t)^(3/2)/(ab), s\' = '
          'sqrt(a^2 sin^2 t + b^2 cos^2 t)')
    X = (a * c + (Sa - Cc) * a * s / q, b * s - (Sa - Cc) * b * c / q)
    check(vanishes(I, dot(Dvec(D, X), d1)),
          '18.78 а) the printed involute is orthogonal to the tangents')

    I, F, g = ring('a,b,C,S', lambda g: [g['C'] ** 2 - g['S'] ** 2 - 1])
    a, b, C, S = (g[n] for n in ('a', 'b', 'C', 'S'))
    D = make_D(F, {'a': 0, 'b': 0, 'C': S, 'S': C})
    r = (a * C, b * S)
    d1 = Dvec(D, r)
    d2 = Dvec(D, d1)
    check(all_vanish(I, add(centre2(r, d1, d2),
                            ((a ** 2 + b ** 2) / a * C ** 3,
                             -(a ** 2 + b ** 2) / b * S ** 3), -1))
          and vanishes(I, plane_R2(d1, d2) - (a ** 2 * S ** 2
                                              + b ** 2 * C ** 2) ** 3
                       / (a * b) ** 2),
          '18.78 б) evolute and R of the hyperbola')

    F = PolynomialRing(QQ, 'p,t').fraction_field()
    p, t = F.gens()
    D = make_D(F, {'p': 0, 't': 1})
    r = (t, t ** 2 / (2 * p))
    d1 = Dvec(D, r)
    d2 = Dvec(D, d1)
    check(centre2(r, d1, d2) == (-t ** 3 / p ** 2, p + 3 * t ** 2 / (2 * p))
          and plane_R2(d1, d2) == p ** 2 * (1 + t ** 2 / p ** 2) ** 3,
          '18.78 в) evolute and R of the parabola')

    I, F, g = trig('a,T,PI')
    a, T, PI, c, s = (g[n] for n in ('a', 'T', 'PI', 'c', 's'))
    D = make_D(F, {'a': 0, 'T': 1, 'PI': 0, 'c': -s, 's': c})
    r = (a * (T - s), a * (1 - c))
    d1 = Dvec(D, r)
    d2 = Dvec(D, d1)
    # t' = t + pi: sin t' = -sin t, cos t' = -cos t
    printed = (-a * PI + a * ((T + PI) - (-s)), -2 * a + a * (1 - (-c)))
    check(all_vanish(I, add(centre2(r, d1, d2), printed, -1))
          and vanishes(I, plane_R2(d1, d2) - 8 * a ** 2 * (1 - c)),
          '18.78 г) the evolute is the shifted cycloid, R = 4a|sin(t/2)|')

    I, F, g = trig('a')
    a, c, s = g['a'], g['c'], g['s']
    D = make_D(F, {'a': 0, 'c': -s, 's': c})
    r = (a * (1 + c) * c, a * (1 + c) * s)
    d1 = Dvec(D, r)
    d2 = Dvec(D, d1)
    ev = centre2(r, d1, d2)
    check(all_vanish(I, add(ev, (a / 3 * (c - c ** 2 + 2),
                                 a / 3 * (1 - c) * s), -1))
          and vanishes(I, plane_R2(d1, d2) - 16 * a ** 2 / 9 * (1 + c) / 2),
          '18.78 д) evolute of the cardioid, R = (4a/3)|cos(phi/2)|')
    # phi = pi - t: cos phi = -cos t, sin phi = sin t
    ev_t = vsub(F, ev, {'c': -c, 's': s})
    XY = (-(ev_t[0] - 2 * a / 3), ev_t[1])
    check(all_vanish(I, add(XY, (a / 3 * (1 + c) * c, a / 3 * (1 + c) * s),
                            -1)),
          '18.78 д) X = -(x - 2a/3), Y = y: the cardioid r = (a/3)(1 + cos t)')

    F = PolynomialRing(QQ, 'a,X,p').fraction_field()
    a, X, p = F.gens()
    D = make_D(F, {'a': 0, 'X': 1, 'p': p / a})
    ch, sh = (p + 1 / p) / 2, (p - 1 / p) / 2
    r = (X, a * ch)
    d1 = Dvec(D, r)
    d2 = Dvec(D, d1)
    check(centre2(r, d1, d2) == (X - a * sh * ch, 2 * a * ch)
          and plane_R2(d1, d2) == a ** 2 * ch ** 4,
          '18.78 е) evolute and R = a ch^2(x/a) of the catenary')
    arc = a * sh
    inv = add(r, scale(arc / ch, d1), -1)
    sint, cost = 1 / ch, -sh / ch
    check(D(arc) ** 2 == dot(d1, d1) and sint ** 2 + cost ** 2 == 1
          and sint / (1 + cost) == p
          and inv == (a * (X / a + cost), a * sint),
          '18.78 е) the involute through the vertex is (a(ln tg(t/2) + '
          'cos t), a sin t), cos t = -th(x/a)')

    I, F, g = trig('a,f,w,Lg,Cc', lambda g: [g['w'] ** 2 - 1 - g['f'] ** 2])
    a, f, w, Lg, Cc, c, s = (g[n] for n in ('a', 'f', 'w', 'Lg', 'Cc', 'c',
                                            's'))
    D = make_D(F, {'a': 0, 'Cc': 0, 'f': 1, 'w': f / w, 'Lg': 1 / w,
                   'c': -s, 's': c})
    check(vanishes(I, D(f + w) / (f + w) - 1 / w),
          '18.78 ж) (ln(phi + sqrt(1 + phi^2)))\' = 1/sqrt(1 + phi^2)')
    r = (a * f * c, a * f * s)
    d1 = Dvec(D, r)
    d2 = Dvec(D, d1)
    ev = centre2(r, d1, d2)
    good = (a * f * c / (f ** 2 + 2) - a * (f ** 2 + 1) / (f ** 2 + 2) * s,
            a * f * s / (f ** 2 + 2) + a * (f ** 2 + 1) / (f ** 2 + 2) * c)
    check(all_vanish(I, add(ev, good, -1))
          and vanishes(I, plane_R2(d1, d2) - a ** 2 * w ** 6
                       / (2 + f ** 2) ** 2),
          '18.78 ж) evolute of r = a phi, R = a(1 + phi^2)^(3/2)/(2 + phi^2)')
    refuted(vanishes(I, ev[0] - (a * f * c / (f ** 2 + 2)
                                 - a * f ** 2 / (f ** 2 + 2) * s)),
            '18.78 ж) printed a(phi^2)/(phi^2 + 2)')
    arc = a / 2 * (f * w + Lg)
    inv = (a * f * c - (Cc + arc) * (c - f * s) / w,
           a * f * s - (Cc + arc) * (s + f * c) / w)
    check(vanishes(I, D(arc) ** 2 - dot(d1, d1))
          and vanishes(I, dot(Dvec(D, inv), d1)),
          '18.78 ж) s\' = |r\'| and the printed involute is orthogonal to '
          'the tangents')

    # 18.79
    I, F, g = trig('L,P')
    L, P, c, s = g['L'], g['P'], g['c'], g['s']
    D = make_D(F, {'L': 0, 'P': L * P, 'c': -s, 's': c})
    r = (P * c, P * s)
    d1 = Dvec(D, r)
    check(all_vanish(I, add(centre2(r, d1, Dvec(D, d1)),
                            (-P * L * s, P * L * c), -1)),
          '18.79 evolute x = -a^phi ln a sin phi, y = a^phi ln a cos phi')
    av, ph, Lv = var('a_, phi_, L_')
    assume(av > 0)
    check(zero(av ** (-pi / 2) * log(av) * av ** (pi / 2 + ph)
               * cos(pi / 2 + ph) + av ** ph * log(av) * sin(ph))
          and zero(av ** (-pi / 2) * log(av) * av ** (pi / 2 + ph)
                   * sin(pi / 2 + ph) - av ** ph * log(av) * cos(ph)),
          '18.79 the printed rewriting with a^(-pi/2) ln a')
    forget()
    # a = e^L; the turn by theta of r0(phi0) is the evolute point at phi
    ev = (-Lv * exp(Lv * ph) * sin(ph), Lv * exp(Lv * ph) * cos(ph))
    for sign in (1, -1):
        assume(sign * Lv > 0)
        th = sign * pi / 2 - log(sign * Lv) / Lv
        ph0 = ph + log(sign * Lv) / Lv
        turned = (exp(Lv * ph0) * cos(ph0 + th),
                  exp(Lv * ph0) * sin(ph0 + th))
        check(zero(turned[0] - ev[0]) and zero(turned[1] - ev[1]),
              '18.79 the evolute is the spiral turned by %s'
              % ('pi/2 - ln(ln a)/ln a (a > 1)' if sign > 0
                 else '-pi/2 - ln(-ln a)/ln a (0 < a < 1)'))
        forget()
    # printed pi/2: R_(pi/2) r0 and the evolute have, at equal polar angles
    # (mod 2 pi), radii in the ratio L a^(-2 pi n); for a = e^2, L = 2 this
    # is 2 e^(-4 pi n) != 1: n = 0 gives 2, and |4 pi n| >= 4 pi > ln 2
    refuted(QQ(2) == 1 or not (RIF(4 * pi) > RIF(log(2))),
            '18.79 printed turn by pi/2 (a = e^2)')

    # 18.80 и)
    tv, r0v, p0v = var('t_, r0_, p0_')
    assume(tv > 0)
    check(zero(tv * r0v - r0v * exp((p0v + log(tv)) - p0v)),
          '18.80 и) the orbit (t r0, phi0 + ln t) is r = r0 e^(phi - phi0)')
    forget()
    refuted(not (RIF(log(2)) < 1),
            '18.80 и) "every logarithmic spiral": r = 2^phi has (r e^-phi)\' '
            '= (ln 2 - 1) r e^-phi != 0, so it is no orbit')

    # 18.82
    I, F, g = trig('a,Cc,T')
    a, Cc, T, c, s = (g[n] for n in ('a', 'Cc', 'T', 'c', 's'))
    D = make_D(F, {'a': 0, 'Cc': 0, 'T': 1, 'c': -s, 's': c})
    r = (a * c, a * s)
    inv = (a * c + (a * T - Cc) * s, a * s - (a * T - Cc) * c)
    check(all_vanish(I, add(inv, add(r, scale(a * T - Cc, (-s, c)), -1), -1))
          and vanishes(I, dot(Dvec(D, inv), Dvec(D, r))),
          '18.82 the involute of the circle r - (at - C) v')

    # 18.83, 18.84: c, s = cos, sin of u = t/6; q = sqrt 3
    I, F, g = trig('rr,q', lambda g: [g['q'] ** 2 - 3])
    rr, q, c, s = g['rr'], g['q'], g['c'], g['s']
    D = make_D(F, {'rr': 0, 'q': 0, 'c': -s / 6, 's': c / 6})

    def steiner(c, s):
        c2, s2 = c ** 2 - s ** 2, 2 * c * s
        c4, s4 = c2 ** 2 - s2 ** 2, 2 * c2 * s2
        return (2 * rr * c2 + rr * c4, 2 * rr * s2 - rr * s4)
    r = steiner(c, s)
    d1 = Dvec(D, r)
    d2 = Dvec(D, d1)
    s3 = 3 * s - 4 * s ** 3            # sin(t/2)
    check(vanishes(I, plane_R2(d1, d2) - 64 * rr ** 2 * s3 ** 2),
          '18.83 R^2 = 64 r^2 sin^2(t/2): R = 8r|sin(t/2)|')
    ev = centre2(r, d1, d2)
    # t - pi: u - pi/6
    sh = steiner(c * q / 2 + s / 2, s * q / 2 - c / 2)
    turned = (3 * (sh[0] / 2 - q * sh[1] / 2), 3 * (q * sh[0] / 2 + sh[1] / 2))
    check(all_vanish(I, add(ev, turned, -1)),
          '18.84 the evolute is the Steiner curve scaled by 3 and turned by '
          'pi/3: E(t) = 3 R_(pi/3) r(t - pi)')

    # 18.85: c, s = cos, sin of t/4; q = sqrt 2
    I, F, g = trig('R,q', lambda g: [g['q'] ** 2 - 2])
    R, q, c, s = g['R'], g['q'], g['c'], g['s']
    D = make_D(F, {'R': 0, 'q': 0, 'c': -s / 4, 's': c / 4})
    r = (R * c ** 3, R * s ** 3)
    d1 = Dvec(D, r)
    ev = centre2(r, d1, Dvec(D, d1))
    check(all_vanish(I, add(ev, (R * c * (c ** 2 + 3 * s ** 2),
                                 R * s * (s ** 2 + 3 * c ** 2)), -1)),
          '18.85 evolute R cos(t/4)(cos^2(t/4) + 3 sin^2(t/4)), ...')
    c2, s2 = c ** 2 - s ** 2, 2 * c * s     # cos, sin of t/2
    refuted(vanishes(I, ev[0] - R * c * (c ** 2 + 3 * s2 ** 2)),
            '18.85 printed 3 sin^2(t/2)')
    refuted(vanishes(I, ev[1] - R * s * (s ** 2 + 3 * c2 ** 2)),
            '18.85 printed 3 cos^2(t/2)')
    XY = ((ev[0] - ev[1]) / q, (ev[0] + ev[1]) / q)
    check(all_vanish(I, add(XY, (2 * R * ((c - s) / q) ** 3,
                                 2 * R * ((c + s) / q) ** 3), -1)),
          '18.85 X = (x - y)/sqrt 2, Y = (x + y)/sqrt 2 give 2R cos^3(t/4 + '
          'pi/4), 2R sin^3(t/4 + pi/4)')

    def astroid(A, x, y):
        return (x ** 2 + y ** 2 - A ** 2) ** 3 + 27 * A ** 2 * x ** 2 * y ** 2
    check(vanishes(I, astroid(R, *r)) and vanishes(I, astroid(2 * R, *XY)),
          '18.85 the evolute is an astroid of size 2R in axes turned by pi/4')
    refuted(vanishes(I, astroid(2 * R, *ev)),
            '18.85 printed problem: turned by pi/2 (the axis-parallel '
            'astroid of size 2R)')

    # 18.88, 18.89, 18.91: R = R0 with derivatives R1, R2
    F = PolynomialRing(QQ, 'R0,R1,R2,R3,Cc,S').fraction_field()
    R0, R1, R2, R3, Cc, S = F.gens()
    D = make_D(F, {'R0': R1, 'R1': R2, 'R2': R3, 'R3': 0, 'Cc': 0, 'S': 1})
    Dv = plane_dvec(D, 1 / R0)
    e1 = add((1, 0), Dv((F(0), R0)))
    e2 = Dv(e1)
    check(e1 == (0, R1) and dot(e1, e1) == R1 ** 2
          and plane_k2(e1, e2) == 1 / (R0 * R1) ** 2
          and R0 * R1 == D(R0 ** 2) / 2,
          '18.89, 18.91 а), в), г) the evolute r + R n: tangent || n, arc '
          'R + const, radius R R\' = (1/2)(R^2)\'')
    Rs = Cc - S
    check((Rs * D(Rs)) ** 2 == Rs ** 2,
          '18.88 R = C - s: the radius of the evolute equals R')

    # 18.92, 18.123: k = K constant
    F, g, D = frenet('K')
    K, x, x1 = g['K'], g['x0'], g['x1']
    Dv = frenet_dvec(D, K, x)
    p1 = add((1, 0, 0), Dv((F(0), 1 / K, F(0))))
    p2 = Dv(p1)
    cc = cross(p1, p2)
    k2, kap = k2_kappa(p1, p2, Dv(p2))
    check(p1 == (0, 0, x / K) and p2 == (0, -x ** 2 / K, x1 / K)
          and cc == (x ** 3 / K ** 2, 0, 0),
          '18.92 rho\' = (kappa/k) b, rho\'\' = (kappa/k)\' b - '
          '(kappa^2/k) n, rho\' x rho\'\' = (kappa^3/k^2) v')
    refuted(p2 == (0, -x ** 2 / K, 0),
            '18.92 printed rho\'\' without b')
    check(k2 == K ** 2 and kap == K ** 2 / x,
          '18.92 k* = k, kappa* = k^2/kappa')
    back = add((F(0), 1 / K, F(0)),
               scale(dot(p1, p1) / dot(cc, cc), cross(cc, p1)))
    check(back == (0, 0, 0),
          '18.123 the centres of curvature of gamma* lie on gamma')


# ---------------------------------------------------------------------------
# 18.94-18.97, 18.118, 18.119.

def misc():
    G = PolynomialRing(QQ, ['%s%d' % (v, i) for i in range(1, 5)
                            for v in 'xyz'] + ['h'])
    gens = G.gens()
    j = [gens[3 * i:3 * i + 3] for i in range(4)]
    h = gens[-1]
    delta = tuple(sum(h ** (i + 1) / factorial_(i + 1) * j[i][q]
                      for i in range(4)) for q in range(3))
    phi = dot(delta, cross(j[0], j[1]))
    co = [phi.coefficient({h: e}) for e in (1, 2, 3)]
    check(co[0] == 0 and co[1] == 0 and co[2] == det3(j[0], j[1], j[2]) / 6,
          '18.94 <r(t + h) - r(t), r\' x r\'\'> = (h^3/6)(r\', r\'\', '
          'r\'\'\') + O(h^4): the limit is |(r\', r\'\', r\'\'\')|/(6|r\' x '
          'r\'\'|)')
    F, g, D = frenet()
    k, x = g['k0'], g['x0']
    Dv = frenet_dvec(D, k, x)
    r1 = (F(1), F(0), F(0))
    r2 = Dv(r1)
    cc = cross(r1, r2)
    check(det3(r1, r2, Dv(r2)) == k ** 2 * x and dot(cc, cc) == k ** 2,
          '18.94 natural parameter: (1/6) k |kappa|')
    I, F, g = trig('T')
    T, c, s = g['T'], g['c'], g['s']
    D = make_D(F, {'T': 1, 'c': -s, 's': c})
    d1 = Dvec(D, (c, s, -T))
    d2 = Dvec(D, d1)
    dd = det3(d1, d2, Dvec(D, d2))
    cc = cross(d1, d2)
    check(vanishes(I, dd + 1) and vanishes(I, dot(cc, cc) - 2),
          '18.94 (cos t, sin t, -t): (r\', r\'\', r\'\'\') = -1, '
          '|r\' x r\'\'| = sqrt 2')
    # so the printed value is -1/(6 sqrt 2), while d/|dt|^3 >= 0
    refuted(QQ(-1) / 6 >= 0,
            '18.94 printed (1/6)(r\', r\'\', r\'\'\')/|r\' x r\'\'| as '
            'lim d/|dt|^3')

    I, F, g = trig('K1,K2', lambda g: [g['K1'] * g['c'] ** 2
                                       + g['K2'] * g['s'] ** 2])
    K1, K2, c, s = g['K1'], g['K2'], g['c'], g['s']
    check(vanishes(I, ((K2 - K1) * c * s) ** 2 + K1 * K2),
          '18.95 in an asymptotic direction the geodesic torsion satisfies '
          'tau_g^2 = -K')
    I, F, g = trig('u0,C,T')
    u0, C, T, c, s = (g[n] for n in ('u0', 'C', 'T', 'c', 's'))
    D = make_D(F, {'u0': 0, 'C': 0, 'T': 1, 'c': -s, 's': c})
    d1 = Dvec(D, (u0 * c, u0 * s, C * T))
    d2 = Dvec(D, d1)
    _, kap = k2_kappa(d1, d2, Dvec(D, d2))
    ru, rv = (c, s, F(0)), (-u0 * s, u0 * c, C)
    N = cross(ru, rv)
    ruv, rvv = (-s, c, F(0)), (-u0 * c, -u0 * s, F(0))
    Lt, Mt, Nt = F(0), dot(ruv, N), dot(rvv, N)
    K = (Lt * Nt - Mt ** 2) / (dot(ru, ru) * dot(rv, rv)
                               - dot(ru, rv) ** 2) ** 2
    check(vanishes(I, Nt) and vanishes(I, kap ** 2 + K),
          '18.95 helicoid: the helices u = const are asymptotic, torsion^2 = '
          '-K')

    I, F, g = trig('f0,f1,f2,g0,g1,g2')
    f0, f1, f2, g0, g1, g2, c, s = (g[n] for n in ('f0', 'f1', 'f2', 'g0',
                                                   'g1', 'g2', 'c', 's'))
    Du = make_D(F, {'f0': f1, 'f1': f2, 'f2': 0, 'g0': g1, 'g1': g2, 'g2': 0,
                    'c': 0, 's': 0})
    Dw = make_D(F, {'f0': 0, 'f1': 0, 'f2': 0, 'g0': 0, 'g1': 0, 'g2': 0,
                    'c': -s, 's': c})
    r = (f0 * c, f0 * s, g0)
    ru, rv = Dvec(Du, r), Dvec(Dw, r)
    N = cross(ru, rv)
    Lt, Mt, Nt = (dot(Dvec(Du, ru), N), dot(Dvec(Dw, ru), N),
                  dot(Dvec(Dw, rv), N))
    check(vanishes(I, Mt) and vanishes(I, Nt - f0 ** 2 * g1),
          '18.96 surface of revolution: M = 0, N = f^2 g\' (unnormalized), '
          'so K < 0 forces N != 0 and a parallel is never asymptotic')

    I, F, g = trig('T')
    c, s = g['c'], g['s']
    D = make_D(F, {'T': 0, 'c': -s, 's': c})
    check(all_vanish(I, add(Dvec(D, (c, s ** 2)), scale(s, (-1, 2 * c)),
                            -1)),
          '18.97 е) r\' = sin t (-1, 2 cos t): cusps at t = 0, pi')

    F = PolynomialRing(QQ, 'P,Q,R0').fraction_field()
    P, Q, R0 = F.gens()
    D = make_D(F, {'P': R0 + Q, 'Q': -P, 'R0': 0})
    h = -Q
    check(h + D(D(h)) == R0, '18.118 R(alpha) = h(alpha) + h\'\'(alpha)')

    G = PolynomialRing(QQ, 'x,y,x1,y1')
    x, y, x1, y1 = G.gens()
    check(det2((x, y), (x1, y1)) == -dot((x, y), J((x1, y1))),
          '18.119 (1/2)(x dy - y dx) = (1/2) h |r\'| dt = (1/2) h ds, h = '
          '-<r, n>')
    # the circle of radius 2, r = 2(cos t, sin t), h = 2, |r'| = 2
    area = 4 * pi
    check(QQ(1) / 2 * 2 * (2 * 2 * pi) / area == 1,
          '18.119 circle of radius 2: (1/2) of the integral of h ds = 4 pi')
    refuted(QQ(1) / 2 * 2 * (2 * pi) / area == 1,
            '18.119 printed (1/2) of the integral of h(t) dt over 0 <= t <= '
            '2 pi (gives 2 pi)')


plane_curvatures()
lines_planes()
slope_lines()
spheres()
bertrand()
involutes_spheres()
caustics()
evolutes()
misc()
print('ok section-18: %d checks' % COUNT[0])
