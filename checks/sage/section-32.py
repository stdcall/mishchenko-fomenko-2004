r"""Exact checks of Section 32 "Homotopy theory" (Sage, GAP via libgap).

Run: sage -python checks/sage/section-32.py (plain asserts; do not use -O).
The last line of the output is "ok section-32: N checks".

Book: A. S. Mishchenko, Yu. P. Solov'ev, A. T. Fomenko, Sbornik zadach po
differentsial'noi geometrii i topologii, 2nd ed., Fizmatlit, Moscow, 2004,
Section 32 (problems 32.1-32.131, pp. 208-219; answers pp. 373-384).  Pages
are the printed pages.  The expected values are the book's: groups,
relators, words and formulas written below as literals read off the
printed page; our Typst source is not parsed.  Where the book is wrong,
the printed reading is kept as a refuted check (function `refuted`: the
printed reading must fail) next to the corrected one.

Method.  Groups given by presentations are handled in GAP through libgap
(free groups, finitely presented groups, homomorphisms by images of
generators, which GAP returns only when every relator goes to 1, abelian
invariants, Tietze simplification); no GAP package is used.  An
isomorphism of two presentations is proved by explicit words: both
composites are the identity on generators in the free groups, and the
image of every relator is written as an explicit conjugate of a relator.
Spaces are modelled by finite simplicial complexes in Sage (homology,
relative homology, cohomology rings over QQ, fundamental groups).  Values
of homotopy groups that no finite computation gives (pi_3(S^2) = Z,
pi_k(S^1) = 0 for k >= 2, the suspension and excision theorems) are taken
from T. tom Dieck, Algebraic Topology, EMS, 2008 (Theorems 6.4.1, 6.4.6,
6.4.7, Example 6.4.8) and D. Husemoller, Fibre Bundles, 3rd ed., GTM 20,
Springer, 1994 (Ch. 8, Sec. 12); the script checks the printed ranges and
the arithmetic of the exact sequences against them.

What is checked:

  * 32.25 (answer p. 373 "Бутылка Клейна"): the closure of x^2 + y^2 -
    z^2 = 1 in RP^3 is the quadric x^2 + y^2 - z^2 - w^2 = 0; the
    substitution x = (X0 + X3)/2, y = (X1 - X2)/2, z = (X0 - X3)/2,
    w = (X1 + X2)/2 (invertible) turns it into X0 X3 - X1 X2 = 0, the
    image of the Segre map RP^1 x RP^1 -> RP^3 (every point of it is the
    rank 1 matrix (X0 X1; X2 X3) = column times row); RP^1 x RP^1 has
    H_1 = Z^2, the Klein bottle Z + Z_2: the printed answer is refuted,
    the answer is the torus.  The two ends of the hyperboloid meet the
    circle at infinity x^2 + y^2 = z^2 glued by the rotation by pi
    (det +1), not by a reflection.
  * 32.43 (answer p. 375, Рис. 172): the cell complex of Рис. 172 в) (one
    vertex, loops a, b and the boundary A, one 2-cell A^-1 a^3 b^(+-2)):
    its group is free on a, b (Tietze), abelian invariants [0, 0]; the
    homomorphism a -> t, b -> t^(-+1), A -> t to pi_1(boundary) = <t>
    exists and is the identity on A (the retraction); a deformation
    retraction would make the group Z (refuted).  Independently, a
    triangulation of the problem's space (the Moebius band M_2 and the
    triple band M_3 of the problem, glued along a boundary edge): the
    boundary is one circle, H_1(X) = Z^2, pi_1(X) free of rank 2,
    H_1(X, boundary X) = Z is torsion-free (the boundary class is
    primitive, so a retraction exists); for M_2 u M_2 and M_3 u M_3 it is
    Z + Z_2 and Z + Z_3 (no retraction), and H_1(M_k, boundary) = Z_k.
  * 32.44 (answer p. 376): S^k x S^(n-k) (1 <= k <= n - 1, n <= 4) has
    integral cohomology in degrees 0, k, n - k, n only and H^n = Z =
    H^n(S^n), as the four-cell structure of the answer gives.
  * 32.53 a) (p. 213): the ring H^*(T^3; QQ) has a nonzero triple product
    of degree 1 classes, so by 32.57 Cat(T^3) >= 3, while the join of any
    two spaces is covered by two closed sets contractible in it, so
    Cat(join) <= 2: the printed equality Cat(join(X, Y)) =
    min(Cat X, Cat Y) is refuted for X = Y = T^3; T^2 (cup length 2)
    would not refute it.
  * 32.60 (answer pp. 377-378): the covering of the answer with k + 1
    sheets: for every reduced word of length k <= 8 in F_2 and k <= 6 in
    F_3 the prescribed sheet moves of the generators form a partial
    injection (so they extend to permutations, i.e. a covering of the
    bouquet), and the lift of the word starting on the lowest sheet ends
    on the top sheet; for words of length <= 4 the same permutations,
    given to GAP as a homomorphism F -> S_(k+1), move the point 1 to
    k + 1.  For a nonreduced word (a a^-1) the moves conflict.
  * 32.63 (answer pp. 379-380): the Wirtinger relators v_1# = x^-1 y z
    y^-1, v_2# = y^-1 z x z^-1, v_3# = z^-1 x y x^-1; the substitution
    z = x y x^-1 gives x = y x y x^-1 y^-1 and y = x y x y^-1 x^-1 (the
    logged correction C228; the printed "y = xyx" gives a group of order
    2, refuted), each equivalent to xyx = yxy; theta: x -> (12),
    y -> (23) is a homomorphism onto the nonabelian S_3, so G is not Z.
    The Seifert-van Kampen statement with D = K' n K'' disconnected
    (printed "не связно") is refuted by the book's own example of 32.65:
    the 4-cycle S^1 = (0 1 2) u (2 3 0), D = {0, 2}, pi_1 = Z while both
    parts are simply connected.
  * 32.64 (answer pp. 380-381): <A, B | A^2 = B^3> is isomorphic to
    <x, y | xyx = yxy> by A = xyx, B = xy, x = B^-1 A, y = A^-1 B^2
    (the check left to the reader); the torus knot groups
    <A, B | A^m = B^n> have abelianization Z exactly when gcd(m, n) = 1
    (2 <= m, n <= 7).
  * 32.65 (answer p. 382): the example Z = Y = I, W = S^0, X = S^1,
    pi_1(X) = Z, pi_1(Z) = pi_1(Y) = e.
  * 32.86 (p. 216, answer p. 382): for n = 1 the printed isomorphism
    fails: pi_1(S^1 v S^1) is free of rank 2, nonabelian, not Z + Z
    (refuted); the answer's range n < p + q - 1 with p = q = n holds
    exactly for n >= 2; the wedge of k copies of S^n (n = 2, 3, k <= 3)
    is simply connected with H_n = Z^k, hence pi_n = Z^k by Hurewicz.
  * 32.88 (answer pp. 382-383): the printed excision range (isomorphism
    for m < 2n, epimorphism for m = 2n) is that of the Blakers-Massey
    theorem with p = q = n + 1.
  * 32.90 (p. 216): pi_1(RP^n) = Z_2 for n = 2, 3, and Z for n = 1.
  * 32.92 (p. 216): pi_1(CP^2) = 1, H_2(CP^2) = Z = pi_2(CP^2); S^5 is
    simply connected with H_2 = 0, so pi_2(S^5) = 0 and the printed
    "pi_k(CP^n) = pi_k(S^(2n+1)), k >= 2" fails at k = 2 (refuted; the
    logged correction C213, k >= 3); the exact sequence of S^1 -> S^(2n+1)
    -> CP^n gives the isomorphism exactly for k >= 3.
  * 32.94 (answer pp. 383-384): pi_1(S^1 x S^1) is abelian with
    invariants [0, 0] = pi_1(S^1) + pi_1(S^1).
  * 32.96 (answer p. 384): the printed range of the suspension theorem
    (epimorphism for i <= 2n - 2, isomorphism for i < 2n - 2) is that of
    tom Dieck 6.4.6; by it pi_1(S^1) -> pi_2(S^2) is only an epimorphism
    (the printed "являются изоморфизмами" does not follow from the
    theorem; it is true by 6.4.7), pi_2(S^2) -> pi_3(S^3) an isomorphism;
    the Hopf sequence gives pi_i(S^3) = pi_i(S^2) for i >= 3.
  * 32.97 (p. 216-217): the map (a, b) -> (x -> a x b^-1) of pairs of
    unit quaternions is orthogonal of determinant 1, its kernel is
    {(1, 1), (-1, -1)}, its differential (u, v) -> (x -> ux - xv) has rank
    6 = dim SO(4): S^3 x S^3 -> SO(4) is a double covering, so
    pi_3(SO(4)) = pi_3(S^3) + pi_3(S^3) = Z + Z; the printed "Z" is
    refuted.  Conjugation q -> (x -> q x q^-1) on the imaginary quaternions
    is orthogonal of determinant 1 with kernel +-1, SO(3) = RP^3, and
    pi_1(RP^3) = Z_2 (32.97 a).

Not checked: 32.1-32.24, 32.26-32.42, 32.45-32.52, 32.54-32.59,
32.61, 32.62, 32.66-32.85, 32.87, 32.89, 32.91, 32.93, 32.95, 32.98-32.131
(proofs and constructions; most have no printed answer).  The answers to
32.3, 32.32, 32.34, 32.36, 32.56-32.59, 32.61, 32.62, 32.85, 32.89,
32.93 are proofs without a computable result.

What these checks do NOT establish.  The homotopy groups of spheres used
(pi_3(S^2) = Z, pi_k(S^1) = 0) and the suspension and excision theorems
are quoted, not computed.  The triangulated model of 32.43 is one
triangulation of the space of the problem; that a primitive boundary
class gives a retraction uses that X is homotopy equivalent to a graph
([X, S^1] = H^1(X; Z)) and homotopy extension, which are not computed.
The covering check of 32.60 is exhaustive only for the listed lengths.
The bound Cat(join) <= 2 is the two-cone argument, not a computation.
Nothing here compares our text with the printed book.
"""
from itertools import combinations

from sage.all import (
    QQ, ZZ, PolynomialRing, SimplicialComplex, gcd, identity_matrix, prod,
    libgap, matrix, simplicial_complexes, simplicial_sets,
)
from sage.libs.gap.element import GapElement

COUNT = [0]


def check(condition, label):
    """The book's statement (or our corrected reading) holds."""
    assert bool(condition), label
    COUNT[0] += 1


def refuted(condition, label):
    """The printed reading must fail: it is kept as a refuted check."""
    assert not bool(condition), 'printed reading unexpectedly holds: ' + label
    COUNT[0] += 1


FAIL = libgap.eval('fail')


def is_hom(G, H, images):
    """GroupHomomorphismByImages returns fail unless every relator of G
    goes to 1."""
    hom = libgap.GroupHomomorphismByImages(
        G, H, libgap.GeneratorsOfGroup(G), images)
    return hom != FAIL, hom


def homology_rank_torsion(group):
    """(rank, torsion list) of a finitely generated abelian group given by
    Sage's homology."""
    inv = list(group.invariants())
    return inv.count(0), sorted(d for d in inv if d != 0)


def fp_invariants(G):
    """Abelian invariants of a Sage finitely presented group."""
    return sorted(int(d) for d in G.abelian_invariants())


def cyclic_conjugate(u, v):
    """Two cyclically reduced words (letter lists, -i the inverse of i)
    are conjugate in a free group iff one is a cyclic rotation of the
    other."""
    def reduced(w):
        w = list(w)
        while len(w) >= 2 and w[0] == -w[-1]:
            w = w[1:-1]
        return w
    u, v = reduced(u), reduced(v)
    return len(u) == len(v) and any(u[i:] + u[:i] == v
                                    for i in range(max(len(u), 1)))


def simply_connected(K):
    """pi_1(K) as computed by Sage has no generators (for a graph Sage
    returns a GAP free group, otherwise a finitely presented group)."""
    G = K.fundamental_group()
    g = G if isinstance(G, GapElement) else G.gap()
    return int(libgap.Length(libgap.GeneratorsOfGroup(g))) == 0


# ---------------------------------------------------------------------
# 32.25: the closed hyperboloid in RP^3.

def problem_32_25():
    R = PolynomialRing(QQ, 'X0,X1,X2,X3,s0,s1,t0,t1')
    X0, X1, X2, X3, s0, s1, t0, t1 = R.gens()
    x, y = (X0 + X3) / 2, (X1 - X2) / 2
    z, w = (X0 - X3) / 2, (X1 + X2) / 2
    check(x ** 2 + y ** 2 - z ** 2 - w ** 2 == X0 * X3 - X1 * X2,
          '32.25: x^2 + y^2 - z^2 - w^2 = X0 X3 - X1 X2')
    change = matrix(QQ, [[1, 0, 0, 1], [0, 1, -1, 0], [1, 0, 0, -1],
                         [0, 1, 1, 0]]) / 2
    check(change.det() != 0, '32.25: the substitution is invertible')
    seg = [s0 * t0, s0 * t1, s1 * t0, s1 * t1]
    check(seg[0] * seg[3] - seg[1] * seg[2] == 0,
          '32.25: the Segre image lies on X0 X3 = X1 X2')
    M = matrix(R, [[X0, X1], [X2, X3]])
    check(M.det() == X0 * X3 - X1 * X2,
          '32.25: the quadric is det (X0 X1; X2 X3) = 0 (rank 1 matrices)')
    check(matrix(R, [[s0], [s1]]) * matrix(R, [[t0, t1]])
          == matrix(R, [[seg[0], seg[1]], [seg[2], seg[3]]]),
          '32.25: a rank 1 matrix is column times row: Segre is onto')
    # w = 1 is the affine hyperboloid; w = 0 the circle x^2 + y^2 = z^2.
    S = PolynomialRing(QQ, 'x,y,z,w')
    xs, ys, zs, ws = S.gens()
    Q = xs ** 2 + ys ** 2 - zs ** 2 - ws ** 2
    check(Q.subs(w=1) == xs ** 2 + ys ** 2 - zs ** 2 - 1,
          '32.25: the chart w = 1 is the hyperboloid of the problem')
    check(Q.subs(w=0)(1, 0, 1, 0) == 0 and Q.subs(w=0)(0, 1, -1, 0) == 0,
          '32.25: the points at infinity form the circle x^2 + y^2 = z^2')
    # The end (cos t, sin t, -1, 0) equals (cos(t + pi), sin(t + pi), 1, 0)
    # up to sign: the ends are glued by the rotation by pi (det +1).
    rot_pi = matrix(QQ, [[-1, 0], [0, -1]])
    check(rot_pi.det() == 1,
          '32.25: the two ends meet at infinity through a rotation')
    S1 = simplicial_complexes.Sphere(1)
    P1P1 = S1.product(S1, rename_vertices=True)
    KB = simplicial_complexes.KleinBottle()
    check(homology_rank_torsion(P1P1.homology(1)) == (2, []),
          '32.25: H_1(RP^1 x RP^1) = Z^2 (the torus)')
    refuted(homology_rank_torsion(P1P1.homology(1))
            == homology_rank_torsion(KB.homology(1)),
            '32.25: answer "Бутылка Клейна" (H_1(K) = Z + Z_2)')


# ---------------------------------------------------------------------
# 32.43: the boundary of M_2 u M_3 is a retract, not a deformation
# retract.

def band(k, tag):
    """T_k x [0, 1] with T_k x 0 and T_k x 1 identified after the cyclic
    turn of the k legs of the star T_k (k = 2: the Moebius band M_2,
    k = 3: the triple band M_3 of the problem); three layers."""
    def c(j):
        return '%s_c%d' % (tag, j % 3)

    def p(i, j):
        if j == 3:
            return '%s_p%d_0' % (tag, (i + 1) % k)
        return '%s_p%d_%d' % (tag, i % k, j)
    F = []
    for j in range(3):
        for i in range(k):
            F.append((c(j), p(i, j), p(i, j + 1)))
            F.append((c(j), c(j + 1), p(i, j + 1)))
    return F


def boundary_edges(F):
    """Edges lying in exactly one triangle."""
    cnt = {}
    for f in F:
        for e in combinations(sorted(f), 2):
            cnt[e] = cnt.get(e, 0) + 1
    return [e for e, m in cnt.items() if m == 1]


def glue(F1, F2):
    """Identify a boundary edge of F1 with a boundary edge of F2."""
    (u1, v1), (u2, v2) = boundary_edges(F1)[0], boundary_edges(F2)[0]
    ren = {u1: u2, v1: v2}
    return [tuple(ren.get(x, x) for x in f) for f in F1] + list(F2)


def problem_32_43():
    Fr = libgap.FreeGroup(['a', 'b', 'A'])
    a, b, A = Fr.GeneratorsOfGroup()
    T = libgap.FreeGroup(['t'])
    t, = T.GeneratorsOfGroup()
    for eps in (1, -1):
        G = libgap.FactorGroupFpGroupByRels(
            Fr, [A ** -1 * a ** 3 * b ** (2 * eps)])
        H = libgap.SimplifiedFpGroup(G)
        check(len(H.GeneratorsOfGroup()) == 2
              and len(H.RelatorsOfFpGroup()) == 0,
              '32.43, Рис. 172: pi_1(X) is free of rank 2 (eps = %d)' % eps)
        check(list(libgap.AbelianInvariants(G)) == [0, 0],
              '32.43: H_1(X) = Z^2 (eps = %d)' % eps)
        ok, hom = is_hom(G, T, [t, t ** (-eps), t])
        check(ok and libgap.Image(hom, G.GeneratorsOfGroup()[2]) == t,
              '32.43: a -> t, b -> t^%d, A -> t is a retraction' % (-eps))
        refuted(list(libgap.AbelianInvariants(G)) == [0],
                '32.43: the boundary A as a deformation retract (pi_1 = Z)')
    # A triangulation of the space of the problem.
    for k in (2, 3):
        F = band(k, 'M')
        X = SimplicialComplex(F)
        B = SimplicialComplex(boundary_edges(F))
        check(homology_rank_torsion(X.homology(1)) == (1, [])
              and homology_rank_torsion(B.homology(1)) == (1, [])
              and homology_rank_torsion(X.homology(1, subcomplex=B))
              == (0, [k]),
              '32.43: M_%d is a band whose boundary circle wraps %d times'
              % (k, k))
    for k1, k2, torsion in ((2, 3, []), (2, 2, [2]), (3, 3, [3])):
        F = glue(band(k1, 'P'), band(k2, 'Q'))
        X = SimplicialComplex(F)
        be = boundary_edges(F)
        B = SimplicialComplex(be)
        degrees = {}
        for e in be:
            for v in e:
                degrees[v] = degrees.get(v, 0) + 1
        check(set(degrees.values()) == {2}
              and homology_rank_torsion(B.homology(0)) == (0, [])
              and homology_rank_torsion(B.homology(1)) == (1, []),
              '32.43: the boundary of M_%d u M_%d is one circle' % (k1, k2))
        pi1 = X.fundamental_group()
        check(len(pi1.gens()) == 2 and len(pi1.relations()) == 0
              and homology_rank_torsion(X.homology(1)) == (2, []),
              '32.43: pi_1(M_%d u M_%d) is free of rank 2' % (k1, k2))
        rel = homology_rank_torsion(X.homology(1, subcomplex=B))
        check(rel == (1, torsion),
              '32.43: H_1(X, boundary) = Z + %s for M_%d u M_%d'
              % (torsion, k1, k2))
    # For M_2 u M_3 the cokernel is torsion-free: a retraction exists;
    # for M_2 u M_2 and M_3 u M_3 it is not, and no retraction exists.


# ---------------------------------------------------------------------
# 32.44: maps S^k x S^(n-k) -> S^n.

def problem_32_44():
    for n in range(2, 5):
        for k in range(1, n):
            Sk = simplicial_complexes.Sphere(k)
            Snk = simplicial_complexes.Sphere(n - k)
            P = Sk.product(Snk, rename_vertices=True)
            Sn = simplicial_complexes.Sphere(n)
            H = P.cohomology(base_ring=ZZ, reduced=False)
            degrees = sorted(d for d in H if len(H[d].invariants()) > 0)
            expected = sorted({0, k, n - k, n})
            check(degrees == expected
                  and homology_rank_torsion(H[n]) == (1, [])
                  and homology_rank_torsion(Sn.cohomology(n)) == (1, []),
                  '32.44: H^*(S^%d x S^%d) in degrees %s, H^%d = Z = H^n(S^n)'
                  % (k, n - k, expected, n))


# ---------------------------------------------------------------------
# 32.53 a): Cat of a join.

def problem_32_53():
    S1 = simplicial_complexes.Sphere(1)
    T2 = S1.product(S1, rename_vertices=True)
    T3 = T2.product(S1, rename_vertices=True)
    T2.set_immutable()
    T3.set_immutable()

    def cup_length(K, top):
        H = K.cohomology_ring(QQ)
        basis = list(H.basis(1))
        best = 0
        for r in range(1, top + 1):
            for combo in combinations(basis, r):
                prod_ = combo[0]
                for c in combo[1:]:
                    prod_ = prod_ * c
                if prod_ != 0:
                    best = r
        return best

    l2, l3 = cup_length(T2, 2), cup_length(T3, 3)
    check(l2 == 2 and l3 == 3, '32.53: cup lengths of T^2, T^3 are 2, 3')
    # 32.57: Cat(M) >= l(M; Z); a join is covered by two closed sets, each
    # contractible in it (the halves t <= 1/2, t >= 1/2 deform into the
    # cones), so Cat(join) <= 2.
    cat_join_bound = 2
    refuted(min(l3, l3) <= cat_join_bound,
            '32.53 a): Cat(join(T^3, T^3)) = min(Cat T^3, Cat T^3)')
    check(min(l2, l2) <= cat_join_bound,
          '32.53 a): T^2 is no counterexample with the bound of 32.57')


# ---------------------------------------------------------------------
# 32.60: the covering with k + 1 sheets.

def reduced_words(r, length):
    """Reduced words of the given length in F_r: lists of (generator,
    sign)."""
    letters = [(g, s) for g in range(r) for s in (1, -1)]
    words = [[]]
    for _ in range(length):
        words = [w + [l] for w in words for l in letters
                 if not w or w[-1] != (l[0], -l[1])]
    return words


def sheet_moves(word, r):
    """The answer's construction: letter number i (sign e) of the word
    joins sheet i to sheet i + 1, so the generator moves i -> i + 1
    (e = 1) or i + 1 -> i (e = -1).  Returns the partial maps of the r
    generators, or None if two moves of one generator conflict."""
    moves = [dict() for _ in range(r)]
    for i, (g, e) in enumerate(word):
        src, dst = (i, i + 1) if e == 1 else (i + 1, i)
        m = moves[g]
        if src in m and m[src] != dst:
            return None
        if dst in m.values() and m.get(src) != dst:
            return None
        m[src] = dst
    return moves


def complete(m, n):
    """Extend a partial injection of {0, ..., n - 1} to a permutation."""
    free_src = [i for i in range(n) if i not in m]
    free_dst = [i for i in range(n) if i not in m.values()]
    full = dict(m)
    full.update(zip(free_src, free_dst))
    return full


def problem_32_60():
    for r, top in ((2, 8), (3, 6)):
        total = 0
        for k in range(1, top + 1):
            for word in reduced_words(r, k):
                moves = sheet_moves(word, r)
                assert moves is not None, ('32.60: conflict', word)
                perms = [complete(m, k + 1) for m in moves]
                inv = [{v: u for u, v in p.items()} for p in perms]
                s = 0
                for g, e in word:
                    s = perms[g][s] if e == 1 else inv[g][s]
                assert s == k, ('32.60: lift does not end on top', word)
                total += 1
        check(total == sum(2 * r * (2 * r - 1) ** (k - 1)
                           for k in range(1, top + 1)),
              '32.60: all %d reduced words of length <= %d in F_%d lift '
              'to non-closed paths' % (total, top, r))
    check(sheet_moves([(0, 1), (0, -1)], 2) is None,
          '32.60: for a a^-1 the moves of a conflict')
    # The same permutations through GAP for words of length <= 4.
    Fr = libgap.FreeGroup(2)
    gens = list(Fr.GeneratorsOfGroup())
    count = 0
    for k in range(1, 5):
        Sk = libgap.SymmetricGroup(k + 1)
        for word in reduced_words(2, k):
            moves = sheet_moves(word, 2)
            perms = [libgap.PermList([complete(m, k + 1)[i] + 1
                                      for i in range(k + 1)])
                     for m in moves]
            hom = libgap.GroupHomomorphismByImages(Fr, Sk, gens, perms)
            w = libgap.One(Fr)
            for g, e in word:
                w = w * gens[g] ** e
            img = libgap.Image(hom, w)
            # GAP acts on the right: 1^(w) is the end of the lift of w.
            assert libgap.OnPoints(1, img) == k + 1, word
            count += 1
    check(count == 4 + 12 + 36 + 108,
          '32.60: GAP confirms the lifts for %d words' % count)


# ---------------------------------------------------------------------
# 32.63, 32.64, 32.65: the trefoil group.

def problem_32_63_65():
    F3 = libgap.FreeGroup(['x', 'y', 'z'])
    x, y, z = F3.GeneratorsOfGroup()
    v1, v2, v3 = (x ** -1 * y * z * y ** -1, y ** -1 * z * x * z ** -1,
                  z ** -1 * x * y * x ** -1)
    F2 = libgap.FreeGroup(['x', 'y'])
    X, Y = F2.GeneratorsOfGroup()
    sub = libgap.GroupHomomorphismByImages(
        F3, F2, [x, y, z], [X, Y, X * Y * X ** -1])
    # v_i# = 1 means x = yzy^-1, y = zxz^-1, z = xyx^-1.
    check(libgap.Image(sub, v3) == libgap.One(F2),
          '32.63: z = xyx^-1 is the third relation')
    r1 = libgap.Image(sub, v1)
    r2 = libgap.Image(sub, v2)
    check(r1 == X ** -1 * (Y * X * Y * X ** -1 * Y ** -1),
          '32.63: x = yxyx^-1y^-1 after the substitution')
    check(r2 == Y ** -1 * (X * Y * X * Y ** -1 * X ** -1),
          '32.63: y = xyxy^-1x^-1 after the substitution (C228)')
    braid = X * Y * X * (Y * X * Y) ** -1   # xyx = yxy
    check(r1 == X ** -1 * braid ** -1 * X,
          '32.63: x^-1 (yxyx^-1y^-1) = x^-1 ((xyx)(yxy)^-1)^-1 x')
    check(r2 == Y ** -1 * braid * Y,
          '32.63: y^-1 (xyxy^-1x^-1) = y^-1 (xyx)(yxy)^-1 y')
    G = libgap.FactorGroupFpGroupByRels(F2, [braid])
    Gw = libgap.FactorGroupFpGroupByRels(F3, [v1, v2, v3])
    S3 = libgap.SymmetricGroup(3)
    p12, p23 = libgap.eval('(1,2)'), libgap.eval('(2,3)')
    ok, theta = is_hom(G, S3, [p12, p23])
    check(ok and libgap.Size(libgap.Image(theta)) == 6
          and not libgap.IsAbelian(libgap.Image(theta)),
          '32.63: theta: x -> (12), y -> (23) maps G onto S_3: G is not Z')
    ok, _ = is_hom(Gw, S3, [p12, p23, p12 * p23 * p12 ** -1])
    check(ok, '32.63: the Wirtinger presentation maps onto S_3 as well')
    check(list(libgap.AbelianInvariants(G)) == [0]
          and list(libgap.AbelianInvariants(Gw)) == [0],
          '32.63: both presentations have abelianization Z')
    printed = libgap.FactorGroupFpGroupByRels(
        F2, [r1, Y ** -1 * (X * Y * X)])
    refuted(is_hom(printed, S3, [p12, p23])[0],
            '32.63: the printed (x, y; x = yxyx^-1y^-1, y = xyx)')
    check(libgap.Size(printed) == 2,
          '32.63: the printed presentation defines Z_2')
    # 32.64: <A, B | A^2 = B^3> and <x, y | xyx = yxy>.
    FAB = libgap.FreeGroup(['A', 'B'])
    A, B = FAB.GeneratorsOfGroup()
    phi = libgap.GroupHomomorphismByImages(
        FAB, F2, [A, B], [X * Y * X, X * Y])
    psi = libgap.GroupHomomorphismByImages(
        F2, FAB, [X, Y], [B ** -1 * A, A ** -1 * B ** 2])
    check(libgap.Image(psi, libgap.Image(phi, A)) == A
          and libgap.Image(psi, libgap.Image(phi, B)) == B
          and libgap.Image(phi, libgap.Image(psi, X)) == X
          and libgap.Image(phi, libgap.Image(psi, Y)) == Y,
          '32.64: A = xyx, B = xy and x = B^-1 A, y = A^-1 B^2 are inverse')
    torus = A ** 2 * B ** -3
    c = X * Y * X
    check(libgap.Image(phi, torus) == c * braid * c ** -1,
          '32.64: phi(A^2 B^-3) = (xyx) (xyx)(yxy)^-1 (xyx)^-1')
    check(libgap.Image(psi, braid)
          == A * (B ** -3 * A ** 2) * A ** -1
          and B ** -3 * A ** 2 == A ** -2 * torus * A ** 2,
          '32.64: psi((xyx)(yxy)^-1) = A A^-2 (A^2 B^-3) A^2 A^-1')
    for m in range(2, 8):
        for n in range(2, 8):
            Gmn = libgap.FactorGroupFpGroupByRels(
                FAB, [A ** m * B ** -n])
            inv = sorted(int(d) for d in libgap.AbelianInvariants(Gmn))
            if gcd(m, n) == 1:
                check(inv == [0], '32.64: <A, B | A^%d = B^%d>_ab = Z'
                      % (m, n))
            else:
                # GAP lists the torsion as prime powers.
                check(inv.count(0) == 1
                      and prod(d for d in inv if d != 0) == gcd(m, n),
                      '32.64: <A, B | A^%d = B^%d>_ab = Z + Z_%d (no knot)'
                      % (m, n, gcd(m, n)))
    ok, _ = is_hom(libgap.FactorGroupFpGroupByRels(FAB, [torus]), S3,
                   [p12, libgap.eval('(1,2,3)')])
    check(ok, '32.64: A -> (12), B -> (123): A^2 = B^3 = 1 in S_3')
    # 32.65 and the printed "не связно" of the answer to 32.63.
    Xc = SimplicialComplex([(0, 1), (1, 2), (2, 3), (3, 0)])
    Zc = SimplicialComplex([(0, 1), (1, 2)])
    Yc = SimplicialComplex([(2, 3), (3, 0)])
    Wc = SimplicialComplex([(0,), (2,)])
    check(fp_invariants(Xc.fundamental_group()) == [0]
          and simply_connected(Zc)
          and simply_connected(Yc)
          and homology_rank_torsion(Wc.homology(0)) == (1, []),
          '32.65: X = S^1 = I u I, W = S^0 disconnected, pi_1 = Z')
    refuted(fp_invariants(Xc.fundamental_group()) == [],
            '32.63: van Kampen with K\' n K\'\' "не пусто и не связно"')


# ---------------------------------------------------------------------
# 32.86, 32.88, 32.96: ranges; wedges of spheres.

def problem_32_86_96():
    W1 = simplicial_complexes.Sphere(1).wedge(simplicial_complexes.Sphere(1))
    G = W1.fundamental_group()
    check(len(G.gens()) == 2 and len(G.relations()) == 0,
          '32.86: pi_1(S^1 v S^1) is free of rank 2')
    F2 = libgap.FreeGroup(2)
    a, b = F2.GeneratorsOfGroup()
    refuted(libgap.Comm(a, b) == libgap.One(F2),
            '32.86 for n = 1: pi_1(S^1 v S^1) = Z + Z (abelian)')
    check(all((n < 2 * n - 1) == (n >= 2) for n in range(1, 21)),
          '32.86: the range n < p + q - 1 (p = q = n) means n >= 2')
    for n in (2, 3):
        for k in (1, 2, 3):
            W = simplicial_complexes.Sphere(n)
            for _ in range(k - 1):
                W = W.wedge(simplicial_complexes.Sphere(n))
            check(simply_connected(W)
                  and homology_rank_torsion(W.homology(n)) == (k, []),
                  '32.86: wedge of %d copies of S^%d: simply connected, '
                  'H_%d = Z^%d' % (k, n, n, k))
    # 32.88: Blakers-Massey (tom Dieck 6.4.1) for Y = S^(n+1), Y1, Y2 the
    # hemispheres, Y0 ~ S^n: pi_i(Y_j, Y0) = 0 for i < n + 1 = p = q.
    check(all((m < 2 * (n + 1) - 2) == (m < 2 * n)
              and (m <= 2 * (n + 1) - 2) == (m <= 2 * n)
              for n in range(1, 11) for m in range(1, 3 * n)),
          '32.88: excision iso for m < 2n, epi for m = 2n (n <= 10)')
    # 32.96: book: pi_(i-1)(S^(n-1)) -> pi_i(S^n) epi for i <= 2n - 2,
    # iso for i < 2n - 2; tom Dieck 6.4.6: pi_j(S^m) -> pi_(j+1)(S^(m+1))
    # iso for j <= 2m - 2, epi for j = 2m - 1.
    check(all((i < 2 * n - 2) == (i - 1 <= 2 * (n - 1) - 2)
              and (i <= 2 * n - 2) == (i - 1 <= 2 * (n - 1) - 1)
              for n in range(2, 21) for i in range(1, 3 * n)),
          '32.96: the printed suspension range is tom Dieck 6.4.6 (n <= 20)')
    i, n = 2, 2
    refuted(i < 2 * n - 2,
            '32.96: pi_1(S^1) -> pi_2(S^2) iso by the suspension theorem')
    check(i <= 2 * n - 2, '32.96: pi_1(S^1) -> pi_2(S^2) is onto')
    i, n = 3, 3
    check(i < 2 * n - 2, '32.96: pi_2(S^2) -> pi_3(S^3) is an isomorphism')
    # Hopf sequence pi_i(S^1) -> pi_i(S^3) -> pi_i(S^2) -> pi_(i-1)(S^1):
    # pi_k(S^1) = 0 for k >= 2, so pi_i(S^3) = pi_i(S^2) once i >= 2 and
    # i - 1 >= 2.
    check(min(i for i in range(1, 10) if i >= 2 and i - 1 >= 2) == 3,
          '32.96: pi_i(S^3) = pi_i(S^2) for i >= 3')


# ---------------------------------------------------------------------
# 32.90, 32.92, 32.94: projective spaces and products.

def problem_32_90_94():
    for n, inv in ((1, [0]), (2, [2]), (3, [2])):
        P = simplicial_complexes.RealProjectiveSpace(n)
        G = P.fundamental_group()
        check(fp_invariants(G) == inv and len(G.gens()) == 1,
              '32.90: pi_1(RP^%d) = %s' % (n, 'Z' if inv == [0] else 'Z_2'))
    CP2 = simplicial_complexes.ComplexProjectivePlane()
    check(simply_connected(CP2)
          and homology_rank_torsion(CP2.homology(2)) == (1, []),
          '32.92: pi_1(CP^2) = 0, pi_2(CP^2) = H_2(CP^2) = Z (Hurewicz)')
    S5 = simplicial_complexes.Sphere(5)
    check(simply_connected(S5)
          and homology_rank_torsion(S5.homology(2)) == (0, []),
          '32.92: pi_2(S^5) = H_2(S^5) = 0 (Hurewicz)')
    refuted(homology_rank_torsion(CP2.homology(2))
            == homology_rank_torsion(S5.homology(2)),
            '32.92: pi_k(CP^n) = pi_k(S^(2n+1)) for k = 2 (printed k >= 2)')
    # S^1 -> S^(2n+1) -> CP^n: pi_k(S^1) = 0 for k >= 2, so the iso
    # pi_k(S^(2n+1)) -> pi_k(CP^n) needs k >= 2 and k - 1 >= 2.
    check(min(k for k in range(1, 10) if k >= 2 and k - 1 >= 2) == 3,
          '32.92: pi_k(CP^n) = pi_k(S^(2n+1)) for k >= 3 (C213)')
    S1 = simplicial_complexes.Sphere(1)
    T2 = S1.product(S1, rename_vertices=True)
    G = T2.fundamental_group()
    rels = [list(libgap.LetterRepAssocWord(r))
            for r in G.gap().RelatorsOfFpGroup()]
    commutators = [[1, 2, -1, -2], [2, 1, -2, -1], [1, -2, -1, 2],
                   [2, -1, -2, 1]]
    check(fp_invariants(G) == [0, 0] and len(G.gens()) == 2
          and len(rels) == 1 and any(cyclic_conjugate(rels[0], c)
                                     for c in commutators),
          '32.94: pi_1(S^1 x S^1) = <a, b | [a, b^+-1]> = Z + Z')


# ---------------------------------------------------------------------
# 32.97: SO(3), SO(4) and quaternions.

def quaternion_matrices(R, a):
    """Matrices of x -> a x and x -> x a on H = R^4 (basis 1, i, j, k)."""
    a0, a1, a2, a3 = a
    L = matrix(R, [[a0, -a1, -a2, -a3],
                   [a1, a0, -a3, a2],
                   [a2, a3, a0, -a1],
                   [a3, -a2, a1, a0]])
    Rm = matrix(R, [[a0, -a1, -a2, -a3],
                    [a1, a0, a3, -a2],
                    [a2, -a3, a0, a1],
                    [a3, a2, -a1, a0]])
    return L, Rm


def problem_32_97():
    R = PolynomialRing(QQ, 'a0,a1,a2,a3,b0,b1,b2,b3')
    g = R.gens()
    a, b = g[:4], g[4:]
    na = sum(c ** 2 for c in a)
    nb = sum(c ** 2 for c in b)
    La, _ = quaternion_matrices(R, a)
    bbar = (b[0], -b[1], -b[2], -b[3])
    _, Rbbar = quaternion_matrices(R, bbar)
    # Sanity: L and R multiply as the quaternions do (i j = k).
    Li, Ri = quaternion_matrices(QQ, (0, 1, 0, 0))
    Lj, Rj = quaternion_matrices(QQ, (0, 0, 1, 0))
    Lk, Rk = quaternion_matrices(QQ, (0, 0, 0, 1))
    check(Li * Lj == Lk and Ri * Rj == -Rk
          and Li * Ri == Ri * Li and Li ** 2 == -identity_matrix(QQ, 4),
          '32.97: matrices of the quaternion multiplications')
    M = La * Rbbar
    check(M.transpose() * M == na * nb * identity_matrix(R, 4)
          and M.det() == (na * nb) ** 2,
          '32.97: x -> a x b^-1 is orthogonal of determinant 1 (|a|=|b|=1)')
    # Kernel: a x b^-1 = x for all x gives a = b (x = 1) and a central.
    S = PolynomialRing(QQ, 'q0,q1,q2,q3')
    q = S.gens()
    Lq, _ = quaternion_matrices(S, q)
    _, Rqbar = quaternion_matrices(S, (q[0], -q[1], -q[2], -q[3]))
    eqs = list((Lq * Rqbar - identity_matrix(S, 4)).list()) + \
        [sum(c ** 2 for c in q) - 1]
    I = S.ideal(eqs)
    check(I.radical() == S.ideal([q[1], q[2], q[3], q[0] ** 2 - 1]),
          '32.97: the kernel of S^3 x S^3 -> SO(4) is {(1, 1), (-1, -1)}')
    # Differential at (1, 1): (u, v) -> (x -> u x - x v), u, v imaginary.
    imag = [(0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1)]
    mats = [quaternion_matrices(QQ, u)[0] for u in imag] + \
        [-quaternion_matrices(QQ, v)[1] for v in imag]
    check(all(m.transpose() == -m for m in mats)
          and matrix(QQ, [m.list() for m in mats]).rank() == 6,
          '32.97: the differential has rank 6 = dim so(4): a covering')
    # pi_3(SO(4)) = pi_3(S^3 x S^3) (covering); S^3 x S^3 is simply
    # connected with H_2 = 0, so by Hurewicz pi_3 = H_3.
    S3 = simplicial_sets.Sphere(3)
    P = S3.product(S3)
    H3 = homology_rank_torsion(P.homology(3))
    check(simply_connected(P)
          and homology_rank_torsion(P.homology(2)) == (0, [])
          and H3 == (2, []),
          '32.97 б): pi_3(SO(4)) = pi_3(S^3 x S^3) = H_3 = Z + Z')
    refuted(H3 == (1, []), '32.97 б): pi_3(SO(4)) = Z as printed')
    # SO(3): conjugation on the imaginary quaternions.
    Lq, Rq = quaternion_matrices(S, q)
    _, Rqbar = quaternion_matrices(S, (q[0], -q[1], -q[2], -q[3]))
    C = Lq * Rqbar
    nq = sum(c ** 2 for c in q)
    C3 = C.submatrix(1, 1, 3, 3)
    check(C.column(0).list() == [nq, 0, 0, 0]
          and C3.transpose() * C3 == nq ** 2 * identity_matrix(S, 3)
          and C3.det() == nq ** 3,
          '32.97 а): q -> (x -> q x q^-1) maps S^3 onto SO(3), kernel +-1')
    P3 = simplicial_complexes.RealProjectiveSpace(3)
    check(fp_invariants(P3.fundamental_group()) == [2],
          '32.97 а): pi_1(SO(3)) = pi_1(RP^3) = Z_2')


def main():
    problem_32_25()
    problem_32_43()
    problem_32_44()
    problem_32_53()
    problem_32_60()
    problem_32_63_65()
    problem_32_86_96()
    problem_32_90_94()
    problem_32_97()
    print('ok section-32: %d checks' % COUNT[0])


if __name__ == '__main__':
    main()
