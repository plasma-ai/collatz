/-
Collatz/SpinePotential/L8948_EligiblePacketRetirement/Proof.lean -- proof of
claim L8948.

Wiki claim: wiki/theory/spine_potential/L8948_eligible_packet_retirement (see
Statement.lean for the statement transcription; the card's _proof.md page
carries the prose proof this module renders).

Proof route:

* Orbit growth: `2^t (T^t(n)+1) <= 3^t (n+1)` and
  `2^(o_t(n)) (T^t(n)+1) <= 3^(o_t(n)) (n+1)` (`growth_time`,
  `growth_odd`), and the exit rate `2^(12 t) (T^t(n)+1)^12 <= 3^(7 t)
  3^(5 o_t(n)) (n+1)^12` (`growth_elig`), whose odd edge multiplies the
  eligibility ratio by `2^12/3^7` and whose even edge is absorbed by
  `step_even`.
* Monotone eligibility: ineligibility persists along an edge
  (`not_elig_succ`, `not_elig_add`); an eligible time satisfies
  `2^(4t) <= (n+1)^60` (`elig_bound`), so the first exit exists with
  `sigma <= 15 log_2(n+1) + 1` and `z_n + 1 <= (3/2)(n+1)^10`
  (`exists_exit`, `exit_spec`, `part3`), using `3^5 < 2^8`.
* The supremum `F`: `v <= F <= K` from the all-odd competitor of L8943
  and the bound of L8945 (`exists_elig_pair`, `v_le_F`, `F_le_K`); the
  power bound uses `n + 1 >= (T^t(n)+1)^(1/10)` for eligible pairs
  (`elig_X10`), positive carry and `u < 13 (n+1)^(-9/8)`
  (`val_pow4_aux`, `val_le_pow`, `F_le_pow`).
* Defects: a positive supremum is attained by an eligible pair among the
  finitely many above half its value (`exists_elig_maximizer`), so a
  least pair exists (`exists_chosen`); at a defect the next pair is
  ineligible, so the chosen time is `sigma(n) - 1` (`chosen_props`), and a
  source has only one first exit (`IsFirstExit.unique`, `chosen_inj`).
* Birth budgets: positive carry, `u < 13 (n+1)^(-9/8)` and the bound on
  `z_n` give the per-packet bound (`birth_bound`); the injection of `D`
  into the sources and the integral comparison of the tails prove the two
  sums (`tail_real`, `tail_ennreal`, `sum_bound`, `claim`).
-/
import Collatz.SpinePotential.L8948_EligiblePacketRetirement.Statement
import Collatz.SpinePotential.L8943_AllOddSourceTransport.Proof
import Collatz.SpinePotential.L8945_DominantStreamPartition.Proof

open scoped ENNReal

namespace Collatz.L8948

open Collatz.L8943 Collatz.L8945

/-! ### Orbit growth and the eligibility exit -/

theorem oddCount_succ (t m : ℕ) :
    oddCount (t + 1) m = oddCount t m + if collatzT^[t] m % 2 = 1 then 1 else 0 := by
  unfold oddCount
  rw [Finset.range_add_one, Finset.filter_insert]
  split_ifs with h
  · rw [Finset.card_insert_of_notMem (by simp)]
  · simp

theorem oddCount_zero (m : ℕ) : oddCount 0 m = 0 := by simp [oddCount]

theorem T_odd_double {x : ℕ} (h : x % 2 = 1) : 2 * (collatzT x + 1) = 3 * (x + 1) := by
  rw [collatzT_of_odd h]; omega

theorem T_even_le {x : ℕ} (h : x % 2 = 0) : collatzT x + 1 ≤ x + 1 := by
  rw [collatzT_of_even h]; omega

theorem growth_time (n : ℕ) : ∀ t, 2 ^ t * (collatzT^[t] n + 1) ≤ 3 ^ t * (n + 1) := by
  intro t
  induction t with
  | zero => simp
  | succ t ih =>
    rw [Function.iterate_succ_apply']
    generalize collatzT^[t] n = x at ih ⊢
    have key : 2 * (collatzT x + 1) ≤ 3 * (x + 1) := by
      by_cases h : x % 2 = 1
      · exact (T_odd_double h).le
      · have := T_even_le (by omega : x % 2 = 0); omega
    calc 2 ^ (t + 1) * (collatzT x + 1) = 2 ^ t * (2 * (collatzT x + 1)) := by ring
      _ ≤ 2 ^ t * (3 * (x + 1)) := Nat.mul_le_mul_left _ key
      _ = 3 * (2 ^ t * (x + 1)) := by ring
      _ ≤ 3 * (3 ^ t * (n + 1)) := Nat.mul_le_mul_left _ ih
      _ = 3 ^ (t + 1) * (n + 1) := by ring

theorem growth_odd (n : ℕ) : ∀ t, 2 ^ oddCount t n * (collatzT^[t] n + 1) ≤
    3 ^ oddCount t n * (n + 1) := by
  intro t
  induction t with
  | zero => simp [oddCount_zero]
  | succ t ih =>
    rw [Function.iterate_succ_apply', oddCount_succ]
    generalize collatzT^[t] n = x at ih ⊢
    generalize oddCount t n = o at ih ⊢
    by_cases h : x % 2 = 1
    · simp only [h, ↓reduceIte]
      calc 2 ^ (o + 1) * (collatzT x + 1) = 2 ^ o * (2 * (collatzT x + 1)) := by ring
        _ = 3 * (2 ^ o * (x + 1)) := by rw [T_odd_double h]; ring
        _ ≤ 3 * (3 ^ o * (n + 1)) := Nat.mul_le_mul_left _ ih
        _ = 3 ^ (o + 1) * (n + 1) := by ring
    · simp only [h, ↓reduceIte, add_zero]
      exact (Nat.mul_le_mul_left _ (T_even_le (by omega))).trans ih

theorem step_even {x : ℕ} (hx : 1 ≤ x) (h : x % 2 = 0) :
    2 ^ 12 * (collatzT x + 1) ^ 12 ≤ 3 ^ 7 * (x + 1) ^ 12 := by
  rw [collatzT_of_even h]
  obtain ⟨y, rfl⟩ : ∃ y, x = 2 * y := ⟨x / 2, by omega⟩
  rw [show 2 * y / 2 = y by omega]
  have hle : 3 * (2 * (y + 1)) ≤ 4 * (2 * y + 1) := by omega
  have h1 := Nat.pow_le_pow_left hle 12
  refine Nat.le_of_mul_le_mul_left ?_ (by positivity : 0 < 3 ^ 12)
  calc 3 ^ 12 * (2 ^ 12 * (y + 1) ^ 12) = (3 * (2 * (y + 1))) ^ 12 := by ring
    _ ≤ (4 * (2 * y + 1)) ^ 12 := h1
    _ = 4 ^ 12 * (2 * y + 1) ^ 12 := by ring
    _ ≤ (3 ^ 12 * 3 ^ 7) * (2 * y + 1) ^ 12 := Nat.mul_le_mul_right _ (by norm_num)
    _ = 3 ^ 12 * (3 ^ 7 * (2 * y + 1) ^ 12) := by ring

theorem growth_elig {n : ℕ} (hn : 1 ≤ n) : ∀ t, 2 ^ (12 * t) * (collatzT^[t] n + 1) ^ 12 ≤
    3 ^ (7 * t) * 3 ^ (5 * oddCount t n) * (n + 1) ^ 12 := by
  intro t
  induction t with
  | zero => simp [oddCount_zero]
  | succ t ih =>
    have hpos := iter_pos hn t
    rw [Function.iterate_succ_apply', oddCount_succ]
    generalize collatzT^[t] n = x at ih hpos ⊢
    generalize oddCount t n = o at ih ⊢
    by_cases h : x % 2 = 1
    · simp only [h, ↓reduceIte]
      have e : (2 * (collatzT x + 1)) ^ 12 = 3 ^ 12 * (x + 1) ^ 12 := by
        rw [T_odd_double h]; ring
      calc 2 ^ (12 * (t + 1)) * (collatzT x + 1) ^ 12
          = 2 ^ (12 * t) * (2 * (collatzT x + 1)) ^ 12 := by ring
        _ = 3 ^ 12 * (2 ^ (12 * t) * (x + 1) ^ 12) := by rw [e]; ring
        _ ≤ 3 ^ 12 * (3 ^ (7 * t) * 3 ^ (5 * o) * (n + 1) ^ 12) := Nat.mul_le_mul_left _ ih
        _ = 3 ^ (7 * (t + 1)) * 3 ^ (5 * (o + 1)) * (n + 1) ^ 12 := by ring
    · simp only [h, ↓reduceIte, add_zero]
      have hs := step_even hpos (by omega)
      calc 2 ^ (12 * (t + 1)) * (collatzT x + 1) ^ 12
          = 2 ^ (12 * t) * (2 ^ 12 * (collatzT x + 1) ^ 12) := by ring
        _ ≤ 2 ^ (12 * t) * (3 ^ 7 * (x + 1) ^ 12) := Nat.mul_le_mul_left _ hs
        _ = 3 ^ 7 * (2 ^ (12 * t) * (x + 1) ^ 12) := by ring
        _ ≤ 3 ^ 7 * (3 ^ (7 * t) * 3 ^ (5 * o) * (n + 1) ^ 12) := Nat.mul_le_mul_left _ ih
        _ = 3 ^ (7 * (t + 1)) * 3 ^ (5 * o) * (n + 1) ^ 12 := by ring

theorem not_elig_succ {n t : ℕ} (h : ¬ Eligible n t) : ¬ Eligible n (t + 1) := by
  unfold Eligible at h ⊢
  rw [Function.iterate_succ_apply', oddCount_succ]
  generalize collatzT^[t] n = x at h ⊢
  generalize oddCount t n = o at h ⊢
  push Not at h ⊢
  have hA : 0 < 3 ^ (5 * o) := by positivity
  by_cases hx : x % 2 = 1
  · simp only [hx, ↓reduceIte]
    have e : (2 * (collatzT x + 1)) ^ 12 = 3 ^ 12 * (x + 1) ^ 12 := by
      rw [T_odd_double hx]; ring
    have e2 : 3 ^ (5 * (o + 1)) = 3 ^ 5 * 3 ^ (5 * o) := by ring
    rw [e2]
    by_contra hc
    push Not at hc
    have h1 : 2 ^ 12 * (3 ^ 5 * 3 ^ (5 * o)) ≤ 2 ^ 12 * (collatzT x + 1) ^ 12 :=
      Nat.mul_le_mul_left _ hc
    have h2 : 2 ^ 12 * (collatzT x + 1) ^ 12 = 3 ^ 12 * (x + 1) ^ 12 := by
      rw [← e]; ring
    nlinarith
  · simp only [hx, ↓reduceIte, add_zero]
    exact lt_of_le_of_lt (Nat.pow_le_pow_left (T_even_le (by omega)) 12) h

theorem not_elig_add {n t : ℕ} (h : ¬ Eligible n t) : ∀ d, ¬ Eligible n (t + d) := by
  intro d
  induction d with
  | zero => exact h
  | succ d ih => exact not_elig_succ ih

theorem elig_zero (n : ℕ) : Eligible n 0 := by
  unfold Eligible
  rw [oddCount_zero]
  simp only [Function.iterate_zero, id_eq, mul_zero, pow_zero]
  exact Nat.one_le_pow _ _ (by omega)

theorem elig_bound {n : ℕ} (hn : 1 ≤ n) {t : ℕ} (h : Eligible n t) : 2 ^ (4 * t) ≤ (n + 1) ^ 60 := by
  have hg := growth_elig hn t
  unfold Eligible at h
  have hY : 0 < (collatzT^[t] n + 1) ^ 12 := by positivity
  have h1 : 2 ^ (12 * t) * (collatzT^[t] n + 1) ^ 12 ≤
      3 ^ (7 * t) * (n + 1) ^ 12 * (collatzT^[t] n + 1) ^ 12 := by
    refine hg.trans ?_
    calc 3 ^ (7 * t) * 3 ^ (5 * oddCount t n) * (n + 1) ^ 12
        ≤ 3 ^ (7 * t) * (collatzT^[t] n + 1) ^ 12 * (n + 1) ^ 12 := by gcongr
      _ = _ := by ring
  have h2 : 2 ^ (12 * t) ≤ 3 ^ (7 * t) * (n + 1) ^ 12 := Nat.le_of_mul_le_mul_right h1 hY
  have h3 : (2 ^ (12 * t)) ^ 5 ≤ (3 ^ (7 * t) * (n + 1) ^ 12) ^ 5 := Nat.pow_le_pow_left h2 5
  have h4 : 3 ^ (35 * t) ≤ 2 ^ (56 * t) := by
    rw [show 35 * t = 35 * t from rfl, pow_mul, pow_mul]
    exact Nat.pow_le_pow_left (by norm_num) t
  have h5 : 2 ^ (56 * t) * 2 ^ (4 * t) ≤ 2 ^ (56 * t) * (n + 1) ^ 60 := by
    calc 2 ^ (56 * t) * 2 ^ (4 * t) = (2 ^ (12 * t)) ^ 5 := by ring
      _ ≤ (3 ^ (7 * t) * (n + 1) ^ 12) ^ 5 := h3
      _ = 3 ^ (35 * t) * (n + 1) ^ 60 := by ring
      _ ≤ 2 ^ (56 * t) * (n + 1) ^ 60 := Nat.mul_le_mul_right _ h4
  exact Nat.le_of_mul_le_mul_left h5 (by positivity)

theorem exists_exit {n : ℕ} (hn : 1 ≤ n) : ∃ t, ¬ Eligible n t := by
  refine ⟨15 * (n + 1), fun h => ?_⟩
  have h1 := elig_bound hn h
  have h2 : (n + 1) < 2 ^ (n + 1) := Nat.lt_two_pow_self
  have h3 : (n + 1) ^ 60 < (2 ^ (n + 1)) ^ 60 := Nat.pow_lt_pow_left h2 (by norm_num)
  have h4 : (2 ^ (n + 1)) ^ 60 = 2 ^ (4 * (15 * (n + 1))) := by ring
  omega

theorem exit_spec {n : ℕ} (hn : 1 ≤ n) : ∃ s : ℕ, IsFirstExit n (s + 1) ∧
    2 ^ s ≤ (n + 1) ^ 15 ∧ 2 * (collatzT^[s + 1] n + 1) ≤ 3 * (n + 1) ^ 10 := by
  classical
  have hex := exists_exit hn
  set σ := Nat.find hex with hσ
  have hσ1 : σ ≠ 0 := by
    intro h0
    have := Nat.find_spec hex
    rw [← hσ, h0] at this
    exact this (elig_zero n)
  obtain ⟨s, hs⟩ : ∃ s, σ = s + 1 := ⟨σ - 1, by omega⟩
  have hfirst : IsFirstExit n (s + 1) := by
    refine ⟨?_, fun t ht => ?_⟩
    · rw [← hs]; exact Nat.find_spec hex
    · have := Nat.find_min hex (show t < σ by omega)
      exact not_not.mp this
  have hes : Eligible n s := hfirst.2 s (by omega)
  have h1 := elig_bound hn hes
  have h2 : 2 ^ s ≤ (n + 1) ^ 15 := by
    have h : (2 ^ s) ^ 4 ≤ ((n + 1) ^ 15) ^ 4 := by
      calc (2 ^ s) ^ 4 = 2 ^ (4 * s) := by ring
        _ ≤ (n + 1) ^ 60 := h1
        _ = ((n + 1) ^ 15) ^ 4 := by ring
    exact (Nat.pow_le_pow_iff_left (by norm_num : 4 ≠ 0)).mp h
  have h3 : 3 ^ s ≤ 2 ^ s * (n + 1) ^ 9 := by
    have h : (3 ^ s) ^ 5 ≤ (2 ^ s * (n + 1) ^ 9) ^ 5 := by
      calc (3 ^ s) ^ 5 = (3 ^ 5) ^ s := by rw [← pow_mul, ← pow_mul, mul_comm]
        _ ≤ (2 ^ 8) ^ s := Nat.pow_le_pow_left (by norm_num) s
        _ = (2 ^ s) ^ 5 * (2 ^ s) ^ 3 := by rw [← pow_mul, ← pow_mul, ← pow_mul, ← pow_add]; ring_nf
        _ ≤ (2 ^ s) ^ 5 * ((n + 1) ^ 15) ^ 3 := Nat.mul_le_mul_left _ (Nat.pow_le_pow_left h2 3)
        _ = (2 ^ s * (n + 1) ^ 9) ^ 5 := by ring
    exact (Nat.pow_le_pow_iff_left (by norm_num : 5 ≠ 0)).mp h
  refine ⟨s, hfirst, h2, ?_⟩
  have hg := growth_time n (s + 1)
  refine Nat.le_of_mul_le_mul_left ?_ (by positivity : 0 < 2 ^ s)
  calc 2 ^ s * (2 * (collatzT^[s + 1] n + 1)) = 2 ^ (s + 1) * (collatzT^[s + 1] n + 1) := by ring
    _ ≤ 3 ^ (s + 1) * (n + 1) := hg
    _ = 3 * (3 ^ s * (n + 1)) := by ring
    _ ≤ 3 * (2 ^ s * (n + 1) ^ 9 * (n + 1)) := Nat.mul_le_mul_left _ (Nat.mul_le_mul_right _ h3)
    _ = 2 ^ s * (3 * (n + 1) ^ 10) := by ring

theorem part3 {n : ℕ} (hn : 1 ≤ n) : ∃ σ : ℕ, IsFirstExit n σ ∧
    (σ : ℝ) ≤ 15 * Real.logb 2 ((n : ℝ) + 1) + 1 ∧
    ((collatzT^[σ] n : ℕ) : ℝ) + 1 ≤ 3 / 2 * ((n : ℝ) + 1) ^ 10 := by
  obtain ⟨s, hs, h2, hz⟩ := exit_spec hn
  refine ⟨s + 1, hs, ?_, ?_⟩
  · have h2' : (2 : ℝ) ^ s ≤ ((n : ℝ) + 1) ^ 15 := by exact_mod_cast h2
    have := Real.logb_le_logb_of_le (b := 2) (by norm_num) (by positivity) h2'
    rw [Real.logb_pow, Real.logb_pow, Real.logb_self_eq_one (by norm_num)] at this
    push_cast at this ⊢
    linarith
  · have : ((2 * (collatzT^[s + 1] n + 1) : ℕ) : ℝ) ≤ ((3 * (n + 1) ^ 10 : ℕ) : ℝ) := by
      exact_mod_cast hz
    push_cast at this
    linarith

/-! ### The supremum `F` -/

theorem eligSet_sub (y : ℕ) : eligSet y ⊆ valSet y := by
  rintro x ⟨n, t, hn, hy, -, hx⟩
  exact ⟨n, t, hn, hy, hx⟩

theorem eligSet_bdd (y : ℕ) : BddAbove (eligSet y) := (valSet_bdd y).mono (eligSet_sub y)

theorem F_nonneg (y : ℕ) : 0 ≤ F y :=
  Real.sSup_nonneg (by rintro x ⟨n, t, hn, hy, -, rfl⟩; exact val_nonneg _)

theorem F_le_K (y : ℕ) : F y ≤ K y := by
  by_cases h : (eligSet y).Nonempty
  · exact csSup_le_csSup (valSet_bdd y) h (eligSet_sub y)
  · rw [Set.not_nonempty_iff_eq_empty] at h
    rw [F, h, Real.sSup_empty]
    exact Real.sSup_nonneg (by rintro x ⟨n, t, hn, hy, rfl⟩; exact val_nonneg _)

theorem val_le_F {n t : ℕ} (hn : 1 ≤ n) (he : Eligible n t) :
    val (n, t) ≤ F (collatzT^[t] n) :=
  le_csSup (eligSet_bdd _) ⟨n, t, hn, rfl, he, rfl⟩

theorem exists_elig_pair {m : ℕ} (hm : 1 ≤ m) : ∃ n r : ℕ, 1 ≤ n ∧ collatzT^[r] n = m ∧
    Eligible n r ∧ v m ≤ val (n, r) := by
  obtain ⟨p, hp, hsrc⟩ := src_surj hm
  obtain ⟨b, hb, h3, hbn⟩ := pairs_decomp hp
  have hiter := iter_src hb hbn
  refine ⟨p.1, p.2, hp.1, by rw [hiter, hsrc], ?_, ?_⟩
  · have hodd : oddCount p.2 p.1 = p.2 := by
      rw [n_eq hbn]; exact oddCount_allOdd hb le_rfl
    have hm1 : m + 1 = 3 ^ p.2 * b := by
      rw [← hsrc, src_eq hbn]; have := three_pow_mul_pos (r := p.2) hb; omega
    unfold Eligible
    rw [hodd, hiter, hsrc, hm1]
    calc 3 ^ (5 * p.2) ≤ 3 ^ (12 * p.2) := Nat.pow_le_pow_right (by norm_num) (by omega)
      _ = (3 ^ p.2) ^ 12 := by rw [← pow_mul, mul_comm]
      _ ≤ (3 ^ p.2 * b) ^ 12 := Nat.pow_le_pow_left (Nat.le_mul_of_pos_right _ hb) 12
  · have hv := v_src hp
    rw [hsrc] at hv
    have hu : wt p ≤ u p.1 := by
      have hn1 := hp.1
      have h3' := hp.2.1
      have e : u p.1 = ((p.1 : ℝ) + 1) ^ (-alphaExp) *
          ∑ r ∈ Finset.range (padicValNat 2 (p.1 + 1) + 1), cConst ^ r := by
        simp only [u, hn1, h3', and_self, not_false_eq_true, ↓reduceIte]
      rw [e, wt]
      apply mul_le_mul_of_nonneg_left _ (Real.rpow_nonneg (by positivity) _)
      exact Finset.single_le_sum (f := fun r => cConst ^ r)
        (fun r _ => pow_nonneg cConst_pos.le r) (Finset.mem_range.mpr (by have := hp.2.2; omega))
    rw [hv]
    unfold val
    exact mul_le_mul_of_nonneg_right hu (Real.rpow_nonneg (lam_pos _ _).le _)

theorem v_le_F (y : ℕ) : v y ≤ F y := by
  rcases Nat.eq_zero_or_pos y with h | h
  · subst h
    simp only [v]
    simpa using F_nonneg 0
  · obtain ⟨n, r, hn, hr, he, hv⟩ := exists_elig_pair h
    have := val_le_F hn he
    rw [hr] at this
    exact hv.trans this

/-! ### The power bound on `F` -/

theorem elig_X10 {n t : ℕ} (he : Eligible n t) : collatzT^[t] n + 1 ≤ (n + 1) ^ 10 := by
  have hg := growth_odd n t
  unfold Eligible at he
  generalize collatzT^[t] n = y at he hg ⊢
  generalize oddCount t n = o at he hg
  have h1 : 3 ^ (15 * o) ≤ (y + 1) ^ 36 := by
    calc 3 ^ (15 * o) = (3 ^ (5 * o)) ^ 3 := by ring
      _ ≤ ((y + 1) ^ 12) ^ 3 := Nat.pow_le_pow_left he 3
      _ = (y + 1) ^ 36 := by ring
  have h2 : 3 ^ (10 * o) ≤ (y + 1) ^ 9 * 2 ^ (10 * o) := by
    have h : (3 ^ (10 * o)) ^ 4 ≤ ((y + 1) ^ 9 * 2 ^ (10 * o)) ^ 4 := by
      calc (3 ^ (10 * o)) ^ 4 = 3 ^ (15 * o) * 3 ^ (25 * o) := by ring
        _ ≤ (y + 1) ^ 36 * 2 ^ (40 * o) := by
          refine Nat.mul_le_mul h1 ?_
          rw [pow_mul, pow_mul]
          exact Nat.pow_le_pow_left (by norm_num) o
        _ = ((y + 1) ^ 9 * 2 ^ (10 * o)) ^ 4 := by ring
    exact (Nat.pow_le_pow_iff_left (by norm_num : 4 ≠ 0)).mp h
  have h3 : (2 ^ o * (y + 1)) ^ 10 ≤ (3 ^ o * (n + 1)) ^ 10 := Nat.pow_le_pow_left hg 10
  have h4 : 3 ^ (10 * o) * (y + 1) ≤ 3 ^ (10 * o) * (n + 1) ^ 10 := by
    calc 3 ^ (10 * o) * (y + 1) = (y + 1) * 3 ^ (10 * o) := by ring
      _ ≤ (y + 1) * ((y + 1) ^ 9 * 2 ^ (10 * o)) := Nat.mul_le_mul_left _ h2
      _ = (2 ^ o * (y + 1)) ^ 10 := by ring
      _ ≤ (3 ^ o * (n + 1)) ^ 10 := h3
      _ = 3 ^ (10 * o) * (n + 1) ^ 10 := by ring
  exact Nat.le_of_mul_le_mul_left h4 (by positivity)

theorem val_pow4_aux {n t : ℕ} (hn : 1 ≤ n) :
    val (n, t) ^ 4 ≤ 2 * 13 ^ 4 * (((collatzT^[t] n : ℕ) : ℝ) + 1) *
      ((n : ℝ) + 1) ^ (-(11 / 2 : ℝ)) := by
  have hn1 : (1 : ℝ) ≤ n := by exact_mod_cast hn
  have hv4 := val_pow4 n t
  have hlam : lam t n ≤ ((collatzT^[t] n : ℕ) : ℝ) / n := lam_le_div hn t
  have hu := u_lt hn
  have hu0 := u_nonneg n
  have hy0 : (0 : ℝ) ≤ ((collatzT^[t] n : ℕ) : ℝ) := Nat.cast_nonneg _
  generalize ((collatzT^[t] n : ℕ) : ℝ) = y at hlam hy0 ⊢
  have hX : (0 : ℝ) < (n : ℝ) + 1 := by positivity
  have hyn : y / n ≤ 2 * (y + 1) / ((n : ℝ) + 1) := by
    rw [div_le_div_iff₀ (by positivity) hX]
    nlinarith
  have hA4 : (((n : ℝ) + 1) ^ (-(9 / 8 : ℝ))) ^ 4 = ((n : ℝ) + 1) ^ (-(9 / 2 : ℝ)) := by
    rw [← Real.rpow_natCast, ← Real.rpow_mul hX.le]; norm_num
  have hu4 : u n ^ 4 ≤ 13 ^ 4 * ((n : ℝ) + 1) ^ (-(9 / 2 : ℝ)) := by
    have := pow_le_pow_left₀ hu0 hu.le 4
    rw [mul_pow, hA4] at this
    exact this
  have hQ : ((n : ℝ) + 1) ^ (-(9 / 2 : ℝ)) = ((n : ℝ) + 1) ^ (-(11 / 2 : ℝ)) * ((n : ℝ) + 1) := by
    rw [← Real.rpow_add_one hX.ne']; norm_num
  rw [hv4]
  calc u n ^ 4 * lam t n ≤ u n ^ 4 * (2 * (y + 1) / ((n : ℝ) + 1)) := by
        gcongr
        exact hlam.trans hyn
    _ ≤ 13 ^ 4 * ((n : ℝ) + 1) ^ (-(9 / 2 : ℝ)) * (2 * (y + 1) / ((n : ℝ) + 1)) := by
        gcongr
    _ = 2 * 13 ^ 4 * (y + 1) * ((n : ℝ) + 1) ^ (-(11 / 2 : ℝ)) := by
        rw [hQ]; field_simp

theorem val_le_pow {n t : ℕ} (hn : 1 ≤ n) (he : Eligible n t) :
    val (n, t) ≤ 13 * (2 : ℝ) ^ (1 / 4 : ℝ) * (((collatzT^[t] n : ℕ) : ℝ) + 1) ^ (9 / 80 : ℝ) := by
  have h1 := val_pow4_aux (t := t) hn
  have h2 := elig_X10 he
  have h2' : (((collatzT^[t] n : ℕ) : ℝ) + 1) ≤ (((n : ℝ) + 1)) ^ 10 := by exact_mod_cast h2
  have hy : (0 : ℝ) ≤ ((collatzT^[t] n : ℕ) : ℝ) := Nat.cast_nonneg _
  generalize ((collatzT^[t] n : ℕ) : ℝ) = y at h1 h2' hy ⊢
  have hX : (0 : ℝ) < (n : ℝ) + 1 := by positivity
  have hY : (0 : ℝ) < y + 1 := by linarith
  generalize (n : ℝ) + 1 = X at h1 h2' hX ⊢
  generalize y + 1 = Y at h1 h2' hY ⊢
  have hpow : (13 * (2 : ℝ) ^ (1 / 4 : ℝ) * Y ^ (9 / 80 : ℝ)) ^ 4 = 13 ^ 4 * 2 * Y ^ (9 / 20 : ℝ) := by
    have e1 : ((2 : ℝ) ^ (1 / 4 : ℝ)) ^ 4 = 2 := by
      rw [← Real.rpow_natCast, ← Real.rpow_mul (by norm_num)]; norm_num
    have e2 : (Y ^ (9 / 80 : ℝ)) ^ 4 = Y ^ (9 / 20 : ℝ) := by
      rw [← Real.rpow_natCast, ← Real.rpow_mul hY.le]; norm_num
    rw [mul_pow, mul_pow, e1, e2]
  have hcmp : Y ^ (11 / 20 : ℝ) ≤ X ^ (11 / 2 : ℝ) := by
    calc Y ^ (11 / 20 : ℝ) ≤ (X ^ 10) ^ (11 / 20 : ℝ) := Real.rpow_le_rpow hY.le h2' (by norm_num)
      _ = X ^ (11 / 2 : ℝ) := by
        rw [← Real.rpow_natCast, ← Real.rpow_mul hX.le]; norm_num
  have hsplit : Y = Y ^ (9 / 20 : ℝ) * Y ^ (11 / 20 : ℝ) := by
    rw [← Real.rpow_add hY]; norm_num
  have hXX : X ^ (11 / 2 : ℝ) * X ^ (-(11 / 2 : ℝ)) = 1 := by
    rw [← Real.rpow_add hX]; norm_num
  have hXn : 0 < X ^ (-(11 / 2 : ℝ)) := Real.rpow_pos_of_pos hX _
  have hYa : 0 < Y ^ (9 / 20 : ℝ) := Real.rpow_pos_of_pos hY _
  have key : Y * X ^ (-(11 / 2 : ℝ)) ≤ Y ^ (9 / 20 : ℝ) := by
    calc Y * X ^ (-(11 / 2 : ℝ)) = Y ^ (9 / 20 : ℝ) * Y ^ (11 / 20 : ℝ) * X ^ (-(11 / 2 : ℝ)) := by
          rw [← hsplit]
      _ ≤ Y ^ (9 / 20 : ℝ) * X ^ (11 / 2 : ℝ) * X ^ (-(11 / 2 : ℝ)) := by gcongr
      _ = Y ^ (9 / 20 : ℝ) := by rw [mul_assoc, hXX, mul_one]
  have hv0 := val_nonneg (n, t)
  rw [← pow_le_pow_iff_left₀ hv0 (by positivity) (by norm_num : 4 ≠ 0), hpow]
  calc val (n, t) ^ 4 ≤ 2 * 13 ^ 4 * Y * X ^ (-(11 / 2 : ℝ)) := h1
    _ = 2 * 13 ^ 4 * (Y * X ^ (-(11 / 2 : ℝ))) := by ring
    _ ≤ 2 * 13 ^ 4 * Y ^ (9 / 20 : ℝ) := by gcongr
    _ = _ := by ring

theorem F_le_pow (y : ℕ) :
    F y ≤ 13 * (2 : ℝ) ^ (1 / 4 : ℝ) * ((y : ℝ) + 1) ^ (9 / 80 : ℝ) := by
  have hb : 0 ≤ 13 * (2 : ℝ) ^ (1 / 4 : ℝ) * ((y : ℝ) + 1) ^ (9 / 80 : ℝ) := by positivity
  by_cases h : (eligSet y).Nonempty
  · refine csSup_le h ?_
    rintro x ⟨n, t, hn, hy, he, rfl⟩
    have := val_le_pow hn he
    rwa [hy] at this
  · rw [Set.not_nonempty_iff_eq_empty] at h
    rw [F, h, Real.sSup_empty]
    exact hb

/-! ### Attainment and the chosen pair -/

theorem exists_elig_maximizer {x : ℕ} (hx : 0 < F x) : ∃ p : ℕ × ℕ, IsEligMaximizer x p := by
  have hne : (eligSet x).Nonempty := by
    by_contra h
    rw [Set.not_nonempty_iff_eq_empty] at h
    rw [F, h, Real.sSup_empty] at hx
    exact lt_irrefl _ hx
  have hε : 0 < F x / 2 := by positivity
  obtain ⟨z, hz, hzlt⟩ := exists_lt_of_lt_csSup hne (show F x / 2 < F x by linarith)
  obtain ⟨n1, t1, hn1, hy1, he1, rfl⟩ := hz
  have hfin : {p : ℕ × ℕ | 1 ≤ p.1 ∧ collatzT^[p.2] p.1 = x ∧ F x / 2 ≤ val p ∧
      Eligible p.1 p.2}.Finite :=
    (finite_level x hε).subset fun p hp => ⟨hp.1, hp.2.1, hp.2.2.1⟩
  obtain ⟨p0, hp0, hmax⟩ := Set.exists_max_image _ val hfin
    ⟨(n1, t1), hn1, hy1, hzlt.le, he1⟩
  obtain ⟨h1, h2, h3, h4⟩ := hp0
  refine ⟨p0, h1, h2, h4, le_antisymm ?_ ?_⟩
  · have := val_le_F h1 h4
    rwa [h2] at this
  · refine csSup_le hne ?_
    rintro z' ⟨n, t, hn, hy, he, rfl⟩
    by_cases hz' : F x / 2 ≤ val (n, t)
    · exact hmax (n, t) ⟨hn, hy, hz', he⟩
    · push Not at hz'
      exact hz'.le.trans h3

theorem exists_chosen {x : ℕ} (hx : 0 < F x) : ∃ p : ℕ × ℕ, IsChosen x p := by
  classical
  obtain ⟨p0, hp0⟩ := exists_elig_maximizer hx
  have hex : ∃ n, ∃ t, IsEligMaximizer x (n, t) := ⟨p0.1, p0.2, hp0⟩
  set n0 := Nat.find hex with hn0
  have hex2 : ∃ t, IsEligMaximizer x (n0, t) := Nat.find_spec hex
  set t0 := Nat.find hex2 with ht0
  refine ⟨(n0, t0), Nat.find_spec hex2, fun q hq => ?_⟩
  have h1 : n0 ≤ q.1 := Nat.find_min' hex ⟨q.2, hq⟩
  rcases h1.lt_or_eq with h | h
  · exact Or.inl h
  · refine Or.inr ⟨h, ?_⟩
    refine Nat.find_min' hex2 ?_
    rw [h]; exact hq

theorem D_F_pos {x : ℕ} (hx : x ∈ D) : 0 < F x := by
  have h : f (collatzT x) < a x * f x := hx
  have h0 : 0 ≤ f (collatzT x) := by unfold f; positivity
  have ha : 0 < a x := by unfold a; split_ifs <;> norm_num
  have hf : 0 < f x := by
    by_contra hc
    push Not at hc
    nlinarith
  unfold f at hf
  rcases (F_nonneg x).lt_or_eq with h1 | h1
  · exact h1
  · rw [← h1] at hf; norm_num at hf

theorem lam_succ_eq (n t : ℕ) : lam (t + 1) n = lam t n * a (collatzT^[t] n) := by
  rw [lam_add t 1 n, lam_one]
  rfl

theorem IsFirstExit.unique {n σ σ' : ℕ} (h : IsFirstExit n σ) (h' : IsFirstExit n σ') : σ = σ' := by
  rcases lt_trichotomy σ σ' with hlt | heq | hgt
  · exact absurd (h'.2 σ hlt) h.1
  · exact heq
  · exact absurd (h.2 σ' hgt) h'.1

theorem chosen_props {x : ℕ} (hx : x ∈ D) {p : ℕ × ℕ} (hp : IsChosen x p) :
    IsFirstExit p.1 (p.2 + 1) ∧ collatzT^[p.2] p.1 = x ∧
      collatzT^[p.2 + 1] p.1 = collatzT x ∧
      r x = u p.1 ^ 4 * lam (p.2 + 1) p.1 := by
  obtain ⟨⟨hn, hy, he, hv⟩, -⟩ := hp
  have hT : collatzT^[p.2 + 1] p.1 = collatzT x := by
    rw [Function.iterate_succ_apply', hy]
  have hlam : lam (p.2 + 1) p.1 = lam p.2 p.1 * a x := by
    rw [lam_succ_eq, hy]
  have hval4 : val (p.1, p.2 + 1) ^ 4 = a x * f x := by
    rw [val_pow4, hlam, f, ← hv]
    have h4 : val p ^ 4 = u p.1 ^ 4 * lam p.2 p.1 := val_pow4 p.1 p.2
    rw [h4]; ring
  have hnot : ¬ Eligible p.1 (p.2 + 1) := by
    intro he'
    have h1 := val_le_F hn he'
    rw [hT] at h1
    have h2 : val (p.1, p.2 + 1) ^ 4 ≤ F (collatzT x) ^ 4 :=
      pow_le_pow_left₀ (val_nonneg _) h1 4
    rw [hval4] at h2
    have h3 : f (collatzT x) < a x * f x := hx
    exact absurd h3 (not_lt.mpr h2)
  have hfirst : IsFirstExit p.1 (p.2 + 1) := by
    refine ⟨hnot, fun s hs => ?_⟩
    by_contra hc
    have := not_elig_add hc (p.2 - s)
    rw [show s + (p.2 - s) = p.2 by omega] at this
    exact this he
  refine ⟨hfirst, hy, hT, ?_⟩
  rw [r, ← hval4, val_pow4]

theorem chosenPair_chosen {x : ℕ} (hx : x ∈ D) : IsChosen x (chosenPair x) :=
  Classical.epsilon_spec (exists_chosen (D_F_pos hx))

theorem chosen_inj {x x' : ℕ} (hx : x ∈ D) (hx' : x' ∈ D)
    (h : (chosenPair x).1 = (chosenPair x').1) : x = x' := by
  obtain ⟨h1, h2, -, -⟩ := chosen_props hx (chosenPair_chosen hx)
  obtain ⟨h1', h2', -, -⟩ := chosen_props hx' (chosenPair_chosen hx')
  rw [← h] at h1'
  have := h1.unique h1'
  have ht : (chosenPair x).2 = (chosenPair x').2 := by omega
  rw [← h2, ← h2', h, ht]

/-! ### The birth budget of a single packet -/

theorem exit_z {n σ : ℕ} (hn : 1 ≤ n) (h : IsFirstExit n σ) :
    ((collatzT^[σ] n : ℕ) : ℝ) + 1 ≤ 3 / 2 * ((n : ℝ) + 1) ^ 10 := by
  obtain ⟨σ', h', -, hz⟩ := part3 hn
  rw [h.unique h']
  exact hz

theorem birth_bound {n σ : ℕ} (hn : 1 ≤ n) (hσ : IsFirstExit n σ) {e : ℝ} (he0 : 0 ≤ e)
    (he1 : e ≤ 1 / 8) :
    u n ^ 4 * lam σ n / w (collatzT^[σ] n) * (((collatzT^[σ] n : ℕ) : ℝ) + 1) ^ e ≤
      3 * 13 ^ 4 * ((n : ℝ) + 1) ^ (-(7 / 2 : ℝ) + 10 * e) := by
  have hz := exit_z hn hσ
  have hlam : lam σ n ≤ ((collatzT^[σ] n : ℕ) : ℝ) / n := lam_le_div hn σ
  have hu := u_lt hn
  have hu0 := u_nonneg n
  have hy0 : (0 : ℝ) ≤ ((collatzT^[σ] n : ℕ) : ℝ) := Nat.cast_nonneg _
  unfold w
  generalize ((collatzT^[σ] n : ℕ) : ℝ) = y at hz hlam hy0 ⊢
  have hX : (0 : ℝ) < (n : ℝ) + 1 := by positivity
  have hn1 : (1 : ℝ) ≤ n := by exact_mod_cast hn
  have hY : (0 : ℝ) < y + 1 := by linarith
  have hyn : y / n ≤ 2 * (y + 1) / ((n : ℝ) + 1) := by
    rw [div_le_div_iff₀ (by positivity) hX]
    nlinarith
  have hlam' : lam σ n ≤ 2 * (y + 1) / ((n : ℝ) + 1) := hlam.trans hyn
  have hA4 : (((n : ℝ) + 1) ^ (-(9 / 8 : ℝ))) ^ 4 = ((n : ℝ) + 1) ^ (-(9 / 2 : ℝ)) := by
    rw [← Real.rpow_natCast, ← Real.rpow_mul hX.le]; norm_num
  have hu4 : u n ^ 4 ≤ 13 ^ 4 * ((n : ℝ) + 1) ^ (-(9 / 2 : ℝ)) := by
    have := pow_le_pow_left₀ hu0 hu.le 4
    rw [mul_pow, hA4] at this
    exact this
  have hl0 := lam_pos σ n
  generalize lam σ n = L at hlam' hl0 ⊢
  have hU0 : 0 ≤ u n ^ 4 := by positivity
  generalize u n ^ 4 = U at hu4 hU0 ⊢
  generalize (n : ℝ) + 1 = X at hz hX hlam' hu4 ⊢
  generalize y + 1 = Y at hz hY hlam' ⊢
  have hA : (0 : ℝ) ≤ 1 / 5 + e := by linarith
  have hA1 : 1 / 5 + e ≤ 1 := by linarith
  have hZ : Y / Y ^ (4 / 5 : ℝ) * Y ^ e = Y ^ (1 / 5 + e) := by
    rw [show (1 / 5 + e : ℝ) = (1 - 4 / 5) + e by ring, Real.rpow_add hY, Real.rpow_sub hY,
      Real.rpow_one]
  have hYA : Y ^ (1 / 5 + e) ≤ 3 / 2 * X ^ (10 * (1 / 5 + e)) := by
    calc Y ^ (1 / 5 + e) ≤ (3 / 2 * X ^ 10) ^ (1 / 5 + e) := Real.rpow_le_rpow hY.le hz hA
      _ = (3 / 2 : ℝ) ^ (1 / 5 + e) * (X ^ 10) ^ (1 / 5 + e) :=
          Real.mul_rpow (by norm_num) (by positivity)
      _ ≤ 3 / 2 * X ^ (10 * (1 / 5 + e)) := by
          have h1 : (3 / 2 : ℝ) ^ (1 / 5 + e) ≤ 3 / 2 := by
            calc (3 / 2 : ℝ) ^ (1 / 5 + e) ≤ (3 / 2 : ℝ) ^ (1 : ℝ) :=
                  Real.rpow_le_rpow_of_exponent_le (by norm_num) hA1
              _ = 3 / 2 := Real.rpow_one _
          have h2 : (X ^ 10) ^ (1 / 5 + e) = X ^ (10 * (1 / 5 + e)) := by
            rw [← Real.rpow_natCast, ← Real.rpow_mul hX.le]; norm_num
          rw [h2]
          gcongr
  have hXe : X ^ (-(9 / 2 : ℝ)) * X ^ (10 * (1 / 5 + e)) / X = X ^ (-(7 / 2 : ℝ) + 10 * e) := by
    rw [← Real.rpow_add hX, ← Real.rpow_sub_one hX.ne']
    congr 1; ring
  have hYp : 0 < Y ^ (4 / 5 : ℝ) := Real.rpow_pos_of_pos hY _
  calc U * L / Y ^ (4 / 5 : ℝ) * Y ^ e
      ≤ U * (2 * Y / X) / Y ^ (4 / 5 : ℝ) * Y ^ e := by gcongr
    _ = 2 * U / X * (Y / Y ^ (4 / 5 : ℝ) * Y ^ e) := by ring
    _ = 2 * U / X * Y ^ (1 / 5 + e) := by rw [hZ]
    _ ≤ 2 * (13 ^ 4 * X ^ (-(9 / 2 : ℝ))) / X * (3 / 2 * X ^ (10 * (1 / 5 + e))) := by
        gcongr
    _ = 3 * 13 ^ 4 * (X ^ (-(9 / 2 : ℝ)) * X ^ (10 * (1 / 5 + e)) / X) := by ring
    _ = _ := by rw [hXe]

/-! ### The tail sums -/

theorem tail_real {s : ℝ} (hs : 1 < s) {N : ℕ} (hN : 1 ≤ N) (m : ℕ) :
    ∑ j ∈ Finset.range m, (((N : ℝ) + j + 1) ^ (-s)) ≤ (N : ℝ) ^ (1 - s) / (s - 1) := by
  have hN' : (1 : ℝ) ≤ N := by exact_mod_cast hN
  have hanti : AntitoneOn (fun x : ℝ => x ^ (-s)) (Set.Icc (N : ℝ) (N + m)) := by
    intro x hx y hy hxy
    exact Real.rpow_le_rpow_of_nonpos (by linarith [hx.1]) hxy (by linarith)
  have h := hanti.sum_le_integral
  have hi : ∫ x in (N : ℝ)..N + m, x ^ (-s) =
      (((N : ℝ) + m) ^ (-s + 1) - (N : ℝ) ^ (-s + 1)) / (-s + 1) := by
    apply integral_rpow
    right
    refine ⟨by linarith, ?_⟩
    rw [Set.mem_uIcc]
    push Not
    constructor <;> intro h <;> linarith [(Nat.cast_nonneg m : (0 : ℝ) ≤ m)]
  have hle : (((N : ℝ) + m) ^ (-s + 1) - (N : ℝ) ^ (-s + 1)) / (-s + 1) ≤
      (N : ℝ) ^ (1 - s) / (s - 1) := by
    have hp : 0 ≤ ((N : ℝ) + m) ^ (-(s - 1)) := Real.rpow_nonneg (by positivity) _
    rw [show -s + 1 = -(s - 1) by ring, div_neg, ← neg_div, neg_sub,
      show 1 - s = -(s - 1) by ring]
    exact div_le_div_of_nonneg_right (by linarith) (by linarith)
  refine le_trans ?_ (hi ▸ hle)
  refine le_trans (le_of_eq ?_) h
  refine Finset.sum_congr rfl fun j _ => ?_
  push_cast
  ring_nf

theorem tail_ennreal {s : ℝ} (hs : 1 < s) {N : ℕ} (hN : 1 ≤ N) {c : ℝ} (hc : 0 ≤ c) :
    ∑' n : ℕ, (if N ≤ n then ENNReal.ofReal (c * ((n : ℝ) + 1) ^ (-s)) else 0) ≤
      ENNReal.ofReal (c * ((N : ℝ) ^ (1 - s) / (s - 1))) := by
  refine ENNReal.tsum_le_of_sum_range_le fun m => ?_
  calc ∑ i ∈ Finset.range m, (if N ≤ i then ENNReal.ofReal (c * ((i : ℝ) + 1) ^ (-s)) else 0)
      ≤ ∑ i ∈ Finset.range (N + m),
          (if N ≤ i then ENNReal.ofReal (c * ((i : ℝ) + 1) ^ (-s)) else 0) :=
        Finset.sum_le_sum_of_subset (Finset.range_mono (by omega))
    _ = ∑ j ∈ Finset.range m, ENNReal.ofReal (c * (((N : ℝ) + j + 1) ^ (-s))) := by
        rw [Finset.sum_range_add]
        have h0 : ∑ i ∈ Finset.range N,
            (if N ≤ i then ENNReal.ofReal (c * ((i : ℝ) + 1) ^ (-s)) else 0) = 0 := by
          refine Finset.sum_eq_zero fun i hi => ?_
          have := Finset.mem_range.mp hi
          simp [not_le.mpr this]
        rw [h0, zero_add]
        refine Finset.sum_congr rfl fun j _ => ?_
        simp only [Nat.le_add_right, ↓reduceIte]
        push_cast
        rfl
    _ = ENNReal.ofReal (∑ j ∈ Finset.range m, c * (((N : ℝ) + j + 1) ^ (-s))) := by
        rw [ENNReal.ofReal_sum_of_nonneg]
        intro j _
        exact mul_nonneg hc (Real.rpow_nonneg (by positivity) _)
    _ ≤ _ := by
        refine ENNReal.ofReal_le_ofReal ?_
        rw [← Finset.mul_sum]
        exact mul_le_mul_of_nonneg_left (tail_real hs hN m) hc

/-! ### The birth budget of all defects -/

theorem sum_bound {N : ℕ} (hN : 1 ≤ N) {e : ℝ} (he0 : 0 ≤ e) (he1 : e ≤ 1 / 8) :
    ∑' x : ℕ, (D ∩ {x | N ≤ (chosenPair x).1}).indicator
        (fun x => ENNReal.ofReal
          (r x / w (collatzT x) * (((collatzT x : ℕ) : ℝ) + 1) ^ e)) x ≤
      ENNReal.ofReal (3 * 13 ^ 4 * ((N : ℝ) ^ (1 - (7 / 2 - 10 * e)) / (7 / 2 - 10 * e - 1))) := by
  have hs : 1 < 7 / 2 - 10 * e := by linarith
  set h : ℕ → ℝ≥0∞ := fun n => if N ≤ n then
    ENNReal.ofReal (3 * 13 ^ 4 * ((n : ℝ) + 1) ^ (-(7 / 2 - 10 * e))) else 0 with hh
  have step1 : ∀ x : ℕ, (D ∩ {x | N ≤ (chosenPair x).1}).indicator
      (fun x => ENNReal.ofReal
        (r x / w (collatzT x) * (((collatzT x : ℕ) : ℝ) + 1) ^ e)) x ≤
      D.indicator (fun x => h (chosenPair x).1) x := by
    intro x
    by_cases hxD : x ∈ D
    · by_cases hxN : N ≤ (chosenPair x).1
      · rw [Set.indicator_of_mem (show x ∈ D ∩ {x | N ≤ (chosenPair x).1} from ⟨hxD, hxN⟩),
          Set.indicator_of_mem hxD]
        simp only [hh, hxN, ↓reduceIte]
        refine ENNReal.ofReal_le_ofReal ?_
        obtain ⟨hf, -, hT, hr⟩ := chosen_props hxD (chosenPair_chosen hxD)
        have hn1 : 1 ≤ (chosenPair x).1 := (chosenPair_chosen hxD).1.1
        have := birth_bound hn1 hf he0 he1
        rw [hT, ← hr] at this
        rw [show -(7 / 2 - 10 * e) = -(7 / 2 : ℝ) + 10 * e by ring]
        exact this
      · rw [Set.indicator_of_notMem (show x ∉ D ∩ {x | N ≤ (chosenPair x).1} from
          fun hx' => hxN hx'.2)]
        exact bot_le
    · rw [Set.indicator_of_notMem (show x ∉ D ∩ {x | N ≤ (chosenPair x).1} from
        fun hx' => hxD hx'.1)]
      exact bot_le
  calc _ ≤ ∑' x : ℕ, D.indicator (fun x => h (chosenPair x).1) x := ENNReal.tsum_le_tsum step1
    _ = ∑' x : D, h (chosenPair x).1 := (tsum_subtype D (fun x => h (chosenPair x).1)).symm
    _ ≤ ∑' n : ℕ, h n := by
        refine ENNReal.tsum_comp_le_tsum_of_injective (f := fun x : D => (chosenPair x).1) ?_ h
        intro x x' hxx
        exact Subtype.ext (chosen_inj x.2 x'.2 hxx)
    _ ≤ _ := tail_ennreal hs hN (by positivity)

theorem claim : statement := by
  refine ⟨fun y => ⟨v_le_F y, F_le_K y⟩, F_le_pow, fun n hn => part3 hn,
    fun x hx => exists_chosen (D_F_pos hx), fun x hx => ?_,
    fun x hx x' hx' h => chosen_inj hx hx' h, fun N hN => ?_, fun N hN => ?_⟩
  · obtain ⟨h1, h2, h3, h4⟩ := chosen_props hx (chosenPair_chosen hx)
    exact ⟨h1, h2, h3, h4⟩
  · have h0 := sum_bound hN (le_refl (0 : ℝ)) (by norm_num)
    simp only [Real.rpow_zero, mul_one] at h0
    refine h0.trans (ENNReal.ofReal_le_ofReal (le_of_eq ?_))
    rw [show (1 : ℝ) - (7 / 2 - 10 * 0) = -(5 / 2) by norm_num]
    ring
  · have h0 := sum_bound hN (show (0 : ℝ) ≤ 1 / 8 by norm_num) le_rfl
    refine h0.trans (ENNReal.ofReal_le_ofReal ?_)
    rw [show (1 : ℝ) - (7 / 2 - 10 * (1 / 8)) = -(5 / 4) by norm_num]
    rw [show (7 / 2 - 10 * (1 / 8) - 1 : ℝ) = 5 / 4 by norm_num]
    have hp : 0 ≤ (N : ℝ) ^ (-(5 / 4 : ℝ)) := Real.rpow_nonneg (by positivity) _
    nlinarith [hp]

end Collatz.L8948
