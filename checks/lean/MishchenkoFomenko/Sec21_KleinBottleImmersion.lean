/-
Book: А. С. Мищенко, Ю. П. Соловьев, А. Т. Фоменко, «Сборник задач по
дифференциальной геометрии и топологии», 2-е изд. (2004), § 21, problem
21.4 b), p. 160: the immersion of the Klein bottle in ℝ³
  r_a(u, v) = ((a + f) cos u, (a + f) sin u, g),
  f = cos(u/2) sin v − sin(u/2) sin 2v,  g = sin(u/2) sin v + cos(u/2) sin 2v,
where the printed «a is a real number» is corrected to «|a| > 5/4».

Notation.  `f u v`, `g u v`, `r a u v` are the functions above; (f, g) is the
figure eight (sin v, sin 2v) rotated by the angle u/2 and ρ = a + f is the
distance of r_a(u, v) from the z-axis (up to sign).

The reduction behind the correction: in the frame (cos u, sin u, 0),
(−sin u, cos u, 0), (0, 0, 1) one has
r_u × r_v = (ρ g_v, g_u f_v − f_u g_v, −ρ f_v) with
g_u f_v − f_u g_v = sin 2v (1 + 4 cos 2v)/4 and (f_v, g_v) ≠ 0, so the
singular points of r_a are those with ρ = 0 and sin 2v (1 + 4 cos 2v) = 0.

What is proved here: the bound sin² v + sin² 2v ≤ 25/16 with equality exactly
when cos 2v = −1/4 (so it is attained: the maximum is 25/16); f² + g² =
sin² v + sin² 2v, hence |f| ≤ 5/4 and ρ = a + f never vanishes when |a| > 5/4;
for |a| ≤ 5/4 there is a point (u, v) with ρ = 0 and cos 2v = −1/4, where the
factor sin 2v (1 + 4 cos 2v) vanishes as well (a singular point by the
reduction above); r_a(u + 2π, −v) = r_a(u, v) (the Klein bottle gluing).

Not proved here: the partial derivatives of r_a and the formula for
r_u × r_v (the reduction above, checked in checks/sage/section-21.py), so
neither that ρ ≠ 0 makes r_a an immersion nor that the points found for
|a| ≤ 5/4 are singular is formalized; the derivatives of sin and cos are not
used.
-/
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Inverse

namespace MishchenkoFomenko.Sec21.KleinBottleImmersion

open Real

/-- The first coordinate of the rotated figure eight. -/
noncomputable def f (u v : ℝ) : ℝ := cos (u / 2) * sin v - sin (u / 2) * sin (2 * v)

/-- The second coordinate of the rotated figure eight. -/
noncomputable def g (u v : ℝ) : ℝ := sin (u / 2) * sin v + cos (u / 2) * sin (2 * v)

/-- The parametrization r_a(u, v) of problem 21.4 b). -/
noncomputable def r (a u v : ℝ) : ℝ × ℝ × ℝ :=
  ((a + f u v) * cos u, (a + f u v) * sin u, g u v)

/-- sin² v + sin² 2v = 25/16 − (cos 2v + 1/4)². -/
theorem sq_add_sq_eq (v : ℝ) :
    sin v ^ 2 + sin (2 * v) ^ 2 = 25 / 16 - (cos (2 * v) + 1 / 4) ^ 2 := by
  have h1 : sin v ^ 2 = 1 / 2 - cos (2 * v) / 2 := by rw [sin_sq, cos_sq]; ring
  rw [h1, sin_sq (2 * v)]
  ring

/-- The bound of the correction: sin² v + sin² 2v ≤ 25/16. -/
theorem sq_add_sq_le (v : ℝ) : sin v ^ 2 + sin (2 * v) ^ 2 ≤ 25 / 16 := by
  rw [sq_add_sq_eq]
  nlinarith [sq_nonneg (cos (2 * v) + 1 / 4)]

/-- Equality holds exactly when cos 2v = −1/4. -/
theorem sq_add_sq_eq_iff (v : ℝ) :
    sin v ^ 2 + sin (2 * v) ^ 2 = 25 / 16 ↔ cos (2 * v) = -1 / 4 := by
  rw [sq_add_sq_eq]
  constructor
  · intro h
    have h0 : (cos (2 * v) + 1 / 4) ^ 2 = 0 := by linarith
    have := pow_eq_zero_iff (two_ne_zero) |>.mp h0
    linarith
  · intro h
    rw [h]
    norm_num

/-- The point v₀ = arccos(−1/4)/2 with cos 2v₀ = −1/4. -/
theorem cos_two_mul_v₀ : cos (2 * (arccos (-1 / 4) / 2)) = -1 / 4 := by
  rw [mul_div_cancel₀ _ two_ne_zero]
  exact cos_arccos (by norm_num) (by norm_num)

/-- The bound is sharp: 25/16 is the greatest value of sin² v + sin² 2v. -/
theorem isGreatest_sq_add_sq :
    IsGreatest (Set.range fun v : ℝ => sin v ^ 2 + sin (2 * v) ^ 2) (25 / 16) :=
  ⟨⟨arccos (-1 / 4) / 2, (sq_add_sq_eq_iff _).2 cos_two_mul_v₀⟩,
    by rintro _ ⟨v, rfl⟩; exact sq_add_sq_le v⟩

/-- f² + g² = sin² v + sin² 2v: the rotation by u/2 keeps the length. -/
theorem f_sq_add_g_sq (u v : ℝ) :
    f u v ^ 2 + g u v ^ 2 = sin v ^ 2 + sin (2 * v) ^ 2 := by
  unfold f g
  linear_combination (sin v ^ 2 + sin (2 * v) ^ 2) * sin_sq_add_cos_sq (u / 2)

theorem abs_f_le (u v : ℝ) : |f u v| ≤ 5 / 4 := by
  have h := f_sq_add_g_sq u v
  have h' := sq_add_sq_le v
  apply abs_le.2
  constructor <;> nlinarith [sq_nonneg (g u v), sq_nonneg (f u v + 5 / 4),
    sq_nonneg (f u v - 5 / 4)]

/-- For |a| > 5/4 the distance ρ = a + f from the axis never vanishes. -/
theorem rho_ne_zero {a : ℝ} (ha : 5 / 4 < |a|) (u v : ℝ) : a + f u v ≠ 0 := by
  intro h
  have : a = -f u v := by linarith
  rw [this, abs_neg] at ha
  exact absurd (abs_f_le u v) (not_le.2 ha)

/-- For |a| ≤ 5/4 there is a point with ρ = 0 and cos 2v = −1/4, where also
sin 2v (1 + 4 cos 2v) = 0: a singular point of r_a by the reduction of the
module docstring. -/
theorem exists_singular {a : ℝ} (ha : |a| ≤ 5 / 4) :
    ∃ u v : ℝ, a + f u v = 0 ∧ cos (2 * v) = -1 / 4 ∧
      sin (2 * v) * (1 + 4 * cos (2 * v)) = 0 := by
  -- v = arccos(−1/4)/2, so cos 2v = −1/4 and (sin v, sin 2v) has length 5/4
  have h2v : 2 * (arccos (-1 / 4) / 2) = arccos (-1 / 4) := by ring
  have hc : cos (2 * (arccos (-1 / 4) / 2)) = -1 / 4 := cos_two_mul_v₀
  have hn := (sq_add_sq_eq_iff (arccos (-1 / 4) / 2)).2 hc
  rw [h2v] at hc hn
  -- sin 2v ≥ 0 since 2v ∈ [0, π]
  have ht : 0 ≤ sin (arccos (-1 / 4)) :=
    sin_nonneg_of_nonneg_of_le_pi (arccos_nonneg _) (arccos_le_pi _)
  -- the angle φ of (sin v, sin 2v): cos φ = 4 sin v / 5, sin φ = 4 sin 2v / 5
  obtain ⟨s, hs⟩ : ∃ s, s = sin (arccos (-1 / 4) / 2) := ⟨_, rfl⟩
  obtain ⟨t, ht'⟩ : ∃ t, t = sin (arccos (-1 / 4)) := ⟨_, rfl⟩
  rw [← hs, ← ht'] at hn
  rw [← ht'] at ht
  have hs1 : -1 ≤ 4 * s / 5 := by nlinarith [sq_nonneg t, sq_nonneg (4 * s / 5 + 1)]
  have hs2 : 4 * s / 5 ≤ 1 := by nlinarith [sq_nonneg t, sq_nonneg (4 * s / 5 - 1)]
  have hcφ : cos (arccos (4 * s / 5)) = 4 * s / 5 := cos_arccos hs1 hs2
  have hsφ : sin (arccos (4 * s / 5)) = 4 * t / 5 := by
    have h0 : 0 ≤ sin (arccos (4 * s / 5)) :=
      sin_nonneg_of_nonneg_of_le_pi (arccos_nonneg _) (arccos_le_pi _)
    have h2 : sin (arccos (4 * s / 5)) ^ 2 = (4 * t / 5) ^ 2 := by
      rw [sin_sq, hcφ]
      linear_combination (-16 / 25 : ℝ) * hn
    exact (pow_left_inj₀ h0 (by positivity) two_ne_zero).1 h2
  have ha1 : -1 ≤ -4 * a / 5 := by
    have := (abs_le.1 ha).2
    linarith
  have ha2 : -4 * a / 5 ≤ 1 := by
    have := (abs_le.1 ha).1
    linarith
  have hca : cos (arccos (-4 * a / 5)) = -4 * a / 5 := cos_arccos ha1 ha2
  refine ⟨2 * (arccos (-4 * a / 5) - arccos (4 * s / 5)), arccos (-1 / 4) / 2, ?_,
    by rw [h2v, hc], by rw [h2v, hc]; ring⟩
  unfold f
  rw [mul_div_cancel_left₀ _ two_ne_zero, h2v, cos_sub, sin_sub, hca, hcφ, hsφ, ← hs, ← ht']
  linear_combination (-16 * a / 25) * hn

/-- r_a(u + 2π, −v) = r_a(u, v): the parametrization is defined on the Klein
bottle. -/
theorem r_add_two_pi_neg (a u v : ℝ) : r a (u + 2 * π) (-v) = r a u v := by
  have hc : cos ((u + 2 * π) / 2) = -cos (u / 2) := by
    rw [add_div, mul_div_cancel_left₀ _ two_ne_zero, cos_add_pi]
  have hs : sin ((u + 2 * π) / 2) = -sin (u / 2) := by
    rw [add_div, mul_div_cancel_left₀ _ two_ne_zero, sin_add_pi]
  simp only [r, f, g, hc, hs, cos_add_two_pi, sin_add_two_pi, mul_neg, sin_neg]
  refine Prod.ext ?_ (Prod.ext ?_ ?_) <;> simp only <;> ring

end MishchenkoFomenko.Sec21.KleinBottleImmersion

#print axioms MishchenkoFomenko.Sec21.KleinBottleImmersion.sq_add_sq_eq
#print axioms MishchenkoFomenko.Sec21.KleinBottleImmersion.sq_add_sq_le
#print axioms MishchenkoFomenko.Sec21.KleinBottleImmersion.sq_add_sq_eq_iff
#print axioms MishchenkoFomenko.Sec21.KleinBottleImmersion.cos_two_mul_v₀
#print axioms MishchenkoFomenko.Sec21.KleinBottleImmersion.isGreatest_sq_add_sq
#print axioms MishchenkoFomenko.Sec21.KleinBottleImmersion.f_sq_add_g_sq
#print axioms MishchenkoFomenko.Sec21.KleinBottleImmersion.abs_f_le
#print axioms MishchenkoFomenko.Sec21.KleinBottleImmersion.rho_ne_zero
#print axioms MishchenkoFomenko.Sec21.KleinBottleImmersion.exists_singular
#print axioms MishchenkoFomenko.Sec21.KleinBottleImmersion.r_add_two_pi_neg
