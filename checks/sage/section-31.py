r"""Exact checks of Section 31 "Differential forms" (Sage).

Run: sage -python checks/sage/section-31.py (plain asserts; do not use -O).
The last line of the output is "ok section-31: N checks".

Book: A. S. Mishchenko, Yu. P. Solov'ev, A. T. Fomenko, Sbornik zadach po
differentsial'noi geometrii i topologii, 2nd ed., Fizmatlit, Moscow, 2004,
Section 31 (problems 31.1-31.16, pp. 204-208; the section has no
answers).  Pages are the printed pages.  The expected values are the
book's: fields, curves and formulas written below as literals read off the
printed page; our Typst source is not parsed.  Where the book is wrong,
the printed reading is kept as a refuted check (function `refuted`: the
printed reading must fail) next to the corrected one.

Method.  Vector fields in cylindrical (rho, phi, z) and spherical
(r, theta, phi) coordinates are given by their physical components (as
the book's 31.8 shows: (2 cos theta/r^3, sin theta/r^3, 0) is the gradient
of -cos theta/r^2 only in this reading).  Gradient and curl are the
standard formulas in these components; identities are decided by exact
simplification in the symbolic ring (simplify_full == 0).  Curves on the
sphere are given by a rational parametrization (inverse stereographic
projection of a polynomial plane curve), so all their invariants are
rational functions.  Left-invariant forms on a Lie group are alternating
forms on its Lie algebra; the exterior derivative is the
Chevalley-Eilenberg differential
dw(x_0, ..., x_k) = sum_(i<j) (-1)^(i+j) w([x_i, x_j], x_0, ..., x_k),
computed exactly over QQ from structure constants.

What is checked:

  * 31.1 (pp. 204-205): for a curve on the sphere of radius R the normal
    curvature is 1/R, so k_g^2 = k^2 - 1/R^2 with
    k_g = (r', r'', n)/|r'|^3 (an identity of rational functions for a
    generic rational curve on the sphere); for the latitude circle at
    polar angle theta_0 (cos theta_0 = 1/2, 1/5, -1/3, -3/5, ...) the
    printed formula S = (2 pi -+ integral sqrt(k^2 - 1/R^2) ds) R^2 with
    the printed sign rule gives the area 2 pi R^2 (1 - cos theta_0) of
    the cap around the north pole and 2 pi R^2 (1 + cos theta_0) of the
    other cap (Gauss-Bonnet).
  * 31.8 (p. 206): a) the gradient of -cos theta/r^2 is
    (2 cos theta/r^3, sin theta/r^3, 0); b) (f(r), 0, 0) is the gradient
    of a primitive of f; both fields are curl-free.
  * 31.9 (p. 206): the five printed fields are curl-free and are the
    gradients of rho + phi + z, (rho^2 + phi^2 + z^2)/2, rho phi z,
    e^rho sin phi + z^2, rho phi cos z.
  * 31.10 (pp. 206-207): a), в), г), д) are curl-free and are the
    gradients of r theta, r phi^2/2 + theta^2/2, r cos phi sin theta (= x),
    e^r sin theta + ln(1 + phi^2); b) as printed, (2r, 1/r,
    (1/r) sin theta), has nonzero curl (refuted: it has no potential),
    the logged correction C192, (2r, 1/r, 1/(r sin theta)), is the
    gradient of r^2 + theta + phi.
  * 31.11 and 31.13 е) (p. 207): the same field (r, 0, (R + r) sin theta)
    and the same circle {r = R, theta = pi/2} are printed twice; the
    circulation (phi increasing) is 4 pi R^2 in both.
  * 31.16 (p. 208): on so(3), sl(2), gl(2), so(4), sl(3) and the
    nonabelian 2-dimensional algebra every ad-invariant alternating form
    (all degrees) has zero Chevalley-Eilenberg differential, i.e. every
    bi-invariant form is closed; the dimensions of the invariant forms
    (so(4): 1, 0, 0, 2, 0, 0, 1; sl(3): 1, 0, 0, 1, 0, 1, 0, 0, 1) show
    the check is not vacuous, and a left-invariant 1-form on sl(2) that
    is not ad-invariant is not closed.

Not checked: 31.2-31.7, 31.12, 31.13 a)-д), ж), 31.14, 31.15 (integrals,
divergences and curls to be found; the book prints no answers).  31.5 a)
"e phi cos z" is not computed: both readings (e phi, e^phi) are
well-posed problems.

What these checks do NOT establish.  The curve identity of 31.1 is
checked for one generic rational curve with symbolic R (an exact identity
of rational functions, not a proof for all smooth curves, though the
derivation is algebraic); the sign rule is checked on latitude circles
only.  Closedness of bi-invariant forms is checked on the listed Lie
algebras, not for every Lie group.  Nothing here compares our text with
the printed book.
"""
from itertools import combinations

from sage.all import (
    QQ, SR, FractionField, PolynomialRing, acos, cos, diff, exp, function,
    identity_matrix, integrate, log, matrix, pi, sin, sqrt, var, vector,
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


def is_zero(expr):
    return bool(SR(expr).simplify_full() == 0)


# ---------------------------------------------------------------------
# 31.1: geodesic curvature on the sphere and the area formula.

def problem_31_1():
    F = FractionField(PolynomialRing(QQ, 'R,t'))
    R, t = F.gens()
    a, b = t, t ** 2 + 2 * t - 1           # a generic plane curve
    den = a ** 2 + b ** 2 + 1
    r = vector(F, [R * 2 * a / den, R * 2 * b / den,
                   R * (a ** 2 + b ** 2 - 1) / den])
    check(r.dot_product(r) == R ** 2, '31.1: the curve lies on the sphere')
    r1 = vector(F, [c.derivative(t) for c in r])
    r2 = vector(F, [c.derivative(t) for c in r1])
    n = r / R
    v2 = r1.dot_product(r1)
    k2 = r1.cross_product(r2).dot_product(r1.cross_product(r2)) / v2 ** 3
    kg = matrix(F, [r1, r2, n]).det()
    check(r2.dot_product(n) / v2 == -1 / R,
          '31.1: the normal curvature of a curve on the sphere is 1/R')
    check(k2 - 1 / R ** 2 == kg ** 2 / v2 ** 3,
          '31.1: k_g^2 = ((r\', r\'\', n)/|r\'|^3)^2 = k^2 - 1/R^2')
    # Latitude circle at polar angle theta_0, oriented by phi increasing.
    Rs = var('Rs', domain='positive')
    tt = var('tt')
    for c0 in (QQ(1) / 2, QQ(1) / 5, QQ(-1) / 3, QQ(-3) / 5, QQ(0)):
        s0 = sqrt(1 - c0 ** 2)
        k_sq = 1 / (Rs * s0) ** 2
        kg_abs = sqrt(k_sq - 1 / Rs ** 2)
        check(is_zero(kg_abs - abs(c0) / (Rs * s0)),
              '31.1: latitude cos = %s: sqrt(k^2 - 1/R^2) = |cos|/(R sin)'
              % c0)
        length = 2 * pi * Rs * s0
        integral = length * kg_abs
        cap_north = 2 * pi * Rs ** 2 * integrate(sin(tt), tt, 0, acos(c0))
        cap_south = 4 * pi * Rs ** 2 - cap_north
        # The geodesic curvature vector of the circle points to the pole
        # nearer to it: into the northern cap iff cos theta_0 > 0.
        sign_north = -1 if c0 > 0 else 1
        check(is_zero((2 * pi + sign_north * integral) * Rs ** 2 - cap_north)
              and is_zero((2 * pi - sign_north * integral) * Rs ** 2
                          - cap_south),
              '31.1: S = (2 pi -+ int k_g ds) R^2 for both caps, cos = %s'
              % c0)


# ---------------------------------------------------------------------
# 31.8-31.11: gradients and curls in curvilinear coordinates.

rho, phi, z = var('rho phi z', domain='real')
r, th = var('r th', domain='positive')
SR_R = var('R', domain='positive')


def cyl_grad(u):
    return (diff(u, rho), diff(u, phi) / rho, diff(u, z))


def cyl_curl(X):
    Xr, Xp, Xz = X
    return (diff(Xz, phi) / rho - diff(Xp, z),
            diff(Xr, z) - diff(Xz, rho),
            (diff(rho * Xp, rho) - diff(Xr, phi)) / rho)


def sph_grad(u):
    return (diff(u, r), diff(u, th) / r, diff(u, phi) / (r * sin(th)))


def sph_curl(X):
    Xr, Xt, Xp = X
    return ((diff(sin(th) * Xp, th) - diff(Xt, phi)) / (r * sin(th)),
            (diff(Xr, phi) / sin(th) - diff(r * Xp, r)) / r,
            (diff(r * Xt, r) - diff(Xr, th)) / r)


def same(U, V):
    return all(is_zero(a - b) for a, b in zip(U, V))


def problem_31_8_11():
    X8a = (2 * cos(th) / r ** 3, sin(th) / r ** 3, 0)
    check(same(sph_grad(-cos(th) / r ** 2), X8a)
          and same(sph_curl(X8a), (0, 0, 0)),
          '31.8 a): (2 cos theta/r^3, sin theta/r^3, 0) = '
          'grad(-cos theta/r^2)')
    f = function('f')
    Fp = function('F')
    X8b = (f(r), 0, 0)
    check(same(sph_curl(X8b), (0, 0, 0))
          and same(sph_grad(Fp(r)), (diff(Fp(r), r), 0, 0)),
          '31.8 b): (f(r), 0, 0) = grad of a primitive of f')
    cyl = {
        'а': ((1, 1 / rho, 1), rho + phi + z),
        'б': ((rho, phi / rho, z), (rho ** 2 + phi ** 2 + z ** 2) / 2),
        'в': ((phi * z, z, rho * phi), rho * phi * z),
        'г': ((exp(rho) * sin(phi), exp(rho) * cos(phi) / rho, 2 * z),
              exp(rho) * sin(phi) + z ** 2),
        'д': ((phi * cos(z), cos(z), -rho * phi * sin(z)),
              rho * phi * cos(z)),
    }
    for key, (X, u) in cyl.items():
        check(same(cyl_curl(X), (0, 0, 0)) and same(cyl_grad(u), X),
              '31.9 %s): curl X = 0, X = grad(%s)' % (key, u))
    sph = {
        'а': ((th, 1, 0), r * th),
        'б': ((2 * r, 1 / r, 1 / (r * sin(th))), r ** 2 + th + phi),
        'в': ((phi ** 2 / 2, th / r, phi / sin(th)),
              r * phi ** 2 / 2 + th ** 2 / 2),
        'г': ((cos(phi) * sin(th), cos(phi) * cos(th), -sin(phi)),
              r * cos(phi) * sin(th)),
        'д': ((exp(r) * sin(th), exp(r) * cos(th) / r,
               2 * phi / ((1 + phi ** 2) * r * sin(th))),
              exp(r) * sin(th) + log(1 + phi ** 2)),
    }
    for key, (X, u) in sph.items():
        check(same(sph_curl(X), (0, 0, 0)) and same(sph_grad(u), X),
              '31.10 %s): curl X = 0, X = grad(%s)' % (key, u))
    printed_b = (2 * r, 1 / r, sin(th) / r)
    refuted(same(sph_curl(printed_b), (0, 0, 0)),
            '31.10 б) as printed (2r, 1/r, (1/r) sin theta) is potential')
    # 31.11 = 31.13 е): circulation along {r = R, theta = pi/2}.
    X11 = (r, 0, (SR_R + r) * sin(th))
    X13 = (r, 0, (SR_R + r) * sin(th))
    circ = integrate((X11[2] * r * sin(th)).subs(r=SR_R, th=pi / 2),
                     phi, 0, 2 * pi)
    check(X11 == X13 and is_zero(circ - 4 * pi * SR_R ** 2),
          '31.11, 31.13 е): the same problem, circulation 4 pi R^2')


# ---------------------------------------------------------------------
# 31.16: bi-invariant forms are closed.

def structure_constants(basis):
    """c[i][j] = coordinates of [e_i, e_j] for a basis of matrices."""
    n = len(basis)
    flat = matrix(QQ, [B.list() for B in basis])
    c = [[None] * n for _ in range(n)]
    for i in range(n):
        for j in range(n):
            br = basis[i] * basis[j] - basis[j] * basis[i]
            c[i][j] = flat.solve_left(vector(QQ, br.list()))
    return c


def form_value(w, idx):
    """Value of the alternating form w (dict on sorted tuples) on basis
    vectors idx (any order, repetitions allowed)."""
    if len(set(idx)) < len(idx):
        return 0
    order = sorted(range(len(idx)), key=lambda m: idx[m])
    inv = sum(1 for a in range(len(order)) for b in range(a + 1, len(order))
              if order[a] > order[b])
    return (-1) ** inv * w.get(tuple(sorted(idx)), 0)


def form_on(w, vectors):
    """Multilinear extension: vectors are coordinate vectors."""
    total = 0
    k = len(vectors)

    def rec(pos, idx, coef):
        nonlocal total
        if pos == k:
            total += coef * form_value(w, idx)
            return
        for i, x in enumerate(vectors[pos]):
            if x != 0:
                rec(pos + 1, idx + [i], coef * x)
    rec(0, [], 1)
    return total


def ce_differential(w, k, c, n):
    """dw on sorted (k+1)-tuples."""
    out = {}
    unit = [vector(QQ, [1 if m == i else 0 for m in range(n)])
            for i in range(n)]
    for tup in combinations(range(n), k + 1):
        val = 0
        for i in range(k + 1):
            for j in range(i + 1, k + 1):
                rest = [unit[tup[m]] for m in range(k + 1) if m not in (i, j)]
                val += (-1) ** (i + j) * form_on(w, [c[tup[i]][tup[j]]] + rest)
        if val != 0:
            out[tup] = val
    return out


def invariant_forms(k, c, n):
    """Basis of ad-invariant alternating k-forms."""
    tuples = list(combinations(range(n), k))
    if k == 0:
        return [{(): 1}]
    pos = {tp: m for m, tp in enumerate(tuples)}
    rows = []
    for x in range(n):
        for tp in tuples:
            # (x . w)(e_tp) = -sum_m w(e_t1, ..., [x, e_tm], ..., e_tk)
            row = [0] * len(tuples)
            for m in range(k):
                for l, coef in enumerate(c[x][tp[m]]):
                    if coef == 0:
                        continue
                    idx = list(tp)
                    idx[m] = l
                    if len(set(idx)) < k:
                        continue
                    order = sorted(range(k), key=lambda q: idx[q])
                    inv = sum(1 for a in range(k) for b in range(a + 1, k)
                              if order[a] > order[b])
                    row[pos[tuple(sorted(idx))]] -= coef * (-1) ** inv
            rows.append(row)
    A = matrix(QQ, rows)
    return [{tuples[m]: v[m] for m in range(len(tuples)) if v[m] != 0}
            for v in A.right_kernel().basis()]


def elementary(n, i, j):
    M = matrix(QQ, n, n, 0)
    M[i, j] = 1
    return M


def lie_algebras():
    algs = {}
    algs['so(3)'] = [elementary(3, i, j) - elementary(3, j, i)
                     for i, j in combinations(range(3), 2)]
    algs['so(4)'] = [elementary(4, i, j) - elementary(4, j, i)
                     for i, j in combinations(range(4), 2)]
    algs['sl(2)'] = [elementary(2, 0, 0) - elementary(2, 1, 1),
                     elementary(2, 0, 1), elementary(2, 1, 0)]
    algs['gl(2)'] = [elementary(2, i, j) for i in range(2) for j in range(2)]
    sl3 = [elementary(3, i, j) for i in range(3) for j in range(3) if i != j]
    sl3 += [elementary(3, 0, 0) - elementary(3, 1, 1),
            elementary(3, 1, 1) - elementary(3, 2, 2)]
    algs['sl(3)'] = sl3
    algs['aff(1)'] = [elementary(2, 0, 0), elementary(2, 0, 1)]
    return algs


def problem_31_16():
    expected_dims = {'so(4)': [1, 0, 0, 2, 0, 0, 1],
                     'sl(3)': [1, 0, 0, 1, 0, 1, 0, 0, 1],
                     'so(3)': [1, 0, 0, 1], 'sl(2)': [1, 0, 0, 1]}
    for name, basis in lie_algebras().items():
        n = len(basis)
        c = structure_constants(basis)
        dims = []
        closed = True
        for k in range(n + 1):
            forms = invariant_forms(k, c, n)
            dims.append(len(forms))
            for w in forms:
                if k < n and ce_differential(w, k, c, n):
                    closed = False
        check(closed, '31.16: every bi-invariant form on %s is closed (%s)'
              % (name, dims))
        if name in expected_dims:
            check(dims == expected_dims[name],
                  '31.16: dimensions of invariant forms on %s' % name)
    c = structure_constants(lie_algebras()['sl(2)'])
    w = {(1,): 1}                         # the dual of E: not invariant
    check(ce_differential(w, 1, c, 3) != {}
          and w not in invariant_forms(1, c, 3),
          '31.16: a left-invariant 1-form on sl(2) need not be closed')


def main():
    problem_31_1()
    problem_31_8_11()
    problem_31_16()
    print('ok section-31: %d checks' % COUNT[0])


if __name__ == '__main__':
    main()
