r"""Exact checks of § 33 "Coverings and fibre bundles" (Sage, GAP).

Run: sage -python checks/sage/section-33.py (plain asserts; do not use -O).
The last line of the output is "ok section-33: N checks".

Book: A. S. Mishchenko, Yu. P. Solov'ev, A. T. Fomenko, Sbornik zadach po
differentsial'noi geometrii i topologii, 2nd ed., Fizmatlit, 2004: § 33,
pp. 220-226 (problems 33.1-33.69).  The book prints no answers to § 33, so
the checks below concern the claims made in the problems themselves and
the group theory behind them.  Pages are the printed pages; statements are
quoted from them, our Typst source is not parsed.  Where the book is wrong,
the printed reading stays as a refuted check beside the corrected one.

Conventions.  Surface groups: pi_1(P_k) = <a_1, b_1, ..., a_k, b_k |
[a_1, b_1] ... [a_k, b_k]> (P_k the sphere with k handles), pi_1(N_k) =
<c_1, ..., c_k | c_1^2 ... c_k^2> (the sphere with k crosscaps), the Klein
bottle N_2 also as <a, b | a b a^-1 b>.  A connected covering of degree n
of a closed surface X corresponds to a subgroup of index n of pi_1(X); it
is a closed surface Y with chi(Y) = n chi(X) (tom Dieck, Algebraic
Topology, EMS 2008, the relation chi(X_0) = n chi(Y_0) used in the proof
of (12.5.6)), and Y is determined by its fundamental group, i.e. by
H_1(Y) = Z^(2g) (orientable, genus g) or Z^(k-1) + Z/2 (k crosscaps).  A
connected manifold is orientable iff its orientation covering is trivial
(tom Dieck, (16.2.2)), i.e. iff the orientation character pi_1 -> Z/2 is
trivial.  Subgroups of finitely presented groups are found with GAP
(LowIndexSubgroupsFpGroup), abelian invariants with AbelianInvariants
(0 stands for a factor Z).

What is checked:

  * 33.12, 33.13: all 15 subgroups of index 2 of pi_1(P_2) are normal
    (regular 2-sheeted coverings); 60 of its 100 subgroups of index 3 are
    not normal (irregular 3-sheeted coverings of the pretzel), each with
    H_1 = Z^8 (the covering surface P_4).
  * 33.14, 33.66: for N_k, k = 1, ..., 4, exactly one of the 2^k - 1
    subgroups of index 2 has torsion-free abelianization (the orientable
    double covering), namely the kernel of c_i -> 1 in Z/2, and its H_1 is
    Z^(2k-2): the covering surface is P_(k-1).
  * 33.15 а): the antipodal map of S^n has determinant (-1)^(n+1), so RP^n
    is orientable iff n is odd (n = 1, ..., 10).
  * 33.19: for k = 3, ..., 6 the kernel of pi_1(P_2) -> Z/(k-1), a_1 -> 1,
    the other generators -> 0, is a normal subgroup of index k - 1 with
    H_1 = Z^(2k): a regular covering P_k -> P_2 with fibre Z/(k-1).
  * 33.23: the subgroups of index <= 4 of pi_1(T^2) = Z^2 are all normal
    and all have H_1 = Z^2 (tori); there are 3 subgroups of index 2: three
    coverings by tori, pairwise inequivalent (distinct subgroups).
  * 33.24, 33.25: chi(T^2) = 0 = n chi is impossible over S^2 (chi = 2)
    and RP^2 (chi = 1); chi(RP^2) = 1 = n chi(T^2) = 0 is impossible.
  * 33.26 (and 33.41 for coverings, where chi(F) = n): every subgroup of
    index n <= 4 of pi_1(P_2) has H_1 = Z^(2n+2), i.e. chi = -2n =
    n chi(P_2); every subgroup of index n <= 4 of pi_1(N_3) has H_1 =
    Z^(n+2) or Z^(n+1) + Z/2, i.e. chi = -n = n chi(N_3) in both cases.
  * 33.27, 33.68: pi_1 of the Klein bottle has 3 subgroups of index 2;
    exactly one is free abelian of rank 2 (the torus covers the Klein
    bottle 2-sheetedly and regularly), and it is <a^2, b>.
  * 33.28: the printed reading "pi_1 simple => orientable" is refuted by
    Z/2 = pi_1(RP^2) (simple, has a subgroup of index 2; RP^2 is not
    orientable by 33.15).  The corrected hypothesis holds: the simple
    groups Z/3, Z/5, Z/7, A_5, PSL(2,7), A_6, PSL(2,8), PSL(2,11) and all
    groups of orders 15, 21, 27, 39, 55, 63, 75 have no subgroup of index 2,
    so the orientation character is trivial.
  * 33.29: in the octonions (Cayley-Dickson doubling of the quaternions)
    the seven fields x -> e_i x, i = 1, ..., 7, satisfy <e_i x, x> = 0,
    <e_i x, e_j x> = delta_ij |x|^2 and e_i(e_i x) = -x identically in
    x in R^8: orthonormal tangent fields on S^7 whose integral curves are
    cos t x + sin t e_i x.
  * 33.30: the hypothesis needs i != j (the printed "for all i, j" would
    give 2 A_i^2 = 0, refuted); A_i^2 = -E, A_i A_j = -A_j A_i give
    (sum c_i A_i)^2 = -(sum c_i^2) E, hence x, A_1 x, ..., A_k x are
    linearly independent for x != 0; explicit systems: n = 2, k = 1;
    n = 4, k = 3 (quaternions); n = 8, k = 7 (octonions); n = 16, k = 8.
  * 33.43: with Cat = Cat~ + 1, (Cat~_E F + 1)(Cat~ B + 1) - 1 =
    Cat~_E F Cat~ B + Cat~ B + Cat~_E F; the printed last term Cat_E F
    makes the printed bound exactly 1 weaker (still true).
  * 33.51: the three involutions of T^2 in angles: а), б) are free and
    reverse orientation (quotient the Klein bottle, f a 2-sheeted
    covering); в) has 4 fixed points and preserves orientation, chi of the
    quotient is (0 + 4)/2 = 2 (a sphere), f is not a covering.
  * 33.53: the printed M = A_1 * B_1 * F is refuted: in C = Z/3 * Z/2 =
    <a> * <b> the kernel M of a -> 0, b -> 1 (into Z/2) has index 2, is
    generated by a and b a b^-1 with relators exactly x^3, y^3 (M =
    <a> * <b a b^-1> = Z/3 * Z/3), and M^ab = (Z/3)^2 is not the
    abelianization of any A_1 * B_1 * F with A_1 <= Z/3, B_1 <= Z/2, F free;
    the Kurosh form with conjugates (Magnus, Karrass, Solitar,
    Combinatorial Group Theory, Cor. 4.9.1) holds.
  * 33.63: Gauss-Bonnet: a closed orientable surface of genus g with
    curvature -1 has area -2 pi chi = 4 pi (g - 1), positive only for
    g >= 2 (refuted for g = 0, 1); the regular hyperbolic 4g-gon with all
    angles 2 pi/(4g) has area (4g - 2) pi - 2 pi = 4 pi (g - 1).
  * 33.64, 33.65: the subgroups of index <= 6 of the Klein bottle group
    have H_1 = Z + Z/2 (Klein bottles, every index) or Z^2 (tori, exactly
    the even indices); S_h covers S_g iff h - 1 = d (g - 1) on the
    subgroups of pi_1(P_2) of index d <= 4 and of Z^2.
  * 33.69: the monodromy of w = z^(1/n) about 0 is the cyclic permutation
    of the n sheets; it generates Z/n (n = 2, ..., 7).

What these checks do NOT establish.  The proofs asked for in 33.1-33.11,
33.16-33.18, 33.20-33.22, 33.31-33.40, 33.42, 33.44-33.50, 33.52, 33.54-
33.62, 33.67 are not checked; 33.41 is checked only for coverings (the
equality chi(E) = chi(B) chi(F) for fibre bundles is not proved here);
the group computations cover the listed indices and orders only; the
octonion identities are polynomial identities in R^8, not a proof of the
nonexistence of more fields.  Nothing here compares our text with the
printed book.
"""
from sage.all import (
    QQ, ZZ, PolynomialRing, identity_matrix, libgap, matrix,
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


for package in ('smallgrp',):
    assert libgap.LoadPackage(package), package


# ---------------------------------------------------------------------------
# Groups.

def invariants(H):
    return sorted(int(c) for c in libgap.AbelianInvariants(H))


def orientable_group(k):
    """pi_1(P_k) = <a_1, b_1, ... | [a_1, b_1] ... [a_k, b_k]>."""
    F = libgap.FreeGroup(2 * k)
    g = F.GeneratorsOfGroup()
    rel = libgap.Comm(g[0], g[1])
    for i in range(1, k):
        rel = rel * libgap.Comm(g[2 * i], g[2 * i + 1])
    return F / [rel]


def crosscap_group(k):
    """pi_1(N_k) = <c_1, ..., c_k | c_1^2 ... c_k^2>."""
    F = libgap.FreeGroup(k)
    g = F.GeneratorsOfGroup()
    rel = g[0] ** 2
    for i in range(1, k):
        rel = rel * g[i] ** 2
    return F / [rel]


def klein_group():
    F = libgap.FreeGroup(2)
    a, b = F.GeneratorsOfGroup()
    return F / [a * b * a ** -1 * b]


def torus_group():
    F = libgap.FreeGroup(2)
    a, b = F.GeneratorsOfGroup()
    return F / [libgap.Comm(a, b)]


def subgroups(G, n):
    """The subgroups of index <= n as (index, subgroup)."""
    return [(int(libgap.Index(G, H)), H)
            for H in libgap.LowIndexSubgroupsFpGroup(G, n)]


def cyclic(m):
    C = libgap.CyclicGroup(libgap.IsPermGroup, m)
    return C, C.GeneratorsOfGroup()[0]


def chi_orientable(rank):
    return 2 - rank


def chi_from_invariants(inv):
    """chi of the closed surface with H_1 = inv (0 = factor Z)."""
    rank = inv.count(0)
    torsion = [c for c in inv if c != 0]
    if not torsion:
        return 2 - rank          # P_g, rank = 2g
    assert torsion == [2], inv
    return 2 - (rank + 1)        # N_k, H_1 = Z^(k-1) + Z/2


def pretzel_coverings():
    G = orientable_group(2)
    subs = subgroups(G, 4)
    # 33.12: index 2 subgroups are normal.
    two = [H for i, H in subs if i == 2]
    check(len(two) == 15 and all(libgap.IsNormal(G, H) for H in two),
          '33.12 the 15 subgroups of index 2 of pi_1(P_2) are normal')
    # 33.13: index 3 subgroups that are not normal.
    three = [H for i, H in subs if i == 3]
    irregular = [H for H in three if not libgap.IsNormal(G, H)]
    check(len(three) == 100 and len(irregular) == 60,
          '33.13 60 of 100 subgroups of index 3 are not normal')
    check(all(invariants(H) == [0] * 8 for H in irregular),
          '33.13 the irregular 3-sheeted coverings are P_4')
    # 33.26, 33.65: chi multiplies by the index; genus h = 1 + d(g - 1).
    ok = True
    for i, H in subs:
        inv = invariants(H)
        ok = ok and inv == [0] * (2 * i + 2)
        ok = ok and chi_from_invariants(inv) == i * chi_orientable(4)
        ok = ok and inv.count(0) // 2 - 1 == i * (2 - 1)
    check(ok and len(subs) == 1731,
          '33.26, 33.65 all 1731 subgroups of index <= 4 of pi_1(P_2)')

    # 33.19: P_k -> P_2 regular with fibre Z/(k-1).
    gens = G.GeneratorsOfGroup()
    for k in range(3, 7):
        C, c = cyclic(k - 1)
        images = [c] + [c ** 0] * 3
        hom = libgap.GroupHomomorphismByImages(G, C, list(gens), images)
        K = libgap.Kernel(hom)
        check(int(libgap.Index(G, K)) == k - 1 and libgap.IsNormal(G, K)
              and invariants(K) == [0] * (2 * k),
              '33.19 P_%d -> P_2 regular with fibre Z/%d' % (k, k - 1))


def crosscap_coverings():
    # 33.14, 33.66: the orientable double covering of N_k is unique.
    for k in range(1, 5):
        G = crosscap_group(k)
        two = [H for i, H in subgroups(G, 2) if i == 2]
        check(len(two) == 2 ** k - 1, '33.66 N_%d: index 2 subgroups' % k)
        free = [H for H in two if all(c == 0 for c in invariants(H))]
        C, c = cyclic(2)
        w = libgap.GroupHomomorphismByImages(
            G, C, list(G.GeneratorsOfGroup()), [c] * k)
        check(len(free) == 1 and free[0] == libgap.Kernel(w)
              and invariants(free[0]) == [0] * (2 * k - 2),
              '33.14, 33.66 N_%d: one orientable double covering, P_%d'
              % (k, k - 1))
    # 33.26 for a non-orientable base: chi(N_3) = -1.
    G = crosscap_group(3)
    ok = True
    subs = subgroups(G, 4)
    for i, H in subs:
        inv = invariants(H)
        ok = ok and inv in ([0] * (i + 2), [0] * (i + 1) + [2])
        ok = ok and chi_from_invariants(inv) == i * (-1)
    check(ok, '33.26 coverings of N_3 of degree <= 4: chi = -n')


def torus_and_klein():
    T = torus_group()
    subs = subgroups(T, 4)
    check(all(libgap.IsNormal(T, H) and invariants(H) == [0, 0]
              for i, H in subs),
          '33.23, 33.65 coverings of T^2 of degree <= 4: regular tori')
    two = [H for i, H in subs if i == 2]
    check(len(two) == 3 and len(set(str(libgap.GeneratorsOfGroup(H))
                                    for H in two)) == 3,
          '33.23 three distinct (inequivalent) 2-sheeted tori')
    # 33.24, 33.25: chi.
    chi = {'S2': 2, 'RP2': 1, 'T2': 0}
    check(all(n * chi['S2'] != chi['T2'] and n * chi['RP2'] != chi['T2']
              for n in range(1, 50)) and chi['RP2'] != 0,
          '33.24, 33.25 no coverings T^2 -> S^2, RP^2, RP^2 -> T^2 (chi)')

    K = klein_group()
    a, b = K.GeneratorsOfGroup()
    subs = subgroups(K, 6)
    two = [H for i, H in subs if i == 2]
    tori2 = [H for H in two if invariants(H) == [0, 0]]
    check(len(two) == 3 and len(tori2) == 1
          and libgap.IsAbelian(tori2[0])
          and tori2[0] == libgap.Subgroup(K, [a ** 2, b]),
          '33.27, 33.68 the torus covers the Klein bottle: <a^2, b>')
    kinds = {}
    for i, H in subs:
        kinds.setdefault(i, set()).add(tuple(invariants(H)))
    check(all(kinds[i] <= {(0, 0), (0, 2)} for i in kinds),
          '33.64 coverings of degree <= 6: tori and Klein bottles')
    check(all(((0, 0) in kinds[i]) == (i % 2 == 0) for i in kinds)
          and all((0, 2) in kinds[i] for i in kinds),
          '33.64 tori exactly in even degree, Klein bottles in every degree')


def projective_orientability():
    # 33.15 а): antipodal map of S^n in R^(n+1).
    for n in range(1, 11):
        d = (-identity_matrix(QQ, n + 1)).det()
        check(d == (-1) ** (n + 1) and (d == 1) == (n % 2 == 1),
              '33.15 RP^%d orientable iff n odd' % n)


def simple_groups():
    # 33.28.
    def has_index_two(G):
        return any(int(libgap.Index(G, N)) == 2
                   for N in libgap.NormalSubgroups(G))

    Z2 = libgap.CyclicGroup(2)
    refuted(libgap.IsSimpleGroup(Z2) and not has_index_two(Z2),
            '33.28 "pi_1 simple => orientable": Z/2 = pi_1(RP^2)')
    examples = [libgap.CyclicGroup(p) for p in (3, 5, 7)] + [
        libgap.AlternatingGroup(5), libgap.PSL(2, 7),
        libgap.AlternatingGroup(6), libgap.PSL(2, 8), libgap.PSL(2, 11)]
    check(all(libgap.IsSimpleGroup(G) and not has_index_two(G)
              for G in examples),
          '33.28 simple groups other than Z/2: no subgroup of index 2')
    odd = []
    for n in (15, 21, 27, 39, 55, 63, 75):
        odd += list(libgap.AllSmallGroups(n))
    check(len(odd) > 0 and not any(has_index_two(G) for G in odd),
          '33.28 groups of odd order: no subgroup of index 2')


# ---------------------------------------------------------------------------
# Octonions and Clifford systems (33.29, 33.30).

def conj(x):
    return [x[0]] + [-c for c in x[1:]]


def mult(x, y):
    """Cayley-Dickson: (p, q)(r, s) = (p r - s* q, s p + q r*)."""
    n = len(x)
    if n == 1:
        return [x[0] * y[0]]
    h = n // 2
    p, q, r, s = x[:h], x[h:], y[:h], y[h:]
    first = [u - v for u, v in zip(mult(p, r), mult(conj(s), q))]
    second = [u + v for u, v in zip(mult(s, p), mult(q, conj(r)))]
    return first + second


def unit(i, n):
    return [QQ(1) if j == i else QQ(0) for j in range(n)]


def left_matrix(i, n):
    """Matrix of x -> e_i x on the algebra of dimension n."""
    cols = [mult(unit(i, n), unit(j, n)) for j in range(n)]
    return matrix(QQ, n, n, lambda r, c: cols[c][r])


def octonion_fields():
    R = PolynomialRing(QQ, 'x', 8)
    x = list(R.gens())

    def dot(u, v):
        return sum(a * b for a, b in zip(u, v))

    norm = dot(x, x)
    fields = [mult(unit(i, 8), x) for i in range(1, 8)]
    check(all(dot(f, x) == 0 for f in fields),
          '33.29 e_i x is tangent to S^7')
    check(all(dot(fields[i], fields[j]) == (norm if i == j else 0)
              for i in range(7) for j in range(7)),
          '33.29 <e_i x, e_j x> = delta_ij |x|^2')
    check(all(mult(unit(i, 8), fields[i - 1]) == [-c for c in x]
              for i in range(1, 8)),
          '33.29 e_i(e_i x) = -x: integral curves cos t x + sin t e_i x')


def clifford_systems():
    def is_system(As):
        n = As[0].nrows()
        E = identity_matrix(QQ, n)
        return (all(A * A == -E for A in As)
                and all(As[i] * As[j] + As[j] * As[i] == 0
                        for i in range(len(As)) for j in range(len(As))
                        if i != j))

    def printed_all_pairs(As):
        return all(A * B + B * A == 0 for A in As for B in As)

    complex_ = [left_matrix(1, 2)]
    quaternion = [left_matrix(i, 4) for i in range(1, 4)]
    octonion = [left_matrix(i, 8) for i in range(1, 8)]
    sz = matrix(QQ, [[1, 0], [0, -1]])
    J = matrix(QQ, [[0, -1], [1, 0]])
    E8 = identity_matrix(QQ, 8)
    sixteen = [A.tensor_product(sz) for A in octonion] + [E8.tensor_product(J)]
    for n, As in ((2, complex_), (4, quaternion), (8, octonion),
                  (16, sixteen)):
        k = len(As)
        check(As[0].nrows() == n and is_system(As),
              '33.30 n = %d, k = %d operators' % (n, k))
        R = PolynomialRing(QQ, 'c', k)
        c = R.gens()
        B = sum(ci * A.change_ring(R) for ci, A in zip(c, As))
        check(B * B == -sum(ci ** 2 for ci in c) * identity_matrix(R, n),
              '33.30 n = %d: (sum c_i A_i)^2 = -(sum c_i^2) E' % n)
        refuted(printed_all_pairs(As),
                '33.30 n = %d: A_i A_j + A_j A_i = 0 also for i = j' % n)


# ---------------------------------------------------------------------------
# 33.43, 33.51, 33.53, 33.63, 33.69.

def lusternik_schnirelmann():
    R = PolynomialRing(QQ, 'f, b')
    f, b = R.gens()       # f = Cat~_E(F), b = Cat~(B)
    corrected = f * b + b + f
    check((f + 1) * (b + 1) - 1 == corrected,
          '33.43 Cat(E) <= Cat_E(F) Cat(B) in reduced form')
    printed = f * b + b + (f + 1)
    check(printed - corrected == 1,
          '33.43 the printed Cat_E(F) weakens the bound by exactly 1')


def torus_involutions():
    # Angles in units of 2 pi: s -> A s + t on R^2/Z^2.
    half = QQ(1) / 2
    cases = {
        'а)': (matrix(QQ, [[1, 0], [0, -1]]), (half, 0)),
        'б)': (matrix(QQ, [[1, 0], [0, -1]]), (half, half)),
        'в)': (matrix(QQ, [[-1, 0], [0, -1]]), (0, 0)),
    }
    for name, (A, t) in cases.items():
        t = matrix(QQ, 2, 1, list(t))
        # involution: A^2 = E, A t + t in Z^2
        twice = A * t + t
        check(A * A == identity_matrix(QQ, 2)
              and all(c in ZZ for c in twice.list()),
              '33.51 %s is an involution of T^2' % name)
        orientation = A.det()
        if name in ('а)', 'б)'):
            # fixed points: (A - E)s + t in Z^2; first row of A - E is 0,
            # so t_1 = 1/2 must be an integer: no fixed points.
            check((A - identity_matrix(QQ, 2)).row(0) == 0
                  and t[0, 0] not in ZZ and orientation == -1,
                  '33.51 %s free, orientation reversing: Klein bottle, '
                  'a 2-sheeted covering' % name)
        else:
            fixed = abs((A - identity_matrix(QQ, 2)).det())
            chi = (0 + fixed * 1) / 2
            check(fixed == 4 and orientation == 1 and chi == 2,
                  '33.51 в) 4 fixed points, quotient a sphere, not a covering')


def kurosh():
    F = libgap.FreeGroup(2)
    a, b = F.GeneratorsOfGroup()
    C = F / [a ** 3, b ** 2]
    A, B = C.GeneratorsOfGroup()
    Z2, z = cyclic(2)
    hom = libgap.GroupHomomorphismByImages(C, Z2, [A, B], [z ** 0, z])
    M = libgap.Kernel(hom)
    check(int(libgap.Index(C, M)) == 2 and invariants(M) == [3, 3],
          '33.53 M = ker(Z/3 * Z/2 -> Z/2) has index 2, M^ab = (Z/3)^2')
    gens = [A, B * A * B ** -1]
    check(libgap.Subgroup(C, gens) == M, '33.53 M = <a, b a b^-1>')
    iso = libgap.IsomorphismFpGroupByGenerators(M, gens)
    rels = [str(r) for r in libgap.RelatorsOfFpGroup(libgap.Range(iso))]
    check(sorted(rels) == ['F1^3', 'F2^3'],
          '33.53 M = <a> * <b a b^-1> = Z/3 * Z/3 (Kurosh form)')
    possible = set()
    for e3 in (0, 1):            # A_1 = 1 or Z/3
        for e2 in (0, 1):        # B_1 = 1 or Z/2
            for r in range(0, 6):
                possible.add(tuple(sorted([3] * e3 + [2] * e2 + [0] * r)))
    refuted((3, 3) in possible,
            '33.53 M = A_1 * B_1 * F with A_1 <= A, B_1 <= B, F free')


def hyperbolic_surfaces():
    # 33.63: area = -2 pi chi for K = -1; in units of pi.
    def area(g):
        return -2 * (2 - 2 * g)

    refuted(all(area(g) > 0 for g in (0, 1)),
            '33.63 every closed orientable surface has a metric K = -1')
    check(all(area(g) > 0 for g in range(2, 20))
          and not any(area(g) > 0 for g in (0, 1)),
          '33.63 K = -1 exactly for genus g >= 2')
    # Regular 4g-gon with angles 2 pi/(4g): (n - 2) pi - sum of angles.
    check(all((4 * g - 2) - 4 * g * QQ(2) / (4 * g) == area(g)
              for g in range(2, 20)),
          '33.63 the regular 4g-gon has area 4 pi (g - 1)')


def root_monodromy():
    for n in range(2, 8):
        cycle = libgap.CycleFromList(list(range(1, n + 1)))
        G = libgap.Group([cycle])
        check(int(libgap.Size(G)) == n and libgap.IsCyclic(G)
              and libgap.IsTransitive(G, list(range(1, n + 1))),
              '33.69 w = z^(1/%d): the monodromy group is Z/%d' % (n, n))


def main():
    pretzel_coverings()
    crosscap_coverings()
    torus_and_klein()
    projective_orientability()
    simple_groups()
    octonion_fields()
    clifford_systems()
    lusternik_schnirelmann()
    torus_involutions()
    kurosh()
    hyperbolic_surfaces()
    root_monodromy()
    print('ok section-33: %d checks' % COUNT[0])


if __name__ == '__main__':
    main()
