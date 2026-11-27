/-
Collatz/G0Cycles/L5_RealRelaxationBarrier/Proof.lean -- proof of claim L5.

Wiki claim: wiki/theory/g0_cycles/L5_real_relaxation_barrier (see
Statement.lean for the statement transcription; the card's _proof.md page
carries the prose proof this module renders).

Proof route:

* Equal-elements witness, in the card's equivalent finite form: if
  `2^n / 3^k ≤ (1 + 1/(3B))^k` with `3^k < 2^n`, the constant
  `x* = 1 / (3 (r - 1))` with `r = (2^n / 3^k)^(1/k)` satisfies the
  identity and `x* ≥ B` (`isEqualWitnessPair_of_le`).
* Infinitely many pairs: for each `k`, the least `n` with `3^k < 2^n`
  has `2^n ≤ 2 · 3^k` (`exists_pow_two_bracket`), and Bernoulli gives
  `(1 + 1/(3B))^k ≥ 2` once `k ≥ 3B` (`two_le_one_add_pow`), so witness
  pairs occur at arbitrarily large `k` (`exists_equalWitness_ge`); a set
  of pairs with unbounded `k` is infinite (`infinite_of_snd_unbounded`).
* Step 1: `log_2 3` is irrational by parity of `2^a = 3^b`
  (`logb_two_three_ne_rat`), so its continued fraction does not terminate
  (`not_terminatedAt_logb`).
* Step 2: Mathlib's error-term identity `sub_convs_eq` puts every
  odd-index convergent above `log_2 3` (`logb_lt_convergent_odd`), and
  `abs_sub_convs_le` with the Fibonacci floor on the denominators gives
  `|log_2 3 - p_j/q_j| ≤ 1/fib(j+1)` (`abs_sub_convergent_le_fib`).
* Steps 3-4: at an upper convergent with `fib(j+1) ≥ 4B`, the margin
  `n log 2 - k log 3 = k (p_j/q_j - log_2 3) log 2` is positive and at
  most `k / (4B) ≤ k log(1 + 1/(3B))`, which is the finite form
  (`isEqualWitnessPair_convergent`, `upperConvergentsWork_holds`).
* The barrier: the witness pairs are positive integer pairs, so every
  true bound family holds at them (`archimedeanBarrier_holds`); the L3
  conjunct is L3's clause (i).
-/
import Collatz.G0Cycles.L5_RealRelaxationBarrier.Statement
import Collatz.G0Cycles.L3_CycleProductIdentity.Proof
import Mathlib.Algebra.ContinuedFractions.Computation.TerminatesIffRat
import Mathlib.Algebra.ContinuedFractions.Computation.Approximations

namespace Collatz.L5

/-- The finite form of step 4: an equal-elements witness above `B` exists
at `(n, k)` once `2^n / 3^k ≤ (1 + 1/(3B))^k`. -/
theorem isEqualWitnessPair_of_le {B : ℝ} (hB : 0 < B) {n k : ℕ} (hk : 0 < k)
    (h3 : 3 ^ k < 2 ^ n) (hle : (2 : ℝ) ^ n / 3 ^ k ≤ (1 + 1 / (3 * B)) ^ k) :
    IsEqualWitnessPair B n k := by
  have hn : 0 < n := by
    rcases Nat.eq_zero_or_pos n with h | h
    · subst h
      simp at h3
    · exact h
  have h3R : (3 : ℝ) ^ k < 2 ^ n := by exact_mod_cast h3
  set R : ℝ := (2 : ℝ) ^ n / 3 ^ k with hR
  have hR1 : 1 < R := by
    rw [hR, one_lt_div (by positivity)]
    exact h3R
  have hkR : (0 : ℝ) < k := by exact_mod_cast hk
  set r : ℝ := R ^ ((1 : ℝ) / k) with hr
  have hr1 : 1 < r := Real.one_lt_rpow hR1 (by positivity)
  have hrk : r ^ k = R := by
    rw [hr, ← Real.rpow_natCast, ← Real.rpow_mul (by linarith)]
    rw [one_div_mul_cancel hkR.ne', Real.rpow_one]
  refine ⟨hn, hk, h3, 1 / (3 * (r - 1)), ?_, ?_⟩
  · intro _
    have hrle : r ≤ 1 + 1 / (3 * B) := by
      have h0 : 0 ≤ 1 + 1 / (3 * B) := by positivity
      exact (pow_le_pow_iff_left₀ (by linarith) h0 hk.ne').1 (by rw [hrk]; exact hle)
    rw [le_div_iff₀ (by nlinarith)]
    have : B * (3 * (r - 1)) ≤ B * (3 * (1 / (3 * B))) := by
      apply mul_le_mul_of_nonneg_left _ hB.le
      linarith
    calc B * (3 * (r - 1)) ≤ B * (3 * (1 / (3 * B))) := this
      _ = 1 := by field_simp
  · have hfac : 1 + 1 / (3 * (1 / (3 * (r - 1)))) = r := by
      have : r - 1 ≠ 0 := by linarith
      field_simp
      ring
    simp only [hfac, Finset.prod_const, Finset.card_univ, Fintype.card_fin]
    exact hrk

/-- The least `n` with `3^k < 2^n` overshoots `3^k` by at most a factor
of two: `2^n ≤ 2 · 3^k`. -/
theorem exists_pow_two_bracket (k : ℕ) : ∃ n : ℕ, 3 ^ k < 2 ^ n ∧ 2 ^ n ≤ 2 * 3 ^ k := by
  have hex : ∃ n : ℕ, 3 ^ k < 2 ^ n := ⟨3 ^ k, Nat.lt_two_pow_self⟩
  classical
  refine ⟨Nat.find hex, Nat.find_spec hex, ?_⟩
  have hpos : Nat.find hex ≠ 0 := by
    intro h
    have := Nat.find_spec hex
    rw [h] at this
    have : 1 ≤ 3 ^ k := Nat.one_le_pow _ _ (by norm_num)
    simp_all
  obtain ⟨m, hm⟩ := Nat.exists_eq_succ_of_ne_zero hpos
  have hmin : ¬3 ^ k < 2 ^ m := Nat.find_min hex (by omega)
  rw [hm, pow_succ]
  omega

/-- Bernoulli: once `3B ≤ k`, `(1 + 1/(3B))^k ≥ 2`. -/
theorem two_le_one_add_pow {B : ℝ} (hB : 0 < B) {k : ℕ} (hk : 3 * B ≤ k) :
    2 ≤ (1 + 1 / (3 * B)) ^ k := by
  have hb := one_add_mul_le_pow (a := 1 / (3 * B)) (by
    have : 0 ≤ 1 / (3 * B) := by positivity
    linarith) k
  have : 1 ≤ (k : ℝ) * (1 / (3 * B)) := by
    rw [mul_one_div, le_div_iff₀ (by positivity)]
    linarith
  linarith

/-- Equal-elements witness pairs above every positive floor occur at
arbitrarily large `k`. -/
theorem exists_equalWitness_ge {B : ℝ} (hB : 0 < B) (K : ℕ) :
    ∃ n k : ℕ, K ≤ k ∧ IsEqualWitnessPair B n k := by
  set k := max K (⌈3 * B⌉₊ + 1) with hk
  obtain ⟨n, h3, h2⟩ := exists_pow_two_bracket k
  refine ⟨n, k, le_max_left _ _, isEqualWitnessPair_of_le hB (by omega) h3 ?_⟩
  have hkB : 3 * B ≤ k := by
    have h1 : 3 * B ≤ (⌈3 * B⌉₊ : ℝ) := Nat.le_ceil _
    have h2 : (⌈3 * B⌉₊ : ℝ) ≤ k := by exact_mod_cast le_trans (Nat.le_succ _) (le_max_right _ _)
    linarith
  have h2R : (2 : ℝ) ^ n ≤ 2 * 3 ^ k := by exact_mod_cast h2
  calc (2 : ℝ) ^ n / 3 ^ k ≤ 2 := by
        rw [div_le_iff₀ (by positivity)]
        exact h2R
    _ ≤ (1 + 1 / (3 * B)) ^ k := two_le_one_add_pow hB hkB

/-- An equal-elements witness pair is a witness pair. -/
theorem IsEqualWitnessPair.isWitnessPair {B : ℝ} {n k : ℕ} (h : IsEqualWitnessPair B n k) :
    IsWitnessPair B n k :=
  ⟨h.1, h.2.1, h.2.2.1, _, h.2.2.2.choose_spec⟩

/-- A set of pairs whose second coordinates are unbounded is infinite. -/
theorem infinite_of_snd_unbounded {S : Set (ℕ × ℕ)} (h : ∀ K : ℕ, ∃ p ∈ S, K ≤ p.2) :
    S.Infinite := by
  intro hfin
  obtain ⟨M, hM⟩ := (hfin.image Prod.snd).bddAbove
  obtain ⟨p, hp, hle⟩ := h (M + 1)
  have := hM (Set.mem_image_of_mem Prod.snd hp)
  omega

/-- Equal-elements witness pairs above every floor `B ≥ 1` are infinite. -/
theorem equalElements_holds : equalElements := by
  intro B hB
  apply infinite_of_snd_unbounded
  intro K
  obtain ⟨n, k, hK, h⟩ := exists_equalWitness_ge (by linarith : (0 : ℝ) < B) K
  exact ⟨(n, k), h, hK⟩

/-- Witness pairs above every floor `B ≥ 1` are infinite. -/
theorem realRelaxation_holds : realRelaxation := by
  intro B hB
  apply infinite_of_snd_unbounded
  intro K
  obtain ⟨n, k, hK, h⟩ := exists_equalWitness_ge (by linarith : (0 : ℝ) < B) K
  exact ⟨(n, k), h.isWitnessPair, hK⟩

/-- True Archimedean bound families hold at the witness pairs, which occur
at arbitrarily large `k`. -/
theorem archimedeanBarrier_holds : archimedeanBarrier := by
  intro B hB f g hf hg K
  obtain ⟨n, k, hK, h⟩ := exists_equalWitness_ge (by linarith : (0 : ℝ) < B) K
  exact ⟨n, k, hK, h.isWitnessPair, hf n k h.1 h.2.1, hg n k h.1 h.2.1⟩

/-- Step 1: `log_2 3` is not rational, since `2^a = 3^b` is impossible for
positive `a`, `b` (left side even, right side odd). -/
theorem logb_two_three_ne_rat (q : ℚ) : Real.logb 2 3 ≠ (q : ℝ) := by
  intro hq
  have hpos : (0 : ℝ) < Real.logb 2 3 := Real.logb_pos (by norm_num) (by norm_num)
  have hq0 : 0 < q := by
    have : (0 : ℝ) < q := hq ▸ hpos
    exact_mod_cast this
  have hnum : 0 < q.num := Rat.num_pos.2 hq0
  set a : ℕ := q.num.toNat with ha
  have haR : ((a : ℤ) : ℝ) = (q.num : ℝ) := by
    rw [ha, Int.toNat_of_nonneg hnum.le]
  have ha0 : a ≠ 0 := by omega
  have hden : (0 : ℝ) < q.den := by exact_mod_cast q.den_pos
  have hlog2 : 0 < Real.log 2 := Real.log_pos (by norm_num)
  have hrel : (q.den : ℝ) * Real.log 3 = (a : ℝ) * Real.log 2 := by
    have hq' : Real.log 3 / Real.log 2 = (q.num : ℝ) / q.den := by
      rw [Real.log_div_log, hq, Rat.cast_def]
    have : ((a : ℤ) : ℝ) = (a : ℝ) := by norm_cast
    rw [← this, haR]
    field_simp at hq'
    linarith
  have hpow : (3 : ℝ) ^ q.den = 2 ^ a := by
    apply Real.log_injOn_pos (Set.mem_Ioi.2 (by positivity)) (Set.mem_Ioi.2 (by positivity))
    rw [Real.log_pow, Real.log_pow, hrel]
  have hpowN : 3 ^ q.den = 2 ^ a := by exact_mod_cast hpow
  have hodd : Odd (3 ^ q.den) := Odd.pow (by decide)
  have heven : Even (2 ^ a) := (Nat.even_pow).2 ⟨even_two, ha0⟩
  rw [hpowN] at hodd
  exact (Nat.not_even_iff_odd.2 hodd) heven

/-- The continued fraction of `log_2 3` does not terminate. -/
theorem not_terminatedAt_logb (j : ℕ) :
    ¬(GenContFract.of (Real.logb 2 3)).TerminatedAt j := by
  intro h
  have hT : (GenContFract.of (Real.logb 2 3)).Terminates := ⟨j, h⟩
  obtain ⟨q, hq⟩ := (GenContFract.terminates_iff_rat _).1 hT
  exact logb_two_three_ne_rat q hq

/-- Step 2 (alternation): every odd-index convergent of `log_2 3` lies above
it, by the error-term identity `v - convs j = (-1)^j / (B (fr⁻¹ B + pB))`
with positive denominator. -/
theorem logb_lt_convergent_odd (m : ℕ) :
    Real.logb 2 3 < ((Real.logb 2 3).convergent (2 * m + 1) : ℝ) := by
  set v := Real.logb 2 3 with hv
  set j := 2 * m + 1 with hj
  have hnt' : GenContFract.IntFractPair.stream v (j + 1) ≠ none := by
    intro h
    exact not_terminatedAt_logb j
      (GenContFract.of_terminatedAt_n_iff_succ_nth_intFractPair_stream_eq_none.2 h)
  rw [Ne, GenContFract.IntFractPair.succ_nth_stream_eq_none_iff, not_or] at hnt'
  obtain ⟨hsome, hfr⟩ := hnt'
  obtain ⟨ifp, hifp⟩ := Option.ne_none_iff_exists'.1 hsome
  have hfr0 : ifp.fr ≠ 0 := fun h => hfr ⟨ifp, hifp, h⟩
  have hsub := GenContFract.sub_convs_eq hifp
  simp only [hfr0, ite_false] at hsub
  have hBpos : 0 < ((GenContFract.of v).contsAux (j + 1)).b := by
    have h1 := GenContFract.succ_nth_fib_le_of_nth_den (v := v) (n := j)
      (Or.inr (not_terminatedAt_logb (j - 1)))
    rw [GenContFract.den_eq_conts_b, GenContFract.nth_cont_eq_succ_nth_contAux] at h1
    have : (0 : ℝ) < Nat.fib (j + 1) := by exact_mod_cast Nat.fib_pos.2 (by omega)
    linarith
  have hpB : 0 ≤ ((GenContFract.of v).contsAux j).b := GenContFract.zero_le_of_contsAux_b
  have hfrpos : 0 < ifp.fr :=
    lt_of_le_of_ne (GenContFract.IntFractPair.nth_stream_fr_nonneg hifp) (Ne.symm hfr0)
  have hden : 0 < ((GenContFract.of v).contsAux (j + 1)).b *
      (ifp.fr⁻¹ * ((GenContFract.of v).contsAux (j + 1)).b +
        ((GenContFract.of v).contsAux j).b) := by positivity
  have hodd : (-1 : ℝ) ^ j = -1 := by rw [hj]; exact Odd.neg_one_pow ⟨m, rfl⟩
  rw [hodd] at hsub
  rw [← Real.convs_eq_convergent]
  have : (-1 : ℝ) / (((GenContFract.of v).contsAux (j + 1)).b *
      (ifp.fr⁻¹ * ((GenContFract.of v).contsAux (j + 1)).b +
        ((GenContFract.of v).contsAux j).b)) < 0 := div_neg_of_neg_of_pos (by norm_num) hden
  linarith

/-- Upper convergents occur at every odd index, hence at arbitrarily large
indices. -/
theorem upperConvergentsUnbounded_holds : upperConvergentsUnbounded := by
  intro N
  exact ⟨2 * N + 1, by omega, logb_lt_convergent_odd N⟩

/-- The convergent error bound `|v - convs j| ≤ 1 / (B_j B_{j+1})` with the
Fibonacci floor on the denominators gives `|v - convs j| ≤ 1 / fib (j + 1)`. -/
theorem abs_sub_convergent_le_fib (j : ℕ) :
    |Real.logb 2 3 - ((Real.logb 2 3).convergent j : ℝ)| ≤ 1 / (Nat.fib (j + 1) : ℝ) := by
  set v := Real.logb 2 3 with hv
  have habs := GenContFract.abs_sub_convs_le (v := v) (not_terminatedAt_logb j)
  rw [Real.convs_eq_convergent] at habs
  have h1 := GenContFract.succ_nth_fib_le_of_nth_den (v := v) (n := j)
    (Or.inr (not_terminatedAt_logb (j - 1)))
  have h2 := GenContFract.succ_nth_fib_le_of_nth_den (v := v) (n := j + 1)
    (Or.inr (not_terminatedAt_logb (j + 1 - 1)))
  have hf1 : (1 : ℝ) ≤ Nat.fib (j + 1) := by exact_mod_cast Nat.fib_pos.2 (by omega)
  have hf2 : (1 : ℝ) ≤ Nat.fib (j + 1 + 1) := by exact_mod_cast Nat.fib_pos.2 (by omega)
  refine habs.trans ?_
  apply one_div_le_one_div_of_le (by positivity)
  nlinarith

/-- Steps 3-4 at an upper convergent: once `fib (j + 1) ≥ 4B`, the reduced
convergent `n/k > log_2 3` carries an equal-elements witness above `B`. -/
theorem isEqualWitnessPair_convergent {B : ℝ} (hB : 1 ≤ B) {j : ℕ}
    (hfib : 4 * B ≤ Nat.fib (j + 1))
    (hup : Real.logb 2 3 < ((Real.logb 2 3).convergent j : ℝ)) :
    IsEqualWitnessPair B ((Real.logb 2 3).convergent j).num.toNat
      ((Real.logb 2 3).convergent j).den := by
  set v := Real.logb 2 3 with hv
  set r := v.convergent j with hr
  have hvpos : 0 < v := Real.logb_pos (by norm_num) (by norm_num)
  have hr0 : 0 < r := by
    have : (0 : ℝ) < r := hvpos.trans hup
    exact_mod_cast this
  have hnum : 0 < r.num := Rat.num_pos.2 hr0
  set n := r.num.toNat with hn
  set k := r.den with hk
  have hnR : (n : ℝ) = (r.num : ℝ) := by
    have : ((n : ℤ) : ℝ) = (n : ℝ) := by norm_cast
    rw [← this, hn, Int.toNat_of_nonneg hnum.le]
  have hkpos : 0 < k := r.den_pos
  have hkR : (0 : ℝ) < k := by exact_mod_cast hkpos
  have hlog2 : 0 < Real.log 2 := Real.log_pos (by norm_num)
  have hlog2' : Real.log 2 < 1 := by
    have := Real.log_two_lt_d9
    linarith
  -- the margin `n log 2 - k log 3 = k (r - v) log 2`
  have hrR : (r : ℝ) * k = n := by
    rw [hnR, Rat.cast_def, hk]
    field_simp
  have hvlog : v * Real.log 2 = Real.log 3 := by
    rw [hv, ← Real.log_div_log]
    field_simp
  have hmargin : (n : ℝ) * Real.log 2 - k * Real.log 3 = k * ((r : ℝ) - v) * Real.log 2 := by
    rw [← hrR, ← hvlog]
    ring
  have hrv : (r : ℝ) - v ≤ 1 / (4 * B) := by
    have h1 := abs_sub_convergent_le_fib j
    rw [abs_sub_comm, abs_of_pos (by linarith)] at h1
    refine h1.trans ?_
    exact one_div_le_one_div_of_le (by positivity) hfib
  -- `2^n > 3^k`
  have hpos : 0 < (n : ℝ) * Real.log 2 - k * Real.log 3 := by
    rw [hmargin]
    have : 0 < (r : ℝ) - v := by linarith
    positivity
  have h3 : 3 ^ k < 2 ^ n := by
    have : (3 : ℝ) ^ k < 2 ^ n := by
      rw [← Real.log_lt_log_iff (by positivity) (by positivity), Real.log_pow, Real.log_pow]
      linarith
    exact_mod_cast this
  refine isEqualWitnessPair_of_le (by linarith) hkpos h3 ?_
  -- the finite form, through logarithms
  have ht : 0 < 1 / (3 * B) := by positivity
  rw [← Real.log_le_log_iff (by positivity) (by positivity), Real.log_div (by positivity)
    (by positivity), Real.log_pow, Real.log_pow, Real.log_pow]
  have hlow : 1 / (4 * B) ≤ Real.log (1 + 1 / (3 * B)) := by
    have h := Real.one_sub_inv_le_log_of_pos (x := 1 + 1 / (3 * B)) (by positivity)
    refine le_trans ?_ h
    have hB0 : 0 < B := by linarith
    rw [show 1 - (1 + 1 / (3 * B))⁻¹ = 1 / (3 * B + 1) by field_simp; ring]
    exact one_div_le_one_div_of_le (by positivity) (by linarith)
  rw [hmargin]
  calc (k : ℝ) * ((r : ℝ) - v) * Real.log 2 ≤ k * (1 / (4 * B)) * 1 := by
        apply mul_le_mul _ hlog2'.le hlog2.le (by positivity)
        exact mul_le_mul_of_nonneg_left hrv hkR.le
    _ ≤ k * Real.log (1 + 1 / (3 * B)) := by
        rw [mul_one]
        exact mul_le_mul_of_nonneg_left hlow hkR.le

/-- Every upper convergent of index at least `⌈4B⌉ + 1` works, since
`j + 1 ≤ fib (j + 1) + 1` puts `fib (j + 1) ≥ 4B` there. -/
theorem upperConvergentsWork_holds : upperConvergentsWork := by
  intro B hB
  refine ⟨⌈4 * B⌉₊ + 1, fun j hj hup => isEqualWitnessPair_convergent hB ?_ hup⟩
  have h1 : (j : ℝ) ≤ Nat.fib (j + 1) := by
    have := Nat.le_fib_add_one (j + 1)
    have : j ≤ Nat.fib (j + 1) := by omega
    exact_mod_cast this
  have h2 : 4 * B ≤ (⌈4 * B⌉₊ : ℝ) := Nat.le_ceil _
  have h3 : (⌈4 * B⌉₊ : ℝ) ≤ j := by exact_mod_cast (by omega : ⌈4 * B⌉₊ ≤ j)
  linarith

/-- **L5 (real-relaxation barrier).** L3's product identity, the real
relaxation and its equal-elements form above every floor, the upper
convergents and the Archimedean barrier. -/
theorem claim : statement :=
  ⟨Collatz.L3.claim.1, realRelaxation_holds, equalElements_holds,
    upperConvergentsUnbounded_holds, upperConvergentsWork_holds, archimedeanBarrier_holds⟩

end Collatz.L5
