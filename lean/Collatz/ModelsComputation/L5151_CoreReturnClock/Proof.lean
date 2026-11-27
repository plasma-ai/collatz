/-
Collatz/ModelsComputation/L5151_CoreReturnClock/Proof.lean -- proof of
claim L5151.

Wiki claim: wiki/theory/models_computation/sparse_transport/L5151_core_return_clock
(see Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* States and the rank: `coreD` and `coreE` are described by `Val`, `j`
  and `3^j v mod 4` (`mem_coreD`, `mem_coreE`); one reassignment keeps
  the pair valid and strictly lowers the source rank `2^j v^2`
  (`mval`, from `2 beta(pi(n)) <= (n + 1)^2`, `two_rk_burstAddr_le`), so
  every chain stops (`stop_exists`, `chain_induction`) and
  `endPt`/`chainSum` satisfy the one-step recursions
  (`endPt_of_mem`, `chainSum_of_mem`); `rstar_mem_holds`.
* One reassignment against the hitting time of `o`: the exact mergers
  of L5150 (`merge_seven`, `merge_three`, `burstSucc_two_one`) give,
  for each case, `hitTime y n` iff `hitTime (M y) m` with
  `n = lag + m` (`step_rel`); along a chain (`chain_rel`), and from `x`
  through `Q x`, this is `timeIdentity_holds`.
* Nonnegative time: the invariant `inv_chain` (a pending `-1` for a
  `B` state, an `A` step paying `+1`, a `-1` step ending in `A` or `D`
  with `z = 3 mod 8`) gives `delta >= 0` and the equality case
  (`delta_bounds_aux`); at such an endpoint `Q` lands in `A`
  (`succ_of_Zp`), so `delta >= 1` (`delta_ge_one`).
* Termination equivalence: strong induction on the hitting time using
  `delta >= 0` and the equality case (`hit_imp_rstar_term`), and
  induction on the number of induced steps (`rstar_term_imp`).
* Unique incoming core state: a `D` predecessor of `(h, u)` is forced
  by mod 3 to be the top fiber element `N = 2^(h+1) u - 1`
  (`pred_fwd`, `pred_fwd'`), which exists when `v3(N) >= 2`
  (`pred_bwd`); injectivity follows (`predecessor_holds`).
* The sparse spike: for `r = 5 mod 32`, `3^r = 128 B + 115` and the
  two steps are computed in `B` (`sparseSpike_holds`).
* No envelope: the single atom `(r, 1)` of `a_D` lands at
  `(2, (3^(r+1)+7)/32)`, whose ratio to `a_D` is `>= (9/2)^r / 256`
  (`noBoundedEnvelope_holds`).
-/
import Collatz.ModelsComputation.L5151_CoreReturnClock.Statement
import Collatz.ModelsComputation.L5150_PositiveCoreReduction.Proof
import Mathlib

namespace Collatz.L5151

open Collatz.L5150

/-! ## Valid pairs, `D`, `E` and the rank -/

/-- A pair `(j, v)` of `X ∪ {o}`. -/
def Val (y : ℕ × ℕ) : Prop :=
  1 ≤ y.1 ∧ 1 ≤ y.2 ∧ Nat.Coprime y.2 6

theorem mem_coreD {y : ℕ × ℕ} :
    y ∈ coreD ↔ Val y ∧ 2 ≤ y.1 ∧ 3 ^ y.1 * y.2 % 4 = 3 := by
  constructor
  · rintro ⟨s, hs, rfl⟩
    exact ⟨⟨s.2.1, s.2.2.1, s.2.2.2.1⟩, hs.1, hs.2⟩
  · rintro ⟨⟨h1, h2, h3⟩, h4, h5⟩
    refine ⟨⟨y, h1, h2, h3, fun h => ?_⟩, ⟨h4, h5⟩, rfl⟩
    rw [h] at h4
    simp at h4

theorem mem_coreE {y : ℕ × ℕ} :
    y ∈ coreE ↔
      Val y ∧ y ≠ (1, 1) ∧ (y.1 = 1 ∨ (2 ≤ y.1 ∧ 3 ^ y.1 * y.2 % 4 = 1)) := by
  constructor
  · rintro ⟨s, hs, rfl⟩
    refine ⟨⟨s.2.1, s.2.2.1, s.2.2.2.1⟩, s.2.2.2.2, ?_⟩
    rcases hs with hA | hB
    · exact Or.inl hA
    · exact Or.inr ⟨hB.1, hB.2⟩
  · rintro ⟨⟨h1, h2, h3⟩, h4, h5⟩
    refine ⟨⟨y, h1, h2, h3, h4⟩, ?_, rfl⟩
    rcases h5 with h | h
    · exact Or.inl h
    · exact Or.inr h

/-- The source rank `beta(j, v) = 2^j v^2`. -/
def rk (y : ℕ × ℕ) : ℕ :=
  2 ^ y.1 * y.2 ^ 2

theorem val_odd {y : ℕ × ℕ} (hy : Val y) : y.2 % 2 = 1 := (coprime_six_mod hy.2.2).1

theorem val_mod_four {y : ℕ × ℕ} (hy : Val y) :
    3 ^ y.1 * y.2 % 4 = 1 ∨ 3 ^ y.1 * y.2 % 4 = 3 := by
  have := three_pow_mul_odd y.1 y.2 (val_odd hy)
  omega

theorem val_burstSucc {y : ℕ × ℕ} (hy : Val y) : Val (burstSucc y) := by
  have h3 := three_pow_mul_ge hy.1 hy.2.1
  exact burstAddr_mem (oddPart_odd (by omega))

theorem val_origin : Val (1, 1) := ⟨le_rfl, le_rfl, by norm_num⟩

/-! ## Burst addresses and the rank -/

/-- The only odd `n` with address `o` is `1`. -/
theorem burstAddr_eq_origin {n : ℕ} (hn : Odd n) (h : burstAddr n = (1, 1)) : n = 1 := by
  obtain ⟨c, rfl⟩ := hn
  obtain ⟨a, b, q, hq, hc⟩ := exists_decomp (show c + 1 ≠ 0 by omega)
  rw [burstAddr_eq, show 2 * c + 1 + 1 = 2 ^ (a + 1) * 3 ^ b * q by
    rw [show 2 * c + 1 + 1 = 2 * (c + 1) by ring, hc]; ring, addr_eq _ _ _ hq] at h
  simp only [Prod.mk.injEq] at h
  obtain ⟨h1, h2⟩ := h
  have ha : a = 0 := by omega
  have hb : b = 0 := by omega
  subst ha hb h2
  simp at hc
  omega

/-- `2 beta(pi(n)) <= (n + 1)^2` for odd `n`. -/
theorem two_rk_burstAddr_le {n : ℕ} (hn : Odd n) : 2 * rk (burstAddr n) ≤ (n + 1) ^ 2 := by
  obtain ⟨c, rfl⟩ := hn
  obtain ⟨a, b, q, hq, hc⟩ := exists_decomp (show c + 1 ≠ 0 by omega)
  have hn1 : 2 * c + 1 + 1 = 2 ^ (a + 1) * 3 ^ b * q := by
    rw [show 2 * c + 1 + 1 = 2 * (c + 1) by ring, hc]; ring
  rw [burstAddr_eq, hn1, addr_eq _ _ _ hq]
  simp only [rk]
  have h1 : 2 ^ (a + 2 + b) ≤ 2 ^ (2 * a + 2) * 9 ^ b := by
    rw [pow_add]
    exact Nat.mul_le_mul (Nat.pow_le_pow_right (by norm_num) (by omega))
      (Nat.pow_le_pow_left (by norm_num) b)
  calc 2 * (2 ^ (a + 1 + b) * q ^ 2) = 2 ^ (a + 2 + b) * q ^ 2 := by ring
    _ ≤ 2 ^ (2 * a + 2) * 9 ^ b * q ^ 2 := Nat.mul_le_mul_right _ h1
    _ = (2 ^ (a + 1) * 3 ^ b * q) ^ 2 := by
      rw [mul_pow, mul_pow, ← pow_mul, ← pow_mul]
      rw [show (9 : ℕ) = 3 ^ 2 by norm_num, ← pow_mul]
      ring_nf

theorem mval {y : ℕ × ℕ} (hE : y ∈ coreE) : Val (reassign y) ∧ rk (reassign y) < rk y := by
  obtain ⟨hy, hne, hcase⟩ := mem_coreE.mp hE
  obtain ⟨j, v⟩ := y
  simp only at hy hne hcase
  by_cases hj : j = 1
  · subst hj
    have hv : 2 ≤ v := by
      have h1v : 1 ≤ v := hy.2.1
      by_contra hv
      exact hne (Prod.ext rfl (by simp only; omega))
    have hred : reassign (1, v) = burstSucc (1, v) := by simp [reassign]
    rw [hred]
    refine ⟨val_burstSucc hy, ?_⟩
    have hodd : v % 2 = 1 := val_odd hy
    have hQ : burstSucc (1, v) = burstAddr (oddPart (3 * v - 1)) := by simp [burstSucc]
    have h3 : 3 * v - 1 ≠ 0 := by omega
    have hN := two_pow_padicValNat_mul_oddPart (3 * v - 1)
    have he : 1 ≤ padicValNat 2 (3 * v - 1) :=
      one_le_padicValNat_of_dvd h3 (by omega)
    have hn2 : 2 * oddPart (3 * v - 1) ≤ 3 * v - 1 := by
      calc 2 * oddPart (3 * v - 1) = 2 ^ 1 * oddPart (3 * v - 1) := by ring
        _ ≤ 2 ^ padicValNat 2 (3 * v - 1) * oddPart (3 * v - 1) :=
          Nat.mul_le_mul_right _ (Nat.pow_le_pow_right (by norm_num) he)
        _ = _ := hN
    have hodd' : Odd (oddPart (3 * v - 1)) := oddPart_odd h3
    have hq := two_rk_burstAddr_le hodd'
    rw [hQ]
    simp only [rk] at hq ⊢
    set n := oddPart (3 * v - 1)
    have h4 : 2 * (n + 1) ≤ 3 * v + 1 := by omega
    have h5 : (2 * (n + 1)) ^ 2 ≤ (3 * v + 1) ^ 2 := Nat.pow_le_pow_left h4 2
    simp only [pow_one]
    nlinarith
  · have hj2 : 2 ≤ j := by have := hy.1; omega
    have hred : reassign (j, v) = (j - 1, v) := by simp [reassign, hj]
    rw [hred]
    refine ⟨⟨by simp only; omega, hy.2.1, hy.2.2⟩, ?_⟩
    simp only [rk]
    have : 2 ^ (j - 1) < 2 ^ j := Nat.pow_lt_pow_right (by norm_num) (by omega)
    have hv : 0 < v ^ 2 := by have := hy.2.1; positivity
    exact Nat.mul_lt_mul_of_pos_right this hv

/-! ## The reassignment chain -/

/-- Induction along reassignment chains (the rank decreases). -/
theorem chain_induction (P : ℕ × ℕ → Prop) (h0 : ∀ y, Val y → y ∉ coreE → P y)
    (h1 : ∀ y, Val y → y ∈ coreE → P (reassign y) → P y) : ∀ y, Val y → P y := by
  intro y hy
  induction' hN : rk y using Nat.strong_induction_on with N ih generalizing y
  by_cases hE : y ∈ coreE
  · obtain ⟨hv, hlt⟩ := mval hE
    exact h1 y hy hE (ih (rk (reassign y)) (hN ▸ hlt) (reassign y) hv rfl)
  · exact h0 y hy hE

theorem stop_exists (y : ℕ × ℕ) (hy : Val y) : ∃ k, reassign^[k] y ∉ coreE := by
  refine chain_induction (fun y => ∃ k, reassign^[k] y ∉ coreE) (fun y _ hE => ⟨0, hE⟩) ?_ y hy
  rintro y _ _ ⟨k, hk⟩
  exact ⟨k + 1, by rwa [Function.iterate_succ_apply]⟩

theorem stopTime_spec {y : ℕ × ℕ} (h : ∃ k, reassign^[k] y ∉ coreE) :
    reassign^[stopTime y] y ∉ coreE ∧ ∀ i < stopTime y, reassign^[i] y ∈ coreE := by
  refine ⟨Nat.sInf_mem h, fun i hi => ?_⟩
  by_contra hc
  exact Nat.notMem_of_lt_sInf hi hc

theorem stopTime_zero {y : ℕ × ℕ} (h : y ∉ coreE) : stopTime y = 0 :=
  Nat.eq_zero_of_le_zero (Nat.sInf_le (by simpa using h))

theorem stopTime_succ {y : ℕ × ℕ} (hy : Val y) (hE : y ∈ coreE) :
    stopTime y = stopTime (reassign y) + 1 := by
  obtain ⟨hv, -⟩ := mval hE
  obtain ⟨h1, -⟩ := stopTime_spec (stop_exists _ hv)
  obtain ⟨g1, -⟩ := stopTime_spec (stop_exists y hy)
  apply le_antisymm
  · apply Nat.sInf_le
    show reassign^[stopTime (reassign y) + 1] y ∉ coreE
    rwa [Function.iterate_succ_apply]
  · rcases ht : stopTime y with _ | t
    · rw [ht] at g1
      exact absurd hE (by simpa using g1)
    · rw [ht] at g1
      have : stopTime (reassign y) ≤ t := by
        apply Nat.sInf_le
        show reassign^[t] (reassign y) ∉ coreE
        rwa [Function.iterate_succ_apply] at g1
      omega

/-- The end of the chain from `y`. -/
noncomputable def endPt (y : ℕ × ℕ) : ℕ × ℕ :=
  reassign^[stopTime y] y

/-- The lag sum along the chain from `y`. -/
noncomputable def chainSum (y : ℕ × ℕ) : ℤ :=
  ∑ k ∈ Finset.range (stopTime y), reassignLag (reassign^[k] y)

theorem endPt_of_not {y : ℕ × ℕ} (h : y ∉ coreE) : endPt y = y := by
  simp [endPt, stopTime_zero h]

theorem chainSum_of_not {y : ℕ × ℕ} (h : y ∉ coreE) : chainSum y = 0 := by
  simp [chainSum, stopTime_zero h]

theorem endPt_of_mem {y : ℕ × ℕ} (hy : Val y) (hE : y ∈ coreE) :
    endPt y = endPt (reassign y) := by
  simp only [endPt]
  rw [stopTime_succ hy hE, Function.iterate_succ_apply]

theorem chainSum_of_mem {y : ℕ × ℕ} (hy : Val y) (hE : y ∈ coreE) :
    chainSum y = reassignLag y + chainSum (reassign y) := by
  simp only [chainSum]
  rw [stopTime_succ hy hE, Finset.sum_range_succ']
  simp only [Function.iterate_succ_apply, Function.iterate_zero, id]
  ring

theorem rstar_eq (x : ℕ × ℕ) : rstar x = endPt (burstSucc x) := rfl

theorem delta_eq (x : ℕ × ℕ) : delta x = 1 + chainSum (burstSucc x) := rfl

theorem not_mem_E {y : ℕ × ℕ} (hy : Val y) (hE : y ∉ coreE) : y = (1, 1) ∨ y ∈ coreD := by
  by_cases ho : y = (1, 1)
  · exact Or.inl ho
  · right
    rw [mem_coreE] at hE
    rw [mem_coreD]
    have h1 : y.1 ≠ 1 := fun h => hE ⟨hy, ho, Or.inl h⟩
    have h2 := val_mod_four hy
    have h3 : 2 ≤ y.1 := by have := hy.1; omega
    refine ⟨hy, h3, ?_⟩
    by_contra h4
    exact hE ⟨hy, ho, Or.inr ⟨h3, by omega⟩⟩

theorem endPt_mem {y : ℕ × ℕ} (hy : Val y) : endPt y ∈ coreD ∨ endPt y = (1, 1) := by
  refine chain_induction (fun y => endPt y ∈ coreD ∨ endPt y = (1, 1)) ?_ ?_ y hy
  · intro y hy hE
    rw [endPt_of_not hE]
    rcases not_mem_E hy hE with h | h
    · exact Or.inr h
    · exact Or.inl h
  · intro y hy hE ih
    rwa [endPt_of_mem hy hE]

/-! ## Hitting times and the one-step relation -/

theorem hit_zero {y : ℕ × ℕ} : hitTime y 0 ↔ y = (1, 1) := by
  simp [hitTime]

theorem hit_succ {y : ℕ × ℕ} (hy : y ≠ (1, 1)) {n : ℕ} :
    hitTime y (n + 1) ↔ hitTime (burstSucc y) n := by
  unfold hitTime
  rw [Function.iterate_succ_apply]
  constructor
  · rintro ⟨h1, h2⟩
    refine ⟨h1, fun m hm => ?_⟩
    have := h2 (m + 1) (by omega)
    rwa [Function.iterate_succ_apply] at this
  · rintro ⟨h1, h2⟩
    refine ⟨h1, fun m hm => ?_⟩
    cases m with
    | zero => simpa using hy
    | succ m =>
      rw [Function.iterate_succ_apply]
      exact h2 m (by omega)

theorem hit_origin {n : ℕ} : hitTime (1, 1) n ↔ n = 0 := by
  constructor
  · rintro ⟨-, h2⟩
    by_contra hn
    exact h2 0 (by omega) rfl
  · rintro rfl
    simp [hitTime]

theorem three_pow_mul_ne_three {k v : ℕ} (hk : 1 ≤ k) (hv : 1 ≤ v) (hex : (k + 1, v) ≠ (2, 1)) :
    3 ^ k * v ≠ 3 := by
  intro h
  rcases Nat.lt_or_ge k 2 with hk2 | hk2
  · have hk1 : k = 1 := by omega
    subst hk1
    apply hex
    have : v = 1 := by omega
    subst this
    rfl
  · have : 3 ^ 2 ≤ 3 ^ k := Nat.pow_le_pow_right (by norm_num) hk2
    nlinarith

theorem step_rel {y : ℕ × ℕ} (hE : y ∈ coreE) (n : ℕ) :
    hitTime y n ↔ ∃ m : ℕ, hitTime (reassign y) m ∧ (n : ℤ) = reassignLag y + m := by
  obtain ⟨hv, hne, hcase⟩ := mem_coreE.mp hE
  obtain ⟨j, v⟩ := y
  simp only at hv hne hcase
  by_cases hj : j = 1
  · subst hj
    have hred : reassign (1, v) = burstSucc (1, v) := by simp [reassign]
    have hlag : reassignLag (1, v) = 1 := by simp [reassignLag]
    rw [hred, hlag]
    cases n with
    | zero =>
      constructor
      · intro h
        exact absurd (hit_zero.mp h) hne
      · rintro ⟨m, -, h⟩
        omega
    | succ n =>
      rw [hit_succ hne]
      constructor
      · intro h
        exact ⟨n, h, by push_cast; ring⟩
      · rintro ⟨m, hm, h⟩
        have : m = n := by omega
        subst this
        exact hm
  · obtain ⟨k, rfl⟩ : ∃ k, j = k + 1 := ⟨j - 1, by have := hv.1; omega⟩
    have hk : 1 ≤ k := by omega
    have hk1 : k + 1 ≠ 1 := by omega
    have hz4 : 3 ^ k * v % 4 = 3 := by
      have e : 3 ^ (k + 1) * v = 3 * (3 ^ k * v) := by ring
      rcases hcase with h | ⟨-, h⟩
      · exact absurd h hj
      · omega
    have hk0 : k ≠ 0 := by omega
    have hred : reassign (k + 1, v) = (k, v) := by simp [reassign, hk0]
    by_cases hex : (k + 1, v) = (2, 1)
    · simp only [Prod.mk.injEq] at hex
      obtain ⟨h1, h2⟩ := hex
      have hk1' : k = 1 := by omega
      subst hk1' h2
      have hred' : reassign (1 + 1, 1) = (1, 1) := by simp [reassign]
      have hlag : reassignLag (1 + 1, 1) = 1 := by simp [reassignLag]
      have hQ : burstSucc (1 + 1, 1) = (1, 1) := burstSucc_two_one
      rw [hred', hlag]
      cases n with
      | zero =>
        constructor
        · intro h
          exact absurd (hit_zero.mp h) hne
        · rintro ⟨m, -, h⟩
          omega
      | succ n =>
        rw [hit_succ hne, hQ, hit_origin]
        constructor
        · intro h
          subst h
          exact ⟨0, hit_origin.mpr rfl, by simp⟩
        · rintro ⟨m, hm, h⟩
          have := hit_origin.mp hm
          omega
    · have hz8 : 3 ^ k * v % 8 = 7 ∨ 3 ^ k * v % 8 = 3 := by omega
      have hp : (k, v) ≠ (1, 1) := by
        intro h
        simp only [Prod.mk.injEq] at h
        obtain ⟨h1, h2⟩ := h
        subst h1 h2
        exact hex rfl
      have hz3 : 3 ^ k * v ≠ 3 := three_pow_mul_ne_three hk hv.2.1 hex
      rcases hz8 with h7 | h3
      · have hlag : reassignLag (k + 1, v) = 0 := by
          simp [reassignLag, hex, h7, hk0]
        have hQ := merge_seven k v h7
        have hh : ∀ n, hitTime (k + 1, v) n ↔ hitTime (k, v) n := by
          intro n
          cases n with
          | zero => rw [hit_zero, hit_zero]; simp only [hne, hp]
          | succ n => rw [hit_succ hne, hit_succ hp, hQ]
        rw [hred, hlag]
        constructor
        · intro h
          exact ⟨n, (hh n).mp h, by simp⟩
        · rintro ⟨m, hm, h⟩
          have : m = n := by simpa using h.symm
          subst this
          exact (hh m).mpr hm
      · have hlag : reassignLag (k + 1, v) = -1 := by
          simp [reassignLag, hex, hk0]
          omega
        have hQ := merge_three k v h3
        have hQp : burstSucc (k, v) ≠ (1, 1) := by
          obtain ⟨K, hK⟩ : ∃ K, 3 ^ k * v = 8 * K + 3 := ⟨3 ^ k * v / 8, by omega⟩
          have h0 : 3 ^ k * v - 1 = 2 ^ 1 * (4 * K + 1) := by omega
          intro h
          simp only [burstSucc] at h
          rw [h0, oddPart_two_pow_mul ⟨2 * K, by ring⟩] at h
          have := burstAddr_eq_origin ⟨2 * K, by ring⟩ h
          omega
        have hh : ∀ n, hitTime (k + 1, v) n ↔ hitTime (k, v) (n + 1) := by
          intro n
          cases n with
          | zero =>
            rw [hit_zero, hit_succ hp, hit_zero]
            simp only [hne, hQp]
          | succ n =>
            rw [hit_succ hne, hit_succ hp, hit_succ hQp, hQ]
        rw [hred, hlag]
        constructor
        · intro h
          exact ⟨n + 1, (hh n).mp h, by push_cast; ring⟩
        · rintro ⟨m, hm, h⟩
          have : m = n + 1 := by omega
          subst this
          exact (hh n).mpr hm

theorem lag_cases {y : ℕ × ℕ} (hE : y ∈ coreE) :
    0 ≤ reassignLag y ∨ (reassignLag y = -1 ∧ reassign y ≠ (1, 1)) := by
  obtain ⟨hv, hne, hcase⟩ := mem_coreE.mp hE
  obtain ⟨j, v⟩ := y
  simp only at hv hne hcase
  by_cases hj : j = 1
  · left
    subst hj
    simp [reassignLag]
  · by_cases hex : (j, v) = (2, 1)
    · left
      simp [reassignLag, hex]
    · by_cases h7 : 3 ^ (j - 1) * v % 8 = 7
      · left
        simp [reassignLag, hj, hex, h7]
      · right
        refine ⟨by simp [reassignLag, hj, hex, h7], ?_⟩
        intro h
        apply hex
        simp only [reassign, hj, ite_false, Prod.mk.injEq] at h
        have h1 := hv.1
        exact Prod.ext (by simp only; omega) (by simp only; omega)

theorem chain_rel {y : ℕ × ℕ} (hy : Val y) :
    (∀ m : ℕ, hitTime (endPt y) m → 0 ≤ chainSum y + m) ∧
      ∀ n : ℕ, hitTime y n ↔ ∃ m : ℕ, hitTime (endPt y) m ∧ (n : ℤ) = chainSum y + m := by
  refine chain_induction (fun y =>
    (∀ m : ℕ, hitTime (endPt y) m → 0 ≤ chainSum y + m) ∧
      ∀ n : ℕ, hitTime y n ↔ ∃ m : ℕ, hitTime (endPt y) m ∧ (n : ℤ) = chainSum y + m) ?_ ?_ y hy
  · intro y hy hE
    rw [endPt_of_not hE, chainSum_of_not hE]
    refine ⟨fun m _ => by simp, fun n => ?_⟩
    constructor
    · intro h
      exact ⟨n, h, by simp⟩
    · rintro ⟨m, hm, h⟩
      have : m = n := by simpa using h.symm
      subst this
      exact hm
  · intro y hy hE ih
    obtain ⟨ih1, ih2⟩ := ih
    rw [endPt_of_mem hy hE, chainSum_of_mem hy hE]
    have hnn : ∀ m : ℕ, hitTime (endPt (reassign y)) m → 0 ≤ reassignLag y + (chainSum (reassign y) + m) := by
      intro m hm
      have h0 := ih1 m hm
      have hh := (ih2 (chainSum (reassign y) + m).toNat).mpr ⟨m, hm, by omega⟩
      rcases lag_cases hE with h | ⟨h, hne⟩
      · omega
      · have : (chainSum (reassign y) + m).toNat ≠ 0 := by
          intro h0'
          exact hne (hit_zero.mp (h0' ▸ hh))
        omega
    refine ⟨fun m hm => by have := hnn m hm; omega, fun n => ?_⟩
    rw [step_rel hE n]
    constructor
    · rintro ⟨m1, hm1, h1⟩
      obtain ⟨m, hm, h2⟩ := (ih2 m1).mp hm1
      exact ⟨m, hm, by omega⟩
    · rintro ⟨m, hm, h⟩
      have h0 := ih1 m hm
      exact ⟨(chainSum (reassign y) + m).toNat,
        (ih2 _).mpr ⟨m, hm, by omega⟩, by omega⟩

/-! ## The time identity -/

theorem time_identity {x : ℕ × ℕ} (hx : x ∈ coreD) :
    (∀ n, hitTime x n → ∃ m, hitTime (rstar x) m ∧ (n : ℤ) = delta x + m) ∧
      ∀ m, hitTime (rstar x) m → ∃ n, hitTime x n ∧ (n : ℤ) = delta x + m := by
  obtain ⟨hv, h2, -⟩ := mem_coreD.mp hx
  have hne : x ≠ (1, 1) := fun h => by rw [h] at h2; simp at h2
  have hvQ := val_burstSucc hv
  obtain ⟨hc1, hc2⟩ := chain_rel hvQ
  refine ⟨fun n hn => ?_, fun m hm => ?_⟩
  · cases n with
    | zero => exact absurd (hit_zero.mp hn) hne
    | succ n =>
      rw [hit_succ hne] at hn
      obtain ⟨m, hm, h⟩ := (hc2 n).mp hn
      exact ⟨m, hm, by rw [delta_eq]; push_cast; omega⟩
  · have h0 := hc1 m hm
    have hh := (hc2 (chainSum (burstSucc x) + m).toNat).mpr ⟨m, hm, by omega⟩
    refine ⟨(chainSum (burstSucc x) + m).toNat + 1, (hit_succ hne).mpr hh, ?_⟩
    rw [delta_eq]
    push_cast
    omega

/-! ## Nonnegative time -/

/-- The residue condition `3^j v ≡ 3 mod 8`. -/
def Zp (w : ℕ × ℕ) : Prop :=
  3 ^ w.1 * w.2 % 8 = 3

theorem lag_A {y : ℕ × ℕ} (h : y.1 = 1) : reassignLag y = 1 ∧ reassign y = burstSucc y := by
  simp [reassignLag, reassign, h]

theorem lag_B {y : ℕ × ℕ} (hE : y ∈ coreE) (h : y.1 ≠ 1) :
    reassign y = (y.1 - 1, y.2) ∧
      ((reassignLag y = 1 ∧ y = (2, 1)) ∨
        (reassignLag y = 0 ∧ 3 ^ (y.1 - 1) * y.2 % 8 = 7) ∨
        (reassignLag y = -1 ∧ 3 ^ (y.1 - 1) * y.2 % 8 = 3 ∧ y ≠ (2, 1))) := by
  obtain ⟨hv, hne, hcase⟩ := mem_coreE.mp hE
  obtain ⟨j, v⟩ := y
  simp only at hv hne hcase h
  have hj2 : 2 ≤ j := by have := hv.1; omega
  obtain ⟨k, rfl⟩ : ∃ k, j = k + 1 := ⟨j - 1, by omega⟩
  have hz4 : 3 ^ k * v % 4 = 3 := by
    have e : 3 ^ (k + 1) * v = 3 * (3 ^ k * v) := by ring
    rcases hcase with h' | ⟨-, h'⟩
    · exact absurd h' h
    · omega
  have hk0 : k ≠ 0 := by omega
  refine ⟨by simp [reassign, hk0], ?_⟩
  by_cases hex : (k + 1, v) = (2, 1)
  · left
    exact ⟨by simp [reassignLag, hex], hex⟩
  · by_cases h7 : 3 ^ k * v % 8 = 7
    · right; left
      exact ⟨by simp [reassignLag, hex, h7, hk0], by simpa using h7⟩
    · right; right
      exact ⟨by simp [reassignLag, hex, h7, hk0], by simp only [Nat.add_sub_cancel]; omega, hex⟩

theorem reassign_B_not_B {y : ℕ × ℕ} (hE : y ∈ coreE) (h : y.1 ≠ 1) :
    ¬ (reassign y ∈ coreE ∧ (reassign y).1 ≠ 1) := by
  rintro ⟨hE', h'⟩
  obtain ⟨hv, hne, hcase⟩ := mem_coreE.mp hE
  obtain ⟨hv', hne', hcase'⟩ := mem_coreE.mp hE'
  obtain ⟨hred, -⟩ := lag_B hE h
  obtain ⟨j, v⟩ := y
  simp only at hv hne hcase h
  have hj2 : 2 ≤ j := by have := hv.1; omega
  obtain ⟨k, rfl⟩ : ∃ k, j = k + 1 := ⟨j - 1, by omega⟩
  rw [hred] at hcase' h'
  simp only [Nat.add_sub_cancel] at hcase' h'
  have e : 3 ^ (k + 1) * v = 3 * (3 ^ k * v) := by ring
  rcases hcase with h1 | ⟨-, h1⟩
  · exact h h1
  · rcases hcase' with h2 | ⟨-, h2⟩
    · exact h' h2
    · omega

theorem succ_of_Zp {w : ℕ × ℕ} (hw : w ∈ coreD) (hz : Zp w) :
    ∃ u : ℕ, 2 ≤ u ∧ Nat.Coprime u 6 ∧ burstSucc w = (1, u) := by
  obtain ⟨hv, h2, -⟩ := mem_coreD.mp hw
  obtain ⟨j, v⟩ := w
  simp only [Zp] at hz
  simp only at hv h2
  obtain ⟨K, hK⟩ : ∃ K, 3 ^ j * v = 8 * K + 3 := ⟨3 ^ j * v / 8, by omega⟩
  have h3 : 3 ∣ 3 ^ j * v := Dvd.dvd.mul_right (dvd_pow_self 3 (by omega)) v
  have h9 : 9 ≤ 3 ^ j * v := by
    have : 3 ^ 2 ≤ 3 ^ j := Nat.pow_le_pow_right (by norm_num) h2
    have := hv.2.1
    nlinarith
  have h0 : 3 ^ j * v - 1 = 2 ^ 1 * (4 * K + 1) := by omega
  have hcop : Nat.Coprime (2 * K + 1) 6 :=
    coprime_six_iff.mpr ⟨by omega, by omega⟩
  refine ⟨2 * K + 1, by omega, hcop, ?_⟩
  simp only [burstSucc]
  rw [h0, oddPart_two_pow_mul ⟨2 * K, by ring⟩, burstAddr_eq,
    show 4 * K + 1 + 1 = 2 ^ 1 * 3 ^ 0 * (2 * K + 1) by ring, addr_eq _ _ _ hcop]

theorem inv_chain {y : ℕ × ℕ} (hy : Val y) :
    ∀ c : ℤ, 0 ≤ c → (y ∈ coreE → y.1 ≠ 1 → 1 ≤ c) →
      (c = 0 → (y ∈ coreE ∧ y.1 = 1) ∨ (y ∈ coreD ∧ Zp y)) →
        0 ≤ c + chainSum y ∧ (c + chainSum y = 0 → endPt y ∈ coreD ∧ Zp (endPt y)) := by
  refine chain_induction (fun y => ∀ c : ℤ, 0 ≤ c → (y ∈ coreE → y.1 ≠ 1 → 1 ≤ c) →
      (c = 0 → (y ∈ coreE ∧ y.1 = 1) ∨ (y ∈ coreD ∧ Zp y)) →
        0 ≤ c + chainSum y ∧ (c + chainSum y = 0 → endPt y ∈ coreD ∧ Zp (endPt y))) ?_ ?_ y hy
  · intro y hy hE c hc0 hB hz
    rw [chainSum_of_not hE, endPt_of_not hE]
    refine ⟨by omega, fun h => ?_⟩
    rcases hz (by omega) with h' | h'
    · exact absurd h'.1 hE
    · exact h'
  · intro y hy hE ih c hc0 hB hz
    rw [chainSum_of_mem hy hE, endPt_of_mem hy hE]
    obtain ⟨hvM, -⟩ := mval hE
    by_cases hj : y.1 = 1
    · obtain ⟨hl, -⟩ := lag_A hj
      rw [hl]
      obtain ⟨h1, h2⟩ := ih (c + 1) (by omega) (fun _ _ => by omega) (fun h => by omega)
      exact ⟨by omega, fun h => h2 (by omega)⟩
    · have hc1 := hB hE hj
      obtain ⟨hred, hcases⟩ := lag_B hE hj
      have hnb := reassign_B_not_B hE hj
      rcases lag_cases hE with hl | ⟨hl, hne⟩
      · have hl' : reassignLag y = 1 ∨ reassignLag y = 0 := by
          rcases hcases with ⟨h, _⟩ | ⟨h, _⟩ | ⟨h, _⟩
          · exact Or.inl h
          · exact Or.inr h
          · omega
        obtain ⟨h1, h2⟩ := ih (c + reassignLag y) (by omega)
          (fun h h' => absurd ⟨h, h'⟩ hnb) (fun h => by omega)
        exact ⟨by omega, fun h => h2 (by omega)⟩
      · rcases hcases with ⟨h, _⟩ | ⟨h, _⟩ | ⟨h, h8, hex⟩
        · omega
        · omega
        · obtain ⟨h1, h2⟩ := ih (c + reassignLag y) (by omega)
            (fun h h' => absurd ⟨h, h'⟩ hnb) (fun hc => by
              obtain ⟨j, v⟩ := y
              simp only at hred h8 hj
              have hvv := (mem_coreE.mp hE).1
              have hj2 : 2 ≤ j := by have h1 : 1 ≤ j := hvv.1; omega
              rw [hred]
              by_cases hj1 : j - 1 = 1
              · left
                refine ⟨mem_coreE.mpr ⟨⟨by simp only; omega, hvv.2.1, hvv.2.2⟩, ?_, Or.inl hj1⟩, hj1⟩
                rw [hred] at hne
                exact hne
              · right
                refine ⟨mem_coreD.mpr ⟨⟨by simp only; omega, hvv.2.1, hvv.2.2⟩, by simp only; omega,
                  ?_⟩, ?_⟩
                · simp only
                  omega
                · simpa [Zp] using h8)
          exact ⟨by omega, fun h => h2 (by omega)⟩

theorem delta_bounds_aux {x : ℕ × ℕ} (hx : x ∈ coreD) :
    0 ≤ delta x ∧ (delta x = 0 → rstar x ∈ coreD ∧ Zp (rstar x)) := by
  obtain ⟨hv, -, -⟩ := mem_coreD.mp hx
  obtain ⟨h1, h2⟩ := inv_chain (val_burstSucc hv) 1 (by norm_num) (fun _ _ => le_rfl)
    (fun h => by omega)
  rw [delta_eq, rstar_eq]
  exact ⟨h1, h2⟩

theorem delta_ge_one {w : ℕ × ℕ} (hw : w ∈ coreD) (hz : Zp w) : 1 ≤ delta w := by
  obtain ⟨u, hu2, hu, hQ⟩ := succ_of_Zp hw hz
  have hvw := (mem_coreD.mp hw).1
  have hE : burstSucc w ∈ coreE := by
    rw [hQ]
    refine mem_coreE.mpr ⟨⟨le_rfl, by omega, hu⟩, ?_, Or.inl rfl⟩
    intro h
    simp only [Prod.mk.injEq] at h
    omega
  have hvQ := val_burstSucc hvw
  obtain ⟨hl, hr⟩ := lag_A (y := burstSucc w) (by rw [hQ])
  obtain ⟨h1, -⟩ := inv_chain (val_burstSucc hvQ) 1 (by norm_num) (fun _ _ => le_rfl)
    (fun h => by omega)
  rw [delta_eq, chainSum_of_mem hvQ hE, hl, hr]
  omega

/-! ## The parts of the statement -/

theorem rstar_mem_holds : rstar_mem := by
  intro x hx
  exact endPt_mem (val_burstSucc (mem_coreD.mp hx).1)

theorem deltaBounds_holds : deltaBounds := by
  intro x hx
  obtain ⟨h1, h2⟩ := delta_bounds_aux hx
  refine ⟨h1, fun h => ?_⟩
  obtain ⟨h3, h4⟩ := h2 h
  exact ⟨h3, delta_ge_one h3 h4⟩

theorem rstar_origin : rstar (1, 1) = (1, 1) := by
  rw [rstar_eq, burstSucc_origin]
  apply endPt_of_not
  intro h
  exact (mem_coreE.mp h).2.1 rfl

theorem exists_hit {x : ℕ × ℕ} (h : ∃ n, burstSucc^[n] x = (1, 1)) : ∃ n, hitTime x n :=
  ⟨Nat.find h, Nat.find_spec h, fun _ hm => Nat.find_min h hm⟩

theorem rstar_term_imp : ∀ (k : ℕ) (x : ℕ × ℕ), (x ∈ coreD ∨ x = (1, 1)) →
    rstar^[k] x = (1, 1) → ∃ n, hitTime x n := by
  intro k
  induction k with
  | zero =>
    intro x _ h
    simp only [Function.iterate_zero, id] at h
    subst h
    exact ⟨0, hit_origin.mpr rfl⟩
  | succ k ih =>
    intro x hx h
    rw [Function.iterate_succ_apply] at h
    rcases hx with hx | hx
    · obtain ⟨m, hm⟩ := ih (rstar x) (rstar_mem_holds x hx) h
      obtain ⟨n, hn, -⟩ := (time_identity hx).2 m hm
      exact ⟨n, hn⟩
    · subst hx
      exact ⟨0, hit_origin.mpr rfl⟩

theorem hit_imp_rstar_term : ∀ (n : ℕ) (x : ℕ × ℕ), (x ∈ coreD ∨ x = (1, 1)) →
    hitTime x n → ∃ k : ℕ, rstar^[k] x = (1, 1) := by
  intro n
  induction n using Nat.strong_induction_on with
  | _ n ih =>
    intro x hx hn
    rcases hx with hx | hx
    · obtain ⟨m, hm, hnm⟩ := (time_identity hx).1 n hn
      obtain ⟨h0, hz⟩ := deltaBounds_holds x hx
      rcases rstar_mem_holds x hx with hw | hw
      · by_cases hd : delta x = 0
        · obtain ⟨hw', hd'⟩ := hz hd
          obtain ⟨m', hm', hmm'⟩ := (time_identity hw').1 m hm
          have hlt : m' < n := by omega
          obtain ⟨k, hk⟩ := ih m' hlt (rstar (rstar x))
            (rstar_mem_holds _ hw') hm'
          exact ⟨k + 2, by rw [Function.iterate_succ_apply, Function.iterate_succ_apply]; exact hk⟩
        · have hlt : m < n := by omega
          obtain ⟨k, hk⟩ := ih m hlt (rstar x) (Or.inl hw) hm
          exact ⟨k + 1, by rw [Function.iterate_succ_apply]; exact hk⟩
      · refine ⟨1, ?_⟩
        simpa using hw
    · subst hx
      exact ⟨0, rfl⟩

theorem termination_holds : termination := by
  intro x hx
  constructor
  · rintro ⟨k, hk⟩
    obtain ⟨n, hn⟩ := rstar_term_imp k x (Or.inl hx) hk
    exact ⟨n, hn.1⟩
  · intro h
    obtain ⟨n, hn⟩ := exists_hit h
    exact hit_imp_rstar_term n x (Or.inl hx) hn

theorem timeIdentity_holds : timeIdentity := fun _ hx => time_identity hx

/-! ## The unique incoming core state -/

theorem pred_fwd {h u : ℕ} {x : ℕ × ℕ} (hx : x ∈ coreD) (hQ : burstSucc x = (h, u))
    {N : ℕ} (hN : N = 2 ^ (h + 1) * u - 1) :
    N = 3 ^ x.1 * x.2 := by
  obtain ⟨j, v⟩ := x
  obtain ⟨hvv, hj2, hz4⟩ := mem_coreD.mp hx
  simp only at hvv hj2 hz4 ⊢
  obtain ⟨K, hK⟩ : ∃ K, 3 ^ j * v = 4 * K + 3 := ⟨3 ^ j * v / 4, by omega⟩
  have h0 : 3 ^ j * v - 1 = 2 ^ 1 * (2 * K + 1) := by omega
  simp only [burstSucc] at hQ
  rw [h0, oddPart_two_pow_mul ⟨K, by ring⟩, burstAddr_eq] at hQ
  obtain ⟨a, b, q, hq, hd⟩ := exists_decomp (show 2 * K + 1 + 1 ≠ 0 by omega)
  rw [hd, addr_eq _ _ _ hq] at hQ
  simp only [Prod.mk.injEq] at hQ
  obtain ⟨hab, hqu⟩ := hQ
  have hqodd : Odd q := Nat.odd_iff.mpr (coprime_six_mod hq).1
  have ha : 1 ≤ a := by
    by_contra ha0
    have ha0' : a = 0 := by omega
    subst ha0'
    have : Odd (2 * K + 1 + 1) := by
      rw [hd]
      simpa using Odd.mul (Odd.pow (by decide : Odd 3)) hqodd
    obtain ⟨t, ht⟩ := this
    omega
  have hb : b = 0 := by
    by_contra hb
    have h3b : 3 ∣ 3 ^ b := dvd_pow_self 3 hb
    have h3z : 3 ∣ 3 ^ j * v := Dvd.dvd.mul_right (dvd_pow_self 3 (by omega)) v
    have h3d : 3 ∣ 2 * K + 1 + 1 := by
      rw [hd]
      exact Dvd.dvd.mul_right (Dvd.dvd.mul_left h3b _) q
    omega
  subst hb
  have hd2 : 2 * K + 1 + 1 = 2 ^ a * q := by simpa using hd
  have e : 2 ^ (h + 1) * u = 2 * (2 ^ h * u) := by ring
  have hah : a = h := by omega
  subst hah hqu
  omega

theorem pred_fwd' {h u : ℕ} {x : ℕ × ℕ} (hx : x ∈ coreD) (hQ : burstSucc x = (h, u))
    {N : ℕ} (hN : N = 2 ^ (h + 1) * u - 1) :
    2 ≤ padicValNat 3 N ∧ x = (padicValNat 3 N, N / 3 ^ padicValNat 3 N) := by
  have hNx := pred_fwd hx hQ hN
  obtain ⟨hvv, hj2, -⟩ := mem_coreD.mp hx
  obtain ⟨j, v⟩ := x
  simp only at hvv hj2 hNx
  have hv3 : padicValNat 3 N = j := by
    rw [hNx]
    simpa using padicValNat_three_decomp 0 j v hvv.2.2
  rw [hv3, hNx]
  refine ⟨hj2, ?_⟩
  rw [Nat.mul_div_cancel_left _ (by positivity)]

theorem pred_bwd {h u : ℕ} (hh : 1 ≤ h) (hu : 1 ≤ u) (hcu : Nat.Coprime u 6) {N : ℕ}
    (hN : N = 2 ^ (h + 1) * u - 1) (hj : 2 ≤ padicValNat 3 N) :
    (padicValNat 3 N, N / 3 ^ padicValNat 3 N) ∈ coreD ∧
      burstSucc (padicValNat 3 N, N / 3 ^ padicValNat 3 N) = (h, u) := by
  obtain ⟨h', rfl⟩ : ∃ h', h = h' + 1 := ⟨h - 1, by omega⟩
  have hP : 1 ≤ 2 ^ h' * u := Nat.one_le_iff_ne_zero.mpr (by positivity)
  have e : 2 ^ (h' + 1 + 1) * u = 4 * (2 ^ h' * u) := by ring
  have hN4 : N + 1 = 4 * (2 ^ h' * u) := by omega
  have hNne : N ≠ 0 := by omega
  have hdecomp : N = 3 ^ padicValNat 3 N * (N / 3 ^ padicValNat 3 N) :=
    (Nat.mul_div_cancel' pow_padicValNat_dvd).symm
  have hNne' := hNne
  obtain ⟨j, hjdef⟩ : ∃ j, j = padicValNat 3 N := ⟨_, rfl⟩
  rw [← hjdef] at hdecomp hj ⊢
  obtain ⟨v, hvdef⟩ : ∃ v, v = N / 3 ^ j := ⟨_, rfl⟩
  rw [← hvdef] at hdecomp ⊢
  have hNodd : Odd N := Nat.odd_iff.mpr (by omega)
  have hvodd : Odd v := by
    rw [hdecomp] at hNodd
    exact (Nat.odd_mul.mp hNodd).2
  have hv3 : ¬ 3 ∣ v := by
    intro h3
    apply pow_succ_padicValNat_not_dvd (p := 3) hNne
    rw [← hjdef, pow_succ]
    obtain ⟨t, ht⟩ := h3
    refine ⟨t, ?_⟩
    rw [hdecomp, ht]
    ring
  have hv0 : 1 ≤ v := by
    rcases Nat.eq_zero_or_pos v with h0 | h0
    · rw [h0] at hdecomp
      omega
    · exact h0
  have hcop : Nat.Coprime v 6 := coprime_six_iff.mpr ⟨by
    intro h2
    obtain ⟨t, ht⟩ := hvodd
    obtain ⟨s, hs⟩ := h2
    omega, hv3⟩
  have hdN : 3 ^ j * v = N := hdecomp.symm
  have hmod : 3 ^ j * v % 4 = 3 := by omega
  refine ⟨mem_coreD.mpr ⟨⟨by omega, hv0, hcop⟩, hj, hmod⟩, ?_⟩
  have h0 : 3 ^ j * v - 1 = 2 ^ 1 * (2 * (2 ^ h' * u) - 1) := by omega
  simp only [burstSucc]
  rw [h0, oddPart_two_pow_mul ⟨2 ^ h' * u - 1, by omega⟩, burstAddr_eq,
    show 2 * (2 ^ h' * u) - 1 + 1 = 2 ^ (h' + 1) * 3 ^ 0 * u by
      rw [Nat.sub_add_cancel (by omega)]; ring,
    addr_eq _ _ _ hcu]

theorem predecessor_holds : predecessor := by
  have key : ∀ h u : ℕ, ∀ x ∈ coreD, burstSucc x = (h, u) →
      x = (padicValNat 3 (2 ^ (h + 1) * u - 1),
        (2 ^ (h + 1) * u - 1) / 3 ^ padicValNat 3 (2 ^ (h + 1) * u - 1)) :=
    fun h u x hx hQ => (pred_fwd' hx hQ rfl).2
  refine ⟨fun x hx y hy hxy => ?_, fun h u hh hu hcu => ⟨fun x hx hQ => pred_fwd' hx hQ rfl,
    fun hj => pred_bwd hh hu hcu rfl hj⟩⟩
  have := key (burstSucc x).1 (burstSucc x).2 x hx rfl
  rw [this, ← key (burstSucc x).1 (burstSucc x).2 y hy (by rw [← hxy])]

/-! ## The sparse spike -/

theorem three_pow_mod_128 {r : ℕ} (hr : r % 32 = 5) : 3 ^ r % 128 = 115 := by
  obtain ⟨k, hk⟩ : ∃ k, r = 32 * k + 5 := ⟨r / 32, by omega⟩
  rw [hk, pow_add, pow_mul, Nat.mul_mod, Nat.pow_mod]
  norm_num

theorem sparseSpike_holds : sparseSpike := by
  intro r hr5 hr
  have ha := three_pow_mod_128 hr
  have h3 : 3 ∣ 3 ^ r := dvd_pow_self 3 (by omega)
  obtain ⟨B, hB⟩ : ∃ B, 3 ^ r = 128 * B + 115 := ⟨3 ^ r / 128, by omega⟩
  have hB3 : B % 3 = 1 := by omega
  have e1 : 3 ^ (r + 1) = 3 * 3 ^ r := by ring
  -- the first step
  have hc1 : Nat.Coprime (32 * B + 29) 6 := coprime_six_iff.mpr ⟨by omega, by omega⟩
  have hQ : burstSucc (r, 1) = (1, 32 * B + 29) := by
    simp only [burstSucc]
    have h0 : 3 ^ r * 1 - 1 = 2 ^ 1 * (64 * B + 57) := by omega
    rw [h0, oddPart_two_pow_mul ⟨32 * B + 28, by ring⟩, burstAddr_eq,
      show 64 * B + 57 + 1 = 2 ^ 1 * 3 ^ 0 * (32 * B + 29) by ring, addr_eq _ _ _ hc1]
  have hc2 : Nat.Coprime (12 * B + 11) 6 := coprime_six_iff.mpr ⟨by omega, by omega⟩
  have hQ2 : burstSucc (1, 32 * B + 29) = (2, 12 * B + 11) := by
    simp only [burstSucc]
    have h0 : 3 ^ 1 * (32 * B + 29) - 1 = 2 ^ 1 * (48 * B + 43) := by omega
    rw [h0, oddPart_two_pow_mul ⟨24 * B + 21, by ring⟩, burstAddr_eq,
      show 48 * B + 43 + 1 = 2 ^ 2 * 3 ^ 0 * (12 * B + 11) by ring, addr_eq _ _ _ hc2]
  have hE1 : ((1 : ℕ), 32 * B + 29) ∈ coreE :=
    mem_coreE.mpr ⟨⟨le_rfl, by omega, hc1⟩, fun h => by simp at h, Or.inl rfl⟩
  have hD2 : ((2 : ℕ), 12 * B + 11) ∈ coreD :=
    mem_coreD.mpr ⟨⟨by norm_num, by omega, hc2⟩, le_rfl,
      by show 3 ^ 2 * (12 * B + 11) % 4 = 3; omega⟩
  have hnE2 : ((2 : ℕ), 12 * B + 11) ∉ coreE := by
    intro h
    obtain ⟨-, -, h1 | ⟨-, h1⟩⟩ := mem_coreE.mp h
    · simp at h1
    · have h1' : 3 ^ 2 * (12 * B + 11) % 4 = 1 := h1
      omega
  have hval1 : Val (1, 32 * B + 29) := ⟨le_rfl, by omega, hc1⟩
  have hred : reassign (1, 32 * B + 29) = (2, 12 * B + 11) := by
    rw [(lag_A (y := (1, 32 * B + 29)) rfl).2, hQ2]
  have hend : endPt (1, 32 * B + 29) = (2, 12 * B + 11) := by
    rw [endPt_of_mem hval1 hE1, hred, endPt_of_not hnE2]
  have hsum : chainSum (1, 32 * B + 29) = 1 := by
    rw [chainSum_of_mem hval1 hE1, hred, chainSum_of_not hnE2,
      (lag_A (y := (1, 32 * B + 29)) rfl).1]
    simp
  refine ⟨?_, ?_⟩
  · rw [rstar_eq, hQ, hend]
    refine Prod.ext rfl ?_
    simp only
    omega
  · rw [delta_eq, hQ, hsum]
    norm_num

/-! ## No bounded envelope -/

theorem spike_B {r : ℕ} (hr : r % 32 = 5) :
    ∃ B : ℕ, 3 ^ r = 128 * B + 115 ∧ B % 3 = 1 ∧ (3 ^ (r + 1) + 7) / 32 = 12 * B + 11 := by
  have ha := three_pow_mod_128 hr
  have h3 : 3 ∣ 3 ^ r := dvd_pow_self 3 (by omega)
  obtain ⟨B, hB⟩ : ∃ B, 3 ^ r = 128 * B + 115 := ⟨3 ^ r / 128, by omega⟩
  have e1 : 3 ^ (r + 1) = 3 * 3 ^ r := by ring
  exact ⟨B, hB, by omega, by omega⟩

theorem noBoundedEnvelope_holds : noBoundedEnvelope := by
  rintro ⟨C, hC⟩
  obtain ⟨n, hn⟩ := pow_unbounded_of_one_lt (256 * C) (by norm_num : (1 : ℝ) < 9 / 2)
  obtain ⟨r, hr⟩ : ∃ r, r = 32 * n + 5 := ⟨_, rfl⟩
  have hr5 : 5 ≤ r := by omega
  have hr32 : r % 32 = 5 := by omega
  obtain ⟨B, hB, hB3, hu⟩ := spike_B hr32
  obtain ⟨hR, -⟩ := sparseSpike_holds r hr5 hr32
  rw [hu] at hR
  have hc2 : Nat.Coprime (12 * B + 11) 6 := coprime_six_iff.mpr ⟨by omega, by omega⟩
  let x0 : State := ⟨(r, 1), ⟨by omega, le_rfl, Nat.coprime_one_left 6, fun h => by
    simp only [Prod.mk.injEq] at h
    omega⟩⟩
  let y : State := ⟨(2, 12 * B + 11), ⟨by norm_num, by omega, hc2, fun h => by
    simp only [Prod.mk.injEq] at h
    omega⟩⟩
  have hx0 : x0 ∈ setD := ⟨by show 2 ≤ r; omega, by show 3 ^ r * 1 % 4 = 3; omega⟩
  have hy : y ∈ setD :=
    ⟨le_rfl, by show 3 ^ 2 * (12 * B + 11) % 4 = 3; omega⟩
  have hs : Summable (fun x : State =>
      if rstar x.1 = y.1 then setD.indicator source x else 0) :=
    summable_ite (source_summable.indicator _) _
  have hpush : source x0 ≤ rstarPush (setD.indicator source) y := by
    have hterm : source x0 = (fun x : State =>
        if rstar x.1 = y.1 then setD.indicator source x else 0) x0 := by
      have hR' : rstar x0.1 = y.1 := hR
      simp [Set.indicator_of_mem hx0, hR']
    rw [hterm]
    refine hs.le_tsum x0 (fun j _ => ?_)
    split_ifs
    · exact Set.indicator_nonneg (fun a _ => source_nonneg a) j
    · exact le_rfl
  have h := hpush.trans (hC y)
  rw [Set.indicator_of_mem hy] at h
  have hsx : source x0 = 1 / (2 ^ r * 1 ^ 2) := by simp [source, x0]
  have hsy : source y = 1 / (2 ^ 2 * ((12 * B + 11 : ℕ) : ℝ) ^ 2) := by simp [source, y]
  rw [hsx, hsy] at h
  set U : ℝ := ((12 * B + 11 : ℕ) : ℝ) with hU
  have hU32 : (32 : ℝ) * U = 3 ^ (r + 1) + 7 := by
    have : 32 * (12 * B + 11) = 3 ^ (r + 1) + 7 := by
      have e1 : 3 ^ (r + 1) = 3 * 3 ^ r := by ring
      omega
    rw [hU]
    exact_mod_cast this
  have hUpos : 0 < U := by rw [hU]; positivity
  have h2r : (0 : ℝ) < 2 ^ r := by positivity
  have h4U : (0 : ℝ) < 4 * U ^ 2 := by positivity
  have key : 4 * U ^ 2 ≤ C * 2 ^ r := by
    rw [one_pow, mul_one, show (2 : ℝ) ^ 2 * U ^ 2 = 4 * U ^ 2 by norm_num] at h
    have h1 : ((2 : ℝ) ^ r)⁻¹ * (2 ^ r * (4 * U ^ 2)) = 4 * U ^ 2 := by field_simp
    have h2 : C * (1 / (4 * U ^ 2)) * (2 ^ r * (4 * U ^ 2)) = C * 2 ^ r := by field_simp
    calc 4 * U ^ 2 = ((2 : ℝ) ^ r)⁻¹ * (2 ^ r * (4 * U ^ 2)) := h1.symm
      _ ≤ C * (1 / (4 * U ^ 2)) * (2 ^ r * (4 * U ^ 2)) := by
        rw [← one_div] at *
        exact mul_le_mul_of_nonneg_right h (by positivity)
      _ = C * 2 ^ r := h2
  have h3sq : ((3 : ℝ) ^ (r + 1)) ^ 2 = 9 * 9 ^ r := by
    have h9r : (9 : ℝ) ^ r = (3 ^ r) ^ 2 := by rw [sq, ← mul_pow]; norm_num
    rw [h9r]
    ring
  have hge : (3 : ℝ) ^ (r + 1) ≤ 32 * U := by rw [hU32]; linarith
  have hsq : ((3 : ℝ) ^ (r + 1)) ^ 2 ≤ (32 * U) ^ 2 :=
    pow_le_pow_left₀ (by positivity) hge 2
  have h9 : (9 / 2 : ℝ) ^ r * 2 ^ r ≤ 256 * C * 2 ^ r := by
    have : ((9 / 2 : ℝ) ^ r) * 2 ^ r = 9 ^ r := by rw [← mul_pow]; norm_num
    rw [this]
    have h9r : (0 : ℝ) ≤ 9 ^ r := by positivity
    nlinarith
  have h10 : (9 / 2 : ℝ) ^ r ≤ 256 * C := le_of_mul_le_mul_right h9 h2r
  have h11 : (9 / 2 : ℝ) ^ n ≤ (9 / 2) ^ r :=
    pow_le_pow_right₀ (by norm_num) (by omega)
  linarith

/-- The full claim: the chain stops, the clock bounds, the time identity
and termination equivalence, the unique incoming core state, the sparse
spike and the unbounded envelope. -/
theorem claim : statement :=
  ⟨rstar_mem_holds, deltaBounds_holds, termination_holds, timeIdentity_holds,
    predecessor_holds, sparseSpike_holds, noBoundedEnvelope_holds⟩

end Collatz.L5151
