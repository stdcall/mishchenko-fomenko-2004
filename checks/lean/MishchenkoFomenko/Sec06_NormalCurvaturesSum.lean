/-
Book: A. S. Mishchenko, Yu. P. Solov'ev, A. T. Fomenko, Sbornik zadach po
differentsial'noi geometrii i topologii, 2nd ed., Fizmatlit, 2004: § 6,
problem 6.48 (p. 50; no answer printed), as corrected: for m ⩾ 2, if
k₁, …, kₘ are the normal curvatures of a surface at a point in m directions
dividing the plane into angles π/m, then k₁ + … + kₘ = m H/2 (printed
without the condition m ⩾ 2).

Notation.  As in the book (p. 45), the mean curvature H is the sum of the
principal curvatures κ₁ + κ₂.  Directions are measured by the angle θ from
the first principal direction; m directions dividing the plane into angles
π/m are θⱼ = φ + jπ/m, j = 0, …, m − 1.  Euler's formula gives the normal
curvature in the direction θ as κ₁ cos² θ + κ₂ sin² θ (`normalCurvature`).

What is proved:
* `sum_cos_double`: ∑_{j<m} cos(2φ + 2πj/m) = 0 for m ⩾ 2 (the m-th roots
  of unity e^{2πij/m} sum to 0);
* `sum_cos_sq`, `sum_sin_sq`: ∑_{j<m} cos²(φ + jπ/m) = ∑_{j<m} sin²(φ + jπ/m)
  = m/2 for m ⩾ 2 and every φ;
* `sum_normalCurvature`: the corrected statement, ∑_{j<m} k(φ + jπ/m) = m H/2
  for m ⩾ 2, every φ and all κ₁, κ₂;
* `printed_m_one_iff`: for m = 1 (excluded by the correction) the «sum» is
  k(φ), and k(φ) = H/2 holds for every direction φ exactly when κ₁ = κ₂
  (an umbilic point);
* `not_sumClaim_one`: so the statement without m ⩾ 2 is false
  (m = 1, κ₁ = 1, κ₂ = 0, φ = 0);
* `sumClaim_iff`: the statement (`SumClaim m`: for all κ₁, κ₂, φ) holds
  exactly for m ≠ 1 (for m = 0 both sides are 0).

Not covered: Euler's formula itself (the normal curvature as a function of
the direction, from the second fundamental form) is the input of the proof,
not proved here; nor are the surface, its principal directions and
curvatures formalized.
-/
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Basic
import Mathlib.RingTheory.RootsOfUnity.Complex

namespace MishchenkoFomenko.Sec06.NormalCurvaturesSum

open Real Finset

/-- Euler's formula: the normal curvature in the direction at angle `θ` to
the first principal direction, the principal curvatures being `κ₁`, `κ₂`. -/
noncomputable def normalCurvature (κ₁ κ₂ θ : ℝ) : ℝ :=
  κ₁ * cos θ ^ 2 + κ₂ * sin θ ^ 2

/-- The mean curvature in the convention of the book (p. 45): the sum of the
principal curvatures. -/
def meanCurvature (κ₁ κ₂ : ℝ) : ℝ := κ₁ + κ₂

/-- For `m ⩾ 2` the cosines of the angles `2φ + 2πj/m`, `j < m`, sum to `0`. -/
theorem sum_cos_double (φ : ℝ) {m : ℕ} (hm : 2 ≤ m) :
    ∑ j ∈ range m, cos (2 * φ + 2 * π * j / m) = 0 := by
  have hζ := Complex.isPrimitiveRoot_exp m (by omega)
  have key : ∀ j : ℕ, cos (2 * φ + 2 * π * j / m) =
      (Complex.exp (↑(2 * φ) * Complex.I) *
        Complex.exp (2 * ↑π * Complex.I / ↑m) ^ j).re := by
    intro j
    rw [← Complex.exp_nat_mul, ← Complex.exp_add,
      ← Complex.exp_ofReal_mul_I_re (2 * φ + 2 * π * j / m)]
    congr 3
    push_cast
    ring
  simp_rw [key, ← Complex.re_sum, ← Finset.mul_sum, hζ.geom_sum_eq_zero (by omega),
    mul_zero, Complex.zero_re]

/-- `∑_{j<m} cos²(φ + jπ/m) = m/2` for `m ⩾ 2`. -/
theorem sum_cos_sq (φ : ℝ) {m : ℕ} (hm : 2 ≤ m) :
    ∑ j ∈ range m, cos (φ + j * π / m) ^ 2 = m / 2 := by
  have h : ∀ j : ℕ, cos (φ + j * π / m) ^ 2 = 1 / 2 + 1 / 2 * cos (2 * φ + 2 * π * j / m) := by
    intro j
    rw [cos_sq, show 2 * (φ + j * π / m) = 2 * φ + 2 * π * j / m by ring]
    ring
  simp_rw [h, sum_add_distrib, ← mul_sum, sum_cos_double φ hm]
  simp
  ring

/-- `∑_{j<m} sin²(φ + jπ/m) = m/2` for `m ⩾ 2`. -/
theorem sum_sin_sq (φ : ℝ) {m : ℕ} (hm : 2 ≤ m) :
    ∑ j ∈ range m, sin (φ + j * π / m) ^ 2 = m / 2 := by
  simp_rw [sin_sq, sum_sub_distrib, sum_cos_sq φ hm]
  simp
  ring

/-- Problem 6.48, corrected (`m ⩾ 2`): the normal curvatures in the `m`
directions `φ + jπ/m`, `j < m`, sum to `m H/2`. -/
theorem sum_normalCurvature (κ₁ κ₂ φ : ℝ) {m : ℕ} (hm : 2 ≤ m) :
    ∑ j ∈ range m, normalCurvature κ₁ κ₂ (φ + j * π / m) = m * meanCurvature κ₁ κ₂ / 2 := by
  simp only [normalCurvature, meanCurvature, sum_add_distrib, ← mul_sum,
    sum_cos_sq φ hm, sum_sin_sq φ hm]
  ring

/-- The statement of problem 6.48 for a given number `m` of directions, for
every surface point (all `κ₁`, `κ₂`) and every position `φ` of the directions. -/
def SumClaim (m : ℕ) : Prop :=
  ∀ κ₁ κ₂ φ : ℝ, ∑ j ∈ range m, normalCurvature κ₁ κ₂ (φ + j * π / m) =
    m * meanCurvature κ₁ κ₂ / 2

/-- The case `m = 1` (excluded by the correction): the «sum» is the single
normal curvature `k(φ)`, and it equals `H/2` in every direction `φ` exactly
when `κ₁ = κ₂`, i.e. at an umbilic point. -/
theorem printed_m_one_iff (κ₁ κ₂ : ℝ) :
    (∀ φ : ℝ, ∑ j ∈ range 1, normalCurvature κ₁ κ₂ (φ + j * π / (1 : ℕ)) =
      (1 : ℕ) * meanCurvature κ₁ κ₂ / 2) ↔ κ₁ = κ₂ := by
  simp only [sum_range_one, Nat.cast_zero, zero_mul, zero_div, add_zero, Nat.cast_one,
    one_mul, normalCurvature, meanCurvature]
  constructor
  · intro h
    have h0 := h 0
    simp only [cos_zero, sin_zero] at h0
    linarith
  · rintro rfl φ
    have := sin_sq_add_cos_sq φ
    linear_combination κ₁ * this

/-- Without `m ⩾ 2` the statement is false: it fails for `m = 1`
(`κ₁ = 1`, `κ₂ = 0`, `φ = 0`). -/
theorem not_sumClaim_one : ¬ SumClaim 1 := by
  intro h
  have := (printed_m_one_iff 1 0).1 (h 1 0)
  norm_num at this

/-- The statement holds for every `m ⩾ 2` (problem 6.48 as corrected) and fails
for `m = 1`; for `m = 0` both sides are `0` (no directions). -/
theorem sumClaim_iff (m : ℕ) : SumClaim m ↔ m ≠ 1 := by
  constructor
  · rintro h rfl
    exact not_sumClaim_one h
  · intro hm κ₁ κ₂ φ
    rcases Nat.lt_or_ge m 2 with h2 | h2
    · obtain rfl : m = 0 := by omega
      simp
    · exact sum_normalCurvature κ₁ κ₂ φ h2

end MishchenkoFomenko.Sec06.NormalCurvaturesSum

#print axioms MishchenkoFomenko.Sec06.NormalCurvaturesSum.sum_cos_double
#print axioms MishchenkoFomenko.Sec06.NormalCurvaturesSum.sum_cos_sq
#print axioms MishchenkoFomenko.Sec06.NormalCurvaturesSum.sum_sin_sq
#print axioms MishchenkoFomenko.Sec06.NormalCurvaturesSum.sum_normalCurvature
#print axioms MishchenkoFomenko.Sec06.NormalCurvaturesSum.printed_m_one_iff
#print axioms MishchenkoFomenko.Sec06.NormalCurvaturesSum.not_sumClaim_one
#print axioms MishchenkoFomenko.Sec06.NormalCurvaturesSum.sumClaim_iff
