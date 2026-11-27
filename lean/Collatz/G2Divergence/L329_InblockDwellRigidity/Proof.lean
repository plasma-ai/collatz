/-
Collatz/G2Divergence/L329_InblockDwellRigidity/Proof.lean -- proof of claim L329.

Wiki claim: wiki/theory/g2_divergence/div/L329_inblock_dwell_rigidity (see
Statement.lean for the statement transcription; the card's _proof.md page
carries the prose proof this module renders).

Proof route:

* The Syracuse sequence of a positive orbit: the `k`-th odd time is the
  recursion `tau` (`oddTime_eq_tau`), one Syracuse step is `v` `T`-steps
  (`iter_odd_eq`), and the sequence is injective for distinct-values orbits.
* (a) and the numeric half of (b): exact integer bracketing at `b_j` by
  `omega` on the atom `2^j` (`letterDichotomy_holds`,
  `letterDichotomy_holds_b`); the forced letter along a run (`run_forced`).
* (b): the internal word of a run is over `{1,2}` with no `11` and no `222`
  (`runWord_adm`), the letter counts by two-step and three-step peeling
  (`count_one_le`, `count_two_le`), the `v`-sum bracket and the internal
  `T`-length (`subwordExclusions_holds`).
* (c): Lemma T by induction on the modulus (`modEq_step`, `lemmaT_iff`,
  `lemmaT_holds`); the parity pattern of a letter prefix
  (`parity_pattern`) gives the prefix pin (`prefixPin_holds`); the word count
  `W` by the three-state transfer on the families `famA`, `famB`, `famC`
  (`wordCount_rec`, `wordCount_values`, `wordCount_le`); the run-count law by
  fibers over prefixes (`fiber_bound`, `runCount_nat`, `runCountLaw_holds`).
* (d): the geometric form (`geom_estimate`, `runCount_bound`), the Abel
  summation by double counting (`sum_eq_sum_card`, `geom_tail`, `mass_bound`)
  and the exact constants (`delta_ten`, `delta_fifteen`, `delta_twenty`).
* (e): hover runs of one block are pinned by their prefix to one residue
  class of width above the block (`hover_eq`, `hover_count`), and
  `W(L*(j) - 1) < 6 2^{(7/25)(j+1)}` from `2^79 < 3^50`
  (`rpow_base_lt`, `wordCount_Lstar_lt`).
* (f): the real corridor step (`letters_real`, `region_real`, `logb_step`,
  `corridorCoding_holds`), the greedy realizer induction on affine maps
  (`fence_aux`, `wordFence_holds`), and the wrap count against the rotation
  coding (`sum_lower`, `rotWord_sum`, `notRotationCoding_holds`).
-/
import Collatz.G2Divergence.L329_InblockDwellRigidity.Statement

namespace Collatz.L329

open Real

/-! ## Section 1: the Syracuse sequence of a positive orbit -/

theorem odd_oddPart {n : ℕ} (hn : n ≠ 0) : Odd (oddPart n) := by
  obtain ⟨k, m, hm, rfl⟩ := Nat.exists_eq_two_pow_mul_odd hn
  rw [oddPart_two_pow_mul hm]
  exact hm

theorem T_two_pow_succ_mul (e m : ℕ) : collatzT (2 ^ (e + 1) * m) = 2 ^ e * m := by
  have h : 2 ^ (e + 1) * m = 2 * (2 ^ e * m) := by ring
  rw [h, collatzT_of_even (by omega)]
  omega

theorem iter_two_pow_mul (e m : ℕ) : ∀ i ≤ e, collatzT^[i] (2 ^ e * m) = 2 ^ (e - i) * m := by
  intro i
  induction i with
  | zero => intro _; simp
  | succ i ih =>
    intro hi
    rw [Function.iterate_succ_apply', ih (by omega)]
    obtain ⟨d, hd⟩ : ∃ d, e - i = d + 1 := ⟨e - i - 1, by omega⟩
    rw [hd, T_two_pow_succ_mul]
    congr 2
    omega

theorem vexp_pos {y : ℕ} (hy : y % 2 = 1) : 1 ≤ vexp y := by
  have h2 : 2 ∣ 3 * y + 1 := by omega
  have hne : 3 * y + 1 ≠ 0 := by omega
  unfold vexp
  have := (padicValNat_dvd_iff_le (p := 2) hne (n := 1)).mp (by simpa using h2)
  exact this

theorem two_pow_vexp_mul_syracuse (y : ℕ) :
    2 ^ vexp y * syracuse y = 3 * y + 1 :=
  two_pow_padicValNat_mul_oddPart (3 * y + 1)

theorem syracuse_odd (y : ℕ) : syracuse y % 2 = 1 :=
  Nat.odd_iff.mp (odd_oddPart (by omega))

theorem iter_odd_eq {y : ℕ} (hy : y % 2 = 1) {i : ℕ} (h1 : 1 ≤ i) (h2 : i ≤ vexp y) :
    collatzT^[i] y = 2 ^ (vexp y - i) * syracuse y := by
  have hv := vexp_pos hy
  have hm := two_pow_vexp_mul_syracuse y
  have hT : collatzT y = 2 ^ (vexp y - 1) * syracuse y := by
    rw [collatzT_of_odd hy]
    obtain ⟨d, hd⟩ : ∃ d, vexp y = d + 1 := ⟨vexp y - 1, by omega⟩
    rw [hd] at hm ⊢
    have h3 : 3 * y + 1 = 2 * (2 ^ d * syracuse y) := by rw [← hm]; ring
    simp only [Nat.add_sub_cancel]
    omega
  obtain ⟨i', rfl⟩ : ∃ i', i = i' + 1 := ⟨i - 1, by omega⟩
  rw [Function.iterate_succ_apply, hT, iter_two_pow_mul _ _ _ (by omega)]
  congr 2
  omega

/-- The odd times of the orbit of `x₀`, by recursion. -/
noncomputable def tau (x₀ : ℕ) : ℕ → ℕ
  | 0 => padicValNat 2 x₀
  | k + 1 => tau x₀ k + vexp (collatzT^[tau x₀ k] x₀)

theorem padicValNat_two_pow_mul_odd {k m : ℕ} (hm : Odd m) : padicValNat 2 (2 ^ k * m) = k := by
  have hm0 : m ≠ 0 := by rcases hm with ⟨j, hj⟩; omega
  have hnd : ¬ 2 ∣ m := by have := Nat.odd_iff.mp hm; omega
  rw [padicValNat.mul (pow_ne_zero _ (by norm_num)) hm0, padicValNat.prime_pow,
    padicValNat.eq_zero_of_not_dvd hnd, add_zero]

theorem tau_zero_split {x₀ : ℕ} (hx : 0 < x₀) : ∃ m, Odd m ∧ x₀ = 2 ^ tau x₀ 0 * m := by
  obtain ⟨k, m, hm, h⟩ := Nat.exists_eq_two_pow_mul_odd (n := x₀) (by omega)
  have hk : tau x₀ 0 = k := by
    show padicValNat 2 x₀ = k
    rw [h, padicValNat_two_pow_mul_odd hm]
  exact ⟨m, hm, by rw [hk]; exact h⟩

theorem tau_zero_odd {x₀ : ℕ} (hx : 0 < x₀) : collatzT^[tau x₀ 0] x₀ % 2 = 1 := by
  obtain ⟨m, hm, h⟩ := tau_zero_split hx
  have key := iter_two_pow_mul (tau x₀ 0) m (tau x₀ 0) le_rfl
  rw [← h] at key
  rw [key]
  simpa [Nat.odd_iff] using hm

theorem tau_zero_even {x₀ : ℕ} (hx : 0 < x₀) {i : ℕ} (hi : i < tau x₀ 0) :
    collatzT^[i] x₀ % 2 = 0 := by
  obtain ⟨m, hm, h⟩ := tau_zero_split hx
  have key := iter_two_pow_mul (tau x₀ 0) m i hi.le
  rw [← h] at key
  rw [key]
  obtain ⟨d, hd⟩ : ∃ d, tau x₀ 0 - i = d + 1 := ⟨tau x₀ 0 - i - 1, by omega⟩
  rw [hd, pow_succ]
  have : 2 ^ d * 2 * m = 2 * (2 ^ d * m) := by ring
  omega

theorem tau_odd {x₀ : ℕ} (hx : 0 < x₀) : ∀ k, collatzT^[tau x₀ k] x₀ % 2 = 1 := by
  intro k
  induction k with
  | zero => exact tau_zero_odd hx
  | succ k ih =>
    have hv := vexp_pos ih
    have h := iter_odd_eq ih (i := vexp (collatzT^[tau x₀ k] x₀)) hv le_rfl
    show collatzT^[tau x₀ k + vexp (collatzT^[tau x₀ k] x₀)] x₀ % 2 = 1
    rw [add_comm, Function.iterate_add_apply, h]
    simpa using syracuse_odd _

theorem tau_succ_eq {x₀ : ℕ} (hx : 0 < x₀) (k : ℕ) :
    collatzT^[tau x₀ (k + 1)] x₀ = syracuse (collatzT^[tau x₀ k] x₀) := by
  have ih := tau_odd hx k
  have hv := vexp_pos ih
  have h := iter_odd_eq ih (i := vexp (collatzT^[tau x₀ k] x₀)) hv le_rfl
  show collatzT^[tau x₀ k + vexp (collatzT^[tau x₀ k] x₀)] x₀ = _
  rw [add_comm, Function.iterate_add_apply, h]
  simp

theorem tau_between_even {x₀ : ℕ} (hx : 0 < x₀) (k : ℕ) {i : ℕ} (h1 : 0 < i)
    (h2 : i < vexp (collatzT^[tau x₀ k] x₀)) : collatzT^[tau x₀ k + i] x₀ % 2 = 0 := by
  have ih := tau_odd hx k
  rw [add_comm, Function.iterate_add_apply, iter_odd_eq ih h1 h2.le]
  obtain ⟨d, hd⟩ : ∃ d, vexp (collatzT^[tau x₀ k] x₀) - i = d + 1 :=
    ⟨vexp (collatzT^[tau x₀ k] x₀) - i - 1, by omega⟩
  rw [hd, pow_succ]
  have : 2 ^ d * 2 * syracuse (collatzT^[tau x₀ k] x₀) = 2 * (2 ^ d * syracuse (collatzT^[tau x₀ k] x₀)) := by ring
  omega

theorem tau_strictMono {x₀ : ℕ} (hx : 0 < x₀) : StrictMono (tau x₀) := by
  apply strictMono_nat_of_lt_succ
  intro k
  have := vexp_pos (tau_odd hx k)
  show tau x₀ k < tau x₀ k + vexp (collatzT^[tau x₀ k] x₀)
  omega

theorem oddTime_eq_tau {x₀ : ℕ} (hx : 0 < x₀) (k : ℕ) : oddTime x₀ k = tau x₀ k := by
  induction k using Nat.strong_induction_on with
  | _ k ih =>
    unfold oddTime at ih ⊢
    rw [Nat.nth_eq_sInf]
    apply le_antisymm
    · apply Nat.sInf_le
      refine ⟨tau_odd hx k, fun k' hk' => ?_⟩
      rw [ih k' hk']
      exact tau_strictMono hx hk'
    · refine le_csInf ⟨tau x₀ k, tau_odd hx k, fun k' hk' => ?_⟩ ?_
      · rw [ih k' hk']; exact tau_strictMono hx hk'
      rintro x ⟨hxo, hxk⟩
      by_contra hlt
      rw [not_le] at hlt
      cases k with
      | zero =>
        have := tau_zero_even hx hlt
        omega
      | succ k =>
        have h1 := hxk k (by omega)
        rw [ih k (by omega)] at h1
        have h2 : x < tau x₀ k + vexp (collatzT^[tau x₀ k] x₀) := hlt
        have := tau_between_even hx k (i := x - tau x₀ k) (by omega) (by omega)
        rw [show tau x₀ k + (x - tau x₀ k) = x by omega] at this
        omega

theorem synSeq_odd {x₀ : ℕ} (hx : 0 < x₀) (k : ℕ) : synSeq x₀ k % 2 = 1 := by
  unfold synSeq
  rw [oddTime_eq_tau hx]
  exact tau_odd hx k

theorem synSeq_succ {x₀ : ℕ} (hx : 0 < x₀) (k : ℕ) :
    synSeq x₀ (k + 1) = syracuse (synSeq x₀ k) := by
  unfold synSeq
  rw [oddTime_eq_tau hx, oddTime_eq_tau hx]
  exact tau_succ_eq hx k

theorem oddTime_succ {x₀ : ℕ} (hx : 0 < x₀) (k : ℕ) :
    oddTime x₀ (k + 1) = oddTime x₀ k + vexp (synSeq x₀ k) := by
  unfold synSeq
  rw [oddTime_eq_tau hx, oddTime_eq_tau hx]
  rfl

theorem two_pow_mul_synSeq_succ {x₀ : ℕ} (hx : 0 < x₀) (k : ℕ) :
    2 ^ vexp (synSeq x₀ k) * synSeq x₀ (k + 1) = 3 * synSeq x₀ k + 1 := by
  rw [synSeq_succ hx]
  exact two_pow_vexp_mul_syracuse _

theorem oddTime_strictMono {x₀ : ℕ} (hx : 0 < x₀) : StrictMono (oddTime x₀) := by
  have : oddTime x₀ = tau x₀ := funext (oddTime_eq_tau hx)
  rw [this]
  exact tau_strictMono hx

theorem synSeq_pos {x₀ : ℕ} (hx : 0 < x₀) (k : ℕ) : 0 < synSeq x₀ k := by
  have := synSeq_odd hx k
  omega

theorem synSeq_injective {x₀ : ℕ} (h : DistinctOrbit x₀) : Function.Injective (synSeq x₀) := by
  intro a b hab
  have := h.2 hab
  exact (oddTime_strictMono h.1).injective this

/-! ## Section 2: parts (a) and (b), numeric core -/

theorem mem_block {j x : ℕ} : x ∈ block j ↔ 2 ^ j ≤ x ∧ x < 2 ^ (j + 1) := by
  simp [block]

theorem two_pow_succ_eq (j : ℕ) : 2 ^ (j + 1) = 2 * 2 ^ j := by ring

theorem two_pow_add_two_eq (j : ℕ) : 2 ^ (j + 2) = 4 * 2 ^ j := by ring

theorem four_le_two_pow {j : ℕ} (hj : 2 ≤ j) : 4 ≤ 2 ^ j := by
  calc 4 = 2 ^ 2 := by norm_num
    _ ≤ 2 ^ j := Nat.pow_le_pow_right (by norm_num) hj

theorem two_le_two_pow {j : ℕ} (hj : 1 ≤ j) : 2 ≤ 2 ^ j := by
  calc 2 = 2 ^ 1 := by norm_num
    _ ≤ 2 ^ j := Nat.pow_le_pow_right (by norm_num) hj

theorem bj_eq (j : ℕ) : bj j = (4 * 2 ^ j - 2) / 3 := by
  unfold bj; rw [two_pow_add_two_eq]

theorem syracuse_eq_div (x : ℕ) : syracuse x = (3 * x + 1) / 2 ^ vexp x := by
  have h := two_pow_vexp_mul_syracuse x
  have hp : 0 < 2 ^ vexp x := by positivity
  rw [← h, Nat.mul_div_cancel_left _ hp]

theorem letterDichotomy_holds : letterDichotomy := by
  refine ⟨?_, ?_, ?_⟩
  · intro j hj x hx hxb
    have hP := four_le_two_pow hj
    have h1 := two_pow_succ_eq j
    have h2 := two_pow_add_two_eq j
    have hxo := Nat.odd_iff.mp hx
    rw [mem_block] at hxb
    refine ⟨?_, ?_, ?_, ?_, ?_⟩
    · rw [mem_block, bj_eq, h1]; omega
    · intro hn
      rw [mem_block, two_pow_succ_eq (j + 1), h1]
      rw [bj_eq] at hn
      omega
    · intro hv
      rw [mem_block, bj_eq, h1]
      have hd : 4 ∣ 3 * x + 1 := by
        have := (padicValNat_dvd_iff_le (p := 2) (n := 2) (a := 3 * x + 1) (by omega)).mpr
          (by unfold vexp at hv; omega)
        simpa using this
      omega
    · intro hv hle
      rw [mem_block, bj_eq] at *
      have hd : 4 ∣ 3 * x + 1 := by
        have := (padicValNat_dvd_iff_le (p := 2) (n := 2) (a := 3 * x + 1) (by omega)).mpr
          (by unfold vexp at hv; omega)
        simpa using this
      have e : 2 ^ (j - 1 + 1) = 2 ^ j := by rw [Nat.sub_add_cancel (by omega)]
      have e2 : 2 ^ j = 2 * 2 ^ (j - 1) := by
        rw [← pow_succ' , Nat.sub_add_cancel (by omega)]
      omega
    · intro hv
      have h8 : 8 ≤ 2 ^ vexp x := by
        calc 8 = 2 ^ 3 := by norm_num
          _ ≤ 2 ^ vexp x := Nat.pow_le_pow_right (by norm_num) hv
      have : (3 * x + 1) / 2 ^ vexp x ≤ (3 * x + 1) / 8 := Nat.div_le_div_left h8 (by norm_num)
      omega
  · intro j hj x
    have h2 := two_pow_add_two_eq j
    have hP := four_le_two_pow hj
    rw [bj_eq, h2]
    omega
  · intro j hj x hx hxb hs
    have hP := four_le_two_pow hj
    have h1 := two_pow_succ_eq j
    have hxo := Nat.odd_iff.mp hx
    rw [mem_block] at hxb
    have hv := vexp_pos hxo
    have hsy := syracuse_eq_div x
    rw [hsy, mem_block] at hs
    have hbj := bj_eq j
    constructor
    · intro hle
      by_contra hne
      by_cases h2 : vexp x = 2
      · rw [h2] at hs
        have hd : 4 ∣ 3 * x + 1 := by
          have := (padicValNat_dvd_iff_le (p := 2) (n := 2) (a := 3 * x + 1) (by omega)).mpr
            (by unfold vexp at h2; omega)
          simpa using this
        simp only [show (2 : ℕ) ^ 2 = 4 by norm_num] at hs
        omega
      · have h3 : 3 ≤ vexp x := by omega
        have h8 : 8 ≤ 2 ^ vexp x := by
          calc 8 = 2 ^ 3 := by norm_num
            _ ≤ 2 ^ vexp x := Nat.pow_le_pow_right (by norm_num) h3
        have : (3 * x + 1) / 2 ^ vexp x ≤ (3 * x + 1) / 8 := Nat.div_le_div_left h8 (by norm_num)
        omega
    · intro hgt
      by_contra hne
      by_cases h1' : vexp x = 1
      · rw [h1'] at hs
        simp only [pow_one] at hs
        omega
      · have h3 : 3 ≤ vexp x := by omega
        have h8 : 8 ≤ 2 ^ vexp x := by
          calc 8 = 2 ^ 3 := by norm_num
            _ ≤ 2 ^ vexp x := Nat.pow_le_pow_right (by norm_num) h3
        have : (3 * x + 1) / 2 ^ vexp x ≤ (3 * x + 1) / 8 := Nat.div_le_div_left h8 (by norm_num)
        omega

/-! ## Section 3: lists without 11 and 222 -/

theorem not_infix_11 (w : List ℕ)
    (h : ∀ i (hi : i + 1 < w.length), w[i] = 1 → w[i + 1] ≠ 1) : ¬ [1, 1] <:+: w := by
  intro hin
  obtain ⟨k, hk, hall⟩ := List.infix_iff_getElem?.mp hin
  have h0 := hall 0 (by simp)
  have h1 := hall 1 (by simp)
  simp only [List.length_cons, List.length_nil] at hk
  have hk1 : k < w.length := by omega
  have hk2 : k + 1 < w.length := by omega
  rw [Nat.zero_add] at h0
  rw [Nat.add_comm 1 k] at h1
  rw [List.getElem?_eq_getElem hk1] at h0
  rw [List.getElem?_eq_getElem hk2] at h1
  simp at h0 h1
  exact h k hk2 h0 h1

theorem not_infix_222 (w : List ℕ)
    (h : ∀ i (hi : i + 2 < w.length), w[i] = 2 → w[i + 1] = 2 → w[i + 2] ≠ 2) :
    ¬ [2, 2, 2] <:+: w := by
  intro hin
  obtain ⟨k, hk, hall⟩ := List.infix_iff_getElem?.mp hin
  have h0 := hall 0 (by simp)
  have h1 := hall 1 (by simp)
  have h2 := hall 2 (by simp)
  simp only [List.length_cons, List.length_nil] at hk
  have hk0 : k < w.length := by omega
  have hk1 : k + 1 < w.length := by omega
  have hk2 : k + 2 < w.length := by omega
  rw [Nat.zero_add] at h0
  rw [Nat.add_comm 1 k] at h1
  rw [Nat.add_comm 2 k] at h2
  rw [List.getElem?_eq_getElem hk0] at h0
  rw [List.getElem?_eq_getElem hk1] at h1
  rw [List.getElem?_eq_getElem hk2] at h2
  simp at h0 h1 h2
  exact h k hk2 h0 h1 h2

/-! ## Section 4: runs, dwell and internal words; part (b) -/

theorem letterDichotomy_holds_b :
    (∀ j : ℕ, 2 ≤ j → ∀ x : ℕ, Odd x → x ∈ block j → bj j < (3 * x + 1) / 2) ∧
    (∀ j : ℕ, 1 ≤ j → ∀ x : ℕ, Odd x → x ∈ block j → 27 * x + 37 < 2 ^ (j + 6)) := by
  refine ⟨?_, ?_⟩
  · intro j hj x hx hxb
    have hP := four_le_two_pow hj
    rw [mem_block, two_pow_succ_eq] at hxb
    rw [bj_eq]
    omega
  · intro j hj x hx hxb
    have hP := two_le_two_pow hj
    rw [mem_block, two_pow_succ_eq] at hxb
    have e : 2 ^ (j + 6) = 64 * 2 ^ j := by ring
    rw [e]
    omega

theorem finite_inBlock {x₀ : ℕ} (h : DistinctOrbit x₀) (j : ℕ) :
    {a | synSeq x₀ a ∈ block j}.Finite :=
  (Set.finite_Ico _ _).preimage (synSeq_injective h).injOn

theorem exists_exit {x₀ : ℕ} (h : DistinctOrbit x₀) (j a : ℕ) :
    ∃ L, synSeq x₀ (a + L) ∉ block j := by
  by_contra hne
  simp only [not_exists, not_not] at hne
  have hsub : Set.Ici a ⊆ {k | synSeq x₀ k ∈ block j} := fun k hk => by
    have := hne (k - a)
    rwa [Nat.add_sub_cancel' hk] at this
  exact Set.Ici_infinite a ((finite_inBlock h j).subset hsub)

theorem dwell_not_mem {x₀ : ℕ} (h : DistinctOrbit x₀) (j a : ℕ) :
    synSeq x₀ (a + dwell x₀ j a) ∉ block j :=
  Nat.sInf_mem (exists_exit h j a)

theorem mem_of_lt_dwell {x₀ : ℕ} (_h : DistinctOrbit x₀) {j a i : ℕ} (hi : i < dwell x₀ j a) :
    synSeq x₀ (a + i) ∈ block j := by
  by_contra hc
  exact absurd (Nat.sInf_le hc) (not_le.mpr hi)

theorem one_le_dwell {x₀ j a : ℕ} (h : DistinctOrbit x₀) (hr : IsRunEntry x₀ j a) :
    1 ≤ dwell x₀ j a := by
  by_contra hc
  have h0 : dwell x₀ j a = 0 := by omega
  have := dwell_not_mem h j a
  rw [h0, Nat.add_zero] at this
  exact this hr.1

theorem length_runWord (x₀ j a : ℕ) : (runWord x₀ j a).length = dwell x₀ j a - 1 := by
  simp [runWord, internalWord]

theorem runWord_getElem (x₀ j a : ℕ) {i : ℕ} (hi : i < (runWord x₀ j a).length) :
    (runWord x₀ j a)[i] = vexp (synSeq x₀ (a + i)) := by
  simp [runWord, internalWord]

theorem run_forced {x₀ j a i : ℕ} (h : DistinctOrbit x₀) (hj : 2 ≤ j)
    (hi : i + 1 < dwell x₀ j a) :
    (synSeq x₀ (a + i) ≤ bj j → vexp (synSeq x₀ (a + i)) = 1) ∧
    (bj j < synSeq x₀ (a + i) → vexp (synSeq x₀ (a + i)) = 2) := by
  have hin := mem_of_lt_dwell h (by omega : i < dwell x₀ j a)
  have hin1 := mem_of_lt_dwell h hi
  have hsy : syracuse (synSeq x₀ (a + i)) = synSeq x₀ (a + (i + 1)) :=
    (synSeq_succ h.1 (a + i)).symm
  exact letterDichotomy_holds.2.2 j hj _ (Nat.odd_iff.mpr (synSeq_odd h.1 _)) hin
    (by rw [hsy]; exact hin1)

theorem runWord_letters {x₀ j a : ℕ} (h : DistinctOrbit x₀) (hj : 2 ≤ j) :
    ∀ v ∈ runWord x₀ j a, v = 1 ∨ v = 2 := by
  intro v hv
  obtain ⟨i, hi, rfl⟩ := List.getElem_of_mem hv
  rw [runWord_getElem]
  have hl := length_runWord x₀ j a
  have hf := run_forced (a := a) (i := i) h hj (by omega)
  rcases le_or_gt (synSeq x₀ (a + i)) (bj j) with hle | hgt
  · exact Or.inl (hf.1 hle)
  · exact Or.inr (hf.2 hgt)

theorem runWord_no11 {x₀ j a : ℕ} (h : DistinctOrbit x₀) (hj : 2 ≤ j) :
    ¬ [1, 1] <:+: runWord x₀ j a := by
  apply not_infix_11
  intro i hi h1 h2
  have hl := length_runWord x₀ j a
  rw [runWord_getElem] at h1 h2
  have hin := mem_of_lt_dwell h (by omega : i < dwell x₀ j a)
  have hsy := synSeq_succ h.1 (a + i)
  have hdiv := syracuse_eq_div (synSeq x₀ (a + i))
  rw [h1, pow_one] at hdiv
  have hnum := (letterDichotomy_holds_b.1) j hj _ (Nat.odd_iff.mpr (synSeq_odd h.1 _)) hin
  have hf := (run_forced (a := a) (i := i + 1) h hj (by omega)).2
  have : synSeq x₀ (a + (i + 1)) = (3 * synSeq x₀ (a + i) + 1) / 2 := by
    rw [← hdiv, ← hsy]
    rfl
  have hb : bj j < synSeq x₀ (a + (i + 1)) := by rw [this]; exact hnum
  have := hf hb
  omega


theorem runWord_no222 {x₀ j a : ℕ} (h : DistinctOrbit x₀) (hj : 2 ≤ j) :
    ¬ [2, 2, 2] <:+: runWord x₀ j a := by
  apply not_infix_222
  intro i hi h1 h2 h3
  have hl := length_runWord x₀ j a
  rw [runWord_getElem] at h1 h2 h3
  have hin := mem_of_lt_dwell h (by omega : i < dwell x₀ j a)
  have hin3 := mem_of_lt_dwell h (by omega : i + 3 < dwell x₀ j a)
  have e1 := two_pow_mul_synSeq_succ h.1 (a + i)
  have e2 := two_pow_mul_synSeq_succ h.1 (a + (i + 1))
  have e3 := two_pow_mul_synSeq_succ h.1 (a + (i + 2))
  rw [h1] at e1
  rw [h2] at e2
  rw [h3] at e3
  have hnum := (letterDichotomy_holds_b.2) j (by omega) _
    (Nat.odd_iff.mpr (synSeq_odd h.1 _)) hin
  rw [mem_block] at hin3
  have e : 2 ^ (j + 6) = 64 * 2 ^ j := by ring
  have q1 : a + i + 1 = a + (i + 1) := by omega
  have q2 : a + (i + 1) + 1 = a + (i + 2) := by omega
  have q3 : a + (i + 2) + 1 = a + (i + 3) := by omega
  rw [q1] at e1
  rw [q2] at e2
  rw [q3] at e3
  rw [e] at hnum
  simp only [show (2 : ℕ) ^ 2 = 4 by norm_num] at e1 e2 e3
  omega

theorem sum_range_vexp (x₀ a : ℕ) (hx : 0 < x₀) (k : ℕ) :
    oddTime x₀ (a + k) = oddTime x₀ a + ((List.range k).map fun i => vexp (synSeq x₀ (a + i))).sum := by
  induction k with
  | zero => simp
  | succ k ih =>
    rw [← Nat.add_assoc, oddTime_succ hx, ih, List.range_succ, List.map_append, List.sum_append]
    simp
    omega

theorem count_one_le : ∀ (n : ℕ) (w : List ℕ), w.length = n → (∀ v ∈ w, v = 1 ∨ v = 2) →
    ¬ [1, 1] <:+: w → w.count 1 ≤ (n + 1) / 2 := by
  intro n
  induction n using Nat.strong_induction_on with
  | _ n ih =>
    intro w hn hl h11
    match w with
    | [] => simp
    | [a] => simp at hn; subst hn; simp [List.count_cons]; split_ifs <;> omega
    | a :: b :: r =>
      have hr : r.length < n := by simp at hn; omega
      have ihr := ih r.length hr r rfl (fun v hv => hl v (by simp [hv]))
        (fun hin => h11 (hin.trans ⟨[a, b], [], by simp⟩))
      have hab : ¬ (a = 1 ∧ b = 1) := by
        rintro ⟨rfl, rfl⟩
        exact h11 ⟨[], r, by simp⟩
      simp only [List.length_cons] at hn
      simp only [List.count_cons]
      split_ifs <;> simp_all <;> omega

theorem count_two_le : ∀ (n : ℕ) (w : List ℕ), w.length = n → (∀ v ∈ w, v = 1 ∨ v = 2) →
    ¬ [2, 2, 2] <:+: w → w.count 2 ≤ (2 * n + 2) / 3 := by
  intro n
  induction n using Nat.strong_induction_on with
  | _ n ih =>
    intro w hn hl h222
    match w with
    | [] => simp
    | [a] => simp at hn; subst hn; simp [List.count_cons]; split_ifs <;> omega
    | [a, b] =>
      simp at hn; subst hn
      simp [List.count_cons]; split_ifs <;> omega
    | a :: b :: c :: r =>
      have hr : r.length < n := by simp at hn; omega
      have ihr := ih r.length hr r rfl (fun v hv => hl v (by simp [hv]))
        (fun hin => h222 (hin.trans ⟨[a, b, c], [], by simp⟩))
      have habc : ¬ (a = 2 ∧ b = 2 ∧ c = 2) := by
        rintro ⟨rfl, rfl, rfl⟩
        exact h222 ⟨[], r, by simp⟩
      simp only [List.length_cons] at hn
      simp only [List.count_cons]
      split_ifs <;> simp_all <;> omega

theorem sum_eq_of_letters : ∀ w : List ℕ, (∀ v ∈ w, v = 1 ∨ v = 2) →
    w.sum = w.length + w.count 2 ∧ w.count 1 + w.count 2 = w.length := by
  intro w
  induction w with
  | nil => simp
  | cons a t ih =>
    intro hl
    have := ih (fun v hv => hl v (by simp [hv]))
    rcases hl a (by simp) with rfl | rfl <;> simp <;> omega


theorem runWord_adm {x₀ j a : ℕ} (h : DistinctOrbit x₀) (hj : 2 ≤ j) :
    AdmWord (runWord x₀ j a) :=
  ⟨runWord_letters h hj, runWord_no11 h hj, runWord_no222 h hj⟩

theorem subwordExclusions_holds : subwordExclusions := by
  refine ⟨letterDichotomy_holds_b.1, fun j hj => letterDichotomy_holds_b.2 j hj, ?_⟩
  intro x₀ h j hj a hr
  have hadm := runWord_adm (a := a) h hj
  have hl := length_runWord x₀ j a
  have hc1 := count_one_le _ _ rfl hadm.1 hadm.2.1
  have hc2 := count_two_le _ _ rfl hadm.1 hadm.2.2
  have hs := sum_eq_of_letters _ hadm.1
  rw [hl] at hc1 hc2 hs
  have hot : oddTime x₀ (a + (dwell x₀ j a - 1)) =
      oddTime x₀ a + (runWord x₀ j a).sum := by
    rw [sum_range_vexp x₀ a h.1]
    rfl
  refine ⟨hadm, ?_, ?_, ?_, ?_, hot⟩
  · omega
  · omega
  · unfold Emin; omega
  · omega

/-! ## Section 5: Lemma T (Terras bijection) -/

theorem modEq_step (N x y : ℕ) :
    x ≡ y [MOD 2 ^ (N + 1)] ↔ x % 2 = y % 2 ∧ collatzT x ≡ collatzT y [MOD 2 ^ N] := by
  rw [Nat.modEq_iff_dvd, Nat.modEq_iff_dvd]
  have hcop : IsCoprime ((2 : ℤ) ^ N) 3 := by
    apply IsCoprime.pow_left
    rw [Int.isCoprime_iff_gcd_eq_one]
    norm_num
  have h2 : (2 : ℤ) ∣ ((2 ^ (N + 1) : ℕ) : ℤ) := by
    rw [Nat.cast_pow, pow_succ]
    exact dvd_mul_left _ _
  have hx := Nat.div_add_mod x 2
  have hy := Nat.div_add_mod y 2
  rcases Nat.mod_two_eq_zero_or_one x with hx0 | hx1 <;>
  rcases Nat.mod_two_eq_zero_or_one y with hy0 | hy1
  · rw [collatzT_of_even hx0, collatzT_of_even hy0]
    have e : ((2 ^ (N + 1) : ℕ) : ℤ) = 2 * (2 : ℤ) ^ N := by push_cast; ring
    have ex : (y : ℤ) - x = 2 * ((y / 2 : ℕ) - (x / 2 : ℕ)) := by omega
    rw [e, ex, Nat.cast_pow, Nat.cast_ofNat, mul_dvd_mul_iff_left (by norm_num)]
    simp [hx0, hy0]
  · rw [collatzT_of_even hx0, collatzT_of_odd hy1]
    constructor
    · intro hd
      exfalso
      have := dvd_trans h2 hd
      omega
    · rintro ⟨h, _⟩; omega
  · rw [collatzT_of_odd hx1, collatzT_of_even hy0]
    constructor
    · intro hd
      exfalso
      have := dvd_trans h2 hd
      omega
    · rintro ⟨h, _⟩; omega
  · rw [collatzT_of_odd hx1, collatzT_of_odd hy1]
    have e : ((2 ^ (N + 1) : ℕ) : ℤ) = 2 * (2 : ℤ) ^ N := by push_cast; ring
    have ex : (y : ℤ) - x = 2 * ((y / 2 : ℕ) - (x / 2 : ℕ)) := by omega
    have ex2 : (((3 * y + 1) / 2 : ℕ) : ℤ) - (((3 * x + 1) / 2 : ℕ) : ℤ) =
        3 * (((y / 2 : ℕ) : ℤ) - ((x / 2 : ℕ) : ℤ)) := by omega
    rw [e, ex, ex2, Nat.cast_pow, Nat.cast_ofNat, mul_dvd_mul_iff_left (by norm_num)]
    constructor
    · intro hd
      refine ⟨by omega, ?_⟩
      exact dvd_mul_of_dvd_right hd _
    · rintro ⟨_, hd⟩
      exact hcop.dvd_of_dvd_mul_left hd

theorem lemmaT_iff : ∀ (N x y : ℕ),
    x ≡ y [MOD 2 ^ N] ↔ ∀ i : Fin N, parityVec x i = parityVec y i := by
  intro N
  induction N with
  | zero => intro x y; simp [Nat.modEq_one]
  | succ N ih =>
    intro x y
    rw [modEq_step, ih, Fin.forall_fin_succ]
    have hs : ∀ (z : ℕ) (i : ℕ), parityVec z (i + 1) = parityVec (collatzT z) i := by
      intro z i
      simp only [parityVec, Function.iterate_succ_apply]
    simp only [hs, Fin.val_zero, Fin.val_succ]
    simp [parityVec]

theorem lemmaT_holds : lemmaT := by
  intro N _
  refine ⟨lemmaT_iff N, ?_⟩
  intro v
  let g : Fin (2 ^ N) → (Fin N → Fin 2) := fun r i => ⟨parityVec r i, by
    unfold parityVec; omega⟩
  have hinj : Function.Injective g := by
    intro r r' hrr
    have : ∀ i : Fin N, parityVec r i = parityVec r' i := fun i => by
      have := congrFun hrr i
      simpa [g] using congrArg Fin.val this
    have h := (lemmaT_iff N r r').mpr this
    exact Fin.ext (Nat.ModEq.eq_of_lt_of_lt h r.2 r'.2)
  have hbij : Function.Bijective g := by
    rw [Fintype.bijective_iff_injective_and_card]
    refine ⟨hinj, ?_⟩
    simp
  obtain ⟨r, hr⟩ := hbij.2 v
  refine ⟨r, fun i => ?_⟩
  have := congrFun hr i
  rw [← this]

/-! ## Section 6: the word count `W` -/

theorem finite_words (m : ℕ) : {t : List ℕ | t.length = m ∧ ∀ v ∈ t, v = 1 ∨ v = 2}.Finite := by
  induction m with
  | zero =>
    apply Set.Finite.subset (Set.finite_singleton ([] : List ℕ))
    rintro t ⟨ht, _⟩
    simpa using ht
  | succ m ih =>
    apply Set.Finite.subset ((ih.image (List.cons 1)).union (ih.image (List.cons 2)))
    rintro (_ | ⟨c, t⟩) ⟨ht, hl⟩
    · simp at ht
    · simp only [List.length_cons, Nat.add_right_cancel_iff] at ht
      have ht' : ∀ v ∈ t, v = 1 ∨ v = 2 := fun v hv => hl v (by simp [hv])
      rcases hl c (by simp) with rfl | rfl
      · exact Or.inl ⟨t, ⟨ht, ht'⟩, rfl⟩
      · exact Or.inr ⟨t, ⟨ht, ht'⟩, rfl⟩

theorem finite_adm (m : ℕ) : {w : List ℕ | w.length = m ∧ AdmWord w}.Finite :=
  (finite_words m).subset fun _ hw => ⟨hw.1, hw.2.1⟩

theorem adm_cons_one (t : List ℕ) :
    AdmWord (1 :: t) ↔ AdmWord t ∧ t.head? ≠ some 1 := by
  unfold AdmWord
  have h1 : [1, 1] <:+: 1 :: t ↔ t.head? = some 1 ∨ [1, 1] <:+: t := by
    rw [List.infix_cons_iff]
    rcases t with _ | ⟨b, t'⟩ <;> simp [List.cons_prefix_cons] <;> exact or_congr_left eq_comm
  have h2 : [2, 2, 2] <:+: 1 :: t ↔ [2, 2, 2] <:+: t := by
    rw [List.infix_cons_iff]
    simp
  rw [h1, h2]
  constructor
  · rintro ⟨hl, hn1, hn2⟩
    exact ⟨⟨fun v hv => hl v (by simp [hv]), fun h => hn1 (Or.inr h), hn2⟩,
      fun h => hn1 (Or.inl h)⟩
  · rintro ⟨⟨hl, hn1, hn2⟩, hh⟩
    refine ⟨?_, ?_, hn2⟩
    · intro v hv
      rcases List.mem_cons.mp hv with rfl | hv
      · exact Or.inl rfl
      · exact hl v hv
    · rintro (h | h)
      · exact hh h
      · exact hn1 h

theorem adm_cons_two (t : List ℕ) :
    AdmWord (2 :: t) ↔ AdmWord t ∧ ¬ [2, 2] <+: t := by
  unfold AdmWord
  have h1 : [1, 1] <:+: 2 :: t ↔ [1, 1] <:+: t := by
    rw [List.infix_cons_iff]
    simp
  have h2 : [2, 2, 2] <:+: 2 :: t ↔ [2, 2] <+: t ∨ [2, 2, 2] <:+: t := by
    rw [List.infix_cons_iff]
    simp [List.cons_prefix_cons]
  rw [h1, h2]
  constructor
  · rintro ⟨hl, hn1, hn2⟩
    exact ⟨⟨fun v hv => hl v (by simp [hv]), hn1, fun h => hn2 (Or.inr h)⟩,
      fun h => hn2 (Or.inl h)⟩
  · rintro ⟨⟨hl, hn1, hn2⟩, hh⟩
    refine ⟨?_, hn1, ?_⟩
    · intro v hv
      rcases List.mem_cons.mp hv with rfl | hv
      · exact Or.inr rfl
      · exact hl v hv
    · rintro (h | h)
      · exact hh h
      · exact hn2 h

/-- Admissible words of length `m` not starting with `1`. -/
def famA (m : ℕ) : Set (List ℕ) :=
  {t | t.length = m ∧ AdmWord t ∧ t.head? ≠ some 1}

/-- Admissible words of length `m` not starting with `22`. -/
def famB (m : ℕ) : Set (List ℕ) :=
  {t | t.length = m ∧ AdmWord t ∧ ¬ [2, 2] <+: t}

/-- Admissible words of length `m` not starting with `2`. -/
def famC (m : ℕ) : Set (List ℕ) :=
  {t | t.length = m ∧ AdmWord t ∧ t.head? ≠ some 2}

theorem adm_nil : AdmWord [] := by
  unfold AdmWord
  simp

theorem famA_zero : famA 0 = {[]} := by
  ext t
  constructor
  · rintro ⟨hl, _⟩
    simpa using hl
  · rintro rfl
    exact ⟨rfl, adm_nil, by simp⟩

theorem famB_zero : famB 0 = {[]} := by
  ext t
  constructor
  · rintro ⟨hl, _⟩
    simpa using hl
  · rintro rfl
    exact ⟨rfl, adm_nil, by simp⟩

theorem famC_zero : famC 0 = {[]} := by
  ext t
  constructor
  · rintro ⟨hl, _⟩
    simpa using hl
  · rintro rfl
    exact ⟨rfl, adm_nil, by simp⟩

theorem famA_succ (m : ℕ) : famA (m + 1) = List.cons 2 '' famB m := by
  ext t
  constructor
  · rintro ⟨hl, hadm, hh⟩
    rcases t with _ | ⟨c, t'⟩
    · simp at hl
    · have hc : c = 2 := by
        rcases hadm.1 c (by simp) with rfl | rfl
        · simp at hh
        · rfl
      subst hc
      rw [adm_cons_two] at hadm
      exact ⟨t', ⟨by simpa using hl, hadm⟩, rfl⟩
  · rintro ⟨t', ⟨hl, ha, hp⟩, rfl⟩
    exact ⟨by simp [hl], (adm_cons_two t').mpr ⟨ha, hp⟩, by simp⟩

theorem famC_succ (m : ℕ) : famC (m + 1) = List.cons 1 '' famA m := by
  ext t
  constructor
  · rintro ⟨hl, hadm, hh⟩
    rcases t with _ | ⟨c, t'⟩
    · simp at hl
    · have hc : c = 1 := by
        rcases hadm.1 c (by simp) with rfl | rfl
        · rfl
        · simp at hh
      subst hc
      rw [adm_cons_one] at hadm
      exact ⟨t', ⟨by simpa using hl, hadm⟩, rfl⟩
  · rintro ⟨t', ⟨hl, ha, hp⟩, rfl⟩
    exact ⟨by simp [hl], (adm_cons_one t').mpr ⟨ha, hp⟩, by simp⟩

theorem famB_succ (m : ℕ) :
    famB (m + 1) = List.cons 1 '' famA m ∪ List.cons 2 '' famC m := by
  ext t
  constructor
  · rintro ⟨hl, hadm, hh⟩
    rcases t with _ | ⟨c, t'⟩
    · simp at hl
    · have hl' : t'.length = m := by simpa using hl
      rcases hadm.1 c (by simp) with rfl | rfl
      · rw [adm_cons_one] at hadm
        exact Or.inl ⟨t', ⟨hl', hadm⟩, rfl⟩
      · rw [adm_cons_two] at hadm
        refine Or.inr ⟨t', ⟨hl', hadm.1, ?_⟩, rfl⟩
        intro h2
        apply hh
        rcases t' with _ | ⟨d, t''⟩
        · simp at h2
        · simp at h2
          simp [List.cons_prefix_cons, h2]
  · rintro (⟨t', ⟨hl, ha, hp⟩, rfl⟩ | ⟨t', ⟨hl, ha, hp⟩, rfl⟩)
    · refine ⟨by simp [hl], (adm_cons_one t').mpr ⟨ha, hp⟩, ?_⟩
      simp [List.cons_prefix_cons]
    · refine ⟨by simp [hl], (adm_cons_two t').mpr ⟨ha, ?_⟩, ?_⟩
      · rintro hh
        apply hp
        rcases t' with _ | ⟨d, t''⟩
        · simp at hh
        · simp [List.cons_prefix_cons] at hh
          simp [hh.1]
      · rintro hh
        apply hp
        rcases t' with _ | ⟨d, t''⟩
        · simp at hh
        · simp [List.cons_prefix_cons] at hh
          simp [hh]

theorem famW_succ (m : ℕ) :
    {w : List ℕ | w.length = m + 1 ∧ AdmWord w} = List.cons 1 '' famA m ∪ List.cons 2 '' famB m := by
  ext t
  constructor
  · rintro ⟨hl, hadm⟩
    rcases t with _ | ⟨c, t'⟩
    · simp at hl
    · have hl' : t'.length = m := by simpa using hl
      rcases hadm.1 c (by simp) with rfl | rfl
      · rw [adm_cons_one] at hadm
        exact Or.inl ⟨t', ⟨hl', hadm⟩, rfl⟩
      · rw [adm_cons_two] at hadm
        exact Or.inr ⟨t', ⟨hl', hadm⟩, rfl⟩
  · rintro (⟨t', ⟨hl, ha, hp⟩, rfl⟩ | ⟨t', ⟨hl, ha, hp⟩, rfl⟩)
    · exact ⟨by simp [hl], (adm_cons_one t').mpr ⟨ha, hp⟩⟩
    · exact ⟨by simp [hl], (adm_cons_two t').mpr ⟨ha, hp⟩⟩

theorem disjoint_cons12 (S T : Set (List ℕ)) :
    Disjoint (List.cons 1 '' S) (List.cons 2 '' T) := by
  rw [Set.disjoint_left]
  rintro t ⟨t1, _, rfl⟩ ⟨t2, _, h⟩
  simp at h

theorem ncard_famA_succ (m : ℕ) : (famA (m + 1)).ncard = (famB m).ncard := by
  rw [famA_succ, Set.ncard_image_of_injective _ List.cons_injective]

theorem ncard_famC_succ (m : ℕ) : (famC (m + 1)).ncard = (famA m).ncard := by
  rw [famC_succ, Set.ncard_image_of_injective _ List.cons_injective]

theorem ncard_famB_succ (m : ℕ) :
    (famB (m + 1)).ncard = (famA m).ncard + (famC m).ncard := by
  have hA : (famA m).Finite := (finite_adm m).subset fun t ht => ⟨ht.1, ht.2.1⟩
  have hC : (famC m).Finite := (finite_adm m).subset fun t ht => ⟨ht.1, ht.2.1⟩
  rw [famB_succ, Set.ncard_union_eq (disjoint_cons12 _ _) (hA.image _) (hC.image _),
    Set.ncard_image_of_injective _ List.cons_injective,
    Set.ncard_image_of_injective _ List.cons_injective]

theorem wordCount_succ (m : ℕ) : wordCount (m + 1) = (famA m).ncard + (famB m).ncard := by
  have hA : (famA m).Finite := (finite_adm m).subset fun t ht => ⟨ht.1, ht.2.1⟩
  have hB : (famB m).Finite := (finite_adm m).subset fun t ht => ⟨ht.1, ht.2.1⟩
  unfold wordCount
  rw [famW_succ, Set.ncard_union_eq (disjoint_cons12 _ _) (hA.image _) (hB.image _),
    Set.ncard_image_of_injective _ List.cons_injective,
    Set.ncard_image_of_injective _ List.cons_injective]

theorem wordCount_zero : wordCount 0 = 1 := by
  unfold wordCount
  have : {w : List ℕ | w.length = 0 ∧ AdmWord w} = {[]} := by
    ext t
    constructor
    · rintro ⟨hl, _⟩
      simpa using hl
    · rintro rfl
      exact ⟨rfl, adm_nil⟩
  rw [this, Set.ncard_singleton]

theorem wordCount_rec (m : ℕ) : wordCount (m + 4) = wordCount (m + 2) + wordCount (m + 1) := by
  have h0 : wordCount (m + 4) = (famA (m + 3)).ncard + (famB (m + 3)).ncard := wordCount_succ (m + 3)
  have h2 : wordCount (m + 2) = (famA (m + 1)).ncard + (famB (m + 1)).ncard := wordCount_succ (m + 1)
  have h3 : wordCount (m + 1) = (famA m).ncard + (famB m).ncard := wordCount_succ m
  have a1 : (famA (m + 3)).ncard = (famB (m + 2)).ncard := ncard_famA_succ (m + 2)
  have a2 : (famA (m + 2)).ncard = (famB (m + 1)).ncard := ncard_famA_succ (m + 1)
  have a3 : (famA (m + 1)).ncard = (famB m).ncard := ncard_famA_succ m
  have b1 : (famB (m + 3)).ncard = (famA (m + 2)).ncard + (famC (m + 2)).ncard :=
    ncard_famB_succ (m + 2)
  have b2 : (famB (m + 2)).ncard = (famA (m + 1)).ncard + (famC (m + 1)).ncard :=
    ncard_famB_succ (m + 1)
  have b3 : (famB (m + 1)).ncard = (famA m).ncard + (famC m).ncard := ncard_famB_succ m
  have c1 : (famC (m + 2)).ncard = (famA (m + 1)).ncard := ncard_famC_succ (m + 1)
  have c2 : (famC (m + 1)).ncard = (famA m).ncard := ncard_famC_succ m
  omega

theorem wordCount_values :
    wordCount 0 = 1 ∧ wordCount 1 = 2 ∧ wordCount 2 = 3 ∧ wordCount 3 = 4 ∧
    wordCount 4 = 5 ∧ wordCount 5 = 7 ∧ wordCount 6 = 9 ∧ wordCount 7 = 12 := by
  have a0 : (famA 0).ncard = 1 := by rw [famA_zero]; simp
  have b0 : (famB 0).ncard = 1 := by rw [famB_zero]; simp
  have c0 : (famC 0).ncard = 1 := by rw [famC_zero]; simp
  have := wordCount_zero
  have w0 : wordCount 1 = (famA 0).ncard + (famB 0).ncard := wordCount_succ 0
  have a1 : (famA 1).ncard = (famB 0).ncard := ncard_famA_succ 0
  have b1 : (famB 1).ncard = (famA 0).ncard + (famC 0).ncard := ncard_famB_succ 0
  have c1 : (famC 1).ncard = (famA 0).ncard := ncard_famC_succ 0
  have w1 : wordCount 2 = (famA 1).ncard + (famB 1).ncard := wordCount_succ 1
  have a2 : (famA 2).ncard = (famB 1).ncard := ncard_famA_succ 1
  have b2 : (famB 2).ncard = (famA 1).ncard + (famC 1).ncard := ncard_famB_succ 1
  have c2 : (famC 2).ncard = (famA 1).ncard := ncard_famC_succ 1
  have w2 : wordCount 3 = (famA 2).ncard + (famB 2).ncard := wordCount_succ 2
  have a3 : (famA 3).ncard = (famB 2).ncard := ncard_famA_succ 2
  have b3 : (famB 3).ncard = (famA 2).ncard + (famC 2).ncard := ncard_famB_succ 2
  have c3 : (famC 3).ncard = (famA 2).ncard := ncard_famC_succ 2
  have w3 : wordCount 4 = (famA 3).ncard + (famB 3).ncard := wordCount_succ 3
  have a4 : (famA 4).ncard = (famB 3).ncard := ncard_famA_succ 3
  have b4 : (famB 4).ncard = (famA 3).ncard + (famC 3).ncard := ncard_famB_succ 3
  have c4 : (famC 4).ncard = (famA 3).ncard := ncard_famC_succ 3
  have w4 : wordCount 5 = (famA 4).ncard + (famB 4).ncard := wordCount_succ 4
  have a5 : (famA 5).ncard = (famB 4).ncard := ncard_famA_succ 4
  have b5 : (famB 5).ncard = (famA 4).ncard + (famC 4).ncard := ncard_famB_succ 4
  have c5 : (famC 5).ncard = (famA 4).ncard := ncard_famC_succ 4
  have w5 : wordCount 6 = (famA 5).ncard + (famB 5).ncard := wordCount_succ 5
  have a6 : (famA 6).ncard = (famB 5).ncard := ncard_famA_succ 5
  have b6 : (famB 6).ncard = (famA 5).ncard + (famC 5).ncard := ncard_famB_succ 5
  have c6 : (famC 6).ncard = (famA 5).ncard := ncard_famC_succ 5
  have w6 : wordCount 7 = (famA 6).ncard + (famB 6).ncard := wordCount_succ 6
  have a7 : (famA 7).ncard = (famB 6).ncard := ncard_famA_succ 6
  have b7 : (famB 7).ncard = (famA 6).ncard + (famC 6).ncard := ncard_famB_succ 6
  have c7 : (famC 7).ncard = (famA 6).ncard := ncard_famC_succ 6
  omega

theorem wordCount_rec' (m : ℕ) (hm : 4 ≤ m) :
    wordCount m = wordCount (m - 2) + wordCount (m - 3) := by
  obtain ⟨k, rfl⟩ : ∃ k, m = k + 4 := ⟨m - 4, by omega⟩
  have := wordCount_rec k
  rw [show k + 4 - 2 = k + 2 by omega, show k + 4 - 3 = k + 1 by omega]
  exact this

theorem wordCount_le (m : ℕ) : (wordCount m : ℝ) ≤ 2 * (4 / 3 : ℝ) ^ m := by
  induction m using Nat.strong_induction_on with
  | _ m ih =>
    by_cases hm : m < 4
    · have hv := wordCount_values
      interval_cases m <;> simp only [hv.1, hv.2.1, hv.2.2.1, hv.2.2.2.1] <;> norm_num
    · obtain ⟨k, rfl⟩ : ∃ k, m = k + 4 := ⟨m - 4, by omega⟩
      have h2 := ih (k + 2) (by omega)
      have h1 := ih (k + 1) (by omega)
      rw [wordCount_rec k]
      push_cast
      have e2 : (4 / 3 : ℝ) ^ (k + 2) = (4 / 3) ^ (k + 1) * (4 / 3) := by ring
      have e4 : (4 / 3 : ℝ) ^ (k + 4) = (4 / 3) ^ (k + 1) * (64 / 27) := by ring
      have hp : (0 : ℝ) < (4 / 3) ^ (k + 1) := by positivity
      rw [e2] at h2
      rw [e4]
      nlinarith

theorem wordCountLaw_holds : wordCountLaw :=
  ⟨wordCount_values, wordCount_rec', wordCount_le⟩

/-! ## Section 7: residue pinning -/

/-- The parity pattern of the letter word `L`: `1 0^{v-1}` for each letter `v`. -/
def patOf : List ℕ → ℕ → ℕ
  | [], _ => 0
  | v :: r, i => if i = 0 then 1 else if i < v then 0 else patOf r (i - v)

/-- The first `k` internal letters from the odd point `a`. -/
noncomputable def letters (x₀ a k : ℕ) : List ℕ :=
  (List.range k).map fun t => vexp (synSeq x₀ (a + t))

theorem letters_succ (x₀ a k : ℕ) :
    letters x₀ a (k + 1) = vexp (synSeq x₀ a) :: letters x₀ (a + 1) k := by
  simp only [letters, List.range_succ_eq_map, List.map_cons, List.map_map]
  congr 1
  apply List.map_congr_left
  intro t _
  simp only [Function.comp]
  congr 2
  omega

theorem parity_pattern {x₀ : ℕ} (hx : 0 < x₀) :
    ∀ (k a i : ℕ), i < (letters x₀ a k).sum →
      collatzT^[i] (synSeq x₀ a) % 2 = patOf (letters x₀ a k) i := by
  intro k
  induction k with
  | zero => intro a i hi; simp [letters] at hi
  | succ k ih =>
    intro a i hi
    rw [letters_succ] at hi ⊢
    simp only [List.sum_cons] at hi
    have hodd := synSeq_odd hx a
    have hv := vexp_pos hodd
    simp only [patOf]
    by_cases h0 : i = 0
    · subst h0
      simpa using hodd
    · by_cases hlt : i < vexp (synSeq x₀ a)
      · simp only [h0, hlt, ↓reduceIte]
        rw [iter_odd_eq hodd (by omega) hlt.le]
        obtain ⟨d, hd⟩ : ∃ d, vexp (synSeq x₀ a) - i = d + 1 :=
          ⟨vexp (synSeq x₀ a) - i - 1, by omega⟩
        rw [hd, pow_succ]
        have : 2 ^ d * 2 * syracuse (synSeq x₀ a) = 2 * (2 ^ d * syracuse (synSeq x₀ a)) := by ring
        omega
      · simp only [h0, hlt, ↓reduceIte]
        have h1 : collatzT^[vexp (synSeq x₀ a)] (synSeq x₀ a) = synSeq x₀ (a + 1) := by
          rw [iter_odd_eq hodd hv le_rfl, synSeq_succ hx]
          simp
        have h2 : collatzT^[i] (synSeq x₀ a) =
            collatzT^[i - vexp (synSeq x₀ a)] (synSeq x₀ (a + 1)) := by
          rw [← h1, ← Function.iterate_add_apply, show i - vexp (synSeq x₀ a) +
            vexp (synSeq x₀ a) = i by omega]
        rw [h2]
        exact ih (a + 1) _ (by omega)

theorem take_runWord {x₀ j a k : ℕ} (hk : k ≤ dwell x₀ j a - 1) :
    (runWord x₀ j a).take k = letters x₀ a k := by
  unfold runWord internalWord letters
  rw [← List.map_take, List.take_range, Nat.min_eq_left hk]

theorem pin_of_letters {x₀ x₁ : ℕ} (h₀ : 0 < x₀) (h₁ : 0 < x₁) (a b k : ℕ)
    (h : letters x₀ a k = letters x₁ b k) :
    synSeq x₀ a ≡ synSeq x₁ b [MOD 2 ^ (letters x₀ a k).sum] := by
  rw [lemmaT_iff]
  intro i
  have e0 := parity_pattern h₀ k a i i.2
  have e1 := parity_pattern h₁ k b i (by rw [← h]; exact i.2)
  simp only [parityVec]
  have key : ∀ n, patOf (letters x₀ a k) n = patOf (letters x₁ b k) n := by
    intro n; rw [h]
  rw [e0, e1, key]

theorem prefixPin_holds : prefixPin := by
  intro x₀ x₁ h₀ h₁ j hj a b ha hb k hk0 hk1 hpre
  rw [take_runWord hk0, take_runWord hk1] at hpre
  rw [take_runWord hk0]
  exact pin_of_letters h₀.1 h₁.1 a b k hpre

/-! ## Section 8: the run-count law -/

theorem take_adm {w : List ℕ} (h : AdmWord w) (n : ℕ) : AdmWord (w.take n) :=
  ⟨fun v hv => h.1 v (List.mem_of_mem_take hv),
    fun hin => h.2.1 (hin.trans (List.take_prefix n w).isInfix),
    fun hin => h.2.2 (hin.trans (List.take_prefix n w).isInfix)⟩

theorem adm_sum_ge {u : List ℕ} (h : AdmWord u) : u.length + u.length / 2 ≤ u.sum := by
  have h1 := count_one_le _ _ rfl h.1 h.2.1
  have h2 := sum_eq_of_letters _ h.1
  omega

theorem ncard_le_of_modEq (j E : ℕ) (Y : Set ℕ) (hY : Y ⊆ block j)
    (hmod : ∀ y ∈ Y, ∀ y' ∈ Y, y ≡ y' [MOD 2 ^ E]) : Y.ncard ≤ 2 ^ (j - E) := by
  by_cases hE : j < E
  · have hsub : Y.Subsingleton := by
      intro y hy y' hy'
      have hM : 2 ^ (j + 1) ≤ 2 ^ E := Nat.pow_le_pow_right (by norm_num) hE
      have h1 := (mem_block.mp (hY hy)).2
      have h2 := (mem_block.mp (hY hy')).2
      exact Nat.ModEq.eq_of_lt_of_lt (hmod y hy y' hy') (by omega) (by omega)
    have := (Set.ncard_le_one (Set.Finite.subset (Set.finite_Ico _ _) hY)).mpr hsub
    rw [Nat.sub_eq_zero_of_le hE.le]
    simpa using this
  · push Not at hE
    have hdvd : 2 ^ E ∣ 2 ^ j := pow_dvd_pow 2 hE
    have hdvd1 : 2 ^ E ∣ 2 ^ (j + 1) := pow_dvd_pow 2 (by omega)
    have hM : 0 < 2 ^ E := by positivity
    have hfin : (Finset.Ico (2 ^ j / 2 ^ E) (2 ^ (j + 1) / 2 ^ E) : Set ℕ).ncard
        = 2 ^ (j - E) := by
      rw [Set.ncard_coe_finset, Nat.card_Ico]
      have e1 : 2 ^ j / 2 ^ E = 2 ^ (j - E) := Nat.pow_div hE (by norm_num)
      have e2 : 2 ^ (j + 1) / 2 ^ E = 2 ^ (j + 1 - E) := Nat.pow_div (by omega) (by norm_num)
      rw [e1, e2, show j + 1 - E = (j - E) + 1 by omega, pow_succ]
      omega
    rw [← hfin]
    apply Set.ncard_le_ncard_of_injOn (fun y => y / 2 ^ E)
    · intro y hy
      have hb := mem_block.mp (hY hy)
      simp only [Finset.coe_Ico, Set.mem_Ico]
      constructor
      · exact Nat.div_le_div_right hb.1
      · obtain ⟨c, hc⟩ := hdvd1
        have : y / 2 ^ E < 2 ^ (j + 1) / 2 ^ E := by
          apply Nat.div_lt_div_of_lt_of_dvd ⟨c, hc⟩ hb.2
        exact this
    · intro y hy y' hy' hyy
      have hm := hmod y hy y' hy'
      have e1 := Nat.div_add_mod y (2 ^ E)
      have e2 := Nat.div_add_mod y' (2 ^ E)
      simp only at hyy
      have hm' : y % 2 ^ E = y' % 2 ^ E := hm
      rw [← e1, ← e2, hyy, hm']

theorem runsGE_finite {x₀ : ℕ} (h : DistinctOrbit x₀) (j L : ℕ) : (runsGE x₀ j L).Finite :=
  (finite_inBlock h j).subset fun _ ha => ha.1.1

theorem letters_adm {x₀ j a L : ℕ} (h : DistinctOrbit x₀) (hj : 2 ≤ j) (hL : 1 ≤ L)
    (ha : a ∈ runsGE x₀ j L) : AdmWord (letters x₀ a (L - 1)) ∧
      (letters x₀ a (L - 1)).length = L - 1 := by
  have hd : L ≤ dwell x₀ j a := ha.2
  rw [← take_runWord (x₀ := x₀) (j := j) (a := a) (k := L - 1) (by omega)]
  refine ⟨take_adm (runWord_adm h hj) _, ?_⟩
  rw [List.length_take, length_runWord]
  omega

theorem fiber_bound {x₀ : ℕ} (h : DistinctOrbit x₀) (j L : ℕ) (u : List ℕ) :
    {a | a ∈ runsGE x₀ j L ∧ letters x₀ a (L - 1) = u}.ncard ≤ 2 ^ (j - u.sum) := by
  set F : Set ℕ := {a | a ∈ runsGE x₀ j L ∧ letters x₀ a (L - 1) = u} with hF
  have hinj := synSeq_injective h
  rw [← Set.ncard_image_of_injective F hinj]
  apply ncard_le_of_modEq
  · rintro _ ⟨a, ha, rfl⟩
    exact ha.1.1.1
  · rintro _ ⟨a, ha, rfl⟩ _ ⟨b, hb, rfl⟩
    have := pin_of_letters h.1 h.1 a b (L - 1) (ha.2.trans hb.2.symm)
    rwa [ha.2] at this

theorem runCount_nat {x₀ : ℕ} (h : DistinctOrbit x₀) {j : ℕ} (hj : 2 ≤ j) {L : ℕ} (hL : 2 ≤ L) :
    (runsGE x₀ j L).ncard ≤ wordCount (L - 1) * 2 ^ (j - Emin L) := by
  have hR := runsGE_finite h j L
  classical
  rw [Set.ncard_eq_toFinset_card _ hR]
  have himg : hR.toFinset.image (fun a => letters x₀ a (L - 1)) ⊆
      (finite_adm (L - 1)).toFinset := by
    intro u hu
    obtain ⟨a, ha, rfl⟩ := Finset.mem_image.mp hu
    have := letters_adm h hj (by omega) (hR.mem_toFinset.mp ha)
    simpa [Set.Finite.mem_toFinset] using ⟨this.2, this.1⟩
  have hcard : (hR.toFinset.image (fun a => letters x₀ a (L - 1))).card ≤ wordCount (L - 1) := by
    calc _ ≤ (finite_adm (L - 1)).toFinset.card := Finset.card_le_card himg
      _ = wordCount (L - 1) := by
        unfold wordCount
        rw [Set.ncard_eq_toFinset_card _ (finite_adm (L - 1))]
  have key := Finset.card_le_mul_card_image (f := fun a => letters x₀ a (L - 1))
    hR.toFinset (2 ^ (j - Emin L)) (by
      intro u hu
      obtain ⟨a, ha, rfl⟩ := Finset.mem_image.mp hu
      have hadm := letters_adm h hj (by omega) (hR.mem_toFinset.mp ha)
      have hsum := adm_sum_ge hadm.1
      rw [hadm.2] at hsum
      have hfb := fiber_bound h j L (letters x₀ a (L - 1))
      have hcs : (hR.toFinset.filter fun x => letters x₀ x (L - 1) = letters x₀ a (L - 1)).card =
          {b | b ∈ runsGE x₀ j L ∧ letters x₀ b (L - 1) = letters x₀ a (L - 1)}.ncard := by
        rw [← Set.ncard_coe_finset]
        congr 1
        ext b
        simp [Set.Finite.mem_toFinset]
      rw [hcs]
      refine hfb.trans (Nat.pow_le_pow_right (by norm_num) ?_)
      unfold Emin
      omega)
  calc hR.toFinset.card ≤ 2 ^ (j - Emin L) * (hR.toFinset.image fun a => letters x₀ a (L - 1)).card :=
        key
    _ ≤ 2 ^ (j - Emin L) * wordCount (L - 1) := Nat.mul_le_mul_left _ hcard
    _ = wordCount (L - 1) * 2 ^ (j - Emin L) := by ring

theorem pow_sub_le_max (j E : ℕ) :
    (((2 : ℕ) ^ (j - E) : ℕ) : ℝ) ≤ max 1 ((2 : ℝ) ^ ((j : ℤ) + 1 - (E : ℤ))) := by
  by_cases hE : E ≤ j
  · apply le_trans _ (le_max_right _ _)
    have : (((2 : ℕ) ^ (j - E) : ℕ) : ℝ) = (2 : ℝ) ^ (((j - E : ℕ) : ℤ)) := by
      push_cast
      rw [zpow_natCast]
    rw [this]
    apply zpow_le_zpow_right₀ (by norm_num)
    omega
  · rw [Nat.sub_eq_zero_of_le (by omega)]
    simp

theorem runCountLaw_holds : runCountLaw := by
  intro x₀ h j hj L hL
  refine ⟨runsGE_finite h j L, ?_⟩
  have h1 := runCount_nat h hj hL
  have h2 : ((runsGE x₀ j L).ncard : ℝ) ≤ (wordCount (L - 1) : ℝ) * (((2 : ℕ) ^ (j - Emin L) : ℕ) : ℝ) := by
    exact_mod_cast h1
  refine h2.trans ?_
  exact mul_le_mul_of_nonneg_left (pow_sub_le_max j (Emin L)) (by positivity)

/-! ## Section 9: part (d), real-analytic ingredients -/

theorem sqrt2_sq : (√2 : ℝ) ^ 2 = 2 := Real.sq_sqrt (by norm_num)

theorem two_rpow_five_half : (2 : ℝ) ^ ((5 : ℝ) / 2) = 4 * √2 := by
  have : (5 : ℝ) / 2 = 2 + 1 / 2 := by norm_num
  rw [this, Real.rpow_add (by norm_num), ← Real.sqrt_eq_rpow]
  norm_num

theorem two_rpow_j_add (j : ℕ) : (2 : ℝ) ^ ((j : ℝ) + 5 / 2) = 2 ^ j * (4 * √2) := by
  rw [Real.rpow_add (by norm_num), Real.rpow_natCast, two_rpow_five_half]

theorem ratio_cert : (4 / 3 : ℝ) * (2 : ℝ) ^ (-(3 / 2 : ℝ)) = √2 / 3 := by
  have h1 : (2 : ℝ) ^ (3 / 2 : ℝ) = 2 * √2 := by
    have : (3 / 2 : ℝ) = 1 + 1 / 2 := by norm_num
    rw [this, Real.rpow_add (by norm_num), ← Real.sqrt_eq_rpow]
    norm_num
  rw [Real.rpow_neg (by norm_num), h1]
  have hs : (0 : ℝ) < √2 := Real.sqrt_pos.mpr (by norm_num)
  have h2 : √2 * √2 = 2 := Real.mul_self_sqrt (by norm_num)
  field_simp
  nlinarith

theorem q_sq : (√2 / 3 : ℝ) ^ 2 = 2 / 9 := by
  rw [div_pow, sqrt2_sq]
  norm_num

theorem q_lt_half : (√2 / 3 : ℝ) < 1 / 2 := by
  have hs : (0 : ℝ) ≤ √2 := Real.sqrt_nonneg _
  nlinarith [sqrt2_sq]

theorem q_pos : (0 : ℝ) < √2 / 3 := by
  have := Real.sqrt_pos.mpr (show (0 : ℝ) < 2 by norm_num)
  positivity

/-- the real geometric estimate behind (d): with `m = L - 1` and `E = m + m/2`. -/
theorem geom_estimate (m : ℕ) :
    (4 / 3 : ℝ) ^ m * ((2 : ℝ) ^ (m + m / 2))⁻¹ ≤ √2 * (√2 / 3) ^ m := by
  have hs : (1 : ℝ) ≤ √2 := by
    rw [show (1 : ℝ) = √1 by simp]
    exact Real.sqrt_le_sqrt (by norm_num)
  obtain ⟨k, rfl | rfl⟩ := Nat.even_or_odd' m
  · have e1 : (4 / 3 : ℝ) ^ (2 * k) * ((2 : ℝ) ^ (2 * k + 2 * k / 2))⁻¹ = (2 / 9) ^ k := by
      rw [show 2 * k + 2 * k / 2 = 3 * k by omega, pow_mul, pow_mul, ← inv_pow, ← mul_pow]
      norm_num
    have e2 : (√2 / 3 : ℝ) ^ (2 * k) = (2 / 9) ^ k := by
      rw [pow_mul, q_sq]
    rw [e1, e2]
    have : (0 : ℝ) ≤ (2 / 9) ^ k := by positivity
    nlinarith
  · have e1 : (4 / 3 : ℝ) ^ (2 * k + 1) * ((2 : ℝ) ^ (2 * k + 1 + (2 * k + 1) / 2))⁻¹ =
        2 / 3 * (2 / 9) ^ k := by
      rw [show 2 * k + 1 + (2 * k + 1) / 2 = 3 * k + 1 by omega, pow_succ, pow_succ, pow_mul,
        pow_mul]
      have : ((4 / 3 : ℝ) ^ 2) ^ k * (4 / 3) * (((2 : ℝ) ^ 3) ^ k * 2)⁻¹ =
          (((4 / 3 : ℝ) ^ 2) * ((2 : ℝ) ^ 3)⁻¹) ^ k * ((4 / 3) * 2⁻¹) := by
        rw [mul_pow, inv_pow, mul_inv]
        ring
      rw [this]
      have h3 : ((4 / 3 : ℝ) ^ 2) * ((2 : ℝ) ^ 3)⁻¹ = 2 / 9 := by norm_num
      rw [h3]
      norm_num
      ring
    have e2 : √2 * (√2 / 3 : ℝ) ^ (2 * k + 1) = 2 / 3 * (2 / 9) ^ k := by
      rw [pow_succ, pow_mul, q_sq]
      have h2 : √2 * √2 = 2 := Real.mul_self_sqrt (by norm_num)
      calc √2 * ((2 / 9) ^ k * (√2 / 3)) = (√2 * √2) / 3 * (2 / 9) ^ k := by ring
        _ = 2 / 3 * (2 / 9) ^ k := by rw [h2]
    rw [e1, e2]

theorem runsGE_one_le {x₀ : ℕ} (h : DistinctOrbit x₀) (j : ℕ) :
    (runsGE x₀ j 1).ncard ≤ 2 ^ (j - 1) := by
  have hinj := synSeq_injective h
  rw [← Set.ncard_image_of_injective _ hinj]
  apply ncard_le_of_modEq
  · rintro _ ⟨a, ha, rfl⟩
    exact ha.1.1
  · rintro _ ⟨a, _, rfl⟩ _ ⟨b, _, rfl⟩
    have h1 := synSeq_odd h.1 a
    have h2 := synSeq_odd h.1 b
    show synSeq x₀ a % 2 ^ 1 = synSeq x₀ b % 2 ^ 1
    omega

theorem runCount_bound {x₀ : ℕ} (h : DistinctOrbit x₀) {j : ℕ} (hj : 2 ≤ j) {L : ℕ}
    (hL : 1 ≤ L) (hE : Emin L ≤ j + 1) :
    ((runsGE x₀ j L).ncard : ℝ) ≤ (2 : ℝ) ^ ((j : ℝ) + 5 / 2) * (√2 / 3) ^ (L - 1) := by
  rw [two_rpow_j_add]
  have hs : (1 : ℝ) ≤ √2 := by
    rw [show (1 : ℝ) = √1 by simp]
    exact Real.sqrt_le_sqrt (by norm_num)
  have hqp : (0 : ℝ) < (√2 / 3) ^ (L - 1) := pow_pos q_pos _
  have hP : (0 : ℝ) < 2 ^ j := by positivity
  by_cases hL1 : L = 1
  · subst hL1
    have h1 := runsGE_one_le h j
    have h2 : ((runsGE x₀ j 1).ncard : ℝ) ≤ ((2 ^ (j - 1) : ℕ) : ℝ) := by exact_mod_cast h1
    refine h2.trans ?_
    have h3 : ((2 ^ (j - 1) : ℕ) : ℝ) ≤ 2 ^ j := by
      push_cast
      exact pow_le_pow_right₀ (by norm_num) (by omega)
    simp only [Nat.sub_self, pow_zero, mul_one]
    nlinarith
  · have hL2 : 2 ≤ L := by omega
    obtain ⟨_, hlaw⟩ := runCountLaw_holds x₀ h j hj L hL2
    set m := L - 1 with hm
    set E := Emin L with hEdef
    have hEm : E = m + m / 2 := by simp only [hEdef, Emin, hm]
    obtain ⟨t, ht⟩ : ∃ t, t = j + 1 - E := ⟨_, rfl⟩
    have hz : (2 : ℝ) ^ ((j : ℤ) + 1 - (E : ℤ)) = 2 ^ t := by
      rw [show ((j : ℤ) + 1 - (E : ℤ)) = (t : ℤ) by omega, zpow_natCast]
    rw [hz, max_eq_right (one_le_pow₀ (by norm_num))] at hlaw
    have hW := wordCount_le m
    have h2t : (0 : ℝ) < 2 ^ t := by positivity
    have step1 : ((runsGE x₀ j L).ncard : ℝ) ≤ 2 * (4 / 3 : ℝ) ^ m * 2 ^ t :=
      hlaw.trans (mul_le_mul_of_nonneg_right hW h2t.le)
    refine step1.trans ?_
    have htE : (2 : ℝ) ^ t = 2 ^ (j + 1) * ((2 : ℝ) ^ E)⁻¹ := by
      rw [eq_mul_inv_iff_mul_eq₀ (by positivity), ← pow_add]
      congr 1
      omega
    have hg := geom_estimate m
    rw [← hEm] at hg
    calc 2 * (4 / 3 : ℝ) ^ m * 2 ^ t
        = 4 * 2 ^ j * ((4 / 3 : ℝ) ^ m * ((2 : ℝ) ^ E)⁻¹) := by
          rw [htE, pow_succ]; ring
      _ ≤ 4 * 2 ^ j * (√2 * (√2 / 3) ^ m) := by
          apply mul_le_mul_of_nonneg_left hg (by positivity)
      _ = 2 ^ j * (4 * √2) * (√2 / 3) ^ m := by ring

theorem sum_eq_sum_card (S : Finset ℕ) (d : ℕ → ℕ) (M : ℕ) (hd : ∀ a ∈ S, d a ≤ M) :
    ∑ a ∈ S, d a = ∑ k ∈ Finset.Ioc 0 M, (S.filter fun a => k ≤ d a).card := by
  have h1 : ∀ a ∈ S, d a = ∑ k ∈ Finset.Ioc 0 M, if k ≤ d a then 1 else 0 := by
    intro a ha
    rw [Finset.sum_boole]
    have : (Finset.Ioc 0 M).filter (fun k => k ≤ d a) = Finset.Ioc 0 (d a) := by
      ext k
      simp only [Finset.mem_filter, Finset.mem_Ioc]
      have := hd a ha
      omega
    rw [this, Nat.card_Ioc]
    simp
  calc ∑ a ∈ S, d a = ∑ a ∈ S, ∑ k ∈ Finset.Ioc 0 M, if k ≤ d a then 1 else 0 :=
        Finset.sum_congr rfl h1
    _ = ∑ k ∈ Finset.Ioc 0 M, ∑ a ∈ S, if k ≤ d a then 1 else 0 := Finset.sum_comm
    _ = ∑ k ∈ Finset.Ioc 0 M, (S.filter fun a => k ≤ d a).card := by
        apply Finset.sum_congr rfl
        intro k _
        rw [Finset.sum_boole, Nat.cast_id]

theorem geom_tail (q : ℝ) (hq0 : 0 ≤ q) (hq : q ≤ 1 / 2) (L : ℕ) (hL : 1 ≤ L) :
    ∀ M, L ≤ M → ∑ k ∈ Finset.Ioc L M, q ^ (k - 1) ≤ q ^ (L - 1) - q ^ (M - 1) := by
  intro M hLM
  induction M, hLM using Nat.le_induction with
  | base => simp
  | succ M hM ih =>
    rw [Finset.sum_Ioc_succ_top hM]
    obtain ⟨M', rfl⟩ : ∃ M', M = M' + 1 := ⟨M - 1, by omega⟩
    simp only [Nat.add_sub_cancel] at ih ⊢
    have h1 : q ^ (M' + 1) = q ^ M' * q := pow_succ _ _
    have h2 : 0 ≤ q ^ M' := pow_nonneg hq0 _
    nlinarith

theorem Lstar_spec (j : ℕ) :
    j + 1 ≤ Emin (Lstar j) ∧ ∀ L, L < Lstar j → Emin L < j + 1 := by
  have hne : {L | j + 1 ≤ Emin L}.Nonempty := ⟨j + 2, by show j + 1 ≤ Emin (j + 2); unfold Emin; omega⟩
  refine ⟨Nat.sInf_mem hne, fun L hL => ?_⟩
  by_contra hc
  exact absurd (Nat.sInf_le (show L ∈ {L | j + 1 ≤ Emin L} from not_lt.mp hc)) (not_le.mpr hL)

theorem delta_eq (L₀ : ℕ) : delta L₀ = 4 * √2 * ((L₀ : ℝ) + 1) * (√2 / 3) ^ (L₀ - 1) := by
  unfold delta
  rw [two_rpow_five_half]

theorem mass_bound {x₀ : ℕ} (h : DistinctOrbit x₀) {j : ℕ} (hj : 2 ≤ j) {L₀ : ℕ}
    (hL₀ : 1 ≤ L₀) :
    {a | IsRunEntry x₀ j a ∧ L₀ ≤ dwell x₀ j a ∧ dwell x₀ j a < Lstar j}.Finite ∧
    (∑ᶠ a ∈ {a | IsRunEntry x₀ j a ∧ L₀ ≤ dwell x₀ j a ∧ dwell x₀ j a < Lstar j},
        (dwell x₀ j a : ℝ)) / 2 ^ j ≤ delta L₀ := by
  have hfin : {a | IsRunEntry x₀ j a ∧ L₀ ≤ dwell x₀ j a ∧ dwell x₀ j a < Lstar j}.Finite :=
    (runsGE_finite h j L₀).subset fun a ha => ⟨ha.1, ha.2.1⟩
  refine ⟨hfin, ?_⟩
  rw [finsum_mem_eq_finite_toFinset_sum _ hfin]
  have hq0 := q_pos
  have hs1 : (1 : ℝ) ≤ √2 := by
    rw [show (1 : ℝ) = √1 by simp]
    exact Real.sqrt_le_sqrt (by norm_num)
  have hP : (0 : ℝ) < 2 ^ j := by positivity
  have hdpos : 0 ≤ delta L₀ := by
    rw [delta_eq]
    have : (0 : ℝ) < (√2 / 3) ^ (L₀ - 1) := pow_pos hq0 _
    positivity
  set S := hfin.toFinset with hS
  by_cases hSe : S = ∅
  · rw [hSe]
    simpa using hdpos
  obtain ⟨a₀, ha₀⟩ := Finset.nonempty_iff_ne_empty.mpr hSe
  have hmem : ∀ a, a ∈ S ↔ IsRunEntry x₀ j a ∧ L₀ ≤ dwell x₀ j a ∧ dwell x₀ j a < Lstar j := by
    intro a
    rw [hS, Set.Finite.mem_toFinset]
    rfl
  have ha₀' := (hmem a₀).mp ha₀
  set M := Lstar j - 1 with hM
  have hL0M : L₀ ≤ M := by omega
  have hdM : ∀ a ∈ S, dwell x₀ j a ≤ M := by
    intro a ha
    have := ((hmem a).mp ha).2.2
    omega
  have hcast : (∑ a ∈ S, (dwell x₀ j a : ℝ)) =
      ∑ k ∈ Finset.Ioc 0 M, ((S.filter fun a => k ≤ dwell x₀ j a).card : ℝ) := by
    have := sum_eq_sum_card S (fun a => dwell x₀ j a) M hdM
    have := congrArg (Nat.cast : ℕ → ℝ) this
    push_cast at this
    exact this
  set C : ℝ := 2 ^ j * (4 * √2) with hC
  set q : ℝ := √2 / 3 with hq
  have hCpos : 0 ≤ C := by positivity
  have hN : ∀ k ∈ Finset.Ioc 0 M, ((S.filter fun a => k ≤ dwell x₀ j a).card : ℝ) ≤
      C * q ^ (max k L₀ - 1) := by
    intro k hk
    rw [Finset.mem_Ioc] at hk
    have hK : max k L₀ ≤ M := max_le hk.2 hL0M
    have hK1 : 1 ≤ max k L₀ := le_max_of_le_left hk.1
    have hKl : max k L₀ < Lstar j := by omega
    have hE := (Lstar_spec j).2 _ hKl
    have hsub : ((S.filter fun a => k ≤ dwell x₀ j a : Finset ℕ) : Set ℕ) ⊆
        runsGE x₀ j (max k L₀) := by
      intro a ha
      simp only [Finset.coe_filter] at ha
      have := (hmem a).mp ha.1
      exact ⟨this.1, max_le ha.2 this.2.1⟩
    have hc : (S.filter fun a => k ≤ dwell x₀ j a).card ≤ (runsGE x₀ j (max k L₀)).ncard := by
      rw [← Set.ncard_coe_finset]
      exact Set.ncard_le_ncard hsub (runsGE_finite h j _)
    have hb := runCount_bound h hj hK1 (by omega : Emin (max k L₀) ≤ j + 1)
    rw [two_rpow_j_add] at hb
    have hc' : ((S.filter fun a => k ≤ dwell x₀ j a).card : ℝ) ≤
        ((runsGE x₀ j (max k L₀)).ncard : ℝ) := by exact_mod_cast hc
    exact hc'.trans hb
  have hgeom := geom_tail q hq0.le (by rw [hq]; exact q_lt_half.le) L₀ hL₀ M hL0M
  have hsplit := Finset.sum_Ioc_consecutive (fun k => C * q ^ (max k L₀ - 1)) (Nat.zero_le L₀) hL0M
  have hfirst : ∑ k ∈ Finset.Ioc 0 L₀, C * q ^ (max k L₀ - 1) = L₀ * (C * q ^ (L₀ - 1)) := by
    rw [Finset.sum_congr rfl (fun k hk => by rw [max_eq_right (Finset.mem_Ioc.mp hk).2])]
    simp
  have hsecond : ∑ k ∈ Finset.Ioc L₀ M, C * q ^ (max k L₀ - 1) =
      C * ∑ k ∈ Finset.Ioc L₀ M, q ^ (k - 1) := by
    rw [Finset.mul_sum]
    apply Finset.sum_congr rfl
    intro k hk
    rw [max_eq_left (Finset.mem_Ioc.mp hk).1.le]
  have hqM : 0 ≤ q ^ (M - 1) := pow_nonneg hq0.le _
  have htot : (∑ a ∈ S, (dwell x₀ j a : ℝ)) ≤ C * q ^ (L₀ - 1) * ((L₀ : ℝ) + 1) := by
    rw [hcast]
    calc _ ≤ ∑ k ∈ Finset.Ioc 0 M, C * q ^ (max k L₀ - 1) := Finset.sum_le_sum hN
      _ = L₀ * (C * q ^ (L₀ - 1)) + C * ∑ k ∈ Finset.Ioc L₀ M, q ^ (k - 1) := by
          rw [← hsplit, hfirst, hsecond]
      _ ≤ L₀ * (C * q ^ (L₀ - 1)) + C * q ^ (L₀ - 1) := by
          have hg2 : ∑ k ∈ Finset.Ioc L₀ M, q ^ (k - 1) ≤ q ^ (L₀ - 1) := by linarith
          have := mul_le_mul_of_nonneg_left hg2 hCpos
          linarith
      _ = C * q ^ (L₀ - 1) * ((L₀ : ℝ) + 1) := by ring
  rw [div_le_iff₀ hP, delta_eq]
  refine htot.trans (le_of_eq ?_)
  rw [hC, hq]
  ring

theorem delta_ten : delta 10 < 8 / 100 := by
  rw [delta_eq]
  have h : (√2 : ℝ) ^ 10 = 32 := by
    rw [show (10 : ℕ) = 2 * 5 from rfl, pow_mul, sqrt2_sq]; norm_num
  have e : 4 * √2 * (((10 : ℕ) : ℝ) + 1) * (√2 / 3) ^ (10 - 1) = 44 * √2 ^ 10 / 3 ^ 9 := by
    rw [div_pow]; push_cast; field_simp; ring
  rw [e, h]; norm_num

theorem delta_fifteen : delta 15 < 1 / 400 := by
  rw [delta_eq]
  have h : (√2 : ℝ) ^ 14 = 128 := by
    rw [show (14 : ℕ) = 2 * 7 from rfl, pow_mul, sqrt2_sq]; norm_num
  have hs : (√2 : ℝ) < 1415 / 1000 := by
    have := Real.sqrt_nonneg (2 : ℝ)
    nlinarith [sqrt2_sq]
  have e : 4 * √2 * (((15 : ℕ) : ℝ) + 1) * (√2 / 3) ^ (15 - 1) = 64 * √2 * √2 ^ 14 / 3 ^ 14 := by
    rw [div_pow]; push_cast; field_simp; ring
  rw [e, h]
  nlinarith

theorem delta_twenty : delta 20 < 1 / 10000 := by
  rw [delta_eq]
  have h : (√2 : ℝ) ^ 20 = 1024 := by
    rw [show (20 : ℕ) = 2 * 10 from rfl, pow_mul, sqrt2_sq]; norm_num
  have e : 4 * √2 * (((20 : ℕ) : ℝ) + 1) * (√2 / 3) ^ (20 - 1) = 84 * √2 ^ 20 / 3 ^ 19 := by
    rw [div_pow]; push_cast; field_simp; ring
  rw [e, h]; norm_num

theorem delta_pos (L₀ : ℕ) : 0 < delta L₀ := by
  rw [delta_eq]
  have := Real.sqrt_pos.mpr (show (0 : ℝ) < 2 by norm_num)
  have := pow_pos q_pos (L₀ - 1)
  positivity

theorem dwellSuppression_holds : dwellSuppression := by
  refine ⟨?_, ⟨ratio_cert, q_sq, by norm_num⟩, ?_, ⟨delta_ten, delta_fifteen, delta_twenty⟩, ?_⟩
  · intro x₀ h j hj L hL hE
    exact runCount_bound h hj hL hE
  · intro x₀ h j hj L₀ hL₀
    exact mass_bound h hj hL₀
  · intro L₀ _ hs
    have := (summable_const_iff (β := ℕ) (G := ℝ) (a := delta L₀)).mp hs
    exact (delta_pos L₀).ne' this

/-! ## Section 10: part (e), hover count cap -/

theorem Lstar_ge_two (j : ℕ) : 2 ≤ Lstar j := by
  have := (Lstar_spec j).1
  unfold Emin at this
  omega

theorem hover_eq {x₀ : ℕ} (h : DistinctOrbit x₀) {j : ℕ} (hj : 2 ≤ j) {a b : ℕ}
    (ha : a ∈ runsGE x₀ j (Lstar j)) (hb : b ∈ runsGE x₀ j (Lstar j))
    (hl : letters x₀ a (Lstar j - 1) = letters x₀ b (Lstar j - 1)) :
    synSeq x₀ a = synSeq x₀ b := by
  have hL := Lstar_ge_two j
  have hmod := pin_of_letters h.1 h.1 a b (Lstar j - 1) hl
  have hadm := letters_adm h hj (by omega) ha
  have hsum := adm_sum_ge hadm.1
  rw [hadm.2] at hsum
  have hspec := (Lstar_spec j).1
  unfold Emin at hspec
  have hE : 2 ^ (j + 1) ≤ 2 ^ (letters x₀ a (Lstar j - 1)).sum :=
    Nat.pow_le_pow_right (by norm_num) (by omega)
  have h1 := (mem_block.mp ha.1.1).2
  have h2 := (mem_block.mp hb.1.1).2
  exact Nat.ModEq.eq_of_lt_of_lt hmod (by omega) (by
    have : synSeq x₀ b ≡ synSeq x₀ a [MOD 2 ^ (letters x₀ a (Lstar j - 1)).sum] := hmod.symm
    omega)

theorem hover_count {x₀ : ℕ} (h : DistinctOrbit x₀) {j : ℕ} (hj : 2 ≤ j) :
    (runsGE x₀ j (Lstar j)).ncard ≤ wordCount (Lstar j - 1) := by
  have hL := Lstar_ge_two j
  unfold wordCount
  refine Set.ncard_le_ncard_of_injOn (fun a => letters x₀ a (Lstar j - 1)) ?_ ?_ (finite_adm _)
  · intro a ha
    have := letters_adm h hj (by omega) ha
    exact ⟨this.2, this.1⟩
  · intro a ha b hb hab
    exact synSeq_injective h (hover_eq h hj ha hb hab)

theorem two_pow_79_lt : (2 : ℕ) ^ 79 < 3 ^ 50 := by norm_num

theorem rpow_base_lt : (4 / 3 : ℝ) ^ (2 / 3 : ℝ) < (2 : ℝ) ^ (7 / 25 : ℝ) := by
  have h1 : ((4 / 3 : ℝ) ^ (2 / 3 : ℝ)) ^ 75 = (4 / 3 : ℝ) ^ 50 := by
    rw [← Real.rpow_natCast, ← Real.rpow_mul (by norm_num)]
    rw [show (2 / 3 : ℝ) * ((75 : ℕ) : ℝ) = ((50 : ℕ) : ℝ) by norm_num, Real.rpow_natCast]
  have h2 : ((2 : ℝ) ^ (7 / 25 : ℝ)) ^ 75 = (2 : ℝ) ^ 21 := by
    rw [← Real.rpow_natCast, ← Real.rpow_mul (by norm_num)]
    rw [show (7 / 25 : ℝ) * ((75 : ℕ) : ℝ) = ((21 : ℕ) : ℝ) by norm_num, Real.rpow_natCast]
  have h3 : ((4 / 3 : ℝ) ^ (2 / 3 : ℝ)) ^ 75 < ((2 : ℝ) ^ (7 / 25 : ℝ)) ^ 75 := by
    rw [h1, h2]; norm_num
  exact lt_of_pow_lt_pow_left₀ 75 (by positivity) h3

theorem wordCount_Lstar_lt (j : ℕ) :
    (wordCount (Lstar j - 1) : ℝ) < 6 * (2 : ℝ) ^ ((7 / 25 : ℝ) * ((j : ℝ) + 1)) := by
  have hL : Lstar j ≤ (2 * j + 3) / 3 + 2 := by
    apply Nat.sInf_le
    show j + 1 ≤ Emin ((2 * j + 3) / 3 + 2)
    unfold Emin
    omega
  have hm : ((Lstar j - 1 : ℕ) : ℝ) ≤ (2 / 3 : ℝ) * ((j : ℝ) + 1) + 2 := by
    have h3 : 3 * (Lstar j - 1) ≤ 2 * j + 6 := by omega
    have h4 : (3 : ℝ) * ((Lstar j - 1 : ℕ) : ℝ) ≤ 2 * j + 6 := by exact_mod_cast h3
    linarith
  have hW := wordCount_le (Lstar j - 1)
  have hz : (0 : ℝ) < (j : ℝ) + 1 := by positivity
  have hrpow : (4 / 3 : ℝ) ^ (Lstar j - 1) ≤ (4 / 3 : ℝ) ^ ((2 / 3 : ℝ) * ((j : ℝ) + 1) + 2) := by
    rw [← Real.rpow_natCast]
    exact Real.rpow_le_rpow_of_exponent_le (by norm_num) hm
  have e1 : (4 / 3 : ℝ) ^ ((2 / 3 : ℝ) * ((j : ℝ) + 1) + 2) =
      ((4 / 3 : ℝ) ^ (2 / 3 : ℝ)) ^ ((j : ℝ) + 1) * (16 / 9) := by
    rw [Real.rpow_add (by norm_num), Real.rpow_mul (by norm_num)]
    congr 1
    rw [show (2 : ℝ) = ((2 : ℕ) : ℝ) by norm_num, Real.rpow_natCast]
    norm_num
  have e2 : (2 : ℝ) ^ ((7 / 25 : ℝ) * ((j : ℝ) + 1)) = ((2 : ℝ) ^ (7 / 25 : ℝ)) ^ ((j : ℝ) + 1) := by
    rw [Real.rpow_mul (by norm_num)]
  have hlt : ((4 / 3 : ℝ) ^ (2 / 3 : ℝ)) ^ ((j : ℝ) + 1) < ((2 : ℝ) ^ (7 / 25 : ℝ)) ^ ((j : ℝ) + 1) :=
    Real.rpow_lt_rpow (by positivity) rpow_base_lt hz
  have hpos : (0 : ℝ) < ((4 / 3 : ℝ) ^ (2 / 3 : ℝ)) ^ ((j : ℝ) + 1) := by positivity
  rw [e2]
  rw [e1] at hrpow
  nlinarith

theorem rarity_identity (j : ℕ) :
    6 * (2 : ℝ) ^ ((7 / 25 : ℝ) * ((j : ℝ) + 1)) / 2 ^ j =
      6 * (2 : ℝ) ^ (7 / 25 : ℝ) * (2 : ℝ) ^ (-(18 / 25 : ℝ) * (j : ℝ)) := by
  have h1 : (2 : ℝ) ^ ((7 / 25 : ℝ) * ((j : ℝ) + 1)) =
      2 ^ (7 / 25 : ℝ) * 2 ^ ((7 / 25 : ℝ) * (j : ℝ)) := by
    rw [← Real.rpow_add (by norm_num)]
    congr 1
    ring
  have h2 : (2 : ℝ) ^ (-(18 / 25 : ℝ) * (j : ℝ)) = 2 ^ ((7 / 25 : ℝ) * (j : ℝ)) / 2 ^ (j : ℝ) := by
    rw [← Real.rpow_sub (by norm_num)]
    congr 1
    ring
  rw [h1, h2, Real.rpow_natCast]
  ring

theorem hoverCap_holds : hoverCap := by
  refine ⟨?_, ?_, fun j _ => wordCount_Lstar_lt j, rarity_identity, two_pow_79_lt⟩
  · intro x₀ h j hj a b ha hda hb hdb hpre
    have hL := Lstar_ge_two j
    rw [take_runWord (x₀ := x₀) (j := j) (a := a) (k := Lstar j - 1) (by omega),
      take_runWord (x₀ := x₀) (j := j) (a := b) (k := Lstar j - 1) (by omega)] at hpre
    exact hover_eq h hj ⟨ha, hda⟩ ⟨hb, hdb⟩ hpre
  · intro x₀ h j hj
    exact ⟨runsGE_finite h j _, hover_count h hj⟩

/-! ## Section 11: part (f), the real corridor step -/

theorem rblock_iff {j : ℕ} {x : ℝ} : x ∈ rblock j ↔ (2 : ℝ) ^ j ≤ x ∧ x < 2 * 2 ^ j := by
  simp [rblock, pow_succ, mul_comm]

theorem two_rpow_four_le {j : ℕ} (hj : 2 ≤ j) : (4 : ℝ) ≤ 2 ^ j := by
  calc (4 : ℝ) = 2 ^ 2 := by norm_num
    _ ≤ 2 ^ j := pow_le_pow_right₀ (by norm_num) hj

theorem letters_real {j : ℕ} (hj : 2 ≤ j) {x : ℝ} {v : ℕ} (hx : x ∈ rblock j)
    (hy : realStep v x ∈ rblock j) : v = 1 ∨ v = 2 := by
  have hP := two_rpow_four_le hj
  rw [rblock_iff] at hx hy
  unfold realStep at hy
  by_contra hne
  have hv : v = 0 ∨ 3 ≤ v := by omega
  rcases hv with rfl | hv
  · simp at hy
    nlinarith [hy.2, hx.1]
  · have h8 : (8 : ℝ) ≤ 2 ^ v := by
      calc (8 : ℝ) = 2 ^ 3 := by norm_num
        _ ≤ 2 ^ v := pow_le_pow_right₀ (by norm_num) hv
    have hpos : (0 : ℝ) < 2 ^ v := by positivity
    have h1 := (le_div_iff₀ hpos).mp hy.1
    nlinarith [hx.2]

theorem region_real {j : ℕ} (hj : 2 ≤ j) {x : ℝ} {v : ℕ} (hx : x ∈ rblock j)
    (hy : realStep v x ∈ rblock j) : x < cj j ↔ v = 1 := by
  have hP := two_rpow_four_le hj
  have hv := letters_real hj hx hy
  rw [rblock_iff] at hx hy
  unfold realStep at hy
  unfold cj
  have e : (2 : ℝ) ^ (j + 2) = 4 * 2 ^ j := by ring
  rw [e]
  rcases hv with rfl | rfl
  · simp only [pow_one] at hy
    have := hy.2
    constructor
    · intro _; rfl
    · intro _
      rw [lt_div_iff₀ (by norm_num)]
      linarith [(div_lt_iff₀ (by norm_num : (0 : ℝ) < 2)).mp this]
  · have h4 : (2 : ℝ) ^ 2 = 4 := by norm_num
    rw [h4] at hy
    have := hy.1
    have h5 := (le_div_iff₀ (by norm_num : (0 : ℝ) < 4)).mp this
    constructor
    · intro hlt
      rw [lt_div_iff₀ (by norm_num)] at hlt
      linarith
    · intro h2; omega

theorem logb_step {j : ℕ} {x : ℝ} {v : ℕ} (hx : x ∈ rblock j) (hj : 2 ≤ j) :
    logb 2 (realStep v x) = logb 2 x + (logb 2 3 - 1) + corr x - ((v : ℝ) - 1) + 0 := by
  have hP := two_rpow_four_le hj
  rw [rblock_iff] at hx
  have hxpos : 0 < x := by linarith [hx.1]
  have e : realStep v x = 3 * x * (1 + 1 / (3 * x)) / 2 ^ v := by
    unfold realStep
    field_simp
  have h1 : (0 : ℝ) < 1 + 1 / (3 * x) := by positivity
  rw [e, Real.logb_div (by positivity) (by positivity), Real.logb_mul (by positivity) h1.ne',
    Real.logb_mul (by norm_num) hxpos.ne', Real.logb_pow, Real.logb_self_eq_one (by norm_num)]
  unfold corr
  ring

theorem logb_two_pow (j : ℕ) : logb 2 ((2 : ℝ) ^ j) = j := by
  rw [Real.logb_pow, Real.logb_self_eq_one (by norm_num)]
  simp

theorem logb_rblock {j : ℕ} {y : ℝ} (hy : y ∈ rblock j) : 0 ≤ logb 2 y - j ∧ logb 2 y - j < 1 := by
  rw [rblock_iff] at hy
  have hypos : 0 < y := by
    have : (0 : ℝ) < 2 ^ j := by positivity
    linarith [hy.1]
  constructor
  · have := Real.logb_le_logb_of_le (b := 2) (by norm_num) (by positivity) hy.1
    rw [logb_two_pow] at this
    linarith
  · have h2 : y < (2 : ℝ) ^ (j + 1) := by rw [pow_succ]; linarith [hy.2]
    have := Real.logb_lt_logb (b := 2) (by norm_num) hypos h2
    rw [logb_two_pow] at this
    push_cast at this
    linarith

theorem circle_inner {j : ℕ} {x : ℝ} (hx : x ∈ rblock j) :
    logb 2 (1 + (2 : ℝ) ^ (-((j : ℝ) + (logb 2 x - j))) / 3) = corr x := by
  rw [rblock_iff] at hx
  have hxpos : 0 < x := by
    have : (0 : ℝ) < 2 ^ j := by positivity
    linarith [hx.1]
  have e : (2 : ℝ) ^ (-((j : ℝ) + (logb 2 x - j))) = x⁻¹ := by
    rw [show -((j : ℝ) + (logb 2 x - j)) = -logb 2 x by ring, Real.rpow_neg (by norm_num),
      Real.rpow_logb (by norm_num) (by norm_num) hxpos]
  rw [e]
  unfold corr
  congr 1
  field_simp

theorem corridorCoding_holds : corridorCoding := by
  intro j hj x v hx hy
  have hv := letters_real hj hx hy
  refine ⟨hv, region_real hj hx hy, ?_⟩
  have hlog := logb_step (v := v) hx hj
  have hy' := logb_rblock hy
  have hcirc := circle_inner hx
  have hcorrpos : 0 < corr x := by
    rw [rblock_iff] at hx
    have hxpos : 0 < x := by
      have : (0 : ℝ) < 2 ^ j := by positivity
      linarith [hx.1]
    unfold corr
    apply Real.logb_pos (by norm_num)
    have : 0 < 1 / (3 * x) := by positivity
    linarith
  have hcorrle : corr x ≤ logb 2 (1 + 1 / (3 * (2 : ℝ) ^ j)) := by
    rw [rblock_iff] at hx
    have hP : (0 : ℝ) < 2 ^ j := by positivity
    have hxpos : 0 < x := by linarith [hx.1]
    unfold corr
    apply Real.logb_le_logb_of_le (by norm_num) (by positivity)
    have : 1 / (3 * x) ≤ 1 / (3 * 2 ^ j) :=
      one_div_le_one_div_of_le (by positivity) (by linarith [hx.1])
    linarith
  refine ⟨?_, ?_, hcorrpos, hcorrle⟩
  · unfold circleMap
    rw [hcirc]
    have hid : logb 2 x - j + (logb 2 3 - 1) + corr x = (logb 2 (realStep v x) - j) + ((v : ℝ) - 1) := by
      linarith
    rw [hid]
    rcases hv with rfl | rfl
    · simp only [Nat.cast_one, sub_self, add_zero]
      exact (Int.fract_eq_self.mpr ⟨hy'.1, hy'.2⟩).symm
    · have : ((2 : ℕ) : ℝ) - 1 = 1 := by norm_num
      rw [this, Int.fract_add_one]
      exact (Int.fract_eq_self.mpr ⟨hy'.1, hy'.2⟩).symm
  · have hid : logb 2 x - j + (logb 2 3 - 1) + corr x = (logb 2 (realStep v x) - j) + ((v : ℝ) - 1) := by
      linarith
    rw [hid]
    rcases hv with rfl | rfl
    · simp only [Nat.cast_one, sub_self, add_zero]
      have : ⌊logb 2 (realStep 1 x) - j⌋ = 0 := Int.floor_eq_zero_iff.mpr ⟨hy'.1, hy'.2⟩
      rw [this]
    · have : ((2 : ℕ) : ℝ) - 1 = 1 := by norm_num
      rw [this, Int.floor_add_one]
      have h0 : ⌊logb 2 (realStep 2 x) - j⌋ = 0 := Int.floor_eq_zero_iff.mpr ⟨hy'.1, hy'.2⟩
      rw [h0]; norm_num

/-! ## Section 12: part (f), the greedy realizer induction -/

/-- The real image of `x` after applying the letters of `w` in order. -/
noncomputable def iterWord : List ℕ → ℝ → ℝ
  | [], x => x
  | v :: w, x => iterWord w (realStep v x)

theorem iterWord_append (w : List ℕ) (v : ℕ) :
    ∀ x, iterWord (w ++ [v]) x = realStep v (iterWord w x) := by
  induction w with
  | nil => intro x; simp [iterWord]
  | cons a w ih => intro x; simp [iterWord, ih]

theorem realizes_append (j : ℕ) (w : List ℕ) (v : ℕ) :
    ∀ x, realizes j (w ++ [v]) x ↔ realizes j w x ∧ realStep v (iterWord w x) ∈ rblock j := by
  induction w with
  | nil => intro x; simp [realizes, iterWord]
  | cons a w ih =>
    intro x
    simp only [List.cons_append, realizes, iterWord, ih]
    tauto

theorem iterWord_affine (w : List ℕ) : ∃ α β : ℝ, 0 < α ∧ ∀ x, iterWord w x = α * x + β := by
  induction w with
  | nil => exact ⟨1, 0, one_pos, fun x => by simp [iterWord]⟩
  | cons v w ih =>
    obtain ⟨α, β, hα, h⟩ := ih
    refine ⟨α * 3 / 2 ^ v, α / 2 ^ v + β, by positivity, fun x => ?_⟩
    simp only [iterWord, h, realStep]
    ring

theorem step_one_mem {j : ℕ} (hj : 2 ≤ j) {y : ℝ} (hy : y ∈ Set.Ioo ((2 : ℝ) ^ j) (2 * 2 ^ j))
    (hlt : y < cj j) : realStep 1 y ∈ Set.Ioo ((2 : ℝ) ^ j) (2 * 2 ^ j) := by
  have hP := two_rpow_four_le hj
  unfold cj at hlt
  have e : (2 : ℝ) ^ (j + 2) = 4 * 2 ^ j := by ring
  rw [e] at hlt
  unfold realStep
  simp only [pow_one]
  constructor <;> linarith [hy.1, hy.2]

theorem step_two_mem {j : ℕ} (hj : 2 ≤ j) {y : ℝ} (hy : y ∈ Set.Ioo ((2 : ℝ) ^ j) (2 * 2 ^ j))
    (hgt : cj j < y) : realStep 2 y ∈ Set.Ioo ((2 : ℝ) ^ j) (2 * 2 ^ j) := by
  have hP := two_rpow_four_le hj
  unfold cj at hgt
  have e : (2 : ℝ) ^ (j + 2) = 4 * 2 ^ j := by ring
  rw [e] at hgt
  unfold realStep
  rw [show (2 : ℝ) ^ 2 = 4 by norm_num]
  constructor <;> linarith [hy.1, hy.2]

theorem fence_aux (j : ℕ) (hj : 2 ≤ j) : ∀ n : ℕ, ∃ w : List ℕ, w.length = n ∧
    (∀ v ∈ w, v = 1 ∨ v = 2) ∧ ∃ a b : ℝ, a < b ∧ ∀ x ∈ Set.Ioo a b,
      realizes j w x ∧ iterWord w x ∈ Set.Ioo ((2 : ℝ) ^ j) (2 * 2 ^ j) := by
  intro n
  induction n with
  | zero =>
    have hP : (0 : ℝ) < 2 ^ j := by positivity
    refine ⟨[], rfl, by simp, (2 : ℝ) ^ j, 2 * 2 ^ j, by linarith, fun x hx => ?_⟩
    refine ⟨?_, by simpa [iterWord] using hx⟩
    simp only [realizes]
    rw [rblock_iff]
    exact ⟨hx.1.le, hx.2⟩
  | succ n ih =>
    obtain ⟨w, hl, hw, a, b, hab, hall⟩ := ih
    obtain ⟨α, β, hα, hg⟩ := iterWord_affine w
    set xs : ℝ := (cj j - β) / α with hxs
    have hαxs : α * xs + β = cj j := by
      rw [hxs]; field_simp; ring
    by_cases hmid : xs ≤ (a + b) / 2
    · refine ⟨w ++ [2], by simp [hl], ?_, max a xs, b, max_lt hab (by linarith), ?_⟩
      · intro v hv
        rcases List.mem_append.mp hv with h | h
        · exact hw v h
        · simp at h; exact Or.inr h
      · intro x hx
        have hxa : a < x := lt_of_le_of_lt (le_max_left _ _) hx.1
        have hxs' : xs < x := lt_of_le_of_lt (le_max_right _ _) hx.1
        obtain ⟨hr, hy⟩ := hall x ⟨hxa, hx.2⟩
        have hgt : cj j < iterWord w x := by
          rw [hg]; nlinarith
        have hm := step_two_mem hj hy hgt
        refine ⟨(realizes_append j w 2 x).mpr ⟨hr, ?_⟩, ?_⟩
        · rw [rblock_iff]; exact ⟨hm.1.le, hm.2⟩
        · rw [iterWord_append]; exact hm
    · push Not at hmid
      refine ⟨w ++ [1], by simp [hl], ?_, a, min b xs, lt_min hab (by linarith), ?_⟩
      · intro v hv
        rcases List.mem_append.mp hv with h | h
        · exact hw v h
        · simp at h; exact Or.inl h
      · intro x hx
        have hxb : x < b := lt_of_lt_of_le hx.2 (min_le_left _ _)
        have hxs' : x < xs := lt_of_lt_of_le hx.2 (min_le_right _ _)
        obtain ⟨hr, hy⟩ := hall x ⟨hx.1, hxb⟩
        have hlt : iterWord w x < cj j := by
          rw [hg]; nlinarith
        have hm := step_one_mem hj hy hlt
        refine ⟨(realizes_append j w 1 x).mpr ⟨hr, ?_⟩, ?_⟩
        · rw [rblock_iff]; exact ⟨hm.1.le, hm.2⟩
        · rw [iterWord_append]; exact hm

theorem wordFence_holds : wordFence := by
  intro j hj M
  obtain ⟨w, hl, hw, a, b, hab, hall⟩ := fence_aux j hj M
  exact ⟨w, hl.ge, hw, a, b, hab, fun x hx => (hall x hx).1⟩

/-! ## Section 13: part (f), not a rotation coding -/

theorem realizes_mem {j : ℕ} {w : List ℕ} {x : ℝ} (h : realizes j w x) : x ∈ rblock j := by
  cases w with
  | nil => exact h
  | cons v w => exact h.1

theorem iterWord_mem (j : ℕ) : ∀ (w : List ℕ) (x : ℝ), realizes j w x → iterWord w x ∈ rblock j := by
  intro w
  induction w with
  | nil => intro x h; exact h
  | cons v w ih => intro x h; exact ih _ h.2

theorem corr_ge {j : ℕ} {x : ℝ} (hx : x ∈ rblock j) :
    logb 2 (1 + 1 / (3 * (2 * (2 : ℝ) ^ j))) ≤ corr x := by
  rw [rblock_iff] at hx
  have hP : (0 : ℝ) < 2 ^ j := by positivity
  have hxpos : 0 < x := by linarith [hx.1]
  unfold corr
  apply Real.logb_le_logb_of_le (by norm_num) (by positivity)
  have : 1 / (3 * (2 * (2 : ℝ) ^ j)) ≤ 1 / (3 * x) :=
    one_div_le_one_div_of_le (by positivity) (by linarith [hx.2])
  linarith

theorem sum_lower {j : ℕ} (hj : 2 ≤ j) :
    ∀ (w : List ℕ) (x : ℝ), realizes j w x →
      (w.map fun v : ℕ => (v : ℝ) - 1).sum ≥ (logb 2 x - j) - (logb 2 (iterWord w x) - j) +
        w.length * ((logb 2 3 - 1) + logb 2 (1 + 1 / (3 * (2 * (2 : ℝ) ^ j)))) := by
  intro w
  induction w with
  | nil => intro x _; simp [iterWord]
  | cons v w ih =>
    intro x h
    have hx := h.1
    have hy := realizes_mem h.2
    have hih := ih _ h.2
    have hlog := logb_step (v := v) hx hj
    have hc := corr_ge hx
    simp only [List.map_cons, List.sum_cons, List.length_cons, iterWord, Nat.cast_add, Nat.cast_one]
    nlinarith

theorem rotWord_sum (θ : ℝ) :
    ∀ n : ℕ, ((rotWord θ n).map fun v : ℕ => (v : ℝ) - 1).sum =
      ((⌊θ + (n : ℝ) * (logb 2 3 - 1)⌋ : ℤ) : ℝ) - ((⌊θ⌋ : ℤ) : ℝ) := by
  have hα : 0 ≤ logb 2 3 - 1 := by
    have : logb 2 2 < logb 2 3 := Real.logb_lt_logb (by norm_num) (by norm_num) (by norm_num)
    rw [Real.logb_self_eq_one (by norm_num)] at this
    linarith
  intro n
  induction n with
  | zero => simp [rotWord]
  | succ n ih =>
    have hmono : ⌊θ + (n : ℝ) * (logb 2 3 - 1)⌋ ≤ ⌊θ + ((n : ℝ) + 1) * (logb 2 3 - 1)⌋ :=
      Int.floor_le_floor (by nlinarith)
    have hnn : 0 ≤ ⌊θ + ((n : ℝ) + 1) * (logb 2 3 - 1)⌋ - ⌊θ + (n : ℝ) * (logb 2 3 - 1)⌋ + 1 := by
      omega
    unfold rotWord at ih ⊢
    rw [List.range_succ, List.map_append, List.map_append, List.sum_append, ih]
    simp only [List.map_cons, List.map_nil, List.sum_cons, List.sum_nil]
    have hcast : (((⌊θ + ((n : ℝ) + 1) * (logb 2 3 - 1)⌋ - ⌊θ + (n : ℝ) * (logb 2 3 - 1)⌋ + 1).toNat :
        ℕ) : ℝ) = (((⌊θ + ((n : ℝ) + 1) * (logb 2 3 - 1)⌋ - ⌊θ + (n : ℝ) * (logb 2 3 - 1)⌋ + 1 : ℤ)) : ℝ) := by
      rw [← Int.cast_natCast, Int.toNat_of_nonneg hnn]
    rw [hcast]
    push_cast
    ring_nf

theorem notRotationCoding_holds : notRotationCoding := by
  intro j hj
  set e := logb 2 (1 + 1 / (3 * (2 * (2 : ℝ) ^ j))) with he
  have hP : (0 : ℝ) < 2 ^ j := by positivity
  have hepos : 0 < e := by
    rw [he]
    apply Real.logb_pos (by norm_num)
    have : 0 < 1 / (3 * (2 * (2 : ℝ) ^ j)) := by positivity
    linarith
  refine ⟨⌈2 / e⌉₊, ?_⟩
  intro w hn ⟨x, hx⟩ θ hw
  have hne : 2 ≤ (w.length : ℝ) * e := by
    have h1 : 2 / e ≤ (w.length : ℝ) := by
      calc 2 / e ≤ ⌈2 / e⌉₊ := Nat.le_ceil _
        _ ≤ w.length := by exact_mod_cast hn
    rw [div_le_iff₀ hepos] at h1
    linarith
  have h1 := sum_lower hj w x hx
  have hy := iterWord_mem j w x hx
  have hx0 := logb_rblock (realizes_mem hx)
  have hy0 := logb_rblock hy
  have h2 := rotWord_sum θ w.length
  rw [← hw] at h2
  have h3 : ((⌊θ + (w.length : ℝ) * (logb 2 3 - 1)⌋ : ℤ) : ℝ) ≤ θ + (w.length : ℝ) * (logb 2 3 - 1) :=
    Int.floor_le _
  have h4 : θ - 1 < ((⌊θ⌋ : ℤ) : ℝ) := Int.sub_one_lt_floor θ
  nlinarith

/-- The claim. -/
theorem claim : statement :=
  ⟨letterDichotomy_holds, subwordExclusions_holds,
    ⟨lemmaT_holds, prefixPin_holds, wordCountLaw_holds, runCountLaw_holds⟩,
    dwellSuppression_holds, hoverCap_holds,
    ⟨wordFence_holds, corridorCoding_holds, notRotationCoding_holds⟩⟩

end Collatz.L329
