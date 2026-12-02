/-
Collatz/ModelsComputation/L9893_CompleteWindowOddLift/Proof.lean -- proof of
claim L9893.

Wiki claim: wiki/theory/models_computation/L9893_complete_window_odd_lift (see
Statement.lean for the statement transcription; the card's _proof.md page
carries the prose proof this module renders).

Proof route:

* Truncations: halving removes the last binary digit of each ternary
  truncation, and positive truncations have strictly decreasing binary
  lengths, so at most one loses the window (`lastAt`, `size_half`,
  `window_half`, `trunc_size_lt`, `lastAt_unique`).
* Histograms: for odd `n`, `floor(T(n)/3) = floor(n/2)` gives the
  insertion term; products and binomial coefficients give the pair counts,
  and nonnegative sums and finite maxima keep the histogram inequality on
  even edges (`hist_half`, `hist_third`, `transport`, `pairNat`,
  `pair_half_le`, `moment_half_le`, `moments`, `peaks`).
* Odd runs and the reserve: at an odd step `n + 1 = 2 q` gives
  `T(n) + 1 = 3 q`, so the exponent of two drops by one and every odd run
  reaches an even value; above 1 an odd step keeps the exit and shortens
  the run by one, giving the payment criterion, `R(n) >= 0` and `D R(n)`
  in `N` (`valuation_step`, `hits_even`, `run_hits`, `even_run`,
  `odd_run`, `exit_domain`, `liftReserve`).
-/
import Collatz.ModelsComputation.L9893_CompleteWindowOddLift.Statement

open Collatz Collatz.L9893

namespace Collatz.L9893

private abbrev lastAt {w : ℕ} (s : Fin (2 ^ w)) (h m : ℕ) : Prop :=
  m.size = h + w - 1 ∧ m % 2 ^ w = s.val

private theorem size_half {m : ℕ} (hm : m ≠ 0) :
    m.size = (m / 2).size + 1 := by
  have hb : Nat.bit m.bodd (m / 2) = m := Nat.bit_bodd_div2 m
  calc
    m.size = (Nat.bit m.bodd (m / 2)).size := congrArg Nat.size hb.symm
    _ = _ := Nat.size_bit (by rwa [hb])

/-- A complete window survives deletion of the last bit unless it ends at that bit. -/
private theorem window_half {w h : ℕ} (s : Fin (2 ^ w)) (hL : 0 < h + w - 1)
    (m : ℕ) :
    windowIndicator w s h m = windowIndicator w s h (m / 2) +
      (if lastAt s h m then 1 else 0) := by
  by_cases hm : m = 0
  · subst m
    simp [windowIndicator, lastAt, hL.not_ge, hL.ne]
  have hs := size_half hm
  rcases lt_trichotomy m.size (h + w - 1) with hl | hl | hl
  · have hs' : (m / 2).size < h + w - 1 := by omega
    simp [windowIndicator, lastAt, hl.not_ge, hs'.not_ge, hl.ne]
  · have hs' : (m / 2).size < h + w - 1 := by omega
    simp [windowIndicator, lastAt, hl, hs'.not_ge]
  · have hs' : h + w - 1 ≤ (m / 2).size := by omega
    have he : m.size - (h + w - 1) = ((m / 2).size - (h + w - 1)) + 1 := by omega
    have hq : m / 2 ^ (m.size - (h + w - 1)) =
        m / 2 / 2 ^ ((m / 2).size - (h + w - 1)) := by
      rw [he, pow_succ', Nat.div_div_eq_div_mul]
    simp [windowIndicator, lastAt, hl.le, hs', hq, hl.ne']

/-- Passing to a later ternary truncation of a positive word decreases its binary length. -/
private theorem trunc_size_lt {n b c : ℕ} (hbc : b < c) (hb : n / 3 ^ b ≠ 0) :
    (n / 3 ^ c).size < (n / 3 ^ b).size := by
  obtain ⟨d, rfl⟩ := Nat.exists_eq_add_of_le (show b + 1 ≤ c from hbc)
  have hle : n / 3 ^ (b + 1 + d) ≤ n / 3 ^ b / 2 := calc
    n / 3 ^ (b + 1 + d) = n / 3 ^ b / 3 / 3 ^ d := by
      rw [pow_add, pow_succ, Nat.div_div_eq_div_mul, Nat.div_div_eq_div_mul, Nat.mul_assoc]
    _ ≤ n / 3 ^ b / 3 := Nat.div_le_self _ _
    _ ≤ _ := Nat.div_le_div_left (by decide) (by decide)
  have := Nat.size_le_size hle
  have := size_half hb
  omega

private theorem lastAt_unique {w h n b c : ℕ} {s : Fin (2 ^ w)}
    (hL : 0 < h + w - 1) (hb : lastAt s h (n / 3 ^ b)) (hc : lastAt s h (n / 3 ^ c)) :
    b = c := by
  have nz (i : ℕ) (hi : lastAt s h (n / 3 ^ i)) : n / 3 ^ i ≠ 0 :=
    (Nat.size_pos.mp (hi.1.symm ▸ hL)).ne'
  have he := hb.1.trans hc.1.symm
  rcases lt_trichotomy b c with hbc | hbc | hbc
  · exact ((trunc_size_lt hbc (nz b hb)).ne he.symm).elim
  · exact hbc
  · exact ((trunc_size_lt hbc (nz c hc)).ne he).elim

private theorem final_sum {w h : ℕ} (s : Fin (2 ^ w)) (hL : 0 < h + w - 1) (n : ℕ) :
    (∑ b ∈ Finset.range (n + 1), if lastAt s h (n / 3 ^ b) then 1 else 0) =
      finalWindowIndicator w s h n := by
  classical
  unfold finalWindowIndicator
  split
  next hex =>
    obtain ⟨b, hb, hlast⟩ := hex
    rw [Finset.sum_eq_single_of_mem b hb, ite_eq_left (show lastAt s h _ from hlast)]
    intro c _ hne
    exact ite_eq_right fun hc => hne (lastAt_unique hL hc hlast)
  next hex =>
    exact Finset.sum_eq_zero fun b hb => ite_eq_right fun hl => hex ⟨b, hb, hl⟩

/-- Any cutoff beyond the source counts all nonzero contributions. -/
private theorem hist_sum {w h n B : ℕ} (s : Fin (2 ^ w)) (hL : 0 < h + w - 1)
    (hB : n < B) :
    histCount w s h n = ∑ b ∈ Finset.range B, windowIndicator w s h (n / 3 ^ b) := by
  classical
  calc
    histCount w s h n =
        ∑ b ∈ Finset.range (n + 1), windowIndicator w s h (n / 3 ^ b) := by
      simp [histCount, windowIndicator]
    _ = _ := by
      apply Finset.sum_subset (Finset.range_mono hB)
      intro b _ hb
      simp only [Finset.mem_range] at hb
      have hpow : b < 3 ^ b := Nat.lt_pow_self (by decide)
      have hz : n / 3 ^ b = 0 := Nat.div_eq_of_lt (by omega)
      simp [hz, windowIndicator, hL.not_ge]

private theorem hist_half {w h : ℕ} (s : Fin (2 ^ w)) (hL : 0 < h + w - 1) (n : ℕ) :
    histCount w s h n = histCount w s h (n / 2) + finalWindowIndicator w s h n := by
  rw [hist_sum s hL (Nat.lt_succ_self n), hist_sum s hL (show n / 2 < n + 1 by omega),
    ← final_sum s hL n, ← Finset.sum_add_distrib]
  apply Finset.sum_congr rfl
  intro b _
  rw [Nat.div_right_comm n 2 (3 ^ b)]
  exact window_half s hL _

private theorem hist_third {w h : ℕ} (s : Fin (2 ^ w)) (hL : 0 < h + w - 1)
    {n : ℕ} (hn : 0 < n) :
    histCount w s h n = histCount w s h (n / 3) + windowIndicator w s h n := by
  rw [hist_sum s hL (Nat.lt_succ_self n), Finset.sum_range_succ',
    hist_sum s hL (show n / 3 < n by omega)]
  simp [pow_succ', Nat.div_div_eq_div_mul]

private theorem transport : transportIdentity := by
  intro w hw s h hh n hn
  have hL : 0 < h + w - 1 := by omega
  have hhalf := hist_half s hL n
  by_cases he : n % 2 = 0
  · have ho : n % 2 ≠ 1 := by omega
    rw [collatzT_of_even he, ite_eq_right ho]
    omega
  · have ho : n % 2 = 1 := by omega
    have hv := collatzT_of_odd ho
    have ht : 0 < collatzT n := by omega
    have hq : collatzT n / 3 = n / 2 := by omega
    have htcount := hist_third s hL ht
    rw [hq] at htcount
    rw [ite_eq_left ho]
    omega

private theorem hist_half_le {w h : ℕ} (s : Fin (2 ^ w)) (hL : 0 < h + w - 1) (n : ℕ) :
    histCount w s h (n / 2) ≤ histCount w s h n := by
  have := hist_half s hL n
  omega

private def pairNat {w : ℕ} (s t : Fin (2 ^ w)) (h n : ℕ) : ℕ :=
  if s = t then (histCount w s h n).choose 2 else histCount w s h n * histCount w t h n

private theorem pair_cast {w : ℕ} (s t : Fin (2 ^ w)) (h n : ℕ) :
    pairCount w s t h n = (pairNat s t h n : ℚ) := by
  by_cases hst : s = t <;> simp [pairCount, pairNat, hst, Nat.cast_choose_two]

private theorem pair_half_le {w h : ℕ} (s t : Fin (2 ^ w)) (hL : 0 < h + w - 1) (n : ℕ) :
    pairNat s t h (n / 2) ≤ pairNat s t h n := by
  unfold pairNat
  split
  · exact Nat.choose_le_choose 2 (hist_half_le s hL n)
  · exact Nat.mul_le_mul (hist_half_le s hL n) (hist_half_le t hL n)

private theorem moment_cast {w : ℕ} (s t : Fin (2 ^ w)) (p n : ℕ) :
    pairMoment w s t p n = ((∑ h ∈ Finset.Icc 2 n, h ^ p * pairNat s t h n : ℕ) : ℚ) := by
  simp [pairMoment, pair_cast]

private theorem moment_half_le {w : ℕ} (hw : 1 ≤ w) (s t : Fin (2 ^ w)) (p n : ℕ) :
    pairMoment w s t p (n / 2) ≤ pairMoment w s t p n := by
  simp only [moment_cast, Nat.cast_le]
  calc
    _ ≤ ∑ h ∈ Finset.Icc 2 (n / 2), h ^ p * pairNat s t h n := by
      apply Finset.sum_le_sum
      intro h hh
      have hh' := (Finset.mem_Icc.mp hh).1
      exact Nat.mul_le_mul_left _ (pair_half_le s t (by omega) n)
    _ ≤ _ := Finset.sum_le_sum_of_subset (Finset.Icc_subset_Icc_right (Nat.div_le_self n 2))

private theorem moments : pairMomentsNaturalMonotone := by
  intro w hw
  constructor
  · intro s t _ p _ n
    exact ⟨_, moment_cast s t p n⟩
  · intro α hα n _ hn
    rw [collatzT_of_even hn]
    unfold momentCombination
    apply Finset.sum_le_sum
    intro s _
    apply Finset.sum_le_sum
    intro t _
    apply Finset.sum_le_sum
    intro p _
    by_cases hst : s ≤ t
    · simp only [ite_eq_left hst]
      exact mul_le_mul_of_nonneg_left (moment_half_le hw s t p n) (hα s t p)
    · simp [hst]

private theorem peaks : peaksNaturalMonotone := by
  intro w hw
  constructor
  · intro u p _ n
    refine ⟨(Finset.Icc 2 n).sup (fun h =>
      h ^ p * (∑ s, u s * histCount w s h n) ^ 2), ?_⟩
    simp [peak, Nat.cast_finsetSup]
  · intro v p _ n _ hn
    rw [collatzT_of_even hn]
    unfold peak
    apply Finset.sup_le
    intro h hh
    have hh' := (Finset.mem_Icc.mp hh).1
    have hL : 0 < h + w - 1 := by omega
    have hmem : h ∈ Finset.Icc 2 n := Finset.Icc_subset_Icc_right (Nat.div_le_self n 2) hh
    apply Finset.le_sup_of_le hmem
    have hdot : (∑ s, v s * (histCount w s h (n / 2) : ℚ≥0)) ≤
        ∑ s, v s * (histCount w s h n : ℚ≥0) := by
      apply Finset.sum_le_sum
      intro s _
      exact mul_le_mul_of_nonneg_left (Nat.cast_le.mpr (hist_half_le s hL n)) zero_le
    exact mul_le_mul_of_nonneg_left (pow_le_pow_left₀ zero_le hdot 2) zero_le

/-- At an odd step, writing n + 1 = 2q gives T(n) + 1 = 3q. -/
private theorem valuation_step {n : ℕ} (ho : n % 2 = 1) :
    padicValNat 2 (collatzT n + 1) < padicValNat 2 (n + 1) := by
  let q := n / 2 + 1
  have hq : q ≠ 0 := Nat.succ_ne_zero _
  have hnq : n + 1 = 2 * q := by dsimp [q]; omega
  have htq : collatzT n + 1 = 3 * q := by rw [collatzT_of_odd ho]; dsimp [q]; omega
  have hthree : padicValNat 2 3 = 0 := padicValNat.eq_zero_of_not_dvd (by decide)
  have htwo : padicValNat 2 2 = 1 := padicValNat.self (by decide)
  rw [htq, hnq, padicValNat.mul (by decide : 3 ≠ 0) hq,
    padicValNat.mul (by decide : 2 ≠ 0) hq, hthree, htwo]
  omega

private theorem hits_even (n : ℕ) : ∃ j : ℕ, Even (collatzT^[j] n) := by
  by_cases he : n % 2 = 0
  · exact ⟨0, Nat.even_iff.mpr he⟩
  · have ho : n % 2 = 1 := by omega
    obtain ⟨j, hj⟩ := hits_even (collatzT n)
    exact ⟨j + 1, hj⟩
termination_by padicValNat 2 (n + 1)
decreasing_by exact valuation_step (by omega)

private theorem run_hits {n : ℕ} (hn : n ≠ 1) : Even (collatzT^[oddRunLength n] n) := by
  rw [oddRunLength, ite_eq_right hn]
  exact Nat.sInf_mem (s := {j : ℕ | Even (collatzT^[j] n)}) (hits_even n)

private theorem run_le {n j : ℕ} (hn : n ≠ 1) (hj : Even (collatzT^[j] n)) :
    oddRunLength n ≤ j := by
  rw [oddRunLength, ite_eq_right hn]
  exact Nat.sInf_le (s := {i : ℕ | Even (collatzT^[i] n)}) hj

private theorem even_run {n : ℕ} (he : n % 2 = 0) :
    oddRunLength n = 0 ∧ oddRunExit n = n := by
  have hn : n ≠ 1 := by omega
  have hk : oddRunLength n = 0 :=
    Nat.eq_zero_of_le_zero (run_le (j := 0) hn (Nat.even_iff.mpr he))
  exact ⟨hk, by simp [oddRunExit, hn, hk]⟩

private theorem odd_run {n : ℕ} (hn : 1 < n) (ho : n % 2 = 1) :
    oddRunLength n = oddRunLength (collatzT n) + 1 ∧ oddRunExit n = oddRunExit (collatzT n) := by
  have hn1 : n ≠ 1 := by omega
  have ht1 : collatzT n ≠ 1 := by rw [collatzT_of_odd ho]; omega
  have hu : oddRunLength n ≤ oddRunLength (collatzT n) + 1 :=
    run_le hn1 (run_hits ht1)
  have hf := run_hits hn1
  have hk : oddRunLength n = oddRunLength (collatzT n) + 1 := by
    cases heq : oddRunLength n with
    | zero =>
      rw [heq, Function.iterate_zero_apply] at hf
      have := Nat.even_iff.mp hf
      omega
    | succ j =>
      rw [heq, Function.iterate_succ_apply] at hf
      have := run_le ht1 hf
      omega
  refine ⟨hk, ?_⟩
  simp only [oddRunExit, ite_eq_right hn1, ite_eq_right ht1, hk, Function.iterate_succ_apply]

private theorem step_pos {n : ℕ} (hn : 0 < n) : 0 < collatzT n := by
  unfold collatzT
  split <;> omega

private theorem iterate_pos {n : ℕ} (hn : 0 < n) (j : ℕ) : 0 < collatzT^[j] n := by
  induction j with
  | zero => exact hn
  | succ j ih =>
    rw [Function.iterate_succ_apply']
    exact step_pos ih

private theorem exit_domain {n : ℕ} (hn : 0 < n) :
    oddRunExit n = 1 ∨ (0 < oddRunExit n ∧ oddRunExit n % 2 = 0) := by
  by_cases h1 : n = 1
  · exact Or.inl (by simp [oddRunExit, h1])
  · right
    rw [oddRunExit, ite_eq_right h1]
    exact ⟨iterate_pos hn _, Nat.even_iff.mp (run_hits h1)⟩

private theorem liftReserve : oddLift := by
  intro S D _ _ hS
  refine ⟨⟨0, ?_⟩, ?_, ?_, ?_⟩
  · intro n hn
    exact add_nonneg (hS _ (exit_domain hn)).1 (Nat.cast_nonneg _)
  · intro n hn
    obtain ⟨hs, z, hz⟩ := hS _ (exit_domain hn)
    have hzq : 0 ≤ (z : ℚ) := by rw [← hz]; exact mul_nonneg (Nat.cast_nonneg _) hs
    have hzi : 0 ≤ z := by exact_mod_cast hzq
    have hcast : (z.toNat : ℚ) = (z : ℚ) := by exact_mod_cast Int.toNat_of_nonneg hzi
    refine ⟨z.toNat + D * oddRunLength n, ?_⟩
    simp only [reserve, mul_add, hz, Nat.cast_add, Nat.cast_mul, hcast]
  · intro n hn ho
    obtain ⟨hk, he⟩ := odd_run hn ho
    simp only [reserve, hk, he, Nat.cast_add, Nat.cast_one]
    ring
  · intro n _ he
    obtain ⟨hk, hex⟩ := even_run he
    simp only [reserve, collatzT_of_even he, hk, hex, Nat.cast_zero, add_zero]
    constructor <;> intro h <;> linarith

/-- Claim L9893. -/
theorem claim : statement :=
  ⟨Collatz.L9893.transport, Collatz.L9893.moments, Collatz.L9893.peaks, Collatz.L9893.liftReserve⟩

end Collatz.L9893
