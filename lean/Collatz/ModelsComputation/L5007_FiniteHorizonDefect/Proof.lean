/-
Collatz/ModelsComputation/L5007_FiniteHorizonDefect/Proof.lean -- proof of
claim L5007.

Wiki claim: wiki/theory/models_computation/annular_gluing/L5007_finite_horizon_defect
(see Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Syracuse basics: `2^a(n) * S n = 3n+1`, `S n` odd, `a(n) >= 1` for odd
  `n`, and `S 1 = 1`, `a(1) = 2`.
* Window lemmas: for odd `n` the partial sums satisfy `A_s >= s` and
  grow by at least one per step, the horizon is `Nat.log 2 (n^c)`, and
  `A_u(n) <= H_c(n)` iff `u <= J_c(n)`; hence `Lambda_c(n)` dominates
  every walk value `19u/10 - A_u(n)` inside the window and is attained
  there (`le_finiteMax`, `exists_finiteMax`).
* Defect rewriting: the maximizer of `Lambda_c(S n)` gives
  `D = 19/10 - a + Lambda_c(S n) - Lambda_c(n) = walk_u(n) - Lambda_c(n)`
  for an index `u` with `A_u(n) <= a + H_c(S n)` (`defect_witness`).
* Size and location of positive defects: for `a >= 2`, `n >= 3` the
  window shrinks (`10^c <= 3^c 4^(c-1)`), so `X = 0`; for `a = 1` at most
  `c + 1` new indices are admitted and each walk increment is at most
  `9/10`, so `X <= 9(c+1)/10`; at `n = 1` the orbit is fixed and `X = 0`.
* The cumulative inequality is the exact one-step drop
  `V(n) - V(S n) >= 1 - 7 X(n)` for `n >= 3` (the integer comparison
  `10^70 < 3^70 2^123`), summed along the orbit prefix.
* Summability: reaching 1 makes the series a finite sum followed by
  zeros; conversely a summable series with no hit of 1 contradicts the
  cumulative inequality and `V >= 0`.
-/
import Collatz.ModelsComputation.L5007_FiniteHorizonDefect.Statement

namespace Collatz.L5007

/-! Syracuse basics -/

theorem two_pow_valuation_mul (n : ℕ) : 2 ^ valuation n * syracuse n = 3 * n + 1 :=
  two_pow_padicValNat_mul_oddPart (3 * n + 1)

theorem odd_syracuse (n : ℕ) : Odd (syracuse n) := by
  obtain ⟨k, w, hw, h⟩ := Nat.exists_eq_two_pow_mul_odd (n := 3 * n + 1) (by omega)
  have : syracuse n = w := by
    rw [syracuse, h, oddPart_two_pow_mul hw]
  rw [this]; exact hw

theorem odd_syracuse_iterate {n : ℕ} (hn : Odd n) (k : ℕ) : Odd (syracuse^[k] n) := by
  induction k with
  | zero => exact hn
  | succ k ih =>
    rw [Function.iterate_succ_apply']
    exact odd_syracuse _

theorem one_le_valuation {n : ℕ} (hn : Odd n) : 1 ≤ valuation n := by
  unfold valuation
  apply one_le_padicValNat_of_dvd (by omega)
  obtain ⟨j, hj⟩ := hn
  exact ⟨3 * j + 2, by omega⟩

theorem syracuse_one : syracuse 1 = 1 := by
  have := oddPart_two_pow_mul (k := 2) (w := 1) odd_one
  simpa [syracuse] using this

theorem valuation_one : valuation 1 = 2 := by
  have h := two_pow_valuation_mul 1
  rw [syracuse_one] at h
  have : (2:ℕ) ^ valuation 1 = 2 ^ 2 := by omega
  exact Nat.pow_right_injective (le_refl 2) this

theorem syracuse_iterate_one (k : ℕ) : syracuse^[k] 1 = 1 := by
  induction k with
  | zero => rfl
  | succ k ih => rw [Function.iterate_succ_apply', ih, syracuse_one]

/-! Partial sums -/

theorem partialSum_zero (n : ℕ) : partialSum n 0 = 0 := by
  simp [partialSum]

theorem partialSum_succ (n s : ℕ) :
    partialSum n (s + 1) = partialSum n s + valuation (syracuse^[s] n) := by
  simp [partialSum, Finset.sum_range_succ]

theorem partialSum_succ' (n s : ℕ) :
    partialSum n (s + 1) = valuation n + partialSum (syracuse n) s := by
  simp only [partialSum, Finset.sum_range_succ' _ s, Function.iterate_succ_apply, add_comm,
    Function.iterate_zero_apply]

theorem partialSum_mono (n : ℕ) : Monotone (partialSum n) :=
  monotone_nat_of_le_succ fun s => by rw [partialSum_succ]; omega

theorem partialSum_add_le {n : ℕ} (hn : Odd n) (s k : ℕ) :
    partialSum n s + k ≤ partialSum n (s + k) := by
  induction k with
  | zero => simp
  | succ k ih =>
    rw [← add_assoc, show s + (k + 1) = (s + k) + 1 from rfl, partialSum_succ]
    have := one_le_valuation (odd_syracuse_iterate hn (s + k))
    omega

theorem le_partialSum {n : ℕ} (hn : Odd n) (s : ℕ) : s ≤ partialSum n s := by
  simpa [partialSum_zero] using partialSum_add_le hn 0 s

/-! Horizons and windows -/

theorem horizon_eq (c n : ℕ) : horizon c n = Nat.log 2 (n ^ c) := by
  unfold horizon
  rw [← Real.natFloor_logb_natCast 2 (n ^ c)]
  push_cast
  rw [Real.logb_pow]

theorem pow_horizon_le (c : ℕ) {n : ℕ} (hn : 0 < n) : 2 ^ horizon c n ≤ n ^ c := by
  rw [horizon_eq]
  exact Nat.pow_log_le_self 2 (pow_pos hn c).ne'

theorem lt_pow_horizon (c n : ℕ) : n ^ c < 2 ^ (horizon c n + 1) := by
  rw [horizon_eq]
  exact Nat.lt_pow_succ_log_self (by norm_num) _

theorem le_horizon_of_pow_le {c n x : ℕ} (h : 2 ^ x ≤ n ^ c) : x ≤ horizon c n := by
  rw [horizon_eq]
  exact Nat.le_log_of_pow_le (by norm_num) h

theorem bddAbove_window {n : ℕ} (hn : Odd n) (c : ℕ) :
    BddAbove {s : ℕ | partialSum n s ≤ horizon c n} :=
  ⟨horizon c n, fun s hs => (le_partialSum hn s).trans hs⟩

theorem partialSum_le_iff {n : ℕ} (hn : Odd n) (c u : ℕ) :
    partialSum n u ≤ horizon c n ↔ u ≤ lastIndex c n := by
  constructor
  · intro h
    exact le_csSup (bddAbove_window hn c) h
  · intro h
    have hmem : lastIndex c n ∈ {s : ℕ | partialSum n s ≤ horizon c n} :=
      Nat.sSup_mem ⟨0, by simp [partialSum_zero]⟩ (bddAbove_window hn c)
    exact (partialSum_mono n h).trans hmem

theorem le_finiteMax {n : ℕ} (hn : Odd n) {c u : ℕ} (hu : partialSum n u ≤ horizon c n) :
    19 * (u : ℝ) / 10 - (partialSum n u : ℝ) ≤ finiteMax c n := by
  unfold finiteMax
  exact Finset.le_sup' (fun s : ℕ => 19 * (s : ℝ) / 10 - (partialSum n s : ℝ))
    (Finset.mem_range.mpr (Nat.lt_succ_of_le ((partialSum_le_iff hn c u).mp hu)))

theorem exists_finiteMax {n : ℕ} (hn : Odd n) (c : ℕ) :
    ∃ u, partialSum n u ≤ horizon c n ∧
      finiteMax c n = 19 * (u : ℝ) / 10 - (partialSum n u : ℝ) := by
  unfold finiteMax
  obtain ⟨u, hu, h⟩ := Finset.exists_mem_eq_sup' (⟨0, by simp⟩ : (Finset.range (lastIndex c n + 1)).Nonempty)
    (fun s : ℕ => 19 * (s : ℝ) / 10 - (partialSum n s : ℝ))
  exact ⟨u, (partialSum_le_iff hn c u).mpr (Nat.lt_succ_iff.mp (Finset.mem_range.mp hu)), h⟩

theorem finiteMax_nonneg {n : ℕ} (hn : Odd n) (c : ℕ) : 0 ≤ finiteMax c n := by
  have := le_finiteMax hn (c := c) (u := 0) (by simp [partialSum_zero])
  simpa [partialSum_zero] using this

/-! Size and location of positive defects -/

theorem ten_pow_le (d : ℕ) (hd : 7 ≤ d) : 10 ^ (d + 1) ≤ 3 ^ (d + 1) * 4 ^ d := by
  induction d, hd using Nat.le_induction with
  | base => norm_num
  | succ d hd ih =>
    calc 10 ^ (d + 1 + 1) = 10 * 10 ^ (d + 1) := by ring
      _ ≤ 10 * (3 ^ (d + 1) * 4 ^ d) := Nat.mul_le_mul_left _ ih
      _ ≤ 12 * (3 ^ (d + 1) * 4 ^ d) := Nat.mul_le_mul_right _ (by norm_num)
      _ = 3 ^ (d + 1 + 1) * 4 ^ (d + 1) := by ring

theorem shrink_pow {c n a s : ℕ} (hc : 8 ≤ c) (hn : 3 ≤ n) (ha : 2 ≤ a)
    (h : 2 ^ a * s = 3 * n + 1) : 2 ^ a * s ^ c ≤ n ^ c := by
  obtain ⟨d, rfl⟩ : ∃ d, c = d + 1 := ⟨c - 1, by omega⟩
  have h1 : 3 * (2 ^ a * s) ≤ 10 * n := by rw [h]; omega
  have h2 : (3 * (2 ^ a * s)) ^ (d + 1) ≤ (10 * n) ^ (d + 1) := Nat.pow_le_pow_left h1 _
  have h3 : 3 ^ (d + 1) * ((2 ^ a) ^ (d + 1) * s ^ (d + 1)) ≤
      3 ^ (d + 1) * (4 ^ d * n ^ (d + 1)) := by
    calc 3 ^ (d + 1) * ((2 ^ a) ^ (d + 1) * s ^ (d + 1))
        = (3 * (2 ^ a * s)) ^ (d + 1) := by rw [mul_pow, mul_pow]
      _ ≤ (10 * n) ^ (d + 1) := h2
      _ = 10 ^ (d + 1) * n ^ (d + 1) := by rw [mul_pow]
      _ ≤ (3 ^ (d + 1) * 4 ^ d) * n ^ (d + 1) :=
        Nat.mul_le_mul_right _ (ten_pow_le d (by omega))
      _ = 3 ^ (d + 1) * (4 ^ d * n ^ (d + 1)) := by ring
  have h4 := Nat.le_of_mul_le_mul_left h3 (by positivity)
  have h5 : 4 ^ d ≤ (2 ^ a) ^ d := by
    have : (4 : ℕ) ≤ 2 ^ a := by
      calc (4 : ℕ) = 2 ^ 2 := by norm_num
        _ ≤ 2 ^ a := Nat.pow_le_pow_right (by norm_num) ha
    exact Nat.pow_le_pow_left this d
  have h6 : (2 ^ a) ^ d * (2 ^ a * s ^ (d + 1)) ≤ (2 ^ a) ^ d * n ^ (d + 1) := by
    calc (2 ^ a) ^ d * (2 ^ a * s ^ (d + 1)) = (2 ^ a) ^ (d + 1) * s ^ (d + 1) := by ring
      _ ≤ 4 ^ d * n ^ (d + 1) := h4
      _ ≤ (2 ^ a) ^ d * n ^ (d + 1) := Nat.mul_le_mul_right _ h5
  exact Nat.le_of_mul_le_mul_left h6 (by positivity)

theorem horizon_shrink {c n : ℕ} (hc : 8 ≤ c) (hn : 3 ≤ n) (ha : 2 ≤ valuation n) :
    valuation n + horizon c (syracuse n) ≤ horizon c n := by
  have hs : 0 < syracuse n := (odd_syracuse n).pos
  apply le_horizon_of_pow_le
  calc 2 ^ (valuation n + horizon c (syracuse n))
      = 2 ^ valuation n * 2 ^ horizon c (syracuse n) := pow_add _ _ _
    _ ≤ 2 ^ valuation n * (syracuse n) ^ c :=
      Nat.mul_le_mul_left _ (pow_horizon_le c hs)
    _ ≤ n ^ c := shrink_pow hc hn ha (two_pow_valuation_mul n)

theorem horizon_syracuse_le {c n : ℕ} (ha : valuation n = 1) :
    horizon c (syracuse n) ≤ horizon c n + c := by
  have h := two_pow_valuation_mul n
  rw [ha] at h
  have hle : syracuse n ≤ 2 * n := by omega
  have h1 : (syracuse n) ^ c ≤ (2 * n) ^ c := Nat.pow_le_pow_left hle c
  have h2 := lt_pow_horizon c n
  have h3 := pow_horizon_le c (odd_syracuse n).pos
  have : 2 ^ horizon c (syracuse n) < 2 ^ (horizon c n + c + 1) := by
    calc 2 ^ horizon c (syracuse n) ≤ (syracuse n) ^ c := h3
      _ ≤ (2 * n) ^ c := h1
      _ = 2 ^ c * n ^ c := mul_pow _ _ _
      _ < 2 ^ c * 2 ^ (horizon c n + 1) := Nat.mul_lt_mul_of_pos_left h2 (by positivity)
      _ = 2 ^ (horizon c n + c + 1) := by ring
  have := (Nat.pow_lt_pow_iff_right (by norm_num : 1 < 2)).mp this
  omega

theorem defect_witness (c n : ℕ) :
    ∃ u, partialSum n u ≤ valuation n + horizon c (syracuse n) ∧
      19 / 10 - (valuation n : ℝ) + finiteMax c (syracuse n) - finiteMax c n =
        19 * (u : ℝ) / 10 - (partialSum n u : ℝ) - finiteMax c n := by
  obtain ⟨s, hs, hΛ⟩ := exists_finiteMax (odd_syracuse n) c
  refine ⟨s + 1, ?_, ?_⟩
  · rw [partialSum_succ']; omega
  · rw [hΛ, partialSum_succ']
    push_cast
    ring

theorem defect_eq_zero_of_shrink {c n : ℕ} (hn : Odd n)
    (h : valuation n + horizon c (syracuse n) ≤ horizon c n) : defect c n = 0 := by
  obtain ⟨u, hu, hD⟩ := defect_witness c n
  have hw := le_finiteMax hn (c := c) (u := u) (hu.trans h)
  unfold defect
  rw [hD]
  exact max_eq_left (by linarith)

theorem defect_le_of_valuation_one {c n : ℕ} (hn : Odd n) (ha : valuation n = 1) :
    defect c n ≤ 9 * ((c : ℝ) + 1) / 10 := by
  obtain ⟨u, hu, hD⟩ := defect_witness c n
  have hc0 : (0 : ℝ) ≤ 9 * ((c : ℝ) + 1) / 10 := by positivity
  unfold defect
  rw [hD]
  refine max_le hc0 ?_
  have hsh := horizon_syracuse_le (c := c) ha
  by_cases huJ : u ≤ lastIndex c n
  · have := le_finiteMax hn (c := c) (u := u) ((partialSum_le_iff hn c u).mpr huJ)
    linarith
  · have hJ1 : ¬ partialSum n (lastIndex c n + 1) ≤ horizon c n := fun h =>
      absurd ((partialSum_le_iff hn c _).mp h) (by omega)
    have hk := partialSum_add_le hn (lastIndex c n + 1) (u - (lastIndex c n + 1))
    have hu' : lastIndex c n + 1 + (u - (lastIndex c n + 1)) = u := by omega
    rw [hu'] at hk
    have hkc : u - (lastIndex c n + 1) ≤ c := by omega
    have hJle := le_finiteMax hn (c := c) (u := lastIndex c n)
      ((partialSum_le_iff hn c _).mpr le_rfl)
    have hAJ := partialSum_add_le hn (lastIndex c n) (u - lastIndex c n)
    have hu2 : lastIndex c n + (u - lastIndex c n) = u := by omega
    rw [hu2] at hAJ
    have hcast : ((u - lastIndex c n : ℕ) : ℝ) ≤ (c : ℝ) + 1 := by
      have : u - lastIndex c n ≤ c + 1 := by omega
      exact_mod_cast this
    have hAJ' : (partialSum n (lastIndex c n) : ℝ) + ((u - lastIndex c n : ℕ) : ℝ) ≤
        (partialSum n u : ℝ) := by exact_mod_cast hAJ
    have hucast : (u : ℝ) = (lastIndex c n : ℝ) + ((u - lastIndex c n : ℕ) : ℝ) := by
      have : u = lastIndex c n + (u - lastIndex c n) := by omega
      exact_mod_cast this
    nlinarith

theorem defect_one (c : ℕ) : defect c 1 = 0 := by
  unfold defect
  rw [syracuse_one, valuation_one]
  norm_num

theorem defect_facts {c n : ℕ} (hc : 8 ≤ c) (hn : Odd n) :
    defect c n ≤ 9 * ((c : ℝ) + 1) / 10 ∧ (0 < defect c n → padicValNat 2 (3 * n + 1) = 1) := by
  have hc0 : (0 : ℝ) ≤ 9 * ((c : ℝ) + 1) / 10 := by positivity
  by_cases h1 : n = 1
  · subst h1
    rw [defect_one]
    exact ⟨hc0, fun h => absurd h (lt_irrefl _)⟩
  have h3 : 3 ≤ n := by
    obtain ⟨j, hj⟩ := hn
    omega
  have ha := one_le_valuation hn
  by_cases h2 : 2 ≤ valuation n
  · rw [defect_eq_zero_of_shrink hn (horizon_shrink hc h3 h2)]
    exact ⟨hc0, fun h => absurd h (lt_irrefl _)⟩
  · have hv : valuation n = 1 := by omega
    exact ⟨defect_le_of_valuation_one hn hv, fun _ => hv⟩

/-! The cumulative inequality -/

theorem three_n_pow_le {n : ℕ} (hn : 3 ≤ n) : (3 * n + 1) ^ 70 ≤ 2 ^ 123 * n ^ 70 := by
  have h1 : 3 * (3 * n + 1) ≤ 10 * n := by omega
  have h2 : (3 * (3 * n + 1)) ^ 70 ≤ (10 * n) ^ 70 := Nat.pow_le_pow_left h1 70
  have h3 : 3 ^ 70 * (3 * n + 1) ^ 70 ≤ 3 ^ 70 * (2 ^ 123 * n ^ 70) := by
    calc 3 ^ 70 * (3 * n + 1) ^ 70 = (3 * (3 * n + 1)) ^ 70 := (mul_pow _ _ _).symm
      _ ≤ (10 * n) ^ 70 := h2
      _ = 10 ^ 70 * n ^ 70 := mul_pow _ _ _
      _ ≤ (3 ^ 70 * 2 ^ 123) * n ^ 70 := Nat.mul_le_mul_right _ (by norm_num)
      _ = 3 ^ 70 * (2 ^ 123 * n ^ 70) := by ring
  exact Nat.le_of_mul_le_mul_left h3 (by positivity)

theorem logb_three_n_le {n : ℕ} (hn : 3 ≤ n) :
    Real.logb 2 ((3 * n + 1 : ℕ) : ℝ) ≤ Real.logb 2 n + 123 / 70 := by
  have hn0 : (0 : ℝ) < n := by exact_mod_cast (by omega : 0 < n)
  have hpos : (0 : ℝ) < ((3 * n + 1 : ℕ) : ℝ) := by positivity
  have h := three_n_pow_le hn
  have h' : (((3 * n + 1 : ℕ) : ℝ)) ^ 70 ≤ 2 ^ 123 * (n : ℝ) ^ 70 := by
    exact_mod_cast h
  have hl := (Real.logb_le_logb (by norm_num : (1 : ℝ) < 2) (by positivity)
    (by positivity)).mpr h'
  rw [Real.logb_pow, Real.logb_mul (by positivity) (by positivity), Real.logb_pow,
    Real.logb_pow, Real.logb_self_eq_one (by norm_num)] at hl
  push_cast at hl ⊢
  linarith

theorem logb_syracuse (n : ℕ) :
    Real.logb 2 ((3 * n + 1 : ℕ) : ℝ) = (valuation n : ℝ) + Real.logb 2 (syracuse n) := by
  have h : ((3 * n + 1 : ℕ) : ℝ) = 2 ^ valuation n * (syracuse n : ℝ) := by
    exact_mod_cast (two_pow_valuation_mul n).symm
  have hs : (syracuse n : ℝ) ≠ 0 := by exact_mod_cast (odd_syracuse n).pos.ne'
  rw [h, Real.logb_mul (by positivity) hs, Real.logb_pow, Real.logb_self_eq_one (by norm_num)]
  ring

theorem potential_drop {c n : ℕ} (h3 : 3 ≤ n) :
    1 ≤ potential c n - potential c (syracuse n) + 7 * defect c n := by
  have h1 := logb_three_n_le h3
  rw [logb_syracuse] at h1
  have hd : 19 / 10 - (valuation n : ℝ) + finiteMax c (syracuse n) - finiteMax c n ≤ defect c n :=
    le_max_right _ _
  unfold potential
  have : 7 * (Real.logb 2 n + finiteMax c n) - 7 * (Real.logb 2 (syracuse n) +
      finiteMax c (syracuse n)) + 7 * defect c n ≥ 1 := by
    linarith
  linarith

theorem potential_nonneg {c n : ℕ} (hn : Odd n) : 0 ≤ potential c n := by
  unfold potential
  have h1 : (1 : ℝ) ≤ n := by exact_mod_cast hn.pos
  have := Real.logb_nonneg (by norm_num : (1 : ℝ) < 2) h1
  have := finiteMax_nonneg hn c
  positivity

theorem defect_nonneg (c n : ℕ) : 0 ≤ defect c n := le_max_left _ _

theorem cumulative_inequality {c : ℕ} {m : ℕ} (hm : Odd m) (T : ℕ)
    (hT : ∀ t < T, syracuse^[t] m ≠ 1) :
    (T : ℝ) ≤ potential c m - potential c (syracuse^[T] m) +
      7 * ∑ t ∈ Finset.range T, defect c (syracuse^[t] m) := by
  induction T with
  | zero => simp
  | succ T ih =>
    have ih' := ih fun t ht => hT t (by omega)
    have hodd := odd_syracuse_iterate hm T
    have hne := hT T (by omega)
    have h3 : 3 ≤ syracuse^[T] m := by
      obtain ⟨j, hj⟩ := hodd
      omega
    have hd := potential_drop (c := c) h3
    rw [Function.iterate_succ_apply', Finset.sum_range_succ]
    push_cast
    linarith

theorem defect_eq_zero_of_reaches {c m k : ℕ} (hk : syracuse^[k] m = 1) {t : ℕ} (ht : k ≤ t) :
    defect c (syracuse^[t] m) = 0 := by
  have : syracuse^[t] m = 1 := by
    rw [show t = (t - k) + k by omega, Function.iterate_add_apply, hk, syracuse_iterate_one]
  rw [this, defect_one]

theorem summable_iff {c m : ℕ} (hm : Odd m) :
    Summable (fun t : ℕ => defect c (syracuse^[t] m)) ↔ ReachesOne syracuse m := by
  constructor
  · intro hs
    by_contra hnr
    have hT : ∀ T, ∀ t < T, syracuse^[t] m ≠ 1 := fun T t _ h => hnr ⟨t, h⟩
    obtain ⟨T, hTbig⟩ := exists_nat_gt (potential c m + 7 * ∑' t, defect c (syracuse^[t] m))
    have h1 := cumulative_inequality (c := c) hm T (hT T)
    have h2 := potential_nonneg (c := c) (odd_syracuse_iterate hm T)
    have h3 : ∑ t ∈ Finset.range T, defect c (syracuse^[t] m) ≤
        ∑' t, defect c (syracuse^[t] m) :=
      hs.sum_le_tsum _ (fun t _ => defect_nonneg c _)
    linarith
  · rintro ⟨k, hk⟩
    exact summable_of_ne_finset_zero (s := Finset.range k) fun t ht =>
      defect_eq_zero_of_reaches hk (by simpa using ht)

/-- The claim. -/
theorem claim : statement := by
  refine ⟨?_, ?_, ?_⟩
  · intro c hc
    refine ⟨defect_one c, fun n hn => ⟨potential_nonneg hn, defect_nonneg c n, ?_⟩⟩
    exact defect_facts hc hn
  · intro c _ m hm T hT
    exact cumulative_inequality hm T hT
  · intro c _ m hm
    exact summable_iff hm

end Collatz.L5007
