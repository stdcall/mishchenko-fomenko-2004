"""Exact checks of § 2 "Equations of curves and surfaces" (Sage).

Run: sage -python checks/sage/section-02.py (plain asserts; do not use -O).
The last line of the output is "ok section-02: N checks".

Book: A. S. Mishchenko, Yu. P. Solov'ev, A. T. Fomenko, Sbornik zadach po
differentsial'noi geometrii i topologii, 2nd ed., Fizmatlit, 2004: § 2,
pp. 17-20 (problems 2.1-2.26), answers pp. 245-250.  Pages are the printed
pages.  The expected values are the book's answers, written below as
literals read off the printed pages; our Typst source is not parsed.
Where the book is wrong, the printed reading is kept as a refuted check
(function `refuted`: the printed reading must fail) next to the corrected
one.

Conventions.  The items а), б), в), г), д), е), ж), з), и), к), л) of a
problem are written a), b), v), g), d), e), zh), z), i), k), l).  cos, sin
of an angle are polynomial variables c, s modulo
c^2 + s^2 = 1 with the derivation d/dt: c -> -k s, s -> k c for the angle
k t; angles with an irrational ratio (epicycloid, hypocycloid) get
independent pairs of variables, so the identities hold for all R, r.
Equalities are tested by reduction modulo the prime ideal of these
relations; the denominators met do not vanish identically.  Arbitrary
functions (phi(t) in 2.9, r(phi) in 2.10, f(alpha) in 2.21, the motion
in 2.11) are symbolic functions; their identities are exact symbolic
derivatives.  Explicit elementary functions (2.20) are handled in the
symbolic ring with the stated assumptions; the identity helper `zero`
uses principal branches only where the assumptions make the radicands
and the arguments of the logarithms positive.

What is checked (answers: 2.1-2.9 p. 245, 2.10-2.11 b) p. 246,
2.11 v)-2.13 p. 247, 2.14-2.20 d) p. 248, 2.20 e)-2.25 p. 249, 2.26
pp. 249-250):

  * 2.1, 2.2: r = a phi and r = r_0 e^(k phi), phi = omega t, from the
    motions described.
  * 2.3-2.5: the printed cycloid, epicycloid and hypocycloid are traced by
    a point at distance d (resp. r) from the centre of a circle that rolls
    without slipping: the centre path, the contact point on the fixed
    line or circle, the zero velocity of the contact point of the rolling
    disc, the rigid motion of M.
  * 2.6: r = mu(t) a + b with mu' = lambda; the four cases on one example
    each (limits of mu at the ends).
  * 2.7: r'' = a; the parabola with axis along a (a, b independent) and
    the ray traced twice (b = kappa a).
  * 2.8 a), b): the two printed expressions, as identities in the
    coordinates of r' and a.
  * 2.9: the components of r', r''; the plane cross product (the third
    coordinate of r' x r'') is 2 phi'^2 - phi phi'' (the printed
    |r' x r''| is this signed value, see the docstring of `section_2_9`);
    2 phi'^2 - phi phi'' = psi''/psi^3 for phi = 1/psi, so the solutions
    are 1/(a + b t); the printed a/(1 + b t) solves the equation, but the
    printed claim that every solution has this form is refuted by
    phi = 1/t (the line y = 1); the corrected family lies on the lines
    a x + b y = 1.
  * 2.10: the derivation of the printed answer step by step (d^2 r/dphi^2,
    the determinant, dp/dq = 2p/q + 1, p = a q^2 - q, the substitution
    1/r = xi) and that 1/r = C_1 sin(phi + C_2) is a line.
  * 2.11: a) d/dt (r x r') = r x r''; b) Binet's equation for the force
    F r of the problem: u^3 (u'' + u) = -F/(m c^2) (corrected; the
    printed u^2 is refuted on the Kepler orbit of v)); v) the vector
    identities of the solution and the conic |r| = |a|^2/(k - |b| cos phi)
    (with c = |a| it solves the corrected equation).
  * 2.12: the system x'' = a y', y'' = -a x', z'' = 0 and the printed
    solution; the initial data determine C_1, ..., C_6 (Jacobian -a^2), so
    every solution has the printed form; constant speed, curvature and
    torsion (a helix) for C_1 != 0, circles for C_1 = 0.
  * 2.13, 2.14, 2.16: explicit solutions with r(0) = r_0 or invariant
    curves (circles about the axis of omega; lines through the axis of e
    perpendicular to it; circles through O tangent to the axis of e) for a
    unit vector e given by a rational parametrization of the sphere (2.13,
    2.14) or e = k (2.16).
  * 2.15: with e = k the printed a e + e x r = -y i + x j + a e; it fails
    for |e| != 1 (printed reading refuted for e = 2k); the corrected
    reduction (a new parameter |e| t) and the integrals of the solution.
  * 2.17-2.19: the intersection points and the angles arctg 3, pi/4 and
    pi/2, arctg 3, exactly.
  * 2.20 a)-l): the derivative of each printed s is the integrand (and is
    >= 0 on the stated range), s vanishes at the lower limit; v), g):
    corrected forms, the printed ones refuted.
  * 2.21: |r'| = |f' + f'''|, and (f + f'')' = f' + f'''.
  * 2.22-2.25: the printed surfaces are the described surfaces of
    revolution / the helicoid (distance to the axis, the generating curve
    at u = 0, the screw motion of the line); the tractrix of 2.25 has the
    x-axis as asymptote and a tangent segment of length a.
  * 2.26: the torus, its Gaussian curvature cos theta/(R(a + R cos theta));
    the bitangent plane at (phi_0, theta_0), cos theta_0 = -R/a; the second
    point (phi_0 + pi, -theta_0) (corrected; the printed
    (phi_0 + pi, pi + theta_0) is refuted); for cos theta_0 > 0 the
    tangent plane meets the torus only at the point of contact; the plane
    section is exactly the union of the two printed circles; their radius
    a and the constant angle arcsin(R/a) with the parallels.

What these checks do NOT establish.  Uniqueness of solutions of the
differential equations (the curves found are all the curves) rests on the
uniqueness theorem for ordinary differential equations, not on
computation; 2.6 is checked on one example per case.  The criterion
"a regular curve is (part of) a line iff r' x r'' = 0" used in 2.9, 2.10
is not proved here.  In 2.12 the degenerate case C_3 = C_4 = 0 (a line
along H), in 2.14 the fact that a trajectory is a half-line of the
printed lines and in 2.16 the axis of e (also invariant) are remarks,
not corrections.  Figure 8 is not checked.
Nothing here compares our text with the printed book.
"""
from sage.all import (
    AA, QQ, SR, PolynomialRing, assume, cos, cosh, diff, exp, forget,
    function, limit, log, matrix, oo, pi, sin, sqrt, tan, vector,
)
from sage.rings.fraction_field import FractionField_generic

COUNT = [0]


def check(condition, label):
    """The book's statement (or our corrected reading) holds."""
    assert bool(condition), label
    COUNT[0] += 1


def refuted(condition, label):
    """The printed reading must fail: it is kept as a refuted check."""
    assert not bool(condition), 'printed reading unexpectedly holds: ' + label
    COUNT[0] += 1


def is_fraction(p):
    return isinstance(p.parent(), FractionField_generic)


def derivation(table):
    """A derivation given by the images of some generators."""
    def dpoly(f):
        out = f.parent().zero()
        for g, v in table.items():
            out += f.derivative(g) * v
        return out

    def d(p):
        if is_fraction(p):
            n, q = p.numerator(), p.denominator()
            return (dpoly(n) * q - n * dpoly(q)) / q**2
        return dpoly(p)
    return d


def vanishes(I, f):
    if is_fraction(f):
        f = f.numerator()
    return I.reduce(I.ring()(f)) == 0


def ring(names):
    R = PolynomialRing(QQ, names)
    return R, dict(zip(names, R.gens()))


def zero(expr):
    """An exact symbolic identity (principal branches; see the header)."""
    e = SR(expr).simplify_full()
    if bool(e == 0):
        return True
    e = e.exponentialize().simplify_full()
    if bool(e == 0):
        return True
    e = e.canonicalize_radical().simplify_full()
    if bool(e == 0):
        return True
    return bool(e.simplify_log().simplify_full() == 0)


def cross(u, v):
    return [u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2],
            u[0] * v[1] - u[1] * v[0]]


def dot(u, v):
    return sum(a * b for a, b in zip(u, v))


def rot(w):
    """Rotation of a plane vector by pi/2."""
    return (-w[1], w[0])


def rolling(I, D, C, P, M, omega, rho, d):
    """M is a point at distance d from the centre C of a circle of radius
    rho rolling without slipping (contact point P, angular velocity
    omega): P is on the circle, its velocity as a point of the disc is
    zero, and M moves rigidly with the disc."""
    vel = lambda X, Y: tuple(D(X[i]) + omega * rot(
        [Y[0] - X[0], Y[1] - X[1]])[i] for i in range(2))
    contact = vel(C, P)
    move = vel(C, M)
    return (vanishes(I, (P[0] - C[0])**2 + (P[1] - C[1])**2 - rho**2)
            and all(vanishes(I, e) for e in contact)
            and all(vanishes(I, D(M[i]) - move[i]) for i in range(2))
            and vanishes(I, (M[0] - C[0])**2 + (M[1] - C[1])**2 - d**2))


def unit_vector(R, p, q):
    """A unit vector of R^3 (all but one) from the rational
    parametrization of the sphere."""
    n = 1 + p**2 + q**2
    return [2 * p / n, 2 * q / n, (1 - p**2 - q**2) / n]


# ---------------------------------------------------------------------------


def section_2_1_to_8():
    v_, w_, t, r0, k = SR.var('v_ w_ t r0 k')
    check(zero(v_ * t - (v_ / w_) * (w_ * t)),
          '2.1: r = v t, phi = omega t give r = a phi, a = v/omega')
    r = r0 * exp(k * w_ * t)
    check(zero(diff(r, t) - (k * w_) * r),
          '2.2: r = r_0 e^(k phi), phi = omega t: dr/dt = (k omega) r is '
          'proportional to |OM|')

    # 2.3: cycloid.
    R, v = ring(['a', 'd', 't', 'c', 's'])
    a, d, t, c, s = (v[x] for x in ['a', 'd', 't', 'c', 's'])
    I = R.ideal([c**2 + s**2 - 1])
    D = derivation({t: 1, c: -s, s: c})
    M = (a * t - d * s, a - d * c)                     # answer 2.3
    check(rolling(I, D, (a * t, a), (a * t, R.zero()), M, -1, a, d),
          '2.3: x = a t - d sin t, y = a - d cos t: the circle of radius a '
          'rolls on the x-axis (centre (a t, a), contact (a t, 0))')
    check(M[0].subs({t: 0, s: 0, d: a}) == 0
          and M[1].subs({c: 1, d: a}) == 0,
          '2.3: for d = a the point starts at the contact point (cycloid)')

    # 2.4: epicycloid; angles r t/R (c1, s1) and (R + r) t/R (c2, s2).
    R4, v = ring(['R', 'r', 'c1', 's1', 'c2', 's2'])
    RR_, r, c1, s1, c2, s2 = (v[x] for x in ['R', 'r', 'c1', 's1', 'c2',
                                              's2'])
    I4 = R4.ideal([c1**2 + s1**2 - 1, c2**2 + s2**2 - 1])
    F4 = R4.fraction_field()
    k1, k2 = F4(r) / RR_, F4(RR_ + r) / RR_
    D = derivation({c1: -k1 * s1, s1: k1 * c1, c2: -k2 * s2, s2: k2 * c2})
    M = ((RR_ + r) * c1 - r * c2, (RR_ + r) * s1 - r * s2)   # answer 2.4
    C = ((RR_ + r) * c1, (RR_ + r) * s1)
    P = (RR_ * c1, RR_ * s1)
    check(rolling(I4, D, C, P, M, k2, r, r)
          and vanishes(I4, P[0]**2 + P[1]**2 - RR_**2)
          and vanishes(I4, C[0]**2 + C[1]**2 - (RR_ + r)**2),
          '2.4: the printed epicycloid: the circle of radius r rolls '
          'outside the circle of radius R (|C| = R + r)')
    check([e.subs({c1: 1, s1: 0, c2: 1, s2: 0}) for e in M] == [RR_, 0],
          '2.4: at t = 0 the point M is at the contact point (R, 0)')

    # 2.5: hypocycloid, m = r/R; angles m t (c1, s1), t - m t (c2, s2).
    m = F4(r) / RR_
    D = derivation({c1: -m * s1, s1: m * c1, c2: -(1 - m) * s2,
                    s2: (1 - m) * c2})
    M = ((RR_ - m * RR_) * c1 + m * RR_ * c2,
         (RR_ - m * RR_) * s1 - m * RR_ * s2)              # answer 2.5
    C = ((RR_ - r) * c1, (RR_ - r) * s1)
    P = (RR_ * c1, RR_ * s1)
    check(rolling(I4, D, C, P, M, m - 1, r, r)
          and vanishes(I4, C[0]**2 + C[1]**2 - (RR_ - r)**2),
          '2.5: the printed hypocycloid: the circle of radius r = m R '
          'rolls inside the circle of radius R')

    # 2.6: r = mu(t) a + b, mu' = lambda > 0 on (0, 1).
    tt = SR.var('tt')
    assume(tt > 0, tt < 1)
    cases = [(1 / (tt * (1 - tt)), log(tt / (1 - tt)), (-oo, oo)),
             (1 / (1 - tt)**2, 1 / (1 - tt), (1, oo)),
             (1 / tt**2, -1 / tt, (-oo, -1)),
             (1 + 0 * tt, tt, (0, 1))]
    ok = True
    for lam, mu, (lo, hi) in cases:
        ok = ok and zero(diff(mu, tt) - lam)
        ok = ok and bool(limit(mu, tt=0, dir='+') == lo)
        ok = ok and bool(limit(mu, tt=1, dir='-') == hi)
    forget()
    check(ok, '2.6: mu increasing; examples of the four cases: the line '
          '(divergence at both ends), the ray along a (convergence at c '
          'only), the ray along -a (at d only), the open segment')

    # 2.7: r = t^2/2 a + t b + c.
    R, v = ring(['t', 'al', 'b1', 'b2', 'c1', 'c2', 'ka'])
    t, al, b1, b2, c1, c2, ka = (v[x] for x in ['t', 'al', 'b1', 'b2', 'c1',
                                                'c2', 'ka'])
    F = R.fraction_field()
    xy = [t * b1 + c1, t**2 / 2 * al + t * b2 + c2]   # a = (0, al)
    check(all(e.derivative(t, 2) == g for e, g in zip(xy, [0, al])),
          '2.7: r\'\' = a')
    X = xy[0]
    check(F(xy[1]) == al * (X - c1)**2 / (2 * b1**2) + b2 * (X - c1) / b1
          + c2,
          '2.7: a = (0, alpha), b = (beta_1, beta_2), beta_1 != 0: y is a '
          'quadratic function of x, a parabola with axis along a')
    check(t**2 / 2 + ka * t + ka**2 / 2 == (t + ka)**2 / 2,
          '2.7: b = kappa a: r - c = (t^2/2 + kappa t) a with t^2/2 + kappa '
          't >= -kappa^2/2, each larger value taken twice: a ray traced '
          'twice')

    # 2.8: r'' = r' x a.
    R, v = ring(['p1', 'p2', 'p3', 'a1', 'a2', 'a3'])
    p = [v['p1'], v['p2'], v['p3']]
    a = [v['a1'], v['a2'], v['a3']]
    r2 = cross(p, a)
    r3 = cross(r2, a)
    pa = cross(p, a)
    check(dot(cross(p, r2), cross(p, r2)) == dot(p, p) * dot(pa, pa),
          '2.8 a): |r\' x r\'\'|^2 = |r\'|^2 |r\' x a|^2')
    check(matrix([p, r2, r3]).det() == -dot(p, a) * dot(pa, pa),
          '2.8 b): (r\', r\'\', r\'\'\') = -<r\', a> |r\' x a|^2')


def section_2_9():
    """2.9.  For plane vectors the book writes |r' x r''| for the third
    coordinate x' y'' - x'' y' of r' x r'' (in 2.10 it is written as a
    determinant); the printed equalities hold for this signed value, and
    only its vanishing is used."""
    t, a, b = SR.var('t a b')
    ph = function('ph')(t)
    r = [ph, t * ph]
    r1 = [diff(e, t) for e in r]
    r2 = [diff(e, t, 2) for e in r]
    check(zero(r1[0] - diff(ph, t)) and zero(r1[1] - (ph + t * diff(ph, t)))
          and zero(r2[0] - diff(ph, t, 2))
          and zero(r2[1] - (2 * diff(ph, t) + t * diff(ph, t, 2))),
          '2.9: r\' = (phi\', phi + t phi\'), r\'\' = (phi\'\', 2 phi\' + t '
          'phi\'\')')
    W = r1[0] * r2[1] - r1[1] * r2[0]
    check(zero(W - (2 * diff(ph, t)**2 - ph * diff(ph, t, 2))),
          '2.9: x\' y\'\' - x\'\' y\' = 2 phi\'^2 - phi phi\'\'')
    ps = function('ps')(t)
    Wp = (2 * diff(1 / ps, t)**2 - (1 / ps) * diff(1 / ps, t, 2))
    check(zero(Wp - diff(ps, t, 2) / ps**3),
          '2.9: for phi = 1/psi, 2 phi\'^2 - phi phi\'\' = psi\'\'/psi^3: '
          'the solutions are phi = 1/(a + b t)')
    sol = 1 / (a + b * t)
    ode = lambda f: 2 * diff(f, t)**2 - f * diff(f, t, 2)
    check(zero(ode(sol)) and zero(a * sol + b * (t * sol) - 1),
          '2.9 (corrected): phi = 1/(a + b t) solves it, and the curve lies '
          'on the line a x + b y = 1')
    check(zero(ode(a / (1 + b * t))),
          '2.9: the printed phi = a/(1 + b t) solves the equation')
    A, B, T = PolynomialRing(QQ, ['A', 'B', 'T']).gens()
    # phi = 1/t solves it (the line y = 1); 1/T = A/(1 + B T) for all T
    # would mean 1 + B T = A T identically, impossible (constant term 1).
    counterexample = (zero(ode(1 / t))
                      and ((1 + B * T) - A * T).constant_coefficient() != 0)
    refuted(not counterexample,
            '2.9: printed "phi = a/(1 + b t)" as the general solution: '
            'phi = 1/t (the line y = 1) is a solution of another form')
    check(zero(ode(1 / t)) and zero(t * (1 / t) - 1),
          '2.9: phi = 1/t gives the curve (1/t, 1) on the line y = 1')
    # the plane cross product can be negative, the modulus cannot
    check(ode(exp(t**2)).subs(t=0) == -2,
          '2.9: for phi = e^(t^2), 2 phi\'^2 - phi phi\'\' = -2 at t = 0: '
          'the printed |r\' x r\'\'| denotes the signed value')


def section_2_10_11():
    ph, a, C1, C2 = SR.var('ph a C1 C2')
    r = function('r')(ph)
    e = vector([cos(ph), sin(ph)])
    f = vector([-sin(ph), cos(ph)])
    R1 = diff(r * e, ph)
    R2 = diff(r * e, ph, 2)
    rp, rpp = diff(r, ph), diff(r, ph, 2)
    check(all(zero(x) for x in R1 - (rp * e + r * f))
          and all(zero(x) for x in R2 - ((rpp - r) * e + 2 * rp * f)),
          '2.10: dr/dphi = r\' e + r f, d^2r/dphi^2 = (r\'\' - r) e + 2 r\' f')
    W = R1[0] * R2[1] - R1[1] * R2[0]
    check(zero(W - matrix([[rp, r], [rpp - r, 2 * rp]]).det())
          and zero(W - (2 * rp**2 - r * rpp + r**2)),
          '2.10: the cross product is the determinant |r\', r; r\'\' - r, '
          '2r\'| = 2 r\'^2 - r r\'\' + r^2')
    # omega = r' as a function of r: r'' = omega domega/dr
    rr, Om = SR.var('rr Om')
    dOm_ode = (2 * Om**2 + rr**2) / (Om * rr)          # from the equation
    check(zero(2 * Om**2 - Om * rr * dOm_ode + rr**2)
          and zero(2 * Om * dOm_ode / (2 * rr) - (2 * Om**2 / rr**2 + 1)),
          '2.10: with p = omega^2, q = r^2: dp/dq = 2p/q + 1')
    q = SR.var('q')
    check(zero(diff(a * q**2 - q, q) - (2 * (a * q**2 - q) / q + 1)),
          '2.10: p = a q^2 - q solves dp/dq = 2p/q + 1')
    rl = 1 / (C1 * sin(ph + C2))
    check(zero(2 * diff(rl, ph)**2 - rl * diff(rl, ph, 2) + rl**2),
          '2.10: r = 1/(C_1 sin(phi + C_2)) solves 2 r\'^2 - r r\'\' + r^2 '
          '= 0')
    check(zero(diff(rl, ph)**2 - rl**2 * (C1**2 * rl**2 - 1)),
          '2.10: and r\'^2 = r^2 (a r^2 - 1) with a = C_1^2')
    check(zero(C1 * (rl * sin(ph) * cos(C2) + rl * cos(ph) * sin(C2)) - 1),
          '2.10: 1/r = C_1 sin(phi + C_2) is the line C_1 (y cos C_2 + '
          'x sin C_2) = 1')

    # 2.11 a)
    t, m, k, F_, c = SR.var('t m k F_ c')
    rv = [function(n)(t) for n in ['x1', 'x2', 'x3']]
    d1 = [diff(e, t) for e in rv]
    d2 = [diff(e, t, 2) for e in rv]
    check(all(zero(u - w) for u, w in
              zip([diff(e, t) for e in cross(rv, d1)], cross(rv, d2)))
          and all(zero(e) for e in cross(rv, [F_ * x for x in rv])),
          '2.11 a): d/dt (r x r\') = r x r\'\', and r x F r = 0')
    # 2.11 b): r = 1/u(phi), phi' = c u^2; F r has radial component F/u.
    u = function('u')(ph)
    dt = lambda g: c * u**2 * diff(g, ph)             # d/dt along the motion
    rad = 1 / u
    acc_r = dt(dt(rad)) - rad * (c * u**2)**2         # r'' - r phi'^2
    up = diff(u, ph, 2)
    check(zero(acc_r + c**2 * u**2 * (up + u)),
          '2.11 b): r\'\' - r phi\'^2 = -c^2 u^2 (u\'\' + u)')
    check(zero(m * acc_r - F_ / u
               + m * c**2 / u * (u**3 * (up + u) + F_ / (m * c**2))),
          '2.11 b) (corrected): m(r\'\' - r phi\'^2) = F |r| is '
          'u^3 (u\'\' + u) = -F/(m c^2)')
    # 2.11 v): the Kepler force F = -k m/r^3, i.e. F = -k m u^3; its orbit
    # u = (k - B cos phi)/c^2 (c = |a|, B = |b|).
    B = SR.var('B')
    uk = (k - B * cos(ph)) / c**2
    Fk = -k * m * uk**3
    lhs = lambda pw: uk**pw * (diff(uk, ph, 2) + uk)
    check(zero(lhs(3) + Fk / (m * c**2)),
          '2.11 b), v): the conic |r| = |a|^2/(k - |b| cos phi) solves the '
          'corrected equation with F = -k m/r^3, c = |a|')
    refuted(zero(lhs(2) + Fk / (m * c**2)),
            '2.11 b): printed u^2 (u\'\' + u) = -F/(m c^2) on the same orbit')
    nr = sqrt(sum(e**2 for e in rv))
    av = cross(rv, d1)
    lhs_c = [-k / nr**3 * e for e in cross(av, rv)]
    rhs_c = [-k * (nr * d1[i] - diff(nr, t) * rv[i]) / nr**2
             for i in range(3)]
    rhs_d = [-k * diff(rv[i] / nr, t) for i in range(3)]
    check(all(zero(lhs_c[i] - rhs_c[i]) and zero(rhs_c[i] - rhs_d[i])
              for i in range(3)),
          '2.11 v): -k/r^3 (r x r\') x r = -k (r r\' - r\' r)/r^2 = '
          '-k d/dt (r/r)')
    _, v = ring(['x', 'y', 'z', 'p', 'q', 'w'])
    X = [v['x'], v['y'], v['z']]
    Xp = [v['p'], v['q'], v['w']]
    A = cross(X, Xp)
    check(dot(cross(A, Xp), X) == dot(A, cross(Xp, X)) == -dot(A, A)
          and dot(A, X) == 0,
          '2.11 v): <a x r\', r> = <a, r\' x r> = -|a|^2 and <a, r> = 0 for '
          'a = r x r\'')
    phv, aa, bb = SR.var('phv aa bb')
    sol = aa**2 / (k - bb * cos(phv))
    check(zero(-aa**2 + k * sol - bb * sol * cos(phv))
          and zero(sol.subs(phv=-phv) - sol),
          '2.11 v): |r| = |a|^2/(k - |b| cos phi) solves -|a|^2 + k|r| = '
          '|b||r| cos phi and is symmetric about the direction of b')


def section_2_12_to_16():
    # 2.12
    R, v = ring(['a', 'C1', 'C2', 'C3', 'C4', 'C5', 'C6', 't', 'c', 's',
                 'p', 'q', 'w'])
    a, C1, C2, C3, C4, C5, C6, t, c, s = (
        v[x] for x in ['a', 'C1', 'C2', 'C3', 'C4', 'C5', 'C6', 't', 'c',
                       's'])
    I = R.ideal([c**2 + s**2 - 1])
    D = derivation({t: 1, c: -a * s, s: a * c})
    rp = [v['p'], v['q'], v['w']]
    check(cross(rp, [0, 0, a]) == [a * rp[1], -a * rp[0], 0],
          '2.12: r\' x H = (a y\', -a x\', 0) for H = a k, a = |H|')
    xyz = [C3 * c + C4 * s + C5, -C3 * s + C4 * c + C6, C1 * t + C2]
    d1 = [D(e) for e in xyz]
    d2 = [D(e) for e in d1]
    d3 = [D(e) for e in d2]
    check(vanishes(I, d2[0] - a * d1[1]) and vanishes(I, d2[1] + a * d1[0])
          and d2[2] == 0,
          '2.12: the printed x, y, z solve x\'\' = a y\', y\'\' = -a x\', '
          'z\'\' = 0')
    at0 = {t: 0, c: 1, s: 0}
    init = [e.subs(at0) for e in xyz + d1]
    Cs = [C1, C2, C3, C4, C5, C6]
    check(matrix([[R(e).derivative(C) for C in Cs] for e in init]).det()
          == -a**2,
          '2.12: the initial data (r(0), r\'(0)) depend on C_1, ..., C_6 with '
          'Jacobian -a^2 != 0: every solution is of the printed form')
    check(vanishes(I, (xyz[0] - C5)**2 + (xyz[1] - C6)**2 - C3**2 - C4**2),
          '2.12: (x - C_5)^2 + (y - C_6)^2 = C_3^2 + C_4^2: on a cylinder '
          'with axis along H; z = C_1 t + C_2')
    rho2 = C3**2 + C4**2
    check(vanishes(I, dot(d1, d1) - (a**2 * rho2 + C1**2))
          and vanishes(I, dot(cross(d1, d2), cross(d1, d2))
                       - a**4 * rho2 * (a**2 * rho2 + C1**2))
          and vanishes(I, matrix([d1, d2, d3]).det() + a**5 * rho2 * C1),
          '2.12: constant speed, |r\' x r\'\'| and (r\', r\'\', r\'\'\'): '
          'constant curvature and torsion (a helix if C_1 != 0, a circle if '
          'C_1 = 0, rho != 0)')

    # 2.13: rotation about the axis of omega = W e (Rodrigues).
    R, v = ring(['W', 'p', 'q', 'x0', 'y0', 'z0', 'c', 's'])
    W, p, q, c, s = v['W'], v['p'], v['q'], v['c'], v['s']
    I = R.ideal([c**2 + s**2 - 1])
    D = derivation({c: -W * s, s: W * c})
    e = unit_vector(R, p, q)
    check(dot(e, e) == 1, '2.13: e is a unit vector')
    r0 = [v['x0'], v['y0'], v['z0']]
    pr = dot(r0, e)
    rt = [pr * e[i] + c * (r0[i] - pr * e[i]) + s * cross(e, r0)[i]
          for i in range(3)]
    om = [W * x for x in e]
    check(all(vanishes(I, D(rt[i]) - cross(om, rt)[i]) for i in range(3))
          and [x.subs({c: 1, s: 0}) for x in rt] == r0,
          '2.13: r(t) = <r_0, e> e + cos(W t)(r_0 - <r_0, e> e) + sin(W t) '
          'e x r_0 solves r\' = omega x r, omega = W e, with r(0) = r_0')
    perp = [rt[i] - dot(rt, e) * e[i] for i in range(3)]
    check(vanishes(I, dot(rt, e) - pr)
          and vanishes(I, dot(perp, perp) - (dot(r0, r0) - pr**2)),
          '2.13: <r, e> and the distance to the axis are constant: circles '
          'with centres on the axis, in planes perpendicular to it')

    # 2.14: r' = e x (r x e), |e| = 1; E = e^t.
    R, v = ring(['p', 'q', 'x0', 'y0', 'z0', 'E'])
    p, q, E = v['p'], v['q'], v['E']
    e = unit_vector(R, p, q)
    r0 = [v['x0'], v['y0'], v['z0']]
    X = [v['x0'], v['y0'], v['z0']]
    check(all(cross(e, cross(X, e))[i] == X[i] - dot(X, e) * e[i]
              for i in range(3)),
          '2.14: e x (r x e) = r - <r, e> e for |e| = 1')
    pr = dot(r0, e)
    rt = [pr * e[i] + E * (r0[i] - pr * e[i]) for i in range(3)]
    dE = derivation({E: E})
    check(all(dE(rt[i]) == rt[i] - dot(rt, e) * e[i] for i in range(3))
          and [x.subs({E: 1}) for x in rt] == r0
          and dot([rt[i] - pr * e[i] for i in range(3)], e) == 0,
          '2.14: r(t) = <r_0, e> e + e^t (r_0 - <r_0, e> e): on the line '
          'through the point <r_0, e> e of the axis, perpendicular to e, in '
          'the plane through the axis and r_0')

    # 2.15: e = k; r' = a e + e x r.
    R, v = ring(['a', 'x', 'y', 'z', 'ep'])
    a, x, y, z, ep = (v[n] for n in ['a', 'x', 'y', 'z', 'ep'])
    X = [x, y, z]
    k_ = [0, 0, 1]
    rhs = [a * k_[i] + cross(k_, X)[i] for i in range(3)]
    check(rhs == [-y, x, a],
          '2.15: e = k: a e + e x r = -y i + x j + a e')
    e2 = [0, 0, 2]
    refuted([a * e2[i] + cross(e2, X)[i] for i in range(3)] == [-y, x, a * 2],
            '2.15: printed a e + e x r = -y i + x j + a e for e = 2k')
    eps = [0, 0, ep]
    check([a * eps[i] + cross(eps, X)[i] for i in range(3)]
          == [ep * e_ for e_ in rhs],
          '2.15 (corrected): e = epsilon k: the right side is epsilon times '
          'that for k, so with the parameter epsilon t the curves are those '
          'for the unit vector k')
    R, v = ring(['a', 'rho', 'c', 's', 't'])
    a, rho, c, s, t = (v[n] for n in ['a', 'rho', 'c', 's', 't'])
    I = R.ideal([c**2 + s**2 - 1])
    D = derivation({c: -s, s: c, t: 1})
    sol = [rho * c, rho * s, a * t]
    check(vanishes(I, D(sol[0]) + sol[1]) and vanishes(I, D(sol[1]) - sol[0])
          and D(sol[2]) == a
          and vanishes(I, sol[0]**2 + sol[1]**2 - rho**2),
          '2.15: x = rho cos t, y = rho sin t, z = a t solves x\' = -y, '
          'y\' = x, z\' = a; x^2 + y^2 = C_1')
    check(vanishes(I, (sol[0] * D(sol[1]) - sol[1] * D(sol[0]))
                   - (sol[0]**2 + sol[1]**2)),
          '2.15: x y\' - y x\' = x^2 + y^2, so d(arctg(y/x))/dz = 1/a: '
          'z + C_2 = a arctg(y/x)')

    # 2.16: e = k; F = |r|^2 e/2 - <r, e> r.
    R, v = ring(['x', 'y', 'z', 'n1', 'n2', 'rho'])
    x, y, z, n1, n2, rho = (v[n] for n in ['x', 'y', 'z', 'n1', 'n2', 'rho'])
    X = [x, y, z]
    r2 = dot(X, X)
    Fv = [-z * x, -z * y, r2 / 2 - z * z]
    G = r2 - 2 * rho * (n1 * x + n2 * y)      # sphere through O, centre rho n
    H = n2 * x - n1 * y                       # plane through the axis and n
    grad = lambda P_: [P_.derivative(w) for w in X]
    check(dot(Fv, grad(G)) == -z * G and dot(Fv, grad(H)) == -z * H,
          '2.16: F . grad G = -z G, F . grad H = -z H: the circles G = H = 0 '
          '(centre rho n, through O, tangent to the axis Oz at O) are '
          'invariant')
    check(dot(Fv, Fv) == r2**2 / 4,
          '2.16: |F| = |r|^2/2: F vanishes only at O, so each such circle '
          'minus O is one trajectory')
    check(Fv[0].subs({x: 0, y: 0}) == 0 and Fv[1].subs({x: 0, y: 0}) == 0,
          '2.16: the axis Oz itself is invariant (the limiting case)')


def section_2_17_to_19():
    R, (x, y) = PolynomialRing(QQ, ['x', 'y']).objgens()

    def angle_sq(f, g, pt):
        """cos^2 of the angle between the normals at pt."""
        n1 = [f.derivative(w)(*pt) for w in (x, y)]
        n2 = [g.derivative(w)(*pt) for w in (x, y)]
        return dot(n1, n2)**2 / (dot(n1, n1) * dot(n2, n2))

    # 2.17
    f, g = x**2 + y**2 - 8, y**2 - 2 * x
    I = R.ideal([f, g])
    pts = [(QQ(2), QQ(2)), (QQ(2), QQ(-2))]
    check(sorted((p_[x], p_[y]) for p_ in I.variety(AA))
          == [(2, -2), (2, 2)],
          '2.17: the real intersection points are (2, +-2)')
    check(all(angle_sq(f, g, p_) == QQ(1) / 10 for p_ in pts),
          '2.17: cos^2 = 1/10, i.e. tg^2 = 9: the angle arctg 3')

    # 2.18
    f, g = x**2 + y**2 - 8 * x, y**2 * (2 - x) - x**3
    V = R.ideal([f, g]).variety(AA)
    check(sorted(set(p_[x] for p_ in V)) == [0, QQ(8) / 5],
          '2.18: the curves meet at x = 0 and x = 8/5 (y = +-16/5)')
    pts = [(QQ(8) / 5, QQ(16) / 5), (QQ(8) / 5, QQ(-16) / 5)]
    check(all(f(*p_) == 0 and g(*p_) == 0 and angle_sq(f, g, p_)
              == QQ(1) / 2 for p_ in pts),
          '2.18: at (8/5, +-16/5) cos^2 = 1/2: the angle pi/4')
    X_ = SR.var('X_')
    branch = X_**(QQ(3) / 2) / sqrt(2 - X_)
    check([f.derivative(w)(0, 0) for w in (x, y)] == [-8, 0]
          and limit(branch / X_, X_=0, dir='+') == 0,
          '2.18: at O the circle has the vertical tangent and the cissoid '
          '(cusp, y = +-x^(3/2)/sqrt(2 - x)) the horizontal one: pi/2')

    # 2.19
    X_ = SR.var('X_')
    m1 = diff(X_**2 / 4, X_)
    m2 = diff(8 / (X_**2 + 4), X_)
    I = R.ideal([x**2 - 4 * y, y * (x**2 + 4) - 8])
    check(sorted((p_[x], p_[y]) for p_ in I.variety(AA))
          == [(-2, 1), (2, 1)]
          and all(abs((m1 - m2) / (1 + m1 * m2)).subs(X_=xx) == 3
                  for xx in (2, -2)),
          '2.19: the curves meet at (+-2, 1), tg of the angle = 3')


def section_2_20_21():
    x, a, t = SR.var('x a t')
    assume(a > 0)
    # a) catenary
    s = a / 2 * (exp(x / a) - exp(-x / a))
    y = a * cosh(x / a)
    check(zero(diff(s, x)**2 - (1 + diff(y, x)**2))
          and zero(diff(s, x) - cosh(x / a)) and s.subs(x=0) == 0,
          '2.20 a): s = a/2 (e^(x/a) - e^(-x/a)), s\' = ch(x/a) > 0')
    assume(x > 0)
    # b)
    s = (QQ(1) / 27) * ((4 + 9 * x)**(QQ(3) / 2) - 8)
    check(zero(diff(s, x) - sqrt(1 + diff(x**(QQ(3) / 2), x)**2))
          and s.subs(x=0) == 0,
          '2.20 b): s = ((4 + 9x)^(3/2) - 8)/27')
    # v)
    integrand = sqrt(1 + 4 * x**2)
    s = x / 2 * sqrt(1 + 4 * x**2) + log(2 * x + sqrt(1 + 4 * x**2)) / 4
    check(zero(diff(s, x) - integrand) and s.subs(x=0) == 0,
          '2.20 v) (corrected): s = x/2 sqrt(1 + 4x^2) + 1/4 ln(2x + '
          'sqrt(1 + 4x^2))')
    sp = x / 2 * sqrt(1 + 4 * x**2) + log(2 - x + sqrt(1 + 4 * x**2)) / 4
    refuted(zero(diff(sp, x) - integrand) or bool(sp.subs(x=0) == 0),
            '2.20 v): printed ln(2 - x + sqrt(1 + 4x^2)) (s(0) = ln 3/4)')
    # g) y = ln x, from 1
    integrand = sqrt(1 + x**2) / x
    const = -sqrt(2) - log(sqrt(2) - 1)
    s = sqrt(1 + x**2) + log((sqrt(1 + x**2) - 1) / x) + const
    check(zero(diff(s, x) - integrand) and zero(s.subs(x=1)),
          '2.20 g) (corrected): s = sqrt(1 + x^2) + ln((sqrt(1 + x^2) - '
          '1)/x) - sqrt 2 - ln(sqrt 2 - 1)')
    sp = sqrt(1 + x**2) + log(sqrt(1 + x**2) / x) + const
    refuted(zero(diff(sp, x) - integrand) or zero(sp.subs(x=1)),
            '2.20 g): printed ln(sqrt(1 + x^2)/x)')
    forget()
    assume(a > 0)
    # k) y = e^x
    w = sqrt(1 + exp(2 * x))
    s = w + log((w - 1) / (w + 1)) / 2 - sqrt(2) - log(sqrt(2) - 1)
    check(zero(diff(s, x) - sqrt(1 + diff(exp(x), x)**2))
          and AA(exp(s.subs(x=0)).simplify_full()) == 1,
          '2.20 k): s = sqrt(1 + e^(2x)) + 1/2 ln((sqrt(1 + e^(2x)) - 1)/'
          '(sqrt(1 + e^(2x)) + 1)) - sqrt 2 - ln(sqrt 2 - 1)')
    forget()

    # d)-l): trigonometric curves; half angles where needed.
    R, v = ring(['a', 't', 'c', 's', 'h', 'g'])
    a, t, c, s, h, g = (v[n] for n in ['a', 't', 'c', 's', 'h', 'g'])
    Ih = R.ideal([h**2 + g**2 - 1])                    # h, g = cos, sin(t/2)
    Dh = derivation({t: 1, h: -g / 2, g: h / 2})
    cosT, sinT = h**2 - g**2, 2 * g * h
    # l) the tractrix, 0 < t <= pi/2; (ln F)' = F'/F
    Fr = R.fraction_field()
    dlog = lambda F_: Dh(F_) / F_
    Xd = a * (dlog(Fr(h) / g) + sinT)          # (a(ln ctg(t/2) - cos t))'
    Yd = Dh(a * sinT)
    Sd = a * dlog(Fr(sinT))                    # (a ln sin t)'
    check(vanishes(Ih, Xd**2 + Yd**2 - (a * cosT / sinT)**2)
          and vanishes(Ih, Sd - a * cosT / sinT)
          and bool(log(sin(pi / 2)) == 0),
          '2.20 l): |r\'| = a ctg t >= 0 on (0, pi/2], s = a ln sin t '
          '(s(pi/2) = 0)')
    # d) cardioid r = a(1 + cos phi), s = 4a sin(phi/2)
    rr = a * (1 + cosT)
    S = 4 * a * g
    check(vanishes(Ih, rr**2 + Dh(rr)**2 - Dh(S)**2)
          and vanishes(Ih, Dh(S) - 2 * a * h) and S.subs({g: 0}) == 0,
          '2.20 d): r^2 + r\'^2 = (2a cos(phi/2))^2, s = 4a sin(phi/2) '
          '(|phi| <= pi)')
    # e) cycloid, s = 4a(1 - cos(t/2))
    X, Y = a * (t - sinT), a * (1 - cosT)
    S = 4 * a * (1 - h)
    check(vanishes(Ih, Dh(X)**2 + Dh(Y)**2 - Dh(S)**2)
          and vanishes(Ih, Dh(S) - 2 * a * g) and S.subs({h: 1}) == 0,
          '2.20 e): |r\'| = 2a sin(t/2) >= 0 on [0, 2 pi], s = 4a(1 - '
          'cos(t/2))')
    # z) a/3 (2 cos t + cos 2t, 2 sin t + sin 2t), s = 8a/3 sin(t/2)
    cos2, sin2 = cosT**2 - sinT**2, 2 * sinT * cosT
    X, Y = a / 3 * (2 * cosT + cos2), a / 3 * (2 * sinT + sin2)
    S = 8 * a / 3 * g
    check(vanishes(Ih, Dh(X)**2 + Dh(Y)**2 - Dh(S)**2)
          and vanishes(Ih, Dh(S) - 4 * a / 3 * h) and S.subs({g: 0}) == 0,
          '2.20 z): |r\'| = 4a/3 cos(t/2) >= 0 for |t| <= pi, s = 8a/3 '
          'sin(t/2)')
    I = R.ideal([c**2 + s**2 - 1])
    D = derivation({t: 1, c: -s, s: c})
    # zh) involute, s = a t^2/2
    X, Y = a * (c + t * s), a * (s - t * c)
    S = a * t**2 / 2
    check(vanishes(I, D(X)**2 + D(Y)**2 - D(S)**2) and D(S) == a * t,
          '2.20 zh): |r\'| = a t (t >= 0), s = a t^2/2')
    # i) astroid, s = 3a/2 sin^2 t
    X, Y = a * c**3, a * s**3
    S = 3 * a / 2 * s**2
    check(vanishes(I, D(X)**2 + D(Y)**2 - D(S)**2)
          and vanishes(I, D(S) - 3 * a * s * c),
          '2.20 i): |r\'| = 3a sin t cos t >= 0 on [0, pi/2], s = 3a/2 '
          'sin^2 t')

    # 2.21
    al = SR.var('al')
    fn = function('f')(al)
    f1, f2, f3 = (diff(fn, al, k) for k in (1, 2, 3))
    X = -f1 * sin(al) - f2 * cos(al)
    Y = f1 * cos(al) - f2 * sin(al)
    check(zero(diff(X, al) + (f1 + f3) * cos(al))
          and zero(diff(Y, al) + (f1 + f3) * sin(al))
          and zero(diff(fn + f2, al) - (f1 + f3)),
          '2.21: r\' = -(f\' + f\'\'\')(cos alpha, sin alpha), |r\'| = '
          '|f\' + f\'\'\'|; the length is f + f\'\' where f\' + f\'\'\' > 0')


def section_2_22_to_25():
    R, v = ring(['a', 'b', 'cu', 'su', 'cv', 'sv'])
    a, b, cu, su, cv, sv = (v[n] for n in ['a', 'b', 'cu', 'su', 'cv', 'sv'])
    I = R.ideal([cu**2 + su**2 - 1, cv**2 + sv**2 - 1])
    X = [(a + b * cv) * cu, (a + b * cv) * su, b * sv]
    check(vanishes(I, X[0]**2 + X[1]**2 - (a + b * cv)**2)
          and [e.subs({cu: 1, su: 0}) for e in X] == [a + b * cv, 0, b * sv],
          '2.22: the point at longitude u of the circle x = a + b cos v, '
          'z = b sin v (its distance a + b cos v > 0 to Oz is kept)')
    R, v = ring(['k', 'u', 'w', 'cu', 'su'])
    k, u, w, cu, su = (v[n] for n in ['k', 'u', 'w', 'cu', 'su'])
    X = vector([w * cu, w * su, k * u])               # answer 2.23
    rotation = matrix([[cu, -su, 0], [su, cu, 0], [0, 0, 1]])
    moved = rotation * vector([w, 0, 0]) + vector([0, 0, k * u])
    check(X == moved and X.derivative(w) == vector([cu, su, 0]),
          '2.23: the point v of the line Ox turned by the angle u about Oz '
          'and shifted by k u along Oz (rotation and translation '
          'proportional); the line stays perpendicular to Oz and meets it '
          'at (0, 0, k u), v is the distance to the axis')
    av, uu, vv, tt = SR.var('av uu vv tt')
    assume(av > 0)
    X = [vv, av * cos(uu) * cosh(vv / av), av * sin(uu) * cosh(vv / av)]
    check(zero(X[1]**2 + X[2]**2 - (av * cosh(vv / av))**2)
          and [e.subs(uu=0) for e in X] == [vv, av * cosh(vv / av), 0],
          '2.24: distance to Ox is a ch(v/a); u = 0 gives the catenary')
    # 2.25 in the half angle t/2: h = cos(t/2), g = sin(t/2);
    # tg(pi/4 + t/2) = (h + g)/(h - g)
    R, v = ring(['a', 'h', 'g'])
    a, h, g = v['a'], v['h'], v['g']
    Ih = R.ideal([h**2 + g**2 - 1])
    Dh = derivation({h: -g / 2, g: h / 2})
    Fr = R.fraction_field()
    cosT = h**2 - g**2
    tg = Fr(h + g) / (h - g)
    check(vanishes(Ih, Dh(tg) / tg - 1 / Fr(cosT)),
          '2.25: d/dt ln tg(pi/4 + t/2) = 1/cos t')
    xd = a / Fr(cosT) - a * cosT                       # x'(t)
    yv, yd = a * cosT, Dh(a * cosT)
    check(vanishes(Ih, (yv / yd)**2 * (xd**2 + yd**2) - a**2),
          '2.25: the segment of the tangent from the point to the x-axis '
          'has length a (the tractrix)')
    assume(tt > 0, tt < pi / 2)
    xt = av * log(tan(pi / 4 + tt / 2)) - av * sin(tt)
    yt = av * cos(tt)
    check(limit(yt, tt=pi / 2, dir='-') == 0
          and limit(xt, tt=pi / 2, dir='-') == oo,
          '2.25: y -> 0, x -> oo as t -> pi/2 (and symmetrically for '
          '-pi/2): Ox is the asymptote')
    forget()
    X = [xt, yt * cos(uu), yt * sin(uu)]
    check(zero(X[1]**2 + X[2]**2 - yt**2)
          and [e.subs(uu=0) for e in X] == [xt, yt, 0],
          '2.25: the printed pseudosphere is the tractrix rotated about Ox')


def section_2_26():
    names = ['a', 'R', 'Q', 'c0', 's0', 'cf', 'sf', 'ct', 'st', 'C0', 'S0']
    Rg, v = ring(names)
    a, R, Q, c0, s0, cf, sf, ct, st, C0, S0 = (v[n] for n in names)
    I = Rg.ideal([Q**2 - a**2 + R**2, c0**2 + s0**2 - 1, cf**2 + sf**2 - 1,
                  ct**2 + st**2 - 1, C0**2 + S0**2 - 1])
    T = lambda P_: ((P_[0]**2 + P_[1]**2 + P_[2]**2 + a**2 - R**2)**2
                    - 4 * a**2 * (P_[0]**2 + P_[1]**2))
    torus = lambda cf_, sf_, ct_, st_: [(a + R * ct_) * cf_,
                                        (a + R * ct_) * sf_, R * st_]
    X = torus(cf, sf, ct, st)
    check(vanishes(I, T(X)), '2.26: the parametrized torus')
    Dphi = derivation({cf: -sf, sf: cf})
    Dth = derivation({ct: -st, st: ct})
    Xf, Xt = [Dphi(e) for e in X], [Dth(e) for e in X]
    nrm = [ct * cf, ct * sf, st]
    E, Fm, G = dot(Xf, Xf), dot(Xf, Xt), dot(Xt, Xt)
    L = dot([Dphi(e) for e in Xf], nrm)
    M_ = dot([Dth(e) for e in Xf], nrm)
    N = dot([Dth(e) for e in Xt], nrm)
    Frac = Rg.fraction_field()
    check(vanishes(I, dot(nrm, Xf)) and vanishes(I, dot(nrm, Xt))
          and vanishes(I, Frac(L * N - M_**2) / (E * G - Fm**2)
                       - Frac(ct) / (R * (a + R * ct))),
          '2.26: K = cos theta/(R(a + R cos theta)): K < 0 iff cos theta < 0')
    # the plane -R(x cos phi_0 + y sin phi_0) + sqrt(a^2 - R^2) z = 0
    plane = lambda P_: -R * (P_[0] * c0 + P_[1] * s0) + Q * P_[2]
    nplane = [-R * c0, -R * s0, Q]
    ct0, st0 = -R / Frac(a), Q / Frac(a)               # cos, sin theta_0
    P0 = torus(c0, s0, ct0, st0)
    n0 = [ct0 * c0, ct0 * s0, st0]
    check(vanishes(I, plane(P0))
          and all(vanishes(I, a * n0[i] - nplane[i]) for i in range(3)),
          '2.26: the printed plane is tangent to the torus at (phi_0, '
          'theta_0), cos theta_0 = -R/a, sin theta_0 = sqrt(a^2 - R^2)/a')
    P1 = torus(-c0, -s0, ct0, -st0)                    # (phi_0 + pi, -theta_0)
    n1 = [ct0 * (-c0), ct0 * (-s0), -st0]
    check(vanishes(I, plane(P1))
          and all(vanishes(I, n1[i] + n0[i]) for i in range(3))
          and all(vanishes(I, P1[i] + P0[i]) for i in range(3)),
          '2.26 (corrected): the second point of contact is (phi_0 + pi, '
          '-theta_0), symmetric to the first about the centre')
    P1p = torus(-c0, -s0, -ct0, -st0)          # (phi_0 + pi, pi + theta_0)
    refuted(vanishes(I, plane(P1p)),
            '2.26: printed (phi_0 + pi, pi + theta_0) (the plane takes the '
            'value 2R^3/a there)')
    check(vanishes(I, plane(P1p) - 2 * R**3 / Frac(a)),
          '2.26: the value 2R^3/a')
    # for cos theta_0 > 0: <P0 - X, n0> is a sum of two non-negative terms
    cosD = cf * C0 + sf * S0                           # cos(phi - phi_0)
    Xn = torus(cf, sf, ct, st)
    P0n = torus(C0, S0, c0, s0)                        # theta_0: (c0, s0)
    n0n = [c0 * C0, c0 * S0, s0]
    diff_ = dot(P0n, n0n) - dot(Xn, n0n)
    check(vanishes(I, diff_ - ((a + R * ct) * c0 * (1 - cosD)
                               + R * (1 - (ct * c0 + st * s0)))),
          '2.26: <P_0 - X, n_0> = (a + R cos theta) cos theta_0 (1 - '
          'cos(phi - phi_0)) + R(1 - cos(theta - theta_0)) >= 0 for '
          'cos theta_0 >= 0: where K > 0 the tangent plane meets the torus '
          'only at the point of contact')
    # the two curves
    curves = []
    for sg in (1, -1):
        Y = [Q * st * c0 - sg * (a * ct + R) * s0,
             Q * st * s0 + sg * (a * ct + R) * c0, R * st]
        curves.append((sg, Y))
    for sg, Y in curves:
        cen = [-sg * R * s0, sg * R * c0, 0]
        check(vanishes(I, plane(Y)) and vanishes(I, T(Y))
              and vanishes(I, dot([Y[i] - cen[i] for i in range(3)],
                                  [Y[i] - cen[i] for i in range(3)])
                           - a**2),
              f'2.26: the printed curve with sign {sg:+d} lies in the plane '
              'and on the torus; it is a circle of radius a centred at '
              f'{"+" if sg > 0 else "-"}R(-sin phi_0, cos phi_0, 0)')
        Yt = [Dth(e) for e in Y]
        Par = [-Y[1], Y[0], 0]
        check(vanishes(I, a**2 * dot(Yt, Par)**2
                       - Q**2 * dot(Yt, Yt) * dot(Par, Par)),
              f'2.26: sign {sg:+d}: cos^2 of the angle with the parallel is '
              '(a^2 - R^2)/a^2: the angle is arcsin(R/a)')
    # the plane section is exactly the union of the two circles
    names = ['a', 'R', 'Q', 'c0', 's0', 'al', 'be']
    Rp, v = ring(names)
    a, R, Q, c0, s0, al, be = (v[n] for n in names)
    Ip = Rp.ideal([Q**2 - a**2 + R**2, c0**2 + s0**2 - 1])
    Fp = Rp.fraction_field()
    nplane = [-R * c0, -R * s0, Q]
    e1 = [-s0, c0, 0]
    e2 = [Q * c0 / Fp(a), Q * s0 / Fp(a), R / Fp(a)]
    Xp = [al * e1[i] + be * e2[i] for i in range(3)]
    Tp = ((dot(Xp, Xp) + a**2 - R**2)**2
          - 4 * a**2 * (Xp[0]**2 + Xp[1]**2))
    Sp = [al**2 + be**2 - 2 * sg * R * al + R**2 - a**2 for sg in (1, -1)]
    check(vanishes(Ip, dot(e1, nplane)) and vanishes(Ip, dot(e2, nplane))
          and vanishes(Ip, dot(e1, e1) - 1) and vanishes(Ip, dot(e2, e2) - 1)
          and vanishes(Ip, dot(e1, e2))
          and vanishes(Ip, Tp - Sp[0] * Sp[1]),
          '2.26: in the plane (orthonormal basis e_1, e_2) the torus '
          'equation is the product of the equations of the two circles: '
          'the section is exactly their union')


def main():
    section_2_1_to_8()
    section_2_9()
    section_2_10_11()
    section_2_12_to_16()
    section_2_17_to_19()
    section_2_20_21()
    section_2_22_to_25()
    section_2_26()
    print(f'ok section-02: {COUNT[0]} checks')


if __name__ == '__main__':
    main()
