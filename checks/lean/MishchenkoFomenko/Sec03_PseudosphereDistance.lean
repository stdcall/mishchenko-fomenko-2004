/-
Book: A. S. Mishchenko, Yu. P. Solov'ev, A. T. Fomenko, Sbornik zadach po
differentsial'noi geometrii i topologii, 2nd ed., Fizmatlit, 2004: § 3,
problem 3.2 з) (p. 21), as corrected: the length ρ of the segment of a line
joining the points with radius vectors a and b of the upper half of the
pseudosphere ⟨x, x⟩ = −1 in the pseudo-Euclidean space with
ds² = −dt² + dx² + dy² is given by ch ρ = −⟨a, b⟩ (printed: ch ρ = ⟨a, b⟩).

Notation.  The pseudo-Euclidean space is ℝ × V for a real inner product
space V (V = ℝ² is the book's ℝ³₁ with coordinates (t, x, y); V = ℝⁿ gives
ℝⁿ⁺¹₁), with ⟨(t, v), (s, w)⟩ = −t s + (v, w) (`pairing`).  The upper half
of the pseudosphere is ⟨a, a⟩ = −1, t > 0 (`UpperSheet`).

What is proved, for a = (t, v) and b = (s, w) on the upper half:
* `one_add_norm_mul_le`: 1 + |v| |w| ⩽ t s;
* `pairing_le_neg_one`: ⟨a, b⟩ ⩽ −1 (the reverse Cauchy–Schwarz
  inequality: −⟨a, b⟩ ⩾ 1, so −⟨a, b⟩ is the hyperbolic cosine of a number
  ρ ⩾ 0);
* `pairing_eq_neg_one_iff`: ⟨a, b⟩ = −1 exactly when a = b (so ρ = 0 only
  for a = b);
* `printed_formula_false`: ch ρ ≠ ⟨a, b⟩ for every real ρ and all a, b on
  the upper half, since ch ρ ⩾ 1: the printed formula never holds;
* `book_inequality`: the first two statements in the coordinates (t, x, y)
  of ℝ³₁ with ⟨p, q⟩ = −t t′ + x x′ + y y′.

Not covered: the induced metric of the pseudosphere, its lines and the
length of their segments, hence the formula ch ρ = −⟨a, b⟩ itself (checked
in Sage along a geodesic and against the half-plane model).
-/
import Mathlib.Analysis.InnerProductSpace.PiL2
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Basic

namespace MishchenkoFomenko.Sec03.PseudosphereDistance

variable {V : Type*} [NormedAddCommGroup V] [InnerProductSpace ℝ V]

/-- The pseudo-Euclidean scalar product `−t s + (v, w)` of `a = (t, v)` and
`b = (s, w)` in `ℝ × V`. -/
def pairing (a b : ℝ × V) : ℝ := -(a.1 * b.1) + inner ℝ a.2 b.2

/-- The upper half of the pseudosphere of imaginary radius: `⟨a, a⟩ = −1`,
`t > 0`. -/
def UpperSheet (a : ℝ × V) : Prop := pairing a a = -1 ∧ 0 < a.1

/-- On the upper half `t² = 1 + |v|²`. -/
theorem UpperSheet.sq_fst {a : ℝ × V} (ha : UpperSheet a) : a.1 ^ 2 = 1 + ‖a.2‖ ^ 2 := by
  have h := ha.1
  unfold pairing at h
  rw [real_inner_self_eq_norm_sq] at h
  linarith

/-- `1 + |v| |w| ⩽ t s`: `(t s)² = (1 + |v| |w|)² + (|v| − |w|)²`. -/
theorem one_add_norm_mul_le {a b : ℝ × V} (ha : UpperSheet a) (hb : UpperSheet b) :
    1 + ‖a.2‖ * ‖b.2‖ ≤ a.1 * b.1 := by
  have hsq : (a.1 * b.1) ^ 2 = (1 + ‖a.2‖ * ‖b.2‖) ^ 2 + (‖a.2‖ - ‖b.2‖) ^ 2 := by
    rw [mul_pow, ha.sq_fst, hb.sq_fst]
    ring
  have hpos : 0 < a.1 * b.1 := mul_pos ha.2 hb.2
  have hAB : 0 ≤ ‖a.2‖ * ‖b.2‖ := mul_nonneg (norm_nonneg _) (norm_nonneg _)
  nlinarith [sq_nonneg (‖a.2‖ - ‖b.2‖)]

/-- The reverse Cauchy–Schwarz inequality: `⟨a, b⟩ ⩽ −1` on the upper half. -/
theorem pairing_le_neg_one {a b : ℝ × V} (ha : UpperSheet a) (hb : UpperSheet b) :
    pairing a b ≤ -1 := by
  have h := one_add_norm_mul_le ha hb
  have hcs := real_inner_le_norm a.2 b.2
  unfold pairing
  linarith

/-- Equality in the reverse Cauchy–Schwarz inequality: `⟨a, b⟩ = −1` exactly
when `a = b`. -/
theorem pairing_eq_neg_one_iff {a b : ℝ × V} (ha : UpperSheet a) (hb : UpperSheet b) :
    pairing a b = -1 ↔ a = b := by
  constructor
  · intro h
    have hle := one_add_norm_mul_le ha hb
    have hcs := real_inner_le_norm a.2 b.2
    unfold pairing at h
    have hAB : a.1 * b.1 = 1 + ‖a.2‖ * ‖b.2‖ := by linarith
    have hin : inner ℝ a.2 b.2 = ‖a.2‖ * ‖b.2‖ := by linarith
    have hsq : (a.1 * b.1) ^ 2 = (1 + ‖a.2‖ * ‖b.2‖) ^ 2 + (‖a.2‖ - ‖b.2‖) ^ 2 := by
      rw [mul_pow, ha.sq_fst, hb.sq_fst]
      ring
    have hnorm : ‖a.2‖ = ‖b.2‖ := by
      rw [hAB] at hsq
      nlinarith [sq_nonneg (‖a.2‖ - ‖b.2‖)]
    have hv : a.2 = b.2 := by
      have h0 : ‖a.2 - b.2‖ ^ 2 = 0 := by
        rw [norm_sub_sq_real, hin, hnorm]
        ring
      rw [← sub_eq_zero, ← norm_eq_zero]
      exact pow_eq_zero_iff two_ne_zero |>.mp h0
    have ht : a.1 = b.1 := by
      have h2 : a.1 ^ 2 = b.1 ^ 2 := by rw [ha.sq_fst, hb.sq_fst, hv]
      nlinarith [ha.2, hb.2]
    exact Prod.ext ht hv
  · rintro rfl
    exact ha.1

/-- The printed formula `ch ρ = ⟨a, b⟩` holds for no `ρ` and no points `a`, `b`
of the upper half: `ch ρ ⩾ 1 > −1 ⩾ ⟨a, b⟩`. -/
theorem printed_formula_false {a b : ℝ × V} (ha : UpperSheet a) (hb : UpperSheet b)
    (ρ : ℝ) : Real.cosh ρ ≠ pairing a b := by
  have h1 : 1 ≤ Real.cosh ρ := by
    nlinarith [Real.cosh_sq ρ, Real.cosh_pos ρ, sq_nonneg (Real.sinh ρ)]
  have h2 := pairing_le_neg_one ha hb
  intro h
  linarith

/-- The pseudo-Euclidean scalar product of `ℝ³₁` in the coordinates `(t, x, y)`
of the book: `−t t′ + x x′ + y y′`. -/
def pairing₃ (p q : ℝ × ℝ × ℝ) : ℝ := -(p.1 * q.1) + p.2.1 * q.2.1 + p.2.2 * q.2.2

/-- `(t, x, y) ↦ (t, (x, y))`, the book's `ℝ³₁` as `ℝ × ℝ²`. -/
noncomputable def toProd (p : ℝ × ℝ × ℝ) : ℝ × EuclideanSpace ℝ (Fin 2) :=
  (p.1, !₂[p.2.1, p.2.2])

/-- `toProd` carries the scalar product of `ℝ³₁` to `pairing`. -/
theorem pairing_toProd (p q : ℝ × ℝ × ℝ) : pairing (toProd p) (toProd q) = pairing₃ p q := by
  simp [pairing, pairing₃, toProd, PiLp.inner_apply, Fin.sum_univ_two]
  ring

/-- `toProd` is one-to-one. -/
theorem toProd_injective : Function.Injective toProd := by
  rintro ⟨t, x, y⟩ ⟨s, u, v⟩ h
  simp [toProd, Prod.ext_iff] at h
  obtain ⟨rfl, rfl, rfl⟩ := h
  rfl

/-- Problem 3.2 з) in the coordinates of `ℝ³₁`: for points `p`, `q` of the
upper half of `−t² + x² + y² = −1`, `⟨p, q⟩ ⩽ −1`, with equality exactly
when `p = q`. -/
theorem book_inequality {p q : ℝ × ℝ × ℝ} (hp : pairing₃ p p = -1) (hp0 : 0 < p.1)
    (hq : pairing₃ q q = -1) (hq0 : 0 < q.1) :
    pairing₃ p q ≤ -1 ∧ (pairing₃ p q = -1 ↔ p = q) := by
  have ha : UpperSheet (toProd p) := ⟨by rw [pairing_toProd, hp], hp0⟩
  have hb : UpperSheet (toProd q) := ⟨by rw [pairing_toProd, hq], hq0⟩
  rw [← pairing_toProd]
  exact ⟨pairing_le_neg_one ha hb,
    (pairing_eq_neg_one_iff ha hb).trans toProd_injective.eq_iff⟩

end MishchenkoFomenko.Sec03.PseudosphereDistance

#print axioms MishchenkoFomenko.Sec03.PseudosphereDistance.UpperSheet.sq_fst
#print axioms MishchenkoFomenko.Sec03.PseudosphereDistance.one_add_norm_mul_le
#print axioms MishchenkoFomenko.Sec03.PseudosphereDistance.pairing_le_neg_one
#print axioms MishchenkoFomenko.Sec03.PseudosphereDistance.pairing_eq_neg_one_iff
#print axioms MishchenkoFomenko.Sec03.PseudosphereDistance.printed_formula_false
#print axioms MishchenkoFomenko.Sec03.PseudosphereDistance.pairing_toProd
#print axioms MishchenkoFomenko.Sec03.PseudosphereDistance.toProd_injective
#print axioms MishchenkoFomenko.Sec03.PseudosphereDistance.book_inequality
