"""Exact checks of § 1 "Coordinate systems" and its answers (Sage).

Run: sage -python checks/sage/section-01.py (plain asserts; do not use -O).
The last line of the output is "ok section-01: N checks".

Book: A. S. Mishchenko, Yu. P. Solov'ev, A. T. Fomenko, Sbornik zadach po
differentsial'noi geometrii i topologii, 2nd ed., Fizmatlit, 2004: § 1,
pp. 9-17 (problems 1.1-1.23), answers pp. 241-244.  Pages are the printed
pages.  The expected values are the book's answers, written below as
literals read off the printed pages; our Typst source is not parsed.
Where the book is wrong, the printed reading is kept as a refuted check
(function `refuted`: the printed reading must fail) next to the corrected
one.

Conventions.  The items а), б), в), г) of a problem are written a), b),
v), g).  A Jacobi matrix has one row per function x_i and one column
per argument u_j, as in the determinants |dx_i/du_j| of the problems.
cos, sin of a coordinate are polynomial variables c, s modulo
c^2 + s^2 = 1, with d/du acting as c -> -s, s -> c; e^u is a variable q
with d/du q = q, so ch u = (q + 1/q)/2, sh u = (q - 1/q)/2.  Every
equality is then an identity in a polynomial ring over QQ or its fraction
field, tested by reduction modulo the (prime) ideal of these relations;
the denominators met do not vanish identically.  A complex number is a
pair (real part, imaginary part).  Changes of variables in differential
expressions are checked with formal jets: the partial derivatives of the
unknown function (first and second order) are independent variables, and
the chain rule is written out (function `chain`).

What is checked:

  * pp. 9-10 (the definitions): for the spherical coordinates the Gram
    matrix g_ij = <r_i, r_j> is diag(1, r^2, r^2 sin^2 theta), i.e. the
    coordinates are orthogonal with Lame coefficients 1, r, r sin theta.
  * 1.1 (answer p. 241): x_1 = a_1 u_1 cos u_2, x_2 = a_2 u_1 sin u_2;
    the determinants a_1 a_2 u_1 and 1/(a_1 a_2 u_1), the second one also
    from the explicit inverse map; u_1 = 0 is the origin; for
    a_1 = a_2 = 1 the coordinates are the polar ones.
  * 1.2-1.5 (pp. 241, 243): the real and imaginary parts of ch(u_1 + i
    u_2), (u_1 + i u_2)^2, th((u_1 + i u_2)/2) (via (e^w - 1)/(e^w + 1)),
    (u_1 + i u_2)^3 and the determinants sh^2 u_1 + sin^2 u_2,
    4(u_1^2 + u_2^2), 1/(cos u_2 + ch u_1)^2, 9(u_1^2 + u_2^2)^2 with their
    reciprocals; the excluded points of 1.4.  Problem 1.5: the printed
    domain u_2 >= 0, u_1 + u_2 sqrt(3) >= 0 is the sector 0 <= arg <= 5 pi/6
    and contains two interior points with the same image (refuted as a
    coordinate system); the corrected domain u_1 sqrt(3) + u_2 >= 0 is the
    sector 0 <= arg <= 2 pi/3 and excludes the second point.
  * 1.6-1.12 (p. 243): the determinants (exactly, sign included) and the
    Gram matrices: 1.6 is orthogonal iff a_1 = a_2; 1.7 iff a_1 = a_2 =
    a_3 (corrected; the printed "yes if a_1 = a_2" is refuted with a_1 =
    a_2 = 1, a_3 = 2); 1.8 (ellipsoidal): the confocal identities
    sum_i x_i^2/(a_i - u_j) = 1, positivity of the x_i^2 at a point of the
    domain, orthogonality, and J^2 equal to the square of the printed
    determinant; 1.9-1.12 orthogonal with the printed determinants; 1.11:
    ch u_1 sin u_2 (ch^2 u_1 - sin^2 u_2) (corrected; the printed
    sh^2 u_1 - sin^2 u_2 is refuted); where the answers say so, J = 0
    exactly over the axis x_1 = x_2 = 0.
  * 1.13-1.23 (pp. 243-244): the transformed expressions by the chain rule
    with formal jets: 1.13 (y > 0, v > u^2, J = 2y), 1.14 a)-g), 1.15
    (and J = 2a), 1.16, 1.17 a), b), 1.18 (the printed expansions of
    V_uu and V_vv, the harmonicity of f forced by the Cauchy-Riemann
    relations and the resulting identity), 1.19, 1.20 (the hint formulas
    and the polar Cauchy-Riemann conditions), 1.21-1.23.

What these checks do NOT establish.  Each check is a polynomial or
rational-function identity in the written variables (cos, sin modulo
c^2 + s^2 = 1, e^u as a variable), an exact value at a stated point, or an
exact symbolic derivative.  Statements about where a correspondence is
one-to-one rest on the checked determinants and images together with an
argument stated in the comments, not on computation; in 1.5 the
injectivity of z -> z^3 on the open corrected sector (the argument is
tripled) is such an argument.  The coordinate lines and surfaces (parts
a), b) of the problems, figures 113-116 and 1-7) are not checked.
Nothing here compares our text with the printed book.
"""
from sage.all import (
    AA, QQ, SR, PolynomialRing, arctan, assume, cos, diff, forget, limit,
    matrix, oo, sin, sqrt,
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
    """A derivation of a polynomial ring (or its fraction field) given by
    the images of some generators; the other generators are constants."""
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
    """f (polynomial or fraction) is zero modulo the prime ideal I."""
    if is_fraction(f):
        f = f.numerator()
    return I.reduce(I.ring()(f)) == 0


def equal(I, f, g):
    return vanishes(I, f - g)


def jacobi(fs, Ds):
    """Jacobi matrix: one row per function, one column per derivation."""
    return matrix([[d(f) for d in Ds] for f in fs])


def gram(M):
    return M.transpose() * M


def offdiag_vanish(I, G):
    n = G.nrows()
    return all(vanishes(I, G[i, j]) for i in range(n) for j in range(n)
               if i != j)


def jet_names(prefix, coords):
    first = [prefix + c for c in coords]
    second = [prefix + coords[i] + coords[j]
              for i in range(len(coords)) for j in range(i, len(coords))]
    return first + second


def jets(R, prefix, coords):
    """(F1, F2): symbols of the first and second partial derivatives."""
    g = dict(zip(R.variable_names(), R.gens()))
    n = len(coords)
    F1 = [g[prefix + c] for c in coords]
    F2 = [[g[prefix + coords[min(i, j)] + coords[max(i, j)]]
           for j in range(n)] for i in range(n)]
    return F1, F2


def chain(F1, F2, ys, Ds):
    """Derivatives of G(new) = F(y_1(new), ..., y_m(new)) up to order 2.

    F1[k], F2[k][p]: the derivatives of F at y (formal jets); ys: the inner
    functions; Ds: the derivations in the new variables.
    """
    n, m = len(Ds), len(ys)
    dy = [[D(y) for D in Ds] for y in ys]
    G1 = [sum(F1[k] * dy[k][j] for k in range(m)) for j in range(n)]
    G2 = [[sum(F2[k][p] * dy[k][j] * dy[p][l]
               for k in range(m) for p in range(m))
           + sum(F1[k] * Ds[l](dy[k][j]) for k in range(m))
           for l in range(n)] for j in range(n)]
    return G1, G2


def cmul(z, w):
    return (z[0] * w[0] - z[1] * w[1], z[0] * w[1] + z[1] * w[0])


def ring(names):
    R = PolynomialRing(QQ, names)
    return R, dict(zip(names, R.gens()))


# ---------------------------------------------------------------------------
# pp. 9-10: the metric of curvilinear coordinates.


def theory():
    R, v = ring(['r', 'ct', 'st', 'cp', 'sp'])
    r, ct, st, cp, sp = (v[k] for k in ['r', 'ct', 'st', 'cp', 'sp'])
    I = R.ideal([ct**2 + st**2 - 1, cp**2 + sp**2 - 1])
    Ds = [derivation({r: 1}), derivation({ct: -st, st: ct}),
          derivation({cp: -sp, sp: cp})]
    G = gram(jacobi([r * st * cp, r * st * sp, r * ct], Ds))
    check(offdiag_vanish(I, G) and vanishes(I, G[0, 0] - 1)
          and vanishes(I, G[1, 1] - r**2)
          and vanishes(I, G[2, 2] - r**2 * st**2),
          'pp. 9-10: spherical coordinates: g_ij = <r_i, r_j> = diag(1, '
          'r^2, r^2 sin^2 theta), Lame coefficients 1, r, r sin theta')


# ---------------------------------------------------------------------------
# Problems 1.1-1.5: plane coordinates.


def plane_systems():
    # 1.1: x_1/a_1 + i x_2/a_2 = u_1 e^(i u_2).
    R, v = ring(['a1', 'a2', 'u1', 'c', 's'])
    a1, a2, u1, c, s = (v[k] for k in ['a1', 'a2', 'u1', 'c', 's'])
    I = R.ideal([c**2 + s**2 - 1])
    D1, D2 = derivation({u1: 1}), derivation({c: -s, s: c})
    x = [a1 * u1 * c, a2 * u1 * s]                     # answer 1.1 a)
    check(x[0] / a1 == u1 * c and x[1] / a2 == u1 * s,
          '1.1 a): x_1/a_1 + i x_2/a_2 = u_1 (cos u_2 + i sin u_2)')
    M = jacobi(x, [D1, D2])
    check(vanishes(I, M.det() - a1 * a2 * u1),
          '1.1 v): |dx_i/du_j| = a_1 a_2 u_1')
    check(vanishes(I, M.change_ring(R.fraction_field()).inverse().det()
                   - 1 / (a1 * a2 * u1)),
          '1.1 v): |du_i/dx_j| = 1/(a_1 a_2 u_1)')
    # the explicit inverse map on the half-plane x_1 > 0
    A1, A2, X1, X2, U1, U2 = SR.var('A1 A2 X1 X2 U1 U2')
    assume(A1 > 0, A2 > 0, U1 > 0, U2 > -SR.pi() / 2, U2 < SR.pi() / 2)
    inv = [sqrt(X1**2 / A1**2 + X2**2 / A2**2), arctan(A1 * X2 / (A2 * X1))]
    Minv = matrix([[diff(f, X) for X in [X1, X2]] for f in inv])
    d = Minv.det().subs({X1: A1 * U1 * cos(U2), X2: A2 * U1 * sin(U2)})
    e = (d - 1 / (A1 * A2 * U1)).simplify_full()
    check(bool(e.canonicalize_radical().simplify_full() == 0),
          '1.1 v): the inverse map u_1 = sqrt(x_1^2/a_1^2 + x_2^2/a_2^2), '
          'u_2 = arctg(a_1 x_2/(a_2 x_1)) has determinant 1/(a_1 a_2 u_1)')
    forget()
    check([xi.subs({u1: 0}) for xi in x] == [0, 0],
          '1.1 v): J = 0 only at u_1 = 0, which is the origin x_1 = x_2 = 0 '
          'for every u_2')
    check([xi.subs({a1: 1, a2: 1}) for xi in x] == [u1 * c, u1 * s],
          '1.1: for a_1 = a_2 = 1 the coordinates are the polar ones (Fig. '
          '113)')

    # 1.2-1.4: e^(u_1) = q, cos u_2 = c, sin u_2 = s.
    R, v = ring(['q', 'c', 's'])
    q, c, s = v['q'], v['c'], v['s']
    I = R.ideal([c**2 + s**2 - 1])
    D1, D2 = derivation({q: q}), derivation({c: -s, s: c})
    ch, sh = (q + 1 / q) / 2, (q - 1 / q) / 2
    ew = (q * c, q * s)                                # e^w, w = u_1 + i u_2
    emw = (c / q, -s / q)                              # e^(-w)
    chw = ((ew[0] + emw[0]) / 2, (ew[1] + emw[1]) / 2)
    x = [c * ch, s * sh]                               # answer 1.2 a)
    check(equal(I, x[0], chw[0]) and equal(I, x[1], chw[1]),
          '1.2 a): ch(u_1 + i u_2) = cos u_2 ch u_1 + i sin u_2 sh u_1')
    J = jacobi(x, [D1, D2]).det()
    check(equal(I, J, sh**2 + s**2),
          '1.2 v): |dx_i/du_j| = sh^2 u_1 + sin^2 u_2')
    check(equal(I, jacobi(x, [D1, D2]).inverse().det(), 1 / (sh**2 + s**2)),
          '1.2 v): |du_i/dx_j| = 1/(sh^2 u_1 + sin^2 u_2)')

    # 1.4: th(w/2) = (e^w - 1)/(e^w + 1).
    den = c + ch
    X = (sh / den, s / den)                            # answer 1.4 a)
    lhs = cmul(X, (ew[0] + 1, ew[1]))
    check(equal(I, lhs[0], ew[0] - 1) and equal(I, lhs[1], ew[1]),
          '1.4 a): x_1 + i x_2 = (sh u_1 + i sin u_2)/(cos u_2 + ch u_1) '
          'satisfies (x_1 + i x_2)(e^w + 1) = e^w - 1, i.e. it is th(w/2)')
    M = jacobi(list(X), [D1, D2])
    check(equal(I, M.det(), 1 / den**2),
          '1.4 v): |dx_i/du_j| = 1/(cos u_2 + ch u_1)^2')
    check(equal(I, M.inverse().det(), den**2),
          '1.4 v): |du_i/dx_j| = (cos u_2 + ch u_1)^2')
    check(den.numerator().subs({q: 1, c: -1, s: 0}) == 0,
          '1.4: at u_1 = 0, u_2 = pi the denominator cos u_2 + ch u_1 '
          'vanishes: the point at infinity')
    Q, CC, SS = SR.var('Q CC SS')
    Xs = [(Q**2 - 1) / (2 * Q * CC + Q**2 + 1),
          2 * Q * SS / (2 * Q * CC + Q**2 + 1)]
    check([limit(e, Q=oo) for e in Xs] == [1, 0]
          and [limit(e, Q=0) for e in Xs] == [-1, 0],
          '1.4: u_1 -> +oo (q -> oo) gives (1, 0), u_1 -> -oo (q -> 0) '
          'gives (-1, 0)')

    # 1.3 and 1.5: polynomial maps.
    R, v = ring(['u1', 'u2'])
    u1, u2 = v['u1'], v['u2']
    I = R.ideal([R.zero()])
    D1, D2 = derivation({u1: 1}), derivation({u2: 1})
    x = [u1**2 - u2**2, 2 * u1 * u2]                   # answer 1.3 a)
    check((x[0], x[1]) == cmul((u1, u2), (u1, u2)),
          '1.3 a): (u_1 + i u_2)^2 = u_1^2 - u_2^2 + 2 i u_1 u_2')
    M = jacobi(x, [D1, D2])
    check(M.det() == 4 * (u1**2 + u2**2),
          '1.3 v): |dx_i/du_j| = 4(u_1^2 + u_2^2)')
    check(M.change_ring(R.fraction_field()).inverse().det()
          == 1 / (4 * (u1**2 + u2**2)),
          '1.3 v): |du_i/dx_j| = 1/(4(u_1^2 + u_2^2))')
    x = [u1**3 - 3 * u1 * u2**2, 3 * u1**2 * u2 - u2**3]   # answer 1.5 a)
    check((x[0], x[1]) == cmul(cmul((u1, u2), (u1, u2)), (u1, u2)),
          '1.5 a): (u_1 + i u_2)^3 = u_1^3 - 3 u_1 u_2^2 + i(3 u_1^2 u_2 '
          '- u_2^3)')
    M = jacobi(x, [D1, D2])
    check(M.det() == 9 * (u1**2 + u2**2)**2,
          '1.5 v): |dx_i/du_j| = 9(u_1^2 + u_2^2)^2')
    check(M.change_ring(R.fraction_field()).inverse().det()
          == 1 / (9 * (u1**2 + u2**2)**2),
          '1.5 v): |du_i/dx_j| = 1/(9(u_1^2 + u_2^2)^2)')

    # 1.5: the domain (exact real algebraic numbers).
    r3 = AA(3).sqrt()
    printed = lambda U1, U2: U2 >= 0 and U1 + U2 * r3 >= 0
    corrected = lambda U1, U2: U2 >= 0 and U1 * r3 + U2 >= 0
    cube = lambda U1, U2: (U1**3 - 3 * U1 * U2**2, 3 * U1**2 * U2 - U2**3)
    z1 = (AA(1), AA(1) / 10)
    w = (AA(-1) / 2, r3 / 2)                           # e^(2 pi i/3)
    z2 = cmul(w, z1)
    check(cube(*z1) == cube(*z2) and z1 != z2
          and z1[1] > 0 and z1[0] + z1[1] * r3 > 0,
          '1.5: z_1 = 1 + i/10 and z_2 = e^(2 pi i/3) z_1 are distinct and '
          'have the same image under z -> z^3')
    refuted(not (z2[1] > 0 and z2[0] + z2[1] * r3 > 0),
            '1.5: printed domain u_2 >= 0, u_1 + u_2 sqrt(3) >= 0: z_2 is '
            'an interior point of it too, so (u_1, u_2) is not one-to-one '
            'on an open set')
    check(not corrected(*z2) and corrected(*z1),
          '1.5: the corrected domain u_1 sqrt(3) + u_2 >= 0 contains z_1 '
          'and excludes z_2')
    # the boundary rays: (-1, sqrt 3) has argument 2 pi/3, (-sqrt 3, 1) has
    # argument 5 pi/6; both lie in the upper half-plane
    pi_ = SR.pi()
    check(corrected(AA(-1), r3) and r3 * (-1) + r3 == 0
          and AA(cos(2 * pi_ / 3)) == -1 / AA(2)
          and AA(sin(2 * pi_ / 3)) == r3 / 2
          and printed(-r3, AA(1)) and -r3 + 1 * r3 == 0
          and AA(cos(5 * pi_ / 6)) == -r3 / 2
          and AA(sin(5 * pi_ / 6)) == 1 / AA(2),
          '1.5: the corrected sector is 0 <= arg <= 2 pi/3 (boundary '
          '(-1, sqrt 3)); the printed one is 0 <= arg <= 5 pi/6 (boundary '
          '(-sqrt 3, 1)); z^3 triples the argument, so only the first is '
          'mapped one-to-one (up to its boundary rays) onto the plane')


# ---------------------------------------------------------------------------
# Problems 1.6-1.12: space coordinates.


def space_systems():
    # 1.6: generalized cylindrical coordinates.
    R, v = ring(['a1', 'a2', 'a3', 'u1', 'c2', 's2', 'c3', 's3', 'u3'])
    a1, a2, a3, u1, c2, s2, c3, s3, u3 = (
        v[k] for k in ['a1', 'a2', 'a3', 'u1', 'c2', 's2', 'c3', 's3', 'u3'])
    I = R.ideal([c2**2 + s2**2 - 1, c3**2 + s3**2 - 1])
    Du1 = derivation({u1: 1})
    Du2 = derivation({c2: -s2, s2: c2})
    Du3 = derivation({c3: -s3, s3: c3})
    Du3lin = derivation({u3: 1})
    x = [a1 * u1 * c2, a2 * u1 * s2, u3]
    M = jacobi(x, [Du1, Du2, Du3lin])
    check(vanishes(I, M.det() - a1 * a2 * u1),
          '1.6 b): |dx_i/du_j| = a_1 a_2 u_1 (|du_i/dx_j| its reciprocal)')
    check([e.subs({u1: 0}) for e in x[:2]] == [0, 0],
          '1.6 b): J = 0 at u_1 = 0, i.e. on the axis x_1 = x_2 = 0')
    G = gram(M)
    check(vanishes(I, G[0, 1] - u1 * c2 * s2 * (a2**2 - a1**2))
          and vanishes(I, G[0, 2]) and vanishes(I, G[1, 2]),
          '1.6 v): g_12 = (a_2^2 - a_1^2) u_1 cos u_2 sin u_2, g_13 = g_23 '
          '= 0: orthogonal iff a_1 = a_2')

    # 1.7: generalized spherical coordinates.
    x = [a1 * u1 * s2 * c3, a2 * u1 * s2 * s3, a3 * u1 * c2]
    M = jacobi(x, [Du1, Du2, Du3])
    check(vanishes(I, M.det() - a1 * a2 * a3 * u1**2 * s2),
          '1.7 b): |dx_i/du_j| = a_1 a_2 a_3 u_1^2 sin u_2')
    check(all(e.subs({u1: 0}) == 0 for e in x[:2])
          and all(e.subs({s2: 0}) == 0 for e in x[:2]),
          '1.7 b): J = 0 (u_1 = 0 or sin u_2 = 0) only on the axis x_1 = '
          'x_2 = 0')
    G = gram(M)
    P12 = a1**2 * c3**2 + a2**2 * s3**2 - a3**2
    check(vanishes(I, G[0, 1] - u1 * s2 * c2 * P12)
          and vanishes(I, G[0, 2] - u1 * s2**2 * s3 * c3 * (a2**2 - a1**2))
          and vanishes(I, G[1, 2]
                       - u1**2 * s2 * c2 * s3 * c3 * (a2**2 - a1**2)),
          '1.7: g_12 = u_1 sin u_2 cos u_2 (a_1^2 cos^2 u_3 + a_2^2 sin^2 '
          'u_3 - a_3^2), g_13, g_23 proportional to a_2^2 - a_1^2')
    check(P12.subs({c3: 1, s3: 0}) == a1**2 - a3**2
          and P12.subs({c3: 0, s3: 1}) == a2**2 - a3**2,
          '1.7 v): g_12 = 0 for all u_3 forces a_1^2 = a_3^2 = a_2^2')
    eq = {a2: a1, a3: a1}
    check(offdiag_vanish(I, G.subs(eq)),
          '1.7 v) (corrected): orthogonal if a_1 = a_2 = a_3')
    refuted(offdiag_vanish(I, G.subs({a1: 1, a2: 1, a3: 2})),
            '1.7 v): printed "yes if a_1 = a_2" (a_1 = a_2 = 1, a_3 = 2: '
            'g_12 = -3 u_1 sin u_2 cos u_2)')

    # 1.8: ellipsoidal coordinates (rational identities in the squares).
    R8, v = ring(['a1', 'a2', 'a3', 'u1', 'u2', 'u3'])
    a = [v['a1'], v['a2'], v['a3']]
    u = [v['u1'], v['u2'], v['u3']]
    F8 = R8.fraction_field()
    prod_au = lambda i: (a[i] - u[0]) * (a[i] - u[1]) * (a[i] - u[2])
    X2 = [F8(prod_au(0)) / ((a[1] - a[0]) * (a[2] - a[0])),
          F8(prod_au(1)) / ((a[2] - a[1]) * (a[0] - a[1])),
          F8(prod_au(2)) / ((a[0] - a[2]) * (a[1] - a[2]))]
    for j in range(3):
        check(sum(X2[i] / (a[i] - u[j]) for i in range(3)) == 1,
              f'1.8: sum_i x_i^2/(a_i - u_{j + 1}) = 1: the coordinate '
              'surfaces are confocal quadrics')
    Ds8 = [derivation({u[j]: 1}) for j in range(3)]
    check(all(Ds8[j](X2[i]) == X2[i] / (u[j] - a[i])
              for i in range(3) for j in range(3)),
          '1.8: d(x_i^2)/du_j = x_i^2/(u_j - a_i), so dx_i/du_j = '
          'x_i/(2(u_j - a_i))')
    g = lambda j, k: sum(X2[i] / (4 * (u[j] - a[i]) * (u[k] - a[i]))
                         for i in range(3))
    check(g(0, 1) == 0 and g(0, 2) == 0 and g(1, 2) == 0,
          '1.8 v): g_jk = sum_i x_i^2/(4(u_j - a_i)(u_k - a_i)) = 0 for '
          'j != k: orthogonal')
    Cauchy = matrix(F8, 3, 3, lambda i, j: 1 / (2 * (u[j] - a[i])))
    J2 = X2[0] * X2[1] * X2[2] * Cauchy.det()**2
    Vu = (u[0] - u[1]) * (u[2] - u[0]) * (u[1] - u[2])
    P9 = prod_au(0) * prod_au(1) * prod_au(2)
    check(J2 == Vu**2 / (64 * (-P9)),
          '1.8 b): J^2 = [(u_1 - u_2)(u_3 - u_1)(u_2 - u_3)]^2/(64 (-prod '
          '(a_i - u_j))): |dx_i/du_j| is the printed value (its reciprocal '
          'the second one)')
    pt = {a[0]: 3, a[1]: 2, a[2]: 1, u[0]: 0, u[1]: QQ(3) / 2,
          u[2]: QQ(5) / 2}
    check(all(e.subs(pt) > 0 for e in X2) and (-P9).subs(pt) > 0
          and Vu.subs(pt) > 0,
          '1.8: at a = (3, 2, 1), u = (0, 3/2, 5/2) (u_1 < a_3 < u_2 < a_2 '
          '< u_3 < a_1): x_i^2 > 0, -prod(a_i - u_j) > 0 and the printed '
          'numerator is > 0')

    # 1.9: parabolic coordinates in space.
    R9, v = ring(['u1', 'u2', 'c3', 's3'])
    u1, u2, c3, s3 = (v[k] for k in ['u1', 'u2', 'c3', 's3'])
    I = R9.ideal([c3**2 + s3**2 - 1])
    x = [u1 * u2 * c3, u1 * u2 * s3, (u1**2 - u2**2) / 2]
    M = jacobi(x, [derivation({u1: 1}), derivation({u2: 1}),
                   derivation({c3: -s3, s3: c3})])
    check(vanishes(I, M.det() - (u1**3 * u2 + u2**3 * u1)),
          '1.9 b): |dx_i/du_j| = u_1^3 u_2 + u_2^3 u_1')
    check(vanishes(I, x[0]**2 + x[1]**2 - u1**2 * u2**2),
          '1.9 b): x_1^2 + x_2^2 = u_1^2 u_2^2: J = u_1 u_2(u_1^2 + u_2^2) '
          '= 0 exactly over the axis x_1 = x_2 = 0')
    check(offdiag_vanish(I, gram(M)), '1.9 v): orthogonal')

    # 1.10-1.12: e^(u_1) = q.
    R, v = ring(['q', 'c2', 's2', 'c3', 's3'])
    q, c2, s2, c3, s3 = (v[k] for k in ['q', 'c2', 's2', 'c3', 's3'])
    I = R.ideal([c2**2 + s2**2 - 1, c3**2 + s3**2 - 1])
    Ds = [derivation({q: q}), derivation({c2: -s2, s2: c2}),
          derivation({c3: -s3, s3: c3})]
    ch, sh = (q + 1 / q) / 2, (q - 1 / q) / 2
    x = [sh * s2 * c3, sh * s2 * s3, ch * c2]
    M = jacobi(x, Ds)
    check(equal(I, M.det(), sh * s2 * (sh**2 + s2**2)),
          '1.10 b): |dx_i/du_j| = sh u_1 sin u_2 (sh^2 u_1 + sin^2 u_2)')
    check(offdiag_vanish(I, gram(M)), '1.10 v): orthogonal')
    x = [ch * s2 * c3, ch * s2 * s3, sh * c2]
    M = jacobi(x, Ds)
    check(equal(I, M.det(), ch * s2 * (ch**2 - s2**2)),
          '1.11 b) (corrected): |dx_i/du_j| = ch u_1 sin u_2 (ch^2 u_1 - '
          'sin^2 u_2)')
    check(equal(I, ch**2 - s2**2, sh**2 + c2**2),
          '1.11 b): ch^2 u_1 - sin^2 u_2 = sh^2 u_1 + cos^2 u_2 (zero only '
          'at u_1 = 0, u_2 = pi/2)')
    refuted(equal(I, M.det(), ch * s2 * (sh**2 - s2**2)),
            '1.11 b): printed ch u_1 sin u_2 (sh^2 u_1 - sin^2 u_2)')
    check(offdiag_vanish(I, gram(M)), '1.11 v): orthogonal')
    den = ch - c2
    x = [sh * c3 / den, sh * s3 / den, s2 / den]
    M = jacobi(x, Ds)
    check(equal(I, M.det(), sh / den**3),
          '1.12 b): |dx_i/du_j| = sh u_1/(ch u_1 - cos u_2)^3')
    check(equal(I, M.inverse().det(), den**3 / sh),
          '1.12 b): |du_i/dx_j| = (ch u_1 - cos u_2)^3/sh u_1')
    check(offdiag_vanish(I, gram(M)), '1.12 v): orthogonal')


# ---------------------------------------------------------------------------
# Problems 1.13-1.23: changes of variables in differential expressions.


def expressions():
    # 1.13: u = x, v = x^2 + y^2; z(x, y) = Z(u, v).
    names = ['x', 'y'] + jet_names('Z', ['u', 'v'])
    R, v = ring(names)
    x, y = v['x'], v['y']
    Z1, Z2 = jets(R, 'Z', ['u', 'v'])
    Dx, Dy = derivation({x: 1}), derivation({y: 1})
    uv = [x, x**2 + y**2]
    z1, _ = chain(Z1, Z2, uv, [Dx, Dy])
    check(y * z1[0] - x * z1[1] == y * Z1[0],
          '1.13: y dz/dx - x dz/dy = y dZ/du, and y = sqrt(v - u^2) for '
          'y > 0')
    check(uv[1] - uv[0]**2 == y**2,
          '1.13: v - u^2 = y^2 > 0: the range is v > u^2')
    check(jacobi(uv, [Dx, Dy]).det() == 2 * y,
          '1.13: d(u, v)/d(x, y) = 2y: a coordinate system for y > 0 (or '
          'y < 0)')

    # 1.14: polar coordinates; u(x, y) = U(r, phi).
    names = ['r', 'c', 's'] + jet_names('u', ['x', 'y'])
    R, v = ring(names)
    r, c, s = v['r'], v['c'], v['s']
    I = R.ideal([c**2 + s**2 - 1])
    u1, u2 = jets(R, 'u', ['x', 'y'])
    Dr, Dp = derivation({r: 1}), derivation({c: -s, s: c})
    X, Y = r * c, r * s
    U1, U2 = chain(u1, u2, [X, Y], [Dr, Dp])
    check(equal(I, X * u1[1] - Y * u1[0], U1[1]),
          '1.14 a): x u_y - y u_x = u_phi')
    check(equal(I, X * u1[0] - Y * u1[1],
                r * (c**2 - s**2) * U1[0] - 2 * s * c * U1[1]),
          '1.14 b): x u_x - y u_y = r cos 2 phi u_r - sin 2 phi u_phi')
    check(equal(I, u1[0]**2 + u1[1]**2, U1[0]**2 + U1[1]**2 / r**2),
          '1.14 v): u_x^2 + u_y^2 = u_r^2 + u_phi^2/r^2')
    check(equal(I, u2[0][0] + u2[1][1],
                U2[0][0] + U2[1][1] / r**2 + U1[0] / r),
          '1.14 g): u_xx + u_yy = u_rr + u_phiphi/r^2 + u_r/r')
    # 1.20: the hint formulas and the Cauchy-Riemann conditions
    names = ['r', 'c', 's'] + ['ux', 'uy', 'vx', 'vy']
    R, v = ring(names)
    r, c, s, ux, uy, vx, vy = (v[k] for k in names)
    I = R.ideal([c**2 + s**2 - 1])
    U = [ux * c + uy * s, -ux * r * s + uy * r * c]     # u_rho, u_phi
    V = [vx * c + vy * s, -vx * r * s + vy * r * c]
    check(equal(I, U[0] * c - s / r * U[1], ux)
          and equal(I, U[0] * s + c / r * U[1], uy)
          and equal(I, V[0] * c - s / r * V[1], vx)
          and equal(I, V[0] * s + c / r * V[1], vy),
          '1.20: the four hint formulas (u_x = u_rho cos phi - sin phi/rho '
          'u_phi, ...)')
    check(equal(I, U[0] - V[1] / r, (ux - vy) * c + (uy + vx) * s)
          and equal(I, V[0] + U[1] / r, (vx + uy) * c - (ux - vy) * s),
          '1.20: u_rho - v_phi/rho and v_rho + u_phi/rho are rotations of '
          '(u_x - v_y, u_y + v_x): the two systems of conditions are '
          'equivalent')

    # 1.15: u = y + a x, v = y - a x; z(x, y) = Z(u, v).
    names = ['a', 'x', 'y'] + jet_names('Z', ['u', 'v'])
    R, v = ring(names)
    a, x, y = v['a'], v['x'], v['y']
    Z1, Z2 = jets(R, 'Z', ['u', 'v'])
    Dx, Dy = derivation({x: 1}), derivation({y: 1})
    uv = [y + a * x, y - a * x]
    _, z2 = chain(Z1, Z2, uv, [Dx, Dy])
    check(z2[0][0] - a**2 * z2[1][1] == -4 * a**2 * Z2[0][1],
          '1.15: z_xx - a^2 z_yy = -4 a^2 z_uv')
    check(jacobi(uv, [Dx, Dy]).det() == 2 * a,
          '1.15: d(u, v)/d(x, y) = 2a: regular iff a != 0')

    # 1.16: x = (u^2 - v^2)/2, y = u v; Z(u, v) = z(x, y).
    names = ['u', 'v', 'k', 'z0'] + jet_names('z', ['x', 'y'])
    R, v = ring(names)
    u, vv, k, z0 = v['u'], v['v'], v['k'], v['z0']
    z1, z2 = jets(R, 'z', ['x', 'y'])
    Du, Dv = derivation({u: 1}), derivation({vv: 1})
    _, Z2 = chain(z1, z2, [(u**2 - vv**2) / 2, u * vv], [Du, Dv])
    check(Z2[0][0] + Z2[1][1] + (u**2 + vv**2) * k**2 * z0
          == (u**2 + vv**2) * (z2[0][0] + z2[1][1] + k**2 * z0),
          '1.16: z_uu + z_vv + (u^2 + v^2) k^2 z = (u^2 + v^2)(z_xx + z_yy '
          '+ k^2 z): the equation becomes the printed one')

    # 1.17: spherical coordinates; V(x, y, z) = W(r, theta, phi).
    names = ['r', 'ct', 'st', 'cp', 'sp'] + jet_names('V', ['x', 'y', 'z'])
    R, v = ring(names)
    r, ct, st, cp, sp = (v[k] for k in ['r', 'ct', 'st', 'cp', 'sp'])
    I = R.ideal([ct**2 + st**2 - 1, cp**2 + sp**2 - 1])
    V1, V2 = jets(R, 'V', ['x', 'y', 'z'])
    Ds = [derivation({r: 1}), derivation({ct: -st, st: ct}),
          derivation({cp: -sp, sp: cp})]
    W1, W2 = chain(V1, V2, [r * st * cp, r * st * sp, r * ct], Ds)
    check(equal(I, sum(e**2 for e in V1),
                W1[0]**2 + W1[1]**2 / r**2 + W1[2]**2 / (r**2 * st**2)),
          '1.17 a): |grad V|^2 = V_r^2 + V_theta^2/r^2 + V_phi^2/(r^2 '
          'sin^2 theta)')
    check(equal(I, V2[0][0] + V2[1][1] + V2[2][2],
                W2[0][0] + W2[1][1] / r**2 + W2[2][2] / (r**2 * st**2)
                + ct / st / r**2 * W1[1] + 2 / r * W1[0]),
          '1.17 b): Laplacian = V_rr + V_thth/r^2 + V_phph/(r^2 sin^2 '
          'theta) + ctg theta/r^2 V_th + 2/r V_r')

    # 1.19: cylindrical coordinates.
    names = ['r', 'c', 's', 'z'] + jet_names('V', ['x', 'y', 'z'])
    R, v = ring(names)
    r, c, s, z = v['r'], v['c'], v['s'], v['z']
    I = R.ideal([c**2 + s**2 - 1])
    V1, V2 = jets(R, 'V', ['x', 'y', 'z'])
    Ds = [derivation({r: 1}), derivation({c: -s, s: c}), derivation({z: 1})]
    W1, W2 = chain(V1, V2, [r * c, r * s, z], Ds)
    check(equal(I, V2[0][0] + V2[1][1] + V2[2][2],
                W2[0][0] + W2[1][1] / r**2 + W2[2][2] + W1[0] / r),
          '1.19: Laplacian = V_rr + V_phph/r^2 + V_zz + V_r/r')

    # 1.18: x = f(u, v), y = phi(u, v), f_u = phi_v, f_v = -phi_u.
    names = ['fu', 'fv', 'fuu', 'fuv', 'fvv'] + jet_names('V', ['x', 'y'])
    R, v = ring(names)
    fu, fv, fuu, fuv, fvv = (v[k] for k in names[:5])
    V1, V2 = jets(R, 'V', ['x', 'y'])
    d1 = [[fu, fv], [-fv, fu]]                     # d1[k][j]: dy_k/du_j
    phi_uv, phi_vu = -fvv, fuu                     # d/dv(-f_v), d/du(f_u)
    check(phi_uv - phi_vu == -(fuu + fvv),
          '1.18: phi_uv = phi_vu forces f_uu + f_vv = 0')
    d2 = [[[fuu, fuv], [fuv, fvv]],                # f
          [[-fuv, -fvv], [-fvv, fuv]]]             # phi with phi_vu = phi_uv
    G2 = [[sum(V2[k][p] * d1[k][j] * d1[p][l]
               for k in range(2) for p in range(2))
           + sum(V1[k] * d2[k][j][l] for k in range(2))
           for l in range(2)] for j in range(2)]
    Vxx, Vyy, Vxy = V2[0][0], V2[1][1], V2[0][1]
    Vx, Vy = V1
    check(G2[0][0] == Vxx * fu**2 + Vyy * fv**2 - 2 * Vxy * fu * fv
          + Vx * fuu - Vy * fuv,
          '1.18: the printed V_uu')
    check(G2[1][1].subs({fvv: -fuu}) == (Vxx * fv**2 + Vyy * fu**2
                                         + 2 * Vxy * fu * fv
                                         + Vx * fvv + Vy * fuv).subs(
              {fvv: -fuu}),
          '1.18: the printed V_vv (phi_vv = f_uv)')
    check((G2[0][0] + G2[1][1]).subs({fvv: -fuu})
          == (Vxx + Vyy) * (fu**2 + fv**2),
          '1.18: V_uu + V_vv = (V_xx + V_yy)(f_u^2 + f_v^2)')

    # 1.21-1.23: V_xx + V_yy in the coordinates u, v of w = f(z).
    names = ['u', 'v', 'q', 'c', 's'] + jet_names('V', ['x', 'y'])
    R, v = ring(names)
    u, vv, c, s = (v[k] for k in ['u', 'v', 'c', 's'])
    I = R.ideal([c**2 + s**2 - 1])
    V1, V2 = jets(R, 'V', ['x', 'y'])
    lap = V2[0][0] + V2[1][1]
    Du, Dv = derivation({u: 1}), derivation({vv: 1})
    _, W2 = chain(V1, V2, [u**2 - vv**2, 2 * u * vv], [Du, Dv])
    check(equal(I, lap, (W2[0][0] + W2[1][1]) / (4 * (u**2 + vv**2))),
          '1.21: w = z^2: V_xx + V_yy = (V_uu + V_vv)/(4(u^2 + v^2))')
    names_a = names + ['a']
    Ra, va = ring(names_a)
    qa, ca, sa, aa = va['q'], va['c'], va['s'], va['a']
    Ia = Ra.ideal([ca**2 + sa**2 - 1])
    V1a, V2a = jets(Ra, 'V', ['x', 'y'])
    Du, Dv = derivation({qa: qa}), derivation({ca: -sa, sa: ca})
    ch, sh = (qa + 1 / qa) / 2, (qa - 1 / qa) / 2
    _, W2 = chain(V1a, V2a, [aa * ch * ca, aa * sh * sa], [Du, Dv])
    check(equal(Ia, V2a[0][0] + V2a[1][1],
                (W2[0][0] + W2[1][1]) / (aa**2 * (sh**2 + sa**2))),
          '1.22: w = a ch z: V_xx + V_yy = (V_uu + V_vv)/(a^2(sh^2 u + '
          'sin^2 v))')
    _, W2 = chain(V1a, V2a, [qa * ca, qa * sa], [Du, Dv])
    check(equal(Ia, V2a[0][0] + V2a[1][1], (W2[0][0] + W2[1][1]) / qa**2),
          '1.23: w = e^z: V_xx + V_yy = e^(-2u)(V_uu + V_vv)')


def main():
    theory()
    plane_systems()
    space_systems()
    expressions()
    print(f'ok section-01: {COUNT[0]} checks')


if __name__ == '__main__':
    main()
