/-
Book: A. S. Mishchenko, Yu. P. Solov'ev, A. T. Fomenko, Sbornik zadach po
differentsial'noi geometrii i topologii, 2nd ed., Fizmatlit, 2004: § 15,
problem 15.18 р) (p. 103) and its answer (p. 309), as corrected: for
f(z) = 1/z³ − 1/(z − i)³ the derivative is f′(z) = −3/z⁴ + 3/(z − i)⁴, and
the singular points of the flows grad Re f, grad Im f other than the poles
0 and i are the three zeros i/2, (−1 + i)/2, (1 + i)/2 of f′ (printed:
f′(z) = −3/z⁴ + 1/(z − i)⁴ with four zeros).

Notation.  `fDeriv z` is the expression −3/z⁴ + 3/(z − i)⁴ of the corrected
answer; the fields are written through it by the Cauchy–Riemann equations,
grad Re f = (Re f′, −Im f′) and grad Im f = (Im f′, Re f′) (`gradRe`,
`gradIm`).

What is proved:
* `fourth_powers_sub`: z⁴ − (z − i)⁴ = 4i (z − i/2)(z − (1 + i)/2)(z − (−1 + i)/2);
* `fDeriv_eq_zero_iff`: for z ≠ 0, i, f′(z) = 0 exactly at the three points;
* `criticalSet_eq`: the set {z ≠ 0, i : f′(z) = 0} is {i/2, (−1 + i)/2,
  (1 + i)/2}, and `criticalSet_ncard`: it has exactly three elements (the
  printed answer, with 1/(z − i)⁴ in f′, lists four points);
* `gradRe_zeros`, `gradIm_zeros`: the same set is the zero set of each of
  the two fields off the poles;
* `printed_point_not_critical`: the first printed point i∜3/(∜3 − 1) is
  not a zero of f′ (for every real t > 0 with t⁴ = 3).

Not covered: the derivative of f (the formula of the corrected answer; the
complex derivative is not formalized here), the Cauchy–Riemann form of the
gradients, the indices and the phase portraits of the flows.
-/
import Mathlib.Analysis.Complex.Basic
import Mathlib.Data.Set.Card
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.LinearCombination

namespace MishchenkoFomenko.Sec15.CriticalPoints

open Complex

/-- The derivative of `f(z) = 1/z³ − 1/(z − i)³` as in the corrected answer. -/
noncomputable def fDeriv (z : ℂ) : ℂ := -3 / z ^ 4 + 3 / (z - I) ^ 4

/-- `grad Re f = (Re f′, −Im f′)` (Cauchy–Riemann), as a point of `ℝ²`. -/
noncomputable def gradRe (z : ℂ) : ℝ × ℝ := ((fDeriv z).re, -(fDeriv z).im)

/-- `grad Im f = (Im f′, Re f′)` (Cauchy–Riemann), as a point of `ℝ²`. -/
noncomputable def gradIm (z : ℂ) : ℝ × ℝ := ((fDeriv z).im, (fDeriv z).re)

/-- The zeros of `f′` in the domain `z ≠ 0, i` of `f`. -/
def criticalSet : Set ℂ := {z | z ≠ 0 ∧ z ≠ I ∧ fDeriv z = 0}

theorem fourth_powers_sub (z : ℂ) :
    z ^ 4 - (z - I) ^ 4 = 4 * I * (z - I / 2) * (z - (1 + I) / 2) * (z - (-1 + I) / 2) := by
  linear_combination (z * I - I ^ 2 / 2) * I_sq

theorem fDeriv_eq_zero_iff {z : ℂ} (h0 : z ≠ 0) (hi : z ≠ I) :
    fDeriv z = 0 ↔ z = I / 2 ∨ z = (-1 + I) / 2 ∨ z = (1 + I) / 2 := by
  have hzi : z - I ≠ 0 := sub_ne_zero.mpr hi
  have h4 : fDeriv z = 3 * (z ^ 4 - (z - I) ^ 4) / (z ^ 4 * (z - I) ^ 4) := by
    unfold fDeriv
    field_simp
    ring
  rw [h4, div_eq_zero_iff, fourth_powers_sub]
  have hden : z ^ 4 * (z - I) ^ 4 ≠ 0 := mul_ne_zero (pow_ne_zero 4 h0) (pow_ne_zero 4 hzi)
  simp only [hden, or_false, mul_eq_zero, sub_eq_zero, I_ne_zero]
  norm_num
  tauto

theorem criticalSet_eq : criticalSet = {I / 2, (-1 + I) / 2, (1 + I) / 2} := by
  ext z
  simp only [criticalSet, Set.mem_ofPred_eq, Set.mem_insert_iff, Set.mem_singleton_iff]
  constructor
  · rintro ⟨h0, hi, h⟩
    exact (fDeriv_eq_zero_iff h0 hi).1 h
  · intro h
    have h0 : z ≠ 0 := by
      rcases h with rfl | rfl | rfl <;> simp [Complex.ext_iff]
    have hi : z ≠ I := by
      rcases h with rfl | rfl | rfl <;> simp [Complex.ext_iff]
    exact ⟨h0, hi, (fDeriv_eq_zero_iff h0 hi).2 h⟩

theorem criticalSet_ncard : criticalSet.ncard = 3 := by
  rw [criticalSet_eq, Set.ncard_eq_three]
  refine ⟨_, _, _, ?_, ?_, ?_, rfl⟩ <;> norm_num [Complex.ext_iff]

theorem gradRe_zeros : {z : ℂ | z ≠ 0 ∧ z ≠ I ∧ gradRe z = 0} =
    {I / 2, (-1 + I) / 2, (1 + I) / 2} := by
  rw [← criticalSet_eq]
  ext z
  simp [criticalSet, gradRe, Prod.ext_iff, Complex.ext_iff]

theorem gradIm_zeros : {z : ℂ | z ≠ 0 ∧ z ≠ I ∧ gradIm z = 0} =
    {I / 2, (-1 + I) / 2, (1 + I) / 2} := by
  rw [← criticalSet_eq]
  ext z
  simp only [criticalSet, gradIm, Set.mem_ofPred_eq, Prod.ext_iff, Complex.ext_iff,
    Prod.fst_zero, Prod.snd_zero, zero_re, zero_im]
  tauto

/-- The first point of the printed answer, `i∜3/(∜3 − 1)`, is not a zero of
`f′`: the only purely imaginary zero is `i/2`. -/
theorem printed_point_not_critical (t : ℝ) (ht : 0 < t) (ht4 : t ^ 4 = 3) :
    I * t / (t - 1) ∉ criticalSet := by
  have ht1 : t - 1 ≠ 0 := by
    intro h
    have : t = 1 := by linarith
    subst this
    norm_num at ht4
  have hpt : I * t / (t - 1) = ((t / (t - 1) : ℝ) : ℂ) * I := by
    push_cast
    ring
  rw [criticalSet_eq, hpt]
  simp only [Set.mem_insert_iff, Set.mem_singleton_iff, Complex.ext_iff, re_ofReal_mul,
    I_re, mul_zero, im_ofReal_mul, I_im, mul_one]
  norm_num
  intro h
  field_simp at h
  linarith

end MishchenkoFomenko.Sec15.CriticalPoints

#print axioms MishchenkoFomenko.Sec15.CriticalPoints.fourth_powers_sub
#print axioms MishchenkoFomenko.Sec15.CriticalPoints.fDeriv_eq_zero_iff
#print axioms MishchenkoFomenko.Sec15.CriticalPoints.criticalSet_eq
#print axioms MishchenkoFomenko.Sec15.CriticalPoints.criticalSet_ncard
#print axioms MishchenkoFomenko.Sec15.CriticalPoints.gradRe_zeros
#print axioms MishchenkoFomenko.Sec15.CriticalPoints.gradIm_zeros
#print axioms MishchenkoFomenko.Sec15.CriticalPoints.printed_point_not_critical
