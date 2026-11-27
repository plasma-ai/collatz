/-
Collatz/G2Divergence/L330_EntryCrossingRunLedger/Proof.lean -- proof of claim L330.

Wiki claim: wiki/theory/g2_divergence/div/L330_entry_crossing_run_ledger (see
Statement.lean for the statement transcription; the card's _proof.md page
carries the prose proof this module renders).

Proof route:

* The odd points of a positive orbit: `synSeq` agrees with L325's `oddPointNat`
  (`synSeq_eq_oddPointNat`); a block index is `Nat.log 2`
  (`mem_block_iff_log`).
* (a) every odd point lies in exactly one run (`exists_entry`, `entry_unique`),
  so the run mass is the sum of `2^{-j}` over odd points (`runMass_eq`, a fibre
  sum over runs); the bracket is termwise (`inv_two_pow_le`, `half_lt`) and the
  equivalence with the floor follows from it (`summable_iff_oddRecipSum`,
  `runMassIdentity_holds`).
* (b) a `v >= 2` step from below `2^j` stays below it (`syracuse_lt_of_vexp`);
  the exact bracketing of an entry from below (`up_entry_nat`, `upEntry_real`);
  the supply cap by injecting entries into the odd, non-multiple-of-3 residues
  of the bottom band (`not_three_dvd_succ`, `card_six_le`, `upEntries_card`).
* (c) finitely many odd points lie below a threshold, so a divergent orbit is
  eventually above it (`eventually_ge`); the telescoping count of upward and
  downward crossings and of excursion starts (`tele`, `starts_sum`,
  `crossing_part`); never-skip ascents (`never_skip`, `upCross_runEntry`);
  a single odd step can drop through arbitrarily many blocks (`descent_skip`).
* (d) the congruence `2^v x_1 == 1 (mod 3)` read in `ZMod 3` (`landing_zmod`,
  `landing_neg`, `landing_even`, `landing_odd`); multiples of 3 only at index 0
  (`three_dvd_zero`).
* (e) L329's hover count cap (`hover_count`, `wordCount_Lstar_lt`) times the
  dwell cap bounds each block's hover mass (`hoverMass_le`); the bound is a
  geometric series of ratio `2^{7/25 + beta - 1} < 1` (`hoverBound_eq`,
  `ratio_lt_one`, `hoverBound_summable`); blocks `B_0`, `B_1` carry no hover
  runs (`runsGE_lstar_empty`).
-/
import Collatz.G2Divergence.L330_EntryCrossingRunLedger.Statement
import Collatz.G2Divergence.L329_InblockDwellRigidity.Proof

namespace Collatz.L330

open Collatz.L329

/-! ## Section 1: odd points, blocks, and the identification with L325's odd points -/

theorem synSeq_zero {x₀ : ℕ} (hx : 0 < x₀) : synSeq x₀ 0 = oddPart x₀ := by
  unfold synSeq
  rw [oddTime_eq_tau hx]
  obtain ⟨m, hm, h⟩ := tau_zero_split hx
  have key := iter_two_pow_mul (tau x₀ 0) m (tau x₀ 0) le_rfl
  rw [← h] at key
  rw [key, Nat.sub_self, pow_zero, one_mul]
  have : oddPart x₀ = m := by
    conv_lhs => rw [h]
    exact oddPart_two_pow_mul hm
  exact this.symm

theorem synSeq_eq_oddPointNat {x₀ : ℕ} (hx : 0 < x₀) (k : ℕ) :
    synSeq x₀ k = oddPointNat x₀ k := by
  induction k with
  | zero => rw [synSeq_zero hx]; rfl
  | succ k ih =>
    rw [synSeq_succ hx, ih]
    unfold oddPointNat
    rw [Function.iterate_succ_apply']

theorem mem_block_iff_log {x j : ℕ} (hx : 0 < x) : x ∈ block j ↔ Nat.log 2 x = j := by
  rw [mem_block, Nat.log_eq_iff (Or.inr ⟨by norm_num, by omega⟩)]

theorem mem_block_log {x : ℕ} (hx : 0 < x) : x ∈ block (Nat.log 2 x) :=
  (mem_block_iff_log hx).2 rfl

/-! ## Section 2: part (a), the run-mass identity -/

/-- The block index of the `k`-th odd point. -/
noncomputable def J (x₀ k : ℕ) : ℕ := Nat.log 2 (synSeq x₀ k)

/-- The run containing `k`, started at `a`. -/
def F (x₀ a : ℕ) : Set ℕ :=
  {k | a ≤ k ∧ ∀ i : ℕ, a ≤ i → i ≤ k → J x₀ i = J x₀ a}

theorem isRunEntry_log_iff {x₀ : ℕ} (hx : 0 < x₀) (a : ℕ) :
    IsRunEntry x₀ (Nat.log 2 (synSeq x₀ a)) a ↔ (0 < a → J x₀ (a - 1) ≠ J x₀ a) := by
  unfold IsRunEntry
  rw [and_iff_right (mem_block_log (synSeq_pos hx a))]
  refine forall_congr' fun _ => ?_
  rw [mem_block_iff_log (synSeq_pos hx _)]
  rfl

theorem exists_entry {x₀ : ℕ} (hx : 0 < x₀) (k : ℕ) :
    ∃ a, IsRunEntry x₀ (Nat.log 2 (synSeq x₀ a)) a ∧ k ∈ F x₀ a := by
  induction k with
  | zero =>
    refine ⟨0, (isRunEntry_log_iff hx 0).2 (by omega), le_rfl, ?_⟩
    intro i h0 h1
    obtain rfl : i = 0 := by omega
    rfl
  | succ k ih =>
    by_cases hE : IsRunEntry x₀ (Nat.log 2 (synSeq x₀ (k + 1))) (k + 1)
    · refine ⟨k + 1, hE, le_rfl, ?_⟩
      intro i h0 h1
      obtain rfl : i = k + 1 := by omega
      rfl
    · obtain ⟨a, haE, hak, hF⟩ := ih
      have hJ : J x₀ k = J x₀ (k + 1) := by
        by_contra hne
        exact hE ((isRunEntry_log_iff hx _).2 (fun _ => by simpa using hne))
      refine ⟨a, haE, by omega, ?_⟩
      intro i h0 h1
      by_cases hik : i ≤ k
      · exact hF i h0 hik
      · obtain rfl : i = k + 1 := by omega
        rw [← hJ]
        exact hF k hak le_rfl

theorem entry_unique {x₀ : ℕ} (hx : 0 < x₀) {k a b : ℕ}
    (ha : IsRunEntry x₀ (Nat.log 2 (synSeq x₀ a)) a) (hka : k ∈ F x₀ a)
    (hb : IsRunEntry x₀ (Nat.log 2 (synSeq x₀ b)) b) (hkb : k ∈ F x₀ b) : a = b := by
  have key : ∀ {a b : ℕ}, a < b → IsRunEntry x₀ (Nat.log 2 (synSeq x₀ b)) b →
      k ∈ F x₀ a → k ∈ F x₀ b → False := by
    intro a b hab hb hka hkb
    have h1 := (isRunEntry_log_iff hx b).1 hb (by omega)
    have h2 := hka.2 b hab.le hkb.1
    have h3 := hka.2 (b - 1) (by omega) (by have := hkb.1; omega)
    exact h1 (h3.trans h2.symm)
  rcases lt_trichotomy a b with h | h | h
  · exact (key h hb hka hkb).elim
  · exact h
  · exact (key h ha hkb hka).elim

theorem runLen_eq {x₀ : ℕ} (hx : 0 < x₀) (a : ℕ) :
    runLen x₀ (Nat.log 2 (synSeq x₀ a)) a = (F x₀ a).encard := by
  unfold runLen F
  congr 1
  ext k
  refine and_congr_right fun _ => forall_congr' fun i => forall_congr' fun _ => forall_congr' fun _ => ?_
  rw [mem_block_iff_log (synSeq_pos hx i)]
  rfl

theorem runMass_eq {x₀ : ℕ} (hx : 0 < x₀) :
    runMass x₀ = ∑' k : ℕ, ((2 : ENNReal) ^ J x₀ k)⁻¹ := by
  set c : ℕ → ENNReal := fun k => ((2 : ENNReal) ^ J x₀ k)⁻¹ with hc
  have h1 : ∀ k : ℕ, c k = ∑' r : {a : ℕ // IsRunEntry x₀ (Nat.log 2 (synSeq x₀ a)) a},
      (F x₀ r.1).indicator c k := by
    intro k
    obtain ⟨a, haE, hka⟩ := exists_entry hx k
    rw [tsum_eq_single ⟨a, haE⟩]
    · simp [Set.indicator_of_mem hka]
    · intro r hr
      have : k ∉ F x₀ r.1 := fun hk => hr (Subtype.ext (entry_unique hx r.2 hk haE hka))
      simp [Set.indicator_of_notMem this]
  calc runMass x₀
      = ∑' r : {a : ℕ // IsRunEntry x₀ (Nat.log 2 (synSeq x₀ a)) a},
          ∑' k : ℕ, (F x₀ r.1).indicator c k := by
        unfold runMass
        refine tsum_congr fun r => ?_
        have hind : (F x₀ r.1).indicator c = (F x₀ r.1).indicator (fun _ => c r.1) := by
          ext k
          by_cases hk : k ∈ F x₀ r.1
          · rw [Set.indicator_of_mem hk, Set.indicator_of_mem hk]
            have := hk.2 k hk.1 le_rfl
            simp only [hc, J] at this ⊢
            rw [this]
          · rw [Set.indicator_of_notMem hk, Set.indicator_of_notMem hk]
        rw [hind, ← tsum_subtype, ENNReal.tsum_set_const, runLen_eq hx]
        simp only [hc, J]
    _ = ∑' k : ℕ, ∑' r : {a : ℕ // IsRunEntry x₀ (Nat.log 2 (synSeq x₀ a)) a},
          (F x₀ r.1).indicator c k := ENNReal.tsum_comm
    _ = ∑' k : ℕ, c k := tsum_congr fun k => (h1 k).symm

theorem inv_two_pow_le {x₀ : ℕ} (hx : 0 < x₀) (k : ℕ) :
    ((synSeq x₀ k : ℕ) : ENNReal)⁻¹ ≤ ((2 : ENNReal) ^ J x₀ k)⁻¹ := by
  apply ENNReal.inv_le_inv.2
  have := Nat.pow_log_le_self 2 (synSeq_pos hx k).ne'
  exact_mod_cast this

theorem half_lt {x₀ : ℕ} (_hx : 0 < x₀) (k : ℕ) :
    2⁻¹ * ((2 : ENNReal) ^ J x₀ k)⁻¹ < ((synSeq x₀ k : ℕ) : ENNReal)⁻¹ := by
  have h1 : (2 : ENNReal)⁻¹ * ((2 : ENNReal) ^ J x₀ k)⁻¹ = ((2 : ENNReal) ^ (J x₀ k + 1))⁻¹ := by
    rw [pow_succ', ENNReal.mul_inv (Or.inl (by simp)) (Or.inl (by simp))]
  rw [h1]
  apply ENNReal.inv_strictAnti
  exact_mod_cast Nat.lt_pow_succ_log_self (by norm_num) (synSeq x₀ k)

theorem summable_iff_oddRecipSum {x₀ : ℕ} (hx : 0 < x₀) :
    divcloseOddReciprocalSummable x₀ ↔ oddRecipSum x₀ ≠ ⊤ := by
  unfold divcloseOddReciprocalSummable oddRecipSum
  have hpos : ∀ k, (synSeq x₀ k : ℝ) ≠ 0 := fun k => by
    have := synSeq_pos hx k; positivity
  have h1 : ∀ k : ℕ, ((synSeq x₀ k : ℕ) : ENNReal)⁻¹ =
      (((synSeq x₀ k : NNReal)⁻¹ : NNReal) : ENNReal) := by
    intro k
    rw [ENNReal.coe_inv (by have := synSeq_pos hx k; positivity), ENNReal.coe_natCast]
  simp_rw [h1]
  rw [ENNReal.tsum_coe_ne_top_iff_summable, ← NNReal.summable_coe]
  refine summable_congr fun k => ?_
  rw [oddPointValue, ← synSeq_eq_oddPointNat hx]
  simp

theorem runMassIdentity_holds : runMassIdentity := by
  intro x₀ hx
  have hM := runMass_eq hx
  have hle : 2⁻¹ * runMass x₀ ≤ oddRecipSum x₀ := by
    rw [hM, ← ENNReal.tsum_mul_left]
    exact ENNReal.tsum_le_tsum fun k => (half_lt hx k).le
  have hge : oddRecipSum x₀ ≤ runMass x₀ := by
    rw [hM]
    exact ENNReal.tsum_le_tsum fun k => inv_two_pow_le hx k
  refine ⟨hle, hge, ?_, ?_⟩
  · intro hfin
    rw [hM] at hfin ⊢
    rw [← ENNReal.tsum_mul_left]
    refine ENNReal.tsum_lt_tsum (i := 0) ?_ (fun k => (half_lt hx k).le) (half_lt hx 0)
    rw [ENNReal.tsum_mul_left]
    exact ENNReal.mul_ne_top (by simp) hfin
  · rw [summable_iff_oddRecipSum hx]
    constructor
    · intro hS hT
      apply hS
      rw [hT] at hle
      simpa using hle
    · intro hT
      exact ne_top_of_le_ne_top hT hge

/-! ## Section 3: part (b), the up-entry lemma and the supply cap -/

theorem syracuse_lt_of_vexp {j x : ℕ} (hx : x < 2 ^ j) (hv : 2 ≤ vexp x) :
    syracuse x < 2 ^ j := by
  have hm := two_pow_vexp_mul_syracuse x
  have h4 : 4 ≤ 2 ^ vexp x :=
    calc 4 = 2 ^ 2 := by norm_num
      _ ≤ 2 ^ vexp x := Nat.pow_le_pow_right (by norm_num) hv
  have : 4 * syracuse x ≤ 2 ^ vexp x * syracuse x := Nat.mul_le_mul_right _ h4
  omega

theorem up_entry_nat {x₀ : ℕ} (hx : 0 < x₀) {j a : ℕ} (hr : IsRunEntry x₀ j (a + 1))
    (hlt : synSeq x₀ a < 2 ^ j) :
    vexp (synSeq x₀ a) = 1 ∧ 2 * 2 ^ j ≤ 3 * synSeq x₀ a + 1 ∧
      2 * synSeq x₀ (a + 1) = 3 * synSeq x₀ a + 1 ∧ 2 ^ j ≤ synSeq x₀ (a + 1) := by
  have hb := mem_block.mp hr.1
  have hv1 := vexp_pos (synSeq_odd hx a)
  have hv : vexp (synSeq x₀ a) = 1 := by
    by_contra hne
    have := syracuse_lt_of_vexp hlt (by omega)
    rw [← synSeq_succ hx] at this
    omega
  have hm := two_pow_mul_synSeq_succ hx a
  rw [hv] at hm
  refine ⟨hv, ?_, ?_, hb.1⟩ <;> omega

theorem upEntry_real {x₀ : ℕ} (hx : 0 < x₀) {j a : ℕ} (hr : IsRunEntry x₀ j (a + 1))
    (hlt : synSeq x₀ a < 2 ^ j) :
    vexp (synSeq x₀ a) = 1 ∧
      ((2 : ℝ) ^ (j + 1) - 1) / 3 ≤ (synSeq x₀ a : ℝ) ∧ (synSeq x₀ a : ℝ) < 2 ^ j ∧
      (2 : ℝ) ^ j ≤ (synSeq x₀ (a + 1) : ℝ) ∧
      (synSeq x₀ (a + 1) : ℝ) < (3 * 2 ^ j + 1) / 2 := by
  obtain ⟨hv, h1, h2, h3⟩ := up_entry_nat hx hr hlt
  have h1' : (2 : ℝ) * 2 ^ j ≤ 3 * (synSeq x₀ a : ℝ) + 1 := by exact_mod_cast h1
  have h2' : (2 : ℝ) * (synSeq x₀ (a + 1) : ℝ) = 3 * (synSeq x₀ a : ℝ) + 1 := by
    exact_mod_cast h2
  have h3' : (2 : ℝ) ^ j ≤ (synSeq x₀ (a + 1) : ℝ) := by exact_mod_cast h3
  have h4' : (synSeq x₀ a : ℝ) < 2 ^ j := by exact_mod_cast hlt
  refine ⟨hv, ?_, h4', h3', ?_⟩
  · rw [pow_succ]; linarith
  · linarith

theorem not_three_dvd_succ {x₀ : ℕ} (hx : 0 < x₀) (k : ℕ) : ¬ 3 ∣ synSeq x₀ (k + 1) := by
  intro hd
  have hm := two_pow_mul_synSeq_succ hx k
  obtain ⟨c, hc⟩ := Dvd.dvd.mul_left hd (2 ^ vexp (synSeq x₀ k))
  omega

theorem three_dvd_zero {x₀ : ℕ} (hx : 0 < x₀) {k : ℕ} (hd : 3 ∣ synSeq x₀ k) : k = 0 := by
  cases k with
  | zero => rfl
  | succ k => exact (not_three_dvd_succ hx k hd).elim

theorem card_six_le (lo hi : ℕ) :
    3 * {n : ℕ | lo ≤ n ∧ n ≤ hi ∧ (n % 6 = 1 ∨ n % 6 = 5)}.ncard ≤ (hi - lo) + 12 := by
  have hset : {n : ℕ | lo ≤ n ∧ n ≤ hi ∧ (n % 6 = 1 ∨ n % 6 = 5)} =
      ↑((Finset.Icc lo hi).filter fun n => n % 6 = 1 ∨ n % 6 = 5) := by
    ext n
    simp [and_assoc]
  rw [hset, Set.ncard_coe_finset]
  have hcard : ((Finset.Icc lo hi).filter fun n => n % 6 = 1 ∨ n % 6 = 5).card ≤
      (hi / 6 + 1 - lo / 6) * 2 := by
    have := Finset.card_le_card_of_injOn (s := (Finset.Icc lo hi).filter fun n => n % 6 = 1 ∨ n % 6 = 5)
      (t := Finset.Icc (lo / 6) (hi / 6) ×ˢ ({1, 5} : Finset ℕ)) (fun n => (n / 6, n % 6))
      (by
        intro n hn
        rw [Finset.mem_coe, Finset.mem_filter, Finset.mem_Icc] at hn
        dsimp only
        rw [Finset.mem_coe, Finset.mem_product, Finset.mem_Icc, Finset.mem_insert,
          Finset.mem_singleton]
        omega)
      (by
        intro n _ m _ h
        simp only [Prod.mk.injEq] at h
        omega)
    simpa [Finset.card_product, Nat.card_Icc] using this
  omega

theorem upEntries_card {x₀ : ℕ} (h : DistinctOrbit x₀) (j : ℕ) :
    (upEntries x₀ j).Finite ∧ ((upEntries x₀ j).ncard : ℝ) ≤ 2 ^ j / 2 / 3 + 4 := by
  have hx := h.1
  set S : Set ℕ := {n : ℕ | 2 ^ j ≤ n ∧ n ≤ 3 * 2 ^ j / 2 ∧ (n % 6 = 1 ∨ n % 6 = 5)} with hS
  have hSfin : S.Finite := by
    refine (Set.finite_Icc (2 ^ j) (3 * 2 ^ j / 2)).subset fun n hn => ⟨hn.1, hn.2.1⟩
  have hmaps : Set.MapsTo (fun a => synSeq x₀ (a + 1)) (upEntries x₀ j) S := by
    intro a ha
    obtain ⟨hv, h1, h2, h3⟩ := up_entry_nat hx ha.1 ha.2
    have hodd := synSeq_odd hx (a + 1)
    have h3d := not_three_dvd_succ hx a
    show 2 ^ j ≤ synSeq x₀ (a + 1) ∧ synSeq x₀ (a + 1) ≤ 3 * 2 ^ j / 2 ∧
      (synSeq x₀ (a + 1) % 6 = 1 ∨ synSeq x₀ (a + 1) % 6 = 5)
    have := ha.2
    refine ⟨h3, ?_, ?_⟩ <;> omega
  have hinj : Set.InjOn (fun a => synSeq x₀ (a + 1)) (upEntries x₀ j) := by
    intro a _ b _ hab
    have := synSeq_injective h hab
    omega
  have hfin : (upEntries x₀ j).Finite := Set.Finite.of_injOn hmaps hinj hSfin
  refine ⟨hfin, ?_⟩
  have hle := Set.ncard_le_ncard_of_injOn _ hmaps hinj hSfin
  have h6 := card_six_le (2 ^ j) (3 * 2 ^ j / 2)
  have hS' : S = {n : ℕ | 2 ^ j ≤ n ∧ n ≤ 3 * 2 ^ j / 2 ∧ (n % 6 = 1 ∨ n % 6 = 5)} := rfl
  rw [← hS'] at h6
  have hn : 6 * (upEntries x₀ j).ncard ≤ 2 ^ j + 24 := by omega
  have hn' : (6 : ℝ) * ((upEntries x₀ j).ncard : ℝ) ≤ 2 ^ j + 24 := by exact_mod_cast hn
  linarith

theorem upEntryLemma_holds : upEntryLemma := by
  refine ⟨fun j x _ hx hv => syracuse_lt_of_vexp hx hv, ?_, ?_⟩
  · intro x₀ hx j a hr hlt
    exact upEntry_real hx hr hlt
  · intro x₀ h j
    exact upEntries_card h j

/-! ## Section 4: part (c), the crossing calculus -/

theorem distinct_of_diverges {x₀ : ℕ} (hx : 0 < x₀) (hd : TOrbitDiverges x₀) :
    DistinctOrbit x₀ :=
  ⟨hx, orbit_injective_of_tendsto_atTop_plain collatzT x₀ hd⟩

theorem eventually_ge {x₀ : ℕ} (h : DistinctOrbit x₀) (N : ℕ) :
    ∃ K : ℕ, ∀ k : ℕ, K ≤ k → N ≤ synSeq x₀ k := by
  have hfin : {k : ℕ | synSeq x₀ k < N}.Finite :=
    (Set.finite_Iio N).preimage (synSeq_injective h).injOn
  obtain ⟨B, hB⟩ := hfin.bddAbove
  refine ⟨B + 1, fun k hk => ?_⟩
  by_contra hlt
  have := hB (show k ∈ {k : ℕ | synSeq x₀ k < N} from by simpa using hlt)
  omega

theorem tele (x₀ P : ℕ) : ∀ n : ℕ,
    (if synSeq x₀ n < P then 1 else 0) +
        ∑ k ∈ Finset.range n, (if synSeq x₀ k < P ∧ P ≤ synSeq x₀ (k + 1) then 1 else 0) =
      (if synSeq x₀ 0 < P then 1 else 0) +
        ∑ k ∈ Finset.range n, (if P ≤ synSeq x₀ k ∧ synSeq x₀ (k + 1) < P then 1 else 0) := by
  intro n
  induction n with
  | zero => simp
  | succ n ih =>
    rw [Finset.sum_range_succ, Finset.sum_range_succ]
    split_ifs at ih ⊢ <;> omega

theorem starts_sum (x₀ P : ℕ) : ∀ n : ℕ,
    ∑ k ∈ Finset.range (n + 1),
        (if synSeq x₀ k < P ∧ (0 < k → P ≤ synSeq x₀ (k - 1)) then 1 else 0) =
      (if synSeq x₀ 0 < P then 1 else 0) +
        ∑ k ∈ Finset.range n, (if P ≤ synSeq x₀ k ∧ synSeq x₀ (k + 1) < P then 1 else 0) := by
  intro n
  induction n with
  | zero =>
    rw [Finset.sum_range_zero, Finset.sum_range_one]
    simp
  | succ n ih =>
    rw [Finset.sum_range_succ, ih, Finset.sum_range_succ (n := n)]
    simp only [Nat.add_sub_cancel, Nat.succ_pos, forall_const]
    split_ifs <;> omega

theorem ncard_eq_sum_ite (p : ℕ → Prop) [DecidablePred p] (K : ℕ) (hK : ∀ k, p k → k < K) :
    {k : ℕ | p k}.Finite ∧ {k : ℕ | p k}.ncard = ∑ k ∈ Finset.range K, if p k then 1 else 0 := by
  have hset : {k : ℕ | p k} = ↑((Finset.range K).filter p) := by
    ext k
    simp only [Finset.coe_filter, Finset.mem_range]
    exact ⟨fun hk => ⟨hK k hk, hk⟩, fun hk => hk.2⟩
  rw [hset, Set.ncard_coe_finset, Finset.card_filter]
  exact ⟨Finset.finite_toSet _, rfl⟩

theorem upCross_runEntry {x₀ : ℕ} (hx : 0 < x₀) {j k : ℕ} (hk : k ∈ upCross x₀ j) :
    synSeq x₀ (k + 1) ∈ block j ∧ IsRunEntry x₀ j (k + 1) ∧ synSeq x₀ k < 2 ^ j := by
  obtain ⟨h1, h2⟩ := hk
  have hv1 := vexp_pos (synSeq_odd hx k)
  have hm := two_pow_mul_synSeq_succ hx k
  have hpow : 2 ≤ 2 ^ vexp (synSeq x₀ k) := by
    calc 2 = 2 ^ 1 := by norm_num
      _ ≤ _ := Nat.pow_le_pow_right (by norm_num) hv1
  have hle : 2 * synSeq x₀ (k + 1) ≤ 2 ^ vexp (synSeq x₀ k) * synSeq x₀ (k + 1) :=
    Nat.mul_le_mul_right _ hpow
  have hb : synSeq x₀ (k + 1) ∈ block j := by
    rw [mem_block, pow_succ]
    omega
  refine ⟨hb, ⟨hb, fun _ hmem => ?_⟩, h1⟩
  have := (mem_block.mp hmem).1
  simp only [Nat.add_sub_cancel] at this
  omega

theorem upEntries_eq_upCross {x₀ : ℕ} (hx : 0 < x₀) (j : ℕ) : upEntries x₀ j = upCross x₀ j := by
  ext a
  constructor
  · intro ha
    exact ⟨ha.2, (mem_block.mp ha.1.1).1⟩
  · intro ha
    exact ⟨(upCross_runEntry hx ha).2.1, ha.1⟩

theorem never_skip {x₀ : ℕ} (hx : 0 < x₀) {j k : ℕ} (hk : synSeq x₀ k < 2 ^ j) :
    (synSeq x₀ (k + 1) : ℝ) ≤ (3 * (synSeq x₀ k : ℝ) + 1) / 2 ∧
    (3 * (synSeq x₀ k : ℝ) + 1) / 2 < (3 * 2 ^ j + 1) / 2 ∧
    ((3 : ℝ) * 2 ^ j + 1) / 2 < 2 ^ (j + 1) := by
  have hv1 := vexp_pos (synSeq_odd hx k)
  have hm := two_pow_mul_synSeq_succ hx k
  have hpow : 2 ≤ 2 ^ vexp (synSeq x₀ k) := by
    calc 2 = 2 ^ 1 := by norm_num
      _ ≤ _ := Nat.pow_le_pow_right (by norm_num) hv1
  have hle : 2 * synSeq x₀ (k + 1) ≤ 3 * synSeq x₀ k + 1 := by
    have := Nat.mul_le_mul_right (synSeq x₀ (k + 1)) hpow
    omega
  have hpos := synSeq_pos hx k
  have hle' : (2 : ℝ) * (synSeq x₀ (k + 1) : ℝ) ≤ 3 * (synSeq x₀ k : ℝ) + 1 := by
    exact_mod_cast hle
  have hk' : (synSeq x₀ k : ℝ) < 2 ^ j := by exact_mod_cast hk
  have hP : (2 : ℝ) ≤ 2 ^ j := by
    have : 2 ≤ 2 ^ j := by omega
    exact_mod_cast this
  refine ⟨by linarith, by linarith, ?_⟩
  rw [pow_succ]
  linarith

theorem crossing_part {x₀ : ℕ} (hx : 0 < x₀) (hd : TOrbitDiverges x₀) (j : ℕ) :
    (upCross x₀ j).Finite ∧ (downCross x₀ j).Finite ∧
    (synSeq x₀ 0 < 2 ^ j → (upCross x₀ j).ncard = (downCross x₀ j).ncard + 1) ∧
    (2 ^ j ≤ synSeq x₀ 0 → (upCross x₀ j).ncard = (downCross x₀ j).ncard) ∧
    (∀ k : ℕ, synSeq x₀ k < 2 ^ j →
      (synSeq x₀ (k + 1) : ℝ) ≤ (3 * (synSeq x₀ k : ℝ) + 1) / 2 ∧
      (3 * (synSeq x₀ k : ℝ) + 1) / 2 < (3 * 2 ^ j + 1) / 2 ∧
      ((3 : ℝ) * 2 ^ j + 1) / 2 < 2 ^ (j + 1)) ∧
    (∀ k ∈ upCross x₀ j,
      synSeq x₀ (k + 1) ∈ block j ∧ IsRunEntry x₀ j (k + 1) ∧ synSeq x₀ k < 2 ^ j) ∧
    upEntries x₀ j = upCross x₀ j ∧
    (excursionStarts x₀ j).Finite ∧
    (upEntries x₀ j).ncard = (excursionStarts x₀ j).ncard := by
  have h := distinct_of_diverges hx hd
  obtain ⟨K, hK⟩ := eventually_ge h (2 ^ j)
  have hup := ncard_eq_sum_ite (fun k => synSeq x₀ k < 2 ^ j ∧ 2 ^ j ≤ synSeq x₀ (k + 1)) K
    (fun k hk => by
      by_contra hlt
      have := hK k (by omega)
      omega)
  have hdown := ncard_eq_sum_ite (fun k => 2 ^ j ≤ synSeq x₀ k ∧ synSeq x₀ (k + 1) < 2 ^ j) K
    (fun k hk => by
      by_contra hlt
      have := hK (k + 1) (by omega)
      omega)
  have hstart := ncard_eq_sum_ite
    (fun k => synSeq x₀ k < 2 ^ j ∧ (0 < k → 2 ^ j ≤ synSeq x₀ (k - 1))) K
    (fun k hk => by
      by_contra hlt
      have := hK k (by omega)
      have := hk.1
      omega)
  have ht := tele x₀ (2 ^ j) K
  have hs := starts_sum x₀ (2 ^ j) K
  have hKK := hK K le_rfl
  have hK1 : ¬ synSeq x₀ K < 2 ^ j := by omega
  have hsK : (∑ k ∈ Finset.range (K + 1),
        (if synSeq x₀ k < 2 ^ j ∧ (0 < k → 2 ^ j ≤ synSeq x₀ (k - 1)) then 1 else 0)) =
      ∑ k ∈ Finset.range K,
        (if synSeq x₀ k < 2 ^ j ∧ (0 < k → 2 ^ j ≤ synSeq x₀ (k - 1)) then 1 else 0) := by
    rw [Finset.sum_range_succ]
    simp [hK1]
  rw [hsK] at hs
  simp only [hK1, ↓reduceIte, zero_add] at ht
  have hu : (upCross x₀ j).ncard = ∑ k ∈ Finset.range K,
      (if synSeq x₀ k < 2 ^ j ∧ 2 ^ j ≤ synSeq x₀ (k + 1) then 1 else 0) := hup.2
  have hdn : (downCross x₀ j).ncard = ∑ k ∈ Finset.range K,
      (if 2 ^ j ≤ synSeq x₀ k ∧ synSeq x₀ (k + 1) < 2 ^ j then 1 else 0) := hdown.2
  have hst : (excursionStarts x₀ j).ncard = ∑ k ∈ Finset.range K,
      (if synSeq x₀ k < 2 ^ j ∧ (0 < k → 2 ^ j ≤ synSeq x₀ (k - 1)) then 1 else 0) := hstart.2
  refine ⟨hup.1, hdown.1, ?_, ?_, fun k hk => never_skip hx hk,
    fun k hk => upCross_runEntry hx hk, upEntries_eq_upCross hx j, hstart.1, ?_⟩
  · intro h0
    simp only [h0, ↓reduceIte] at ht
    omega
  · intro h0
    have hn : ¬ synSeq x₀ 0 < 2 ^ j := by omega
    simp only [hn, ↓reduceIte] at ht
    omega
  · rw [upEntries_eq_upCross hx j, hu, hst, ht, hs]

theorem descent_skip (m : ℕ) :
    ∃ x₀ : ℕ, Odd x₀ ∧ Nat.log 2 (synSeq x₀ 1) + m ≤ Nat.log 2 (synSeq x₀ 0) := by
  have hex : ∀ k : ℕ, ∃ x : ℕ, 3 * x + 1 = 4 ^ k := by
    intro k
    induction k with
    | zero => exact ⟨0, by norm_num⟩
    | succ k ih =>
      obtain ⟨x, hx⟩ := ih
      exact ⟨4 * x + 1, by rw [pow_succ]; omega⟩
  obtain ⟨x, hx⟩ := hex (m + 1)
  have h4 : 4 ^ (m + 1) = 4 * 4 ^ m := by ring
  have h4m : 2 ^ m ≤ 4 ^ m := Nat.pow_le_pow_left (by norm_num) m
  have h4p : 0 < 4 ^ m := by positivity
  have hxm : 2 ^ m ≤ x := by omega
  have hodd : x % 2 = 1 := by
    by_contra hne
    have : 4 ^ (m + 1) % 2 = 0 := by
      rw [pow_succ]; simp [Nat.mul_mod]
    omega
  have hxpos : 0 < x := by omega
  refine ⟨x, Nat.odd_iff.mpr hodd, ?_⟩
  have h0 : synSeq x 0 = x := by
    rw [synSeq_zero hxpos]
    have : padicValNat 2 x = 0 := padicValNat.eq_zero_of_not_dvd (by omega)
    simp [oddPart, this]
  have h1 : synSeq x 1 = 1 := by
    rw [synSeq_succ hxpos, h0, syracuse, hx, show 4 ^ (m + 1) = 2 ^ (2 * (m + 1)) * 1 by
      rw [pow_mul]; norm_num]
    exact oddPart_two_pow_mul (by simp)
  rw [h0, h1, Nat.log_one_right, zero_add]
  exact Nat.le_log_of_pow_le (by norm_num) hxm

theorem crossingCalculus_holds : crossingCalculus :=
  ⟨fun _ hx hd j => crossing_part hx hd j, descent_skip⟩

/-! ## Section 5: part (d), landing parity rigidity mod 3 -/

theorem landing_zmod {x₀ : ℕ} (hx : 0 < x₀) (a : ℕ) :
    (2 : ZMod 3) ^ vexp (synSeq x₀ a) * ((synSeq x₀ (a + 1) : ℕ) : ZMod 3) = 1 := by
  have hm := congrArg (Nat.cast : ℕ → ZMod 3) (two_pow_mul_synSeq_succ hx a)
  push_cast at hm
  have h3 : (3 : ZMod 3) = 0 := by decide
  rw [h3, zero_mul, zero_add] at hm
  exact hm

theorem landing_neg {x₀ : ℕ} (hx : 0 < x₀) (a : ℕ) :
    (-1 : ZMod 3) ^ vexp (synSeq x₀ a) * ((synSeq x₀ (a + 1) : ℕ) : ZMod 3) = 1 := by
  have := landing_zmod hx a
  have h2 : (2 : ZMod 3) = -1 := by decide
  rwa [h2] at this

theorem landing_even {x₀ : ℕ} (hx : 0 < x₀) (a : ℕ) (h1 : synSeq x₀ (a + 1) % 3 = 1) :
    Even (vexp (synSeq x₀ a)) := by
  have h := landing_neg hx a
  have hc : ((synSeq x₀ (a + 1) : ℕ) : ZMod 3) = 1 := by
    rw [← ZMod.natCast_mod, h1]
    simp
  rw [hc, mul_one] at h
  exact (neg_one_pow_eq_one_iff_even (by decide)).1 h

theorem landing_odd {x₀ : ℕ} (hx : 0 < x₀) (a : ℕ) (h2 : synSeq x₀ (a + 1) % 3 = 2) :
    Odd (vexp (synSeq x₀ a)) := by
  have h := landing_neg hx a
  have hc : ((synSeq x₀ (a + 1) : ℕ) : ZMod 3) = -1 := by
    rw [← ZMod.natCast_mod, h2]
    decide
  rw [hc, mul_neg_one, neg_eq_iff_eq_neg] at h
  rcases Nat.even_or_odd (vexp (synSeq x₀ a)) with he | ho
  · rw [he.neg_one_pow] at h
    exact absurd h (by decide)
  · exact ho

theorem landingParity_holds : landingParity := by
  refine ⟨?_, fun x₀ hx k hd => three_dvd_zero hx hd⟩
  intro x₀ hx j a _ _ _
  have hm := two_pow_mul_synSeq_succ hx a
  have hm' : (2 : ℝ) ^ vexp (synSeq x₀ a) * (synSeq x₀ (a + 1) : ℝ) =
      3 * (synSeq x₀ a : ℝ) + 1 := by exact_mod_cast hm
  refine ⟨?_, landing_zmod hx a, landing_neg hx a, landing_even hx a, landing_odd hx a, ?_⟩
  · linarith
  · intro h0
    exact not_three_dvd_succ hx a (by omega)

/-! ## Section 6: part (e), the conditional hover kill -/

theorem hoverBound_eq (β : ℝ) (j : ℕ) :
    hoverBound β j = 6 * (2 : ℝ) ^ (7 / 25 : ℝ) * ((2 : ℝ) ^ (7 / 25 + β - 1 : ℝ)) ^ j := by
  unfold hoverBound
  have h2 : (0 : ℝ) < 2 := by norm_num
  have hL : (2 : ℝ) ^ ((7 / 25 : ℝ) * ((j : ℝ) + 1)) * (2 : ℝ) ^ (β * (j : ℝ)) / 2 ^ j =
      (2 : ℝ) ^ ((7 / 25 : ℝ) + (7 / 25 + β - 1) * (j : ℝ)) := by
    rw [← Real.rpow_add h2, ← Real.rpow_natCast, ← Real.rpow_sub h2]
    congr 1
    ring
  have hR : ((2 : ℝ) ^ (7 / 25 + β - 1 : ℝ)) ^ j = (2 : ℝ) ^ ((7 / 25 + β - 1) * (j : ℝ)) := by
    rw [← Real.rpow_natCast, ← Real.rpow_mul h2.le]
  rw [hR, show ∀ a b c : ℝ, 6 * a * b / c = 6 * (a * b / c) from fun a b c => by ring, hL,
    Real.rpow_add h2]
  ring

theorem hoverBound_pos (β : ℝ) (j : ℕ) : 0 < hoverBound β j := by
  unfold hoverBound
  positivity

theorem ratio_lt_one {β : ℝ} (hβ : β < 18 / 25) : (2 : ℝ) ^ (7 / 25 + β - 1 : ℝ) < 1 :=
  Real.rpow_lt_one_of_one_lt_of_neg (by norm_num) (by linarith)

theorem hoverBound_summable {β : ℝ} (hβ : β < 18 / 25) (j₁ : ℕ) :
    Summable (fun i : ℕ => hoverBound β (j₁ + i)) := by
  have hr0 : 0 ≤ (2 : ℝ) ^ (7 / 25 + β - 1 : ℝ) := by positivity
  have hg := (summable_geometric_of_lt_one hr0 (ratio_lt_one hβ)).mul_left
    (6 * (2 : ℝ) ^ (7 / 25 : ℝ) * ((2 : ℝ) ^ (7 / 25 + β - 1 : ℝ)) ^ j₁)
  refine hg.congr fun i => ?_
  rw [hoverBound_eq, pow_add]
  ring

theorem runsGE_lstar_empty {x₀ : ℕ} (h : DistinctOrbit x₀) {j : ℕ} (hj : j < 2) :
    runsGE x₀ j (Lstar j) = ∅ := by
  ext a
  simp only [Set.mem_empty_iff_false, iff_false]
  intro ha
  have hL := Lstar_ge_two j
  have h0 := mem_of_lt_dwell h (a := a) (i := 0) (j := j) (by have := ha.2; omega)
  have h1 := mem_of_lt_dwell h (a := a) (i := 1) (j := j) (by have := ha.2; omega)
  have o0 := synSeq_odd h.1 a
  have o1 := synSeq_odd h.1 (a + 1)
  rw [Nat.add_zero] at h0
  have b0 := mem_block.mp h0
  have b1 := mem_block.mp h1
  have : synSeq x₀ a = synSeq x₀ (a + 1) := by
    interval_cases j <;> simp at b0 b1 <;> omega
  have := synSeq_injective h this
  omega

theorem hoverMass_nonneg {x₀ : ℕ} (h : DistinctOrbit x₀) (j : ℕ) : 0 ≤ hoverMass x₀ j := by
  unfold hoverMass
  rw [finsum_mem_eq_finite_toFinset_sum _ (runsGE_finite h j _)]
  positivity

theorem hoverMass_le {x₀ : ℕ} (h : DistinctOrbit x₀) {β : ℝ} {j : ℕ}
    (hcap : ∀ a : ℕ, IsRunEntry x₀ j a → Lstar j ≤ dwell x₀ j a →
      (dwell x₀ j a : ℝ) ≤ (2 : ℝ) ^ (β * (j : ℝ))) :
    hoverMass x₀ j ≤ hoverBound β j := by
  by_cases hj : j < 2
  · have hz : hoverMass x₀ j = 0 := by
      unfold hoverMass
      rw [runsGE_lstar_empty h hj]
      simp
    rw [hz]
    exact (hoverBound_pos β j).le
  · have hj2 : 2 ≤ j := by omega
    have hfin := runsGE_finite h j (Lstar j)
    have hsum : (∑ᶠ a ∈ runsGE x₀ j (Lstar j), (dwell x₀ j a : ℝ)) ≤
        ((runsGE x₀ j (Lstar j)).ncard : ℝ) * (2 : ℝ) ^ (β * (j : ℝ)) := by
      rw [finsum_mem_eq_finite_toFinset_sum _ hfin]
      calc ∑ a ∈ hfin.toFinset, (dwell x₀ j a : ℝ)
          ≤ ∑ a ∈ hfin.toFinset, (2 : ℝ) ^ (β * (j : ℝ)) :=
            Finset.sum_le_sum fun a ha => hcap a ((Set.Finite.mem_toFinset hfin).1 ha).1
              ((Set.Finite.mem_toFinset hfin).1 ha).2
        _ = ((runsGE x₀ j (Lstar j)).ncard : ℝ) * (2 : ℝ) ^ (β * (j : ℝ)) := by
            rw [Finset.sum_const, nsmul_eq_mul, Set.ncard_eq_toFinset_card _ hfin]
    have hcount : ((runsGE x₀ j (Lstar j)).ncard : ℝ) ≤
        6 * (2 : ℝ) ^ ((7 / 25 : ℝ) * ((j : ℝ) + 1)) := by
      have h1 : ((runsGE x₀ j (Lstar j)).ncard : ℝ) ≤ (wordCount (Lstar j - 1) : ℝ) := by
        exact_mod_cast hover_count h hj2
      exact h1.trans (wordCount_Lstar_lt j).le
    unfold hoverMass hoverBound
    have hpos : (0 : ℝ) < 2 ^ j := by positivity
    rw [div_le_div_iff_of_pos_right hpos]
    calc (∑ᶠ a ∈ runsGE x₀ j (Lstar j), (dwell x₀ j a : ℝ))
        ≤ ((runsGE x₀ j (Lstar j)).ncard : ℝ) * (2 : ℝ) ^ (β * (j : ℝ)) := hsum
      _ ≤ 6 * (2 : ℝ) ^ ((7 / 25 : ℝ) * ((j : ℝ) + 1)) * (2 : ℝ) ^ (β * (j : ℝ)) :=
          mul_le_mul_of_nonneg_right hcount (by positivity)

theorem hoverKill_holds : hoverKill := by
  intro x₀ hx hd β hβ j₁ hcap
  have h := distinct_of_diverges hx hd
  have hle : ∀ j : ℕ, j₁ ≤ j → hoverMass x₀ j ≤ hoverBound β j :=
    fun j hj => hoverMass_le h (hcap j hj)
  have hsum := hoverBound_summable hβ j₁
  have hsum' : Summable (fun i : ℕ => hoverMass x₀ (j₁ + i)) :=
    Summable.of_nonneg_of_le (fun i => hoverMass_nonneg h _) (fun i => hle _ (by omega)) hsum
  refine ⟨fun j => runsGE_finite h j _, hoverBound_eq β, ratio_lt_one hβ, hsum, hle,
    hsum'.tsum_le_tsum (fun i => hle _ (by omega)) hsum, ?_, by norm_num, by norm_num⟩
  have : Summable (fun n : ℕ => hoverMass x₀ (n + j₁)) := by
    simpa [add_comm] using hsum'
  exact (summable_nat_add_iff j₁).1 this

/-- **L330, kernel proof.** -/
theorem claim : statement :=
  ⟨runMassIdentity_holds, upEntryLemma_holds, crossingCalculus_holds, landingParity_holds,
    hoverKill_holds⟩

end Collatz.L330
