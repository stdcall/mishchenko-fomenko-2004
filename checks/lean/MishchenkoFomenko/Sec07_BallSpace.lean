/-
Book: A. S. Mishchenko, Yu. P. Solov'ev, A. T. Fomenko, Sbornik zadach po
differentsial'noi geometrii i topologii, 2nd ed., Fizmatlit, 2004: § 7,
problem 7.8 (p. 52), as corrected: the formulas
  yᵏ = ε xᵏ/√(ε² − (x¹)² − … − (xⁿ)²),  xᵏ = ε yᵏ/√(ε² + (y¹)² + … + (yⁿ)²)
give mutually inverse diffeomorphisms of ℝⁿ and the open ball of radius ε
centred at the origin of ℝⁿ.  Printed: yᵏ = xᵏ/√(ε² − (x¹)² − … − (xⁿ)²),
xᵏ = yᵏ/√(ε² + (y¹)² − … − (yⁿ)²).

Notation.  The maps are written in a real normed space E as
`toSpace ε x = (ε/√(ε² − |x|²)) x` and `toBall ε y = (ε/√(ε² + |y|²)) y`;
for E = ℝⁿ with the Euclidean norm (`EuclideanSpace ℝ (Fin n)`)
`toSpace_apply` and `toBall_apply` give the coordinate formulas of the book.

What is proved, for ε > 0:
* `norm_toBall_lt`: toBall maps E into the open ball |x| < ε;
* `toSpace_toBall`: toSpace ∘ toBall is the identity of E;
* `toBall_toSpace`: toBall ∘ toSpace is the identity of the ball;
* `ballHomeomorph`: hence (both maps being continuous) a homeomorphism of
  the open ball onto E given by these formulas;
* `printed_not_inverse`: the printed pair (mixed signs, no factor ε) is not
  mutually inverse: n = 2, ε = 1, x = (1/2, 1/2);
* `signFixed_inverse_iff`: with the signs fixed but without the factor ε,
  the second map inverts the first exactly when ε = 1 (E ≠ 0).

Not covered: smoothness of the two maps, so of «diffeomorphism» only the
homeomorphism given by these explicit, mutually inverse formulas is proved.
-/
import Mathlib.Analysis.InnerProductSpace.PiL2
import Mathlib.Analysis.Real.Sqrt
import Mathlib.Topology.Homeomorph.Defs

namespace MishchenkoFomenko.Sec07.BallSpace

variable {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E] {ε : ℝ}

/-- `y = ε x/√(ε² − |x|²)`: from the ball of radius `ε` to the space. -/
noncomputable def toSpace (ε : ℝ) (x : E) : E := (ε / √(ε ^ 2 - ‖x‖ ^ 2)) • x

/-- `x = ε y/√(ε² + |y|²)`: from the space to the ball of radius `ε`. -/
noncomputable def toBall (ε : ℝ) (y : E) : E := (ε / √(ε ^ 2 + ‖y‖ ^ 2)) • y

theorem norm_toBall_sq (y : E) :
    ‖toBall ε y‖ ^ 2 = ε ^ 2 * ‖y‖ ^ 2 / (ε ^ 2 + ‖y‖ ^ 2) := by
  have hpos : 0 ≤ ε ^ 2 + ‖y‖ ^ 2 := by positivity
  rw [toBall, norm_smul, mul_pow, Real.norm_eq_abs, sq_abs, div_pow, Real.sq_sqrt hpos]
  ring

theorem norm_toSpace_sq {x : E} (hx : ‖x‖ < ε) :
    ‖toSpace ε x‖ ^ 2 = ε ^ 2 * ‖x‖ ^ 2 / (ε ^ 2 - ‖x‖ ^ 2) := by
  have hpos : 0 ≤ ε ^ 2 - ‖x‖ ^ 2 := by nlinarith [norm_nonneg x]
  rw [toSpace, norm_smul, mul_pow, Real.norm_eq_abs, sq_abs, div_pow, Real.sq_sqrt hpos]
  ring

/-- `toBall` maps the space into the open ball of radius `ε`. -/
theorem norm_toBall_lt (hε : 0 < ε) (y : E) : ‖toBall ε y‖ < ε := by
  have hpos : 0 < ε ^ 2 + ‖y‖ ^ 2 := by positivity
  have h : ‖toBall ε y‖ ^ 2 < ε ^ 2 := by
    rw [norm_toBall_sq, div_lt_iff₀ hpos]
    nlinarith [pow_pos hε 2]
  nlinarith [norm_nonneg (toBall ε y)]

/-- `toBall` followed by `toSpace` is the identity of the space. -/
theorem toSpace_toBall (hε : 0 < ε) (y : E) : toSpace ε (toBall ε y) = y := by
  have hpos : 0 < ε ^ 2 + ‖y‖ ^ 2 := by positivity
  have hs0 : 0 < √(ε ^ 2 + ‖y‖ ^ 2) := Real.sqrt_pos.mpr hpos
  have hss : √(ε ^ 2 + ‖y‖ ^ 2) ^ 2 = ε ^ 2 + ‖y‖ ^ 2 := Real.sq_sqrt hpos.le
  have hdiff : ε ^ 2 - ‖toBall ε y‖ ^ 2 = (ε ^ 2 / √(ε ^ 2 + ‖y‖ ^ 2)) ^ 2 := by
    rw [norm_toBall_sq, div_pow, hss]
    field_simp
    ring
  have hsq : √(ε ^ 2 - ‖toBall ε y‖ ^ 2) = ε ^ 2 / √(ε ^ 2 + ‖y‖ ^ 2) := by
    rw [hdiff, Real.sqrt_sq (by positivity)]
  rw [toSpace, hsq, toBall, smul_smul]
  conv_rhs => rw [← one_smul ℝ y]
  congr 1
  field_simp

/-- `toSpace` followed by `toBall` is the identity of the ball of radius `ε`. -/
theorem toBall_toSpace (hε : 0 < ε) {x : E} (hx : ‖x‖ < ε) : toBall ε (toSpace ε x) = x := by
  have hpos : 0 < ε ^ 2 - ‖x‖ ^ 2 := by nlinarith [norm_nonneg x]
  have hr0 : 0 < √(ε ^ 2 - ‖x‖ ^ 2) := Real.sqrt_pos.mpr hpos
  have hrr : √(ε ^ 2 - ‖x‖ ^ 2) ^ 2 = ε ^ 2 - ‖x‖ ^ 2 := Real.sq_sqrt hpos.le
  have hsum : ε ^ 2 + ‖toSpace ε x‖ ^ 2 = (ε ^ 2 / √(ε ^ 2 - ‖x‖ ^ 2)) ^ 2 := by
    rw [norm_toSpace_sq hx, div_pow, hrr]
    field_simp
    ring
  have hsq : √(ε ^ 2 + ‖toSpace ε x‖ ^ 2) = ε ^ 2 / √(ε ^ 2 - ‖x‖ ^ 2) := by
    rw [hsum, Real.sqrt_sq (by positivity)]
  rw [toBall, hsq, toSpace, smul_smul]
  conv_rhs => rw [← one_smul ℝ x]
  congr 1
  field_simp

/-- The open ball of radius `ε` and the space are homeomorphic by the
mutually inverse maps `toSpace ε` and `toBall ε`. -/
noncomputable def ballHomeomorph (hε : 0 < ε) : Metric.ball (0 : E) ε ≃ₜ E where
  toFun x := toSpace ε (x : E)
  invFun y := ⟨toBall ε y, mem_ball_zero_iff.mpr (norm_toBall_lt hε y)⟩
  left_inv x := Subtype.ext (toBall_toSpace hε (mem_ball_zero_iff.mp x.2))
  right_inv y := toSpace_toBall hε y
  continuous_toFun := by
    unfold toSpace
    refine Continuous.smul (Continuous.div continuous_const (Continuous.sqrt ?_) ?_)
      continuous_subtype_val
    · fun_prop
    · intro x
      have hx : ‖(x : E)‖ < ε := mem_ball_zero_iff.mp x.2
      exact (Real.sqrt_pos.mpr (by nlinarith [norm_nonneg (x : E)])).ne'
  continuous_invFun := by
    refine Continuous.subtype_mk ?_ _
    unfold toBall
    exact Continuous.smul (Continuous.div continuous_const (Continuous.sqrt (by fun_prop))
      fun y => (Real.sqrt_pos.mpr (by positivity)).ne') continuous_id

theorem ballHomeomorph_apply (hε : 0 < ε) (x : Metric.ball (0 : E) ε) :
    ballHomeomorph hε x = toSpace ε (x : E) := rfl

theorem ballHomeomorph_symm_apply (hε : 0 < ε) (y : E) :
    ((ballHomeomorph hε).symm y : E) = toBall ε y := rfl

/-- The first formula in coordinates: `yᵏ = ε xᵏ/√(ε² − (x¹)² − … − (xⁿ)²)`. -/
theorem toSpace_apply {n : ℕ} (x : EuclideanSpace ℝ (Fin n)) (k : Fin n) :
    toSpace ε x k = ε * x k / √(ε ^ 2 - ∑ i, x i ^ 2) := by
  rw [toSpace, PiLp.smul_apply, EuclideanSpace.real_norm_sq_eq, smul_eq_mul]
  ring

/-- The second formula in coordinates: `xᵏ = ε yᵏ/√(ε² + (y¹)² + … + (yⁿ)²)`. -/
theorem toBall_apply {n : ℕ} (y : EuclideanSpace ℝ (Fin n)) (k : Fin n) :
    toBall ε y k = ε * y k / √(ε ^ 2 + ∑ i, y i ^ 2) := by
  rw [toBall, PiLp.smul_apply, EuclideanSpace.real_norm_sq_eq, smul_eq_mul]
  ring

/-- The printed first formula for `n = 2`: `yᵏ = xᵏ/√(ε² − (x¹)² − (x²)²)`. -/
noncomputable def printedToSpace (ε : ℝ) (x : ℝ × ℝ) : ℝ × ℝ :=
  (x.1 / √(ε ^ 2 - x.1 ^ 2 - x.2 ^ 2), x.2 / √(ε ^ 2 - x.1 ^ 2 - x.2 ^ 2))

/-- The printed second formula for `n = 2`: `xᵏ = yᵏ/√(ε² + (y¹)² − (y²)²)`. -/
noncomputable def printedToBall (ε : ℝ) (y : ℝ × ℝ) : ℝ × ℝ :=
  (y.1 / √(ε ^ 2 + y.1 ^ 2 - y.2 ^ 2), y.2 / √(ε ^ 2 + y.1 ^ 2 - y.2 ^ 2))

/-- The printed pair is not mutually inverse: `n = 2`, `ε = 1`,
`x = (1/2, 1/2)` (a point of the unit ball). -/
theorem printed_not_inverse : printedToBall 1 (printedToSpace 1 (1 / 2, 1 / 2)) ≠ (1 / 2, 1 / 2) := by
  have h : (1 : ℝ) ^ 2 - (1 / 2) ^ 2 - (1 / 2) ^ 2 = 1 / 2 := by norm_num
  have hs0 : 0 < √(1 / 2 : ℝ) := Real.sqrt_pos.mpr (by norm_num)
  have hss : √(1 / 2 : ℝ) ^ 2 = 1 / 2 := Real.sq_sqrt (by norm_num)
  intro h1
  simp only [printedToBall, printedToSpace, Prod.mk.injEq, and_self] at h1
  rw [h, add_sub_cancel_right, one_pow, Real.sqrt_one, div_one, div_eq_iff hs0.ne'] at h1
  nlinarith

/-- The first formula with the signs fixed but without the factor `ε`. -/
noncomputable def signFixedToSpace (ε : ℝ) (x : E) : E := (1 / √(ε ^ 2 - ‖x‖ ^ 2)) • x

/-- The second formula with the signs fixed but without the factor `ε`. -/
noncomputable def signFixedToBall (ε : ℝ) (y : E) : E := (1 / √(ε ^ 2 + ‖y‖ ^ 2)) • y

/-- Without the factor `ε` (signs fixed) the second map inverts the first on the
ball exactly when `ε = 1`. -/
theorem signFixed_inverse_iff [Nontrivial E] (hε : 0 < ε) :
    (∀ x : E, ‖x‖ < ε → signFixedToBall ε (signFixedToSpace ε x) = x) ↔ ε = 1 := by
  constructor
  · intro h
    obtain ⟨v, hv⟩ := exists_ne (0 : E)
    have hv0 : 0 < ‖v‖ := norm_pos_iff.mpr hv
    set x : E := (ε / (2 * ‖v‖)) • v with hxdef
    have hxn : ‖x‖ = ε / 2 := by
      rw [hxdef, norm_smul, Real.norm_eq_abs, abs_of_pos (by positivity)]
      field_simp
    have hx0 : x ≠ 0 := by
      intro h0
      rw [h0, norm_zero] at hxn
      linarith
    have hfix := h x (by rw [hxn]; linarith)
    simp only [signFixedToBall, signFixedToSpace, smul_smul] at hfix
    rw [norm_smul, hxn] at hfix
    have hrad : 0 < ε ^ 2 - (ε / 2) ^ 2 := by nlinarith
    have hr0 : 0 < √(ε ^ 2 - (ε / 2) ^ 2) := Real.sqrt_pos.mpr hrad
    have hr2 : √(ε ^ 2 - (ε / 2) ^ 2) ^ 2 = ε ^ 2 - (ε / 2) ^ 2 := Real.sq_sqrt hrad.le
    rw [Real.norm_eq_abs, abs_of_pos (by positivity)] at hfix
    have h13 : (1 / √(ε ^ 2 - (ε / 2) ^ 2) * (ε / 2)) ^ 2 = 1 / 3 := by
      rw [mul_pow, div_pow, hr2]
      field_simp
      ring
    rw [h13] at hfix
    have hq0 : 0 < √(ε ^ 2 + 1 / 3) := Real.sqrt_pos.mpr (by positivity)
    have hq2 : √(ε ^ 2 + 1 / 3) ^ 2 = ε ^ 2 + 1 / 3 := Real.sq_sqrt (by positivity)
    have hc : 1 / √(ε ^ 2 + 1 / 3) * (1 / √(ε ^ 2 - (ε / 2) ^ 2)) = 1 :=
      smul_left_injective ℝ hx0 (hfix.trans (one_smul ℝ x).symm)
    have hqr : √(ε ^ 2 + 1 / 3) * √(ε ^ 2 - (ε / 2) ^ 2) = 1 := by
      rwa [one_div_mul_one_div, one_div, inv_eq_one] at hc
    have hprod : (ε ^ 2 + 1 / 3) * (ε ^ 2 - (ε / 2) ^ 2) = 1 := by
      rw [← hq2, ← hr2, ← mul_pow, hqr, one_pow]
    have hfac : (ε - 1) * ((ε + 1) * (3 * ε ^ 2 + 4)) = 0 := by
      linear_combination 4 * hprod
    rcases mul_eq_zero.mp hfac with h1 | h1
    · linarith
    · nlinarith
  · rintro rfl x hx
    have h := toBall_toSpace one_pos hx
    simpa [toBall, toSpace, signFixedToBall, signFixedToSpace] using h

end MishchenkoFomenko.Sec07.BallSpace

#print axioms MishchenkoFomenko.Sec07.BallSpace.norm_toBall_sq
#print axioms MishchenkoFomenko.Sec07.BallSpace.norm_toSpace_sq
#print axioms MishchenkoFomenko.Sec07.BallSpace.norm_toBall_lt
#print axioms MishchenkoFomenko.Sec07.BallSpace.toSpace_toBall
#print axioms MishchenkoFomenko.Sec07.BallSpace.toBall_toSpace
#print axioms MishchenkoFomenko.Sec07.BallSpace.ballHomeomorph
#print axioms MishchenkoFomenko.Sec07.BallSpace.ballHomeomorph_apply
#print axioms MishchenkoFomenko.Sec07.BallSpace.ballHomeomorph_symm_apply
#print axioms MishchenkoFomenko.Sec07.BallSpace.toSpace_apply
#print axioms MishchenkoFomenko.Sec07.BallSpace.toBall_apply
#print axioms MishchenkoFomenko.Sec07.BallSpace.printed_not_inverse
#print axioms MishchenkoFomenko.Sec07.BallSpace.signFixed_inverse_iff
