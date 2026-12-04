/-
Book: А. С. Мищенко, Ю. П. Соловьев, А. Т. Фоменко, «Сборник задач по
дифференциальной геометрии и топологии», 2-е изд. (2004), § 33, problem
33.28, p. 222: if π₁(Mⁿ) = 0, or π₁(Mⁿ) is a simple group other than ℤ₂, or
a finite group of prime order p ≠ 2, then Mⁿ is orientable.  The printed
problem says «a simple group»; ℤ₂ = π₁(ℝP²) is simple, and ℝP² is not
orientable, so ℤ₂ is excluded by the correction.

Mⁿ is orientable if and only if its orientation character
w : π₁(Mⁿ) → ℤ₂ is trivial (the two-sheeted orientation covering is trivial);
a nontrivial w has a kernel of index 2.  This group theory is proved here for
an arbitrary group G in the role of π₁(Mⁿ), with ℤ₂ = `Multiplicative (ZMod 2)`.

What is proved: a subgroup of index 2 is normal; a simple group with a
subgroup of index 2 has order 2 and is isomorphic to ℤ₂; a group of odd order
has no subgroup of index 2; hence the trivial group, a simple group other than
ℤ₂ and a group of prime order p ≠ 2 have no subgroup of index 2, and every
homomorphism of such a group to ℤ₂ is trivial.  The printed reading fails:
ℤ₂ is simple and its trivial subgroup has index 2.

Not proved here: the topology — that Mⁿ is orientable if and only if the
orientation character is trivial, and that ℝP² is not orientable.
-/
import Mathlib.GroupTheory.Index
import Mathlib.GroupTheory.SpecificGroups.Cyclic
import Mathlib.GroupTheory.Subgroup.Simple

namespace MishchenkoFomenko.Sec33.IndexTwo

variable {G : Type*} [Group G]

/-- A subgroup of index 2 is normal (mathlib's `Subgroup.normal_of_index_eq_two`
is in a module not imported here; the short argument is repeated). -/
theorem normal_of_index_eq_two {H : Subgroup G} (hH : H.index = 2) : H.Normal := by
  obtain ⟨a, -, ha⟩ := Subgroup.index_eq_two_iff_exists_notMem_and.1 hH
  -- outside H everything lies in the coset H a⁻¹, so x, y ∉ H gives x y⁻¹ ∈ H
  have key : ∀ x y, x ∉ H → y ∉ H → x * y⁻¹ ∈ H := by
    intro x y hx hy
    have hxa : x * a ∈ H := (ha x).resolve_right hx
    have hya : y * a ∈ H := (ha y).resolve_right hy
    have := H.mul_mem hxa (H.inv_mem hya)
    simpa [mul_assoc] using this
  refine ⟨fun h hh g => ?_⟩
  by_cases hg : g ∈ H
  · exact H.mul_mem (H.mul_mem hg hh) (H.inv_mem hg)
  · have hgh : g * h ∉ H := fun hgh => hg (by simpa using H.mul_mem hgh (H.inv_mem hh))
    exact key _ _ hgh hg

/-- A simple group with a subgroup of index 2 has order 2. -/
theorem card_eq_two [IsSimpleGroup G] {H : Subgroup G} (hH : H.index = 2) :
    Nat.card G = 2 := by
  have := normal_of_index_eq_two hH
  rcases IsSimpleGroup.eq_bot_or_eq_top_of_normal H with h | h
  · rwa [h, Subgroup.index_bot] at hH
  · rw [h, Subgroup.index_top] at hH
    norm_num at hH

theorem card_zmod_two : Nat.card (Multiplicative (ZMod 2)) = 2 := by
  simp

/-- A simple group with a subgroup of index 2 is isomorphic to ℤ₂. -/
theorem nonempty_mulEquiv [IsSimpleGroup G] {H : Subgroup G} (hH : H.index = 2) :
    Nonempty (G ≃* Multiplicative (ZMod 2)) :=
  ⟨mulEquivOfPrimeCardEq (p := 2) (card_eq_two hH) card_zmod_two⟩

/-- A group of odd order has no subgroup of index 2. -/
theorem index_ne_two_of_odd (hG : Odd (Nat.card G)) (H : Subgroup G) : H.index ≠ 2 := by
  intro hH
  have h := H.index_dvd_card
  rw [hH] at h
  exact (Nat.not_even_iff_odd.2 hG) (even_iff_two_dvd.2 h)

/-- The corrected hypotheses of 33.28: π₁ trivial, simple and not of order 2
(not ℤ₂), or of prime order p ≠ 2.  Then there is no subgroup of index 2. -/
theorem index_ne_two
    (hG : Nat.card G = 1 ∨ (IsSimpleGroup G ∧ Nat.card G ≠ 2) ∨
      ∃ p, p.Prime ∧ p ≠ 2 ∧ Nat.card G = p)
    (H : Subgroup G) : H.index ≠ 2 := by
  rcases hG with h | ⟨hs, h⟩ | ⟨p, hp, hp2, h⟩
  · exact index_ne_two_of_odd (by rw [h]; exact odd_one) H
  · exact fun hH => h (card_eq_two hH)
  · exact index_ne_two_of_odd (by rw [h]; exact hp.odd_of_ne_two hp2) H

/-- A group without subgroups of index 2 has only the trivial homomorphism to
ℤ₂ (the orientation character): a nontrivial one has a kernel of index 2. -/
theorem hom_eq_one (hG : ∀ H : Subgroup G, H.index ≠ 2)
    (w : G →* Multiplicative (ZMod 2)) : w = 1 := by
  by_contra hw
  apply hG w.ker
  rw [Subgroup.index_ker]
  -- the range is a nontrivial subgroup of a group of order 2
  have hr : w.range ≠ ⊥ := by
    intro h
    apply hw
    ext x
    have : w x ∈ w.range := ⟨x, rfl⟩
    rw [h, Subgroup.mem_bot] at this
    simp [this]
  have htop : w.range = ⊤ := by
    have := isSimpleGroup_of_prime_card (p := 2) card_zmod_two
    rcases IsSimpleGroup.eq_bot_or_eq_top_of_normal w.range with h | h
    · exact absurd h hr
    · exact h
  rw [htop, Subgroup.card_top, card_zmod_two]

/-- Under the corrected hypotheses of 33.28 the orientation character is
trivial. -/
theorem orientation_character_trivial
    (hG : Nat.card G = 1 ∨ (IsSimpleGroup G ∧ Nat.card G ≠ 2) ∨
      ∃ p, p.Prime ∧ p ≠ 2 ∧ Nat.card G = p)
    (w : G →* Multiplicative (ZMod 2)) : w = 1 :=
  hom_eq_one (index_ne_two hG) w

/-- The printed reading fails: ℤ₂ = π₁(ℝP²) is simple and has a subgroup of
index 2 (the trivial one), the kernel of the identity character. -/
theorem printed_false :
    IsSimpleGroup (Multiplicative (ZMod 2)) ∧
      (⊥ : Subgroup (Multiplicative (ZMod 2))).index = 2 :=
  ⟨isSimpleGroup_of_prime_card (p := 2) card_zmod_two,
    by rw [Subgroup.index_bot, card_zmod_two]⟩

end MishchenkoFomenko.Sec33.IndexTwo

#print axioms MishchenkoFomenko.Sec33.IndexTwo.normal_of_index_eq_two
#print axioms MishchenkoFomenko.Sec33.IndexTwo.card_eq_two
#print axioms MishchenkoFomenko.Sec33.IndexTwo.card_zmod_two
#print axioms MishchenkoFomenko.Sec33.IndexTwo.nonempty_mulEquiv
#print axioms MishchenkoFomenko.Sec33.IndexTwo.index_ne_two_of_odd
#print axioms MishchenkoFomenko.Sec33.IndexTwo.index_ne_two
#print axioms MishchenkoFomenko.Sec33.IndexTwo.hom_eq_one
#print axioms MishchenkoFomenko.Sec33.IndexTwo.orientation_character_trivial
#print axioms MishchenkoFomenko.Sec33.IndexTwo.printed_false
