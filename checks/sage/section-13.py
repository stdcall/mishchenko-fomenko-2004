r"""Exact checks of Section 13 "Differential forms and de Rham cohomology"
(Sage).

Run: sage -python checks/sage/section-13.py (plain asserts; do not use -O).
The last line of the output is "ok section-13: N checks".

Book: A. S. Mishchenko, Yu. P. Solov'ev, A. T. Fomenko, Sbornik zadach po
differentsial'noi geometrii i topologii, 2nd ed., Fizmatlit, Moscow, 2004,
Section 13 (problems pp. 84-93, answers pp. 302-303).  Pages are the
printed pages.  The expected values are the book's: formulas written below
as literals read off the printed page; our Typst source is not parsed.
Where the book is wrong, the printed reading is kept as a refuted check
(function `refuted`: the printed reading must fail) next to the corrected
one.  Symbolic checks use the symbolic ring with arbitrary functions, or
polynomial rings over QQ with symbolic coefficients (jets at a point, or
forms with generic polynomial coefficients); no floating point is used.
Items a), b), c), ... of a problem are the book's lettered items in order.

Conventions.  The book's exterior product (p. 84): v_1 ^ ... ^ v_p =
sum over S_p of (-1)^sigma v_sigma(1) (x) ... (x) v_sigma(p), so that
(dx^i_1 ^ ... ^ dx^i_p)(v_1, ..., v_p) = det(dx^i_k(v_l)); forms are stored
as {increasing index tuple: coefficient}; i_X omega(...) = omega(X, ...);
omega = omega_ij dx^i ^ dx^j is summed over all i, j (the book's summation
convention, as in gamma = Gamma^i_ki dx^k of 13.27).

What is checked:

  * the convention: e^1 ^ ... ^ e^n (v_1, ..., v_n) = det, n = 2, 3, 4,
    from the definition of p. 84 (the alternating sum of tensor products);
    13.8 (p. 85) for arbitrary covectors and vectors, n = 2, 3, 4;
  * 13.11 (p. 302): a)-h) as printed (e), g), h) with arbitrary f, g;
    h) in R^3);
  * 13.12 (p. 86): (dw)(X, Y) = X(w(Y)) - Y(w(X)) - w([X, Y]) for an
    arbitrary 1-form and arbitrary vector fields in R^3; with the factor
    1/p! in the exterior product the left side becomes half of it (our
    value: the formula gets the factor 1/2);
  * 13.13 (pp. 86-87): a) and b) for p = 1, 2, 3 in R^4, 13.14 (p. 87) for
    p = 1, 2, 3 in R^4: forms and vector fields with arbitrary values and
    first derivatives at a point (the identities involve only these);
  * 13.15 (p. 87): i_X(w_1 ^ w_2) = i_X w_1 ^ w_2 + (-1)^r w_1 ^ i_X w_2
    for all degrees in R^4, generic coefficients;
  * 13.17 (p. 87): **T = (-1)^(k(n-k)) T with the book's definition of *,
    every basis form, n = 1, ..., 6;
  * 13.18 (p. 87): grad, div, rot in R^3 for arbitrary F and X;
  * 13.19 (p. 87): V(X_1) ^ V(X_2)(Y_1, Y_2) = det <X_i, Y_j>;
  * 13.21 (p. 88): the integrands, div(phi grad psi) = phi Delta psi +
    <grad phi, grad psi> and div(phi grad psi - psi grad phi) =
    phi Delta psi - psi Delta phi, arbitrary phi, psi (the rest is the
    Gauss-Ostrogradsky formula);
  * 13.22 (p. 302): the gradients in the orthonormal basis e_r, e_theta,
    e_phi, recomputed in Cartesian coordinates: a), c) as printed; b) the
    corrected (6r sin theta + e^r cos phi - 1, 3r cos theta,
    -e^r sin phi/(r sin theta)); the printed "(6r sin theta +
    e^r sin phi r sin theta)" is refuted (it is not the first component,
    nor any other);
  * 13.27 (p. 88): b) in polar coordinates, for an arbitrary (not
    necessarily symmetric) connection on the plane, gamma' = gamma +
    d ln J, J = det(d(x, y)/d(r, phi)); c) is 10.43 a) (section-10.py);
  * 13.32 (p. 89): an instance: p linear, q homogeneous of degree k = 2, 3,
    w = sum (-1)^(i+1) z^i dz^1 ^ ..^ dz^i^.. ^ dz^n (l = n), n = 2, 3: the
    hypotheses hold and d(p^(-k-l) q w) = 0; the general computation
    (-k - l) p^(-k-l-1) q dp ^ w + p^(-k-l) dq ^ w + p^(-k-l) q dw = 0;
  * 13.33 (p. 89): at a point, with arbitrary omega_ij and first
    derivatives in R^4, the Jacobi sum {{x^i, x^j}, x^k} + cyclic equals
    -a^il a^jm a^kn (d_l omega_mn + d_m omega_nl + d_n omega_lm), and the
    cyclic sums are the components of d omega (times 2); the Jacobi sum is
    a trivector, so it vanishes for all functions iff it does for the
    coordinates: a) <=> b);
  * 13.34 (p. 89): d w^k = -(1/2) c^k_ij w^i ^ w^j at a point, frames with
    arbitrary first derivatives in R^3;
  * 13.36 (p. 90): generic antisymmetric (omega_ij), n = 1, 2, 3, and
    omega = omega_ij dx^i ^ dx^j summed over i < j, so that (omega_ij) is
    the matrix of the bilinear form omega(X, Y) = omega_ij X^i Y^j (the
    reading of 13.33): omega^n = n! Pf(omega_ij) dx^1 ^ ... ^ dx^2n and
    Pf^2 = det, i.e. the corrected coefficient +-n! sqrt(det); the printed
    +-(1/n!) refuted at n = 2 (it holds at n = 1); if omega is summed over
    all i, j, the coefficient is 2^n n! (also checked; the printed one then
    fails already at n = 1);
  * 13.39 (p. 90): "omega not equal to zero" must mean nowhere zero: on
    R^2, omega = x dx + y dy and Omega = dx ^ dy satisfy Omega ^ omega = 0,
    but (theta ^ omega)(0) = 0 for every 1-form theta (refuted reading);
  * 13.41 (p. 90): the restriction of (x dy - y dx)/z^2 to the cone over an
    arbitrary curve is ((g1 g2' - g2 g1')/g3^2) du, hence closed;
  * 13.42 (p. 90; no printed answer): our value of the integral, -8/9;
  * 13.43 (p. 90; no printed answer): Omega = sin theta d theta ^ d phi in
    spherical coordinates (no dr: the integral over a surface projecting
    radially one-to-one onto the unit sphere is the area of the
    projection), and (rho^2 d phi ^ dz + rho z d rho ^ d phi)/
    (rho^2 + z^2)^(3/2) in cylindrical ones (our values);
  * 13.44 (p. 90): d omega = 0, the integral over the unit circle 2 pi;
  * 13.45 (p. 91): d omega = 0; on z > 0, theta = (x dy - y dx)/(r(r + z))
    has d theta = omega; the integral 4 pi over S^2 excludes a primitive
    on R^3 \ {0} (Stokes);
  * 13.50 (p. 91): a) the corrected (dS - Sd) omega =
    (-1)^(p-1) (1 - p^* i^*) omega for all degrees p on R^n x R,
    n = 1, 2, 3, forms with generic polynomial coefficients of degree
    <= 2; the printed (-1)^(p-1) omega refuted (omega = 1, and a generic
    1-form); b) for closed omega, (1 - p^* i^*) omega = (-1)^(p-1) d S omega;
  * 13.61, 13.62 (p. 92; no printed answers): our values of the Betti
    numbers (rational simplicial homology) of S^n (n <= 4), T^2, the plane
    without k points and R^n without k points (wedges of spheres,
    k <= 3, n <= 4), the Klein bottle, RP^2;
  * 13.65 b) (p. 93): the standard pair H = (-x2, x1, -x4, x3),
    K = (-x2, x1, x4, -x3) is tangent to S^3 and commutes, but is dependent
    exactly on the circles x1 = x2 = 0 and x3 = x4 = 0 (the sum of the
    squared 2 x 2 minors is 4 (x1^2 + x2^2)(x3^2 + x4^2)).

Not checked: 13.1-13.7, 13.9, 13.10, 13.16, 13.20, 13.24-13.26, 13.28-13.31,
13.35, 13.37, 13.38, 13.40, 13.46-13.49, 13.51-13.60, 13.63, 13.64, 13.65 a),
13.66-13.69 (proofs, or no printed answers).  That 13.65 b) has no example
at all (Lima's theorem) is not checked here.  The counterexamples to 13.69
without compactness ([0, oo) with r = 0, S^1 x [0, oo) with the projection)
need no computation.

What these checks do NOT establish.  Jet checks prove pointwise identities
for all jets of the stated order; generic-coefficient checks cover the
stated dimensions and degrees only (13.50: polynomial coefficients of
degree <= 2, n <= 3; 13.36: n <= 3); 13.32 is checked on one family of
instances besides the general computation.  Nothing here compares our
text with the printed book.
"""
import itertools

from sage.all import (
    QQ, SR, Permutation, PolynomialRing, assume,
    cos, exp, factorial, function, integrate, ln, matrix, pi,
    simplicial_complexes, sin, sqrt, var, vector,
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
    e = SR(e)
    s = e.simplify_full()
    if bool(s == 0):
        return True
    if bool(s.trig_reduce().simplify_full() == 0):
        return True
    return bool(e.exponentialize().simplify_full() == 0)


# ---------------------------------------------------------------- forms

def sort_sign(K):
    """(sign, sorted tuple) of a tuple of distinct indices."""
    K = list(K)
    sign = 1
    for i in range(len(K)):
        for j in range(len(K) - 1 - i):
            if K[j] > K[j + 1]:
                K[j], K[j + 1] = K[j + 1], K[j]
                sign = -sign
    return sign, tuple(K)


def add(a, b, cb=1):
    out = dict(a)
    for K, f in b.items():
        out[K] = out.get(K, 0) + cb * f
    return out


def scale(c, a):
    return {K: c * f for K, f in a.items()}


def wedge(a, b):
    out = {}
    for I, f in a.items():
        for J, g in b.items():
            K = I + J
            if len(set(K)) < len(K):
                continue
            s, Ks = sort_sign(K)
            out[Ks] = out.get(Ks, 0) + s * f * g
    return out


def ext_d(a, D, n):
    out = {}
    for I, f in a.items():
        for j in range(n):
            if j in I:
                continue
            s, Ks = sort_sign((j,) + I)
            out[Ks] = out.get(Ks, 0) + s * D(f, j)
    return out


def evaluate(a, vecs):
    """The book's convention: (dx^I)(v_1, ..., v_p) = det(v_l^(i_k))."""
    total = 0
    for I, f in a.items():
        if len(I) == 0:
            total += f
            continue
        total += f * matrix([[v[i] for v in vecs] for i in I]).det()
    return total


def interior(X, a):
    out = {}
    for I, f in a.items():
        for k, i in enumerate(I):
            J = I[:k] + I[k + 1:]
            out[J] = out.get(J, 0) + (-1)**k * X[i] * f
    return out


def is_zero_form(a, test=zero):
    return all(test(f) for f in a.values())


def dx(i):
    return {(i,): 1}


def sr_D(X):
    return lambda f, j: SR(f).diff(X[j])


def pullback(a, Xold, phi, Y):
    """phi: the old coordinates as functions of the new ones Y."""
    n = len(Y)
    dphi = [{(j,): SR(p).diff(Y[j]) for j in range(n)} for p in phi]
    out = {}
    for I, f in a.items():
        term = {(): SR(f).subs(dict(zip(Xold, phi)))}
        for i in I:
            term = wedge(term, dphi[i])
        out = add(out, term)
    return out


def subs_coeffs(a, sub):
    return {K: SR(f).subs(sub) for K, f in a.items()}


# ------------------------------------------------------------- checks

def conventions():
    for n in (2, 3, 4):
        vs = [vector(var(' '.join('v%d_%d' % (k, i) for i in range(n))))
              for k in range(n)]
        ph = [vector(var(' '.join('p%d_%d' % (k, i) for i in range(n))))
              for k in range(n)]
        # e^1 ^ ... ^ e^n by the definition: alternating sum of tensors
        alt = sum(Permutation([s + 1 for s in sig]).sign()
                  * prod_(vs[k][sig[k]] for k in range(n))
                  for sig in itertools.permutations(range(n)))
        check(zero(alt - matrix([list(v) for v in vs]).det()),
              'p. 84: e^1 ^ ... ^ e^n (v_1, ..., v_n) = det, n = %d' % n)
        alt = sum(Permutation([s + 1 for s in sig]).sign()
                  * prod_(ph[sig[k]] * vs[k] for k in range(n))
                  for sig in itertools.permutations(range(n)))
        check(zero(alt - matrix(n, n, lambda i, j: ph[i] * vs[j]).det()),
              '13.8: (phi_1 ^ ... ^ phi_n)(v) = det(phi_i(v_j)), n = %d' % n)
        # our implementation agrees
        form = {(): 1}
        for i in range(n):
            form = wedge(form, {(j,): ph[i][j] for j in range(n)})
        check(zero(evaluate(form, vs)
                   - matrix(n, n, lambda i, j: ph[i] * vs[j]).det()),
              'forms code: wedge and evaluation, n = %d' % n)


def prod_(it):
    p = 1
    for e in it:
        p *= e
    return p


def exterior_derivatives():
    """13.11."""
    x, y, z = var('x y z')
    X = [x, y, z]
    D = sr_D(X)
    f, g = function('f'), function('g')
    cases = [
        ('a)', add({(0, 1): z**2}, {(0, 2): z**2 + 2 * y}),
         {(0, 1, 2): 2 * (z - 1)}),
        ('b)', {(0,): 13 * x, (1,): y**2, (2,): x * y * z},
         {(0, 2): y * z, (1, 2): x * z}),
        ('c)', scale(x + 2 * y**3, add(wedge(dx(2), dx(0)),
                                       scale(QQ(1) / 2, wedge(dx(1),
                                                              dx(0))))),
         {(0, 1, 2): 6 * y**2}),
        ('d)', {(0,): x / (x**2 + y**2), (1,): y / (x**2 + y**2)}, {}),
        ('e)', {(0,): y / (x**2 + y**2), (1,): -x / (x**2 + y**2)}, {}),
        ('f)', {(0,): f(x**2 + y**2) * x, (1,): f(x**2 + y**2) * y}, {}),
    ]
    for lab, w, expected in cases:
        check(is_zero_form(add(ext_d(w, D, 3), expected, -1)),
              '13.11 %s' % lab)
    # g) d(f dg) = df ^ dg, f, g arbitrary functions of x, y, z
    F, G = f(x, y, z), g(x, y, z)
    dF = {(j,): F.diff(X[j]) for j in range(3)}
    dG = {(j,): G.diff(X[j]) for j in range(3)}
    check(is_zero_form(add(ext_d(scale(F, dG), D, 3), wedge(dF, dG), -1)),
          '13.11 g): d(f dg) = df ^ dg')
    # h) d(f(g) dg) = 0
    check(is_zero_form(ext_d(scale(f(G), dG), D, 3)), '13.11 h): 0')


def cartan_one_form():
    """13.12 for arbitrary w, X, Y in R^3."""
    X = list(var('x0 x1 x2'))
    D = sr_D(X)
    w = {(j,): function('w%d' % j)(*X) for j in range(3)}
    Xv = [function('X%d' % j)(*X) for j in range(3)]
    Yv = [function('Y%d' % j)(*X) for j in range(3)]

    def apply(V, f):
        return sum(V[j] * SR(f).diff(X[j]) for j in range(3))

    br = [apply(Xv, Yv[k]) - apply(Yv, Xv[k]) for k in range(3)]
    lhs = evaluate(ext_d(w, D, 3), [Xv, Yv])
    rhs = (apply(Xv, evaluate(w, [Yv])) - apply(Yv, evaluate(w, [Xv]))
           - evaluate(w, [br]))
    check(zero(lhs - rhs), '13.12: Cartan formula (book convention)')
    # with v_1 ^ v_2 = (1/2!)(v_1 (x) v_2 - v_2 (x) v_1) the coordinate 2-form
    # dw = sum (d_i w_j - d_j w_i) dx^i ^ dx^j (i < j) takes on (X, Y) the
    # value of this tensor
    dw = ext_d(w, D, 3)
    lhs_alt = sum(f * (Xv[I[0]] * Yv[I[1]] - Xv[I[1]] * Yv[I[0]]) / 2
                  for I, f in dw.items())
    check(zero(lhs_alt - rhs / 2), '13.12: with 1/p! the formula becomes '
          '(dw)(X, Y) = (1/2)(X w(Y) - Y w(X) - w([X, Y])) (our value)')


def jet_ring(n, specs):
    """A ring Rc[x_0..x_(n-1)] and generic linear polynomials: specs is a
    list of (name, count); returns the ring, coordinates and the list of
    lists of polynomials c + sum c_k x_k."""
    names = []
    for name, cnt in specs:
        for a in range(cnt):
            names += ['%s%d_%d' % (name, a, k) for k in range(n + 1)]
    Rc = PolynomialRing(QQ, names)
    Rg = PolynomialRing(Rc, ['x%d' % i for i in range(n)])
    X = Rg.gens()
    C = dict(zip(names, Rc.gens()))
    out = []
    for name, cnt in specs:
        out.append([Rg(C['%s%d_%d' % (name, a, n)])
                    + sum(C['%s%d_%d' % (name, a, k)] * X[k]
                          for k in range(n)) for a in range(cnt)])
    return Rg, X, out


def cartan_formulas():
    """13.13 a), b) and 13.14 at a point (jets), R^4."""
    n = 4
    for p in (1, 2, 3):
        idx = list(itertools.combinations(range(n), p))
        Rg, X, (coef, fields) = jet_ring(n, [('w', len(idx)),
                                             ('F', n * (p + 1))])
        D = lambda f, j: Rg(f).derivative(X[j])
        w = dict(zip(idx, coef))
        V = [fields[a * n:(a + 1) * n] for a in range(p + 1)]

        def apply(Vf, f):
            return sum(Vf[j] * D(f, j) for j in range(n))

        def br(A, B):
            return [apply(A, B[k]) - apply(B, A[k]) for k in range(n)]

        at0 = lambda e: Rg(e).constant_coefficient()
        # 13.13 b) (a) is p = 2)
        lhs = evaluate(ext_d(w, D, n), V)
        rhs = 0
        for i in range(p + 1):
            rest = V[:i] + V[i + 1:]
            rhs += (-1)**i * apply(V[i], evaluate(w, rest))
        for i in range(p + 1):
            for j in range(i + 1, p + 1):
                rest = [V[k] for k in range(p + 1) if k not in (i, j)]
                rhs += (-1)**(i + j) * evaluate(w, [br(V[i], V[j])] + rest)
        check(at0(lhs - rhs) == 0,
              '13.13 %s: Cartan formula, p = %d' % ('a)' if p == 2 else 'b)',
                                                     p))
        # 13.14: (i_X0 dw + d i_X0 w)(X_1, ..., X_p) =
        #     X0 w(...) - sum w(..., [X0, X_i], ...)
        X0, Vs = V[0], V[1:]
        lhs = (evaluate(interior(X0, ext_d(w, D, n)), Vs)
               + evaluate(ext_d(interior(X0, w), D, n), Vs))
        rhs = apply(X0, evaluate(w, Vs))
        for i in range(p):
            args = list(Vs)
            args[i] = br(X0, Vs[i])
            rhs -= evaluate(w, args)
        check(at0(lhs - rhs) == 0, '13.14: p = %d' % p)


def interior_derivation():
    """13.15 in R^4, generic constant coefficients."""
    n = 4
    Xv = list(var(' '.join('X%d' % i for i in range(n))))
    ok = True
    for r in range(1, n + 1):
        for s in range(0, n + 1 - r):
            a = {I: var('a_' + ''.join(map(str, I)))
                 for I in itertools.combinations(range(n), r)}
            b = {J: var('b_' + ''.join(map(str, J)))
                 for J in itertools.combinations(range(n), s)}
            lhs = interior(Xv, wedge(a, b))
            rhs = add(wedge(interior(Xv, a), b),
                      scale((-1)**r, wedge(a, interior(Xv, b))))
            if not is_zero_form(add(lhs, rhs, -1),
                                test=lambda e: SR(e).expand() == 0):
                ok = False
    check(ok, '13.15: i_X(w1 ^ w2), all degrees, R^4')


def star(a, n):
    """The book's *: *(f w_I) = (-1)^sigma f w_J, J the complement."""
    out = {}
    for I, f in a.items():
        J = tuple(j for j in range(n) if j not in I)
        s, _ = sort_sign(I + J)
        out[J] = out.get(J, 0) + s * f
    return out


def hodge():
    """13.17, 13.18, 13.19."""
    ok = True
    for n in range(1, 7):
        for k in range(n + 1):
            for I in itertools.combinations(range(n), k):
                if star(star({I: 1}, n), n) != {I: (-1)**(k * (n - k))}:
                    ok = False
    check(ok, '13.17: ** = (-1)^(k(n-k)), n <= 6')
    X = list(var('x y z'))
    D = sr_D(X)
    F = function('F')(*X)
    Xv = [function('X%d' % i)(*X) for i in range(3)]
    dF = ext_d({(): F}, D, 3)
    check(all(zero(dF[(i,)] - F.diff(X[i])) for i in range(3)),
          '13.18 a): grad F = V^-1 dF')
    VX = {(i,): Xv[i] for i in range(3)}
    div = star(ext_d(star(VX, 3), D, 3), 3)
    check(zero(div[()] - sum(Xv[i].diff(X[i]) for i in range(3))),
          '13.18 b): div X = * d * V(X)')
    rot = star(ext_d(VX, D, 3), 3)
    curl = [Xv[2].diff(X[1]) - Xv[1].diff(X[2]),
            Xv[0].diff(X[2]) - Xv[2].diff(X[0]),
            Xv[1].diff(X[0]) - Xv[0].diff(X[1])]
    check(all(zero(rot[(i,)] - curl[i]) for i in range(3)),
          '13.18 c): rot X = V^-1 * d V(X)')
    X1, X2, Y1, Y2 = [vector(var(' '.join('%s_%d' % (c, i) for i in range(3))))
                      for c in ('X1', 'X2', 'Y1', 'Y2')]
    form = wedge({(i,): X1[i] for i in range(3)},
                 {(i,): X2[i] for i in range(3)})
    check(zero(evaluate(form, [Y1, Y2])
               - matrix([[X1 * Y1, X1 * Y2], [X2 * Y1, X2 * Y2]]).det()),
          '13.19: V(X1) ^ V(X2)(Y1, Y2) = det <X_i, Y_j>')


def green_and_gradients():
    """13.21, 13.22."""
    X = list(var('x y z'))
    ph, ps = function('ph')(*X), function('ps')(*X)
    grad = lambda f: vector([f.diff(c) for c in X])
    div = lambda v: sum(v[i].diff(X[i]) for i in range(3))
    lap = lambda f: div(grad(f))
    check(zero(div(ph * grad(ps)) - ph * lap(ps) - grad(ph) * grad(ps)),
          '13.21 a): div(phi grad psi)')
    check(zero(div(ph * grad(ps) - ps * grad(ph))
               - (ph * lap(ps) - ps * lap(ph))), '13.21 b)')
    r, th, phi = var('r theta phi')
    assume(r > 0, th > 0, th < pi)
    cart = vector([r * sin(th) * cos(phi), r * sin(th) * sin(phi),
                   r * cos(th)])
    e_r = cart / r
    e_th = vector([cos(th) * cos(phi), cos(th) * sin(phi), -sin(th)])
    e_ph = vector([-sin(phi), cos(phi), 0])
    J = matrix([[c.diff(v) for v in (r, th, phi)] for c in cart])

    def grad_sph(u):
        """Cartesian gradient: J^-T (u_r, u_theta, u_phi), then the
        components along e_r, e_theta, e_phi."""
        gu = vector([u.diff(v) for v in (r, th, phi)])
        gc = J.transpose().inverse() * gu
        return [(gc * e).simplify_full() for e in (e_r, e_th, e_ph)]

    cases = [
        ('a)', r**2 * cos(th), [2 * r * cos(th), -r * sin(th), 0]),
        ('c)', cos(th) / r**2, [-2 * cos(th) / r**3, -sin(th) / r**3, 0]),
        ('b) corrected', 3 * r**2 * sin(th) + exp(r) * cos(phi) - r,
         [6 * r * sin(th) + exp(r) * cos(phi) - 1, 3 * r * cos(th),
          -exp(r) * sin(phi) / (r * sin(th))]),
    ]
    for lab, u, expected in cases:
        gs = grad_sph(u)
        check(all(zero(gs[i] - expected[i]) for i in range(3)),
              '13.22 %s' % lab)
    u = 3 * r**2 * sin(th) + exp(r) * cos(phi) - r
    gs = grad_sph(u)
    printed = 6 * r * sin(th) + exp(r) * sin(phi) * r * sin(th)
    refuted(any(zero(gs[i] - printed) for i in range(3)),
            '13.22 b): printed (6r sin theta + e^r sin phi r sin theta)')


def trace_connection_form():
    """13.27 b) in polar coordinates, arbitrary connection on the plane."""
    x, y, r, phi = var('x y r phi')
    assume(r > 0)
    old = [x, y]
    new = [r, phi]
    xy = [r * cos(phi), r * sin(phi)]          # old as functions of new
    A = matrix(SR, 2, 2, lambda k, a: xy[k].diff(new[a]))   # dx^k/dy^a
    Ainv = A.inverse()                                     # dy^c/dx^k
    Gam = [[[function('G%d%d%d' % (k, i, j))(x, y) for j in range(2)]
            for i in range(2)] for k in range(2)]
    sub = {x: xy[0], y: xy[1]}
    # nabla_(d_i) d_j = Gamma^k_ij d_k; new symbols
    Gs = [[[SR(Gam[k][i][j]).subs(sub) for j in range(2)] for i in range(2)]
          for k in range(2)]
    Gn = [[[sum(Ainv[c, k] * (sum(A[i, a] * A[j, b] * Gs[k][i][j]
                                  for i in range(2) for j in range(2))
                              + xy[k].diff(new[a]).diff(new[b]))
                for k in range(2)) for b in range(2)] for a in range(2)]
          for c in range(2)]
    # gamma = Gamma^i_ki dx^k; in the new chart gamma'_a = Gn^b_ab
    gam_new = [sum(Gn[b][a][b] for b in range(2)) for a in range(2)]
    gam_old = [sum(SR(Gam[i][k][i]).subs(sub) for i in range(2))
               for k in range(2)]
    pulled = [sum(gam_old[k] * A[k, a] for k in range(2)) for a in range(2)]
    Jdet = A.det()
    check(all(zero(gam_new[a] - pulled[a] - ln(Jdet).diff(new[a]))
              for a in range(2)),
          '13.27 b): gamma\' = gamma + d ln J, J = det d(x, y)/d(r, phi)')


def polynomial_form():
    """13.32: instances and the general computation."""
    for n in (2, 3):
        Z = list(var(' '.join('z%d' % i for i in range(n))))
        D = sr_D(Z)
        w = {}
        for i in range(n):
            I = tuple(j for j in range(n) if j != i)
            w[I] = (-1)**i * Z[i]
        dz = {tuple(range(n)): 1}
        l = n
        a = list(var(' '.join('a%d' % i for i in range(n))))
        p = sum(a[i] * Z[i] for i in range(n))
        for k in (2, 3):
            mons = [m for m in itertools.product(range(k + 1), repeat=n)
                    if sum(m) == k]
            cs = var(' '.join('c%d' % i for i in range(len(mons))))
            if len(mons) == 1:
                cs = [cs]
            q = sum(c * prod_(Z[i]**m[i] for i in range(n))
                    for c, m in zip(cs, mons))
            dp = ext_d({(): p}, D, n)
            dq = ext_d({(): q}, D, n)
            hyp = (is_zero_form(add(wedge(dp, w), scale(p, dz), -1))
                   and is_zero_form(add(ext_d(w, D, n), scale(l, dz), -1))
                   and is_zero_form(add(wedge(dq, w), scale(k * q, dz), -1)))
            check(hyp, '13.32: hypotheses of the instance, n = %d, k = %d'
                  % (n, k))
            target = scale(p**(-k - l) * q, w)
            check(is_zero_form(ext_d(target, D, n)),
                  '13.32: d(p^(-k-l) q w) = 0, n = %d, k = %d' % (n, k))
    # general: with dp ^ w = p dz, dw = l dz, dq ^ w = k q dz
    P, Q, k, l = var('P Q k l')
    total = (-k - l) * P**(-k - l - 1) * Q * P + P**(-k - l) * k * Q \
        + P**(-k - l) * Q * l
    check(zero(total), '13.32: the general computation')


def poisson_jacobi():
    """13.33 at a point in R^4 (jets)."""
    n = 4
    pairs = [(i, j) for i in range(n) for j in range(i + 1, n)]
    Rg, X, (coef,) = jet_ring(n, [('w', len(pairs))])
    K = Rg.base_ring().fraction_field()
    Om = matrix(Rg, n, n)
    for (i, j), c in zip(pairs, coef):
        Om[i, j] = c
        Om[j, i] = -c
    O0 = matrix(K, n, n, lambda i, j: Rg(Om[i, j]).constant_coefficient())
    dO = [matrix(K, n, n, lambda i, j: Rg(Om[i, j]).derivative(X[l])
                 .constant_coefficient()) for l in range(n)]
    # a = (omega)^-1 with a^kl omega_li = delta: a = O^-1 as matrices
    a0 = O0.inverse()
    da = [-a0 * dO[l] * a0 for l in range(n)]
    check(all((a0 * O0)[i, j] == (1 if i == j else 0) for i in range(n)
              for j in range(n)), '13.33: a^kl omega_li = delta^k_i')

    def jac(i, j, k):
        # {{x^i, x^j}, x^k} = {a^ij, x^k} = a^lk d_l a^ij
        return sum(a0[l, k] * da[l][i, j] for l in range(n))

    def cyc(l, m, q):
        return dO[l][m, q] + dO[m][q, l] + dO[q][l, m]

    ok = True
    for i, j, k in itertools.combinations(range(n), 3):
        J = jac(i, j, k) + jac(j, k, i) + jac(k, i, j)
        rhs = sum(a0[i, l] * a0[j, m] * a0[k, q] * cyc(l, m, q)
                  for l in range(n) for m in range(n) for q in range(n))
        if J != -rhs:
            ok = False
    check(ok, '13.33: Jacobi sum = -a a a (cyclic sum of d omega)')
    # the cyclic sums are the components of d omega (times 2)
    omega = {}
    for i in range(n):
        for j in range(n):
            if i != j:
                s, K2 = sort_sign((i, j))
                omega[K2] = omega.get(K2, 0) + s * Om[i, j]
    D = lambda f, j: Rg(f).derivative(X[j])
    dw = ext_d(omega, D, n)
    check(all(K(Rg(dw.get((l, m, q), 0)).constant_coefficient())
              == 2 * cyc(l, m, q)
              for l, m, q in itertools.combinations(range(n), 3)),
          '13.33: (d omega)_lmq = 2 (cyclic sum)')


def structure_equations():
    """13.34 at a point in R^3: X_i = e_i + linear terms."""
    n = 3
    Rg, X, (fields,) = jet_ring(n, [('B', n * n)])
    # X_i^k = delta + (fields without constant term)
    M = matrix(Rg, n, n, lambda i, k: (1 if i == k else 0)
               + fields[i * n + k] - Rg(fields[i * n + k])
               .constant_coefficient())
    Mi = matrix(Rg, n, n, lambda i, k: (1 if i == k else 0)) \
        - (M - matrix(Rg, n, n, 1))    # inverse up to degree 1
    D = lambda f, j: Rg(f).derivative(X[j])
    Xs = [list(M[i]) for i in range(n)]
    # w^k = sum_j Mi[j, k] dx^j satisfies w^k(X_i) = delta + O(x^2)
    W = [{(j,): Mi[j, k] for j in range(n)} for k in range(n)]
    at0 = lambda e: Rg(e).constant_coefficient()

    def apply(V, f):
        return sum(V[j] * D(f, j) for j in range(n))

    ok = True
    for k in range(n):
        dw = ext_d(W[k], D, n)
        for i in range(n):
            for j in range(n):
                brk = [apply(Xs[i], Xs[j][m]) - apply(Xs[j], Xs[i][m])
                       for m in range(n)]
                c = [at0(b) for b in brk]       # X(0) = identity
                lhs = at0(evaluate(dw, [Xs[i], Xs[j]]))
                rhs = -c[k]                     # -c^k_ij at the point
                # -(1/2) c^k_ab (w^a ^ w^b)(X_i, X_j), summed over a, b
                cab = {}
                for a in range(n):
                    for b in range(n):
                        bb = [apply(Xs[a], Xs[b][m]) - apply(Xs[b], Xs[a][m])
                              for m in range(n)]
                        cab[(a, b)] = at0(bb[k])
                full = -sum(cab[(a, b)] * at0(evaluate(wedge(W[a], W[b]),
                                                       [Xs[i], Xs[j]]))
                            for a in range(n) for b in range(n)) / 2
                if lhs != rhs or lhs != full:
                    ok = False
    check(ok, '13.34: d w^k = -(1/2) c^k_ij w^i ^ w^j (at a point)')


def symplectic_volume():
    """13.36."""
    for n in (1, 2, 3):
        m = 2 * n
        W = matrix(SR, m, m)
        for i in range(m):
            for j in range(i + 1, m):
                W[i, j] = var('w%d_%d' % (i, j))
                W[j, i] = -W[i, j]
        omega = {}
        for i in range(m):
            for j in range(m):
                if i != j:
                    s, K = sort_sign((i, j))
                    omega[K] = omega.get(K, 0) + s * W[i, j]
        power = {(): 1}
        for _ in range(n):
            power = wedge(power, omega)
        top_full = SR(power[tuple(range(m))]).expand()
        pf = pfaffian(W)
        check(zero(pf**2 - W.det()), '13.36: Pf^2 = det, n = %d' % n)
        # the reading of the book: omega = sum over i < j, (omega_ij) the
        # matrix of the bilinear form, omega(X, Y) = omega_ij X^i Y^j
        half = {K: f / 2 for K, f in omega.items()}
        Xv = vector(var(' '.join('X%d' % i for i in range(m))))
        Yv = vector(var(' '.join('Y%d' % i for i in range(m))))
        check(zero(evaluate(half, [Xv, Yv]) - Xv * W * Yv),
              '13.36: sum over i < j: omega(X, Y) = omega_ij X^i Y^j, '
              'n = %d' % n)
        power = {(): 1}
        for _ in range(n):
            power = wedge(power, half)
        top = SR(power[tuple(range(m))]).expand()
        check(zero(top - factorial(n) * pf),
              '13.36: corrected omega^n = n! Pf dx^1 ^ ... ^ dx^2n, n = %d'
              % n)
        if n == 2:
            refuted(zero(top - pf / factorial(n))
                    or zero(top + pf / factorial(n)),
                    '13.36: printed +-(1/n!) sqrt det, n = 2')
        # the other reading (sum over all i, j): coefficient 2^n n!
        check(zero(top_full - 2**n * factorial(n) * pf),
              '13.36: sum over all i, j: omega^n = 2^n n! Pf ..., n = %d'
              % n)
        if n == 1:
            refuted(zero(top_full - pf / factorial(n))
                    or zero(top_full + pf / factorial(n)),
                    '13.36: printed +-(1/n!), sum over all i, j, n = 1')


def pfaffian(W):
    m = W.nrows()
    if m == 0:
        return 1
    total = 0
    for j in range(1, m):
        rest = [k for k in range(m) if k not in (0, j)]
        minor = W.matrix_from_rows_and_columns(rest, rest)
        total += (-1)**(j + 1) * W[0, j] * pfaffian(minor)
    return total


def solid_angle_and_cones():
    """13.41-13.45."""
    x, y, z = var('x y z')
    X = [x, y, z]
    D = sr_D(X)
    # 13.41
    s, u = var('s u')
    g = [function('g%d' % i)(u) for i in range(3)]
    om = {(0,): -y / z**2, (1,): x / z**2}
    pb = pullback(om, X, [s * g[0], s * g[1], s * g[2]], [s, u])
    check(zero(pb.get((0,), 0))
          and zero(pb[(1,)] - (g[0] * g[1].diff(u) - g[1] * g[0].diff(u))
                   / g[2]**2),
          '13.41: the restriction to the cone is f(u) du (closed)')
    # 13.42 (our value)
    v = var('v')
    Om = {(1, 2): x**2, (0, 2): -y**2, (0, 1): z**2}
    pb = pullback(Om, X, [u + v, u - v, u * v], [u, v])
    val = integrate(integrate(pb[(0, 1)], u, -1, 1), v, -1, 1)
    check(val == -QQ(8) / 9, "13.42: the integral -8/9 (our value)")
    # 13.43, 13.45
    R3 = (x**2 + y**2 + z**2)**(QQ(3) / 2)
    Om = {(1, 2): x / R3, (0, 2): -y / R3, (0, 1): z / R3}
    check(is_zero_form(ext_d(Om, D, 3)), '13.45: d omega = 0')
    r, th, ph = var('r theta phi')
    assume(r > 0, th > 0, th < pi)
    sph = [r * sin(th) * cos(ph), r * sin(th) * sin(ph), r * cos(th)]
    pb = pullback(Om, X, sph, [r, th, ph])
    check(zero(pb.get((0, 1), 0)) and zero(pb.get((0, 2), 0))
          and zero(pb[(1, 2)] - sin(th)),
          '13.43: Omega = sin theta d theta ^ d phi (no dr)')
    check(integrate(integrate(sin(th), th, 0, pi), ph, 0, 2 * pi) == 4 * pi,
          '13.45: the integral over S^2 is 4 pi')
    rho, phc, zc = var('rho phc zc')
    assume(rho > 0)
    cyl = [rho * cos(phc), rho * sin(phc), zc]
    pb = pullback(Om, X, cyl, [rho, phc, zc])
    Rc = (rho**2 + zc**2)**(QQ(3) / 2)
    check(zero(pb.get((0, 1), 0) - zc * rho / Rc)
          and zero(pb.get((0, 2), 0))
          and zero(pb.get((1, 2), 0) - rho**2 / Rc),
          '13.43: cylindrical: (rho^2 dphi ^ dz + rho z drho ^ dphi)/'
          '(rho^2 + z^2)^(3/2) (our value)')
    rr = sqrt(x**2 + y**2 + z**2)
    theta = {(0,): -y / (rr * (rr + z)), (1,): x / (rr * (rr + z))}
    assume(z > 0)
    check(is_zero_form(add(ext_d(theta, D, 3), Om, -1)),
          '13.45: d theta = omega on z > 0')
    # 13.44
    om = {(0,): -y / (x**2 + y**2), (1,): x / (x**2 + y**2)}
    check(is_zero_form(ext_d(om, D, 2)), '13.44: d omega = 0')
    t = var('t')
    pb = pullback(om, [x, y], [cos(t), sin(t)], [t])
    check(integrate(pb[(0,)].simplify_full(), t, 0, 2 * pi) == 2 * pi,
          '13.44: the integral over the unit circle is 2 pi')


def poincare_lemma():
    """13.50 on R^n x R with generic polynomial coefficients."""
    for n in (1, 2, 3):
        N = n + 1                       # coordinates x_0..x_(n-1), t = x_n
        mons = [m for m in itertools.product(range(3), repeat=N)
                if sum(m) <= 2]
        names = []
        for p in range(N + 1):
            for I in itertools.combinations(range(N), p):
                names += ['c%s_%d' % (''.join(map(str, I)) or 'e', a)
                          for a in range(len(mons))]
        Rc = PolynomialRing(QQ, names)
        Rg = PolynomialRing(Rc, ['x%d' % i for i in range(N)])
        X = Rg.gens()
        t = X[n]
        C = dict(zip(names, [Rg(c) for c in Rc.gens()]))
        D = lambda f, j: Rg(f).derivative(X[j])

        def mono(m):
            return prod_(X[i]**m[i] for i in range(N))

        def S(w):
            out = {}
            for I, f in w.items():
                if n in I:
                    J = I[:-1]          # dx^J ^ dt with t last
                    # F = int_0^t f: shift the t-exponents
                    F = Rg({tuple(list(e[:n]) + [e[n] + 1]):
                            c / (e[n] + 1)
                            for e, c in Rg(f).dict().items()})
                    out[J] = out.get(J, 0) + F
            return out

        def pistar(w):
            out = {}
            for I, f in w.items():
                if n in I:
                    continue
                out[I] = Rg(f).subs({t: 0})
            return out

        ok = True
        for p in range(N + 1):
            w = {}
            for I in itertools.combinations(range(N), p):
                key = ''.join(map(str, I)) or 'e'
                w[I] = sum(C['c%s_%d' % (key, a)] * mono(m)
                           for a, m in enumerate(mons))
            lhs = add(ext_d(S(w), D, N), S(ext_d(w, D, N)), -1)
            rhs = scale((-1)**(p - 1), add(w, pistar(w), -1))
            if not is_zero_form(add(lhs, rhs, -1), test=lambda e: e == 0):
                ok = False
            if p == 1:
                printed = scale((-1)**(p - 1), w)
                refuted(is_zero_form(add(lhs, printed, -1),
                                     test=lambda e: e == 0),
                        '13.50 a): printed (-1)^(p-1) omega, generic '
                        '1-form, n = %d' % n)
        check(ok, '13.50 a): (dS - Sd) = (-1)^(p-1)(1 - p^* i^*), '
              'all p, n = %d' % n)
        # omega = 1 (p = 0): left side 0, printed right side -1
        one = {(): Rg(1)}
        lhs = add(ext_d(S(one), D, N), S(ext_d(one, D, N)), -1)
        refuted(is_zero_form(add(lhs, scale(-1, one), -1),
                             test=lambda e: e == 0),
                '13.50 a): printed reading at omega = 1, n = %d' % n)
        check(is_zero_form(add(lhs, scale(-1, add(one, pistar(one), -1)),
                               -1), test=lambda e: e == 0),
              '13.50 a): corrected reading at omega = 1, n = %d' % n)
    # b): if d omega = 0 then (1 - p^* i^*) omega = (-1)^(p-1) d S omega:
    # immediate from a); checked on the closed form d(x0 t^2 dx0 ...) below
    n, N = 1, 2
    Rg = PolynomialRing(QQ, ['x0', 'x1'])
    X = Rg.gens()
    t = X[1]
    D = lambda f, j: Rg(f).derivative(X[j])
    w = ext_d({(0,): X[0]**2 * t + t**3}, D, N)      # closed 2-form
    F = w[(0, 1)]
    Sw = {(0,): Rg({(e[0], e[1] + 1): c / (e[1] + 1)
                    for e, c in F.dict().items()})}
    # p = 2, p^* i^* w = 0 (no 2-forms on R): d S w = (-1)^(2-1) w
    check(is_zero_form(add(ext_d(Sw, D, N), w), test=lambda e: e == 0),
          '13.50 b): a closed 2-form on R x R: w - p^* i^* w = -d S w')


def cohomology():
    """13.61, 13.62 (our values)."""
    def betti(K):
        H = K.homology(base_ring=QQ, reduced=False)
        return [H[i].dimension() for i in range(K.dimension() + 1)]

    for n in range(1, 5):
        b = betti(simplicial_complexes.Sphere(n))
        check(b == [1] + [0] * (n - 1) + [1], '13.61: S^%d' % n)
    check(betti(simplicial_complexes.Torus()) == [1, 2, 1], '13.62 a): T^2')
    check(betti(simplicial_complexes.KleinBottle()) == [1, 1, 0],
          '13.62 c): Klein bottle')
    check(betti(simplicial_complexes.RealProjectivePlane()) == [1, 0, 0],
          '13.62 d): RP^2')
    for n in (2, 3, 4):
        for k in (1, 2, 3):
            S = simplicial_complexes.Sphere(n - 1)
            W = S
            for _ in range(k - 1):
                W = W.wedge(S)
            b = betti(W)
            exp_b = [1] + [0] * (n - 2) + [k]
            if n == 2:
                exp_b = [1, k]
            check(b == exp_b, '13.62 b), e): R^%d without %d points' % (n, k))


def divisibility():
    """13.39: omega must vanish nowhere."""
    x, y = var('x y')
    a, b = function('a')(x, y), function('b')(x, y)
    w = {(0,): x, (1,): y}          # x dx + y dy, zero at the origin
    Om = {(0, 1): 1}                # dx ^ dy, so Om ^ w = 0 on the plane
    check(wedge(Om, w) == {}, '13.39: Om ^ w = 0 (a 3-form on R^2)')
    th = {(0,): a, (1,): b}
    coeff = wedge(th, w)[(0, 1)]
    check(zero(coeff - (a * y - b * x)),
          '13.39: theta ^ w = (a y - b x) dx ^ dy')
    refuted(zero(coeff.subs({x: 0, y: 0}) - Om[(0, 1)]),
            '13.39: printed "w not equal to zero": theta ^ w = Om at 0')


def commuting_pair():
    """13.65 b): the standard pair on S^3."""
    R = PolynomialRing(QQ, 'x1,x2,x3,x4')
    x = R.gens()
    H = [-x[1], x[0], -x[3], x[2]]
    K = [-x[1], x[0], x[3], -x[2]]
    check(sum(H[i] * x[i] for i in range(4)) == 0
          and sum(K[i] * x[i] for i in range(4)) == 0,
          '13.65 b): H, K tangent to S^3')
    br = [sum(H[j] * K[i].derivative(x[j]) - K[j] * H[i].derivative(x[j])
              for j in range(4)) for i in range(4)]
    check(all(b == 0 for b in br), '13.65 b): [H, K] = 0')
    minors = [H[i] * K[j] - H[j] * K[i] for i in range(4)
              for j in range(i + 1, 4)]
    check(sum(m**2 for m in minors)
          == 4 * (x[0]**2 + x[1]**2) * (x[2]**2 + x[3]**2),
          '13.65 b): dependent exactly where x1 = x2 = 0 or x3 = x4 = 0')


def main():
    conventions()
    exterior_derivatives()
    cartan_one_form()
    cartan_formulas()
    interior_derivation()
    hodge()
    green_and_gradients()
    trace_connection_form()
    polynomial_form()
    poisson_jacobi()
    structure_equations()
    symplectic_volume()
    solid_angle_and_cones()
    poincare_lemma()
    cohomology()
    divisibility()
    commuting_pair()
    print('ok section-13: %d checks' % COUNT[0])


if __name__ == '__main__':
    main()
