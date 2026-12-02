/-
Collatz/G2Divergence/L1016_P5DyadicJointHitCriterion/Proof.lean -- proof of
claim L1016.

Wiki claim: wiki/theory/g2_divergence/L1016_p5_dyadic_joint_hit_criterion
(see Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Anchor blocks: an anchor is `2^d * m` with `m` odd; at depths two and
  three the forward step satisfies `z < next z <= 2 z` and the backward
  rule recovers `z` exactly (`anchor_form`, `anchor_step`).
* The two windows: continuing the orbit supplies the forward window, and
  the blocks before the first crossing of `2^b` supply enough backward odd
  steps once `b >= 2 a 0 + 1` (`forward_window`, `backward_window`).
* Band hits: strict growth makes the orbit cross every dyadic boundary,
  and the doubling bound puts the first crossing below `2^(b+1)`, so every
  large band is hit (`orbit_band`, `hits_of_orbit`).
* The exclusions: only finitely many bands are empty, so the normalized
  sum over the bands from `m` to `2 m` stays at least `1/2` and cannot
  tend to zero (`sum_obstruction`, `claim`).
-/
import Collatz.G2Divergence.L1016_P5DyadicJointHitCriterion.Statement

open Collatz.L1016

namespace Collatz.L1016

/-- The exact valuation writes the anchor as a power of two times an odd number. -/
private lemma anchor_form {z : ℕ} (hz : IsAnchor z) :
    ∃ r : ℕ, z = 2 ^ depth z * (2 * r + 1) := by
  obtain ⟨w, hw⟩ : 2 ^ depth z ∣ z := pow_padicValNat_dvd
  have hz0 : z ≠ 0 := Nat.ne_of_gt (lt_of_lt_of_le (by decide : 0 < 4) hz.1)
  have hmax : ¬ 2 ^ (depth z + 1) ∣ z := pow_succ_padicValNat_not_dvd (p := 2) hz0
  have hodd : ¬ 2 ∣ w := by
    rintro ⟨u, hu⟩
    exact hmax ⟨u, hw.trans (by rw [hu, pow_succ, mul_assoc])⟩
  have hw' : w = 2 * (w / 2) + 1 := by omega
  exact ⟨w / 2, hw.trans (congrArg (2 ^ depth z * ·) hw')⟩

/-- Each forward step increases the anchor by at most a factor of two and
admits the specified backward step. -/
private lemma anchor_step {z : ℕ} (hz : IsAnchor z) :
    z < Collatz.L1016.next z ∧ Collatz.L1016.next z ≤ 2 * z ∧
      BackBlock (depth z) (Collatz.L1016.next z) z := by
  obtain ⟨r, hr⟩ := anchor_form hz
  rcases hz.2 with h | h
  · have hz' : z = 4 * (2 * r + 1) := by simpa [h] using hr
    have hn : Collatz.L1016.next z = 9 * r + 5 := by
      norm_num [Collatz.L1016.next, h]
      omega
    refine ⟨by omega, by omega, Or.inl h, ⟨2 * r + 1, ?_⟩, ?_, hz.1⟩
    · norm_num [h, hn]
      omega
    · norm_num [h, hn]
      omega
  · have hz' : z = 8 * (2 * r + 1) := by simpa [h] using hr
    have hn : Collatz.L1016.next z = 27 * r + 14 := by
      norm_num [Collatz.L1016.next, h]
      omega
    refine ⟨by omega, by omega, Or.inr h, ⟨2 * r + 1, ?_⟩, ?_, hz.1⟩
    · norm_num [h, hn]
      omega
    · norm_num [h, hn]
      omega

private lemma forward_window {a : ℕ → ℕ} (ha : IsP5Orbit a) (n : ℕ) :
    ∀ j, ∃ t e, n ≤ t ∧ FwdReach (a j) t e := by
  induction n with
  | zero =>
    intro j
    exact ⟨0, a j, le_rfl, FwdReach.refl (ha j).1⟩
  | succ n ih =>
    intro j
    obtain ⟨t, e, ht, he⟩ := ih (j + 1)
    rw [(ha j).2] at he
    exact ⟨t + depth (a j) + 1, e, by omega, FwdReach.step (ha j).1 he⟩

private lemma backward_window {a : ℕ → ℕ} (ha : IsP5Orbit a) (j : ℕ) :
    ∃ k, 2 * j ≤ k ∧ BackReach (a j) k := by
  induction j with
  | zero => exact ⟨0, by decide, BackReach.refl _⟩
  | succ j ih =>
    obtain ⟨k, hk, hb⟩ := ih
    have hd : 2 ≤ depth (a j) := by rcases (ha j).1.2 with h | h <;> omega
    refine ⟨k + depth (a j), by omega, ?_⟩
    rw [(ha j).2]
    exact BackReach.step (depth (a j)) (anchor_step (ha j).1).2.2 hb

/-- Take the first orbit index crossing the lower edge of the band.
The upper growth bound also gives a lower bound on this index. -/
private lemma orbit_band {a : ℕ → ℕ} (ha : IsP5Orbit a) {b : ℕ}
    (hb : 2 * a 0 + 1 ≤ b) :
    ∃ j, 2 ^ b ≤ a j ∧ a j < 2 * 2 ^ b ∧ b + 1 ≤ 2 * j := by
  have step (j : ℕ) : a j < a (j + 1) ∧ a (j + 1) ≤ 2 * a j := by
    rw [(ha j).2]
    obtain ⟨hlt, hle, _⟩ := anchor_step (ha j).1
    exact ⟨hlt, hle⟩
  have bounds (j : ℕ) : j ≤ a j ∧ a j ≤ 2 ^ (a 0 + j) := by
    induction j with
    | zero => exact ⟨Nat.zero_le _, (show a 0 < 2 ^ a 0 from Nat.lt_two_pow_self).le⟩
    | succ j ih =>
      obtain ⟨hlt, hle⟩ := step j
      refine ⟨Nat.succ_le_of_lt (ih.1.trans_lt hlt), ?_⟩
      calc
        a (j + 1) ≤ 2 * a j := hle
        _ ≤ 2 * 2 ^ (a 0 + j) := Nat.mul_le_mul_left _ ih.2
        _ = 2 ^ (a 0 + (j + 1)) := (pow_succ' (2 : ℕ) (a 0 + j)).symm
  have hex : ∃ j, 2 ^ b ≤ a j := ⟨2 ^ b, (bounds _).1⟩
  let j := Nat.find hex
  have hlo : 2 ^ b ≤ a j := Nat.find_spec hex
  have hhi : a j < 2 * 2 ^ b := by
    cases hj : j with
    | zero =>
      have hpow : b < 2 ^ b := Nat.lt_two_pow_self
      omega
    | succ i =>
      have hi : i < Nat.find hex := by change i < j; omega
      have hprev : ¬ 2 ^ b ≤ a i := Nat.find_min hex hi
      have hstep := (step i).2
      omega
  have hindex : b ≤ a 0 + j :=
    (Nat.pow_le_pow_iff_right (by decide : 1 < 2)).mp (hlo.trans (bounds j).2)
  exact ⟨j, hlo, hhi, by omega⟩

private lemma hits_of_orbit (horb : ∃ a, IsP5Orbit a) :
    ∃ b₀, ∀ b, b₀ ≤ b → 1 ≤ N b := by
  obtain ⟨a, ha⟩ := horb
  refine ⟨2 * a 0 + 1, ?_⟩
  intro b hb
  obtain ⟨j, hlo, hhi, hj⟩ := orbit_band ha hb
  have hK : Kb b ≤ b + 1 := by
    apply Nat.sInf_le
    change 2 * 2 ^ b < 3 ^ (b + 1)
    rw [← pow_succ']
    exact Nat.pow_lt_pow_left (by decide) (Nat.succ_ne_zero b)
  obtain ⟨k, hk, hback⟩ := backward_window ha j
  have hmem : a j ∈ hitSet b :=
    ⟨hlo, hhi, forward_window ha (Lb b) j, k, hK.trans (hj.trans hk), hback⟩
  have hfin : (hitSet b).Finite :=
    (Set.finite_lt_nat (2 * 2 ^ b)).subset (fun _ hz => hz.2.1)
  exact (Set.ncard_pos hfin).2 ⟨a j, hmem⟩

private lemma sum_obstruction
    (ht : Filter.Tendsto
      (fun B : ℕ => (∑ b ∈ Finset.Icc 3 B, (N b : ℝ)) / B)
      Filter.atTop (nhds 0)) (horb : ∃ a, IsP5Orbit a) : False := by
  obtain ⟨b₀, hN⟩ := hits_of_orbit horb
  have hevent : ∀ᶠ B : ℕ in Filter.atTop,
      (∑ b ∈ Finset.Icc 3 B, (N b : ℝ)) / B < 1 / 2 :=
    ht.eventually (gt_mem_nhds (by norm_num : (0 : ℝ) < 1 / 2))
  obtain ⟨s, hs⟩ := Filter.eventually_atTop.mp hevent
  let m := max 3 (max b₀ s)
  have hm3 : 3 ≤ m := le_max_left _ _
  have hmb : b₀ ≤ m := (le_max_left _ _).trans (le_max_right _ _)
  have hms : s ≤ m := (le_max_right _ _).trans (le_max_right _ _)
  -- The bands from m through 2m alone contribute at least m.
  have hsum : (m : ℝ) ≤ ∑ b ∈ Finset.Icc 3 (2 * m), (N b : ℝ) := by
    calc
      (m : ℝ) ≤ ((Finset.Icc m (2 * m)).card : ℝ) := by
        exact_mod_cast (show m ≤ (Finset.Icc m (2 * m)).card by rw [Nat.card_Icc]; omega)
      _ = ∑ _b ∈ Finset.Icc m (2 * m), (1 : ℝ) := by simp
      _ ≤ ∑ b ∈ Finset.Icc m (2 * m), (N b : ℝ) := by
        apply Finset.sum_le_sum
        intro b hb
        exact_mod_cast hN b (hmb.trans (Finset.mem_Icc.mp hb).1)
      _ ≤ ∑ b ∈ Finset.Icc 3 (2 * m), (N b : ℝ) := by
        apply Finset.sum_le_sum_of_subset_of_nonneg (Finset.Icc_subset_Icc hm3 le_rfl)
        intro b _ _
        positivity
  have hsmall := hs (2 * m) (by omega)
  have hden : (0 : ℝ) < ((2 * m : ℕ) : ℝ) := by
    exact_mod_cast (show 0 < 2 * m by omega)
  have hupper := (div_lt_iff₀ hden).mp hsmall
  push_cast at hupper
  linarith only [hsum, hupper]

/-- Claim L1016. -/
theorem claim : statement := by
  refine ⟨hits_of_orbit, ?_, sum_obstruction⟩
  intro hinf horb
  obtain ⟨b₀, hN⟩ := hits_of_orbit horb
  apply hinf
  apply (Set.finite_lt_nat b₀).subset
  intro b hb
  change b < b₀
  by_contra! hlarge
  have hpos := hN b hlarge
  have hzero : N b = 0 := hb.2
  omega

end Collatz.L1016
