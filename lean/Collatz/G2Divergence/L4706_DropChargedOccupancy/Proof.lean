/-
Collatz/G2Divergence/L4706_DropChargedOccupancy/Proof.lean -- proof of
claim L4706.

Wiki claim: wiki/theory/g2_divergence/L4706_drop_charged_occupancy (see
Statement.lean for the statement transcription; the card's _proof.md page
carries the prose proof this module renders).

Proof route:

* The exact multiplicative forcing identity along a window of the orbit
  (`cast_collatzT`, `forcing_identity`).
* Dropping visits: a start that reaches a value `≤ Y` within `k` steps is
  charged to that arrival (the `hD` leg of `occupancy_bound`).
* Non-dropping visits: the product is below 2, which forces at least
  `3k/5` odd steps (`odd_count_ge`, in integer powers of `2` and `3`); a
  length-`k` parity word fixes the start modulo `2^k` (`word_congr`), and the words with that many odd bits are fewer than
  `2^(49k/50)` (`card_words_lt`), via the integer inequality
  `5^50 < 2^69 3^30` and the Bernoulli weights `∏ (2 + w_i)`.
* The occupancy bound `N_m ≤ (m+3) 2^(49m/50)` (`occupancy_bound`); the
  counting bound by summing shells with a geometric series
  (`countingBound_const`); summability by grouping partial sums by shell
  (`reciprocal_summable`).
* Forcing convergence: `n + S_L` is a monotone product bounded by
  `exp` of the summable reciprocal series, and `x_L → ∞`
  (`forcing_convergence`).
-/
import Collatz.G2Divergence.L4706_DropChargedOccupancy.Statement
import Mathlib.Analysis.Complex.ExponentialBounds
import Mathlib.Analysis.SpecificLimits.Normed

open Filter Topology

namespace Collatz.L4706

/-! ## The forcing identity -/

/-- The multiplicative correction `1 + 1/(3n)` at an odd value, `1` at an
even one. -/
noncomputable def fac (n : ℕ) : ℝ :=
  if n % 2 = 1 then 1 + 1 / (3 * (n : ℝ)) else 1

/-- The number of odd values among `x_t, …, x_{t+k-1}`. -/
def oddWin (x : ℕ → ℕ) (t k : ℕ) : ℕ :=
  ∑ i ∈ Finset.range k, x (t + i) % 2

theorem oddWin_succ (x : ℕ → ℕ) (t k : ℕ) :
    oddWin x t (k + 1) = oddWin x t k + x (t + k) % 2 :=
  Finset.sum_range_succ _ _

theorem cast_collatzT {n : ℕ} (hn : 0 < n) :
    (collatzT n : ℝ) = n * 3 ^ (n % 2) / 2 * fac n := by
  unfold collatzT fac
  have hn' : (0 : ℝ) < n := by exact_mod_cast hn
  rcases Nat.mod_two_eq_zero_or_one n with h | h
  · simp [h]
    rw [Nat.cast_div (by omega) (by norm_num)]
    norm_num
  · simp [h]
    have h2 : 2 ∣ 3 * n + 1 := by omega
    rw [Nat.cast_div h2 (by norm_num)]
    push_cast
    field_simp

theorem forcing_identity {x : ℕ → ℕ} (h : IsOrbit x) (t k : ℕ) :
    (x (t + k) : ℝ) =
      x t * 3 ^ oddWin x t k / 2 ^ k * ∏ i ∈ Finset.range k, fac (x (t + i)) := by
  obtain ⟨hpos, hstep, -⟩ := h
  induction k with
  | zero => simp [oddWin]
  | succ k ih =>
    rw [← add_assoc, hstep, cast_collatzT (hpos _), ih, oddWin_succ, Finset.prod_range_succ,
      pow_add, pow_succ]
    field_simp

/-! ## A parity word fixes the start modulo `2^k` -/

theorem collatzT_congr {a b : ℕ} (k : ℕ) (hab : a % 2 = b % 2)
    (h : (2 ^ k : ℤ) ∣ (collatzT a : ℤ) - collatzT b) : (2 ^ (k + 1) : ℤ) ∣ (a : ℤ) - b := by
  unfold collatzT at h
  rcases Nat.mod_two_eq_zero_or_one a with ha | ha
  · have hb : b % 2 = 0 := by omega
    simp only [ha, hb, ↓reduceIte] at h
    obtain ⟨c, hc⟩ := h
    refine ⟨c, ?_⟩
    have h1 : (a : ℤ) = 2 * ((a / 2 : ℕ) : ℤ) := by omega
    have h2 : (b : ℤ) = 2 * ((b / 2 : ℕ) : ℤ) := by omega
    rw [h1, h2, pow_succ]
    linear_combination 2 * hc
  · have hb : b % 2 = 1 := by omega
    have ha' : a % 2 ≠ 0 := by omega
    have hb' : b % 2 ≠ 0 := by omega
    simp only [ha', hb', ↓reduceIte] at h
    obtain ⟨c, hc⟩ := h
    have h1 : (((3 * a + 1) / 2 : ℕ) : ℤ) = 3 * ((a / 2 : ℕ) : ℤ) + 2 := by omega
    have h2 : (((3 * b + 1) / 2 : ℕ) : ℤ) = 3 * ((b / 2 : ℕ) : ℤ) + 2 := by omega
    rw [h1, h2] at hc
    have hd : (2 ^ k : ℤ) ∣ ((a / 2 : ℕ) : ℤ) - ((b / 2 : ℕ) : ℤ) := by
      have hco : IsCoprime ((2 : ℤ) ^ k) 3 := by
        apply IsCoprime.pow_left
        exact ⟨-1, 1, by norm_num⟩
      refine hco.dvd_of_dvd_mul_left ⟨c, ?_⟩
      linear_combination hc
    obtain ⟨e, he⟩ := hd
    refine ⟨e, ?_⟩
    have h3 : (a : ℤ) = 2 * ((a / 2 : ℕ) : ℤ) + 1 := by omega
    have h4 : (b : ℤ) = 2 * ((b / 2 : ℕ) : ℤ) + 1 := by omega
    rw [h3, h4, pow_succ]
    linear_combination 2 * he

theorem word_congr {x : ℕ → ℕ} (h : IsOrbit x) (k : ℕ) :
    ∀ t t' : ℕ, (∀ i < k, x (t + i) % 2 = x (t' + i) % 2) →
      (2 ^ k : ℤ) ∣ (x t : ℤ) - x t' := by
  induction k with
  | zero => intro t t' _; simp
  | succ k ih =>
    intro t t' hw
    apply collatzT_congr k (by simpa using hw 0 (by omega))
    rw [← h.2.1, ← h.2.1]
    apply ih
    intro i hi
    have := hw (i + 1) (by omega)
    rwa [add_right_comm t 1 i, add_right_comm t' 1 i]

/-! ## Counting parity words with many odd bits -/

/-- The Bernoulli weight `3^j 2^(k-j)` of a word with `j` odd bits. -/
def wordWeight {k : ℕ} (w : Fin k → Fin 2) : ℕ :=
  ∏ i, (2 + (w i : ℕ))

theorem sum_wordWeight (k : ℕ) : ∑ w : Fin k → Fin 2, wordWeight w = 5 ^ k := by
  have h := Finset.prod_univ_sum (fun _ : Fin k => (Finset.univ : Finset (Fin 2)))
    (fun _ b => 2 + (b : ℕ))
  rw [Fintype.piFinset_univ] at h
  simp only [wordWeight]
  rw [← h]
  simp [Fin.sum_univ_two]

theorem wordWeight_pow_ge {k : ℕ} (w : Fin k → Fin 2)
    (hw : 3 * k ≤ 5 * ∑ i, (w i : ℕ)) :
    2 ^ (2 * k) * 3 ^ (3 * k) ≤ wordWeight w ^ 5 := by
  have hb : ∀ i, ((2 + (w i : ℕ) : ℕ) : ℝ) = 2 * (3 / 2 : ℝ) ^ (w i : ℕ) := by
    intro i
    have := (w i).isLt
    interval_cases h : (w i : ℕ) <;> norm_num
  have hprod : (wordWeight w : ℝ) = 2 ^ k * (3 / 2 : ℝ) ^ ∑ i, (w i : ℕ) := by
    unfold wordWeight
    push_cast
    rw [Finset.prod_congr rfl (fun i _ => by exact_mod_cast hb i), Finset.prod_mul_distrib,
      Finset.prod_pow_eq_pow_sum]
    simp
  have hreal : ((2 ^ (2 * k) * 3 ^ (3 * k) : ℕ) : ℝ) ≤ ((wordWeight w ^ 5 : ℕ) : ℝ) := by
    push_cast
    rw [hprod]
    have h1 : (3 / 2 : ℝ) ^ (3 * k) ≤ (3 / 2 : ℝ) ^ (5 * ∑ i, (w i : ℕ)) :=
      pow_le_pow_right₀ (by norm_num) (by omega)
    have h2 : (2 : ℝ) ^ (2 * k) * 3 ^ (3 * k) = 2 ^ (5 * k) * (3 / 2 : ℝ) ^ (3 * k) := by
      have : (2 : ℝ) ^ (3 * k) ≠ 0 := by positivity
      rw [div_pow]
      field_simp
      ring
    have h3 : (2 ^ k * (3 / 2 : ℝ) ^ ∑ i, (w i : ℕ)) ^ 5 =
        2 ^ (5 * k) * (3 / 2 : ℝ) ^ (5 * ∑ i, (w i : ℕ)) := by ring
    rw [h2, h3]
    gcongr
  exact_mod_cast hreal

theorem card_words_lt {k : ℕ} (hk : 0 < k) :
    ((Finset.univ : Finset (Fin k → Fin 2)).filter
      fun w => 3 * k ≤ 5 * ∑ i, (w i : ℕ)).card ^ 50 < 2 ^ (49 * k) := by
  set W := (Finset.univ : Finset (Fin k → Fin 2)).filter
      fun w => 3 * k ≤ 5 * ∑ i, (w i : ℕ) with hW
  have key : W.card ^ 5 * (2 ^ (2 * k) * 3 ^ (3 * k)) ≤ 5 ^ (5 * k) := by
    rcases W.eq_empty_or_nonempty with h0 | hne
    · rw [h0]; simp
    obtain ⟨w0, hw0, hmin⟩ := W.exists_min_image wordWeight hne
    have hcard : W.card * wordWeight w0 ≤ 5 ^ k := by
      calc W.card * wordWeight w0 = ∑ _w ∈ W, wordWeight w0 := by simp
        _ ≤ ∑ w ∈ W, wordWeight w := Finset.sum_le_sum hmin
        _ ≤ ∑ w : Fin k → Fin 2, wordWeight w :=
            Finset.sum_le_sum_of_subset (Finset.filter_subset _ _)
        _ = 5 ^ k := sum_wordWeight k
    have h5 := wordWeight_pow_ge w0 (Finset.mem_filter.mp hw0).2
    calc W.card ^ 5 * (2 ^ (2 * k) * 3 ^ (3 * k)) ≤ W.card ^ 5 * wordWeight w0 ^ 5 :=
          Nat.mul_le_mul_left _ h5
      _ = (W.card * wordWeight w0) ^ 5 := by rw [mul_pow]
      _ ≤ (5 ^ k) ^ 5 := Nat.pow_le_pow_left hcard 5
      _ = 5 ^ (5 * k) := by rw [← pow_mul, mul_comm]
  have h50 : (5 : ℕ) ^ (50 * k) < (2 ^ 69 * 3 ^ 30) ^ k := by
    rw [pow_mul]
    exact Nat.pow_lt_pow_left (by norm_num) hk.ne'
  have h1 : (W.card ^ 5 * (2 ^ (2 * k) * 3 ^ (3 * k))) ^ 10 ≤ (5 ^ (5 * k)) ^ 10 :=
    Nat.pow_le_pow_left key 10
  have hp1 : (2 ^ 20 * 3 ^ 30 : ℕ) ^ k = 2 ^ (20 * k) * 3 ^ (30 * k) := by
    rw [mul_pow, ← pow_mul, ← pow_mul]
  have h2 : W.card ^ 50 * (2 ^ 20 * 3 ^ 30) ^ k < 2 ^ (69 * k) * 3 ^ (30 * k) := by
    calc W.card ^ 50 * (2 ^ 20 * 3 ^ 30) ^ k
        = (W.card ^ 5 * (2 ^ (2 * k) * 3 ^ (3 * k))) ^ 10 := by
          rw [hp1]; ring
      _ ≤ (5 ^ (5 * k)) ^ 10 := h1
      _ = 5 ^ (50 * k) := by rw [← pow_mul]; ring_nf
      _ < (2 ^ 69 * 3 ^ 30) ^ k := h50
      _ = 2 ^ (69 * k) * 3 ^ (30 * k) := by rw [mul_pow, ← pow_mul, ← pow_mul]
  have h3 : W.card ^ 50 * 2 ^ (20 * k) < 2 ^ (69 * k) := by
    have : (W.card ^ 50 * 2 ^ (20 * k)) * 3 ^ (30 * k) < 2 ^ (69 * k) * 3 ^ (30 * k) := by
      calc (W.card ^ 50 * 2 ^ (20 * k)) * 3 ^ (30 * k)
          = W.card ^ 50 * (2 ^ 20 * 3 ^ 30) ^ k := by
            rw [hp1]; ring
        _ < _ := h2
    exact Nat.lt_of_mul_lt_mul_right this
  have : W.card ^ 50 * 2 ^ (20 * k) < 2 ^ (49 * k) * 2 ^ (20 * k) := by
    rw [← pow_add, show 49 * k + 20 * k = 69 * k by ring]; exact h3
  exact Nat.lt_of_mul_lt_mul_right this

/-! ## The shell threshold `Y = 2^(49 m / 50)` -/

/-- The drop threshold `Y = 2^(49 m / 50)` of the shell `m`. -/
noncomputable def thr (m : ℕ) : ℝ :=
  (2 : ℝ) ^ ((49 * (m : ℝ)) / 50)

theorem thr_pos (m : ℕ) : 0 < thr m := Real.rpow_pos_of_pos (by norm_num) _

theorem thr_pow_fifty (m : ℕ) : thr m ^ 50 = 2 ^ (49 * m) := by
  unfold thr
  rw [← Real.rpow_natCast, ← Real.rpow_mul (by norm_num)]
  have : (49 * (m : ℝ)) / 50 * ((50 : ℕ) : ℝ) = ((49 * m : ℕ) : ℝ) := by push_cast; ring
  rw [this, Real.rpow_natCast]

theorem thr_lt_two_pow {m : ℕ} (hm : 0 < m) : thr m < 2 ^ m := by
  unfold thr
  rw [← Real.rpow_natCast]
  apply Real.rpow_lt_rpow_of_exponent_lt (by norm_num)
  have : (0 : ℝ) < m := by exact_mod_cast hm
  linarith

theorem two_mul_succ_le_thr {m : ℕ} (hm : 98 ≤ m) : 2 * ((m : ℝ) + 1) ≤ 3 * thr m := by
  have hm' : (98 : ℝ) ≤ m := by exact_mod_cast hm
  have hlog := Real.log_two_gt_d9
  have hu : 0 ≤ Real.log 2 * ((49 * (m : ℝ)) / 50) := by positivity
  have hq := Real.quadratic_le_exp_of_nonneg hu
  have hthr : thr m = Real.exp (Real.log 2 * ((49 * (m : ℝ)) / 50)) := by
    unfold thr
    rw [Real.rpow_def_of_pos (by norm_num)]
  rw [hthr]
  have hu2 : 0.6 * (m : ℝ) ≤ Real.log 2 * ((49 * (m : ℝ)) / 50) := by nlinarith
  nlinarith

/-! ## Non-dropping visits have at least `3k/5` odd steps -/

theorem fac_nonneg (n : ℕ) : 0 ≤ fac n := by
  unfold fac
  split_ifs
  · positivity
  · norm_num

theorem fac_le {n : ℕ} {Y : ℝ} (hY : 0 < Y) (hn : Y < n) : fac n ≤ 1 + 1 / (3 * Y) := by
  unfold fac
  have h1 : 1 / (3 * (n : ℝ)) ≤ 1 / (3 * Y) :=
    one_div_le_one_div_of_le (by positivity) (by linarith)
  have h2 : 0 ≤ 1 / (3 * Y) := by positivity
  split_ifs
  · linarith
  · linarith

theorem exp_half_lt_two : Real.exp (1 / 2) < 2 := by
  refine lt_of_not_ge fun hc => ?_
  have h1 : Real.exp (1 / 2) ^ 2 = Real.exp 1 := by
    rw [← Real.exp_nat_mul]; norm_num
  have h2 := Real.exp_one_lt_d9
  nlinarith

theorem prod_fac_le_two {x : ℕ → ℕ} {m : ℕ} (hm : 98 ≤ m) {t : ℕ}
    (hY : ∀ i < m + 1, thr m < x (t + i)) :
    ∏ i ∈ Finset.range (m + 1), fac (x (t + i)) ≤ 2 := by
  have hpos := thr_pos m
  have h1 : ∏ i ∈ Finset.range (m + 1), fac (x (t + i)) ≤
      ∏ _i ∈ Finset.range (m + 1), (1 + 1 / (3 * thr m)) :=
    Finset.prod_le_prod₀ (fun i _ => fac_nonneg (x (t + i)))
      (fun i hi => fac_le hpos (hY i (Finset.mem_range.mp hi)))
  rw [Finset.prod_const, Finset.card_range] at h1
  have hu : 0 ≤ 1 / (3 * thr m) := by positivity
  have h2 : (1 + 1 / (3 * thr m)) ^ (m + 1) ≤ Real.exp (1 / 2) := by
    calc (1 + 1 / (3 * thr m)) ^ (m + 1)
        ≤ Real.exp (1 / (3 * thr m)) ^ (m + 1) := by
          apply pow_le_pow_left₀ (by positivity)
          linarith [Real.add_one_le_exp (1 / (3 * thr m))]
      _ = Real.exp (((m + 1 : ℕ) : ℝ) * (1 / (3 * thr m))) := by rw [← Real.exp_nat_mul]
      _ ≤ Real.exp (1 / 2) := by
          apply Real.exp_le_exp.mpr
          have := two_mul_succ_le_thr hm
          push_cast
          rw [mul_one_div, div_le_div_iff₀ (by positivity) (by norm_num)]
          nlinarith
  linarith [exp_half_lt_two]

theorem odd_count_ge {x : ℕ → ℕ} (h : IsOrbit x) {m : ℕ} (hm : 98 ≤ m) {t : ℕ}
    (ht : x t < 2 ^ (m + 1)) (hY : ∀ i < m + 2, thr m < x (t + i)) :
    3 * (m + 1) ≤ 5 * oddWin x t (m + 1) := by
  set o := oddWin x t (m + 1) with ho
  have hprod := prod_fac_le_two (x := x) hm (t := t) (fun i hi => hY i (by omega))
  have hid := forcing_identity h t (m + 1)
  have h3o : (0 : ℝ) < 3 ^ o := by positivity
  have hxt : (x t : ℝ) < 2 ^ (m + 1) := by exact_mod_cast ht
  have hlt : (x (t + (m + 1)) : ℝ) < 2 * 3 ^ o := by
    rw [hid]
    have hP : 0 ≤ ∏ i ∈ Finset.range (m + 1), fac (x (t + i)) :=
      Finset.prod_nonneg (fun i _ => fac_nonneg _)
    have h2 : (0 : ℝ) < 2 ^ (m + 1) := by positivity
    calc (x t : ℝ) * 3 ^ o / 2 ^ (m + 1) * ∏ i ∈ Finset.range (m + 1), fac (x (t + i))
        ≤ (x t : ℝ) * 3 ^ o / 2 ^ (m + 1) * 2 := by gcongr
      _ < 2 * 3 ^ o := by
          rw [div_mul_eq_mul_div, div_lt_iff₀ h2]
          nlinarith
  have hYlt : thr m < 2 * 3 ^ o := (hY (m + 1) (by omega)).trans hlt
  have hpow : (2 : ℝ) ^ (49 * m) < (2 * 3 ^ o) ^ 50 := by
    rw [← thr_pow_fifty]
    exact pow_lt_pow_left₀ hYlt (thr_pos m).le (by norm_num)
  have hnat : 2 ^ (49 * m) < 2 ^ 50 * 3 ^ (50 * o) := by
    have h1 : (2 : ℝ) ^ (49 * m) < 2 ^ 50 * 3 ^ (50 * o) := by
      calc (2 : ℝ) ^ (49 * m) < (2 * 3 ^ o) ^ 50 := hpow
        _ = 2 ^ 50 * 3 ^ (50 * o) := by rw [mul_pow, ← pow_mul, mul_comm o 50]
    exact_mod_cast h1
  refine le_of_not_gt fun hcon => ?_
  have h5 : 3 ^ (50 * o) ≤ 2 ^ (48 * m + 32) := by
    calc 3 ^ (50 * o) ≤ 3 ^ (5 * (6 * m + 4)) := by
          apply Nat.pow_le_pow_right (by norm_num); omega
      _ = (3 ^ 5) ^ (6 * m + 4) := by rw [pow_mul]
      _ ≤ (2 ^ 8) ^ (6 * m + 4) := Nat.pow_le_pow_left (by norm_num) _
      _ = 2 ^ (48 * m + 32) := by rw [← pow_mul]; ring_nf
  have h6 : 2 ^ (49 * m) < 2 ^ (48 * m + 82) := by
    calc 2 ^ (49 * m) < 2 ^ 50 * 3 ^ (50 * o) := hnat
      _ ≤ 2 ^ 50 * 2 ^ (48 * m + 32) := Nat.mul_le_mul_left _ h5
      _ = 2 ^ (48 * m + 82) := by rw [← pow_add]; ring_nf
  have := (Nat.pow_lt_pow_iff_right (by norm_num : 1 < 2)).mp h6
  omega

/-! ## The occupancy bound -/

theorem fin_preimage {x : ℕ → ℕ} (h : IsOrbit x) (B : Finset ℕ) : {t | x t ∈ B}.Finite :=
  B.finite_toSet.preimage h.2.2.injOn

theorem shellVisits_finite {x : ℕ → ℕ} (h : IsOrbit x) (m : ℕ) : (shellVisits x m).Finite := by
  convert fin_preimage h (Finset.Ico (2 ^ m) (2 ^ (m + 1))) using 1
  ext t
  simp [shellVisits]

/-- The parity word of the window `x_t, …, x_{t+k-1}`. -/
def parityWord (x : ℕ → ℕ) (k t : ℕ) : Fin k → Fin 2 :=
  fun i => ⟨x (t + i) % 2, Nat.mod_lt _ (by norm_num)⟩

theorem sum_parityWord (x : ℕ → ℕ) (k t : ℕ) :
    ∑ i, (parityWord x k t i : ℕ) = oddWin x t k := by
  unfold oddWin parityWord
  rw [Finset.sum_range (fun i => x (t + i) % 2)]

/-- The number of times `t` with `x_t ≤ Y`, for `Y ≥ 0`, is at most `Y`. -/
theorem card_le_thr {x : ℕ → ℕ} (h : IsOrbit x) (Y : ℝ) (hY : 0 ≤ Y) :
    ∃ Z : Finset ℕ, (∀ a, a ∈ Z ↔ (x a : ℝ) ≤ Y) ∧ (Z.card : ℝ) ≤ Y := by
  refine ⟨(fin_preimage h (Finset.Icc 1 ⌊Y⌋₊)).toFinset, ?_, ?_⟩
  · intro a
    have := h.1 a
    simp only [Set.Finite.mem_toFinset, Set.mem_ofPred_eq, Finset.mem_Icc]
    constructor
    · intro ⟨_, h2⟩
      exact (Nat.cast_le.mpr h2).trans (Nat.floor_le hY)
    · intro h2
      exact ⟨this, Nat.le_floor h2⟩
  · have hc : (fin_preimage h (Finset.Icc 1 ⌊Y⌋₊)).toFinset.card ≤ ⌊Y⌋₊ := by
      calc _ ≤ (Finset.Icc 1 ⌊Y⌋₊).card := by
            apply Finset.card_le_card_of_injOn x
            · intro a ha
              simpa using ha
            · exact h.2.2.injOn
        _ = ⌊Y⌋₊ := by simp
    exact (Nat.cast_le.mpr hc).trans (Nat.floor_le hY)

theorem occupancy_bound {x : ℕ → ℕ} (h : IsOrbit x) {m : ℕ} (hm : 98 ≤ m) :
    ((shellVisits x m).ncard : ℝ) ≤ (m + 3) * thr m := by
  classical
  have hfin := shellVisits_finite h m
  set Y := thr m with hYdef
  have hYpos : 0 < Y := thr_pos m
  rw [Set.ncard_eq_toFinset_card _ hfin]
  set A := hfin.toFinset with hA
  have hmemA : ∀ t, t ∈ A ↔ 2 ^ m ≤ x t ∧ x t < 2 ^ (m + 1) := by
    intro t; simp [hA, shellVisits]
  set drop : ℕ → Prop := fun t => ∃ s ∈ Finset.Icc 1 (m + 1), (x (t + s) : ℝ) ≤ Y with hdrop
  have hsplit := Finset.card_filter_add_card_filter_not (s := A) drop
  obtain ⟨Z, hZ, hZc⟩ := card_le_thr h Y hYpos.le
  -- dropping starts
  have hD : (A.filter drop).card ≤ Z.card * (m + 1) := by
    calc (A.filter drop).card
        ≤ ((Z ×ˢ Finset.Icc 1 (m + 1)).image fun p => p.1 - p.2).card := by
          apply Finset.card_le_card
          intro t ht
          obtain ⟨s, hs, hxs⟩ := (Finset.mem_filter.mp ht).2
          rw [Finset.mem_image]
          refine ⟨(t + s, s), ?_, by simp⟩
          rw [Finset.mem_product]
          exact ⟨(hZ _).mpr hxs, hs⟩
      _ ≤ (Z ×ˢ Finset.Icc 1 (m + 1)).card := Finset.card_image_le
      _ = Z.card * (m + 1) := by simp
  -- non-dropping starts
  have hE : (A.filter fun t => ¬ drop t).card < 2 * Y := by
    have hk : 0 < m + 1 := by omega
    set W := (Finset.univ : Finset (Fin (m + 1) → Fin 2)).filter
      fun w => 3 * (m + 1) ≤ 5 * ∑ i, (w i : ℕ) with hW
    have hinj : (A.filter fun t => ¬ drop t).card ≤ W.card := by
      apply Finset.card_le_card_of_injOn (parityWord x (m + 1))
      · intro t ht
        obtain ⟨htA, htd⟩ := Finset.mem_filter.mp ht
        obtain ⟨h1, h2⟩ := (hmemA t).mp htA
        have hY : ∀ i < m + 2, Y < x (t + i) := by
          intro i hi
          rcases Nat.eq_zero_or_pos i with rfl | hi0
          · simp only [add_zero]
            have : (2 : ℝ) ^ m ≤ x t := by exact_mod_cast h1
            exact (thr_lt_two_pow (by omega)).trans_le this
          · exact lt_of_not_ge fun hle => htd ⟨i, Finset.mem_Icc.mpr ⟨hi0, by omega⟩, hle⟩
        have := odd_count_ge h hm h2 hY
        rw [Finset.mem_coe, hW, Finset.mem_filter]
        exact ⟨Finset.mem_univ _, by rw [sum_parityWord]; exact this⟩
      · intro t ht t' ht' heq
        obtain ⟨h1, h2⟩ := (hmemA t).mp (Finset.mem_filter.mp ht).1
        obtain ⟨h1', h2'⟩ := (hmemA t').mp (Finset.mem_filter.mp ht').1
        have hdiv := word_congr h (m + 1) t t' (fun i hi => by
          have := congrFun heq ⟨i, hi⟩
          simpa [parityWord] using congrArg Fin.val this)
        have habs : |(x t : ℤ) - x t'| < 2 ^ (m + 1) := by
          rw [abs_lt]
          have a1 : (2 ^ m : ℤ) ≤ x t := by exact_mod_cast h1
          have a2 : (x t : ℤ) < 2 ^ (m + 1) := by exact_mod_cast h2
          have a3 : (2 ^ m : ℤ) ≤ x t' := by exact_mod_cast h1'
          have a4 : (x t' : ℤ) < 2 ^ (m + 1) := by exact_mod_cast h2'
          rw [pow_succ] at a2 a4 ⊢
          constructor <;> linarith
        have := Int.eq_zero_of_abs_lt_dvd hdiv habs
        exact h.2.2 (by omega)
    have hW50 := card_words_lt hk (k := m + 1)
    have hlt : (W.card : ℝ) < 2 * Y := by
      refine lt_of_pow_lt_pow_left₀ 50 (by positivity) ?_
      have h1 : W.card ^ 50 < 2 ^ 50 * 2 ^ (49 * m) := by
        calc W.card ^ 50 < 2 ^ (49 * (m + 1)) := hW50
          _ ≤ 2 ^ 50 * 2 ^ (49 * m) := by
            rw [← pow_add]
            exact Nat.pow_le_pow_right (by norm_num) (by omega)
      have h2 : (W.card : ℝ) ^ 50 < 2 ^ 50 * 2 ^ (49 * m) := by exact_mod_cast h1
      rw [mul_pow, hYdef, thr_pow_fifty]
      exact h2
    exact lt_of_le_of_lt (Nat.cast_le.mpr hinj) hlt
  have hDr : ((A.filter drop).card : ℝ) ≤ Y * (m + 1) := by
    calc ((A.filter drop).card : ℝ) ≤ (Z.card : ℝ) * (m + 1) := by exact_mod_cast hD
      _ ≤ Y * (m + 1) := by gcongr
  have hsplit' : ((A.filter drop).card : ℝ) + ((A.filter fun t => ¬ drop t).card : ℝ) = A.card := by
    exact_mod_cast hsplit
  nlinarith

/-! ## The counting bound -/

theorem finite_lt {x : ℕ → ℕ} (h : IsOrbit x) (N : ℕ) : {t | x t < N}.Finite := by
  convert fin_preimage h (Finset.range N) using 1
  ext t
  simp

theorem shell_card_le {x : ℕ → ℕ} (h : IsOrbit x) (m : ℕ) : (shellVisits x m).ncard ≤ 2 ^ m := by
  rw [Set.ncard_eq_toFinset_card _ (shellVisits_finite h m)]
  calc _ ≤ (Finset.Ico (2 ^ m) (2 ^ (m + 1))).card := by
        apply Finset.card_le_card_of_injOn x
        · intro t ht
          simpa [shellVisits] using ht
        · exact h.2.2.injOn
    _ = 2 ^ m := by rw [Nat.card_Ico, pow_succ]; omega

theorem cumulative_le {x : ℕ → ℕ} (h : IsOrbit x) (M : ℕ) :
    {t | x t < 2 ^ M}.ncard ≤ ∑ m ∈ Finset.range M, (shellVisits x m).ncard := by
  induction M with
  | zero =>
    have : {t | x t < 2 ^ 0} = ∅ := by
      ext t; have := h.1 t; simp; omega
    rw [this]; simp
  | succ M ih =>
    rw [Finset.sum_range_succ]
    have hsub : {t | x t < 2 ^ (M + 1)} ⊆ {t | x t < 2 ^ M} ∪ shellVisits x M := by
      intro t ht
      simp only [Set.mem_ofPred_eq] at ht
      by_cases hc : x t < 2 ^ M
      · exact Or.inl hc
      · exact Or.inr ⟨by omega, ht⟩
    calc {t | x t < 2 ^ (M + 1)}.ncard
        ≤ ({t | x t < 2 ^ M} ∪ shellVisits x M).ncard :=
          Set.ncard_le_ncard hsub ((finite_lt h _).union (shellVisits_finite h M))
      _ ≤ {t | x t < 2 ^ M}.ncard + (shellVisits x M).ncard := Set.ncard_union_le _ _
      _ ≤ _ := by omega

/-- The growth ratio `2^(49/50)` of the thresholds. -/
noncomputable def rat : ℝ := (2 : ℝ) ^ ((49 : ℝ) / 50)

theorem one_lt_rat : 1 < rat := Real.one_lt_rpow (by norm_num) (by norm_num)

theorem thr_eq_rat_pow (m : ℕ) : thr m = rat ^ m := by
  unfold thr rat
  rw [← Real.rpow_natCast, ← Real.rpow_mul (by norm_num)]
  ring_nf

theorem one_le_thr (m : ℕ) : 1 ≤ thr m := by
  rw [thr_eq_rat_pow]
  exact one_le_pow₀ one_lt_rat.le

/-- Every shell obeys the occupancy bound up to the constant `2^98`. -/
theorem shell_le_all {x : ℕ → ℕ} (h : IsOrbit x) (m : ℕ) :
    ((shellVisits x m).ncard : ℝ) ≤ 2 ^ 98 * ((m + 3) * thr m) := by
  by_cases hm : 98 ≤ m
  · have := occupancy_bound h hm
    have h1 : (1 : ℝ) ≤ 2 ^ 98 := one_le_pow₀ (by norm_num)
    have h2 : 0 ≤ ((m : ℝ) + 3) * thr m := by have := thr_pos m; positivity
    nlinarith
  · have h1 : ((shellVisits x m).ncard : ℝ) ≤ 2 ^ m := by exact_mod_cast shell_card_le h m
    have h2 : (2 : ℝ) ^ m ≤ 2 ^ 98 := pow_le_pow_right₀ (by norm_num) (by omega)
    have h3 : (1 : ℝ) ≤ ((m : ℝ) + 3) * thr m := by
      have := one_le_thr m
      have : (1 : ℝ) ≤ (m : ℝ) + 3 := by linarith [(Nat.cast_nonneg m : (0 : ℝ) ≤ m)]
      nlinarith
    nlinarith

/-- The absolute constant of the counting bound. -/
noncomputable def constC : ℝ := 3 * 2 ^ 98 * (rat / (rat - 1))

theorem rat_pow_le {Y : ℝ} (L : ℕ) (hL : (2 : ℝ) ^ L ≤ Y) : rat ^ L ≤ Y ^ ((49 : ℝ) / 50) := by
  have h2 : rat ^ L = ((2 : ℝ) ^ L) ^ ((49 : ℝ) / 50) := by
    rw [← thr_eq_rat_pow]
    unfold thr
    rw [← Real.rpow_natCast, ← Real.rpow_mul (by norm_num)]
    ring_nf
  rw [h2]
  exact Real.rpow_le_rpow (by positivity) hL (by norm_num)

theorem countingBound_const {x : ℕ → ℕ} (h : IsOrbit x) : countingBound constC x := by
  intro Y hY
  have hY0 : 0 < Y := by linarith
  have hfloor : ⌊Y⌋₊ ≠ 0 := by
    have : 2 ≤ ⌊Y⌋₊ := Nat.le_floor (by exact_mod_cast hY)
    omega
  set L := Nat.log 2 ⌊Y⌋₊ with hLdef
  have hpowL : (2 : ℝ) ^ L ≤ Y := by
    have h1 : 2 ^ L ≤ ⌊Y⌋₊ := Nat.pow_log_le_self 2 hfloor
    calc (2 : ℝ) ^ L = ((2 ^ L : ℕ) : ℝ) := by push_cast; rfl
      _ ≤ (⌊Y⌋₊ : ℝ) := by exact_mod_cast h1
      _ ≤ Y := Nat.floor_le hY0.le
  have hsub : belowVisits x Y ⊆ {t | x t < 2 ^ (L + 1)} := by
    intro t ht
    have h1 : x t ≤ ⌊Y⌋₊ := Nat.le_floor (le_of_lt ht)
    exact h1.trans_lt (Nat.lt_pow_succ_log_self (by norm_num) _)
  have hfin : (belowVisits x Y).Finite := (finite_lt h _).subset hsub
  refine ⟨hfin, ?_⟩
  have hcard : (belowVisits x Y).ncard ≤ ∑ m ∈ Finset.range (L + 1), (shellVisits x m).ncard :=
    (Set.ncard_le_ncard hsub (finite_lt h _)).trans (cumulative_le h _)
  have hr := one_lt_rat
  have hr1 : 0 < rat - 1 := by linarith
  have hsum : ∑ m ∈ Finset.range (L + 1), ((shellVisits x m).ncard : ℝ) ≤
      2 ^ 98 * ((L + 3) * (rat ^ L * (rat / (rat - 1)))) := by
    calc ∑ m ∈ Finset.range (L + 1), ((shellVisits x m).ncard : ℝ)
        ≤ ∑ m ∈ Finset.range (L + 1), 2 ^ 98 * (((L : ℝ) + 3) * rat ^ m) := by
          apply Finset.sum_le_sum
          intro m hm
          have hmL : (m : ℝ) ≤ L := by exact_mod_cast Finset.mem_range_succ_iff.mp hm
          have := shell_le_all h m
          rw [thr_eq_rat_pow] at this
          have h3 : ((m : ℝ) + 3) * rat ^ m ≤ ((L : ℝ) + 3) * rat ^ m := by
            have : 0 ≤ rat ^ m := by positivity
            nlinarith
          nlinarith
      _ = 2 ^ 98 * (((L : ℝ) + 3) * ∑ m ∈ Finset.range (L + 1), rat ^ m) := by
          rw [← Finset.mul_sum, ← Finset.mul_sum]
      _ ≤ 2 ^ 98 * (((L : ℝ) + 3) * (rat ^ L * (rat / (rat - 1)))) := by
          have hg : ∑ m ∈ Finset.range (L + 1), rat ^ m ≤ rat ^ L * (rat / (rat - 1)) := by
            rw [geom_sum_eq hr.ne' (L + 1), div_le_iff₀ hr1, pow_succ]
            have : 0 < rat ^ L := by positivity
            field_simp
            linarith
          gcongr
  have hL3 : (L : ℝ) + 3 ≤ 3 * (1 + Real.log Y) := by
    have hlog2 : (1 : ℝ) / 2 < Real.log 2 := by linarith [Real.log_two_gt_d9]
    have h1 : (L : ℝ) * Real.log 2 ≤ Real.log Y := by
      rw [← Real.log_pow]
      exact Real.log_le_log (by positivity) hpowL
    have h2 : 0 ≤ Real.log Y := Real.log_nonneg (by linarith)
    have : (0 : ℝ) ≤ L := Nat.cast_nonneg L
    nlinarith
  calc ((belowVisits x Y).ncard : ℝ)
      ≤ ∑ m ∈ Finset.range (L + 1), ((shellVisits x m).ncard : ℝ) := by exact_mod_cast hcard
    _ ≤ 2 ^ 98 * ((L + 3) * (rat ^ L * (rat / (rat - 1)))) := hsum
    _ ≤ 2 ^ 98 * ((3 * (1 + Real.log Y)) * (Y ^ ((49 : ℝ) / 50) * (rat / (rat - 1)))) := by
        have hrr : 0 ≤ rat / (rat - 1) := by positivity
        have := rat_pow_le L hpowL
        have hl : 0 ≤ Real.log Y := Real.log_nonneg (by linarith)
        gcongr
    _ = constC * Y ^ ((49 : ℝ) / 50) * (1 + Real.log Y) := by unfold constC; ring

/-! ## Summability of the reciprocals -/

/-- The ratio `2^(49/50) / 2 = 2^(-1/50)` of the shell series. -/
noncomputable def qrat : ℝ := rat / 2

theorem qrat_pos : 0 < qrat := by
  have := one_lt_rat
  unfold qrat; positivity

theorem qrat_lt_one : qrat < 1 := by
  unfold qrat rat
  have : (2 : ℝ) ^ ((49 : ℝ) / 50) < 2 ^ (1 : ℝ) :=
    Real.rpow_lt_rpow_of_exponent_lt (by norm_num) (by norm_num)
  rw [Real.rpow_one] at this
  linarith

theorem summable_shell_series : Summable fun m : ℕ => ((m : ℝ) + 3) * qrat ^ m := by
  have h1 := summable_pow_mul_geometric_of_norm_lt_one 1 (r := qrat)
    (by rw [Real.norm_of_nonneg qrat_pos.le]; exact qrat_lt_one)
  have h2 := summable_geometric_of_lt_one qrat_pos.le qrat_lt_one
  have := h1.add (h2.mul_left 3)
  refine this.congr fun m => ?_
  ring

theorem reciprocal_partial_le {x : ℕ → ℕ} (h : IsOrbit x) (u : Finset ℕ) :
    ∑ t ∈ u, 1 / (x t : ℝ) ≤ 2 ^ 98 * ∑' m : ℕ, ((m : ℝ) + 3) * qrat ^ m := by
  classical
  set g : ℕ → ℕ := fun t => Nat.log 2 (x t) with hg
  set M := u.sup g with hM
  have hmaps : ∀ t ∈ u, g t ∈ Finset.range (M + 1) := fun t ht =>
    Finset.mem_range.mpr (Nat.lt_succ_of_le (Finset.le_sup (f := g) ht))
  rw [← Finset.sum_fiberwise_of_maps_to hmaps]
  have hq := summable_shell_series
  calc ∑ m ∈ Finset.range (M + 1), ∑ t ∈ u with g t = m, 1 / (x t : ℝ)
      ≤ ∑ m ∈ Finset.range (M + 1), 2 ^ 98 * (((m : ℝ) + 3) * qrat ^ m) := by
        apply Finset.sum_le_sum
        intro m _
        have hterm : ∀ t ∈ u.filter (fun t => g t = m), 1 / (x t : ℝ) ≤ 1 / 2 ^ m := by
          intro t ht
          have hgt : Nat.log 2 (x t) = m := (Finset.mem_filter.mp ht).2
          have hx0 : x t ≠ 0 := (h.1 t).ne'
          have h1 : 2 ^ m ≤ x t := hgt ▸ Nat.pow_log_le_self 2 hx0
          have h2 : (2 : ℝ) ^ m ≤ x t := by exact_mod_cast h1
          exact one_div_le_one_div_of_le (by positivity) h2
        have hcard : ((u.filter fun t => g t = m).card : ℝ) ≤ ((shellVisits x m).ncard : ℝ) := by
          have hsub : ((u.filter fun t => g t = m : Finset ℕ) : Set ℕ) ⊆ shellVisits x m := by
            intro t ht
            have hgt : Nat.log 2 (x t) = m := (Finset.mem_filter.mp ht).2
            have hx0 : x t ≠ 0 := (h.1 t).ne'
            exact ⟨hgt ▸ Nat.pow_log_le_self 2 hx0, hgt ▸ Nat.lt_pow_succ_log_self (by norm_num) _⟩
          have := Set.ncard_le_ncard hsub (shellVisits_finite h m)
          rw [Set.ncard_coe_finset] at this
          exact_mod_cast this
        calc ∑ t ∈ u with g t = m, 1 / (x t : ℝ)
            ≤ ∑ _t ∈ u.filter (fun t => g t = m), 1 / (2 : ℝ) ^ m := Finset.sum_le_sum hterm
          _ = (u.filter fun t => g t = m).card * (1 / (2 : ℝ) ^ m) := by simp
          _ ≤ ((shellVisits x m).ncard : ℝ) * (1 / (2 : ℝ) ^ m) := by gcongr
          _ ≤ 2 ^ 98 * (((m : ℝ) + 3) * thr m) * (1 / (2 : ℝ) ^ m) := by
              gcongr
              exact shell_le_all h m
          _ = 2 ^ 98 * (((m : ℝ) + 3) * qrat ^ m) := by
              rw [thr_eq_rat_pow]
              unfold qrat
              rw [div_pow]
              field_simp
    _ = 2 ^ 98 * ∑ m ∈ Finset.range (M + 1), ((m : ℝ) + 3) * qrat ^ m := by
        rw [Finset.mul_sum]
    _ ≤ 2 ^ 98 * ∑' m : ℕ, ((m : ℝ) + 3) * qrat ^ m := by
        gcongr
        exact hq.sum_le_tsum _ (fun m _ => by have := qrat_pos; positivity)

theorem reciprocal_summable {x : ℕ → ℕ} (h : IsOrbit x) : reciprocalSummable x := by
  apply summable_of_sum_le (c := 2 ^ 98 * ∑' m : ℕ, ((m : ℝ) + 3) * qrat ^ m)
  · intro t; positivity
  · exact reciprocal_partial_le h

/-! ## Forcing convergence -/

/-- The product `∏_{i<L, x_i odd} (1 + 1/(3 x_i))`, so that
`n + S_L = x_0 * prodFac x L`. -/
noncomputable def prodFac (x : ℕ → ℕ) (L : ℕ) : ℝ :=
  ∏ i ∈ Finset.range L, fac (x i)

theorem one_le_fac (n : ℕ) : 1 ≤ fac n := by
  unfold fac
  split_ifs
  · have : 0 ≤ 1 / (3 * (n : ℝ)) := by positivity
    linarith
  · exact le_rfl

theorem fac_le_exp (n : ℕ) : fac n ≤ Real.exp (1 / (3 * (n : ℝ))) := by
  unfold fac
  have h : 0 ≤ 1 / (3 * (n : ℝ)) := by positivity
  split_ifs
  · linarith [Real.add_one_le_exp (1 / (3 * (n : ℝ)))]
  · linarith [Real.add_one_le_exp (1 / (3 * (n : ℝ)))]

theorem oddCount_eq (x : ℕ → ℕ) (L : ℕ) : oddCount x L = oddWin x 0 L := by
  unfold oddCount oddWin
  rw [Finset.card_filter]
  apply Finset.sum_congr rfl
  intro i _
  rw [zero_add]
  rcases Nat.mod_two_eq_zero_or_one (x i) with h0 | h1
  · simp [Nat.odd_iff, h0]
  · simp [Nat.odd_iff, h1]

theorem P_pos (x : ℕ → ℕ) (L : ℕ) : 0 < P x L := by
  unfold P; positivity

theorem x_div_P {x : ℕ → ℕ} (h : IsOrbit x) (L : ℕ) :
    (x L : ℝ) / P x L = x 0 * prodFac x L := by
  have hid := forcing_identity h 0 L
  simp only [zero_add] at hid
  have hP := P_pos x L
  rw [div_eq_iff hP.ne', hid, prodFac]
  unfold P
  rw [oddCount_eq]
  field_simp

theorem prodFac_mono (x : ℕ → ℕ) : Monotone (prodFac x) := by
  apply monotone_nat_of_le_succ
  intro L
  unfold prodFac
  rw [Finset.prod_range_succ]
  have h1 : 0 ≤ ∏ i ∈ Finset.range L, fac (x i) :=
    Finset.prod_nonneg (fun i _ => (zero_le_one.trans (one_le_fac _)))
  have := one_le_fac (x L)
  nlinarith

theorem prodFac_le {x : ℕ → ℕ} (h : IsOrbit x) (L : ℕ) :
    prodFac x L ≤ Real.exp (∑' i : ℕ, 1 / (3 * (x i : ℝ))) := by
  have hs : Summable fun i : ℕ => 1 / (3 * (x i : ℝ)) := by
    have := (reciprocal_summable h).mul_left (1 / 3)
    refine this.congr fun i => ?_
    have : (x i : ℝ) ≠ 0 := by exact_mod_cast (h.1 i).ne'
    field_simp
  calc prodFac x L
      ≤ ∏ i ∈ Finset.range L, Real.exp (1 / (3 * (x i : ℝ))) :=
        Finset.prod_le_prod₀ (fun i _ => zero_le_one.trans (one_le_fac _))
          (fun i _ => fac_le_exp _)
    _ = Real.exp (∑ i ∈ Finset.range L, 1 / (3 * (x i : ℝ))) := by rw [Real.exp_sum]
    _ ≤ Real.exp (∑' i : ℕ, 1 / (3 * (x i : ℝ))) := by
        apply Real.exp_le_exp.mpr
        exact hs.sum_le_tsum _ (fun i _ => by positivity)

theorem forcing_convergence {x : ℕ → ℕ} (h : IsOrbit x) : forcingConvergence x := by
  have hbdd : BddAbove (Set.range (prodFac x)) := ⟨_, by
    rintro _ ⟨L, rfl⟩
    exact prodFac_le h L⟩
  have hlim := tendsto_atTop_ciSup (prodFac_mono x) hbdd
  have hx0 : (0 : ℝ) < x 0 := by exact_mod_cast h.1 0
  have hS : ∀ L, S x L = x 0 * prodFac x L - x 0 := fun L => by
    unfold S; rw [x_div_P h]
  refine ⟨⟨x 0 * (⨆ L, prodFac x L) - x 0, ?_⟩, ?_⟩
  · have : S x = fun L => x 0 * prodFac x L - x 0 := funext hS
    rw [this]
    exact (hlim.const_mul _).sub_const _
  · set B := Real.exp (∑' i : ℕ, 1 / (3 * (x i : ℝ))) with hB
    have hBpos : 0 < B := Real.exp_pos _
    have hxinf : Tendsto (fun L => (x L : ℝ)) atTop atTop :=
      tendsto_natCast_atTop_atTop.comp h.2.2.nat_tendsto_atTop
    have h1 : Tendsto (fun L => (x L : ℝ) / (x 0 * B)) atTop atTop :=
      hxinf.atTop_div_const (by positivity)
    refine tendsto_atTop_mono (fun L => ?_) h1
    have hpf : 0 < prodFac x L :=
      Finset.prod_pos (fun i _ => zero_lt_one.trans_le (one_le_fac _))
    have hPL : P x L = x L / (x 0 * prodFac x L) := by
      rw [← x_div_P h L]
      have := P_pos x L
      have hxL : (x L : ℝ) ≠ 0 := by exact_mod_cast (h.1 L).ne'
      field_simp
    rw [hPL]
    exact div_le_div_of_nonneg_left (Nat.cast_nonneg _) (by positivity)
      (mul_le_mul_of_nonneg_left (prodFac_le h L) hx0.le)

theorem claim : statement := by
  refine ⟨?_, ⟨constC, fun x h => countingBound_const h⟩, ?_⟩
  · intro x h m hm
    exact ⟨shellVisits_finite h m, occupancy_bound h hm⟩
  · intro x h
    exact ⟨reciprocal_summable h, forcing_convergence h⟩

end Collatz.L4706
