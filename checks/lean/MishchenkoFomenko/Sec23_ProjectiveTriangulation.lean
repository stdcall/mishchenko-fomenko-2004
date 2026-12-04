/-
Book: А. С. Мищенко, Ю. П. Соловьев, А. Т. Фоменко, «Сборник задач по
дифференциальной геометрии и топологии», 2-е изд. (2004), § 23, problem
23.4 b), p. 166 (a regular triangulation of the projective plane with 6
vertices), its answer on p. 356 and fig. 157, corrected.

The book calls a partition of a surface into polygons regular (правильное)
if any two polygons either do not meet, or meet in one common edge, or in one
common vertex.  Fig. 157 is a square with opposite points of the boundary identified
(the corners are vertices 1, 2, 1, 2), the vertices 3, 4, 5, 6 inside.  As
printed, the left and right sides form a second edge joining 1 and 2, so the
triangles 1 2 3 and 1 2 4 meet in the two vertices 1, 2 only.  The corrected
figure draws the edge 4 6 through the glued midpoints of the left and right
sides instead; the triangles 1 2 4, 1 2 6 become 1 4 6, 2 4 6.

Encoding.  A triangulated surface is a finite cell complex given by its
vertices (labels), its edges (each with its two ends; two edges may have the
same ends) and its triangles (each with its three sides).  Two closed
triangles meet in the union of their common vertices and common sides, so
they meet properly (in nothing, one vertex or one edge) iff they have at most
one common vertex, or two common vertices and exactly one common side.  The
complex is a closed surface if every edge is a side of exactly two triangles
and the link of every vertex is one cycle: the sides at the vertex can be
ordered cyclically so that consecutive ones are the two sides of a triangle
at the vertex, and there are no other triangles at it.

What is proved (by `decide`): both complexes (the printed fig. 157 and the
corrected one) are triangulated closed surfaces with 6 vertices, 15 edges, 10
triangles, χ = V − E + F = 1; the corrected one is regular and has no two
edges with the same ends (its edges are all 15 pairs of vertices); the printed
one is not regular: its triangles 1 2 3 and 1 2 4 have the common
vertices 1, 2 and no common side.

Not proved here: that the drawings are the complexes encoded (read off the
figure, as in checks/sage/section-23.py), and that a closed surface with χ = 1
is the projective plane (the classification of surfaces).
-/
import Mathlib.Data.List.Basic

namespace MishchenkoFomenko.Sec23.ProjectiveTriangulation

/-- A triangulated surface as a cell complex: vertex labels, the ends of each
edge (edge `e` is the `e`-th pair), and the sides of each triangle (edge
numbers). -/
structure TriComplex where
  verts : List ℕ
  ends : List (ℕ × ℕ)
  tris : List (List ℕ)

/-- The common sides of two triangles. -/
def commonSides (s t : List ℕ) : List ℕ := s.filter (· ∈ t)

namespace TriComplex

variable (K : TriComplex)

/-- The two ends of edge `e`. -/
def edgeVerts (e : ℕ) : List ℕ :=
  [(K.ends.getD e (0, 0)).1, (K.ends.getD e (0, 0)).2]

/-- The vertices of the triangle with sides `t` (with repetitions). -/
def triVerts (t : List ℕ) : List ℕ := t.flatMap K.edgeVerts

/-- The common vertices of two triangles. -/
def commonVerts (s t : List ℕ) : List ℕ :=
  K.verts.filter fun v => v ∈ K.triVerts s ∧ v ∈ K.triVerts t

/-- The `i`-th triangle. -/
def tri (i : ℕ) : List ℕ := K.tris.getD i []

/-- Every edge joins two different vertices; every triangle has three different
sides and three different vertices, and each of its vertices lies on exactly
two of its sides. -/
abbrev IsTriangulation : Prop :=
  K.verts.Nodup ∧
  (∀ e < K.ends.length, (K.ends.getD e (0, 0)).1 ≠ (K.ends.getD e (0, 0)).2 ∧
    ∀ v ∈ K.edgeVerts e, v ∈ K.verts) ∧
  ∀ t ∈ K.tris, t.length = 3 ∧ t.Nodup ∧ (∀ e ∈ t, e < K.ends.length) ∧
    (K.verts.filter (· ∈ K.triVerts t)).length = 3 ∧
    ∀ v ∈ K.verts, v ∈ K.triVerts t → (t.filter (v ∈ K.edgeVerts ·)).length = 2

/-- The link of `v` is the cycle `c`: the sides at `v`, in a cyclic order in
which consecutive sides belong to one triangle, and no other triangles at `v`. -/
abbrev IsLinkCycle (v : ℕ) (c : List ℕ) : Prop :=
  c.Nodup ∧ 3 ≤ c.length ∧
  (∀ e < K.ends.length, e ∈ c ↔ v ∈ K.edgeVerts e) ∧
  (∀ e ∈ c, e < K.ends.length) ∧
  (∀ i < c.length, ∃ t ∈ K.tris, c.getD i 0 ∈ t ∧ c.getD ((i + 1) % c.length) 0 ∈ t) ∧
  (K.tris.filter (v ∈ K.triVerts ·)).length = c.length

/-- A triangulated closed surface: every edge is a side of exactly two
triangles, the link of every vertex is one cycle. -/
def IsClosedSurface : Prop :=
  K.IsTriangulation ∧
  (∀ e < K.ends.length, (K.tris.filter (e ∈ ·)).length = 2) ∧
  ∀ v ∈ K.verts, ∃ c, K.IsLinkCycle v c

/-- Two triangles meet properly: in nothing or one common vertex, or in one
common edge (two common vertices and one common side). -/
abbrev MeetProperly (s t : List ℕ) : Prop :=
  (K.commonVerts s t).length ≤ 1 ∨
    (K.commonVerts s t).length = 2 ∧ (commonSides s t).length = 1

/-- The triangulation is regular: any two triangles meet properly. -/
abbrev IsRegular : Prop :=
  ∀ i < K.tris.length, ∀ j < K.tris.length, i ≠ j → K.MeetProperly (K.tri i) (K.tri j)

/-- The Euler characteristic V − E + F. -/
def euler : Int := (K.verts.length : Int) - K.ends.length + K.tris.length

end TriComplex

open TriComplex

/-- The edges of the printed fig. 157: edge 0 is the top and bottom side (1 2),
edge 1 the left and right side (1 2 again); the others are drawn inside. -/
def printedEnds : List (ℕ × ℕ) :=
  [(1, 2), (1, 2), (1, 3), (2, 3), (2, 4), (1, 4), (1, 5), (2, 5), (2, 6), (1, 6),
    (3, 6), (3, 4), (4, 5), (5, 6), (3, 5)]

/-- The printed fig. 157: the triangles 1 2 3, 1 2 4, 1 2 5, 1 2 6, 1 3 6, 2 3 4,
1 4 5, 2 5 6, 3 5 6, 3 4 5 by their sides. -/
def printed : TriComplex where
  verts := [1, 2, 3, 4, 5, 6]
  ends := printedEnds
  tris := [[0, 3, 2], [1, 5, 4], [0, 6, 7], [1, 9, 8], [2, 10, 9], [3, 11, 4], [5, 12, 6],
    [7, 13, 8], [10, 13, 14], [11, 12, 14]]

/-- The corrected fig. 157: edge 1 is now 4 6 (drawn through the glued
midpoints of the left and right sides); the triangles 1 2 4, 1 2 6 become
1 4 6, 2 4 6. -/
def corrected : TriComplex where
  verts := [1, 2, 3, 4, 5, 6]
  ends := printedEnds.set 1 (4, 6)
  tris := [[0, 3, 2], [1, 5, 9], [0, 6, 7], [1, 4, 8], [2, 10, 9], [3, 11, 4], [5, 12, 6],
    [7, 13, 8], [10, 13, 14], [11, 12, 14]]

/-- The links of the vertices 1, …, 6 of the printed complex (cycles of edges). -/
def printedLink : ℕ → List ℕ
  | 1 => [0, 2, 9, 1, 5, 6]
  | 2 => [0, 3, 4, 1, 8, 7]
  | 3 => [2, 3, 11, 14, 10]
  | 4 => [4, 5, 12, 11]
  | 5 => [6, 7, 13, 14, 12]
  | _ => [8, 9, 10, 13]

/-- The links of the vertices 1, …, 6 of the corrected complex. -/
def correctedLink : ℕ → List ℕ
  | 1 => [0, 2, 9, 5, 6]
  | 2 => [0, 3, 4, 8, 7]
  | 3 => [2, 3, 11, 14, 10]
  | 4 => [1, 5, 12, 11, 4]
  | 5 => [6, 7, 13, 14, 12]
  | _ => [1, 9, 10, 13, 8]

theorem printed_isTriangulation : printed.IsTriangulation := by decide

theorem printed_edges : ∀ e < printed.ends.length, (printed.tris.filter (e ∈ ·)).length = 2 := by
  decide

theorem printed_links : ∀ v ∈ printed.verts, printed.IsLinkCycle v (printedLink v) := by
  decide

/-- The printed fig. 157 is a triangulated closed surface. -/
theorem printed_isClosedSurface : printed.IsClosedSurface :=
  ⟨printed_isTriangulation, printed_edges, fun v hv => ⟨_, printed_links v hv⟩⟩

theorem printed_euler : printed.euler = 1 := by decide

/-- The triangles 1 2 3 and 1 2 4 of the printed figure have the common
vertices 1, 2 and no common side. -/
theorem printed_tri01 :
    printed.commonVerts (printed.tri 0) (printed.tri 1) = [1, 2] ∧
      commonSides (printed.tri 0) (printed.tri 1) = [] := by
  decide

/-- The printed fig. 157 is not regular. -/
theorem printed_not_regular : ¬printed.IsRegular := by
  intro h
  have := h 0 (by decide) 1 (by decide) (by decide)
  revert this
  decide

theorem corrected_isTriangulation : corrected.IsTriangulation := by decide

theorem corrected_edges :
    ∀ e < corrected.ends.length, (corrected.tris.filter (e ∈ ·)).length = 2 := by
  decide

theorem corrected_links :
    ∀ v ∈ corrected.verts, corrected.IsLinkCycle v (correctedLink v) := by
  decide

/-- The corrected fig. 157 is a triangulated closed surface. -/
theorem corrected_isClosedSurface : corrected.IsClosedSurface :=
  ⟨corrected_isTriangulation, corrected_edges, fun v hv => ⟨_, corrected_links v hv⟩⟩

/-- χ = 6 − 15 + 10 = 1. -/
theorem corrected_euler :
    corrected.verts.length = 6 ∧ corrected.ends.length = 15 ∧ corrected.tris.length = 10 ∧
      corrected.euler = 1 := by
  decide

/-- The corrected fig. 157 is regular. -/
theorem corrected_regular : corrected.IsRegular := by decide

/-- No two edges of the corrected complex have the same ends: its 15 edges are
all pairs of the 6 vertices. -/
theorem corrected_simple :
    (corrected.ends.map fun p => (min p.1 p.2, max p.1 p.2)).Nodup := by
  decide

end MishchenkoFomenko.Sec23.ProjectiveTriangulation

#print axioms MishchenkoFomenko.Sec23.ProjectiveTriangulation.printed_isTriangulation
#print axioms MishchenkoFomenko.Sec23.ProjectiveTriangulation.printed_edges
#print axioms MishchenkoFomenko.Sec23.ProjectiveTriangulation.printed_links
#print axioms MishchenkoFomenko.Sec23.ProjectiveTriangulation.printed_isClosedSurface
#print axioms MishchenkoFomenko.Sec23.ProjectiveTriangulation.printed_euler
#print axioms MishchenkoFomenko.Sec23.ProjectiveTriangulation.printed_tri01
#print axioms MishchenkoFomenko.Sec23.ProjectiveTriangulation.printed_not_regular
#print axioms MishchenkoFomenko.Sec23.ProjectiveTriangulation.corrected_isTriangulation
#print axioms MishchenkoFomenko.Sec23.ProjectiveTriangulation.corrected_edges
#print axioms MishchenkoFomenko.Sec23.ProjectiveTriangulation.corrected_links
#print axioms MishchenkoFomenko.Sec23.ProjectiveTriangulation.corrected_isClosedSurface
#print axioms MishchenkoFomenko.Sec23.ProjectiveTriangulation.corrected_euler
#print axioms MishchenkoFomenko.Sec23.ProjectiveTriangulation.corrected_regular
#print axioms MishchenkoFomenko.Sec23.ProjectiveTriangulation.corrected_simple
