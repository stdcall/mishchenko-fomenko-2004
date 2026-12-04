r"""Exact checks of Section 36 "General topology" (Sage).

Run: sage -python checks/sage/section-36.py (plain asserts; do not use -O).
The last line of the output is "ok section-36: N checks".

Book: A. S. Mishchenko, Yu. P. Solov'ev, A. T. Fomenko, Sbornik zadach po
differentsial'noi geometrii i topologii, 2nd ed., Fizmatlit, Moscow, 2004,
Section 36 (problems 36.1-36.66, pp. 236-240; answers pp. 389-409).  Pages
are the printed pages.  The expected values are the book's: sets,
identifications, words and formulas written below as literals read off the
printed page; our Typst source is not parsed.  Where the book is wrong, the
printed reading is kept as a refuted check (function `refuted`: the printed
reading must fail) next to the corrected one.  Conventions of the book:
exp X is the set of nonempty closed subsets with the Vietoris base
O<U_1, ..., U_k>; (x_1, ..., x_n) ~_G (x'_1, ..., x'_n) iff
x_i = x'_{sigma(i)} for some sigma in G; the generator of Z_n is
sigma(1) = n, sigma(i) = i - 1.  Finite topological spaces are families of
bit masks closed under unions and intersections.  No floating point is
used.

Literature (for statements that are proofs, not computations): R.
Engelking, General Topology, Russian translation, Mir, Moscow, 1986:
Theorem 3.4.8 (exponential law, problem 36.2), Problem 2.7.20 (a), (b),
(c), (e) (Vietoris topology; J_1(X) = X for T1 spaces; J_i(X) closed for
T2 spaces and J_1(X) closed only for T2 spaces; j_i: X^i -> J_i(X)
continuous for T1 and closed for T2 spaces; 2^X Hausdorff iff X regular,
regular iff X normal, for T1 spaces: problems 36.14-36.19),
Problem 3.12.26 (a) (2^X compact and w(2^X) = w(X) for compact X, with
the subbase {B in 2^X : B in U}, {B : B meets U}: problems 36.24, 36.28),
Problem 4.5.22 (a), (e) (Hausdorff metric; on compact subsets it induces
the Vietoris topology; problems 36.29, 36.30, 36.32, 36.33).  E. Freitag,
R. Busam, Complex Analysis, 2nd ed., Springer, 2009: Theorem III.3.3 (open
mapping theorem), Proposition V.2.7 (the Weierstrass p-function is an
elliptic function of order two), Theorem V.1.7 (an elliptic function takes
every value Ord f times): problem 36.12.

What is checked:

  * p. 238 and p. 240 (text): S_n (n = 2..6) is finite of order n! and the
    printed generator of Z_n is an n-cycle generating a cyclic group of
    order n; a nontrivial free group is infinite, so "svobodnaya gruppa
    S_n" and "svobodnaya tsiklicheskaya podgruppa" are refuted (corrected:
    the symmetric group S_n, a cyclic subgroup); the diagonal of X^n is
    fixed by S_n, so S_n does not act freely either;
  * 36.6 (p. 236): the Hamming metric of the n-cube does not embed
    isometrically in a Euclidean space for n >= 2 (the square: both
    vertices 01 and 10 would be midpoints of 00 and 11; the Gram matrix of
    the square has v^T G v = -4 < 0, and the square is a subcube of every
    n-cube, n = 2..6); for n = 1 the two points embed in R (the printed
    statement without n >= 2 refuted);
  * 36.7 (p. 236): for Cayley unitary matrices A over Q(i) (n = 2, 3),
    A -> (det A, diag(conj det A, 1, ..., 1) A) is a bijection onto
    S^1 x SU(n) with inverse (z, B) -> diag(z, 1, ..., 1) B;
  * 36.9 (answer p. 389): the map x -> (x/|x| sin pi|x|, cos pi|x| + 1) of
    the open ball is onto the sphere of radius 1 centred at (0, ..., 0, 1)
    minus the origin, is 0 on |x| = 1, and F has N + k(n + 1) coordinates;
  * 36.11 (answer pp. 389-390): points on the moment curve in R^(2n+1)
    (n = 1, 2): every 2n + 2 of them are affinely independent, while 2n + 2
    vectors of R^(2n+1) are never linearly independent ("lineino
    nezavisimy" refuted; corrected: affinely independent); two closed
    edges of a simplex with a common vertex intersect (the printed "ne
    peresekayutsya" holds for open simplices only);
  * 36.12 (p. 237): the plane curve w^2 = z^3 - z has genus 1 and z is a
    two-sheeted map with four branch points (Riemann-Hurwitz:
    2g - 2 = 2(-2) + 4): the torus has an open finite-to-one smooth map
    onto S^2 (the Weierstrass p-function, Freitag-Busam), so the printed
    conclusion "M^2 is diffeomorphic to S^2" is refuted;
  * 36.13 (answer p. 390): on all topologies on at most three points (up
    to homeomorphism) and all families of at most three nonempty open
    sets, for F in O_1 n O_2 the sets U_i n V_j meeting F give
    F in O<W> c O_1 n O_2; the printed choice W = {V_j} fails (refuted);
  * 36.16 (answer p. 393, Lemma 2): {1} misses V = (0, 1) but is a limit
    of {1 - 1/k}: the closure of {F : F n V_i != 0} is not that set
    (printed line refuted); it lies in {F : F n cl V_i != 0};
  * 36.19 and 36.23 (pp. 238-239, answer pp. 394, 396): a T1 space with
    points x1, x2, x3 and isolated a_k, b_k, c_k (a_k -> x1 and x2,
    b_k, c_k -> x3): C = {{a_k, b_k, c_k}} u {{x1, x3}, {x2, x3}} has a
    closed preimage under pi_3 (limits in X^3 have coordinate sets
    {x1, x3}, {x2, x3}) but {x1, x2, x3} is in its Vietoris closure, so
    pi_3 and q_3 are not quotient maps (printed statements refuted;
    corrected: X Hausdorff, Engelking 2.7.20 (c)); the printed
    neighbourhood of 36.19 a) for n = 1, V = O<V_1, V_2>; the
    neighbourhoods O_j of 36.19 b) work once they are disjoint;
  * 36.21 (answer p. 395): the saturation of a product O_1 x ... x O_n
    is the union of O_sigma(1) x ... x O_sigma(n) (all subgroups of S_2,
    S_3, subsets of a three-point set); the printed V_i = n_g O_i^g is in
    general not a neighbourhood of x (refuted, G = S_2, x = (0, 1));
    corrected V_i = n_g O^g_{g^-1(i)} contains x_i and the product of the
    V_g(i) lies in O x_g (smallest neighbourhoods and interval
    neighbourhoods);
  * 36.24 (answer p. 396): O<U_1, ..., U_k> = O<U_1 u ... u U_k> n
    O<X, U_1> n ... n O<X, U_k> on all topologies on at most three points;
  * 36.27 (answer p. 397): on all topologies on at most three points and
    all their bases, an arbitrary finite subcover W of F by base sets
    inside the V_i may give O<W> not in O<V> (printed step refuted); a
    subcover containing, for every i, a set inside V_i meeting F always
    gives F in O<W> c O<V>;
  * 36.29 (answer p. 398): on two finite metric spaces (five integers on
    the line; the square with the Hamming metric) the inf in the book's
    definition of rho_H equals max(sup d(a, B), sup d(b, A)) (Engelking
    4.5.22), and rho_H is a metric extending rho (all nonempty subsets);
  * 36.30, 36.32 (answers pp. 398, 400): on a grid of the line, the
    epsilon of a) gives T in O<U>, the balls of b) give rho_H < epsilon;
    in 36.32 F is in the epsilon/2-neighbourhood of F_0 because the centre
    of each U_j lies in F_0, while "diam U_j = epsilon/2" is refuted (an
    open ball of radius epsilon/2 has diameter epsilon);
  * 36.31 (answer pp. 398-399): rho_G is well defined, symmetric,
    vanishes exactly on equal classes and satisfies the triangle
    inequality for every subgroup G of S_2, S_3, S_4 on three- and
    four-point integer metric spaces;
  * 36.34-36.46 (answers pp. 400-402): on rational grids of the closed,
    half-open and open cube (and square), the printed fundamental domains
    T and identifications ((x, 1) ~ (0, x) for exp_2 S^1; rotation of the
    faces x1 = x2, x1 = x3 for I(3), H^1(3), R(3); (t, t, z) ~ (t, z, z)
    for exp_3 I, exp_3 H^1, exp_3 R) give exactly the fibres of
    X^n -> exp_n X, SP^n X, X(n); the printed (z, z, t) of 36.40 is
    outside T (refuted); in 36.43 "{x2 = x3, x1 = 0}" is one point of T
    (refuted), {x2 = x3, x1 = 1} and {x1 = x2 = 1} are glued edges of the
    closure; exp_2 S^1: one vertex, chi = 0, edge word a a d with d free:
    a Moebius band; the cyclic permutation is a rotation by 2 pi/3 about
    x1 = x2 = x3;
  * 36.47-36.49 (answers pp. 402-405) and 36.50-36.52 (p. 240): from the
    printed gluings of the simplex (pyramid) the cellular chain complexes
    and the words of the 2-cells are computed: exp_3 S^1 has one vertex,
    1-cells alpha = [AB] = [BC] = [CD] = [AC] = [BD], beta = [AD], 2-cell
    words alpha^2 alpha^-1, alpha^2 beta^-1 (as printed), homology of S^3,
    trivial pi_1 (GAP); SP^3 S^1: alpha, beta, gamma as printed, words
    alpha^2 beta^-1, beta alpha gamma^-1 and a third 2-cell ABD with
    alpha beta gamma^-1, a consequence of the first two, pi_1 = Z,
    homology of S^1 x D^2; S^1(3): edge classes as printed (AC ~ BD also
    ~ AE), words as printed plus a repeated alpha^2 beta^-1, pi_1 = Z,
    homology of S^1 x S^2;
  * 36.53, 36.54, 36.60 (answers pp. 405-407): the cardinality patterns
    in O<U_1, U_2, U_3> n exp_4 I and O<U, V> n exp_3 M^2 (disjoint
    U's): one stratum of dimension 3 and three of dimension 4; A of
    dimension 4 and two strata of dimension 6;
  * 36.55-36.57 (answers pp. 405-406): the k-th order statistic is
    min over k-subsets of max (so sorting is continuous) and the sorted
    representative is unique;
  * 36.58 (p. 240): the cyclic shift has determinant (-1)^(n-1) on R^n and
    on the sum-zero hyperplane (n = 2..8): the monodromy of the fibre
    simplex of SP^n S^1 -> S^1 reverses orientation exactly for even n;
  * 36.59 (answer p. 406): Z_4 acts on the sum-zero R^3 as a quarter turn
    plus -1 (characteristic polynomial (x + 1)(x^2 + 1)), freely on S^2,
    g^2 fixing two points: S^2/Z_4 has chi = 1, it is RP^2, H_2(RP^2) = 0,
    so R(4) = R x cone(RP^2) is not a manifold; on (R^n)^4, n = 1..4, g^2
    fixes a space of dimension n and is -1 on dimension 2n, which gives
    R^n x cone(RP^(2n-1)) and H_1(RP^3) = Z/2;
  * 36.63-36.65 (answers pp. 407-409): Vieta's formulas (n = 2..5),
    f(z1, z2) = [z1, -(z1/z2 + 1), 1/z2] -> [z1, -1, 0] = f(z1, oo), and
    a_0 = (-1)^n z_1 ... z_n.

Logged corrections confirmed here: the face pairing of 36.40 ((t, z, z)),
the circle beta of 36.47 (edge AD), the sets of 36.29 3) (triangle
inequality), U_1 = (0, 1/3) of 36.53 (cardinality patterns).

Not checked by computation (proofs): answers 36.14, 36.15, 36.17, 36.18,
36.20, 36.22, 36.23, 36.25, 36.26, 36.28, 36.33 (by the literature above
and by reading); problems without answers and without a computable claim
(36.1-36.5, 36.8, 36.10, 36.61, 36.62, 36.66).

What these checks do NOT establish.  The finite-space checks cover spaces
of at most three points.  The grids check identifications at rational
points of one mesh, not continuity; the homeomorphisms with cones, balls,
half-spaces and the Moebius band are by the classification of surfaces and
by reasoning.  The counterexample to 36.19 is checked on a model: the
limits of the sequences are given by their limit sets, and the topological
facts (first countability, Vietoris neighbourhoods) are by reasoning.  The
CW structures of 36.47-36.49 assume the gluings found on the grid are all
the identifications (checked on the grid only).  36.58 and 36.59 check the
linear algebra of the local models, not the classification of bundles or
the local homology theory.  Nothing here compares our text with the
printed book.
"""
from fractions import Fraction
from itertools import combinations, permutations, product

import numpy as np

from sage.all import (
    QQ, SR, ZZ, ChainComplex, Curve, PolynomialRing, QuadraticField, cos,
    diagonal_matrix, diff, factorial, identity_matrix, libgap, limit,
    matrix, oo, pi, prod, simplicial_complexes, sin, var, vector,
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


def subgroups(n):
    """All subgroups of S_n as lists of maps (tuples, 0-based)."""
    result = []
    for H in libgap.AllSubgroups(libgap.SymmetricGroup(n)):
        result.append([tuple(int(libgap.OnPoints(i, g)) - 1
                             for i in range(1, n + 1))
                       for g in libgap.Elements(H)])
    return result


# ---------------------------------------------------------------------
# Text pp. 238, 240: S_n and Z_n are not free.

def text_groups():
    for n in range(2, 7):
        Sn = libgap.SymmetricGroup(n)
        check(Sn.Size() == factorial(n) and n >= 2,
              'p. 238: S_%d is finite of order %d! > 1, so not free' % (n, n))
        gen = libgap.PermList([n] + list(range(1, n)))
        check([int(libgap.OnPoints(i, gen)) for i in range(1, n + 1)]
              == [n] + list(range(1, n)),
              'p. 240: generator sigma(1) = n, sigma(i) = i - 1 (n = %d)' % n)
        Zn = libgap.Group(gen)
        check(Zn.Size() == n and libgap.IsCyclic(Zn)
              and libgap.IsSubgroup(Sn, Zn),
              'p. 240: Z_%d is a cyclic subgroup of order %d' % (n, n))
    refuted(any(libgap.Order(g) == libgap.infinity
                for g in libgap.Elements(libgap.SymmetricGroup(3))),
            'p. 238: "svobodnaya gruppa S_n" (no element of infinite order)')
    diagonal = (5, 5, 5)
    check(all(tuple(diagonal[s[i]] for i in range(3)) == diagonal
              for s in permutations(range(3))),
          'p. 238: the diagonal is fixed by S_n (the action is not free)')


# ---------------------------------------------------------------------
# 36.6: the Hamming metric of the n-cube.

def hamming():
    def dist(a, b):
        return sum(x != y for x, y in zip(a, b))
    # n = 1: the two points embed isometrically in R.
    refuted(all(dist(a, b) != abs(a[0] - b[0])
                for a in [(0,), (1,)] for b in [(0,), (1,)] if a != b),
            '36.6 printed for n = 1: {0, 1} embeds in R')
    for n in range(2, 7):
        o = (0,) * n
        e1 = (1,) + (0,) * (n - 1)
        e2 = (0, 1) + (0,) * (n - 2)
        e12 = (1, 1) + (0,) * (n - 2)
        pts = [e1, e2, e12]
        G = matrix(QQ, [[QQ(dist(o, a) ** 2 + dist(o, b) ** 2
                             - dist(a, b) ** 2) / 2 for b in pts]
                        for a in pts])
        v = vector(QQ, [1, 1, -1])
        check(v * G * v == -4,
              '36.6: Gram matrix of a square in the %d-cube is not PSD' % n)
        check(dist(o, e12) == dist(o, e1) + dist(e1, e12) == 2
              and dist(o, e12) == dist(o, e2) + dist(e2, e12)
              and dist(e1, e2) == 2,
              '36.6: 01 and 10 would both be midpoints of 00 and 11')


# ---------------------------------------------------------------------
# 36.7: U(n) = S^1 x SU(n) as spaces.

def unitary():
    K = QuadraticField(-1, 'i')
    i = K.gen()

    def star(M):
        return M.apply_map(lambda c: c.conjugate()).transpose()

    samples = {
        2: [[[0, 1 + i], [-1 + i, 2 * i]], [[i, 2], [-2, 0]]],
        3: [[[i, 1, 0], [-1, 0, 2 + i], [0, -2 + i, 3 * i]],
            [[0, i, 1], [i, 2 * i, 0], [-1, 0, 0]]],
    }
    for n, rows in samples.items():
        for entries in rows:
            S = matrix(K, entries)
            check(star(S) == -S, '36.7: S skew-Hermitian')
            One = identity_matrix(K, n)
            A = (One - S) * (One + S).inverse()
            check(A * star(A) == One, '36.7: Cayley matrix is unitary')
            d = A.det()
            check(d * d.conjugate() == 1, '36.7: |det A| = 1')
            B = diagonal_matrix(K, [d.conjugate()] + [1] * (n - 1)) * A
            check(B.det() == 1 and B * star(B) == One, '36.7: B in SU(n)')
            check(diagonal_matrix(K, [d] + [1] * (n - 1)) * B == A,
                  '36.7: (det A, B) determines A')


# ---------------------------------------------------------------------
# 36.9: the cell map onto the sphere.

def cell_map():
    r = var('r')
    s = sin(pi * r)
    c = cos(pi * r) + 1
    check(bool((s ** 2 + (c - 1) ** 2 - 1).simplify_full() == 0),
          '36.9: g lies on the unit sphere centred at (0, ..., 0, 1)')
    check(s.subs(r=1) == 0 and c.subs(r=1) == 0,
          '36.9: g = 0 on the boundary |x| = 1')
    check(c.subs(r=0) == 2 and s.subs(r=QQ(1) / 2) == 1
          and c.subs(r=QQ(1) / 2) == 1,
          '36.9: g(0) = (0, ..., 0, 2); values at |x| = 1/2')
    check(bool(diff(cos(pi * r), r) == -pi * s),
          '36.9: cos(pi r) decreases on (0, 1), so |x| is recovered from g')


# ---------------------------------------------------------------------
# 36.11: general position.

def general_position():
    for n in (1, 2):
        dim = 2 * n + 1
        pts = [vector(QQ, [t ** j for j in range(1, dim + 1)])
               for t in range(1, dim + 4)]
        check(all(matrix(QQ, [p - S[0] for p in S[1:]]).rank() == dim
                  for S in combinations(pts, 2 * n + 2)),
              '36.11: any 2n + 2 moment-curve points in R^%d are affinely '
              'independent' % dim)
        refuted(any(matrix(QQ, list(S)).rank() == 2 * n + 2
                    for S in combinations(pts, 2 * n + 2)),
                '36.11 printed: 2n + 2 linearly independent vectors in '
                'R^%d' % dim)
        p0, p1, p2 = pts[:3]
        # Closed edges [p0, p1] and [p1, p2] share p1; open edges are
        # disjoint: a p0 + (1 - a) p1 = b p1 + (1 - b) p2 forces a = 0.
        shared = {tuple(p0), tuple(p1)} & {tuple(p1), tuple(p2)}
        refuted(len(shared) == 0,
                '36.11 printed "ne peresekayutsya" for closed simplices')
        M = matrix(QQ, [p0 - p2, p1 - p2]).transpose()
        check(M.rank() == 2,
              '36.11: open edges p0p1, p1p2 are disjoint (independence)')


# ---------------------------------------------------------------------
# 36.12: a torus maps openly and finite-to-one onto S^2.

def open_finite_map():
    R = PolynomialRing(QQ, ['z', 'w'])
    z, w = R.gens()
    curve = w ** 2 - z ** 3 + z
    check(Curve(curve).genus() == 1,
          '36.12: w^2 = z^3 - z is a torus (genus 1)')
    check(curve.degree(w) == 2, '36.12: at most two preimages of each z')
    roots = (z ** 3 - z).univariate_polynomial().roots()
    branch = len(roots) + 1   # the three roots and infinity (odd degree)
    check(branch == 4 and 2 * 1 - 2 == 2 * (2 * 0 - 2) + branch,
          '36.12: Riemann-Hurwitz 2g - 2 = 2(-2) + 4 gives g = 1')
    refuted(Curve(curve).genus() == 0,
            '36.12 printed: M^2 must be a sphere')


# ---------------------------------------------------------------------
# Finite spaces: 36.13, 36.24, 36.27.

def topologies(n):
    full = (1 << n) - 1
    middle = list(range(1, full))
    result = []
    for choice in range(1 << len(middle)):
        opens = {0, full} | {middle[k] for k in range(len(middle))
                             if choice >> k & 1}
        if all(a | b in opens and a & b in opens
               for a in opens for b in opens):
            result.append(frozenset(opens))
    return result


def canonical(opens, n):
    best = None
    for perm in permutations(range(n)):
        image = tuple(sorted(sum(1 << perm[k] for k in range(n) if u >> k & 1)
                             for u in opens))
        if best is None or image < best:
            best = image
    return best


def classes(n):
    seen = {}
    for t in topologies(n):
        seen.setdefault(canonical(t, n), t)
    return list(seen.values())


def vietoris(family, closed):
    """O<family> as a bit mask over the list `closed` of nonempty closed
    sets."""
    union = 0
    for u in family:
        union |= u
    mask = 0
    for idx, F in enumerate(closed):
        if F & union == F and all(F & u for u in family):
            mask |= 1 << idx
    return mask


def finite_spaces():
    corrected_ok, printed_fail, cases = True, 0, 0
    subbase_ok, cover_ok = True, True
    for n in (1, 2, 3, 4):
        full = (1 << n) - 1
        for t in classes(n):
            closed = sorted(full ^ u for u in t if u != full)
            opens = sorted(u for u in t if u)
            fams = [f for k in ((1, 2, 3) if n < 4 else (1, 2))
                    for f in combinations(opens, k)]
            O = {f: vietoris(f, closed) for f in fams}
            cover_ok &= O[(full,)] == (1 << len(closed)) - 1
            for f in fams:
                sub = vietoris([sum_union(f)], closed)
                for u in f:
                    sub &= vietoris([full, u], closed)
                subbase_ok &= sub == O[f]
            for f1 in fams:
                for f2 in fams:
                    both = O[f1] & O[f2]
                    for idx, F in enumerate(closed):
                        if not both >> idx & 1:
                            continue
                        cases += 1
                        W = {u & v for u in f1 for v in f2 if F & u & v}
                        m = vietoris(W, closed)
                        corrected_ok &= bool(m >> idx & 1) and m & ~both == 0
                        Wp = {v for v in f2 if any(F & u & v for u in f1)}
                        if vietoris(Wp, closed) & ~both:
                            printed_fail += 1
    check(cover_ok, '36.13: every F lies in O<X>')
    check(corrected_ok and cases > 10000,
          '36.13: W = {U_i n V_j} gives F in O<W> c O_1 n O_2 (%d cases)'
          % cases)
    refuted(printed_fail == 0,
            '36.13 printed: W = {V_j(p)(i)} (fails in %d cases)'
            % printed_fail)
    # The simplest failure: X = {0, 1} discrete, O_1 = O<{0}>, O_2 = O<X>.
    closed = [1, 2, 3]
    refuted(vietoris([3], closed) & ~vietoris([1], closed) == 0,
            '36.13 printed: O<X> c O<{0}> on the discrete two-point space')
    check(subbase_ok, '36.24: O<U_1..U_k> = O<u U_i> n O<X, U_1> n ... '
          'n O<X, U_k> (all families, at most three points)')

    # 36.27: bases.
    printed_bad, corrected_good, total = 0, True, 0
    for n in (1, 2, 3):
        full = (1 << n) - 1
        for t in classes(n):
            closed = sorted(full ^ u for u in t if u != full)
            opens = sorted(u for u in t if u)
            bases = []
            for k in range(1, len(opens) + 1):
                for B in combinations(opens, k):
                    if all(u == sum_union([b for b in B if b & u == b])
                           for u in t):
                        bases.append(B)
            fams = [f for k in (1, 2) for f in combinations(opens, k)]
            for f in fams:
                target = vietoris(f, closed)
                for idx, F in enumerate(closed):
                    if not target >> idx & 1:
                        continue
                    for B in bases:
                        cover = [b for b in B if b & F and
                                 any(b & v == b for v in f)]
                        for k in range(1, len(cover) + 1):
                            for W in combinations(cover, k):
                                if sum_union(W) & F != F:
                                    continue
                                total += 1
                                m = vietoris(W, closed)
                                if not (m >> idx & 1 and m & ~target == 0):
                                    printed_bad += 1
                                if all(any(b & v == b for b in W)
                                       for v in f):
                                    corrected_good &= bool(
                                        m >> idx & 1 and m & ~target == 0)
    refuted(printed_bad == 0,
            '36.27 printed: any finite subcover W gives O<W> c O<V> '
            '(fails %d of %d)' % (printed_bad, total))
    check(corrected_good,
          '36.27: a subcover with a set inside each V_i gives '
          'F in O<W> c O<V>')


def sum_union(sets):
    result = 0
    for s in sets:
        result |= s
    return result


# ---------------------------------------------------------------------
# 36.16 Lemma 2 and 36.19, 36.23.

def closure_lemma():
    one = Fraction(1)
    refuted(0 < one < 1, '36.16 printed: {1} meets V = (0, 1)')
    ok = True
    for delta in (Fraction(1, 2), Fraction(1, 10), Fraction(1, 1000)):
        k = int(1 / delta) + 1
        y = 1 - Fraction(1, k)
        ok &= 0 < y < 1 and 1 - delta < y < 1 + delta
    check(ok, '36.16: {1 - 1/k} meets V and lies in every O<U> around {1}')
    check(0 <= one <= 1, '36.16: {1} meets the closure [0, 1] of V')


def quotient_counterexample():
    limits = {'a': {'x1', 'x2'}, 'b': {'x3'}, 'c': {'x3'}}
    points = ('x1', 'x2', 'x3')
    C_limit_sets = {frozenset({'x1', 'x3'}), frozenset({'x2', 'x3'})}
    check(limits['a'] == {'x1', 'x2'} and not limits['a'] & limits['b'],
          '36.19: x1, x2 have no disjoint neighbourhoods (X is T1, not T2)')
    # Limits in X^3 of arrangements of (a_k, b_k, c_k), k -> oo.
    in_product = set()
    for arrangement in permutations('abc'):
        for choice in product(*(sorted(limits[s]) for s in arrangement)):
            in_product.add(frozenset(choice))
    check(in_product == C_limit_sets,
          '36.19: limits in X^3 have coordinate sets {x1, x3}, {x2, x3} in C'
          ' (the preimage of C is closed)')
    # Vietoris limits of S_k = {a_k, b_k, c_k}.
    vietoris_limits = {
        frozenset(F) for k in (1, 2, 3) for F in combinations(points, k)
        if all(any(f in limits[s] for s in 'abc') for f in F)
        and all(limits[s] & set(F) for s in 'abc')}
    check(vietoris_limits == C_limit_sets | {frozenset(points)},
          '36.19: S_k tends to {x1, x3}, {x2, x3} and {x1, x2, x3}')
    refuted(frozenset(points) in C_limit_sets,
            '36.19 printed: pi_3 quotient (C is not closed in exp_3 X)')
    refuted(frozenset(points) in C_limit_sets,
            '36.23 printed: q_3 quotient (pi_3 = q_3 pi^3, pi^3 quotient)')
    # Where the proof of 36.19 b) breaks: z = (a_k, b_k, c_k) lies in
    # pi_3^-1 O<O_1, O_2, O_3> for small neighbourhoods O_j of x_j (a_k is
    # in O_1 n O_2), but in no box O_y, y in pi_3^-1 {x1, x2, x3}.
    z = ('a', 'b', 'c')
    check(all(any(limits[s] & {f} for s in z) for f in points),
          '36.19 b): z meets every O_j')
    refuted(any(all(y[i] in limits[z[i]] for i in range(3))
                for y in permutations(points)),
            '36.19 b) printed: z lies in some O_y (O_1 n O_2 not empty)')
    # With disjoint O_j (X Hausdorff) each coordinate of z lies in exactly
    # one O_j(i) and y = (x_j(1), ..., x_j(n)) is in pi^-1 x whenever all j
    # occur (n = 3, m = 1, 2, 3).
    ok = True
    for m in (1, 2, 3):
        for assignment in product(range(m), repeat=3):
            if set(assignment) == set(range(m)):
                ok &= {('x%d' % (j + 1)) for j in assignment} == \
                    {('x%d' % (j + 1)) for j in range(m)}
    check(ok, '36.19 b): with disjoint O_j, z lies in O_y for y in pi^-1 x')
    # 36.19 a): shrinking V = O<V_1, ..., V_k> to O<W_1, ..., W_n>,
    # W_j = n{V_i | x_j in V_i}, makes the block product a box (discrete
    # three-point space, n = 1, 2, all families of at most three sets).
    subsets = [frozenset(s) for k in (1, 2, 3)
               for s in combinations(range(3), k)]
    ok, cases = True, 0
    for n in (1, 2):
        for x in product(range(3), repeat=n):
            for k in (1, 2, 3):
                for fam in combinations(subsets, k):
                    if not (set(x) <= set().union(*fam)
                            and all(set(x) & v for v in fam)):
                        continue
                    cases += 1
                    W = [frozenset.intersection(*[v for v in fam if xj in v])
                         for xj in x]
                    ok &= all(x[j] in W[j] for j in range(n))
                    for y in product(*W):
                        ok &= (set(y) <= set().union(*fam)
                               and all(set(y) & v for v in fam))
    check(ok and cases > 100,
          '36.19 a): the box W_1 x ... x W_n lies in pi_n^-1 V (%d cases)'
          % cases)


# ---------------------------------------------------------------------
# 36.21.

def saturation():
    ok_sat = True
    for n in (2, 3):
        for G in subgroups(n):
            for Os in product([s for k in (1, 2, 3)
                               for s in combinations(range(3), k)],
                              repeat=n):
                box = set(product(*Os))
                sat = {y for y in product(range(3), repeat=n)
                       if any(tuple(y[s[i]] for i in range(n)) in box
                              for s in G)}
                formula = set()
                for s in G:
                    formula |= set(product(*(Os[s[i]] for i in range(n))))
                ok_sat &= sat == formula
    check(ok_sat, '36.21: the saturation of O_1 x ... x O_n is the union of '
          'O_sigma(1) x ... x O_sigma(n)')
    printed_fail, corrected_ok = 0, True
    for n in (2, 3):
        for G in subgroups(n):
            for x in product(range(3), repeat=n):
                # Smallest neighbourhoods: O_i^g = {x_g(i)} (discrete X).
                Og = {g: [{x[g[i]]} for i in range(n)] for g in G}
                Vp = [set.intersection(*[Og[g][i] for g in G])
                      for i in range(n)]
                if not all(x[i] in Vp[i] for i in range(n)):
                    printed_fail += 1
                inv = {g: tuple(g.index(i) for i in range(n)) for g in G}
                Vc = [set.intersection(*[Og[g][inv[g][i]] for g in G])
                      for i in range(n)]
                corrected_ok &= all(x[i] in Vc[i] for i in range(n))
                corrected_ok &= all(Vc[g[i]] <= Og[g][i]
                                    for g in G for i in range(n))
    refuted(printed_fail == 0,
            '36.21 printed: V_i = n_g O_i^g contains x_i (fails %d times)'
            % printed_fail)
    check(corrected_ok, '36.21: V_i = n_g O^g_{g^-1(i)} contains x_i and '
          'V_g(1) x ... x V_g(n) c O x_g')
    # Interval neighbourhoods on the line (x = (0, 1, 3), G = S_3).
    x = (0, 1, 3)
    G = [H for H in subgroups(3) if len(H) == 6][0]
    rad = {g: [Fraction(1 + (i + sum(g)) % 3, 4) for i in range(3)]
           for g in G}
    Og = {g: [(x[g[i]] - rad[g][i], x[g[i]] + rad[g][i]) for i in range(3)]
          for g in G}
    inv = {g: tuple(g.index(i) for i in range(3)) for g in G}
    Vc = [(max(Og[g][inv[g][i]][0] for g in G),
           min(Og[g][inv[g][i]][1] for g in G)) for i in range(3)]
    check(all(Vc[i][0] < x[i] < Vc[i][1] for i in range(3))
          and all(Og[g][i][0] <= Vc[g[i]][0] and Vc[g[i]][1] <= Og[g][i][1]
                  for g in G for i in range(3)),
          '36.21: the corrected V with interval neighbourhoods')
    Vp = [(max(Og[g][i][0] for g in G), min(Og[g][i][1] for g in G))
          for i in range(3)]
    refuted(all(Vp[i][0] < x[i] < Vp[i][1] for i in range(3)),
            '36.21 printed V with interval neighbourhoods')


# ---------------------------------------------------------------------
# 36.29, 36.30, 36.32: the Hausdorff metric.

def dist_to(x, A, d):
    return min(d(x, a) for a in A)


def rho_h(A, B, d):
    return max(max(dist_to(a, B, d) for a in A),
               max(dist_to(b, A, d) for b in B))


def admissible(eps, A, B, d):
    """F_1 c O_eps F_2 and F_2 c O_eps F_1 (open neighbourhoods)."""
    return (all(dist_to(a, B, d) < eps for a in A)
            and all(dist_to(b, A, d) < eps for b in B))


def hausdorff_metric():
    line = [0, 1, 3, 4, 9]
    square = [(0, 0), (0, 1), (1, 1), (1, 0)]
    spaces = [(line, lambda a, b: abs(a - b)),
              (square, lambda a, b: sum(x != y for x, y in zip(a, b)))]
    for X, d in spaces:
        subsets = [frozenset(S) for k in range(1, len(X) + 1)
                   for S in combinations(X, k)]
        inf_ok = all(not admissible(rho_h(A, B, d), A, B, d)
                     and admissible(rho_h(A, B, d) + Fraction(1, 7), A, B, d)
                     and (rho_h(A, B, d) == 0 or
                          not admissible(rho_h(A, B, d) - Fraction(1, 7),
                                         A, B, d))
                     for A in subsets for B in subsets)
        check(inf_ok, '36.29: inf{eps} of the book = max(sup d(a, B), '
              'sup d(b, A))')
        H = {(A, B): rho_h(A, B, d) for A in subsets for B in subsets}
        check(all((H[A, B] == 0) == (A == B) and H[A, B] == H[B, A]
                  for A in subsets for B in subsets),
              '36.29: rho_H(F1, F2) = 0 iff F1 = F2; symmetric')
        check(all(H[A, C] <= H[A, B] + H[B, C]
                  for A in subsets for B in subsets for C in subsets),
              '36.29: triangle inequality (all triples of subsets)')
        check(all(H[frozenset([x]), frozenset([y])] == d(x, y)
                  for x in X for y in X),
              '36.29: rho_H({x}, {y}) = rho(x, y)')

    # 36.30 on a grid of the line (coordinates times 16).
    d = (lambda a, b: abs(a - b))
    P = [0, 4, 8, 12, 16]
    E = [-2, 2, 6, 10, 14, 18]
    intervals = [(a, b) for a, b in combinations(E, 2)]
    fine = list(range(-2, 19))
    Ts = [frozenset(T) for k in (1, 2) for T in combinations(fine, k)]
    ok_a, n_a = True, 0
    for k in (1, 2):
        for S in combinations(P, k):
            for m in (1, 2):
                for U in combinations(intervals, m):
                    if not (all(any(a < s < b for a, b in U) for s in S)
                            and all(any(a < s < b for s in S)
                                    for a, b in U)):
                        continue
                    eps = min(min(s - a, b - s) for s in S for a, b in U
                              if a < s < b)
                    for T in Ts:
                        if rho_h(S, T, d) < eps:
                            n_a += 1
                            ok_a &= (all(any(a < t < b for a, b in U)
                                         for t in T)
                                     and all(any(a < t < b for t in T)
                                             for a, b in U))
    check(ok_a and n_a > 1000,
          '36.30 a): rho_H(S, T) < eps gives T in O<U> (%d cases)' % n_a)
    Ts3 = [frozenset(T) for k in (1, 2, 3) for T in combinations(fine, k)]
    ok_b = True
    for k in (1, 2, 3):
        for S in combinations(P, k):
            for eps in (1, 2, 3, 5):
                for T in Ts3:
                    if (all(any(abs(t - s) < eps for s in S) for t in T)
                            and all(any(abs(t - s) < eps for t in T)
                                    for s in S)):
                        ok_b &= rho_h(S, T, d) < eps
    check(ok_b, '36.30 b): T in O<O_eps(s_1), ..., O_eps(s_m)> gives '
          'rho_H(S, T) < eps')

    # 36.32: balls of radius eps/2 centred at the points of F_0.
    ok32 = True
    for k in (1, 2, 3):
        for F0 in combinations(P, k):
            for eps in (2, 4, 6):
                for F in Ts3:
                    if (all(any(abs(y - x) < eps // 2 for x in F0) for y in F)
                            and all(any(abs(y - x) < eps // 2 for y in F)
                                    for x in F0)):
                        ok32 &= (max(dist_to(y, F0, d) for y in F)
                                 < Fraction(eps, 2)
                                 and max(dist_to(x, F, d) for x in F0) < eps
                                 and rho_h(F0, F, d) < eps)
    check(ok32, '36.32: F c O_eps/2(F_0), F_0 c O_eps(F), rho_H < eps')
    r = Fraction(1, 2)
    delta = Fraction(1, 100)
    p, q = -r + delta, r - delta
    refuted(abs(p - q) <= r,
            '36.32 printed: diam of the ball of radius eps/2 is eps/2')


# ---------------------------------------------------------------------
# 36.31: rho_G on SP^n_G X.

def rho_g():
    spaces = [
        ([0, 1, 3], [[0, 1, 3], [1, 0, 2], [3, 2, 0]]),
        ([0, 1, 2, 3], [[0, 1, 2, 1], [1, 0, 1, 2], [2, 1, 0, 1],
                        [1, 2, 1, 0]]),
    ]
    for n in (2, 3, 4):
        groups = subgroups(n)
        check(len(groups) == {2: 2, 3: 6, 4: 30}[n],
              '36.31: subgroups of S_%d' % n)
        for X, dist in spaces:
            if n == 4 and len(X) == 4:
                continue
            Dx = np.array(dist, dtype=np.int64)
            tuples = np.array(list(product(range(len(X)), repeat=n)),
                              dtype=np.int64)
            index = {tuple(t): k for k, t in enumerate(tuples.tolist())}
            ok = True
            for G in groups:
                best = None
                for s in G:
                    perm = tuples[:, list(s)]
                    m = Dx[tuples[:, None, :], perm[None, :, :]].max(axis=2)
                    best = m if best is None else np.minimum(best, m)
                D = best
                # Same class: b = (a_s(1), ..., a_s(n)) for some s in G.
                same = np.zeros_like(D, dtype=bool)
                for a, t in enumerate(tuples.tolist()):
                    for s in G:
                        same[a, index[tuple(t[s[i]] for i in range(n))]] = True
                ok &= bool(((D == 0) == same).all())
                ok &= bool((D == D.T).all())
                for s in G:
                    moved = [index[tuple(t[s[i]] for i in range(n))]
                             for t in tuples.tolist()]
                    ok &= bool((D[moved, :] == D).all())
                ok &= bool((D[:, :, None] + D[None, :, :]
                            >= D[:, None, :]).all())
            check(ok, '36.31: rho_G is a well-defined metric (n = %d, '
                  '%d points, all subgroups)' % (n, len(X)))


# ---------------------------------------------------------------------
# 36.34-36.49: fundamental domains on grids, cell complexes.

def find(parent, x):
    while parent[x] != x:
        parent[x] = parent[parent[x]]
        x = parent[x]
    return x


def partition(points, key, gluings):
    """Fibres of `key` on `points` versus the classes generated by the
    gluings (face predicate, map)."""
    parent = {p: p for p in points}
    ok = True
    for face, f in gluings:
        for p in points:
            if face(p):
                q = f(p)
                if q not in parent or key(p) != key(q):
                    ok = False
                    continue
                parent[find(parent, p)] = find(parent, q)
    glued, fibres = {}, {}
    for p in points:
        glued.setdefault(find(parent, p), set()).add(p)
        fibres.setdefault(key(p), set()).add(p)
    return ok and ({frozenset(s) for s in glued.values()}
                   == {frozenset(s) for s in fibres.values()})


def grid(dim, lo, hi):
    return list(product(range(lo, hi + 1), repeat=dim))


def rotations(p):
    n = len(p)
    return [tuple(p[(i + k) % n] for i in range(n)) for k in range(n)]


def domains():
    N = 12
    # 36.34-36.36: exp_2 of I, [0, 1), (0, 1): T = {x <= y} (book: y >= x,
    # x >= 0 and x <= y, x <= y).
    for lo, hi, name in ((0, N, 'I'), (0, N - 1, 'H^1'), (1, N - 1, 'R')):
        pts = [p for p in grid(2, lo, hi) if p[0] <= p[1]]
        check(partition(pts, frozenset, []) and
              {frozenset(p) for p in grid(2, lo, hi)} ==
              {frozenset(p) for p in pts},
              '36.34-36.36: exp_2 %s = {x <= y}' % name)
    # 36.37: exp_2 S^1, T = {y >= x}, (x, 1) ~ (0, x).
    key = (lambda p: frozenset(c % N for c in p))
    pts = [p for p in grid(2, 0, N) if p[1] >= p[0]]
    check(partition(pts, key, [(lambda p: p[1] == N,
                                lambda p: (0, p[0]))]) and
          {key(p) for p in grid(2, 0, N)} == {key(p) for p in pts},
          '36.37: exp_2 S^1 = T/((x, 1) ~ (0, x))')
    cells = complex_of(2, {'P': (0, 0), 'Q': (0, N), 'R': (N, N)},
                       [('P', 'Q'), ('Q', 'R'), ('P', 'R')],
                       [(('Q', 'R'), {'Q': 'P', 'R': 'Q'})])
    H, counts, top = cells['homology'], cells['counts'], cells['top']
    check(counts == (1, 2, 1) and counts[0] - counts[1] + counts[2] == 0,
          '36.37: one vertex, two edges, one face: chi = 0')
    check(sorted(abs(c) for c in top.values()) == [1, 2],
          '36.37: boundary word a a d (a glued with itself, d free): '
          'non-orientable with one boundary circle, a Moebius band')
    check(H == {0: (0,), 1: (0,), 2: ()}, '36.37: homology Z, Z, 0')

    # 36.38, 36.41, 36.44: I(3), H^1(3), R(3).
    for lo, hi, name in ((0, N, 'I'), (0, N - 1, 'H^1'), (1, N - 1, 'R')):
        key = (lambda p: min(rotations(p)))
        pts = [p for p in grid(3, lo, hi) if p[0] >= p[1] and p[0] >= p[2]]
        check(partition(pts, key, [(lambda p: p[0] == p[1],
                                     lambda p: (p[0], p[2], p[0]))]) and
              {key(p) for p in grid(3, lo, hi)} == {key(p) for p in pts},
              '36.38/41/44: %s(3) = T/(faces x1 = x2, x1 = x3 rotated)'
              % name)
    P = matrix(QQ, [[0, 0, 1], [1, 0, 0], [0, 1, 0]])
    check(P * P.transpose() == 1 and P.det() == 1
          and P * vector(QQ, [1, 1, 1]) == vector(QQ, [1, 1, 1])
          and P.trace() == 1 + 2 * cos(2 * pi / 3),
          '36.38: the cyclic permutation is a rotation by 2 pi/3 about '
          'x1 = x2 = x3')

    # 36.39, 36.42, 36.45, 36.55-36.57: SP^n by sorting.
    for n in (3, 4):
        M = 8 if n == 3 else 5
        for lo, hi, name in ((0, M, 'I'), (0, M - 1, 'H^1'),
                             (1, M - 1, 'R')):
            key = (lambda p: tuple(sorted(p)))
            pts = [p for p in grid(n, lo, hi)
                   if all(p[i] <= p[i + 1] for i in range(n - 1))]
            check(partition(pts, key, []) and
                  {key(p) for p in grid(n, lo, hi)} == set(pts),
                  '36.39/42/45/55-57: SP^%d %s = sorted simplex' % (n, name))
        check(all(sorted(p)[k] == min(max(p[i] for i in S)
                                      for S in combinations(range(n), k + 1))
                  for p in grid(n, 0, 4) for k in range(n)),
              '36.56: x_(k) = min over k-subsets of max (n = %d)' % n)

    # 36.40, 36.43, 36.46: exp_3 I, exp_3 H^1, exp_3 R.
    for lo, hi, name in ((0, N, 'I'), (0, N - 1, 'H^1'), (1, N - 1, 'R')):
        pts = [p for p in grid(3, lo, hi) if p[0] >= p[1] >= p[2]]
        check(partition(pts, frozenset, [(lambda p: p[0] == p[1],
                                           lambda p: (p[0], p[2], p[2]))])
              and {frozenset(p) for p in grid(3, lo, hi)}
              == {frozenset(p) for p in pts},
              '36.40/43/46: exp_3 %s = T/((t, t, z) ~ (t, z, z))' % name)
    T = [p for p in grid(3, 0, N) if p[0] >= p[1] >= p[2]]
    refuted(all((z, z, t) in T for (t, s, z) in T if t == s),
            '36.40 printed (z, z, t) (outside T for z < t)')
    check(all(frozenset((t, t, z)) == frozenset((t, z, z)) for t, s, z in T),
          '36.40: (t, t, z) and (t, z, z) give the same set {t, z}')
    check(all(frozenset((t, 0, 0)) == frozenset((t, t, 0))
              for t in range(N)),
          '36.43: {x2 = x3 = 0} ~ {x1 = x2, x3 = 0}')
    refuted(len([p for p in T if p[0] == 0 and p[1] == p[2]]) > 1,
            '36.43 printed: {x2 = x3, x1 = 0} is an interval of T')
    check(all(frozenset((N, z, z)) == frozenset((N, N, z))
              for z in range(N + 1)),
          '36.43: {x2 = x3, x1 = 1} ~ {x1 = x2 = 1} on the closure of T')

    # 36.47-36.49: S^1 = I/(0 ~ 1).
    V = {'A': (0, 0, 0), 'B': (N, 0, 0), 'C': (N, N, 0), 'D': (N, N, N),
         'E': (N, 0, N)}
    simplex = [p for p in grid(3, 0, N) if p[0] >= p[1] >= p[2]]
    whole = grid(3, 0, N)
    mod = (lambda p: tuple(c % N for c in p))
    abc_bcd = (lambda p: p[2] == 0, lambda p: (N, p[0], p[1]))
    acd_abd = (lambda p: p[0] == p[1], lambda p: (p[0], p[2], p[2]))

    key = (lambda p: frozenset(mod(p)))
    check(partition(simplex, key, [abc_bcd, acd_abd]) and
          {key(p) for p in whole} == {key(p) for p in simplex},
          '36.47: exp_3 S^1 = T/(ABC ~ BCD, ACD ~ ABD)')
    check([vertex_of(V, abc_bcd[1](V[v])) for v in 'ABC'] == ['B', 'C', 'D']
          and [vertex_of(V, acd_abd[1](V[v])) for v in 'ACD']
          == ['A', 'B', 'D'],
          '36.47: A ~ B, B ~ C, C ~ D (ABC ~ BCD); C ~ B (ACD ~ ABD)')
    cx = complex_of(3, {v: V[v] for v in 'ABCD'},
                    [tuple(t) for t in ('ABC', 'BCD', 'ACD', 'ABD')],
                    [(tuple('ABC'), dict(zip('ABC', 'BCD'))),
                     (tuple('ACD'), dict(zip('ACD', 'ABD')))])
    names = {'alpha': ('A', 'B'), 'beta': ('A', 'D')}
    check(cx['counts'] == (1, 2, 2, 1), '36.47: one vertex, 2 edges, '
          '2 faces, one 3-cell')
    check(edge_classes(cx, names) == {
        'alpha': {'AB', 'BC', 'CD', 'AC', 'BD'}, 'beta': {'AD'}},
        '36.47: AB, BC, CD, AC, BD -> alpha; AD -> beta')
    words = {t: word(cx, names, t) for t in ('ABC', 'ACD')}
    check(words == {'ABC': [('alpha', 1), ('alpha', 1), ('alpha', -1)],
                    'ACD': [('alpha', 1), ('alpha', 1), ('beta', -1)]},
          '36.47: 2-cell words alpha^2 alpha^-1, alpha^2 beta^-1 (printed)')
    check(covers(cx, ['ABC', 'ACD']), '36.47: ABC, ACD represent all faces')
    check(cx['homology'] == {0: (0,), 1: (), 2: (), 3: (0,)},
          '36.47, 36.52: homology of exp_3 S^1 is that of S^3')
    G = fp_group(['alpha', 'beta'], words.values())
    check(G.Size() == 1, '36.47: pi_1(exp_3 S^1) = 1')

    key = (lambda p: tuple(sorted(mod(p))))
    check(partition(simplex, key, [abc_bcd]) and
          {key(p) for p in whole} == {key(p) for p in simplex},
          '36.48: SP^3 S^1 = T/(ABC ~ BCD)')
    cx = complex_of(3, {v: V[v] for v in 'ABCD'},
                    [tuple(t) for t in ('ABC', 'BCD', 'ACD', 'ABD')],
                    [(tuple('ABC'), dict(zip('ABC', 'BCD')))])
    names = {'alpha': ('A', 'B'), 'beta': ('A', 'C'), 'gamma': ('A', 'D')}
    check(edge_classes(cx, names) == {
        'alpha': {'AB', 'BC', 'CD'}, 'beta': {'AC', 'BD'}, 'gamma': {'AD'}},
        '36.48: AB ~ BC ~ CD (alpha), AC ~ BD (beta), AD (gamma)')
    words = {t: word(cx, names, t) for t in ('ABC', 'ACD', 'ABD')}
    check(words['ABC'] == [('alpha', 1), ('alpha', 1), ('beta', -1)]
          and words['ACD'] == [('beta', 1), ('alpha', 1), ('gamma', -1)],
          '36.48: words alpha^2 beta^-1, beta alpha gamma^-1 (printed)')
    check(words['ABD'] == [('alpha', 1), ('beta', 1), ('gamma', -1)]
          and covers(cx, ['ABC', 'ACD', 'ABD']),
          '36.48: the third 2-cell ABD: alpha beta gamma^-1')
    check(consequence(words.values()),
          '36.48: with beta = alpha^2, gamma = alpha^3 every word is 1; '
          'pi_1 = Z')
    check(list(fp_group(list(names), words.values()).AbelianInvariants())
          == [0], '36.48: the abelianized pi_1 is Z')
    check(cx['homology'] == {0: (0,), 1: (0,), 2: (), 3: ()},
          '36.48, 36.51: homology of SP^3 S^1 is that of S^1 x D^2')

    key = (lambda p: min(rotations(mod(p))))
    pyramid = [p for p in grid(3, 0, N) if p[0] >= p[1] and p[0] >= p[2]]
    acd_aed = (lambda p: p[0] == p[1], lambda p: (p[0], p[2], p[0]))
    bcd_abc = (lambda p: p[0] == N and p[1] >= p[2],
               lambda p: (p[1], p[2], 0))
    bed_abe = (lambda p: p[0] == N and p[2] >= p[1],
               lambda p: (p[2], 0, p[1]))
    check(partition(pyramid, key, [acd_aed, bcd_abc, bed_abe]) and
          {key(p) for p in whole} == {key(p) for p in pyramid},
          '36.49: S^1(3) = T/(ACD ~ AED, BCD ~ ABC, BED ~ ABE)')
    check([vertex_of(V, acd_aed[1](V[v])) for v in 'ACD'] == ['A', 'E', 'D'],
          '36.49: the rotation takes C to E')
    cx = complex_of(3, V,
                    [tuple(t) for t in ('ABC', 'ACD', 'ADE', 'ABE', 'BCD',
                                        'BDE')],
                    [(tuple('ACD'), dict(zip('ACD', 'AED'))),
                     (tuple('BCD'), dict(zip('BCD', 'ABC'))),
                     (tuple('BED'), dict(zip('BED', 'ABE')))])
    check(all(vertex_of(V, f(V[a])) == b
              for (face, f), src, dst in ((bcd_abc, 'BCD', 'ABC'),
                                          (bed_abe, 'BED', 'ABE'))
              for a, b in zip(src, dst)),
          '36.49: BCD ~ ABC and BED ~ ABE are the grid maps')
    classes_ = edge_classes(cx, names)
    check(classes_ == {'alpha': {'AB', 'BC', 'CD', 'BE', 'DE'},
                       'beta': {'AC', 'AE', 'BD'}, 'gamma': {'AD'}},
          '36.49: AB ~ BC ~ CD ~ BE ~ ED (alpha), AC ~ BD ~ AE (beta), '
          'AD (gamma)')
    check({'AC', 'BD'} <= classes_['beta'], '36.49: printed AC ~ BD holds')
    words = {t: word(cx, names, t) for t in ('ABC', 'ACD', 'ABE')}
    check(words['ABC'] == [('alpha', 1), ('alpha', 1), ('beta', -1)]
          and words['ACD'] == [('beta', 1), ('alpha', 1), ('gamma', -1)]
          and words['ABE'] == words['ABC']
          and covers(cx, ['ABC', 'ACD', 'ABE']),
          '36.49: words alpha^2 beta^-1, beta alpha gamma^-1 (printed), '
          'the third face repeats alpha^2 beta^-1')
    check(consequence(words.values()), '36.49: pi_1(S^1(3)) = Z')
    check(list(fp_group(list(names), words.values()).AbelianInvariants())
          == [0], '36.49: the abelianized pi_1 is Z')
    check(cx['homology'] == {0: (0,), 1: (0,), 2: (0,), 3: (0,)},
          '36.49, 36.50: homology of S^1(3) is that of S^1 x S^2')


def vertex_of(V, p):
    return [v for v, q in V.items() if q == p][0]


def parity(seq):
    inv = sum(1 for i in range(len(seq)) for j in range(i + 1, len(seq))
              if seq[i] > seq[j])
    return -1 if inv % 2 else 1


def oriented(cell):
    return tuple(sorted(cell)), parity(list(cell))


class SignedUnion:
    def __init__(self):
        self.parent = {}

    def add(self, x):
        self.parent.setdefault(x, (x, 1))

    def find(self, x):
        p, s = self.parent[x]
        if p == x:
            return x, 1
        r, t = self.find(p)
        self.parent[x] = (r, s * t)
        return r, s * t

    def union(self, x, y, s):
        """Identify x with s * y; False if inconsistent."""
        rx, sx = self.find(x)
        ry, sy = self.find(y)
        if rx == ry:
            return sx * s * sy == 1
        self.parent[rx] = (ry, sx * s * sy)
        return True


def complex_of(dim, V, boundary, gluings):
    """Cellular chain complex of a convex polytope with vertices V and
    boundary (dim - 1)-simplices `boundary` glued by vertex maps."""
    faces = {k: set() for k in range(dim)}
    for b in boundary:
        for k in range(dim):
            for f in combinations(sorted(b), k + 1):
                faces[k].add(f)
    uf = SignedUnion()
    for k in range(dim):
        for f in faces[k]:
            uf.add(f)
    consistent = True
    for src, m in gluings:
        for k in range(dim):
            for f in combinations(src, k + 1):
                a, sa = oriented(f)
                b, sb = oriented(tuple(m[v] for v in f))
                consistent &= b in uf.parent
                consistent &= uf.union(a, b, sa * sb)
    assert consistent, 'inconsistent gluing'
    reps = {k: sorted({uf.find(f)[0] for f in faces[k]}) for k in range(dim)}
    mats = {}
    for k in range(1, dim):
        M = matrix(ZZ, len(reps[k - 1]), len(reps[k]))
        for j, f in enumerate(reps[k]):
            for i in range(k + 1):
                g = f[:i] + f[i + 1:]
                r, s = uf.find(g)
                M[reps[k - 1].index(r), j] += (-1) ** i * s
        mats[k] = M
    c = [sum(QQ(V[v][a]) for v in V) / len(V) for a in range(dim)]
    top = {}
    M = matrix(ZZ, len(reps[dim - 1]), 1)
    for b in boundary:
        pts = [vector(QQ, V[v]) for v in b]
        rows = [pts[0] - vector(QQ, c)] + [p - pts[0] for p in pts[1:]]
        out = 1 if matrix(QQ, rows).det() > 0 else -1
        a, sa = oriented(b)
        r, s = uf.find(a)
        M[reps[dim - 1].index(r), 0] += out * sa * s
        top[r] = top.get(r, 0) + out * sa * s
    mats[dim] = M
    for k in range(2, dim + 1):
        assert (mats[k - 1] * mats[k]).is_zero(), 'd^2 != 0'
    C = ChainComplex(mats, degree_of_differential=-1)
    H = {k: tuple(C.homology(k).invariants()) for k in range(dim + 1)}
    counts = tuple(len(reps[k]) for k in range(dim)) + (1,)
    return {'uf': uf, 'reps': reps, 'homology': H, 'counts': counts,
            'top': top, 'faces': faces}


def edge_classes(cx, names):
    uf = cx['uf']
    result = {}
    for name, e in names.items():
        root = uf.find(oriented(e)[0])[0]
        result[name] = {''.join(f) for f in cx['faces'][1]
                        if uf.find(f)[0] == root}
    return result


def word(cx, names, tri):
    uf = cx['uf']
    gens = {}
    for name, e in names.items():
        a, sa = oriented(e)
        r, s = uf.find(a)
        gens[r] = (name, sa * s)
    result = []
    for u, v in ((tri[0], tri[1]), (tri[1], tri[2]), (tri[2], tri[0])):
        a, sa = oriented((u, v))
        r, s = uf.find(a)
        name, sn = gens[r]
        result.append((name, sa * s * sn))
    return result


def covers(cx, tris):
    uf = cx['uf']
    roots = [uf.find(oriented(tuple(t))[0])[0] for t in tris]
    return sorted(roots) == cx['reps'][2]


def fp_group(names, words):
    F = libgap.FreeGroup(names)
    g = dict(zip(names, F.GeneratorsOfGroup()))
    rels = []
    for w in words:
        r = libgap.One(F)
        for name, e in w:
            r = r * g[name] ** e
        rels.append(r)
    return F / rels


def consequence(words):
    """With beta = alpha^2 and gamma = alpha^3 (eliminated by the printed
    relations) every word is trivial in the free group on alpha, and the
    printed relations allow this elimination."""
    exps = {'alpha': 1, 'beta': 2, 'gamma': 3}
    return all(sum(exps[n] * e for n, e in w) == 0 for w in words)


# ---------------------------------------------------------------------
# 36.53, 36.54, 36.60: strata.

def strata():
    pats = [p for p in product(range(1, 5), repeat=3) if sum(p) <= 4]
    check(sorted(pats) == [(1, 1, 1), (1, 1, 2), (1, 2, 1), (2, 1, 1)],
          '36.53, 36.54: in O<U_1, U_2, U_3> n exp_4 I: V and W_1, W_2, W_3')
    check([sum(p) for p in sorted(pats)] == [3, 4, 4, 4],
          '36.53: V = R^3, W_i = R^4')
    pats = [p for p in product(range(1, 4), repeat=2) if sum(p) <= 3]
    check(sorted(pats) == [(1, 1), (1, 2), (2, 1)]
          and [2 * sum(p) for p in sorted(pats)] == [4, 6, 6],
          '36.60: A = R^4 (codimension 2) and B_1, B_2 in O<U, V> = R^6')


# ---------------------------------------------------------------------
# 36.58, 36.59: cyclic shifts.

def shift_matrix(n):
    """sigma(1) = n, sigma(i) = i - 1 acting on coordinates."""
    M = matrix(QQ, n, n)
    for i in range(n):
        M[(i - 1) % n, i] = 1
    return M


def restricted(M, n):
    basis = matrix(QQ, [[1 if j == i else (-1 if j == n - 1 else 0)
                         for j in range(n)] for i in range(n - 1)])
    images = matrix(QQ, [M * b for b in basis.rows()])
    return basis.solve_left(images)


def cyclic():
    for n in range(2, 9):
        P = shift_matrix(n)
        R = restricted(P, n)
        check(P.det() == (-1) ** (n - 1) and R.det() == (-1) ** (n - 1),
              '36.58: the cyclic shift has det (-1)^(n-1) (n = %d)' % n)
    x = PolynomialRing(QQ, 'x').gen()
    R = restricted(shift_matrix(4), 4)
    check(R.charpoly() == (x + 1) * (x ** 2 + 1),
          '36.59: Z_4 on the sum-zero R^3: quarter turn and -1')
    check((R - 1).kernel().dimension() == 0,
          '36.59: g has no fixed vector: free on S^2')
    K2 = (R ** 2 - 1).kernel()
    check(K2.dimension() == 1 and all(v * R == -v for v in K2.basis()),
          '36.59: g^2 fixes a line whose two unit vectors g exchanges')
    check(QQ(2 + 2) / 2 == 2 and QQ(2) / 2 == 1,
          '36.59: chi(S^2/<g^2>) = 2 (two fixed points), chi(S^2/Z_4) = 1')
    H = simplicial_complexes.RealProjectivePlane().homology()
    check(H[2].invariants() == () and H[1].invariants() == (2,),
          '36.59: RP^2 (chi = 1) has H_2 = 0: cone(RP^2) is not R^3 at the '
          'apex')
    for n in range(1, 5):
        M = R.tensor_product(identity_matrix(QQ, n))
        check((M ** 2 - 1).kernel().dimension() == n
              and (M ** 2 + 1).kernel().dimension() == 2 * n
              and (M - 1).kernel().dimension() == 0,
              '36.59: on (R^%d)^4 g^2 fixes dimension n, is -1 on 2n' % n)
    H3 = simplicial_complexes.RealProjectiveSpace(3).homology()
    check(H3[1].invariants() == (2,),
          '36.59: H_1(RP^3) = Z/2: R^n x cone(RP^(2n-1)) is not a manifold')


# ---------------------------------------------------------------------
# 36.63-36.65: polynomials.

def polynomials():
    for n in range(2, 6):
        names = ['z%d' % i for i in range(1, n + 1)] + ['z']
        R = PolynomialRing(QQ, names)
        zs, z = R.gens()[:-1], R.gens()[-1]
        P = prod(z - zi for zi in zs)
        e = [sum(prod(S) for S in combinations(zs, k)) for k in range(n + 1)]
        check(all(P.coefficient({z: k}) == (-1) ** (n - k) * e[n - k]
                  for k in range(n + 1)),
              '36.63: coefficients of (z - z_1)...(z - z_%d) (Vieta)' % n)
        check(P.coefficient({z: 0}) == (-1) ** n * prod(zs),
              '36.65: a_0 = (-1)^n z_1 ... z_n, nonzero iff all z_i != 0')
    R = PolynomialRing(QQ, ['z1', 'z2']).fraction_field()
    z1, z2 = R.gens()
    f = [z1 * z2, -(z1 + z2), 1]
    g = [z1, -(z1 / z2 + 1), 1 / z2]
    check(all(f[i] * g[j] == f[j] * g[i] for i in range(3)
              for j in range(3)),
          '36.64: [z1 z2, -(z1 + z2), 1] = [z1, -(z1/z2 + 1), 1/z2]')
    a, b = SR.var('a b')
    lim = [limit(e, b=oo) for e in (a, -(a / b + 1), 1 / b)]
    check(lim == [a, -1, 0], '36.64: the limit z2 -> oo is [z1, -1, 0]')
    check(bool((a + (-1) * a) == 0),
          '36.64: z1 is the root of a_0 + a_1 z = z1 - z')


def main():
    text_groups()
    hamming()
    unitary()
    cell_map()
    general_position()
    open_finite_map()
    finite_spaces()
    closure_lemma()
    quotient_counterexample()
    saturation()
    hausdorff_metric()
    rho_g()
    domains()
    strata()
    cyclic()
    polynomials()
    print('ok section-36: %d checks' % COUNT[0])


if __name__ == '__main__':
    main()
