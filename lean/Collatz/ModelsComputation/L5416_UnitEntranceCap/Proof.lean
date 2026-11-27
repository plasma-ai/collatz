/-
Collatz/ModelsComputation/L5416_UnitEntranceCap/Proof.lean -- proof of
claim L5416.

Wiki claim: wiki/theory/models_computation/moving_scale_hubs/L5416_unit_entrance_cap
(see Statement.lean for the statement transcription; the card's
_proof.md page carries the prose proof this module renders).

Proof route:

* The cap before transport: `cap_abstract` splits each class sum into the
  part capped at `h` and the excess above it, bounds the capped part by
  `h` times the unit count and the total excess by `M`, and concludes
  `U <= 2 h^2 W + 2 M^2` for the squared transported unit counts `W`
  (the algebra of (2)). The total excess is `sum_b (w_A(b) - k)_+`, at
  most the number of selected starts with `k` odd predecessors
  (`excess_le`, from L5413's `class_hyp`), hence at most `2 N^sigma`
  (`PC_card_le`, from L5413's `PC_count` and `two_pow_bound`).
* Removing the direct upper classes: a positive weight sits at a boundary
  below `A/2` or at one from `2A` that labels itself (`w_outside`,
  `piA_of_ge`), so the unit count at an upper label is at most
  `g_a^- + d_a` (`P_le`) and `sum_P_sq_le` gives `W <= J + 2A`. Every
  positive weight is at least one, so `J <= U` (`part_JU`); `part2`
  composes the real bound with `8 N^(log_3 4)`.
* Squares of fibres: `card_sq_le_JA` reads `|Y|^2 <= J(A)` off a set `Y`
  of lower boundary values with one common upper exit, and `leaf_sq_le`
  places the supported leaves of L5414 (`leaf_in`) in `S_A^-`.
* The pair floor: `count_two_heights` splits the good odd fertile points
  of L5412 (`count_leaves`) between the heights `A` and `2A` as in L5414
  and gives `l1 + l2 >= |V|` with `l1^2 <= J(A)`, `l2^2 <= J(2A)`;
  `part3` multiplies in the boxed floor of L5400 as in L5412's floor.
-/
import Mathlib
import Collatz.Core
import Collatz.ModelsComputation.L5400_BoxedPredecessorExitFloor.Proof
import Collatz.ModelsComputation.L5405_PrimitiveReturnLeafRecurrence.Proof
import Collatz.ModelsComputation.L5412_SelectedLeafFloor.Proof
import Collatz.ModelsComputation.L5413_AnnularFirstDipEnergy.Proof
import Collatz.ModelsComputation.L5414_AnnularTransportOperatorBarrier.Proof
import Collatz.ModelsComputation.L5416_UnitEntranceCap.Statement

namespace Collatz.L5416

open Collatz Collatz.L5405 Collatz.L5412 Collatz.L5413 Filter

/-! ## Squares of fibres -/

/-- The upper labels that can occur. -/
noncomputable def ImA (A : ℕ) : Finset ℕ :=
  (Finset.range (3 * A)).image (fun b => (piA A b).toNat)

theorem JA_support_sub (A : ℕ) :
    Function.support (fun a : ℕ => if 2 * A ≤ a then gA A a ^ 2 else 0) ⊆ (ImA A : Set ℕ) := by
  classical
  intro a ha
  rw [Function.mem_support] at ha
  by_cases h2 : 2 * A ≤ a
  · rw [if_pos h2] at ha
    have hg : gA A a ≠ 0 := fun h => ha (by simp [h])
    obtain ⟨b, hb⟩ := Finset.card_pos.mp (Nat.pos_of_ne_zero hg)
    simp only [Finset.mem_filter, SA, Finset.mem_range] at hb
    simp only [ImA, Finset.mem_coe, Finset.mem_image, Finset.mem_range]
    exact ⟨b, by omega, by omega⟩
  · rw [if_neg h2] at ha
    exact absurd rfl ha

theorem JA_support_finite (A : ℕ) :
    (Function.support fun a : ℕ => if 2 * A ≤ a then gA A a ^ 2 else 0).Finite :=
  (ImA A).finite_toSet.subset (JA_support_sub A)

theorem sq_le_JA {A a : ℕ} (ha : 2 * A ≤ a) (l : ℕ) (hl : l ≤ gA A a) : l ^ 2 ≤ JA A := by
  calc l ^ 2 ≤ gA A a ^ 2 := Nat.pow_le_pow_left hl 2
    _ = (if 2 * A ≤ a then gA A a ^ 2 else 0) := by rw [if_pos ha]
    _ ≤ JA A := single_le_finsum (f := fun a : ℕ => if 2 * A ≤ a then gA A a ^ 2 else 0) a
        (JA_support_finite A) (fun _ => Nat.zero_le _)

theorem card_sq_le_JA {A a : ℕ} (Y : Finset ℕ) (ha : 2 * A ≤ a)
    (hY : ∀ y ∈ Y, y ∈ SA A ∧ piA A y = (a : ℤ)) : Y.card ^ 2 ≤ JA A := by
  classical
  refine sq_le_JA ha _ ?_
  unfold gA
  exact Finset.card_le_card (fun y hy => Finset.mem_filter.mpr (hY y hy))

theorem IA_sub_SA {A y : ℕ} (h : y ∈ L5414.IA A) : y ∈ SA A := by
  unfold L5414.IA at h
  unfold SA
  simp only [Finset.mem_filter] at h ⊢
  exact ⟨h.1, h.2.1⟩

theorem leaf_sq_le {D a : ℕ} (Y : Finset ℕ)
    (hY : ∀ y ∈ Y, y % 3 = 2 ∧ 3 * D + 1 ≤ 4 * y ∧ y < D ∧ FirstExit (2 * (2 * D)) y a) :
    Y.card ^ 2 ≤ JA (2 * D) := by
  rcases Y.eq_empty_or_nonempty with rfl | ⟨y0, hy0⟩
  · simp
  obtain ⟨k, _, ha, _⟩ := (hY y0 hy0).2.2.2
  refine card_sq_le_JA Y ha (fun y hy => ?_)
  obtain ⟨h1, h2⟩ := L5414.leaf_in (hY y hy).1 (hY y hy).2.1 (hY y hy).2.2.1 (hY y hy).2.2.2
  exact ⟨IA_sub_SA h1, h2⟩

/-! ## The two heights -/

theorem count_two_heights {K b : ℕ} (V : Finset ℕ)
    (hV : ∀ v ∈ V, v % 2 = 1 ∧ ¬ 3 ∣ v ∧ Good v ∧
      ∃ kv, collatzT^[kv] v = b ∧ ∀ j ≤ kv, collatzT^[j] v < 2 ^ K)
    (hreach : ∃ kk, 4 * 2 ^ (K + 1) ≤ collatzT^[kk] b) :
    ∃ l1 l2 : ℕ, V.card ≤ l1 + l2 ∧ l1 ^ 2 ≤ JA (2 * 2 ^ K) ∧
      l2 ^ 2 ≤ JA (2 * (2 * 2 ^ K)) := by
  classical
  set D := 2 ^ K with hD
  obtain ⟨a1, h1⟩ := exists_firstExit (H := 2 * (2 * D)) (n := b) (by
    obtain ⟨kk, hkk⟩ := hreach
    refine ⟨kk, ?_⟩
    have : 2 * (2 * D) ≤ 4 * 2 ^ (K + 1) := by rw [pow_succ]; omega
    omega)
  obtain ⟨a2, h2⟩ := exists_firstExit (H := 2 * (2 * (2 * D))) (n := b) (by
    obtain ⟨kk, hkk⟩ := hreach
    refine ⟨kk, ?_⟩
    have : 2 * (2 * (2 * D)) = 4 * 2 ^ (K + 1) := by rw [pow_succ]; omega
    omega)
  set mm : ℕ → ℕ := fun v => v * 2 ^ (K - 1 - Nat.log 2 v) with hmm
  have hleaf : ∀ v ∈ V, mm v < D ∧ 3 * D + 1 ≤ 4 * mm v ∧ ¬ 3 ∣ mm v ∧
      FirstExit (2 * (2 * D)) (mm v) a1 ∧ FirstExit (2 * (2 * (2 * D))) (2 * mm v) a2 := by
    intro v hv
    obtain ⟨hodd, hv3, hgood, kv, hkv, hbd⟩ := hV v hv
    have hvA : v < 2 ^ K := by
      calc v = collatzT^[0] v := rfl
        _ < 2 ^ K := hbd 0 (Nat.zero_le _)
    obtain ⟨l1, l2, l3⟩ := leaf_facts (e := K - 1 - Nat.log 2 v) hv3 hgood hvA rfl
    refine ⟨l1, l2, l3, ?_, ?_⟩
    · have := exit_lift (H := 2 * (2 * D)) (e := K - 1 - Nat.log 2 v) (v := v)
        (fun j hj => by have := hbd j hj; omega) hkv
        (by rw [mul_comm]; omega) h1
      simpa only [hmm, mul_comm] using this
    · have := exit_lift (H := 2 * (2 * (2 * D))) (e := K - 1 - Nat.log 2 v + 1) (v := v)
        (fun j hj => by have := hbd j hj; omega) hkv
        (by rw [pow_succ]; nlinarith [l1]) h2
      have e2 : 2 ^ (K - 1 - Nat.log 2 v + 1) * v = 2 * mm v := by
        simp only [hmm]; rw [pow_succ]; ring
      rwa [e2] at this
  have hinj : ∀ v ∈ V, ∀ v' ∈ V, mm v = mm v' → v = v' := by
    intro v hv v' hv' h
    exact odd_mul_pow_inj (hV v hv).1 (hV v' hv').1 h
  have hsplit := Finset.card_filter_add_card_filter_not (s := V) (fun v => mm v % 3 = 1)
  refine ⟨(V.filter fun v => ¬ mm v % 3 = 1).card, (V.filter fun v => mm v % 3 = 1).card,
    by omega, ?_, ?_⟩
  · have hc : ((V.filter fun v => ¬ mm v % 3 = 1).image mm).card =
        (V.filter fun v => ¬ mm v % 3 = 1).card :=
      Finset.card_image_of_injOn (fun v hv v' hv' h =>
        hinj v (Finset.mem_filter.mp hv).1 v' (Finset.mem_filter.mp hv').1 h)
    rw [← hc]
    refine leaf_sq_le (D := D) (a := a1) _ (fun y hy => ?_)
    obtain ⟨v, hv, rfl⟩ := Finset.mem_image.mp hy
    obtain ⟨hvV, hv1⟩ := Finset.mem_filter.mp hv
    obtain ⟨l1, l2, l3, l4, l5⟩ := hleaf v hvV
    exact ⟨by omega, l2, l1, l4⟩
  · have hc : ((V.filter fun v => mm v % 3 = 1).image (fun v => 2 * mm v)).card =
        (V.filter fun v => mm v % 3 = 1).card :=
      Finset.card_image_of_injOn (fun v hv v' hv' h =>
        hinj v (Finset.mem_filter.mp hv).1 v' (Finset.mem_filter.mp hv').1 (by simpa using h))
    rw [← hc]
    refine leaf_sq_le (D := 2 * D) (a := a2) _ (fun y hy => ?_)
    obtain ⟨v, hv, rfl⟩ := Finset.mem_image.mp hy
    obtain ⟨hvV, hv1⟩ := Finset.mem_filter.mp hv
    obtain ⟨l1, l2, l3, l4, l5⟩ := hleaf v hvV
    exact ⟨by omega, by omega, by omega, l5⟩

/-! ## The pair floor -/

theorem part3 : ∀ A : ℕ, IsDyadic A → ∀ b : ℕ, b % 3 = 2 →
    64 * (b : ℝ) ≤ ((A : ℝ) / 2 - 1) / 2 ^ 40 →
    (∃ k : ℕ, 4 * A ≤ collatzT^[k] b) →
      ((236623599 / 222935164968095780060 : ℝ) ^ 2 /
          (2 * (9330 : ℝ) ^ 2 *
            (2 + (⌊Real.logb 2 (((A : ℝ) / 2 - 1) / 2 ^ 40)⌋ : ℝ)) ^ 2)) *
        ((((A : ℝ) / 2 - 1) / 2 ^ 40) / b) ^ ((41 : ℝ) / 32) ≤
          (JA A : ℝ) + (JA (2 * A) : ℝ) := by
  intro A ⟨k, hk2, hAk⟩ b hb hX hreach
  obtain ⟨K, rfl⟩ : ∃ K, k = K + 1 := ⟨k - 1, by omega⟩
  have hAK : A = 2 * 2 ^ K := by rw [hAk, pow_succ]; ring
  have hAR : (A : ℝ) / 2 = 2 ^ K := by rw [hAK]; push_cast; ring
  set X : ℝ := ((A : ℝ) / 2 - 1) / 2 ^ 40 with hXdef
  have hb0 : (0 : ℝ) < b := by
    have : 1 ≤ b := by omega
    exact_mod_cast this
  have hb1 : (1 : ℝ) ≤ b := by
    have : 1 ≤ b := by omega
    exact_mod_cast this
  have hX128 : (1 : ℝ) ≤ X := by linarith
  have hX0 : 0 ≤ X := by linarith
  set Xn := ⌊X⌋₊ with hXn
  have hXnX : (Xn : ℝ) ≤ X := Nat.floor_le hX0
  have hXnA : 2 ^ 40 * Xn + 1 ≤ 2 ^ K := by
    have h1 : (2 : ℝ) ^ 40 * Xn ≤ (2 : ℝ) ^ K - 1 := by
      have : (2 : ℝ) ^ 40 * X = (2 : ℝ) ^ K - 1 := by rw [hXdef, hAR]; field_simp
      nlinarith
    have h2 : ((2 ^ 40 * Xn + 1 : ℕ) : ℝ) ≤ ((2 ^ K : ℕ) : ℝ) := by push_cast; linarith
    exact_mod_cast h2
  -- the boxed starts
  have hfin := L5400.boxedStarts_finite b X
  set Pf := hfin.toFinset with hPf
  have hPcard : (L5400.K b X : ℝ) = Pf.card := by
    unfold L5400.K
    rw [Set.ncard_eq_toFinset_card _ hfin]
  have hP : ∀ n ∈ Pf, 1 ≤ n ∧ n ≤ Xn ∧
      ∃ k, collatzT^[k] n = b ∧ ∀ j ≤ k, collatzT^[j] n ≤ Xn := by
    intro n hn
    obtain ⟨h1, h2, kk, hkk, hj⟩ := (Set.Finite.mem_toFinset hfin).mp hn
    refine ⟨h1, Nat.le_floor h2, kk, hkk, fun j hjk => Nat.le_floor (hj j hjk)⟩
  obtain ⟨V, hVc, hV⟩ := count_leaves hb Pf hP
  have hbound : 2 ^ 35 * Xn < 2 ^ K := by omega
  have hV' : ∀ v ∈ V, v % 2 = 1 ∧ ¬ 3 ∣ v ∧ Good v ∧
      ∃ kv, collatzT^[kv] v = b ∧ ∀ j ≤ kv, collatzT^[j] v < 2 ^ K := by
    intro v hv
    obtain ⟨h1, h2, h3, kv, hkv, hbd⟩ := hV v hv
    exact ⟨h1, h2, h3, kv, hkv, fun j hj => lt_of_le_of_lt (hbd j hj) hbound⟩
  obtain ⟨l1, l2, hVl, hl1, hl2⟩ := count_two_heights (b := b) V hV'
    (by rw [← hAk]; exact hreach)
  rw [← hAK] at hl1 hl2
  have hlow : V.card ^ 2 ≤ 2 * (JA A + JA (2 * A)) := by
    calc V.card ^ 2 ≤ (l1 + l2) ^ 2 := Nat.pow_le_pow_left hVl 2
      _ ≤ 2 * (l1 ^ 2 + l2 ^ 2) := by nlinarith [sq_nonneg ((l1 : ℤ) - l2)]
      _ ≤ 2 * (JA A + JA (2 * A)) := by omega
  -- the floor of L5400
  have hfloor := L5400.claim.1 b hb X hX
  rw [hPcard] at hfloor
  have hlog : (⌊Real.logb 2 X⌋ : ℝ) = (Nat.log 2 Xn : ℝ) := by
    rw [floor_logb_two hX128]; simp [hXn]
  rw [hlog]
  set c : ℝ := 236623599 / 222935164968095780060 with hc
  have hc0 : 0 < c := by rw [hc]; norm_num
  set y : ℝ := (X / b) ^ ((41 : ℝ) / 64) with hy
  have hy0 : 0 ≤ y := by rw [hy]; positivity
  have hy2 : (X / b) ^ ((41 : ℝ) / 32) = y ^ 2 := by
    have : (41 : ℝ) / 32 = (41 / 64) * 2 := by norm_num
    rw [this, Real.rpow_mul (by positivity), Real.rpow_two]
  rw [hy2]
  have h1 : c * y ≤ 9330 * ((Nat.log 2 Xn : ℝ) + 2) * V.card := by
    have : (Pf.card : ℝ) ≤ 9330 * ((Nat.log 2 Xn : ℝ) + 2) * V.card := by exact_mod_cast hVc
    linarith
  have h2 : ((V.card : ℝ)) ^ 2 ≤ 2 * ((JA A : ℝ) + (JA (2 * A) : ℝ)) := by exact_mod_cast hlow
  have hL : (0 : ℝ) < 2 + (Nat.log 2 Xn : ℝ) := by positivity
  have h3 : (c * y) ^ 2 ≤ (9330 * ((Nat.log 2 Xn : ℝ) + 2) * V.card) ^ 2 :=
    pow_le_pow_left₀ (by positivity) h1 2
  rw [div_mul_eq_mul_div, div_le_iff₀ (by positivity)]
  have h4 : (9330 * ((Nat.log 2 Xn : ℝ) + 2) * V.card) ^ 2 =
      9330 ^ 2 * ((Nat.log 2 Xn : ℝ) + 2) ^ 2 * (V.card : ℝ) ^ 2 := by ring
  nlinarith [h2, h3, h4, mul_pos (by positivity : (0 : ℝ) < 9330 ^ 2) (pow_pos hL 2)]

/-! ## The cap before transport -/

theorem sum_ite_le (Im : Finset ℕ) (z : ℤ) (f : ℕ) :
    ∑ a ∈ Im, (if z = (a : ℤ) then f else 0) ≤ f := by
  by_cases h : ∃ a ∈ Im, z = (a : ℤ)
  · obtain ⟨a0, ha0, hz⟩ := h
    rw [Finset.sum_eq_single_of_mem a0 ha0]
    · simp [hz]
    · intro a _ hne
      rw [if_neg (by omega)]
  · rw [Finset.sum_eq_zero (fun a ha => if_neg (fun hh => h ⟨a, ha, hh⟩))]
    exact Nat.zero_le _

/-- The transport of the capped weights by a labelling `π`: the squared
class sums are at most `2 h^2` times the squared unit counts plus twice the
squared total excess. -/
theorem cap_abstract (R Im : Finset ℕ) (π : ℕ → ℤ) (w : ℕ → ℕ) (h M : ℕ)
    (hM : ∑ b ∈ R, (w b - h) ≤ M) :
    ∑ a ∈ Im, (∑ b ∈ R, if π b = (a : ℤ) then w b else 0) ^ 2 ≤
      2 * h ^ 2 * ∑ a ∈ Im,
        (∑ b ∈ R, if π b = (a : ℤ) then (if 0 < w b then 1 else 0) else 0) ^ 2 + 2 * M ^ 2 := by
  set u : ℕ → ℕ := fun a => ∑ b ∈ R, if π b = (a : ℤ) then w b else 0 with hu
  set T : ℕ → ℕ := fun a => ∑ b ∈ R, if π b = (a : ℤ) then min (w b) h else 0 with hT
  set E : ℕ → ℕ := fun a => ∑ b ∈ R, if π b = (a : ℤ) then w b - h else 0 with hE
  set P : ℕ → ℕ := fun a =>
    ∑ b ∈ R, if π b = (a : ℤ) then (if 0 < w b then 1 else 0) else 0 with hP
  have huTE : ∀ a, u a = T a + E a := by
    intro a
    simp only [hu, hT, hE]
    rw [← Finset.sum_add_distrib]
    refine Finset.sum_congr rfl fun b _ => ?_
    split_ifs <;> omega
  have hTP : ∀ a, T a ≤ h * P a := by
    intro a
    simp only [hT, hP]
    rw [Finset.mul_sum]
    refine Finset.sum_le_sum fun b _ => ?_
    split_ifs <;> omega
  have hEsum : ∑ a ∈ Im, E a ≤ M := by
    simp only [hE]
    rw [Finset.sum_comm]
    refine le_trans (Finset.sum_le_sum fun b _ => sum_ite_le Im (π b) (w b - h)) hM
  have h1 : ∀ a, u a ^ 2 ≤ 2 * (h ^ 2 * P a ^ 2) + 2 * E a ^ 2 := by
    intro a
    have := hTP a
    have h2 : T a ^ 2 ≤ (h * P a) ^ 2 := Nat.pow_le_pow_left this 2
    have h3 : (T a + E a) ^ 2 ≤ 2 * T a ^ 2 + 2 * E a ^ 2 := by
      zify
      nlinarith [sq_nonneg ((T a : ℤ) - E a)]
    rw [huTE a]
    nlinarith [h2, h3]
  calc ∑ a ∈ Im, u a ^ 2 ≤ ∑ a ∈ Im, (2 * (h ^ 2 * P a ^ 2) + 2 * E a ^ 2) :=
        Finset.sum_le_sum fun a _ => h1 a
    _ = 2 * h ^ 2 * ∑ a ∈ Im, P a ^ 2 + 2 * ∑ a ∈ Im, E a ^ 2 := by
        rw [Finset.sum_add_distrib, ← Finset.mul_sum, ← Finset.mul_sum, ← Finset.mul_sum]
        ring
    _ ≤ 2 * h ^ 2 * ∑ a ∈ Im, P a ^ 2 + 2 * M ^ 2 := by
        have h3 : ∑ a ∈ Im, E a ^ 2 ≤ M ^ 2 :=
          (sum_sq_le_sq_sum Im E).trans (Nat.pow_le_pow_left hEsum 2)
        omega

/-! ## The weights and the labelling -/

theorem w_outside {A b : ℕ} (h : 0 < w A b) : b < A / 2 ∨ 2 * A ≤ b := by
  classical
  unfold w at h
  obtain ⟨n, hn⟩ := Finset.card_pos.mp h
  obtain ⟨t, _, hb, _⟩ := firstBoundary_some.mp (Finset.mem_filter.mp hn).2
  unfold InAnnulus at hb
  omega

theorem piA_of_ge {A b : ℕ} (h : 2 * A ≤ b) : piA A b = (b : ℤ) := by
  unfold piA
  rw [if_pos h]

theorem gA_eq_zero {A a : ℕ} (ha : a < 2 * A) : gA A a = 0 := by
  classical
  unfold gA
  rw [Finset.card_eq_zero, Finset.filter_eq_empty_iff]
  intro b _ hb
  have := piA_nonneg_iff.mp (by rw [hb]; exact Int.natCast_nonneg a)
  omega

theorem JA_eq (A : ℕ) : JA A = ∑ a ∈ ImA A, gA A a ^ 2 := by
  classical
  unfold JA
  rw [finsum_eq_sum_of_support_subset (s := ImA A) _ (JA_support_sub A)]
  refine Finset.sum_congr rfl fun a _ => ?_
  by_cases h : 2 * A ≤ a
  · rw [if_pos h]
  · rw [if_neg h, gA_eq_zero (by omega)]
    rfl

theorem U_eq_sum (A : ℕ) :
    U A = ∑ a ∈ ImA A, (∑ b ∈ Finset.range (3 * A),
      if piA A b = (a : ℤ) then w A b else 0) ^ 2 := by
  classical
  unfold U
  simp_rw [transport_eq, count_pi]
  refine finsum_eq_sum_of_support_subset _ fun a ha => ?_
  simp only [Function.mem_support, ne_eq] at ha
  by_contra hnot
  apply ha
  rw [Finset.sum_eq_zero]
  · simp
  · intro b hb
    by_cases hpi : piA A b = (a : ℤ)
    · exfalso; apply hnot
      simp only [Finset.mem_coe, ImA, Finset.mem_image]
      exact ⟨b, hb, by omega⟩
    · simp [hpi]

theorem gA_le_u (A a : ℕ) :
    gA A a ≤ ∑ b ∈ Finset.range (3 * A), if piA A b = (a : ℤ) then w A b else 0 := by
  classical
  rw [← Finset.sum_filter]
  unfold gA
  calc ((SA A).filter (fun b => piA A b = (a : ℤ))).card
      = ∑ b ∈ (SA A).filter (fun b => piA A b = (a : ℤ)), 1 := by simp
    _ ≤ ∑ b ∈ (SA A).filter (fun b => piA A b = (a : ℤ)), w A b := by
        refine Finset.sum_le_sum fun b hb => ?_
        exact (Finset.mem_filter.mp (Finset.mem_filter.mp hb).1).2
    _ ≤ _ := by
        refine Finset.sum_le_sum_of_subset fun b hb => ?_
        obtain ⟨hbS, hpi⟩ := Finset.mem_filter.mp hb
        simp only [SA, Finset.mem_filter, Finset.mem_range] at hbS
        simp only [Finset.mem_filter, Finset.mem_range]
        exact ⟨by omega, hpi⟩

theorem part_JU (A : ℕ) : JA A ≤ U A := by
  rw [JA_eq, U_eq_sum]
  exact Finset.sum_le_sum fun a _ => Nat.pow_le_pow_left (gA_le_u A a) 2

theorem P_le (A a : ℕ) :
    (∑ b ∈ Finset.range (3 * A),
      if piA A b = (a : ℤ) then (if 0 < w A b then 1 else 0) else 0) ≤
      gA A a + (if 2 * A ≤ a ∧ a < 3 * A ∧ 0 < w A a then 1 else 0) := by
  classical
  set R := Finset.range (3 * A) with hR
  set F := R.filter (fun b => piA A b = (a : ℤ) ∧ 0 < w A b) with hF
  have hcard : (∑ b ∈ R, if piA A b = (a : ℤ) then (if 0 < w A b then 1 else 0) else 0) =
      F.card := by
    rw [hF, Finset.card_filter]
    refine Finset.sum_congr rfl fun b _ => ?_
    by_cases h1 : piA A b = (a : ℤ) <;> by_cases h2 : 0 < w A b <;> simp [h1, h2]
  have hsplit := Finset.card_filter_add_card_filter_not (s := F) (fun b => b < A / 2)
  have hb1 : (F.filter (fun b => b < A / 2)).card ≤ gA A a := by
    unfold gA
    refine Finset.card_le_card fun b hb => ?_
    simp only [hF, Finset.mem_filter, hR, Finset.mem_range] at hb
    simp only [SA, Finset.mem_filter, Finset.mem_range]
    exact ⟨⟨hb.2, hb.1.2.2⟩, hb.1.2.1⟩
  have hb2 : (F.filter (fun b => ¬ b < A / 2)).card ≤
      (if 2 * A ≤ a ∧ a < 3 * A ∧ 0 < w A a then 1 else 0) := by
    by_cases hc : 2 * A ≤ a ∧ a < 3 * A ∧ 0 < w A a
    · rw [if_pos hc]
      have : F.filter (fun b => ¬ b < A / 2) ⊆ {a} := by
        intro b hb
        simp only [hF, Finset.mem_filter, hR, Finset.mem_range] at hb
        have h1 := w_outside hb.1.2.2
        have h2 : 2 * A ≤ b := by omega
        have h3 := piA_of_ge h2
        rw [Finset.mem_singleton]
        omega
      exact (Finset.card_le_card this).trans (by simp)
    · rw [if_neg hc]
      have : F.filter (fun b => ¬ b < A / 2) = ∅ := by
        refine Finset.eq_empty_of_forall_notMem fun b hb => ?_
        simp only [hF, Finset.mem_filter, hR, Finset.mem_range] at hb
        have h1 := w_outside hb.1.2.2
        have h2 : 2 * A ≤ b := by omega
        have h3 := piA_of_ge h2
        apply hc
        have : b = a := by omega
        subst this
        exact ⟨h2, hb.1.1, hb.1.2.2⟩
      rw [this]; simp
  omega

theorem sum_gA_le (A : ℕ) : ∑ a ∈ ImA A, gA A a ≤ A / 2 := by
  classical
  have h1 : ∀ a, gA A a = ∑ b ∈ SA A, if piA A b = (a : ℤ) then 1 else 0 := by
    intro a
    unfold gA
    rw [Finset.card_filter]
  simp_rw [h1]
  rw [Finset.sum_comm]
  calc _ ≤ ∑ b ∈ SA A, 1 := Finset.sum_le_sum fun b _ => sum_ite_le (ImA A) (piA A b) 1
    _ = (SA A).card := by simp
    _ ≤ A / 2 := by
      unfold SA
      exact (Finset.card_filter_le _ _).trans (by simp)

theorem sum_dA_le (A : ℕ) :
    ∑ a ∈ ImA A, (if 2 * A ≤ a ∧ a < 3 * A ∧ 0 < w A a then 1 else 0) ≤ A := by
  classical
  calc _ = ((ImA A).filter (fun a => 2 * A ≤ a ∧ a < 3 * A ∧ 0 < w A a)).card :=
        (Finset.card_filter _ _).symm
    _ ≤ (Finset.Ico (2 * A) (3 * A)).card := by
        refine Finset.card_le_card fun a ha => ?_
        simp only [Finset.mem_filter] at ha
        simp only [Finset.mem_Ico]
        omega
    _ = A := by simp; omega

/-! ## The excess above the cap -/

theorem NA_odd_ann {e : ℕ} : ∀ n ∈ NA (4 * e), n % 2 = 1 ∧ InAnnulus (4 * e) n := by
  intro n hn
  simp only [NA, Finset.mem_filter, Finset.mem_Ico] at hn
  exact ⟨by omega, by unfold InAnnulus; omega⟩

open Classical in
theorem excess_le {e : ℕ} (he : 1 ≤ e) :
    ∑ b ∈ Finset.range (3 * (4 * e)), (w (4 * e) b - kA (4 * e)) ≤
      ((NA (4 * e)).filter (fun n => PC (2 * e) (kA (4 * e)) n)).card := by
  have hper : ∀ b, w (4 * e) b - kA (4 * e) ≤
      (((NA (4 * e)).filter (fun n => classLabel (4 * e) n = Sum.inl b)).filter
        (fun n => PC (2 * e) (kA (4 * e)) n)).card := by
    intro b
    have hw : w (4 * e) b =
        ((NA (4 * e)).filter (fun n => classLabel (4 * e) n = Sum.inl b)).card := by
      unfold w
      congr 1
      ext n
      simp only [Finset.mem_filter, classLabel_inl]
    have hsplit := Finset.card_filter_add_card_filter_not
      (s := (NA (4 * e)).filter (fun n => classLabel (4 * e) n = Sum.inl b))
      (fun n => PC (2 * e) (kA (4 * e)) n)
    have hc := class_hyp (k := kA (4 * e)) he (NA (4 * e)) NA_odd_ann (Sum.inl b)
    omega
  calc ∑ b ∈ Finset.range (3 * (4 * e)), (w (4 * e) b - kA (4 * e))
      ≤ ∑ b ∈ Finset.range (3 * (4 * e)),
        (((NA (4 * e)).filter (fun n => classLabel (4 * e) n = Sum.inl b)).filter
          (fun n => PC (2 * e) (kA (4 * e)) n)).card := Finset.sum_le_sum fun b _ => hper b
    _ = ((Finset.range (3 * (4 * e))).biUnion fun b =>
        ((NA (4 * e)).filter (fun n => classLabel (4 * e) n = Sum.inl b)).filter
          (fun n => PC (2 * e) (kA (4 * e)) n)).card := by
        symm
        refine Finset.card_biUnion fun b _ b' _ hne => ?_
        refine Finset.disjoint_left.mpr fun n hn hn' => hne ?_
        simp only [Finset.mem_filter] at hn hn'
        have := hn.1.2.symm.trans hn'.1.2
        exact Sum.inl_injective this
    _ ≤ _ := by
        refine Finset.card_le_card fun n hn => ?_
        simp only [Finset.mem_biUnion, Finset.mem_filter] at hn ⊢
        obtain ⟨b, _, ⟨h1, _⟩, h2⟩ := hn
        exact ⟨h1, h2⟩

open Classical in
theorem PC_card_le {e : ℕ} (he : 1 ≤ e) :
    (((NA (4 * e)).filter (fun n => PC (2 * e) (kA (4 * e)) n)).card : ℝ) ≤
      2 * Nreal (4 * e) ^ (Real.logb 3 2) := by
  set k := kA (4 * e) with hkdef
  have hN : Nreal (4 * e) = 3 * (e : ℝ) := by unfold Nreal; push_cast; ring
  have h1 : ((NA (4 * e)).filter (fun n => PC (2 * e) k n)).card ≤
      ((Finset.Ico (2 * e) (4 * (2 * e))).filter (fun x => x % 2 = 1 ∧ PC (2 * e) k x)).card := by
    refine Finset.card_le_card fun n hn => ?_
    simp only [Finset.mem_filter] at hn
    obtain ⟨ho, hA⟩ := NA_odd_ann n hn.1
    have := inAnn_iff.mp hA
    simp only [Finset.mem_filter, Finset.mem_Ico]
    exact ⟨⟨this.1, this.2⟩, ho, hn.2⟩
  have h2 := PC_count (2 * e) k
  have h3 := two_pow_bound (N := Nreal (4 * e)) (by
    rw [hN]
    have : (1 : ℝ) ≤ e := by exact_mod_cast he
    linarith) k hkdef
  have h4 : (3 * ((2 * e : ℕ) : ℝ) / (2 * 3 ^ k)) = Nreal (4 * e) / 3 ^ k := by
    rw [hN]; push_cast; field_simp
  rw [h4] at h2
  calc (((NA (4 * e)).filter (fun n => PC (2 * e) k n)).card : ℝ) ≤ _ := by exact_mod_cast h1
    _ ≤ _ := h2
    _ ≤ _ := h3

/-! ## The cap bound -/

theorem sum_P_sq_le (A : ℕ) :
    ∑ a ∈ ImA A, (∑ b ∈ Finset.range (3 * A),
      if piA A b = (a : ℤ) then (if 0 < w A b then 1 else 0) else 0) ^ 2 ≤ JA A + 2 * A := by
  have h1 : ∀ a ∈ ImA A, (∑ b ∈ Finset.range (3 * A),
      if piA A b = (a : ℤ) then (if 0 < w A b then 1 else 0) else 0) ^ 2 ≤
      gA A a ^ 2 + 2 * gA A a + (if 2 * A ≤ a ∧ a < 3 * A ∧ 0 < w A a then 1 else 0) := by
    intro a _
    have h2 := Nat.pow_le_pow_left (P_le A a) 2
    refine h2.trans ?_
    split_ifs <;> nlinarith
  calc _ ≤ ∑ a ∈ ImA A, (gA A a ^ 2 + 2 * gA A a +
        (if 2 * A ≤ a ∧ a < 3 * A ∧ 0 < w A a then 1 else 0)) := Finset.sum_le_sum h1
    _ = ∑ a ∈ ImA A, gA A a ^ 2 + 2 * ∑ a ∈ ImA A, gA A a +
        ∑ a ∈ ImA A, (if 2 * A ≤ a ∧ a < 3 * A ∧ 0 < w A a then 1 else 0) := by
        rw [Finset.sum_add_distrib, Finset.sum_add_distrib, Finset.mul_sum]
    _ ≤ JA A + 2 * A := by
        have := sum_gA_le A
        have := sum_dA_le A
        rw [JA_eq]
        omega

theorem part2 {e : ℕ} (he : 1 ≤ e) :
    (U (4 * e) : ℝ) ≤ 2 * (kA (4 * e) : ℝ) ^ 2 * ((JA (4 * e) : ℝ) + 3 * ((4 * e : ℕ) : ℝ)) +
      8 * Nreal (4 * e) ^ Real.logb 3 4 := by
  classical
  set M := ((NA (4 * e)).filter (fun n => PC (2 * e) (kA (4 * e)) n)).card with hM
  have hnat : U (4 * e) ≤ 2 * kA (4 * e) ^ 2 * (JA (4 * e) + 2 * (4 * e)) + 2 * M ^ 2 := by
    rw [U_eq_sum]
    refine (cap_abstract (Finset.range (3 * (4 * e))) (ImA (4 * e)) (piA (4 * e)) (w (4 * e))
      (kA (4 * e)) M (excess_le he)).trans ?_
    have := sum_P_sq_le (4 * e)
    have h2 := Nat.mul_le_mul_left (2 * kA (4 * e) ^ 2) this
    omega
  have hreal : (U (4 * e) : ℝ) ≤ 2 * (kA (4 * e) : ℝ) ^ 2 * ((JA (4 * e) : ℝ) + 2 * (4 * e : ℝ)) +
      2 * (M : ℝ) ^ 2 := by exact_mod_cast hnat
  have hMb : (M : ℝ) ≤ 2 * Nreal (4 * e) ^ (Real.logb 3 2) := PC_card_le he
  have hNpos : 0 ≤ Nreal (4 * e) := by unfold Nreal; positivity
  have hsq : (Nreal (4 * e) ^ (Real.logb 3 2)) ^ 2 = Nreal (4 * e) ^ Real.logb 3 4 := by
    rw [← Real.rpow_natCast, ← Real.rpow_mul hNpos]
    congr 1
    rw [show (4 : ℝ) = 2 ^ 2 by norm_num, Real.logb_pow]
    norm_num
    ring
  have hM2 : (M : ℝ) ^ 2 ≤ 4 * Nreal (4 * e) ^ Real.logb 3 4 := by
    have h0 : (0 : ℝ) ≤ M := Nat.cast_nonneg _
    have := pow_le_pow_left₀ h0 hMb 2
    rw [mul_pow, hsq] at this
    linarith
  have hk : (0 : ℝ) ≤ 2 * (kA (4 * e) : ℝ) ^ 2 * ((4 * e : ℕ) : ℝ) := by positivity
  push_cast at hk ⊢
  nlinarith

theorem claim : statement := by
  refine ⟨fun A _ => part_JU A, fun A hA => ?_, fun A hA => part3 A hA⟩
  obtain ⟨e, he, rfl⟩ := dyadic_four hA
  exact part2 he

end Collatz.L5416
