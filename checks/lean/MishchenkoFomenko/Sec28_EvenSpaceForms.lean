/-
Book: А. С. Мищенко, Ю. П. Соловьев, А. Т. Фоменко, «Сборник задач по
дифференциальной геометрии и топологии», 2-е изд. (2004), § 28, problem
28.21 a), p. 193: a compact closed Riemannian manifold of even dimension and
constant positive curvature γ is isometric to the sphere Sⁿ or to ℝPⁿ of
radius 1/√γ; «even dimension» is added by the correction.

Such a manifold is a quotient Sⁿ/Γ of the round sphere by a finite group
Γ ⊂ O(n + 1) acting freely on Sⁿ.  The corrected statement rests on the
linear algebra of this group, proved here for matrices (`Fin m`, m = n + 1).

What is proved: an orthogonal m × m real matrix of determinant 1 with m odd
has a nonzero fixed vector (eigenvalue 1); hence a set Γ of orthogonal
matrices closed under products in which every element other than the identity
fixes no nonzero vector consists of E and −E only (m odd), so Sⁿ/Γ is Sⁿ or
ℝPⁿ.  For the printed reading (any dimension): in ℝ⁴ the rotation
g = diag(R(2π/3), R(2π/3)) lies in SO(4), g³ = E, and neither g nor g² fixes a
nonzero vector, so ℤ₃ = {E, g, g²} acts freely on S³ and is not contained in
{E, −E}.

Not proved here: that a compact manifold of constant curvature γ > 0 is
isometric to Sⁿ/Γ of radius 1/√γ with Γ ⊂ O(n + 1) acting freely (the
Killing–Hopf theorem), and that the lens space S³/ℤ₃ is isometric neither to
S³ nor to ℝP³ (its fundamental group has order 3).  No mathlib lemma on the
fixed vector of a rotation in odd dimension was found at the pinned commit; it
is proved here from the determinant.
-/
import Mathlib.LinearAlgebra.Matrix.ToLinearEquiv
import Mathlib.LinearAlgebra.UnitaryGroup
import Mathlib.Analysis.Real.Sqrt

namespace MishchenkoFomenko.Sec28.EvenSpaceForms

open Matrix

/-- det(A − E) = 0 for an orthogonal matrix A of determinant 1 and odd size. -/
theorem det_sub_one_eq_zero {m : ℕ} (hm : Odd m) {A : Matrix (Fin m) (Fin m) ℝ}
    (hA : A ∈ orthogonalGroup (Fin m) ℝ) (hdet : A.det = 1) : (A - 1).det = 0 := by
  have hAAt : A * Aᵀ = 1 := (mem_orthogonalGroup_iff _ _).1 hA
  -- A − E = A (E − Aᵀ) = A (E − A)ᵀ
  have h1 : A - 1 = A * (1 - A)ᵀ := by
    rw [transpose_sub, transpose_one, Matrix.mul_sub, mul_one, hAAt]
  -- E − A = −(A − E)
  have h2 : (1 - A : Matrix (Fin m) (Fin m) ℝ) = -(A - 1) := (neg_sub A 1).symm
  have h3 : (A - 1).det = -(A - 1).det := by
    conv_lhs => rw [h1, det_mul, hdet, one_mul, det_transpose, h2, det_neg,
      Fintype.card_fin, hm.neg_one_pow, neg_one_mul]
  linarith

/-- An orthogonal matrix of determinant 1 and odd size has a nonzero fixed
vector: every rotation of ℝᵐ, m odd, has the eigenvalue 1. -/
theorem exists_fixed {m : ℕ} (hm : Odd m) {A : Matrix (Fin m) (Fin m) ℝ}
    (hA : A ∈ orthogonalGroup (Fin m) ℝ) (hdet : A.det = 1) : ∃ v ≠ 0, A *ᵥ v = v := by
  obtain ⟨v, hv, h⟩ := exists_mulVec_eq_zero_iff.2 (det_sub_one_eq_zero hm hA hdet)
  refine ⟨v, hv, ?_⟩
  rw [sub_mulVec, one_mulVec, sub_eq_zero] at h
  exact h

/-- The determinant of an orthogonal matrix is ±1. -/
theorem det_eq_one_or_neg_one {m : ℕ} {A : Matrix (Fin m) (Fin m) ℝ}
    (hA : A ∈ orthogonalGroup (Fin m) ℝ) : A.det = 1 ∨ A.det = -1 := by
  have h : A.det * A.det = 1 := by
    have := congrArg det ((mem_orthogonalGroup_iff _ _).1 hA)
    rwa [det_mul, det_transpose, det_one] at this
  rcases mul_self_eq_one_iff.1 h with h | h
  · exact Or.inl h
  · exact Or.inr h

/-- The step behind the corrected 28.21 a): for m = n + 1 odd (n even), a set
Γ of orthogonal matrices closed under products, every element of which other
than E fixes no nonzero vector (Γ acts freely on Sⁿ), is contained in
{E, −E}. -/
theorem eq_one_or_neg_one {m : ℕ} (hm : Odd m) {Γ : Set (Matrix (Fin m) (Fin m) ℝ)}
    (hO : ∀ g ∈ Γ, g ∈ orthogonalGroup (Fin m) ℝ) (hmul : ∀ g ∈ Γ, ∀ h ∈ Γ, g * h ∈ Γ)
    (hfree : ∀ g ∈ Γ, g ≠ 1 → ∀ v, g *ᵥ v = v → v = 0) :
    ∀ g ∈ Γ, g = 1 ∨ g = -1 := by
  -- an element of determinant 1 is E
  have hdet1 : ∀ g ∈ Γ, g.det = 1 → g = 1 := by
    intro g hg hdet
    by_contra hne
    obtain ⟨v, hv, hfix⟩ := exists_fixed hm (hO g hg) hdet
    exact hv (hfree g hg hne v hfix)
  intro g hg
  by_cases hg1 : g = 1
  · exact Or.inl hg1
  right
  -- det g = −1, so det g² = 1 and g² = E
  have hdet : g.det = -1 := by
    rcases det_eq_one_or_neg_one (hO g hg) with h | h
    · exact absurd (hdet1 g hg h) hg1
    · exact h
  have hsq : g * g = 1 := hdet1 _ (hmul g hg g hg) (by rw [det_mul, hdet]; norm_num)
  -- v + g v is fixed by g, hence zero: g v = −v
  ext i j
  have hw : g *ᵥ (Pi.single j 1 + g *ᵥ Pi.single j 1) = Pi.single j 1 + g *ᵥ Pi.single j 1 := by
    rw [mulVec_add, mulVec_mulVec, hsq, one_mulVec, add_comm]
  have h0 := congrFun (hfree g hg hg1 _ hw) i
  have hcol : (g *ᵥ Pi.single j 1) i = g i j := by simp [mulVec_single]
  simp only [Pi.add_apply, hcol, Pi.zero_apply] at h0
  rw [neg_apply, one_apply]
  split_ifs with hij
  · subst hij
    simp only [Pi.single_eq_same] at h0
    linarith
  · simp only [Pi.single_eq_of_ne hij] at h0
    linarith

/-- The rotation by 2π/3 of the plane. -/
noncomputable def R : Matrix (Fin 2) (Fin 2) ℝ :=
  !![-1 / 2, -(√3 / 2); √3 / 2, -1 / 2]

/-- g = diag(R(2π/3), R(2π/3)) acting on ℝ⁴ = ℝ² ⊕ ℝ². -/
noncomputable def g : Matrix (Fin 2 ⊕ Fin 2) (Fin 2 ⊕ Fin 2) ℝ := fromBlocks R 0 0 R

theorem sqrt3_sq : √3 * √3 = (3 : ℝ) := Real.mul_self_sqrt (by norm_num)

theorem R_mul_transpose : R * Rᵀ = 1 := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [R, mul_apply, Fin.sum_univ_two, one_apply] <;> nlinarith [sqrt3_sq]

theorem R_det : R.det = 1 := by
  rw [det_fin_two]
  simp [R]
  nlinarith [sqrt3_sq]

theorem R_sq : R * R = !![-1 / 2, √3 / 2; -(√3 / 2), -1 / 2] := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [R, mul_apply, Fin.sum_univ_two] <;> nlinarith [sqrt3_sq]

theorem R_cube : R * R * R = 1 := by
  rw [R_sq]
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [R, mul_apply, Fin.sum_univ_two, one_apply] <;> nlinarith [sqrt3_sq]

theorem det_R_sub_one : (R - 1).det = 3 := by
  rw [det_fin_two]
  simp [R, one_apply]
  nlinarith [sqrt3_sq]

theorem det_R_mul_R_sub_one : (R * R - 1).det = 3 := by
  rw [R_sq, det_fin_two]
  simp [one_apply]
  nlinarith [sqrt3_sq]

theorem fromBlocks_sub_one (A B : Matrix (Fin 2) (Fin 2) ℝ) :
    fromBlocks A 0 0 B - 1 = fromBlocks (A - 1) 0 0 (B - 1) := by
  rw [← fromBlocks_one]
  ext (i | i) (j | j) <;> simp [one_apply]

/-- g is a rotation of ℝ⁴: g gᵀ = E, det g = 1. -/
theorem g_mem : g ∈ specialOrthogonalGroup (Fin 2 ⊕ Fin 2) ℝ := by
  refine (mem_specialOrthogonalGroup_iff).2 ⟨?_, ?_⟩
  · rw [mem_orthogonalGroup_iff, g, fromBlocks_transpose, fromBlocks_multiply]
    simp [R_mul_transpose, fromBlocks_one]
  · rw [g, det_fromBlocks_zero₂₁, R_det, one_mul]

theorem g_cube : g * g * g = 1 := by
  rw [g, fromBlocks_multiply, fromBlocks_multiply]
  simp [R_cube, fromBlocks_one]

theorem g_ne_one : g ≠ 1 := by
  intro h
  have h1 := congrFun (congrFun h (Sum.inl 0)) (Sum.inl 0)
  simp [g, R] at h1
  norm_num at h1

/-- Neither g nor g² fixes a nonzero vector of ℝ⁴: ℤ₃ = {E, g, g²} acts freely
on S³, in dimension 3 = n, odd. -/
theorem g_free : (∀ v, g *ᵥ v = v → v = 0) ∧ ∀ v, (g * g) *ᵥ v = v → v = 0 := by
  have key : ∀ (M : Matrix (Fin 2 ⊕ Fin 2) (Fin 2 ⊕ Fin 2) ℝ), (M - 1).det ≠ 0 →
      ∀ v, M *ᵥ v = v → v = 0 := by
    intro M hM v hv
    by_contra hne
    apply hM
    refine exists_mulVec_eq_zero_iff.1 ⟨v, hne, ?_⟩
    rw [sub_mulVec, one_mulVec, hv, sub_self]
  refine ⟨key g ?_, key (g * g) ?_⟩
  · rw [g, fromBlocks_sub_one, det_fromBlocks_zero₂₁, det_R_sub_one]
    norm_num
  · rw [g, fromBlocks_multiply]
    simp only [Matrix.mul_zero, Matrix.zero_mul, add_zero, zero_add]
    rw [fromBlocks_sub_one, det_fromBlocks_zero₂₁, det_R_mul_R_sub_one]
    norm_num

end MishchenkoFomenko.Sec28.EvenSpaceForms

#print axioms MishchenkoFomenko.Sec28.EvenSpaceForms.det_sub_one_eq_zero
#print axioms MishchenkoFomenko.Sec28.EvenSpaceForms.exists_fixed
#print axioms MishchenkoFomenko.Sec28.EvenSpaceForms.det_eq_one_or_neg_one
#print axioms MishchenkoFomenko.Sec28.EvenSpaceForms.eq_one_or_neg_one
#print axioms MishchenkoFomenko.Sec28.EvenSpaceForms.sqrt3_sq
#print axioms MishchenkoFomenko.Sec28.EvenSpaceForms.R_mul_transpose
#print axioms MishchenkoFomenko.Sec28.EvenSpaceForms.R_det
#print axioms MishchenkoFomenko.Sec28.EvenSpaceForms.R_sq
#print axioms MishchenkoFomenko.Sec28.EvenSpaceForms.R_cube
#print axioms MishchenkoFomenko.Sec28.EvenSpaceForms.det_R_sub_one
#print axioms MishchenkoFomenko.Sec28.EvenSpaceForms.det_R_mul_R_sub_one
#print axioms MishchenkoFomenko.Sec28.EvenSpaceForms.fromBlocks_sub_one
#print axioms MishchenkoFomenko.Sec28.EvenSpaceForms.g_mem
#print axioms MishchenkoFomenko.Sec28.EvenSpaceForms.g_cube
#print axioms MishchenkoFomenko.Sec28.EvenSpaceForms.g_ne_one
#print axioms MishchenkoFomenko.Sec28.EvenSpaceForms.g_free
