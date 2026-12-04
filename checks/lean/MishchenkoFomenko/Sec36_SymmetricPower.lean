/-
Book: А. С. Мищенко, Ю. П. Соловьев, А. Т. Фоменко, «Сборник задач по
дифференциальной геометрии и топологии», 2-е изд. (2004), § 36, problem
36.19, p. 238 (answer p. 394): the map πₙ : Xⁿ → expₙ X,
(x₁, …, xₙ) ↦ {x₁, …, xₙ}, of a T₁-space X is continuous and, as printed,
a quotient map; the correction requires X to be Hausdorff for the second
claim.  Here expₙ X is the set of nonempty closed subsets of X with at most n
points, with the topology induced from the Vietoris topology of exp X, whose
base are the sets O⟨U₁, …, U_k⟩ = {F ∈ exp X | F ⊂ U₁ ∪ … ∪ U_k,
F ∩ Uᵢ ≠ ∅ for all i}, Uᵢ open.

The counterexample (n = 3).  X consists of x₁, x₂, x₃ and a_k, b_k, c_k
(k ∈ ℕ); a set is open if together with x₁ or x₂ it contains all a_k from
some k on, and together with x₃ all b_k, c_k from some k on (so a_k, b_k,
c_k are isolated).  X is T₁ and not Hausdorff (x₁, x₂ are not separated).
The family C = {{a_k, b_k, c_k} | k ∈ ℕ} ∪ {{x₁, x₃}, {x₂, x₃}} ⊂ exp₃ X is
not closed ({x₁, x₂, x₃} is the limit of {a_k, b_k, c_k}), while π₃⁻¹(C) is
closed in X³; hence π₃ is not a quotient map.

What is proved: X is T₁ and not T₂; π₃⁻¹(C) is closed, C is not closed, and
π₃ is not a quotient map (the printed claim fails).  The closedness of
π₃⁻¹(C) uses the continuous level function (a_k, b_k, c_k ↦ 1/(k + 1),
xᵢ ↦ 0) and a finite check by `decide` over the kinds of points near
x₁, x₂, x₃.

Not proved here: the continuity of πₙ for T₁-spaces and the corrected claim
(for Hausdorff X the map πₙ is continuous and closed, hence a quotient map;
Engelking, General Topology, problem 2.7.20 (b), (c)).
-/
import Mathlib.Analysis.SpecificLimits.Basic
import Mathlib.Data.Set.Card
import Mathlib.Topology.Separation.Hausdorff

namespace MishchenkoFomenko.Sec36.SymmetricPower

open Filter Topology Set

/-- The points x₁, x₂, x₃ and a_k, b_k, c_k of the space X. -/
inductive X
  | x1
  | x2
  | x3
  | a (k : ℕ)
  | b (k : ℕ)
  | c (k : ℕ)
  deriving DecidableEq

open X

/-- The topology of X: a neighbourhood of x₁ or of x₂ contains all a_k from
some k on, a neighbourhood of x₃ all b_k, c_k from some k on. -/
instance : TopologicalSpace X where
  IsOpen U := (x1 ∈ U → ∀ᶠ k in atTop, a k ∈ U) ∧ (x2 ∈ U → ∀ᶠ k in atTop, a k ∈ U) ∧
    (x3 ∈ U → ∀ᶠ k in atTop, b k ∈ U ∧ c k ∈ U)
  isOpen_univ := ⟨fun _ => by simp, fun _ => by simp, fun _ => by simp⟩
  isOpen_inter U V hU hV :=
    ⟨fun h => (hU.1 h.1).and (hV.1 h.2), fun h => (hU.2.1 h.1).and (hV.2.1 h.2),
      fun h => ((hU.2.2 h.1).and (hV.2.2 h.2)).mono fun _ hk =>
        ⟨⟨hk.1.1, hk.2.1⟩, ⟨hk.1.2, hk.2.2⟩⟩⟩
  isOpen_sUnion S hS := by
    refine ⟨?_, ?_, ?_⟩ <;> intro hx <;> obtain ⟨U, hUS, hx⟩ := Set.mem_sUnion.1 hx
    · exact ((hS U hUS).1 hx).mono fun _ hk => Set.mem_sUnion.2 ⟨U, hUS, hk⟩
    · exact ((hS U hUS).2.1 hx).mono fun _ hk => Set.mem_sUnion.2 ⟨U, hUS, hk⟩
    · exact ((hS U hUS).2.2 hx).mono fun _ hk =>
        ⟨Set.mem_sUnion.2 ⟨U, hUS, hk.1⟩, Set.mem_sUnion.2 ⟨U, hUS, hk.2⟩⟩

theorem isOpen_X_iff {U : Set X} :
    IsOpen U ↔ (x1 ∈ U → ∀ᶠ k in atTop, a k ∈ U) ∧ (x2 ∈ U → ∀ᶠ k in atTop, a k ∈ U) ∧
      (x3 ∈ U → ∀ᶠ k in atTop, b k ∈ U ∧ c k ∈ U) :=
  Iff.rfl

theorem eventually_ne (y : X) : ∀ᶠ k in atTop, a k ≠ y ∧ b k ≠ y ∧ c k ≠ y := by
  cases y with
  | a j | b j | c j =>
    exact eventually_atTop.2 ⟨j + 1, fun k hk => by simp; omega⟩
  | _ => exact Eventually.of_forall fun _ => by simp

theorem t1Space : T1Space X :=
  ⟨fun y => isOpen_compl_iff.1 (isOpen_X_iff.2
    ⟨fun _ => (eventually_ne y).mono fun _ h => h.1,
      fun _ => (eventually_ne y).mono fun _ h => h.1,
      fun _ => (eventually_ne y).mono fun _ h => ⟨h.2.1, h.2.2⟩⟩)⟩

instance : T1Space X := t1Space

/-- x₁ and x₂ have no disjoint neighbourhoods: X is not Hausdorff. -/
theorem not_t2Space : ¬T2Space X := by
  intro
  obtain ⟨U, V, hU, hV, h1, h2, hUV⟩ := t2_separation (show x1 ≠ x2 by simp)
  obtain ⟨k, hk⟩ := ((isOpen_X_iff.1 hU).1 h1 |>.and ((isOpen_X_iff.1 hV).2.1 h2)).exists
  exact Set.disjoint_left.1 hUV hk.1 hk.2

/-- The kind of a point: x₁, x₂, x₃, a, b, c. -/
def kind : X → Fin 6
  | x1 => 0
  | x2 => 1
  | x3 => 2
  | a _ => 3
  | b _ => 4
  | c _ => 5

/-- A set of points given by their kinds is open if with x₁ or x₂ it contains
the a_k, with x₃ the b_k and c_k. -/
theorem isOpen_kind {S : Finset (Fin 6)} (h1 : 0 ∈ S → 3 ∈ S) (h2 : 1 ∈ S → 3 ∈ S)
    (h3 : 2 ∈ S → 4 ∈ S ∧ 5 ∈ S) : IsOpen {y | kind y ∈ S} :=
  isOpen_X_iff.2 ⟨fun h => Eventually.of_forall fun _ => h1 h,
    fun h => Eventually.of_forall fun _ => h2 h,
    fun h => Eventually.of_forall fun _ => h3 h⟩

theorem isOpen_singleton_a (k : ℕ) : IsOpen ({a k} : Set X) :=
  isOpen_X_iff.2 ⟨fun h => by simp at h, fun h => by simp at h, fun h => by simp at h⟩

theorem isOpen_singleton_b (k : ℕ) : IsOpen ({b k} : Set X) :=
  isOpen_X_iff.2 ⟨fun h => by simp at h, fun h => by simp at h, fun h => by simp at h⟩

theorem isOpen_singleton_c (k : ℕ) : IsOpen ({c k} : Set X) :=
  isOpen_X_iff.2 ⟨fun h => by simp at h, fun h => by simp at h, fun h => by simp at h⟩

/-- The level of a point: 1/(k + 1) for a_k, b_k, c_k and 0 for x₁, x₂, x₃. -/
noncomputable def lev : X → ℝ
  | a k | b k | c k => 1 / ((k : ℝ) + 1)
  | _ => 0

theorem continuous_lev : Continuous lev := by
  rw [continuous_def]
  intro V hV
  have h0 : (0 : ℝ) ∈ V → ∀ᶠ k : ℕ in atTop, 1 / ((k : ℝ) + 1) ∈ V := fun h =>
    tendsto_one_div_add_atTop_nhds_zero_nat (hV.mem_nhds h)
  exact isOpen_X_iff.2 ⟨fun h => h0 h, fun h => h0 h, fun h => (h0 h).mono fun _ hk => ⟨hk, hk⟩⟩

theorem lev_pos (k : ℕ) : 0 < 1 / ((k : ℝ) + 1) := by positivity

/-- A point of nonzero level is isolated. -/
theorem isOpen_singleton_of_lev_ne_zero {y : X} (h : lev y ≠ 0) : IsOpen ({y} : Set X) := by
  cases y with
  | a k => exact isOpen_singleton_a k
  | b k => exact isOpen_singleton_b k
  | c k => exact isOpen_singleton_c k
  | _ => exact absurd rfl h

theorem eq_of_lev_eq_zero {y : X} (h : lev y = 0) : y = x1 ∨ y = x2 ∨ y = x3 := by
  cases y with
  | x1 => simp
  | x2 => simp
  | x3 => simp
  | a k | b k | c k => exact absurd h (lev_pos k).ne'

/-- exp X: the nonempty closed subsets of X. -/
def Exp : Type := {F : Set X // IsClosed F ∧ F.Nonempty}

/-- The set O⟨U₁, …, U_n⟩ of exp X. -/
def vietoris {n : ℕ} (U : Fin n → Set X) : Set Exp :=
  {F | F.1 ⊆ ⋃ i, U i ∧ ∀ i, (F.1 ∩ U i).Nonempty}

/-- The Vietoris topology of exp X, generated by the sets O⟨U₁, …, U_n⟩, Uᵢ open. -/
instance : TopologicalSpace Exp :=
  TopologicalSpace.generateFrom
    {O | ∃ (n : ℕ) (U : Fin n → Set X), (∀ i, IsOpen (U i)) ∧ O = vietoris U}

/-- exp₃ X with the topology induced from exp X. -/
abbrev Exp3 : Type := {F : Exp // F.1.encard ≤ 3}

theorem encard_triple_le (p q r : X) : ({p, q, r} : Set X).encard ≤ 3 := by
  have h1 := Set.encard_insert_le ({q, r} : Set X) p
  have h2 := Set.encard_insert_le ({r} : Set X) q
  rw [Set.encard_singleton] at h2
  calc ({p, q, r} : Set X).encard ≤ ({q, r} : Set X).encard + 1 := h1
    _ ≤ 1 + 1 + 1 := add_le_add_left h2 1
    _ = 3 := by norm_num

/-- π₃ : X³ → exp₃ X, (p, q, r) ↦ {p, q, r}. -/
def pi3 (t : X × X × X) : Exp3 :=
  ⟨⟨{t.1, t.2.1, t.2.2}, (((Set.finite_singleton _).insert _).insert _).isClosed,
      Set.insert_nonempty _ _⟩,
    encard_triple_le _ _ _⟩

/-- The sets {a_k, b_k, c_k}, {x₁, x₃}, {x₂, x₃}. -/
def InC (F : Set X) : Prop :=
  (∃ k, F = {a k, b k, c k}) ∨ F = {x1, x3} ∨ F = {x2, x3}

/-- The family C ⊂ exp₃ X. -/
def Cset : Set Exp3 := {F | InC F.1.1}

/-- The preimage π₃⁻¹(C). -/
theorem mem_preimage_Cset {t : X × X × X} :
    t ∈ pi3 ⁻¹' Cset ↔ InC {t.1, t.2.1, t.2.2} :=
  Iff.rfl

/-! ### C is not closed -/

/-- {a_k, b_k, c_k} tends to {x₁, x₂, x₃} in exp₃ X. -/
theorem tendsto_pi3 : Tendsto (fun k => pi3 (a k, b k, c k)) atTop (𝓝 (pi3 (x1, x2, x3))) := by
  rw [tendsto_subtype_rng]
  apply TopologicalSpace.tendsto_nhds_generateFrom_iff.2
  rintro _ ⟨n, U, hU, rfl⟩ ⟨hcov, hmeet⟩
  -- x₁ and x₃ lie in some Uᵢ, Uⱼ
  obtain ⟨i, hi⟩ := Set.mem_iUnion.1 (hcov (by simp : x1 ∈ ({x1, x2, x3} : Set X)))
  obtain ⟨j, hj⟩ := Set.mem_iUnion.1 (hcov (by simp : x3 ∈ ({x1, x2, x3} : Set X)))
  have hA := (isOpen_X_iff.1 (hU i)).1 hi
  have hBC := (isOpen_X_iff.1 (hU j)).2.2 hj
  -- every Uₗ contains x₁, x₂ or x₃, hence eventually a_k or b_k
  have hm : ∀ l, ∀ᶠ k in atTop, ({a k, b k, c k} ∩ U l).Nonempty := by
    intro l
    obtain ⟨y, hy, hyU⟩ := hmeet l
    change y ∈ ({x1, x2, x3} : Set X) at hy
    simp only [Set.mem_insert_iff, Set.mem_singleton_iff] at hy
    rcases hy with rfl | rfl | rfl
    · exact ((isOpen_X_iff.1 (hU l)).1 hyU).mono fun k hk => ⟨a k, by simp, hk⟩
    · exact ((isOpen_X_iff.1 (hU l)).2.1 hyU).mono fun k hk => ⟨a k, by simp, hk⟩
    · exact ((isOpen_X_iff.1 (hU l)).2.2 hyU).mono fun k hk => ⟨b k, by simp, hk.1⟩
  filter_upwards [hA, hBC, eventually_all.2 hm] with k hak hbc hk
  refine ⟨?_, hk⟩
  intro y hy
  change y ∈ ({a k, b k, c k} : Set X) at hy
  simp only [Set.mem_insert_iff, Set.mem_singleton_iff] at hy
  rcases hy with rfl | rfl | rfl
  · exact Set.mem_iUnion.2 ⟨i, hak⟩
  · exact Set.mem_iUnion.2 ⟨j, hbc.1⟩
  · exact Set.mem_iUnion.2 ⟨j, hbc.2⟩

theorem not_inC_x123 : ¬InC {x1, x2, x3} := by
  rintro (⟨k, h⟩ | h | h)
  · have : x1 ∈ ({a k, b k, c k} : Set X) := h ▸ by simp
    simp at this
  · have : x2 ∈ ({x1, x3} : Set X) := h ▸ by simp
    simp at this
  · have : x1 ∈ ({x2, x3} : Set X) := h ▸ by simp
    simp at this

/-- C is not closed in exp₃ X: {x₁, x₂, x₃} lies in its closure. -/
theorem not_isClosed_Cset : ¬IsClosed Cset := by
  intro h
  have hmem : pi3 (x1, x2, x3) ∈ closure Cset :=
    mem_closure_of_tendsto tendsto_pi3 (Eventually.of_forall fun k => Or.inl ⟨k, rfl⟩)
  rw [h.closure_eq] at hmem
  exact not_inC_x123 hmem

/-! ### π₃⁻¹(C) is closed -/

/-- All points of a set of C have the same level. -/
theorem lev_of_inC {F : Set X} (hF : InC F) : ∃ l, ∀ y ∈ F, lev y = l := by
  rcases hF with ⟨k, rfl⟩ | rfl | rfl
  · refine ⟨1 / ((k : ℝ) + 1), fun y hy => ?_⟩
    simp only [Set.mem_insert_iff, Set.mem_singleton_iff] at hy
    rcases hy with rfl | rfl | rfl <;> rfl
  all_goals
    refine ⟨0, fun y hy => ?_⟩
    simp only [Set.mem_insert_iff, Set.mem_singleton_iff] at hy
    rcases hy with rfl | rfl <;> rfl

/-- The triples of equal level. -/
def Lev : Set (X × X × X) := {t | lev t.1 = lev t.2.1 ∧ lev t.2.1 = lev t.2.2}

theorem isClosed_Lev : IsClosed Lev :=
  (isClosed_eq (continuous_lev.comp continuous_fst)
      (continuous_lev.comp (continuous_fst.comp continuous_snd))).inter
    (isClosed_eq (continuous_lev.comp (continuous_fst.comp continuous_snd))
      (continuous_lev.comp (continuous_snd.comp continuous_snd)))

theorem preimage_subset_Lev : pi3 ⁻¹' Cset ⊆ Lev := by
  intro t ht
  obtain ⟨l, hl⟩ := lev_of_inC (mem_preimage_Cset.1 ht)
  exact ⟨(hl _ (by simp)).trans (hl _ (by simp)).symm,
    (hl _ (by simp)).trans (hl _ (by simp)).symm⟩

/-- The kinds of the points of a set of C: {a, b, c}, {x₁, x₃} or {x₂, x₃}. -/
def KindsInC (k₁ k₂ k₃ : Fin 6) : Prop :=
  ({k₁, k₂, k₃} : Finset (Fin 6)) = {3, 4, 5} ∨ ({k₁, k₂, k₃} : Finset (Fin 6)) = {0, 2} ∨
    ({k₁, k₂, k₃} : Finset (Fin 6)) = {1, 2}

instance (k₁ k₂ k₃ : Fin 6) : Decidable (KindsInC k₁ k₂ k₃) := by
  unfold KindsInC
  infer_instance

theorem kinds_eq {p q r u v w : X} (h : ({p, q, r} : Set X) = {u, v, w}) :
    ({kind p, kind q, kind r} : Finset (Fin 6)) = {kind u, kind v, kind w} := by
  have := congrArg (kind '' ·) h
  simp only [Set.image_insert_eq, Set.image_singleton] at this
  rw [← Finset.coe_inj]
  push_cast
  exact this

theorem kinds_eq₂ {p q r u w : X} (h : ({p, q, r} : Set X) = {u, w}) :
    ({kind p, kind q, kind r} : Finset (Fin 6)) = {kind u, kind w} := by
  have := congrArg (kind '' ·) h
  simp only [Set.image_insert_eq, Set.image_singleton] at this
  rw [← Finset.coe_inj]
  push_cast
  exact this

theorem kindsInC_of_inC {p q r : X} (h : InC {p, q, r}) : KindsInC (kind p) (kind q) (kind r) := by
  rcases h with ⟨k, h⟩ | h | h
  · exact Or.inl (kinds_eq h)
  · exact Or.inr (Or.inl (kinds_eq₂ h))
  · exact Or.inr (Or.inr (kinds_eq₂ h))

/-- The kinds of the points near x₁ (x₁, a), x₂ (x₂, a), x₃ (x₃, b, c). -/
def near : X → Finset (Fin 6)
  | x1 => {0, 3}
  | x2 => {1, 3}
  | x3 => {2, 4, 5}
  | _ => Finset.univ

theorem isOpen_near (x : X) (hx : x = x1 ∨ x = x2 ∨ x = x3) : IsOpen {y | kind y ∈ near x} := by
  rcases hx with rfl | rfl | rfl <;> exact isOpen_kind (by decide) (by decide) (by decide)

/-- An x-triple whose neighbourhood contains no kinds of a set of C is not in
the closure of π₃⁻¹(C). -/
theorem not_mem_closure_of_near {p q r : X} (hp : p = x1 ∨ p = x2 ∨ p = x3)
    (hq : q = x1 ∨ q = x2 ∨ q = x3) (hr : r = x1 ∨ r = x2 ∨ r = x3)
    (h : ∀ k₁ ∈ near p, ∀ k₂ ∈ near q, ∀ k₃ ∈ near r, ¬KindsInC k₁ k₂ k₃) :
    (p, q, r) ∉ closure (pi3 ⁻¹' Cset) := by
  intro hcl
  have hmem : (p, q, r) ∈ {y | kind y ∈ near p} ×ˢ {y | kind y ∈ near q} ×ˢ
      {y | kind y ∈ near r} := by
    rcases hp with rfl | rfl | rfl <;> rcases hq with rfl | rfl | rfl <;>
      rcases hr with rfl | rfl | rfl <;> decide
  obtain ⟨s, hs, hsC⟩ := mem_closure_iff.1 hcl _
    ((isOpen_near p hp).prod ((isOpen_near q hq).prod (isOpen_near r hr))) hmem
  exact h _ hs.1 _ hs.2.1 _ hs.2.2 (kindsInC_of_inC (mem_preimage_Cset.1 hsC))

theorem inC_x13 {p q r : X} (h : ∀ y, y = p ∨ y = q ∨ y = r ↔ y = x1 ∨ y = x3) :
    InC {p, q, r} :=
  Or.inr (Or.inl (Set.ext fun y => by simpa using h y))

theorem inC_x23 {p q r : X} (h : ∀ y, y = p ∨ y = q ∨ y = r ↔ y = x2 ∨ y = x3) :
    InC {p, q, r} :=
  Or.inr (Or.inr (Set.ext fun y => by simpa using h y))

/-- π₃⁻¹(C) is closed in X³. -/
theorem isClosed_preimage_Cset : IsClosed (pi3 ⁻¹' Cset) := by
  apply isClosed_of_closure_subset
  rintro ⟨p, q, r⟩ ht
  have hL : (p, q, r) ∈ Lev :=
    closure_minimal preimage_subset_Lev isClosed_Lev ht
  obtain ⟨hpq, hqr⟩ := hL
  simp only at hpq hqr
  by_cases h0 : lev p = 0
  · -- p, q, r ∈ {x₁, x₂, x₃}: the 27 triples
    have hp := eq_of_lev_eq_zero h0
    have hq := eq_of_lev_eq_zero (hpq ▸ h0)
    have hr := eq_of_lev_eq_zero (hqr ▸ hpq ▸ h0)
    rcases hp with rfl | rfl | rfl <;> rcases hq with rfl | rfl | rfl <;>
      rcases hr with rfl | rfl | rfl <;>
      first
      | exact absurd ht (not_mem_closure_of_near (by simp) (by simp) (by simp) (by decide))
      | exact inC_x13 (fun y => by tauto)
      | exact inC_x23 (fun y => by tauto)
  · -- p, q, r are isolated: {(p, q, r)} is open
    have hq : lev q ≠ 0 := hpq ▸ h0
    have hr : lev r ≠ 0 := hqr ▸ hq
    have hopen : IsOpen ({p} ×ˢ {q} ×ˢ {r} : Set (X × X × X)) :=
      (isOpen_singleton_of_lev_ne_zero h0).prod
        ((isOpen_singleton_of_lev_ne_zero hq).prod (isOpen_singleton_of_lev_ne_zero hr))
    obtain ⟨s, hs, hsC⟩ := mem_closure_iff.1 ht _ hopen (by simp)
    obtain rfl : s = (p, q, r) := by simpa using hs
    exact hsC

/-- In the words of the problem: the set V = exp₃ X \ C is not open, while
π₃⁻¹(V) is open. -/
theorem exists_not_isOpen : ∃ V : Set Exp3, IsOpen (pi3 ⁻¹' V) ∧ ¬IsOpen V :=
  ⟨Csetᶜ, isClosed_preimage_Cset.isOpen_compl, fun h => not_isClosed_Cset (isOpen_compl_iff.1 h)⟩

/-- The printed claim fails: π₃ is not a quotient map for the T₁-space X. -/
theorem not_isQuotientMap_pi3 : ¬Topology.IsQuotientMap pi3 := fun h =>
  not_isClosed_Cset (h.isCoinducing.isClosed_preimage.1 isClosed_preimage_Cset)

end MishchenkoFomenko.Sec36.SymmetricPower

#print axioms MishchenkoFomenko.Sec36.SymmetricPower.isOpen_X_iff
#print axioms MishchenkoFomenko.Sec36.SymmetricPower.eventually_ne
#print axioms MishchenkoFomenko.Sec36.SymmetricPower.t1Space
#print axioms MishchenkoFomenko.Sec36.SymmetricPower.not_t2Space
#print axioms MishchenkoFomenko.Sec36.SymmetricPower.isOpen_kind
#print axioms MishchenkoFomenko.Sec36.SymmetricPower.isOpen_singleton_a
#print axioms MishchenkoFomenko.Sec36.SymmetricPower.isOpen_singleton_b
#print axioms MishchenkoFomenko.Sec36.SymmetricPower.isOpen_singleton_c
#print axioms MishchenkoFomenko.Sec36.SymmetricPower.continuous_lev
#print axioms MishchenkoFomenko.Sec36.SymmetricPower.lev_pos
#print axioms MishchenkoFomenko.Sec36.SymmetricPower.isOpen_singleton_of_lev_ne_zero
#print axioms MishchenkoFomenko.Sec36.SymmetricPower.eq_of_lev_eq_zero
#print axioms MishchenkoFomenko.Sec36.SymmetricPower.encard_triple_le
#print axioms MishchenkoFomenko.Sec36.SymmetricPower.mem_preimage_Cset
#print axioms MishchenkoFomenko.Sec36.SymmetricPower.tendsto_pi3
#print axioms MishchenkoFomenko.Sec36.SymmetricPower.not_inC_x123
#print axioms MishchenkoFomenko.Sec36.SymmetricPower.not_isClosed_Cset
#print axioms MishchenkoFomenko.Sec36.SymmetricPower.lev_of_inC
#print axioms MishchenkoFomenko.Sec36.SymmetricPower.isClosed_Lev
#print axioms MishchenkoFomenko.Sec36.SymmetricPower.preimage_subset_Lev
#print axioms MishchenkoFomenko.Sec36.SymmetricPower.kinds_eq
#print axioms MishchenkoFomenko.Sec36.SymmetricPower.kinds_eq₂
#print axioms MishchenkoFomenko.Sec36.SymmetricPower.kindsInC_of_inC
#print axioms MishchenkoFomenko.Sec36.SymmetricPower.isOpen_near
#print axioms MishchenkoFomenko.Sec36.SymmetricPower.not_mem_closure_of_near
#print axioms MishchenkoFomenko.Sec36.SymmetricPower.inC_x13
#print axioms MishchenkoFomenko.Sec36.SymmetricPower.inC_x23
#print axioms MishchenkoFomenko.Sec36.SymmetricPower.isClosed_preimage_Cset
#print axioms MishchenkoFomenko.Sec36.SymmetricPower.exists_not_isOpen
#print axioms MishchenkoFomenko.Sec36.SymmetricPower.not_isQuotientMap_pi3
