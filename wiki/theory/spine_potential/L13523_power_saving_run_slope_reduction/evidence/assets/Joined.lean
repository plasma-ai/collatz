import Mathlib
import CollatzPosDens

/-!
A power saving for the count gives the formal statement of L527.

This file is compiled on the Lean version of an outside development; it is
not part of the corpus's Lean tree. Its parts, in order:

1. Text copied from the corpus's Lean tree, verbatim: the shortcut map with
   its two unfolding lemmas (`lean/Collatz/Core/Maps.lean`), the definition
   of a divergent orbit
   (`lean/Collatz/SpinePotential/L529_NoDivergentOrbit/Statement.lean`) and
   the whole of `lean/Collatz/SpinePotential/L527_G1TowerKill/Statement.lean`.
2. Clause (a), in the namespace `Reduction`: `l527_of_admissible`, an
   admissible slope at most 7/3 gives the formal statement of L527.
3. Clause (b) from a hypothesis: `Reduction.clauseB_of_link` gives it from
   `Reduction.Link D`, which is the statement of the counted predecessor
   paths with a constant `D`.
4. The namespace `LinkDeduction`, which proves that statement from the
   outside development, and `Reduction.link`, which gives the hypothesis.
5. The goal: `Reduction.admissible_of_powerSaving`, which is clause (b), and
   `Reduction.l527_of_powerSaving`: a power saving for the count at
   `(9/4, 32)` gives the formal statement of L527.
6. Commands that print the definitions of the statements. They prove nothing.
-/


/-! ### Copied from the corpus -/

namespace Collatz

def collatzT (n : ℕ) : ℕ :=
  if n % 2 = 0 then n / 2 else (3 * n + 1) / 2

theorem collatzT_of_even {n : ℕ} (h : n % 2 = 0) : collatzT n = n / 2 := by
  simp [collatzT, h]

theorem collatzT_of_odd {n : ℕ} (h : n % 2 = 1) : collatzT n = (3 * n + 1) / 2 := by
  simp [collatzT, h]

end Collatz

namespace Collatz.L529

def DivergentOrbit (n : ℕ) : Prop :=
  Filter.Tendsto (fun k => collatzT^[k] n) Filter.atTop Filter.atTop

end Collatz.L529

namespace Collatz.L527

/-! ### The (x+1)-clock growth bound and the stopping-rule
finiteness lemma (what makes the D3 supremum honest) -/

/-- Per-step (x+1)-clock bound: `2(T(y)+1) ≤ 3(y+1)`, with equality
exactly at odd `y` (odd T-steps grow `log2(x+1)` by exactly
`log2 3 − 1`; even steps shrink it). -/
theorem two_mul_collatzT_add_one_le (y : ℕ) :
    2 * (collatzT y + 1) ≤ 3 * (y + 1) := by
  by_cases h : y % 2 = 0
  · rw [collatzT_of_even h]; omega
  · have h1 : y % 2 = 1 := by omega
    rw [collatzT_of_odd h1]; omega

/-- Iterated (x+1)-clock bound: `2^k (T^k(x)+1) ≤ 3^k (x+1)`. -/
theorem two_pow_mul_iterate_add_one_le (x : ℕ) :
    ∀ k : ℕ, 2 ^ k * (collatzT^[k] x + 1) ≤ 3 ^ k * (x + 1) := by
  intro k
  induction k with
  | zero => simp
  | succ k ih =>
      rw [Function.iterate_succ_apply', pow_succ, pow_succ]
      calc 2 ^ k * 2 * (collatzT (collatzT^[k] x) + 1)
          = 2 ^ k * (2 * (collatzT (collatzT^[k] x) + 1)) := by ring
        _ ≤ 2 ^ k * (3 * (collatzT^[k] x + 1)) :=
            Nat.mul_le_mul_left _ (two_mul_collatzT_add_one_le _)
        _ = (2 ^ k * (collatzT^[k] x + 1)) * 3 := by ring
        _ ≤ (3 ^ k * (x + 1)) * 3 := Nat.mul_le_mul_right _ ih
        _ = 3 ^ k * 3 * (x + 1) := by ring

/-! ### D3: the orbit terms, the honest max, and its finiteness -/

/-- `P(x) = 3 v_2(x+1)` -- the present value (the `k = 0` term of
`D3`). -/
def pdVal (x : ℕ) : ℤ :=
  3 * (padicValNat 2 (x + 1) : ℤ)

/-- The `k`-th term of the `D3` supremum:
`3 v_2(T^k(x)+1) - 2k`, as an integer. -/
def d3Term (x k : ℕ) : ℤ :=
  3 * (padicValNat 2 (collatzT^[k] x + 1) : ℤ) - 2 * k

/-- The `k = 0` term is `P(x)` itself. -/
theorem d3Term_zero (x : ℕ) : d3Term x 0 = pdVal x := by
  simp [d3Term, pdVal]

/-- **The stopping-rule finiteness lemma**: every `D3` term is
bounded by `log2((x+1)^3)`. The certificate `3^3 < 2^5` enters as
`27^k ≤ 32^k` in the cube step -- the discount rate strictly
dominates T's max log-growth rate, so the term stream is bounded
(and the supremum below is attained). -/
theorem d3Term_le_bound (x k : ℕ) :
    d3Term x k ≤ (Nat.log 2 ((x + 1) ^ 3) : ℤ) := by
  set a : ℕ := padicValNat 2 (collatzT^[k] x + 1) with ha
  -- 2^a divides T^k(x)+1, hence is at most it
  have hdvd : 2 ^ a ≤ collatzT^[k] x + 1 :=
    Nat.le_of_dvd (Nat.succ_pos _) pow_padicValNat_dvd
  -- 2^(a+k) <= 3^k (x+1)
  have h1 : 2 ^ (a + k) ≤ 3 ^ k * (x + 1) := by
    calc 2 ^ (a + k) = 2 ^ a * 2 ^ k := by rw [pow_add]
      _ ≤ (collatzT^[k] x + 1) * 2 ^ k :=
          Nat.mul_le_mul_right _ hdvd
      _ = 2 ^ k * (collatzT^[k] x + 1) := by ring
      _ ≤ 3 ^ k * (x + 1) := two_pow_mul_iterate_add_one_le x k
  -- cube it: 2^(3a+3k) <= 27^k (x+1)^3 <= 32^k (x+1)^3
  have h2 : 2 ^ (3 * a + 3 * k) ≤ 2 ^ (5 * k) * (x + 1) ^ 3 := by
    have he : 3 * a + 3 * k = (a + k) * 3 := by ring
    calc 2 ^ (3 * a + 3 * k)
        = (2 ^ (a + k)) ^ 3 := by rw [he, pow_mul]
      _ ≤ (3 ^ k * (x + 1)) ^ 3 := Nat.pow_le_pow_left h1 3
      _ = 27 ^ k * (x + 1) ^ 3 := by
          rw [mul_pow, pow_right_comm]
          norm_num
      _ ≤ 32 ^ k * (x + 1) ^ 3 :=
          Nat.mul_le_mul_right _ (Nat.pow_le_pow_left (by norm_num) k)
      _ = 2 ^ (5 * k) * (x + 1) ^ 3 := by
          rw [pow_mul]
          norm_num
  -- split on the sign of 3a - 2k
  rcases le_or_gt (2 * k) (3 * a) with hcase | hcase
  · -- positive side: cancel 2^(5k) and read off the log bound
    have h3 : 2 ^ (3 * a - 2 * k) * 2 ^ (5 * k) ≤
        (x + 1) ^ 3 * 2 ^ (5 * k) := by
      calc 2 ^ (3 * a - 2 * k) * 2 ^ (5 * k)
          = 2 ^ (3 * a - 2 * k + 5 * k) := by rw [pow_add]
        _ = 2 ^ (3 * a + 3 * k) := by congr 1; omega
        _ ≤ 2 ^ (5 * k) * (x + 1) ^ 3 := h2
        _ = (x + 1) ^ 3 * 2 ^ (5 * k) := by ring
    have h4 : 2 ^ (3 * a - 2 * k) ≤ (x + 1) ^ 3 :=
      Nat.le_of_mul_le_mul_right h3 (Nat.pow_pos (by norm_num))
    have h5 : 3 * a - 2 * k ≤ Nat.log 2 ((x + 1) ^ 3) :=
      (Nat.le_log_iff_pow_le (by norm_num)
        (pow_ne_zero _ (Nat.succ_ne_zero x))).mpr h4
    have : d3Term x k = ((3 * a - 2 * k : ℕ) : ℤ) := by
      rw [d3Term, ← ha]; omega
    rw [this]
    exact_mod_cast h5
  · -- negative side: the term is negative, the bound is not
    have : d3Term x k < 0 := by rw [d3Term, ← ha]; omega
    exact le_trans this.le (Int.natCast_nonneg _)

/-- The `D3` term set of a point (the supremand). -/
def d3TermSet (x : ℕ) : Set ℤ :=
  Set.range (d3Term x)

/-- The term set is nonempty (the `k = 0` term). -/
theorem d3TermSet_nonempty (x : ℕ) : (d3TermSet x).Nonempty :=
  ⟨d3Term x 0, 0, rfl⟩

/-- The term set is bounded above (the stopping-rule finiteness lemma
`d3Term_le_bound`), so the `sSup` in `d3` is honest. -/
theorem d3TermSet_bddAbove (x : ℕ) : BddAbove (d3TermSet x) := by
  refine ⟨(Nat.log 2 ((x + 1) ^ 3) : ℤ), ?_⟩
  rintro y ⟨k, rfl⟩
  exact d3Term_le_bound x k

/-- **D3**: `D3(x) = max_{k >= 0} (3 v_2(T^k(x)+1) - 2k)`, as the
honest supremum of the term set over ℤ (attained -- see
`d3_isGreatest`). -/
noncomputable def d3 (x : ℕ) : ℤ :=
  sSup (d3TermSet x)

/-- The supremum is an attained maximum (nonempty + bounded above in
ℤ): the max defining `D3` is attained, exactly as the prose defines
it. -/
theorem d3_isGreatest (x : ℕ) : IsGreatest (d3TermSet x) (d3 x) :=
  ⟨Int.csSup_mem (d3TermSet_nonempty x) (d3TermSet_bddAbove x),
   fun _ hy => le_csSup (d3TermSet_bddAbove x) hy⟩

/-! ### pd times, checkpoint depths, and the H1 horn -/

/-- **pd-time**: `x` is PRESENT-DOMINATED iff
`D3(x) = P(x) = 3 v_2(x+1)` (the defining max is attained at
`k = 0`); otherwise `x` is future-dominated. -/
def IsPd (x : ℕ) : Prop :=
  d3 x = pdVal x

/-- **H1, the cascade/tower horn** (repaired form): checkpoint depths
`v_2(x_k + 1)` TEND TO INFINITY along pd times -- past some index
every pd time exceeds any given depth bound. -/
def PdDepthsTendToInfinity (n : ℕ) : Prop :=
  ∀ V : ℕ, ∃ K : ℕ, ∀ k, K ≤ k → IsPd (collatzT^[k] n) →
    V < padicValNat 2 (collatzT^[k] n + 1)

/-- **L527 (the G1 tower kill).** No divergent positive orbit
realizes H1: divergence is incompatible with checkpoint depths
tending to infinity along pd times. -/
def statement : Prop :=
  ∀ n : ℕ, 1 ≤ n → L529.DivergentOrbit n → ¬ PdDepthsTendToInfinity n

end Collatz.L527

/-! ### The counts and the admissible slopes -/

namespace Reduction

open Collatz

/-- `O_t(n)`: the number of odd terms among `x_0, …, x_{t-1}`, where
`x_s = T^s(n)`. -/
noncomputable def oddCount (n t : ℕ) : ℕ :=
  Set.ncard {s : ℕ | s < t ∧ Odd (collatzT^[s] n)}

/-- A maximal odd run of the orbit of `n` starts at time `s`: `x_s` is odd,
and `s = 0` or `x_{s-1}` is even. -/
def IsRunStart (n s : ℕ) : Prop :=
  Odd (collatzT^[s] n) ∧ (s = 0 ∨ ¬ Odd (collatzT^[s - 1] n))

/-- `N_t(n)`: the number of maximal odd runs that start before time `t`. -/
noncomputable def runCount (n t : ℕ) : ℕ :=
  Set.ncard {s : ℕ | s < t ∧ IsRunStart n s}

/-- The terms `x_0, …, x_{t-1}` are distinct; that is, `t ≤ ρ(n)`. -/
def NoRepeatBefore (n t : ℕ) : Prop :=
  Set.InjOn (fun s => collatzT^[s] n) (Set.Iio t)

/-- The slope `a` is admissible: for some real `Λ` and `B`, every `n ≥ 1`
and every `t` with `x_0, …, x_{t-1}` distinct satisfy
`O_t(n) ≤ a N_t(n) + Λ log₂(n + 1) + B`. -/
def Admissible (a : ℝ) : Prop :=
  ∃ Λ B : ℝ, ∀ n : ℕ, 1 ≤ n → ∀ t : ℕ, NoRepeatBefore n t →
    (oddCount n t : ℝ) ≤ a * runCount n t + Λ * Real.logb 2 (n + 1) + B

/-! ### The depth at one step -/

/-- At an odd `x` the depth drops by one. -/
theorem depth_of_odd {x : ℕ} (hx : Odd x) :
    padicValNat 2 (collatzT x + 1) + 1 = padicValNat 2 (x + 1) := by
  obtain ⟨k, rfl⟩ := hx
  have hT : collatzT (2 * k + 1) = 3 * k + 2 := by
    rw [collatzT_of_odd (by omega)]; omega
  rw [hT, show 3 * k + 2 + 1 = 3 * (k + 1) by ring, show 2 * k + 1 + 1 = 2 * (k + 1) by ring,
    padicValNat.mul (by norm_num) (by omega), padicValNat.mul (by norm_num) (by omega),
    padicValNat.eq_zero_of_not_dvd (by norm_num : ¬ 2 ∣ 3), padicValNat_self]
  omega

/-- At an even `x` the depth is zero. -/
theorem depth_of_not_odd {x : ℕ} (hx : ¬ Odd x) : padicValNat 2 (x + 1) = 0 := by
  apply padicValNat.eq_zero_of_not_dvd
  rw [Nat.not_odd_iff_even] at hx
  obtain ⟨k, rfl⟩ := hx
  omega

/-- An odd `x` has depth at least one. -/
theorem one_le_depth_of_odd {x : ℕ} (hx : Odd x) : 1 ≤ padicValNat 2 (x + 1) := by
  have := depth_of_odd hx
  omega

/-! ### The counts, step by step -/

/-- Counting the times below `t + 1` with a property that holds at `t`: one more than below
`t`. -/
theorem ncard_lt_succ_of_pos {P : ℕ → Prop} {t : ℕ} (hP : P t) :
    Set.ncard {s : ℕ | s < t + 1 ∧ P s} = Set.ncard {s : ℕ | s < t ∧ P s} + 1 := by
  have hfin : {s : ℕ | s < t ∧ P s}.Finite :=
    (Set.finite_lt_nat t).subset fun s hs => hs.1
  have hset : {s : ℕ | s < t + 1 ∧ P s} = insert t {s : ℕ | s < t ∧ P s} := by
    ext s
    change (s < t + 1 ∧ P s) ↔ (s = t ∨ (s < t ∧ P s))
    constructor
    · rintro ⟨hs, hPs⟩
      rcases Nat.lt_succ_iff_lt_or_eq.1 hs with h | h
      · exact Or.inr ⟨h, hPs⟩
      · exact Or.inl h
    · rintro (rfl | ⟨hs, hPs⟩)
      · exact ⟨Nat.lt_succ_self _, hP⟩
      · exact ⟨Nat.lt_succ_of_lt hs, hPs⟩
  have hnot : t ∉ {s : ℕ | s < t ∧ P s} := fun h => lt_irrefl t h.1
  rw [hset, Set.ncard_insert_of_notMem hnot hfin]

/-- Counting the times below `t + 1` with a property that fails at `t`: as many as below `t`. -/
theorem ncard_lt_succ_of_neg {P : ℕ → Prop} {t : ℕ} (hP : ¬ P t) :
    Set.ncard {s : ℕ | s < t + 1 ∧ P s} = Set.ncard {s : ℕ | s < t ∧ P s} := by
  have hset : {s : ℕ | s < t + 1 ∧ P s} = {s : ℕ | s < t ∧ P s} := by
    ext s
    change (s < t + 1 ∧ P s) ↔ (s < t ∧ P s)
    constructor
    · rintro ⟨hs, hPs⟩
      rcases Nat.lt_succ_iff_lt_or_eq.1 hs with h | h
      · exact ⟨h, hPs⟩
      · exact absurd (h ▸ hPs) hP
    · rintro ⟨hs, hPs⟩
      exact ⟨Nat.lt_succ_of_lt hs, hPs⟩
  rw [hset]

/-- The potential `ψ(t) = 3 O_t - 7 N_t + 2t`. -/
noncomputable def psi (n t : ℕ) : ℤ :=
  3 * (oddCount n t : ℤ) - 7 * (runCount n t : ℤ) + 2 * (t : ℤ)

/-- `φ(t) = 3 O_t - 7 N_t`. -/
noncomputable def phi (n t : ℕ) : ℤ :=
  3 * (oddCount n t : ℤ) - 7 * (runCount n t : ℤ)

theorem phi_eq (n t : ℕ) : phi n t = psi n t - 2 * (t : ℤ) := by
  unfold phi psi; ring

/-- At an even time the potential grows by 2. -/
theorem psi_succ_of_not_odd {n t : ℕ} (h : ¬ Odd (collatzT^[t] n)) :
    psi n (t + 1) = psi n t + 2 := by
  have hrun : ¬ IsRunStart n t := fun hs => h hs.1
  have h1 : oddCount n (t + 1) = oddCount n t :=
    ncard_lt_succ_of_neg (P := fun s => Odd (collatzT^[s] n)) h
  have h2 : runCount n (t + 1) = runCount n t :=
    ncard_lt_succ_of_neg (P := fun s => IsRunStart n s) hrun
  unfold psi
  rw [h1, h2]
  push_cast
  ring

/-- At a run start the potential drops by 2. -/
theorem psi_succ_of_runStart {n t : ℕ} (h : IsRunStart n t) :
    psi n (t + 1) = psi n t - 2 := by
  have h1 : oddCount n (t + 1) = oddCount n t + 1 :=
    ncard_lt_succ_of_pos (P := fun s => Odd (collatzT^[s] n)) h.1
  have h2 : runCount n (t + 1) = runCount n t + 1 :=
    ncard_lt_succ_of_pos (P := fun s => IsRunStart n s) h
  unfold psi
  rw [h1, h2]
  push_cast
  ring

/-- At an odd time that is not a run start the potential grows by 5. -/
theorem psi_succ_of_odd_not_runStart {n t : ℕ} (h : Odd (collatzT^[t] n))
    (hrun : ¬ IsRunStart n t) : psi n (t + 1) = psi n t + 5 := by
  have h1 : oddCount n (t + 1) = oddCount n t + 1 :=
    ncard_lt_succ_of_pos (P := fun s => Odd (collatzT^[s] n)) h
  have h2 : runCount n (t + 1) = runCount n t :=
    ncard_lt_succ_of_neg (P := fun s => IsRunStart n s) hrun
  unfold psi
  rw [h1, h2]
  push_cast
  ring

/-! ### Depths and scores along the orbit -/

/-- The depth at time `k`: `v₂(x_k + 1)`. -/
def dep (n k : ℕ) : ℕ := padicValNat 2 (collatzT^[k] n + 1)

/-- The score at time `k`: `3 v₂(x_k + 1) - 2k`. -/
def sc (n k : ℕ) : ℤ := 3 * (dep n k : ℤ) - 2 * (k : ℤ)

theorem dep_succ_of_odd {n k : ℕ} (h : Odd (collatzT^[k] n)) : dep n (k + 1) + 1 = dep n k := by
  unfold dep
  rw [Function.iterate_succ_apply']
  exact depth_of_odd h

theorem dep_of_not_odd {n k : ℕ} (h : ¬ Odd (collatzT^[k] n)) : dep n k = 0 :=
  depth_of_not_odd h

theorem one_le_dep_of_odd {n k : ℕ} (h : Odd (collatzT^[k] n)) : 1 ≤ dep n k :=
  one_le_depth_of_odd h

/-- The terms of the supremum that defines `D3` at `x_e` are the scores of the later times,
shifted by `2e`. -/
theorem d3Term_iterate (n e j : ℕ) :
    L527.d3Term (collatzT^[e] n) j = sc n (e + j) + 2 * (e : ℤ) := by
  unfold L527.d3Term sc dep
  rw [← Function.iterate_add_apply, add_comm j e]
  push_cast
  ring

/-- The scores of the times from `e` on have a maximizer. -/
theorem exists_max_sc (n e : ℕ) : ∃ j, ∀ i, sc n (e + i) ≤ sc n (e + j) := by
  obtain ⟨⟨j, hj⟩, hmax⟩ := L527.d3_isGreatest (collatzT^[e] n)
  refine ⟨j, fun i => ?_⟩
  have hi : L527.d3Term (collatzT^[e] n) i ≤ L527.d3 (collatzT^[e] n) := hmax ⟨i, rfl⟩
  have hj' : L527.d3Term (collatzT^[e] n) j = L527.d3 (collatzT^[e] n) := hj
  rw [← hj', d3Term_iterate, d3Term_iterate] at hi
  linarith

/-- A time that is not pd is followed by a time of strictly larger score. -/
theorem exists_sc_gt_of_not_isPd {n k : ℕ} (h : ¬ L527.IsPd (collatzT^[k] n)) :
    ∃ j, sc n k < sc n (k + j) := by
  obtain ⟨⟨j, hj⟩, hmax⟩ := L527.d3_isGreatest (collatzT^[k] n)
  have hj' : L527.d3Term (collatzT^[k] n) j = L527.d3 (collatzT^[k] n) := hj
  have h0 : L527.d3Term (collatzT^[k] n) 0 ≤ L527.d3 (collatzT^[k] n) := hmax ⟨0, rfl⟩
  have hne : L527.d3 (collatzT^[k] n) ≠ L527.pdVal (collatzT^[k] n) := h
  rw [L527.d3Term_zero] at h0
  have hlt : L527.pdVal (collatzT^[k] n) < L527.d3 (collatzT^[k] n) := lt_of_le_of_ne h0 (Ne.symm hne)
  refine ⟨j, ?_⟩
  have e0 := d3Term_iterate n k 0
  have ej := d3Term_iterate n k j
  rw [L527.d3Term_zero] at e0
  rw [add_zero] at e0
  rw [hj'] at ej
  linarith
/-! ### A stretch that starts at an even time -/

/-- From an even time `e`: the potential stays at or above its value at `e`, and is at least 2
above it just after an even time. -/
theorem psi_stretch {n e : ℕ} (he : ¬ Odd (collatzT^[e] n)) :
    ∀ m : ℕ, psi n e ≤ psi n (e + (m + 1)) ∧
      (¬ Odd (collatzT^[e + m] n) → psi n e + 2 ≤ psi n (e + (m + 1))) := by
  intro m
  induction m with
  | zero =>
    have h := psi_succ_of_not_odd he
    have hidx : e + (0 + 1) = e + 1 := by omega
    rw [hidx, h]
    exact ⟨by omega, fun _ => le_refl _⟩
  | succ m ih =>
    obtain ⟨ih1, ih2⟩ := ih
    have hidx : e + (m + 1 + 1) = e + (m + 1) + 1 := by omega
    by_cases hodd : Odd (collatzT^[e + (m + 1)] n)
    · by_cases hprev : Odd (collatzT^[e + m] n)
      · have hrun : ¬ IsRunStart n (e + (m + 1)) := by
          rintro ⟨-, h0 | h1⟩
          · omega
          · exact h1 (by rwa [show e + (m + 1) - 1 = e + m by omega])
        have h := psi_succ_of_odd_not_runStart hodd hrun
        rw [hidx, h]
        exact ⟨by omega, fun h' => absurd hodd h'⟩
      · have hrun : IsRunStart n (e + (m + 1)) :=
          ⟨hodd, Or.inr (by rwa [show e + (m + 1) - 1 = e + m by omega])⟩
        have h := psi_succ_of_runStart hrun
        have h2 := ih2 hprev
        rw [hidx, h]
        exact ⟨by omega, fun h' => absurd hodd h'⟩
    · have h := psi_succ_of_not_odd hodd
      rw [hidx, h]
      exact ⟨by omega, fun _ => by omega⟩

/-! ### A run -/

/-- From a run start `c`, as long as the depth allows: the depth drops by one at each step, the
times are odd, and the potential is `ψ(c) - 2 + 5i` after `i + 1` steps. -/
theorem run_from_start {n c : ℕ} (hc : IsRunStart n c) :
    ∀ i : ℕ, i + 1 ≤ dep n c →
      dep n (c + (i + 1)) + (i + 1) = dep n c ∧ Odd (collatzT^[c + i] n) ∧
        psi n (c + (i + 1)) = psi n c - 2 + 5 * (i : ℤ) := by
  intro i
  induction i with
  | zero =>
    intro _
    have h1 := dep_succ_of_odd hc.1
    have h2 := psi_succ_of_runStart hc
    have hidx : c + (0 + 1) = c + 1 := by omega
    refine ⟨by rw [hidx]; omega, hc.1, ?_⟩
    rw [hidx, h2]
    push_cast
    ring
  | succ i ih =>
    intro hi
    obtain ⟨ihd, ihodd, ihpsi⟩ := ih (by omega)
    have hodd : Odd (collatzT^[c + (i + 1)] n) := by
      by_contra hne
      have := dep_of_not_odd hne
      omega
    have hrun : ¬ IsRunStart n (c + (i + 1)) := by
      rintro ⟨-, h0 | h1⟩
      · omega
      · exact h1 (by rwa [show c + (i + 1) - 1 = c + i by omega])
    have h1 := dep_succ_of_odd hodd
    have h2 := psi_succ_of_odd_not_runStart hodd hrun
    have hidx : c + (i + 1 + 1) = c + (i + 1) + 1 := by omega
    refine ⟨by rw [hidx]; omega, hodd, ?_⟩
    rw [hidx, h2, ihpsi]
    push_cast
    ring

/-! ### From an even time to the next exit -/

/-- From an even time `e` after which some score exceeds the score at `e` by `q ≥ 1`: there is
a later exit `e'`, an even time that follows an odd one, with `φ(e') ≥ φ(e) + q - 5`. -/
theorem exists_exit {n e : ℕ} {q : ℤ} (he : ¬ Odd (collatzT^[e] n)) (hq : 1 ≤ q)
    (hu : ∃ j, sc n e + q ≤ sc n (e + j)) :
    ∃ e', e < e' ∧ ¬ Odd (collatzT^[e'] n) ∧ Odd (collatzT^[e' - 1] n) ∧
      phi n e + q - 5 ≤ phi n e' := by
  obtain ⟨j, hj⟩ := exists_max_sc n e
  obtain ⟨j0, hj0⟩ := hu
  have hbig : sc n e + q ≤ sc n (e + j) := le_trans hj0 (hj j0)
  have hde : dep n e = 0 := dep_of_not_odd he
  have hjpos : 1 ≤ j := by
    by_contra h
    have h0 : j = 0 := by omega
    rw [h0, add_zero] at hbig
    omega
  have hodd : Odd (collatzT^[e + j] n) := by
    by_contra hne
    have hd := dep_of_not_odd hne
    unfold sc at hbig
    rw [hd, hde] at hbig
    push_cast at hbig
    omega
  have hprev : ¬ Odd (collatzT^[e + (j - 1)] n) := by
    intro hp
    have hd := dep_succ_of_odd hp
    have hm := hj (j - 1)
    rw [show e + (j - 1) + 1 = e + j by omega] at hd
    unfold sc at hm
    have hcast : (dep n (e + (j - 1)) : ℤ) = (dep n (e + j) : ℤ) + 1 := by omega
    rw [hcast] at hm
    push_cast at hm
    omega
  have hrun : IsRunStart n (e + j) :=
    ⟨hodd, Or.inr (by rwa [show e + j - 1 = e + (j - 1) by omega])⟩
  have hd1 : 1 ≤ dep n (e + j) := one_le_dep_of_odd hodd
  obtain ⟨d, hd⟩ : ∃ d, dep n (e + j) = d + 1 := ⟨dep n (e + j) - 1, by omega⟩
  obtain ⟨hdep, hlast, hpsi⟩ := run_from_start hrun d (by omega)
  have hstretch := (psi_stretch he (j - 1)).2 hprev
  rw [show e + (j - 1 + 1) = e + j by omega] at hstretch
  refine ⟨e + j + (d + 1), by omega, ?_, ?_, ?_⟩
  · intro ho
    have := one_le_dep_of_odd ho
    omega
  · rw [show e + j + (d + 1) - 1 = e + j + d by omega]
    exact hlast
  · rw [phi_eq, phi_eq, hpsi]
    unfold sc at hbig
    rw [hde, hd] at hbig
    push_cast at hbig ⊢
    omega

/-! ### Divergent orbits -/

/-- A divergent orbit takes no value twice. -/
theorem injective_of_divergent {n : ℕ} (h : L529.DivergentOrbit n) :
    Function.Injective (fun k => collatzT^[k] n) := by
  have key : ∀ i j : ℕ, i < j → collatzT^[i] n ≠ collatzT^[j] n := by
    intro i j hij heq
    have hper : ∀ m : ℕ, collatzT^[i + m * (j - i)] n = collatzT^[i] n := by
      intro m
      induction m with
      | zero => simp
      | succ m ih =>
        have hidx : i + (m + 1) * (j - i) = (j - i) + (i + m * (j - i)) := by ring
        rw [hidx, Function.iterate_add_apply, ih, ← Function.iterate_add_apply,
          show j - i + i = j by omega, ← heq]
    have hev := (Filter.tendsto_atTop.1 h) (collatzT^[i] n + 1)
    obtain ⟨N, hN⟩ := Filter.eventually_atTop.1 hev
    have hge : N ≤ i + N * (j - i) :=
      le_trans (Nat.le_mul_of_pos_right N (Nat.sub_pos_of_lt hij)) (Nat.le_add_left _ _)
    have h1 := hN (i + N * (j - i)) hge
    rw [hper N] at h1
    omega
  intro i j hij
  by_contra hne
  rcases Nat.lt_or_gt_of_ne hne with h1 | h1
  · exact key i j h1 hij
  · exact key j i h1 hij.symm

/-- Beyond every time there is an even time. -/
theorem exists_not_odd_ge (n K : ℕ) : ∃ e, K ≤ e ∧ ¬ Odd (collatzT^[e] n) := by
  by_contra hnone
  have hcon : ∀ e, K ≤ e → Odd (collatzT^[e] n) := by
    intro e he
    by_contra hne
    exact hnone ⟨e, he, hne⟩
  have hall : ∀ i : ℕ, dep n (K + i) + i = dep n K := by
    intro i
    induction i with
    | zero => simp
    | succ i ih =>
      have := dep_succ_of_odd (hcon (K + i) (by omega))
      rw [show K + (i + 1) = K + i + 1 by omega]
      omega
  have := hall (dep n K + 1)
  omega

/-! ### The theorem -/

/-- **An admissible slope at most `7/3` gives L527.** -/
theorem l527_of_admissible {a : ℝ} (ha : a ≤ 7 / 3) (h : Admissible a) :
    L527.statement := by
  intro n hn hdiv hH1
  obtain ⟨Λ, B, hadm⟩ := h
  have hinj := injective_of_divergent hdiv
  have hphi : ∀ t : ℕ, (phi n t : ℝ) ≤ 3 * (Λ * Real.logb 2 (n + 1) + B) := by
    intro t
    have hno : NoRepeatBefore n t := fun i _ j _ hij => hinj hij
    have h1 := hadm n hn t hno
    have hN : (0 : ℝ) ≤ (runCount n t : ℝ) := Nat.cast_nonneg _
    have h2 : a * (runCount n t : ℝ) ≤ 7 / 3 * (runCount n t : ℝ) :=
      mul_le_mul_of_nonneg_right ha hN
    unfold phi
    push_cast
    linarith
  obtain ⟨K, hK⟩ := hH1 1
  obtain ⟨e0, he0K, he0⟩ := exists_not_odd_ge n (K + 1)
  have hnotpd0 : ¬ L527.IsPd (collatzT^[e0] n) := by
    intro hpd
    have h1 := hK e0 (by omega) hpd
    have hd : padicValNat 2 (collatzT^[e0] n + 1) = 0 := depth_of_not_odd he0
    omega
  obtain ⟨j0, hj0⟩ := exists_sc_gt_of_not_isPd hnotpd0
  obtain ⟨e1, he1, he1even, he1odd, -⟩ := exists_exit (q := 1) he0 le_rfl ⟨j0, by omega⟩
  have hstep : ∀ e, K + 2 ≤ e → ¬ Odd (collatzT^[e] n) → Odd (collatzT^[e - 1] n) →
      ∃ e', e < e' ∧ ¬ Odd (collatzT^[e'] n) ∧ Odd (collatzT^[e' - 1] n) ∧
        phi n e + 1 ≤ phi n e' := by
    intro e heK heven hodd
    have hd0 : dep n e = 0 := dep_of_not_odd heven
    have hd1 : dep n (e - 1) = 1 := by
      have h1 := dep_succ_of_odd hodd
      rw [show e - 1 + 1 = e by omega] at h1
      omega
    have hnotpd : ¬ L527.IsPd (collatzT^[e - 1] n) := by
      intro hpd
      have h1 := hK (e - 1) (by omega) hpd
      unfold dep at hd1
      omega
    obtain ⟨j, hj⟩ := exists_sc_gt_of_not_isPd hnotpd
    have hjpos : 1 ≤ j := by
      by_contra hj0
      have h0 : j = 0 := by omega
      rw [h0, add_zero] at hj
      omega
    have hsc : sc n e + 6 ≤ sc n (e + (j - 1)) := by
      have hidx : e - 1 + j = e + (j - 1) := by omega
      rw [hidx] at hj
      have he : sc n (e - 1) = sc n e + 5 := by
        unfold sc
        rw [hd1, hd0]
        push_cast
        omega
      omega
    obtain ⟨e', h1, h2, h3, h4⟩ := exists_exit (q := 6) heven (by norm_num) ⟨j - 1, hsc⟩
    exact ⟨e', h1, h2, h3, by omega⟩
  have hiter : ∀ M : ℕ, ∃ e, K + 2 ≤ e ∧ ¬ Odd (collatzT^[e] n) ∧ Odd (collatzT^[e - 1] n) ∧
      phi n e1 + (M : ℤ) ≤ phi n e := by
    intro M
    induction M with
    | zero => exact ⟨e1, by omega, he1even, he1odd, by simp⟩
    | succ M ih =>
      obtain ⟨e, heK, heven, hodd, hphiM⟩ := ih
      obtain ⟨e', h1, h2, h3, h4⟩ := hstep e heK heven hodd
      exact ⟨e', by omega, h2, h3, by push_cast; omega⟩
  obtain ⟨M, hM⟩ := exists_nat_gt (3 * (Λ * Real.logb 2 (n + 1) + B) - (phi n e1 : ℝ))
  obtain ⟨e, -, -, -, hle⟩ := hiter M
  have h1 := hphi e
  have h2 : ((phi n e1 : ℤ) : ℝ) + (M : ℝ) ≤ ((phi n e : ℤ) : ℝ) := by exact_mod_cast hle
  linarith

end Reduction

#check @Reduction.l527_of_admissible
#print axioms Reduction.l527_of_admissible

/-! ### From clause (b) to the goal

This part proves the last step of the reduction: the number
`a_c(9/4, 32) < 23/10`, and that clause (b), taken as a hypothesis, gives
L527 from a power saving at `(9/4, 32)`. Clause (b) itself is proved later
in the file: `clauseB_of_link` gives it from the statement of the counted
predecessor paths, and `admissible_of_powerSaving` states it with no
hypothesis. -/

namespace Reduction

open Collatz

/-- The accelerated map on odd numbers: `S(y) = (3y + 1) / 2^{v₂(3y + 1)}`. -/
def syr (y : ℕ) : ℕ := (3 * y + 1) / 2 ^ padicValNat 2 (3 * y + 1)

/-- `e_i = v₂(3 y_i + 1)`, where `y_i = S^i(y)` is the `i`-th odd term of the orbit of an odd
`y`. -/
def expo (y i : ℕ) : ℕ := padicValNat 2 (3 * syr^[i] y + 1)

/-- `G_i`: the number of `k < i` with `e_k > 1`, that is, of gaps after the first `i` odd
terms. -/
noncomputable def gapCount (y i : ℕ) : ℕ :=
  Set.ncard {k : ℕ | k < i ∧ 1 < expo y k}

/-- `τ_q = 1 + ∑_{k < q - 1} e_k`: the time just after the `q`-th odd term is consumed. -/
def consumedTime (y q : ℕ) : ℕ := 1 + ∑ k ∈ Finset.range (q - 1), expo y k

/-- The bit length `b(y) = ⌊log₂ y⌋ + 1` of a positive integer. -/
def bitLength (y : ℕ) : ℕ := Nat.log 2 y + 1

/-- The odd start `y` is counted at the parameters `(A, L)`: for some `q` with
`L b(y) ≤ q ≤ L (b(y) + 1)`, the first `q` odd terms are consumed before any repeat, and every
suffix of them has more odd terms than `A` times its number of gaps. -/
def IsCounted (A : ℝ) (L y : ℕ) : Prop :=
  Odd y ∧ ∃ q : ℕ, L * bitLength y ≤ q ∧ q ≤ L * (bitLength y + 1) ∧
    NoRepeatBefore y (consumedTime y q) ∧
    ∀ i : ℕ, i < q → A * ((gapCount y (q - 1) : ℝ) - (gapCount y i : ℝ)) < (q : ℝ) - (i : ℝ)

/-- `E_{A,L}(H)`: the number of counted odd starts below `2^H`. -/
noncomputable def exceptionalCount (A : ℝ) (L H : ℕ) : ℕ :=
  Set.ncard {y : ℕ | y < 2 ^ H ∧ IsCounted A L y}

/-- A power saving for the count: `E_{A,L}(H) ≤ C 2^{(1 - δ) H}` for some `δ > 0` and `C`, at
every `H`. -/
def PowerSaving (A : ℝ) (L : ℕ) : Prop :=
  ∃ δ : ℝ, 0 < δ ∧ ∃ C : ℝ, ∀ H : ℕ,
    (exceptionalCount A L H : ℝ) ≤ C * (2 : ℝ) ^ ((1 - δ) * (H : ℝ))

/-- `κ = 1 / (2 - log₂ 3)`. -/
noncomputable def kappa : ℝ := 1 / (2 - Real.logb 2 3)

/-- The critical slope `a_c(A, L) = A (L - κ) / (L - κ - κ (A/2 - 1)₊)`. -/
noncomputable def criticalSlope (A : ℝ) (L : ℕ) : ℝ :=
  A * ((L : ℝ) - kappa) / ((L : ℝ) - kappa - kappa * max (A / 2 - 1) 0)

/-- Clause (b), as a proposition: a power saving for the count makes every slope above the
critical one admissible. -/
def ClauseB : Prop :=
  ∀ {A : ℝ} {L : ℕ}, 1 < A → A < 7 / 3 → 3 ≤ L → PowerSaving A L →
    ∀ {a : ℝ}, criticalSlope A L < a → Admissible a

/-- `log₂ 3 < 8/5`, from `3^5 < 2^8`. -/
theorem logb_two_three_lt : Real.logb 2 3 < 8 / 5 := by
  have h1 : Real.logb 2 ((3 : ℝ) ^ (5 : ℕ)) < Real.logb 2 ((2 : ℝ) ^ (8 : ℕ)) :=
    Real.logb_lt_logb (by norm_num) (by norm_num) (by norm_num)
  rw [Real.logb_pow, Real.logb_pow, Real.logb_self_eq_one (by norm_num)] at h1
  push_cast at h1
  linarith

/-- `1 < log₂ 3`, from `2 < 3`. -/
theorem one_lt_logb_two_three : 1 < Real.logb 2 3 := by
  have h1 : Real.logb 2 2 < Real.logb 2 3 :=
    Real.logb_lt_logb (by norm_num) (by norm_num) (by norm_num)
  rwa [Real.logb_self_eq_one (by norm_num)] at h1

/-- `1 < κ < 5/2`. -/
theorem kappa_bounds : 1 < kappa ∧ kappa < 5 / 2 := by
  have h1 := logb_two_three_lt
  have h2 := one_lt_logb_two_three
  have hpos : (0 : ℝ) < 2 - Real.logb 2 3 := by linarith
  unfold kappa
  constructor
  · rw [lt_div_iff₀ hpos]; linarith
  · rw [div_lt_iff₀ hpos]; linarith

/-- The number of clause (d): `a_c(9/4, 32) < 23/10`. -/
theorem criticalSlope_lt : criticalSlope (9 / 4) 32 < 23 / 10 := by
  obtain ⟨h1, h2⟩ := kappa_bounds
  unfold criticalSlope
  have hmax : max ((9 / 4 : ℝ) / 2 - 1) 0 = 1 / 8 := by
    rw [max_eq_left (by norm_num)]; norm_num
  rw [hmax]
  have hden : (0 : ℝ) < ((32 : ℕ) : ℝ) - kappa - kappa * (1 / 8) := by
    push_cast; linarith
  rw [div_lt_iff₀ hden]
  push_cast
  linarith

/-- Given clause (b), a power saving for `E_{9/4,32}` gives L527. -/
theorem l527_of_powerSaving_of_clauseB (hb : ClauseB) (h : PowerSaving (9 / 4) 32) :
    L527.statement :=
  l527_of_admissible (a := 23 / 10) (by norm_num)
    (hb (by norm_num) (by norm_num) (by norm_num) h criticalSlope_lt)

end Reduction

#check @Reduction.criticalSlope_lt
#print axioms Reduction.l527_of_powerSaving_of_clauseB

/-! ### Cylinders of the accelerated map

The odd numbers whose first exponents are prescribed form one residue class.
This part starts that proof: one step. -/

namespace Reduction

/-- A power of 2 that divides `n` exactly: `n = 2^e w` with `w` odd, where `e = v₂(n)`. -/
theorem exists_odd_cofactor {n : ℕ} (hn : n ≠ 0) :
    ∃ w, n = 2 ^ padicValNat 2 n * w ∧ ¬ 2 ∣ w := by
  obtain ⟨w, hw⟩ : 2 ^ padicValNat 2 n ∣ n := pow_padicValNat_dvd
  refine ⟨w, hw, fun h2 => ?_⟩
  have hdvd : 2 ^ (padicValNat 2 n + 1) ∣ n := by
    rw [pow_succ]
    calc 2 ^ padicValNat 2 n * 2 ∣ 2 ^ padicValNat 2 n * w := Nat.mul_dvd_mul_left _ h2
      _ = n := hw.symm
  have hle := (padicValNat_dvd_iff_le hn).1 hdvd
  omega

/-- If `n = 2^e w` with `w` odd, then `v₂(n) = e`. -/
theorem padicValNat_two_pow_mul {e w : ℕ} (hw : ¬ 2 ∣ w) : padicValNat 2 (2 ^ e * w) = e := by
  have hw0 : w ≠ 0 := by
    rintro rfl
    exact hw (dvd_zero 2)
  rw [padicValNat.mul (by positivity) hw0, padicValNat.prime_pow,
    padicValNat.eq_zero_of_not_dvd hw, add_zero]

/-- The exponent of one step depends only on a residue: `v₂(n) = e` exactly when
`n % 2^{e+1} = 2^e`, for `n ≠ 0`. -/
theorem padicValNat_two_eq_iff {n e : ℕ} (hn : n ≠ 0) :
    padicValNat 2 n = e ↔ n % 2 ^ (e + 1) = 2 ^ e := by
  constructor
  · intro h
    obtain ⟨w, hw, hodd⟩ := exists_odd_cofactor hn
    rw [h] at hw
    obtain ⟨k, hk⟩ : ∃ k, w = 2 * k + 1 := ⟨w / 2, by omega⟩
    have h1 : (2 * k + 1) % 2 = 1 := by omega
    rw [hw, hk, pow_succ, Nat.mul_mod_mul_left, h1, mul_one]
  · intro h
    have hpos : 0 < 2 ^ e := by positivity
    have hdvd : 2 ^ e ∣ n := by
      have h2 : 2 ^ e ∣ 2 ^ (e + 1) := ⟨2, by rw [pow_succ]⟩
      exact (Nat.dvd_mod_iff h2).1 (h ▸ dvd_rfl)
    have hnot : ¬ 2 ^ (e + 1) ∣ n := by
      intro hd
      have h0 := Nat.mod_eq_zero_of_dvd hd
      omega
    have hle := (padicValNat_dvd_iff_le hn).1 hdvd
    have hlt : ¬ e + 1 ≤ padicValNat 2 n := fun hc => hnot ((padicValNat_dvd_iff_le hn).2 hc)
    omega

/-- One step is affine on a residue class: if `v₂(3y + 1) = e`, then every
`y + 2^{e+1} t` has the same exponent, and its image is `S(y) + 6t`. -/
theorem syr_add_two_pow_mul {y e : ℕ} (he : padicValNat 2 (3 * y + 1) = e) (t : ℕ) :
    padicValNat 2 (3 * (y + 2 ^ (e + 1) * t) + 1) = e ∧
      syr (y + 2 ^ (e + 1) * t) = syr y + 6 * t := by
  obtain ⟨w, hw, hodd⟩ := exists_odd_cofactor (n := 3 * y + 1) (by omega)
  rw [he] at hw
  have hsum : 3 * (y + 2 ^ (e + 1) * t) + 1 = 2 ^ e * (w + 6 * t) := by
    have h1 : 3 * (y + 2 ^ (e + 1) * t) + 1 = (3 * y + 1) + 2 ^ e * (6 * t) := by
      rw [pow_succ]; ring
    rw [h1, hw]; ring
  have hodd' : ¬ 2 ∣ w + 6 * t := by omega
  have hv : padicValNat 2 (3 * (y + 2 ^ (e + 1) * t) + 1) = e := by
    rw [hsum]; exact padicValNat_two_pow_mul hodd'
  refine ⟨hv, ?_⟩
  have hpos : 0 < 2 ^ e := by positivity
  have h1 : syr (y + 2 ^ (e + 1) * t) = w + 6 * t := by
    unfold syr
    rw [hv, hsum, Nat.mul_div_cancel_left _ hpos]
  have h2 : syr y = w := by
    unfold syr
    rw [he, hw, Nat.mul_div_cancel_left _ hpos]
  rw [h1, h2]

end Reduction

#print axioms Reduction.syr_add_two_pow_mul
#print axioms Reduction.padicValNat_two_eq_iff

/-! ### A cylinder is one residue class -/

namespace Reduction

/-- The image of the accelerated map is odd. -/
theorem not_two_dvd_syr (y : ℕ) : ¬ 2 ∣ syr y := by
  obtain ⟨w, hw, hodd⟩ := exists_odd_cofactor (n := 3 * y + 1) (by omega)
  have h : syr y = w := by
    unfold syr
    generalize padicValNat 2 (3 * y + 1) = v at hw ⊢
    rw [hw]
    exact Nat.mul_div_cancel_left _ (by positivity)
  rw [h]
  exact hodd

/-- `y` lies in the cylinder of the exponents `es`: its first exponents under the accelerated
map are those of the list, in order. -/
def InCyl : List ℕ → ℕ → Prop
  | [], _ => True
  | e :: es, y => padicValNat 2 (3 * y + 1) = e ∧ InCyl es (syr y)

/-- A cylinder is invariant under translation by multiples of `2^{1 + sum of the exponents}`. -/
theorem inCyl_add (es : List ℕ) : ∀ y k : ℕ, InCyl es y → InCyl es (y + 2 ^ (1 + es.sum) * k) := by
  induction es with
  | nil => intro y k _; trivial
  | cons e es ih =>
    intro y k h
    obtain ⟨he, hrest⟩ := h
    have hidx : 2 ^ (1 + (e :: es).sum) * k = 2 ^ (e + 1) * (2 ^ es.sum * k) := by
      rw [List.sum_cons]; ring
    obtain ⟨h1, h2⟩ := syr_add_two_pow_mul he (2 ^ es.sum * k)
    rw [hidx]
    refine ⟨h1, ?_⟩
    rw [h2, show 6 * (2 ^ es.sum * k) = 2 ^ (1 + es.sum) * (3 * k) by ring]
    exact ih _ _ hrest

/-- Two members of a cylinder, the smaller first, differ by a multiple of
`2^{1 + sum of the exponents}`. -/
theorem inCyl_dvd_sub (es : List ℕ) : ∀ y d : ℕ, ¬ 2 ∣ y → ¬ 2 ∣ y + d → InCyl es y →
    InCyl es (y + d) → 2 ^ (1 + es.sum) ∣ d := by
  induction es with
  | nil =>
    intro y d hy hyd _ _
    simp only [List.sum_nil, add_zero, pow_one]
    omega
  | cons e es ih =>
    intro y d _ _ h h'
    obtain ⟨he, hrest⟩ := h
    obtain ⟨he', hrest'⟩ := h'
    -- the first exponent fixes the residue modulo 2^(e+1)
    have h1 := (padicValNat_two_eq_iff (n := 3 * y + 1) (by omega)).1 he
    have h2 := (padicValNat_two_eq_iff (n := 3 * (y + d) + 1) (by omega)).1 he'
    have hmod : (3 * y + 1) ≡ (3 * y + 1) + 3 * d [MOD 2 ^ (e + 1)] := by
      have h3 : 3 * (y + d) + 1 = (3 * y + 1) + 3 * d := by ring
      rw [h3] at h2
      exact h1.trans h2.symm
    have hdvd3 : 2 ^ (e + 1) ∣ 3 * d := by
      have := (Nat.modEq_iff_dvd' (Nat.le_add_right _ _)).1 hmod
      simpa using this
    have hcop : Nat.Coprime (2 ^ (e + 1)) 3 := Nat.Coprime.pow_left _ (by norm_num)
    obtain ⟨t, ht⟩ : 2 ^ (e + 1) ∣ d := hcop.dvd_of_dvd_mul_left hdvd3
    -- the images differ by 6t
    obtain ⟨-, hsyr⟩ := syr_add_two_pow_mul he t
    rw [← ht] at hsyr
    rw [hsyr] at hrest'
    have hrec := ih (syr y) (6 * t) (not_two_dvd_syr y)
      (by rw [← hsyr]; exact not_two_dvd_syr _) hrest hrest'
    -- 2^(1 + S) divides 6t, so 2^S divides t
    have h6 : 2 ^ (1 + es.sum) ∣ 2 * (3 * t) := by
      rw [show 2 * (3 * t) = 6 * t by ring]; exact hrec
    have h3t : 2 ^ es.sum ∣ 3 * t := by
      rw [show 1 + es.sum = es.sum + 1 by ring, pow_succ, mul_comm (2 ^ es.sum) 2] at h6
      exact Nat.dvd_of_mul_dvd_mul_left (by norm_num) h6
    have hcop' : Nat.Coprime (2 ^ es.sum) 3 := Nat.Coprime.pow_left _ (by norm_num)
    obtain ⟨s, hs⟩ : 2 ^ es.sum ∣ t := hcop'.dvd_of_dvd_mul_left h3t
    refine ⟨s, ?_⟩
    rw [ht, hs, List.sum_cons]
    ring

/-- A power of 2 is 1 or 2 modulo 3. -/
theorem two_pow_mod_three (n : ℕ) : 2 ^ n % 3 = 1 ∨ 2 ^ n % 3 = 2 := by
  induction n with
  | zero => left; norm_num
  | succ n ih =>
    rw [pow_succ]
    omega

/-- Every cylinder of positive exponents has an odd member. -/
theorem exists_inCyl (es : List ℕ) (hpos : ∀ e ∈ es, 1 ≤ e) : ∃ y, ¬ 2 ∣ y ∧ InCyl es y := by
  induction es with
  | nil => exact ⟨1, by omega, trivial⟩
  | cons e es ih =>
    obtain ⟨z, hz, hcyl⟩ := ih (fun e' he' => hpos e' (List.mem_cons_of_mem _ he'))
    have he1 : 1 ≤ e := hpos e (List.mem_cons_self)
    obtain ⟨e', rfl⟩ : ∃ e', e = e' + 1 := ⟨e - 1, by omega⟩
    -- choose j < 3 with 2^e (z + 2^(1+S) j) = 1 mod 3
    have hu := two_pow_mod_three (e' + 1 + (1 + es.sum))
    have hsplit : ∀ j : ℕ, 2 ^ (e' + 1) * (z + 2 ^ (1 + es.sum) * j) =
        2 ^ (e' + 1) * z + 2 ^ (e' + 1 + (1 + es.sum)) * j := by
      intro j; rw [pow_add (2 : ℕ) (e' + 1) (1 + es.sum)]; ring
    obtain ⟨j, hj⟩ : ∃ j : ℕ, (2 ^ (e' + 1) * (z + 2 ^ (1 + es.sum) * j)) % 3 = 1 := by
      have h0 := hsplit 0
      have h1 := hsplit 1
      have h2 := hsplit 2
      have key : (2 ^ (e' + 1) * z + 2 ^ (e' + 1 + (1 + es.sum)) * 0) % 3 = 1 ∨
          (2 ^ (e' + 1) * z + 2 ^ (e' + 1 + (1 + es.sum)) * 1) % 3 = 1 ∨
          (2 ^ (e' + 1) * z + 2 ^ (e' + 1 + (1 + es.sum)) * 2) % 3 = 1 := by omega
      rcases key with k | k | k
      · exact ⟨0, by rw [h0]; exact k⟩
      · exact ⟨1, by rw [h1]; exact k⟩
      · exact ⟨2, by rw [h2]; exact k⟩
    set z' := z + 2 ^ (1 + es.sum) * j with hz'
    have hz'odd : ¬ 2 ∣ z' := by
      have h2 : 2 ∣ 2 ^ (1 + es.sum) * j := by
        rw [pow_add, pow_one]; exact ⟨2 ^ es.sum * j, by ring⟩
      omega
    have hz'cyl : InCyl es z' := inCyl_add es z j hcyl
    -- y = (2^e z' - 1) / 3
    obtain ⟨y, hy⟩ : ∃ y, 3 * y + 1 = 2 ^ (e' + 1) * z' :=
      ⟨2 ^ (e' + 1) * z' / 3, by omega⟩
    have hv : padicValNat 2 (3 * y + 1) = e' + 1 := by
      rw [hy]; exact padicValNat_two_pow_mul hz'odd
    have hsyr : syr y = z' := by
      unfold syr
      rw [hv, hy, Nat.mul_div_cancel_left _ (by positivity)]
    refine ⟨y, ?_, hv, by rw [hsyr]; exact hz'cyl⟩
    have heven : 2 ∣ 2 ^ (e' + 1) * z' := ⟨2 ^ e' * z', by rw [pow_succ]; ring⟩
    omega

end Reduction

#print axioms Reduction.inCyl_add
#print axioms Reduction.inCyl_dvd_sub
#print axioms Reduction.exists_inCyl

/-! ### The members of a cylinder in one shell -/

namespace Reduction

/-- Membership in a cylinder is the same for `y` and `y + 2^{1 + sum} k`. -/
theorem inCyl_add_iff (es : List ℕ) :
    ∀ y k : ℕ, InCyl es (y + 2 ^ (1 + es.sum) * k) ↔ InCyl es y := by
  induction es with
  | nil => intro y k; exact Iff.rfl
  | cons e es ih =>
    intro y k
    refine ⟨fun h => ?_, fun h => inCyl_add (e :: es) y k h⟩
    obtain ⟨he', hrest'⟩ := h
    have hidx : 2 ^ (1 + (e :: es).sum) * k = 2 ^ (e + 1) * (2 ^ es.sum * k) := by
      rw [List.sum_cons]; ring
    rw [hidx] at he' hrest'
    have he : padicValNat 2 (3 * y + 1) = e := by
      have h1 := (padicValNat_two_eq_iff
        (n := 3 * (y + 2 ^ (e + 1) * (2 ^ es.sum * k)) + 1) (by omega)).1 he'
      rw [show 3 * (y + 2 ^ (e + 1) * (2 ^ es.sum * k)) + 1 =
        (3 * y + 1) + 2 ^ (e + 1) * (3 * (2 ^ es.sum * k)) by ring,
        Nat.add_mul_mod_self_left] at h1
      exact (padicValNat_two_eq_iff (n := 3 * y + 1) (by omega)).2 h1
    obtain ⟨-, h2⟩ := syr_add_two_pow_mul he (2 ^ es.sum * k)
    rw [h2, show 6 * (2 ^ es.sum * k) = 2 ^ (1 + es.sum) * (3 * k) by ring] at hrest'
    exact ⟨he, (ih _ _).1 hrest'⟩

/-- A cylinder of positive exponents is one residue class: there is an odd `c < 2^{1 + sum}`
such that the odd members of the cylinder are the `y` with `y % 2^{1 + sum} = c`. -/
theorem exists_residue_inCyl (es : List ℕ) (hpos : ∀ e ∈ es, 1 ≤ e) :
    ∃ c, c < 2 ^ (1 + es.sum) ∧ ¬ 2 ∣ c ∧
      ∀ y, (¬ 2 ∣ y ∧ InCyl es y) ↔ y % 2 ^ (1 + es.sum) = c := by
  obtain ⟨y0, hy0, hcyl0⟩ := exists_inCyl es hpos
  set P := 2 ^ (1 + es.sum) with hP
  have hPpos : 0 < P := by positivity
  have hPeven : 2 ∣ P := ⟨2 ^ es.sum, by rw [hP, pow_add, pow_one]⟩
  have hdecomp : ∀ y, y = y % P + P * (y / P) := fun y => (Nat.mod_add_div y P).symm
  have hc0cyl : InCyl es (y0 % P) := by
    have h := hcyl0
    rw [hdecomp y0] at h
    exact (inCyl_add_iff es _ _).1 h
  have hc0odd : ¬ 2 ∣ y0 % P := by
    intro hd
    apply hy0
    have h2 : 2 ∣ P * (y0 / P) := Dvd.dvd.mul_right hPeven _
    have hsum : 2 ∣ y0 % P + P * (y0 / P) := dvd_add hd h2
    rwa [← hdecomp y0] at hsum
  refine ⟨y0 % P, Nat.mod_lt _ hPpos, hc0odd, fun y => ⟨fun h => ?_, fun h => ?_⟩⟩
  · obtain ⟨hyodd, hycyl⟩ := h
    rcases le_total (y0 % P) y with hle | hle
    · obtain ⟨d, rfl⟩ := Nat.exists_eq_add_of_le hle
      have hd := inCyl_dvd_sub es (y0 % P) d hc0odd hyodd hc0cyl hycyl
      obtain ⟨k, rfl⟩ := hd
      rw [Nat.add_mul_mod_self_left, Nat.mod_mod]
    · obtain ⟨d, hd⟩ := Nat.exists_eq_add_of_le hle
      rw [hd] at hc0cyl hc0odd
      have hdvd := inCyl_dvd_sub es y d hyodd hc0odd hycyl hc0cyl
      have hlt : y + d < P := hd ▸ Nat.mod_lt _ hPpos
      have hd0 : d = 0 := Nat.eq_zero_of_dvd_of_lt hdvd (by omega)
      rw [hd, hd0, add_zero]
      exact Nat.mod_eq_of_lt (by omega)
  · have hy := hdecomp y
    rw [h] at hy
    refine ⟨?_, ?_⟩
    · intro hd
      apply hc0odd
      have h2 : 2 ∣ P * (y / P) := Dvd.dvd.mul_right hPeven _
      rw [hy] at hd
      exact (Nat.dvd_add_left h2).1 hd
    · rw [hy]
      exact inCyl_add es _ _ hc0cyl

/-- The numbers of `[P a, 2 P a)` in one residue class modulo `P` number exactly `a`. -/
theorem ncard_residue_shell {P a c : ℕ} (hP : 0 < P) (hc : c < P) :
    Set.ncard {y : ℕ | P * a ≤ y ∧ y < P * (2 * a) ∧ y % P = c} = a := by
  have himage : {y : ℕ | P * a ≤ y ∧ y < P * (2 * a) ∧ y % P = c} =
      (fun k => c + P * k) '' (Finset.Ico a (2 * a) : Set ℕ) := by
    ext y
    constructor
    · rintro ⟨h1, h2, h3⟩
      refine ⟨y / P, ?_, ?_⟩
      · have hy : y = c + P * (y / P) := by
          have := (Nat.mod_add_div y P).symm
          rwa [h3] at this
        rw [Finset.coe_Ico, Set.mem_Ico]
        constructor
        · by_contra hlt
          have hk : y / P + 1 ≤ a := by omega
          have : P * (y / P + 1) ≤ P * a := Nat.mul_le_mul_left P hk
          have hexp : P * (y / P + 1) = P * (y / P) + P := by ring
          omega
        · by_contra hge
          have hk : 2 * a ≤ y / P := by omega
          have : P * (2 * a) ≤ P * (y / P) := Nat.mul_le_mul_left P hk
          omega
      · have := (Nat.mod_add_div y P)
        rw [h3] at this
        exact this
    · rintro ⟨k, hk, rfl⟩
      rw [Finset.coe_Ico, Set.mem_Ico] at hk
      have h1 : P * a ≤ P * k := Nat.mul_le_mul_left P hk.1
      have h2 : P * (k + 1) ≤ P * (2 * a) := Nat.mul_le_mul_left P (by omega)
      have hexp : P * (k + 1) = P * k + P := by ring
      change P * a ≤ c + P * k ∧ c + P * k < P * (2 * a) ∧ (c + P * k) % P = c
      refine ⟨by omega, by omega, ?_⟩
      rw [Nat.add_mul_mod_self_left]
      exact Nat.mod_eq_of_lt hc
  have hinj : Function.Injective (fun k : ℕ => c + P * k) := by
    intro k1 k2 h
    have h' : P * k1 = P * k2 := by
      have : c + P * k1 = c + P * k2 := h
      omega
    exact Nat.eq_of_mul_eq_mul_left hP h'
  rw [himage, Set.ncard_image_of_injective _ hinj, Set.ncard_coe_finset, Nat.card_Ico]
  omega

/-- **The count of a cylinder in a shell.** For exponents `≥ 1` with `sum + 2 ≤ h`, exactly
`2^{h - 2 - sum}` odd numbers of `h` bits lie in the cylinder. -/
theorem ncard_inCyl_shell (es : List ℕ) (hpos : ∀ e ∈ es, 1 ≤ e) {h : ℕ} (hh : es.sum + 2 ≤ h) :
    Set.ncard {y : ℕ | 2 ^ (h - 1) ≤ y ∧ y < 2 ^ h ∧ ¬ 2 ∣ y ∧ InCyl es y} =
      2 ^ (h - 2 - es.sum) := by
  obtain ⟨c, hc, -, hiff⟩ := exists_residue_inCyl es hpos
  have hP : 0 < 2 ^ (1 + es.sum) := by positivity
  have h1 : 2 ^ (h - 1) = 2 ^ (1 + es.sum) * 2 ^ (h - 2 - es.sum) := by
    rw [← pow_add]; congr 1; omega
  have h2 : 2 ^ h = 2 ^ (1 + es.sum) * (2 * 2 ^ (h - 2 - es.sum)) := by
    rw [← pow_succ', ← pow_add]; congr 1; omega
  have hset : {y : ℕ | 2 ^ (h - 1) ≤ y ∧ y < 2 ^ h ∧ ¬ 2 ∣ y ∧ InCyl es y} =
      {y : ℕ | 2 ^ (1 + es.sum) * 2 ^ (h - 2 - es.sum) ≤ y ∧
        y < 2 ^ (1 + es.sum) * (2 * 2 ^ (h - 2 - es.sum)) ∧ y % 2 ^ (1 + es.sum) = c} := by
    ext y
    change (2 ^ (h - 1) ≤ y ∧ y < 2 ^ h ∧ ¬ 2 ∣ y ∧ InCyl es y) ↔ _
    rw [h1, h2, hiff y]
    exact Iff.rfl
  rw [hset]
  exact ncard_residue_shell hP hc

end Reduction

#print axioms Reduction.ncard_inCyl_shell

/-! ### Cylinders and exponents; one accelerated step in shortcut steps -/

namespace Reduction

open Collatz

/-- The exponents of the orbit of `syr y` are those of `y`, shifted by one. -/
theorem expo_succ (y i : ℕ) : expo y (i + 1) = expo (syr y) i := by
  unfold expo
  rw [Function.iterate_succ_apply]

/-- Membership in a cylinder says that the first exponents of the orbit are those of the
list, in order. -/
theorem inCyl_iff_expo (es : List ℕ) :
    ∀ y : ℕ, InCyl es y ↔ ∀ i : ℕ, ∀ h : i < es.length, expo y i = es[i] := by
  induction es with
  | nil =>
    intro y
    constructor
    · intro _ i hi
      exact absurd hi (by simp)
    · intro _
      trivial
  | cons e es ih =>
    intro y
    constructor
    · rintro ⟨he, hrest⟩ i hi
      cases i with
      | zero => simpa [expo] using he
      | succ i =>
        have hi' : i < es.length := by simpa using hi
        have h := (ih (syr y)).mp hrest i hi'
        rw [expo_succ]
        simpa using h
    · intro h
      refine ⟨?_, (ih (syr y)).mpr ?_⟩
      · have h0 := h 0 (by simp)
        simpa [expo] using h0
      · intro i hi
        have h1 := h (i + 1) (by simpa using hi)
        rw [expo_succ] at h1
        simpa using h1

/-- The count of a cylinder in a bit shell, in terms of the exponents of the orbit: for
positive exponents `es` with `1 + ∑ es ≤ h - 1`, exactly `2^(h - 2 - ∑ es)` odd numbers of `h`
bits have `e_i = es[i]` for every `i` below the length of `es`. -/
theorem ncard_expo_shell (es : List ℕ) (hpos : ∀ e ∈ es, 1 ≤ e) {h : ℕ} (hh : es.sum + 2 ≤ h) :
    Set.ncard {y : ℕ | 2 ^ (h - 1) ≤ y ∧ y < 2 ^ h ∧ ¬ 2 ∣ y ∧
      ∀ i : ℕ, ∀ hi : i < es.length, expo y i = es[i]} = 2 ^ (h - 2 - es.sum) := by
  have hset : {y : ℕ | 2 ^ (h - 1) ≤ y ∧ y < 2 ^ h ∧ ¬ 2 ∣ y ∧
      ∀ i : ℕ, ∀ hi : i < es.length, expo y i = es[i]} =
      {y : ℕ | 2 ^ (h - 1) ≤ y ∧ y < 2 ^ h ∧ ¬ 2 ∣ y ∧ InCyl es y} := by
    ext y
    constructor
    · rintro ⟨h1, h2, h3, h4⟩
      exact ⟨h1, h2, h3, (inCyl_iff_expo es y).mpr h4⟩
    · rintro ⟨h1, h2, h3, h4⟩
      exact ⟨h1, h2, h3, (inCyl_iff_expo es y).mp h4⟩
  rw [hset]
  exact ncard_inCyl_shell es hpos hh

/-- For odd `y` with `3y + 1 = 2^v w`, the `k`-th shortcut iterate is `2^(v - k) w` for
`1 ≤ k ≤ v`. -/
theorem collatzT_iterate_of_odd {y v w : ℕ} (hy : y % 2 = 1) (hw : 3 * y + 1 = 2 ^ v * w) :
    ∀ k : ℕ, 1 ≤ k → k ≤ v → collatzT^[k] y = 2 ^ (v - k) * w := by
  intro k hk
  induction k, hk using Nat.le_induction with
  | base =>
    intro hv
    rw [Function.iterate_one, collatzT_of_odd hy, hw]
    obtain ⟨u, rfl⟩ : ∃ u, v = u + 1 := ⟨v - 1, by omega⟩
    rw [Nat.add_sub_cancel, pow_succ, mul_assoc, mul_comm 2 w, ← mul_assoc]
    exact Nat.mul_div_cancel _ (by norm_num)
  | succ k hk ih =>
    intro hv
    have hprev := ih (by omega)
    rw [Function.iterate_succ_apply', hprev]
    obtain ⟨u, hu⟩ : ∃ u, v - k = u + 1 := ⟨v - k - 1, by omega⟩
    have hsub : v - (k + 1) = u := by omega
    rw [hu, hsub]
    have heven : (2 ^ (u + 1) * w) % 2 = 0 := by
      rw [pow_succ, mul_assoc, mul_comm 2 w, ← mul_assoc]
      exact Nat.mul_mod_left _ _
    rw [collatzT_of_even heven, pow_succ, mul_assoc, mul_comm 2 w, ← mul_assoc]
    exact Nat.mul_div_cancel _ (by norm_num)

/-- One accelerated step of an odd `y` is `v₂(3y + 1)` shortcut steps. -/
theorem collatzT_iterate_expo {y : ℕ} (hy : y % 2 = 1) :
    collatzT^[padicValNat 2 (3 * y + 1)] y = syr y := by
  obtain ⟨w, hw, hodd⟩ := exists_odd_cofactor (n := 3 * y + 1) (by omega)
  have hsyr : syr y = w := by
    unfold syr
    generalize padicValNat 2 (3 * y + 1) = v at hw ⊢
    rw [hw]
    exact Nat.mul_div_cancel_left _ (by positivity)
  have hv : 1 ≤ padicValNat 2 (3 * y + 1) := by
    by_contra hlt
    have h0 : padicValNat 2 (3 * y + 1) = 0 := by omega
    rw [h0, pow_zero, one_mul] at hw
    exact hodd ⟨(3 * y + 1) / 2, by omega⟩
  have h := collatzT_iterate_of_odd hy hw _ hv le_rfl
  rw [h, Nat.sub_self, pow_zero, one_mul, hsyr]

/-- The shortcut terms strictly between an odd `y` and its next odd term are even. -/
theorem collatzT_iterate_even {y k : ℕ} (hy : y % 2 = 1) (hk : 1 ≤ k)
    (hlt : k < padicValNat 2 (3 * y + 1)) : collatzT^[k] y % 2 = 0 := by
  obtain ⟨w, hw, _⟩ := exists_odd_cofactor (n := 3 * y + 1) (by omega)
  rw [collatzT_iterate_of_odd hy hw k hk hlt.le]
  obtain ⟨u, hu⟩ : ∃ u, padicValNat 2 (3 * y + 1) - k = u + 1 :=
    ⟨padicValNat 2 (3 * y + 1) - k - 1, by omega⟩
  rw [hu, pow_succ, mul_assoc, mul_comm 2 w, ← mul_assoc]
  exact Nat.mul_mod_left _ _

end Reduction

#check @Reduction.ncard_expo_shell
#print axioms Reduction.ncard_expo_shell
#print axioms Reduction.inCyl_iff_expo
#print axioms Reduction.collatzT_iterate_expo
#print axioms Reduction.collatzT_iterate_even

/-! ### Words of exponents and their weights -/

namespace Reduction

/-- The lists of `l` exponents, each at least 1, of sum at most `M`. -/
def words : ℕ → ℕ → Finset (List ℕ)
  | 0, _ => {[]}
  | l + 1, M => (Finset.Icc 1 M).biUnion fun e => (words l (M - e)).image (List.cons e)

/-- Membership in `words l M`. -/
theorem mem_words {l : ℕ} : ∀ {M : ℕ} {es : List ℕ},
    es ∈ words l M ↔ es.length = l ∧ (∀ e ∈ es, 1 ≤ e) ∧ es.sum ≤ M := by
  induction l with
  | zero =>
    intro M es
    simp only [words, Finset.mem_singleton]
    constructor
    · rintro rfl
      simp
    · rintro ⟨h, -, -⟩
      exact List.length_eq_zero_iff.mp h
  | succ l ih =>
    intro M es
    simp only [words, Finset.mem_biUnion, Finset.mem_Icc, Finset.mem_image]
    constructor
    · rintro ⟨e, ⟨he1, heM⟩, es', hes', rfl⟩
      obtain ⟨hlen, hpos, hsum⟩ := ih.mp hes'
      refine ⟨by simp [hlen], ?_, ?_⟩
      · intro a ha
        rcases List.mem_cons.mp ha with rfl | ha
        · exact he1
        · exact hpos a ha
      · rw [List.sum_cons]
        omega
    · rintro ⟨hlen, hpos, hsum⟩
      cases es with
      | nil => simp at hlen
      | cons e es' =>
        have he1 : 1 ≤ e := hpos e (by simp)
        rw [List.sum_cons] at hsum
        have hlen' : es'.length = l := by simpa using hlen
        exact ⟨e, ⟨he1, by omega⟩, es',
          ih.mpr ⟨hlen', fun a ha => hpos a (by simp [ha]), by omega⟩, rfl⟩

/-- A sum over the words of length `l + 1` is a sum over the first letter and the rest. -/
theorem sum_words_succ (l M : ℕ) (F : List ℕ → ℝ) :
    ∑ es ∈ words (l + 1) M, F es =
      ∑ e ∈ Finset.Icc 1 M, ∑ es ∈ words l (M - e), F (e :: es) := by
  rw [words, Finset.sum_biUnion]
  · refine Finset.sum_congr rfl fun e _ => ?_
    rw [Finset.sum_image]
    intro a _ b _ h
    exact (List.cons.inj h).2
  · intro e _ e' _ hne
    rw [Function.onFun, Finset.disjoint_left]
    intro es h1 h2
    obtain ⟨a, _, rfl⟩ := Finset.mem_image.mp h1
    obtain ⟨b, _, hb⟩ := Finset.mem_image.mp h2
    exact hne (List.cons.inj hb).1.symm

/-- A finite geometric sum from the exponent 1 is below its limit. -/
theorem geom_sum_Icc_le {x : ℝ} (hx0 : 0 ≤ x) (hx2 : x < 2) (M : ℕ) :
    ∑ e ∈ Finset.Icc 1 M, (x / 2) ^ e ≤ x / (2 - x) := by
  have hpos : (0 : ℝ) < 2 - x := by linarith
  have key : ∀ N : ℕ, (∑ e ∈ Finset.Icc 1 N, (x / 2) ^ e) * (2 - x) = x * (1 - (x / 2) ^ N) := by
    intro N
    induction N with
    | zero => simp
    | succ N ih =>
      rw [Finset.sum_Icc_succ_top (by omega), add_mul, ih, pow_succ]
      ring
  rw [le_div_iff₀ hpos, key]
  have h1 : (0 : ℝ) ≤ (x / 2) ^ M := by positivity
  nlinarith

/-- The exponential moment of the total exponent over the words of one length. -/
theorem sum_words_pow_le (l : ℕ) {x : ℝ} (hx0 : 0 ≤ x) (hx2 : x < 2) :
    ∀ M : ℕ, ∑ es ∈ words l M, (x / 2) ^ es.sum ≤ (x / (2 - x)) ^ l := by
  have hpos : (0 : ℝ) < 2 - x := by linarith
  have hc : (0 : ℝ) ≤ x / (2 - x) := div_nonneg hx0 hpos.le
  induction l with
  | zero =>
    intro M
    simp [words]
  | succ l ih =>
    intro M
    rw [sum_words_succ]
    calc ∑ e ∈ Finset.Icc 1 M, ∑ es ∈ words l (M - e), (x / 2) ^ (e :: es).sum
        = ∑ e ∈ Finset.Icc 1 M, (x / 2) ^ e * ∑ es ∈ words l (M - e), (x / 2) ^ es.sum := by
          refine Finset.sum_congr rfl fun e _ => ?_
          rw [Finset.mul_sum]
          refine Finset.sum_congr rfl fun es _ => ?_
          rw [List.sum_cons, pow_add]
      _ ≤ ∑ e ∈ Finset.Icc 1 M, (x / 2) ^ e * (x / (2 - x)) ^ l := by
          refine Finset.sum_le_sum fun e _ => ?_
          exact mul_le_mul_of_nonneg_left (ih (M - e)) (by positivity)
      _ = (∑ e ∈ Finset.Icc 1 M, (x / 2) ^ e) * (x / (2 - x)) ^ l := by
          rw [Finset.sum_mul]
      _ ≤ (x / (2 - x)) * (x / (2 - x)) ^ l :=
          mul_le_mul_of_nonneg_right (geom_sum_Icc_le hx0 hx2 M) (pow_nonneg hc l)
      _ = (x / (2 - x)) ^ (l + 1) := by
          rw [pow_succ]
          ring

end Reduction

#print axioms Reduction.mem_words
#print axioms Reduction.sum_words_pow_le

/-! ### The mass of the long words, and the gap count -/

namespace Reduction

/-- The finite geometric sum from the exponent 1, in closed form without division. -/
theorem geom_sum_Icc_mul (x : ℝ) (N : ℕ) :
    (∑ e ∈ Finset.Icc 1 N, (x / 2) ^ e) * (2 - x) = x * (1 - (x / 2) ^ N) := by
  induction N with
  | zero => simp
  | succ N ih =>
    rw [Finset.sum_Icc_succ_top (by omega), add_mul, ih, pow_succ]
    ring

/-- The words of length `l` and sum at most `M` carry all the weight but
`x^(-M) (x / (2 - x))^l`, for `1 ≤ x < 2`. -/
theorem one_sub_sum_words_le (l : ℕ) {x : ℝ} (hx1 : 1 ≤ x) (hx2 : x < 2) :
    ∀ M : ℕ, (1 - ∑ es ∈ words l M, (1 / 2 : ℝ) ^ es.sum) * x ^ M ≤ (x / (2 - x)) ^ l := by
  have hpos : (0 : ℝ) < 2 - x := by linarith
  have hx0 : (0 : ℝ) ≤ x := by linarith
  have hc1 : (1 : ℝ) ≤ x / (2 - x) := by
    rw [le_div_iff₀ hpos]
    linarith
  induction l with
  | zero =>
    intro M
    simp [words]
  | succ l ih =>
    intro M
    rw [sum_words_succ]
    have h1 : ∑ e ∈ Finset.Icc 1 M, ∑ es ∈ words l (M - e), (1 / 2 : ℝ) ^ (e :: es).sum =
        ∑ e ∈ Finset.Icc 1 M, (1 / 2 : ℝ) ^ e * ∑ es ∈ words l (M - e), (1 / 2 : ℝ) ^ es.sum := by
      refine Finset.sum_congr rfl fun e _ => ?_
      rw [Finset.mul_sum]
      refine Finset.sum_congr rfl fun es _ => ?_
      rw [List.sum_cons, pow_add]
    rw [h1]
    have hone : (1 : ℝ) = (1 / 2) ^ M + ∑ e ∈ Finset.Icc 1 M, (1 / 2 : ℝ) ^ e := by
      have h := geom_sum_Icc_mul 1 M
      linarith
    have hsplit : (1 : ℝ) - ∑ e ∈ Finset.Icc 1 M,
          (1 / 2 : ℝ) ^ e * ∑ es ∈ words l (M - e), (1 / 2 : ℝ) ^ es.sum =
        (1 / 2) ^ M + ∑ e ∈ Finset.Icc 1 M,
          (1 / 2 : ℝ) ^ e * (1 - ∑ es ∈ words l (M - e), (1 / 2 : ℝ) ^ es.sum) := by
      simp only [mul_sub, mul_one, Finset.sum_sub_distrib]
      linarith
    have hterm : ∀ e ∈ Finset.Icc 1 M,
        (1 / 2 : ℝ) ^ e * (1 - ∑ es ∈ words l (M - e), (1 / 2 : ℝ) ^ es.sum) * x ^ M ≤
          (x / 2) ^ e * (x / (2 - x)) ^ l := by
      intro e he
      have heM : e ≤ M := (Finset.mem_Icc.mp he).2
      have hx : x ^ M = x ^ e * x ^ (M - e) := by
        rw [← pow_add]
        congr 1
        omega
      have hih := ih (M - e)
      have hxe : (x / 2) ^ e = x ^ e * (1 / 2 : ℝ) ^ e := by
        rw [← mul_pow]
        congr 1
        ring
      calc (1 / 2 : ℝ) ^ e * (1 - ∑ es ∈ words l (M - e), (1 / 2 : ℝ) ^ es.sum) * x ^ M
          = (x / 2) ^ e * ((1 - ∑ es ∈ words l (M - e), (1 / 2 : ℝ) ^ es.sum) * x ^ (M - e)) := by
            rw [hx, hxe]
            ring
        _ ≤ (x / 2) ^ e * (x / (2 - x)) ^ l :=
            mul_le_mul_of_nonneg_left hih (by positivity)
    have hS : (∑ e ∈ Finset.Icc 1 M, (x / 2) ^ e) * (2 - x) = x * (1 - (x / 2) ^ M) :=
      geom_sum_Icc_mul x M
    have hq : (0 : ℝ) ≤ (x / 2) ^ M := by positivity
    have hcl : (1 : ℝ) ≤ (x / (2 - x)) ^ l := one_le_pow₀ hc1
    have hprod : (1 : ℝ) ≤ (x / (2 - x)) ^ l * (x / (2 - x)) := one_le_mul_of_one_le_of_one_le hcl hc1
    have hSeq : ∑ e ∈ Finset.Icc 1 M, (x / 2) ^ e = x / (2 - x) * (1 - (x / 2) ^ M) := by
      rw [div_mul_eq_mul_div, eq_div_iff hpos.ne']
      exact hS
    calc (1 - ∑ e ∈ Finset.Icc 1 M,
          (1 / 2 : ℝ) ^ e * ∑ es ∈ words l (M - e), (1 / 2 : ℝ) ^ es.sum) * x ^ M
        = (1 / 2) ^ M * x ^ M + ∑ e ∈ Finset.Icc 1 M,
            (1 / 2 : ℝ) ^ e * (1 - ∑ es ∈ words l (M - e), (1 / 2 : ℝ) ^ es.sum) * x ^ M := by
          rw [hsplit, add_mul, Finset.sum_mul]
      _ ≤ (1 / 2) ^ M * x ^ M + ∑ e ∈ Finset.Icc 1 M, (x / 2) ^ e * (x / (2 - x)) ^ l :=
          add_le_add le_rfl (Finset.sum_le_sum hterm)
      _ = (x / 2) ^ M + x / (2 - x) * (1 - (x / 2) ^ M) * (x / (2 - x)) ^ l := by
          have hxM : (1 / 2 : ℝ) ^ M * x ^ M = (x / 2) ^ M := by
            rw [← mul_pow]
            congr 1
            ring
          rw [← Finset.sum_mul, hSeq, hxM]
      _ ≤ (x / (2 - x)) ^ (l + 1) := by
          rw [pow_succ]
          nlinarith [mul_nonneg hq (sub_nonneg.mpr hprod)]

/-- The number of gaps of a word: its letters above 1. -/
def gaps (es : List ℕ) : ℕ := es.countP fun e => decide (1 < e)

theorem gaps_cons (e : ℕ) (es : List ℕ) : gaps (e :: es) = gaps es + if 1 < e then 1 else 0 := by
  unfold gaps
  rw [List.countP_cons]
  simp

/-- The weight of one letter with a factor `z` on the letters above 1. -/
theorem letter_gap_sum (z : ℝ) (N : ℕ) :
    ∑ e ∈ Finset.Icc 1 (N + 1), (1 / 2 : ℝ) ^ e * z ^ (if 1 < e then 1 else 0) =
      1 / 2 + z * (1 / 2 - (1 / 2) ^ (N + 1)) := by
  induction N with
  | zero => simp
  | succ N ih =>
    have hlt : 1 < N + 1 + 1 := by omega
    rw [Finset.sum_Icc_succ_top (by omega), ih]
    simp only [hlt, ↓reduceIte, pow_one]
    rw [pow_succ (1 / 2 : ℝ) (N + 1)]
    ring

/-- The moment of the gap count over the words of one length. -/
theorem sum_words_gaps_le (l : ℕ) {z : ℝ} (hz : 0 ≤ z) :
    ∀ M : ℕ, ∑ es ∈ words l M, (1 / 2 : ℝ) ^ es.sum * z ^ gaps es ≤ ((1 + z) / 2) ^ l := by
  have hc : (0 : ℝ) ≤ (1 + z) / 2 := by positivity
  have hletter : ∀ M : ℕ,
      ∑ e ∈ Finset.Icc 1 M, (1 / 2 : ℝ) ^ e * z ^ (if 1 < e then 1 else 0) ≤ (1 + z) / 2 := by
    intro M
    cases M with
    | zero => simpa using hc
    | succ N =>
      rw [letter_gap_sum]
      have hp : (0 : ℝ) ≤ (1 / 2) ^ (N + 1) := by positivity
      nlinarith
  induction l with
  | zero =>
    intro M
    simp [words, gaps]
  | succ l ih =>
    intro M
    rw [sum_words_succ]
    calc ∑ e ∈ Finset.Icc 1 M, ∑ es ∈ words l (M - e),
          (1 / 2 : ℝ) ^ (e :: es).sum * z ^ gaps (e :: es)
        = ∑ e ∈ Finset.Icc 1 M, (1 / 2 : ℝ) ^ e * z ^ (if 1 < e then 1 else 0) *
            ∑ es ∈ words l (M - e), (1 / 2 : ℝ) ^ es.sum * z ^ gaps es := by
          refine Finset.sum_congr rfl fun e _ => ?_
          rw [Finset.mul_sum]
          refine Finset.sum_congr rfl fun es _ => ?_
          rw [List.sum_cons, pow_add, gaps_cons, pow_add]
          ring
      _ ≤ ∑ e ∈ Finset.Icc 1 M, (1 / 2 : ℝ) ^ e * z ^ (if 1 < e then 1 else 0) *
            ((1 + z) / 2) ^ l := by
          refine Finset.sum_le_sum fun e _ => ?_
          exact mul_le_mul_of_nonneg_left (ih (M - e)) (by positivity)
      _ = (∑ e ∈ Finset.Icc 1 M, (1 / 2 : ℝ) ^ e * z ^ (if 1 < e then 1 else 0)) *
            ((1 + z) / 2) ^ l := by
          rw [Finset.sum_mul]
      _ ≤ (1 + z) / 2 * ((1 + z) / 2) ^ l :=
          mul_le_mul_of_nonneg_right (hletter M) (pow_nonneg hc l)
      _ = ((1 + z) / 2) ^ (l + 1) := by
          rw [pow_succ]
          ring

end Reduction

#print axioms Reduction.one_sub_sum_words_le
#print axioms Reduction.sum_words_gaps_le

/-! ### The odd numbers of one bit length, split by their first exponents -/

namespace Reduction

/-- The odd numbers of `h` bits. -/
def shell (h : ℕ) : Finset ℕ := (Finset.Ico (2 ^ (h - 1)) (2 ^ h)).filter fun y => ¬ 2 ∣ y

/-- The first `l` exponents of the orbit of `y`. -/
def word (l y : ℕ) : List ℕ := (List.range l).map (expo y)

theorem word_length (l y : ℕ) : (word l y).length = l := by
  simp [word]

theorem word_succ (l y : ℕ) : word (l + 1) y = word l y ++ [expo y l] := by
  simp [word, List.range_succ]

/-- A list of length `l` is the word of `y` exactly when it lists the first exponents of `y`. -/
theorem word_eq_iff {l y : ℕ} {es : List ℕ} (hlen : es.length = l) :
    word l y = es ↔ ∀ i : ℕ, ∀ _ : i < es.length, expo y i = es[i] := by
  constructor
  · rintro rfl i hi
    simp [word]
  · intro h
    apply List.ext_getElem
    · rw [word_length, hlen]
    · intro i h1 h2
      simp only [word, List.getElem_map, List.getElem_range]
      exact h i h2

/-- The members of the shell with a given word of first exponents. -/
theorem card_shell_word {l h : ℕ} {es : List ℕ} (hlen : es.length = l) (hpos : ∀ e ∈ es, 1 ≤ e)
    (hh : es.sum + 2 ≤ h) :
    ((shell h).filter fun y => word l y = es).card = 2 ^ (h - 2 - es.sum) := by
  rw [← ncard_expo_shell es hpos hh, ← Set.ncard_coe_finset]
  congr 1
  ext y
  simp only [shell, Finset.coe_filter, Finset.mem_filter, Finset.mem_Ico, Set.mem_ofPred_eq,
    word_eq_iff hlen]
  tauto

/-- The shell has `2^(h - 2)` members. -/
theorem card_shell {h : ℕ} (hh : 2 ≤ h) : (shell h).card = 2 ^ (h - 2) := by
  have hcard := card_shell_word (l := 0) (h := h) (es := []) rfl (by simp) (by simpa using hh)
  simpa [word] using hcard

/-- The members of the shell whose word lies in a set of words that fit. -/
theorem card_shell_words {l h M : ℕ} (hM : M + 2 ≤ h) (W : Finset (List ℕ))
    (hW : W ⊆ words l M) :
    ((shell h).filter fun y => word l y ∈ W).card = ∑ es ∈ W, 2 ^ (h - 2 - es.sum) := by
  have hunion : ((shell h).filter fun y => word l y ∈ W) =
      W.biUnion fun es => (shell h).filter fun y => word l y = es := by
    ext y
    simp only [Finset.mem_filter, Finset.mem_biUnion]
    constructor
    · rintro ⟨hy, hw⟩
      exact ⟨word l y, hw, hy, rfl⟩
    · rintro ⟨es, hes, hy, rfl⟩
      exact ⟨hy, hes⟩
  rw [hunion, Finset.card_biUnion]
  · refine Finset.sum_congr rfl fun es hes => ?_
    obtain ⟨hlen, hpos, hsum⟩ := mem_words.mp (hW hes)
    exact card_shell_word hlen hpos (by omega)
  · intro es _ es' _ hne
    rw [Function.onFun, Finset.disjoint_left]
    intro y h1 h2
    exact hne ((Finset.mem_filter.mp h1).2.symm.trans (Finset.mem_filter.mp h2).2)

/-- The gap count of the Setting is the number of gaps of the word. -/
theorem gapCount_eq_gaps (y : ℕ) : ∀ l : ℕ, gapCount y l = gaps (word l y) := by
  intro l
  induction l with
  | zero =>
    unfold gapCount
    simp [word, gaps]
  | succ l ih =>
    have hg : gaps (word (l + 1) y) = gaps (word l y) + if 1 < expo y l then 1 else 0 := by
      rw [word_succ]
      unfold gaps
      rw [List.countP_append]
      simp
    rw [hg, ← ih]
    unfold gapCount
    by_cases h : 1 < expo y l
    · rw [ncard_lt_succ_of_pos (P := fun k => 1 < expo y k) h]
      simp [h]
    · rw [ncard_lt_succ_of_neg (P := fun k => 1 < expo y k) h]
      simp [h]

/-- The sum of the first exponents is the sum of the word. -/
theorem sum_expo_eq_sum_word (y : ℕ) :
    ∀ l : ℕ, ∑ k ∈ Finset.range l, expo y k = (word l y).sum := by
  intro l
  induction l with
  | zero => simp [word]
  | succ l ih =>
    rw [Finset.sum_range_succ, ih, word_succ]
    simp

end Reduction

#print axioms Reduction.card_shell_words
#print axioms Reduction.gapCount_eq_gaps
#print axioms Reduction.sum_expo_eq_sum_word

/-! ### The four tails, as weights of words -/

namespace Reduction

/-- The words with total exponent at least `m` have weight at most `x^(-m) (x / (2 - x))^l`,
for `1 ≤ x < 2`. -/
theorem tail_sum_upper (l M m : ℕ) {x : ℝ} (hx1 : 1 ≤ x) (hx2 : x < 2) :
    (∑ es ∈ (words l M).filter (fun es => m ≤ es.sum), (1 / 2 : ℝ) ^ es.sum) * x ^ m ≤
      (x / (2 - x)) ^ l := by
  have hx0 : (0 : ℝ) ≤ x := by linarith
  calc (∑ es ∈ (words l M).filter (fun es => m ≤ es.sum), (1 / 2 : ℝ) ^ es.sum) * x ^ m
      = ∑ es ∈ (words l M).filter (fun es => m ≤ es.sum), (1 / 2 : ℝ) ^ es.sum * x ^ m := by
        rw [Finset.sum_mul]
    _ ≤ ∑ es ∈ (words l M).filter (fun es => m ≤ es.sum), (x / 2) ^ es.sum := by
        refine Finset.sum_le_sum fun es hes => ?_
        have hm : m ≤ es.sum := (Finset.mem_filter.mp hes).2
        have hpow : x ^ m ≤ x ^ es.sum := pow_le_pow_right₀ hx1 hm
        have hxe : (x / 2) ^ es.sum = (1 / 2 : ℝ) ^ es.sum * x ^ es.sum := by
          rw [← mul_pow]
          congr 1
          ring
        rw [hxe]
        exact mul_le_mul_of_nonneg_left hpow (by positivity)
    _ ≤ ∑ es ∈ words l M, (x / 2) ^ es.sum :=
        Finset.sum_le_sum_of_subset_of_nonneg (Finset.filter_subset _ _)
          fun es _ _ => by positivity
    _ ≤ (x / (2 - x)) ^ l := sum_words_pow_le l hx0 hx2 M

/-- The words with total exponent at most `m` have weight at most `x^(-m) (x / (2 - x))^l`,
for `0 < x ≤ 1`. -/
theorem tail_sum_lower (l M m : ℕ) {x : ℝ} (hx0 : 0 < x) (hx1 : x ≤ 1) :
    (∑ es ∈ (words l M).filter (fun es => es.sum ≤ m), (1 / 2 : ℝ) ^ es.sum) * x ^ m ≤
      (x / (2 - x)) ^ l := by
  calc (∑ es ∈ (words l M).filter (fun es => es.sum ≤ m), (1 / 2 : ℝ) ^ es.sum) * x ^ m
      = ∑ es ∈ (words l M).filter (fun es => es.sum ≤ m), (1 / 2 : ℝ) ^ es.sum * x ^ m := by
        rw [Finset.sum_mul]
    _ ≤ ∑ es ∈ (words l M).filter (fun es => es.sum ≤ m), (x / 2) ^ es.sum := by
        refine Finset.sum_le_sum fun es hes => ?_
        have hm : es.sum ≤ m := (Finset.mem_filter.mp hes).2
        have hpow : x ^ m ≤ x ^ es.sum := pow_le_pow_of_le_one hx0.le hx1 hm
        have hxe : (x / 2) ^ es.sum = (1 / 2 : ℝ) ^ es.sum * x ^ es.sum := by
          rw [← mul_pow]
          congr 1
          ring
        rw [hxe]
        exact mul_le_mul_of_nonneg_left hpow (by positivity)
    _ ≤ ∑ es ∈ words l M, (x / 2) ^ es.sum :=
        Finset.sum_le_sum_of_subset_of_nonneg (Finset.filter_subset _ _)
          fun es _ _ => by positivity
    _ ≤ (x / (2 - x)) ^ l := sum_words_pow_le l hx0.le (by linarith) M

/-- The words with at least `a` gaps have weight at most `z^(-a) ((1 + z) / 2)^l`, for
`1 ≤ z`. -/
theorem tail_gaps_upper (l M a : ℕ) {z : ℝ} (hz1 : 1 ≤ z) :
    (∑ es ∈ (words l M).filter (fun es => a ≤ gaps es), (1 / 2 : ℝ) ^ es.sum) * z ^ a ≤
      ((1 + z) / 2) ^ l := by
  have hz0 : (0 : ℝ) ≤ z := by linarith
  calc (∑ es ∈ (words l M).filter (fun es => a ≤ gaps es), (1 / 2 : ℝ) ^ es.sum) * z ^ a
      = ∑ es ∈ (words l M).filter (fun es => a ≤ gaps es), (1 / 2 : ℝ) ^ es.sum * z ^ a := by
        rw [Finset.sum_mul]
    _ ≤ ∑ es ∈ (words l M).filter (fun es => a ≤ gaps es),
          (1 / 2 : ℝ) ^ es.sum * z ^ gaps es := by
        refine Finset.sum_le_sum fun es hes => ?_
        have ha : a ≤ gaps es := (Finset.mem_filter.mp hes).2
        exact mul_le_mul_of_nonneg_left (pow_le_pow_right₀ hz1 ha) (by positivity)
    _ ≤ ∑ es ∈ words l M, (1 / 2 : ℝ) ^ es.sum * z ^ gaps es :=
        Finset.sum_le_sum_of_subset_of_nonneg (Finset.filter_subset _ _)
          fun es _ _ => by positivity
    _ ≤ ((1 + z) / 2) ^ l := sum_words_gaps_le l hz0 M

/-- The words with at most `a` gaps have weight at most `z^(-a) ((1 + z) / 2)^l`, for
`0 < z ≤ 1`. -/
theorem tail_gaps_lower (l M a : ℕ) {z : ℝ} (hz0 : 0 < z) (hz1 : z ≤ 1) :
    (∑ es ∈ (words l M).filter (fun es => gaps es ≤ a), (1 / 2 : ℝ) ^ es.sum) * z ^ a ≤
      ((1 + z) / 2) ^ l := by
  calc (∑ es ∈ (words l M).filter (fun es => gaps es ≤ a), (1 / 2 : ℝ) ^ es.sum) * z ^ a
      = ∑ es ∈ (words l M).filter (fun es => gaps es ≤ a), (1 / 2 : ℝ) ^ es.sum * z ^ a := by
        rw [Finset.sum_mul]
    _ ≤ ∑ es ∈ (words l M).filter (fun es => gaps es ≤ a),
          (1 / 2 : ℝ) ^ es.sum * z ^ gaps es := by
        refine Finset.sum_le_sum fun es hes => ?_
        have ha : gaps es ≤ a := (Finset.mem_filter.mp hes).2
        exact mul_le_mul_of_nonneg_left (pow_le_pow_of_le_one hz0.le hz1 ha) (by positivity)
    _ ≤ ∑ es ∈ words l M, (1 / 2 : ℝ) ^ es.sum * z ^ gaps es :=
        Finset.sum_le_sum_of_subset_of_nonneg (Finset.filter_subset _ _)
          fun es _ _ => by positivity
    _ ≤ ((1 + z) / 2) ^ l := sum_words_gaps_le l hz0.le M

/-! ### From weights of words to counts of starts -/

/-- The number of members of the shell whose word lies in a set of words that fit, as a
weight. -/
theorem card_shell_words_weight {l h M : ℕ} (hM : M + 2 ≤ h) (W : Finset (List ℕ))
    (hW : W ⊆ words l M) :
    (((shell h).filter fun y => word l y ∈ W).card : ℝ) =
      2 ^ (h - 2) * ∑ es ∈ W, (1 / 2 : ℝ) ^ es.sum := by
  rw [card_shell_words hM W hW, Nat.cast_sum, Finset.mul_sum]
  refine Finset.sum_congr rfl fun es hes => ?_
  have hsum : es.sum ≤ h - 2 := by
    have := (mem_words.mp (hW hes)).2.2
    omega
  rw [Nat.cast_pow, Nat.cast_ofNat, pow_sub₀ (2 : ℝ) (by norm_num) hsum, one_div, inv_pow]

/-- The members of the shell whose first `l` exponents do not fit: their number is at most
`2^(h - 2) x^(-M) (x / (2 - x))^l`, for `1 ≤ x < 2`. -/
theorem card_shell_nonfit {l h M : ℕ} (hM : M + 2 ≤ h) {x : ℝ} (hx1 : 1 ≤ x) (hx2 : x < 2) :
    (((shell h).filter fun y => word l y ∉ words l M).card : ℝ) * x ^ M ≤
      2 ^ (h - 2) * (x / (2 - x)) ^ l := by
  have hfit := card_shell_words_weight hM (words l M) (Finset.Subset.refl _)
  have hsplit : ((shell h).filter fun y => word l y ∈ words l M).card +
      ((shell h).filter fun y => word l y ∉ words l M).card = (shell h).card :=
    Finset.card_filter_add_card_filter_not (fun y => word l y ∈ words l M)
  have hshell : (shell h).card = 2 ^ (h - 2) := card_shell (by omega)
  have hcast : (((shell h).filter fun y => word l y ∉ words l M).card : ℝ) =
      2 ^ (h - 2) * (1 - ∑ es ∈ words l M, (1 / 2 : ℝ) ^ es.sum) := by
    have h1 : (((shell h).filter fun y => word l y ∈ words l M).card : ℝ) +
        (((shell h).filter fun y => word l y ∉ words l M).card : ℝ) = 2 ^ (h - 2) := by
      rw [← Nat.cast_add, hsplit, hshell]
      norm_num
    rw [hfit] at h1
    linarith
  rw [hcast, mul_assoc]
  exact mul_le_mul_of_nonneg_left (one_sub_sum_words_le l hx1 hx2 M) (by positivity)

end Reduction

#print axioms Reduction.tail_sum_upper
#print axioms Reduction.tail_sum_lower
#print axioms Reduction.tail_gaps_upper
#print axioms Reduction.tail_gaps_lower
#print axioms Reduction.card_shell_words_weight
#print axioms Reduction.card_shell_nonfit

/-! ### The four tails, as counts of odd starts of one bit length -/

namespace Reduction

/-- The odd terms of the orbit of an odd number are odd. -/
theorem not_two_dvd_iterate_syr {y : ℕ} (hy : ¬ 2 ∣ y) : ∀ i : ℕ, ¬ 2 ∣ syr^[i] y := by
  intro i
  cases i with
  | zero => simpa using hy
  | succ i =>
    rw [Function.iterate_succ_apply']
    exact not_two_dvd_syr _

/-- Every exponent of the orbit of an odd number is at least 1. -/
theorem one_le_expo {y : ℕ} (hy : ¬ 2 ∣ y) (i : ℕ) : 1 ≤ expo y i := by
  unfold expo
  have hodd := not_two_dvd_iterate_syr hy i
  have hdvd : 2 ∣ 3 * syr^[i] y + 1 := by omega
  exact one_le_padicValNat_of_dvd (by omega) hdvd

/-- The word of an odd number is one of the words that fit, when its sum allows. -/
theorem word_mem_words {l y M : ℕ} (hy : ¬ 2 ∣ y) (hsum : (word l y).sum ≤ M) :
    word l y ∈ words l M := by
  refine mem_words.mpr ⟨word_length l y, ?_, hsum⟩
  intro e he
  simp only [word, List.mem_map, List.mem_range] at he
  obtain ⟨i, -, rfl⟩ := he
  exact one_le_expo hy i

/-- Lower tail of the total exponent: the odd numbers of `h` bits whose first `l` exponents
sum to at most `m`. -/
theorem card_shell_sum_le {l h M m : ℕ} (hM : M + 2 ≤ h) (hm : m ≤ M) {x : ℝ} (hx0 : 0 < x)
    (hx1 : x ≤ 1) :
    (((shell h).filter fun y => (word l y).sum ≤ m).card : ℝ) * x ^ m ≤
      2 ^ (h - 2) * (x / (2 - x)) ^ l := by
  have hsub : ((shell h).filter fun y => (word l y).sum ≤ m) ⊆
      (shell h).filter fun y => word l y ∈ (words l M).filter (fun es => es.sum ≤ m) := by
    intro y hy
    obtain ⟨hys, hsum⟩ := Finset.mem_filter.mp hy
    have hodd : ¬ 2 ∣ y := (Finset.mem_filter.mp hys).2
    exact Finset.mem_filter.mpr
      ⟨hys, Finset.mem_filter.mpr ⟨word_mem_words hodd (by omega), hsum⟩⟩
  have hcard : (((shell h).filter fun y => (word l y).sum ≤ m).card : ℝ) ≤
      (((shell h).filter fun y =>
        word l y ∈ (words l M).filter (fun es => es.sum ≤ m)).card : ℝ) := by
    exact_mod_cast Finset.card_le_card hsub
  have hw := card_shell_words_weight hM ((words l M).filter fun es => es.sum ≤ m)
    (Finset.filter_subset _ _)
  have ht := tail_sum_lower l M m hx0 hx1
  have hxm : (0 : ℝ) ≤ x ^ m := by positivity
  calc (((shell h).filter fun y => (word l y).sum ≤ m).card : ℝ) * x ^ m
      ≤ (((shell h).filter fun y =>
          word l y ∈ (words l M).filter (fun es => es.sum ≤ m)).card : ℝ) * x ^ m :=
        mul_le_mul_of_nonneg_right hcard hxm
    _ = 2 ^ (h - 2) *
          ((∑ es ∈ (words l M).filter (fun es => es.sum ≤ m), (1 / 2 : ℝ) ^ es.sum) * x ^ m) := by
        rw [hw, mul_assoc]
    _ ≤ 2 ^ (h - 2) * (x / (2 - x)) ^ l := mul_le_mul_of_nonneg_left ht (by positivity)

/-- Upper tail of the total exponent: the odd numbers of `h` bits whose first `l` exponents
sum to at least `m`. -/
theorem card_shell_le_sum {l h M m : ℕ} (hM : M + 2 ≤ h) (hm : m ≤ M) {x : ℝ} (hx1 : 1 ≤ x)
    (hx2 : x < 2) :
    (((shell h).filter fun y => m ≤ (word l y).sum).card : ℝ) * x ^ m ≤
      2 * (2 ^ (h - 2) * (x / (2 - x)) ^ l) := by
  have hsub : ((shell h).filter fun y => m ≤ (word l y).sum) ⊆
      ((shell h).filter fun y => word l y ∈ (words l M).filter (fun es => m ≤ es.sum)) ∪
        ((shell h).filter fun y => word l y ∉ words l M) := by
    intro y hy
    obtain ⟨hys, hsum⟩ := Finset.mem_filter.mp hy
    by_cases hfit : word l y ∈ words l M
    · exact Finset.mem_union_left _
        (Finset.mem_filter.mpr ⟨hys, Finset.mem_filter.mpr ⟨hfit, hsum⟩⟩)
    · exact Finset.mem_union_right _ (Finset.mem_filter.mpr ⟨hys, hfit⟩)
  have hcard : (((shell h).filter fun y => m ≤ (word l y).sum).card : ℝ) ≤
      (((shell h).filter fun y =>
        word l y ∈ (words l M).filter (fun es => m ≤ es.sum)).card : ℝ) +
      (((shell h).filter fun y => word l y ∉ words l M).card : ℝ) := by
    exact_mod_cast (Finset.card_le_card hsub).trans (Finset.card_union_le _ _)
  have hw := card_shell_words_weight hM ((words l M).filter fun es => m ≤ es.sum)
    (Finset.filter_subset _ _)
  have ht := tail_sum_upper l M m hx1 hx2
  have hn := card_shell_nonfit (l := l) hM hx1 hx2
  have hxm : x ^ m ≤ x ^ M := pow_le_pow_right₀ hx1 hm
  have hxm0 : (0 : ℝ) ≤ x ^ m := by positivity
  have hA : (((shell h).filter fun y =>
      word l y ∈ (words l M).filter (fun es => m ≤ es.sum)).card : ℝ) * x ^ m ≤
      2 ^ (h - 2) * (x / (2 - x)) ^ l := by
    rw [hw, mul_assoc]
    exact mul_le_mul_of_nonneg_left ht (by positivity)
  have hB : (((shell h).filter fun y => word l y ∉ words l M).card : ℝ) * x ^ m ≤
      2 ^ (h - 2) * (x / (2 - x)) ^ l :=
    (mul_le_mul_of_nonneg_left hxm (Nat.cast_nonneg _)).trans hn
  have hmul := mul_le_mul_of_nonneg_right hcard hxm0
  rw [add_mul] at hmul
  linarith

/-- Upper tail of the gap count: the odd numbers of `h` bits whose first `l` exponents have at
least `a` gaps. -/
theorem card_shell_le_gaps {l h M a : ℕ} (hM : M + 2 ≤ h) {z x : ℝ} (hz1 : 1 ≤ z) (hx1 : 1 ≤ x)
    (hx2 : x < 2) :
    (((shell h).filter fun y => a ≤ gaps (word l y)).card : ℝ) ≤
      2 ^ (h - 2) * (((1 + z) / 2) ^ l / z ^ a + (x / (2 - x)) ^ l / x ^ M) := by
  have hsub : ((shell h).filter fun y => a ≤ gaps (word l y)) ⊆
      ((shell h).filter fun y => word l y ∈ (words l M).filter (fun es => a ≤ gaps es)) ∪
        ((shell h).filter fun y => word l y ∉ words l M) := by
    intro y hy
    obtain ⟨hys, hg⟩ := Finset.mem_filter.mp hy
    by_cases hfit : word l y ∈ words l M
    · exact Finset.mem_union_left _
        (Finset.mem_filter.mpr ⟨hys, Finset.mem_filter.mpr ⟨hfit, hg⟩⟩)
    · exact Finset.mem_union_right _ (Finset.mem_filter.mpr ⟨hys, hfit⟩)
  have hcard : (((shell h).filter fun y => a ≤ gaps (word l y)).card : ℝ) ≤
      (((shell h).filter fun y =>
        word l y ∈ (words l M).filter (fun es => a ≤ gaps es)).card : ℝ) +
      (((shell h).filter fun y => word l y ∉ words l M).card : ℝ) := by
    exact_mod_cast (Finset.card_le_card hsub).trans (Finset.card_union_le _ _)
  have hw := card_shell_words_weight hM ((words l M).filter fun es => a ≤ gaps es)
    (Finset.filter_subset _ _)
  have ht := tail_gaps_upper l M a hz1
  have hn := card_shell_nonfit (l := l) hM hx1 hx2
  have hza : (0 : ℝ) < z ^ a := by positivity
  have hxM : (0 : ℝ) < x ^ M := by positivity
  have hA : (((shell h).filter fun y =>
      word l y ∈ (words l M).filter (fun es => a ≤ gaps es)).card : ℝ) ≤
      2 ^ (h - 2) * (((1 + z) / 2) ^ l / z ^ a) := by
    rw [hw]
    exact mul_le_mul_of_nonneg_left ((le_div_iff₀ hza).mpr ht) (by positivity)
  have hB : (((shell h).filter fun y => word l y ∉ words l M).card : ℝ) ≤
      2 ^ (h - 2) * ((x / (2 - x)) ^ l / x ^ M) := by
    rw [← mul_div_assoc]
    exact (le_div_iff₀ hxM).mpr hn
  rw [mul_add]
  linarith

/-- Lower tail of the gap count: the odd numbers of `h` bits whose first `l` exponents have at
most `a` gaps. -/
theorem card_shell_gaps_le {l h M a : ℕ} (hM : M + 2 ≤ h) {z x : ℝ} (hz0 : 0 < z) (hz1 : z ≤ 1)
    (hx1 : 1 ≤ x) (hx2 : x < 2) :
    (((shell h).filter fun y => gaps (word l y) ≤ a).card : ℝ) ≤
      2 ^ (h - 2) * (((1 + z) / 2) ^ l / z ^ a + (x / (2 - x)) ^ l / x ^ M) := by
  have hsub : ((shell h).filter fun y => gaps (word l y) ≤ a) ⊆
      ((shell h).filter fun y => word l y ∈ (words l M).filter (fun es => gaps es ≤ a)) ∪
        ((shell h).filter fun y => word l y ∉ words l M) := by
    intro y hy
    obtain ⟨hys, hg⟩ := Finset.mem_filter.mp hy
    by_cases hfit : word l y ∈ words l M
    · exact Finset.mem_union_left _
        (Finset.mem_filter.mpr ⟨hys, Finset.mem_filter.mpr ⟨hfit, hg⟩⟩)
    · exact Finset.mem_union_right _ (Finset.mem_filter.mpr ⟨hys, hfit⟩)
  have hcard : (((shell h).filter fun y => gaps (word l y) ≤ a).card : ℝ) ≤
      (((shell h).filter fun y =>
        word l y ∈ (words l M).filter (fun es => gaps es ≤ a)).card : ℝ) +
      (((shell h).filter fun y => word l y ∉ words l M).card : ℝ) := by
    exact_mod_cast (Finset.card_le_card hsub).trans (Finset.card_union_le _ _)
  have hw := card_shell_words_weight hM ((words l M).filter fun es => gaps es ≤ a)
    (Finset.filter_subset _ _)
  have ht := tail_gaps_lower l M a hz0 hz1
  have hn := card_shell_nonfit (l := l) hM hx1 hx2
  have hza : (0 : ℝ) < z ^ a := by positivity
  have hxM : (0 : ℝ) < x ^ M := by positivity
  have hA : (((shell h).filter fun y =>
      word l y ∈ (words l M).filter (fun es => gaps es ≤ a)).card : ℝ) ≤
      2 ^ (h - 2) * (((1 + z) / 2) ^ l / z ^ a) := by
    rw [hw]
    exact mul_le_mul_of_nonneg_left ((le_div_iff₀ hza).mpr ht) (by positivity)
  have hB : (((shell h).filter fun y => word l y ∉ words l M).card : ℝ) ≤
      2 ^ (h - 2) * ((x / (2 - x)) ^ l / x ^ M) := by
    rw [← mul_div_assoc]
    exact (le_div_iff₀ hxM).mpr hn
  rw [mul_add]
  linarith

end Reduction

#check @Reduction.card_shell_le_sum
#check @Reduction.card_shell_sum_le
#check @Reduction.card_shell_le_gaps
#check @Reduction.card_shell_gaps_le
#print axioms Reduction.card_shell_le_sum
#print axioms Reduction.card_shell_sum_le
#print axioms Reduction.card_shell_le_gaps
#print axioms Reduction.card_shell_gaps_le

/-! ### The constants of the tails -/

namespace Reduction

/-- Bernoulli's inequality in the form used: `(1 - u²)^k (1 + u) ≥ 1` when `k u (1 + u) ≤ 1`. -/
theorem one_le_pow_mul {u : ℝ} (hu0 : 0 ≤ u) (hu1 : u ≤ 1) {k : ℕ}
    (hk : (k : ℝ) * u * (1 + u) ≤ 1) : 1 ≤ (1 - u ^ 2) ^ k * (1 + u) := by
  have hb : 1 + (k : ℝ) * (-(u ^ 2)) ≤ (1 + -(u ^ 2)) ^ k :=
    one_add_mul_le_pow (by nlinarith) k
  have h1 : 1 ≤ (1 + (k : ℝ) * (-(u ^ 2))) * (1 + u) := by
    nlinarith [mul_nonneg hu0 (sub_nonneg.mpr hk)]
  have h2 : (1 + (k : ℝ) * (-(u ^ 2))) * (1 + u) ≤ (1 + -(u ^ 2)) ^ k * (1 + u) :=
    mul_le_mul_of_nonneg_right hb (by linarith)
  have h3 : (1 + -(u ^ 2)) = 1 - u ^ 2 := by ring
  rw [h3] at h2
  linarith

/-- The same for `l ≤ k s` factors `1 - u²` against `s` factors `1 + u`. -/
theorem one_le_pow_mul_pow {u : ℝ} (hu0 : 0 ≤ u) (hu1 : u ≤ 1) {k l s : ℕ}
    (hk : (k : ℝ) * u * (1 + u) ≤ 1) (hl : l ≤ k * s) :
    1 ≤ (1 - u ^ 2) ^ l * (1 + u) ^ s := by
  have hbase := one_le_pow_mul hu0 hu1 hk
  have hq0 : (0 : ℝ) ≤ 1 - u ^ 2 := by nlinarith
  have hq1 : (1 : ℝ) - u ^ 2 ≤ 1 := by nlinarith
  have hpow : (1 : ℝ) ≤ ((1 - u ^ 2) ^ k * (1 + u)) ^ s := one_le_pow₀ hbase
  have hle : (1 - u ^ 2) ^ (k * s) ≤ (1 - u ^ 2) ^ l := pow_le_pow_of_le_one hq0 hq1 hl
  have hs0 : (0 : ℝ) ≤ (1 + u) ^ s := by positivity
  calc (1 : ℝ) ≤ ((1 - u ^ 2) ^ k * (1 + u)) ^ s := hpow
    _ = (1 - u ^ 2) ^ (k * s) * (1 + u) ^ s := by rw [mul_pow, ← pow_mul]
    _ ≤ (1 - u ^ 2) ^ l * (1 + u) ^ s := mul_le_mul_of_nonneg_right hle hs0

/-- The exponential-moment bound of the upper tail of the total exponent, at `x = 1 + u`:
`x^(-(2l + t)) (x / (2 - x))^l (1 + u)^t (1 - u²)^l = 1`. -/
theorem moment_upper_eq {u : ℝ} (hu1 : u < 1) (l : ℕ) :
    ((1 + u) / (2 - (1 + u))) ^ l * (1 - u ^ 2) ^ l = (1 + u) ^ (2 * l) := by
  have h1 : (0 : ℝ) < 1 - u := by linarith
  have h2 : (2 : ℝ) - (1 + u) = 1 - u := by ring
  rw [h2, ← mul_pow, pow_mul]
  congr 1
  field_simp
  ring

/-- The algebra of the upper tail: from the moment bound at `x = 1 + u` to a decay in
`(1 + u)^(t - s)`. -/
theorem upper_algebra {C P u : ℝ} {l t s : ℕ} (hC : 0 ≤ C) (hu0 : 0 < u) (hu1 : u < 1)
    (h0 : C * (1 + u) ^ (2 * l + t) ≤ P * ((1 + u) / (2 - (1 + u))) ^ l)
    (hone : 1 ≤ (1 - u ^ 2) ^ l * (1 + u) ^ s) : C * (1 + u) ^ t ≤ P * (1 + u) ^ s := by
  have ha : (0 : ℝ) < 1 + u := by linarith
  have hq0 : (0 : ℝ) ≤ (1 - u ^ 2) ^ l := pow_nonneg (by nlinarith) l
  have hm := moment_upper_eq hu1 l
  have h1 : C * (1 + u) ^ (2 * l + t) * (1 - u ^ 2) ^ l ≤ P * (1 + u) ^ (2 * l) := by
    calc C * (1 + u) ^ (2 * l + t) * (1 - u ^ 2) ^ l
        ≤ P * ((1 + u) / (2 - (1 + u))) ^ l * (1 - u ^ 2) ^ l :=
          mul_le_mul_of_nonneg_right h0 hq0
      _ = P * (((1 + u) / (2 - (1 + u))) ^ l * (1 - u ^ 2) ^ l) := by ring
      _ = P * (1 + u) ^ (2 * l) := by rw [hm]
  have ha2l : (0 : ℝ) < (1 + u) ^ (2 * l) := by positivity
  have h2 : C * (1 + u) ^ t * (1 - u ^ 2) ^ l ≤ P := by
    have h3 : C * (1 + u) ^ t * (1 - u ^ 2) ^ l * (1 + u) ^ (2 * l) ≤ P * (1 + u) ^ (2 * l) := by
      calc C * (1 + u) ^ t * (1 - u ^ 2) ^ l * (1 + u) ^ (2 * l)
          = C * (1 + u) ^ (2 * l + t) * (1 - u ^ 2) ^ l := by
            rw [pow_add]
            ring
        _ ≤ P * (1 + u) ^ (2 * l) := h1
    exact le_of_mul_le_mul_right h3 ha2l
  have hCa : (0 : ℝ) ≤ C * (1 + u) ^ t := by positivity
  calc C * (1 + u) ^ t ≤ C * (1 + u) ^ t * ((1 - u ^ 2) ^ l * (1 + u) ^ s) :=
        le_mul_of_one_le_right hCa hone
    _ = C * (1 + u) ^ t * (1 - u ^ 2) ^ l * (1 + u) ^ s := by ring
    _ ≤ P * (1 + u) ^ s := mul_le_mul_of_nonneg_right h2 (by positivity)

/-- Upper tail of the total exponent, with its decay: the odd numbers of `h` bits whose first
`l` exponents sum to at least `2l + t`. -/
theorem card_shell_le_sum_decay {l h t k s : ℕ} (hfit : 2 * l + t + 2 ≤ h) {u : ℝ}
    (hu0 : 0 < u) (hu1 : u < 1) (hk : (k : ℝ) * u * (1 + u) ≤ 1) (hl : l ≤ k * s) :
    (((shell h).filter fun y => 2 * l + t ≤ (word l y).sum).card : ℝ) * (1 + u) ^ t ≤
      2 * 2 ^ (h - 2) * (1 + u) ^ s := by
  have h0 := card_shell_le_sum (l := l) (h := h) (M := h - 2) (m := 2 * l + t) (by omega)
    (by omega) (x := 1 + u) (by linarith) (by linarith)
  have hone := one_le_pow_mul_pow hu0.le hu1.le hk hl
  refine upper_algebra (Nat.cast_nonneg _) hu0 hu1 ?_ hone
  calc _ ≤ 2 * (2 ^ (h - 2) * ((1 + u) / (2 - (1 + u))) ^ l) := h0
    _ = 2 * 2 ^ (h - 2) * ((1 + u) / (2 - (1 + u))) ^ l := by ring

/-- The algebra of the lower tail: from the moment bound at `x = 1 - u` to the same decay. -/
theorem lower_algebra {C P u : ℝ} {l t s : ℕ} (hC : 0 ≤ C) (hP : 0 ≤ P) (hu0 : 0 < u)
    (hu1 : u < 1) (ht : t ≤ 2 * l)
    (h0 : C * (1 - u) ^ (2 * l - t) ≤ P * ((1 - u) / (2 - (1 - u))) ^ l)
    (hone : 1 ≤ (1 - u ^ 2) ^ l * (1 + u) ^ s) : C * (1 + u) ^ t ≤ P * (1 + u) ^ s := by
  have ha : (0 : ℝ) < 1 + u := by linarith
  have hb : (0 : ℝ) < 1 - u := by linarith
  have e1 : (2 : ℝ) - (1 - u) = 1 + u := by ring
  rw [e1] at h0
  have hbl : (0 : ℝ) < (1 - u) ^ l := by positivity
  have hsplit : (1 - u) ^ (2 * l - t) * (1 - u) ^ t = (1 - u) ^ l * (1 - u) ^ l := by
    rw [← pow_add, ← pow_add]
    congr 1
    omega
  have h12 : (1 - u ^ 2) ^ l = (1 - u) ^ l * (1 + u) ^ l := by
    rw [← mul_pow]
    congr 1
    ring
  have hA : C * (1 - u ^ 2) ^ l ≤ P * (1 - u) ^ t := by
    have hmul := mul_le_mul_of_nonneg_right h0
      (show (0 : ℝ) ≤ (1 - u) ^ t * (1 + u) ^ l by positivity)
    have hlhs : C * (1 - u) ^ (2 * l - t) * ((1 - u) ^ t * (1 + u) ^ l) =
        C * (1 - u ^ 2) ^ l * (1 - u) ^ l := by
      rw [h12]
      calc C * (1 - u) ^ (2 * l - t) * ((1 - u) ^ t * (1 + u) ^ l)
          = C * ((1 - u) ^ (2 * l - t) * (1 - u) ^ t) * (1 + u) ^ l := by ring
        _ = C * ((1 - u) ^ l * (1 - u) ^ l) * (1 + u) ^ l := by rw [hsplit]
        _ = C * ((1 - u) ^ l * (1 + u) ^ l) * (1 - u) ^ l := by ring
    have hrhs : P * ((1 - u) / (1 + u)) ^ l * ((1 - u) ^ t * (1 + u) ^ l) =
        P * (1 - u) ^ t * (1 - u) ^ l := by
      rw [div_pow]
      field_simp
    rw [hlhs, hrhs] at hmul
    exact le_of_mul_le_mul_right hmul hbl
  have hba : (1 - u) ^ t * (1 + u) ^ t ≤ 1 := by
    rw [← mul_pow]
    exact pow_le_one₀ (by nlinarith) (by nlinarith)
  have hB : P * (1 - u) ^ t * (1 + u) ^ t ≤ P := by
    calc P * (1 - u) ^ t * (1 + u) ^ t = P * ((1 - u) ^ t * (1 + u) ^ t) := by ring
      _ ≤ P * 1 := mul_le_mul_of_nonneg_left hba hP
      _ = P := mul_one P
  have hCa : (0 : ℝ) ≤ C * (1 + u) ^ t := by positivity
  have hat : (0 : ℝ) ≤ (1 + u) ^ t := by positivity
  have has : (0 : ℝ) ≤ (1 + u) ^ s := by positivity
  calc C * (1 + u) ^ t ≤ C * (1 + u) ^ t * ((1 - u ^ 2) ^ l * (1 + u) ^ s) :=
        le_mul_of_one_le_right hCa hone
    _ = C * (1 - u ^ 2) ^ l * (1 + u) ^ t * (1 + u) ^ s := by ring
    _ ≤ P * (1 - u) ^ t * (1 + u) ^ t * (1 + u) ^ s :=
        mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_right hA hat) has
    _ ≤ P * (1 + u) ^ s := mul_le_mul_of_nonneg_right hB has

/-- Lower tail of the total exponent, with its decay: the odd numbers of `h` bits whose first
`l` exponents sum to at most `2l - t`. -/
theorem card_shell_sum_le_decay {l h t k s : ℕ} (hfit : 2 * l + 2 ≤ h) (ht : t ≤ 2 * l)
    {u : ℝ} (hu0 : 0 < u) (hu1 : u < 1) (hk : (k : ℝ) * u * (1 + u) ≤ 1) (hl : l ≤ k * s) :
    (((shell h).filter fun y => (word l y).sum + t ≤ 2 * l).card : ℝ) * (1 + u) ^ t ≤
      2 ^ (h - 2) * (1 + u) ^ s := by
  have hset : ((shell h).filter fun y => (word l y).sum + t ≤ 2 * l) =
      (shell h).filter fun y => (word l y).sum ≤ 2 * l - t := by
    refine Finset.filter_congr fun y _ => ?_
    omega
  rw [hset]
  have h0 := card_shell_sum_le (l := l) (h := h) (M := h - 2) (m := 2 * l - t) (by omega)
    (by omega) (x := 1 - u) (by linarith) (by linarith)
  have hone := one_le_pow_mul_pow hu0.le hu1.le hk hl
  exact lower_algebra (Nat.cast_nonneg _) (by positivity) hu0 hu1 ht h0 hone

/-- The moment of the mass that does not fit, in powers of `1 + u`. -/
theorem ratio_pow_le {u : ℝ} (hu0 : 0 < u) (hu1 : u < 1) {l s : ℕ}
    (hone : 1 ≤ (1 - u ^ 2) ^ l * (1 + u) ^ s) :
    ((1 + u) / (2 - (1 + u))) ^ l ≤ (1 + u) ^ (2 * l + s) := by
  have hm := moment_upper_eq hu1 l
  have hb : (0 : ℝ) < 2 - (1 + u) := by linarith
  have hB0 : (0 : ℝ) ≤ ((1 + u) / (2 - (1 + u))) ^ l := by positivity
  calc ((1 + u) / (2 - (1 + u))) ^ l
      ≤ ((1 + u) / (2 - (1 + u))) ^ l * ((1 - u ^ 2) ^ l * (1 + u) ^ s) :=
        le_mul_of_one_le_right hB0 hone
    _ = ((1 + u) / (2 - (1 + u))) ^ l * (1 - u ^ 2) ^ l * (1 + u) ^ s := by ring
    _ = (1 + u) ^ (2 * l + s) := by rw [hm, ← pow_add]

/-- The algebra of the upper tail of the gap count, at `z = (1 + u)²`. -/
theorem gap_upper_algebra {u : ℝ} (hu0 : 0 < u) (hu1 : u < 1) {l t s a : ℕ}
    (ha : l + 2 * t ≤ 2 * a) (hone : 1 ≤ (1 - u ^ 2) ^ l * (1 + u) ^ s) :
    ((1 + (1 + u) ^ 2) / 2) ^ l / ((1 + u) ^ 2) ^ a ≤ (1 + u) ^ s / (1 + u) ^ (2 * t) := by
  have hw : (0 : ℝ) < 1 + u := by linarith
  have hw1 : (1 : ℝ) ≤ 1 + u := by linarith
  have hq0 : (0 : ℝ) ≤ 1 - u ^ 2 := by nlinarith
  have hstep : (1 + (1 + u) ^ 2) / 2 * (1 - u ^ 2) ≤ 1 + u := by
    nlinarith [mul_pos hu0 hu0, pow_pos hu0 3, pow_pos hu0 4]
  have hA : ((1 + (1 + u) ^ 2) / 2) ^ l * (1 - u ^ 2) ^ l ≤ (1 + u) ^ l := by
    rw [← mul_pow]
    exact pow_le_pow_left₀ (mul_nonneg (by positivity) hq0) hstep l
  have hA0 : (0 : ℝ) ≤ ((1 + (1 + u) ^ 2) / 2) ^ l := by positivity
  have hAw : ((1 + (1 + u) ^ 2) / 2) ^ l ≤ (1 + u) ^ (l + s) := by
    calc ((1 + (1 + u) ^ 2) / 2) ^ l
        ≤ ((1 + (1 + u) ^ 2) / 2) ^ l * ((1 - u ^ 2) ^ l * (1 + u) ^ s) :=
          le_mul_of_one_le_right hA0 hone
      _ = ((1 + (1 + u) ^ 2) / 2) ^ l * (1 - u ^ 2) ^ l * (1 + u) ^ s := by ring
      _ ≤ (1 + u) ^ l * (1 + u) ^ s := mul_le_mul_of_nonneg_right hA (by positivity)
      _ = (1 + u) ^ (l + s) := (pow_add _ _ _).symm
  have hden : (1 + u) ^ (l + 2 * t) ≤ ((1 + u) ^ 2) ^ a := by
    rw [← pow_mul]
    exact pow_le_pow_right₀ hw1 ha
  rw [div_le_div_iff₀ (by positivity) (by positivity)]
  calc ((1 + (1 + u) ^ 2) / 2) ^ l * (1 + u) ^ (2 * t)
      ≤ (1 + u) ^ (l + s) * (1 + u) ^ (2 * t) := mul_le_mul_of_nonneg_right hAw (by positivity)
    _ = (1 + u) ^ s * (1 + u) ^ (l + 2 * t) := by
        rw [← pow_add, ← pow_add]
        congr 1
        omega
    _ ≤ (1 + u) ^ s * ((1 + u) ^ 2) ^ a := mul_le_mul_of_nonneg_left hden (by positivity)

/-- The algebra of the lower tail of the gap count, at `z = (1 - u)²`. -/
theorem gap_lower_algebra {u : ℝ} (hu0 : 0 < u) (hu1 : u < 1) {l t s a : ℕ}
    (ha : 2 * a + 2 * t ≤ l) (hone : 1 ≤ (1 - u ^ 2) ^ l * (1 + u) ^ s) :
    ((1 + (1 - u) ^ 2) / 2) ^ l / ((1 - u) ^ 2) ^ a ≤ (1 + u) ^ s / (1 + u) ^ (2 * t) := by
  have hw : (0 : ℝ) < 1 + u := by linarith
  have hv : (0 : ℝ) < 1 - u := by linarith
  have hv1 : (1 : ℝ) - u ≤ 1 := by linarith
  have hq0 : (0 : ℝ) ≤ 1 - u ^ 2 := by nlinarith
  have hstep : (1 + (1 - u) ^ 2) / 2 * (1 - u ^ 2) ≤ 1 - u := by
    nlinarith [mul_nonneg (sq_nonneg u) (sq_nonneg (1 - u))]
  have hA : ((1 + (1 - u) ^ 2) / 2) ^ l * (1 - u ^ 2) ^ l ≤ (1 - u) ^ l := by
    rw [← mul_pow]
    exact pow_le_pow_left₀ (mul_nonneg (by positivity) hq0) hstep l
  have hA0 : (0 : ℝ) ≤ ((1 + (1 - u) ^ 2) / 2) ^ l := by positivity
  have hAw : ((1 + (1 - u) ^ 2) / 2) ^ l ≤ (1 - u) ^ l * (1 + u) ^ s := by
    calc ((1 + (1 - u) ^ 2) / 2) ^ l
        ≤ ((1 + (1 - u) ^ 2) / 2) ^ l * ((1 - u ^ 2) ^ l * (1 + u) ^ s) :=
          le_mul_of_one_le_right hA0 hone
      _ = ((1 + (1 - u) ^ 2) / 2) ^ l * (1 - u ^ 2) ^ l * (1 + u) ^ s := by ring
      _ ≤ (1 - u) ^ l * (1 + u) ^ s := mul_le_mul_of_nonneg_right hA (by positivity)
  have hvl : (1 - u) ^ l ≤ ((1 - u) ^ 2) ^ a * (1 - u) ^ (2 * t) := by
    rw [← pow_mul, ← pow_add]
    exact pow_le_pow_of_le_one hv.le hv1 ha
  have hvw : (1 - u) ^ (2 * t) * (1 + u) ^ (2 * t) ≤ 1 := by
    rw [← mul_pow]
    exact pow_le_one₀ (by nlinarith) (by nlinarith)
  have hs0 : (0 : ℝ) ≤ (1 + u) ^ s := by positivity
  have hva0 : (0 : ℝ) ≤ ((1 - u) ^ 2) ^ a := by positivity
  rw [div_le_div_iff₀ (by positivity) (by positivity)]
  calc ((1 + (1 - u) ^ 2) / 2) ^ l * (1 + u) ^ (2 * t)
      ≤ (1 - u) ^ l * (1 + u) ^ s * (1 + u) ^ (2 * t) :=
        mul_le_mul_of_nonneg_right hAw (by positivity)
    _ = (1 + u) ^ s * ((1 - u) ^ l * (1 + u) ^ (2 * t)) := by ring
    _ ≤ (1 + u) ^ s * (((1 - u) ^ 2) ^ a * (1 - u) ^ (2 * t) * (1 + u) ^ (2 * t)) :=
        mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_right hvl (by positivity)) hs0
    _ = (1 + u) ^ s * (((1 - u) ^ 2) ^ a * ((1 - u) ^ (2 * t) * (1 + u) ^ (2 * t))) := by ring
    _ ≤ (1 + u) ^ s * (((1 - u) ^ 2) ^ a * 1) :=
        mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_left hvw hva0) hs0
    _ = (1 + u) ^ s * ((1 - u) ^ 2) ^ a := by ring

/-- Upper tail of the gap count, with its decay: the odd numbers of `h` bits whose first `l`
exponents have at least `l/2 + t` gaps. -/
theorem card_shell_le_gaps_decay {l h t k s : ℕ} (hh : 2 ≤ h) {u : ℝ} (hu0 : 0 < u)
    (hu1 : u < 1) (hk : (k : ℝ) * u * (1 + u) ≤ 1) (hl : l ≤ k * s) :
    (((shell h).filter fun y => l + 2 * t ≤ 2 * gaps (word l y)).card : ℝ) ≤
      2 ^ (h - 2) * ((1 + u) ^ s / (1 + u) ^ (2 * t) +
        (1 + u) ^ (2 * l + s) / (1 + u) ^ (h - 2)) := by
  have hset : ((shell h).filter fun y => l + 2 * t ≤ 2 * gaps (word l y)) =
      (shell h).filter fun y => (l + 2 * t + 1) / 2 ≤ gaps (word l y) := by
    refine Finset.filter_congr fun y _ => ?_
    omega
  rw [hset]
  have hone := one_le_pow_mul_pow hu0.le hu1.le hk hl
  have h0 := card_shell_le_gaps (l := l) (h := h) (M := h - 2) (a := (l + 2 * t + 1) / 2)
    (by omega) (z := (1 + u) ^ 2) (x := 1 + u) (by nlinarith) (by linarith) (by linarith)
  have hG := gap_upper_algebra hu0 hu1 (l := l) (t := t) (s := s)
    (a := (l + 2 * t + 1) / 2) (by omega) hone
  have hR := ratio_pow_le hu0 hu1 hone
  have hden : (0 : ℝ) < (1 + u) ^ (h - 2) := by positivity
  have hN : ((1 + u) / (2 - (1 + u))) ^ l / (1 + u) ^ (h - 2) ≤
      (1 + u) ^ (2 * l + s) / (1 + u) ^ (h - 2) :=
    div_le_div_of_nonneg_right hR hden.le
  calc _ ≤ 2 ^ (h - 2) * (((1 + (1 + u) ^ 2) / 2) ^ l / ((1 + u) ^ 2) ^ ((l + 2 * t + 1) / 2) +
        ((1 + u) / (2 - (1 + u))) ^ l / (1 + u) ^ (h - 2)) := h0
    _ ≤ 2 ^ (h - 2) * ((1 + u) ^ s / (1 + u) ^ (2 * t) +
        (1 + u) ^ (2 * l + s) / (1 + u) ^ (h - 2)) :=
        mul_le_mul_of_nonneg_left (add_le_add hG hN) (by positivity)

/-- Lower tail of the gap count, with its decay: the odd numbers of `h` bits whose first `l`
exponents have at most `l/2 - t` gaps. -/
theorem card_shell_gaps_le_decay {l h t k s : ℕ} (hh : 2 ≤ h) {u : ℝ} (hu0 : 0 < u)
    (hu1 : u < 1) (hk : (k : ℝ) * u * (1 + u) ≤ 1) (hl : l ≤ k * s) :
    (((shell h).filter fun y => 2 * gaps (word l y) + 2 * t ≤ l).card : ℝ) ≤
      2 ^ (h - 2) * ((1 + u) ^ s / (1 + u) ^ (2 * t) +
        (1 + u) ^ (2 * l + s) / (1 + u) ^ (h - 2)) := by
  by_cases ht : 2 * t ≤ l
  · have hset : ((shell h).filter fun y => 2 * gaps (word l y) + 2 * t ≤ l) =
        (shell h).filter fun y => gaps (word l y) ≤ (l - 2 * t) / 2 := by
      refine Finset.filter_congr fun y _ => ?_
      omega
    rw [hset]
    have hone := one_le_pow_mul_pow hu0.le hu1.le hk hl
    have h0 := card_shell_gaps_le (l := l) (h := h) (M := h - 2) (a := (l - 2 * t) / 2)
      (by omega) (z := (1 - u) ^ 2) (x := 1 + u) (by nlinarith) (by nlinarith) (by linarith)
      (by linarith)
    have hG := gap_lower_algebra hu0 hu1 (l := l) (t := t) (s := s)
      (a := (l - 2 * t) / 2) (by omega) hone
    have hR := ratio_pow_le hu0 hu1 hone
    have hden : (0 : ℝ) < (1 + u) ^ (h - 2) := by positivity
    have hN : ((1 + u) / (2 - (1 + u))) ^ l / (1 + u) ^ (h - 2) ≤
        (1 + u) ^ (2 * l + s) / (1 + u) ^ (h - 2) :=
      div_le_div_of_nonneg_right hR hden.le
    calc _ ≤ 2 ^ (h - 2) * (((1 + (1 - u) ^ 2) / 2) ^ l / ((1 - u) ^ 2) ^ ((l - 2 * t) / 2) +
          ((1 + u) / (2 - (1 + u))) ^ l / (1 + u) ^ (h - 2)) := h0
      _ ≤ 2 ^ (h - 2) * ((1 + u) ^ s / (1 + u) ^ (2 * t) +
          (1 + u) ^ (2 * l + s) / (1 + u) ^ (h - 2)) :=
          mul_le_mul_of_nonneg_left (add_le_add hG hN) (by positivity)
  · have hempty : ((shell h).filter fun y => 2 * gaps (word l y) + 2 * t ≤ l) = ∅ := by
      refine Finset.filter_eq_empty_iff.mpr fun y _ => ?_
      omega
    rw [hempty, Finset.card_empty, Nat.cast_zero]
    have hw : (0 : ℝ) < 1 + u := by linarith
    positivity

/-- Condition (3) of the proof page at one length: the odd numbers of `h` bits whose first `l`
exponents have a sum within `t = h / N` of `2l` and a gap count within `t` of `l / 2` are all
but an exponentially small part of the shell, for `l ≤ h / 8`. Here `u = 1 / N` and
`s = l / (N / 4) + 1`. -/
theorem card_shell_not_good_le {N h l : ℕ} (hN : 4 ≤ N) (hh : 4 ≤ h) (hl : 8 * l ≤ h) :
    (((shell h).filter fun y =>
        ¬ ((word l y).sum < 2 * l + h / N ∧ 2 * l < (word l y).sum + h / N ∧
          2 * gaps (word l y) < l + 2 * (h / N) ∧
          l < 2 * gaps (word l y) + 2 * (h / N))).card : ℝ) ≤
      2 ^ (h - 2) *
        (3 * ((1 + 1 / (N : ℝ)) ^ (l / (N / 4) + 1) / (1 + 1 / (N : ℝ)) ^ (h / N)) +
          2 * ((1 + 1 / (N : ℝ)) ^ (l / (N / 4) + 1) / (1 + 1 / (N : ℝ)) ^ (2 * (h / N)) +
            (1 + 1 / (N : ℝ)) ^ (2 * l + (l / (N / 4) + 1)) /
              (1 + 1 / (N : ℝ)) ^ (h - 2))) := by
  have hNpos : (0 : ℝ) < N := by exact_mod_cast (by omega : 0 < N)
  have hu0 : (0 : ℝ) < 1 / (N : ℝ) := by positivity
  have hu1 : (1 : ℝ) / (N : ℝ) < 1 := by
    rw [div_lt_one hNpos]
    exact_mod_cast (by omega : 1 < N)
  have hk1 : 1 ≤ N / 4 := by omega
  have hkreal : ((N / 4 : ℕ) : ℝ) * (1 / (N : ℝ)) * (1 + 1 / (N : ℝ)) ≤ 1 := by
    have hk4 : ((N / 4 : ℕ) : ℝ) ≤ (N : ℝ) / 4 := by
      rw [le_div_iff₀ (by norm_num : (0 : ℝ) < 4)]
      exact_mod_cast Nat.div_mul_le_self N 4
    have hku : ((N / 4 : ℕ) : ℝ) * (1 / (N : ℝ)) ≤ 1 / 4 := by
      calc ((N / 4 : ℕ) : ℝ) * (1 / (N : ℝ)) ≤ (N : ℝ) / 4 * (1 / (N : ℝ)) :=
            mul_le_mul_of_nonneg_right hk4 hu0.le
        _ = 1 / 4 := by field_simp
    have hku0 : (0 : ℝ) ≤ ((N / 4 : ℕ) : ℝ) * (1 / (N : ℝ)) := by positivity
    nlinarith
  have hls : l ≤ N / 4 * (l / (N / 4) + 1) := by
    have hdm := Nat.div_add_mod l (N / 4)
    have hmod := Nat.mod_lt l (by omega : 0 < N / 4)
    rw [Nat.mul_add, Nat.mul_one]
    omega
  have ht4 : h / N ≤ h / 4 := Nat.div_le_div_left hN (by norm_num)
  have hw : (0 : ℝ) < 1 + 1 / (N : ℝ) := by positivity
  have hwt : (0 : ℝ) < (1 + 1 / (N : ℝ)) ^ (h / N) := by positivity
  -- the four tails
  have hU := card_shell_le_sum_decay (l := l) (h := h) (t := h / N) (k := N / 4)
    (s := l / (N / 4) + 1) (by omega) hu0 hu1 hkreal hls
  have hGU := card_shell_le_gaps_decay (l := l) (h := h) (t := h / N) (k := N / 4)
    (s := l / (N / 4) + 1) (by omega) hu0 hu1 hkreal hls
  have hGL := card_shell_gaps_le_decay (l := l) (h := h) (t := h / N) (k := N / 4)
    (s := l / (N / 4) + 1) (by omega) hu0 hu1 hkreal hls
  have hU' : (((shell h).filter fun y => 2 * l + h / N ≤ (word l y).sum).card : ℝ) ≤
      2 ^ (h - 2) * (2 * ((1 + 1 / (N : ℝ)) ^ (l / (N / 4) + 1) /
        (1 + 1 / (N : ℝ)) ^ (h / N))) := by
    rw [← mul_div_assoc, ← mul_div_assoc, le_div_iff₀ hwt]
    calc _ ≤ 2 * 2 ^ (h - 2) * (1 + 1 / (N : ℝ)) ^ (l / (N / 4) + 1) := hU
      _ = 2 ^ (h - 2) * (2 * (1 + 1 / (N : ℝ)) ^ (l / (N / 4) + 1)) := by ring
  have hL' : (((shell h).filter fun y => (word l y).sum + h / N ≤ 2 * l).card : ℝ) ≤
      2 ^ (h - 2) * ((1 + 1 / (N : ℝ)) ^ (l / (N / 4) + 1) /
        (1 + 1 / (N : ℝ)) ^ (h / N)) := by
    by_cases ht2 : h / N ≤ 2 * l
    · have hL := card_shell_sum_le_decay (l := l) (h := h) (t := h / N) (k := N / 4)
        (s := l / (N / 4) + 1) (by omega) ht2 hu0 hu1 hkreal hls
      rw [← mul_div_assoc, le_div_iff₀ hwt]
      exact hL
    · have hempty : ((shell h).filter fun y => (word l y).sum + h / N ≤ 2 * l) = ∅ := by
        refine Finset.filter_eq_empty_iff.mpr fun y _ => ?_
        omega
      rw [hempty, Finset.card_empty, Nat.cast_zero]
      positivity
  -- the union
  have hsub : ((shell h).filter fun y =>
        ¬ ((word l y).sum < 2 * l + h / N ∧ 2 * l < (word l y).sum + h / N ∧
          2 * gaps (word l y) < l + 2 * (h / N) ∧
          l < 2 * gaps (word l y) + 2 * (h / N))) ⊆
      (((shell h).filter fun y => 2 * l + h / N ≤ (word l y).sum) ∪
        ((shell h).filter fun y => (word l y).sum + h / N ≤ 2 * l)) ∪
      (((shell h).filter fun y => l + 2 * (h / N) ≤ 2 * gaps (word l y)) ∪
        ((shell h).filter fun y => 2 * gaps (word l y) + 2 * (h / N) ≤ l)) := by
    intro y hy
    obtain ⟨hys, hbad⟩ := Finset.mem_filter.mp hy
    simp only [Finset.mem_union, Finset.mem_filter]
    by_cases h1 : 2 * l + h / N ≤ (word l y).sum
    · exact Or.inl (Or.inl ⟨hys, h1⟩)
    by_cases h2 : (word l y).sum + h / N ≤ 2 * l
    · exact Or.inl (Or.inr ⟨hys, h2⟩)
    by_cases h3 : l + 2 * (h / N) ≤ 2 * gaps (word l y)
    · exact Or.inr (Or.inl ⟨hys, h3⟩)
    by_cases h4 : 2 * gaps (word l y) + 2 * (h / N) ≤ l
    · exact Or.inr (Or.inr ⟨hys, h4⟩)
    exact absurd ⟨by omega, by omega, by omega, by omega⟩ hbad
  have hcard := (Finset.card_le_card hsub).trans
    ((Finset.card_union_le _ _).trans
      (add_le_add (Finset.card_union_le _ _) (Finset.card_union_le _ _)))
  have hcast : (((shell h).filter fun y =>
        ¬ ((word l y).sum < 2 * l + h / N ∧ 2 * l < (word l y).sum + h / N ∧
          2 * gaps (word l y) < l + 2 * (h / N) ∧
          l < 2 * gaps (word l y) + 2 * (h / N))).card : ℝ) ≤
      (((shell h).filter fun y => 2 * l + h / N ≤ (word l y).sum).card : ℝ) +
        (((shell h).filter fun y => (word l y).sum + h / N ≤ 2 * l).card : ℝ) +
      ((((shell h).filter fun y => l + 2 * (h / N) ≤ 2 * gaps (word l y)).card : ℝ) +
        (((shell h).filter fun y => 2 * gaps (word l y) + 2 * (h / N) ≤ l).card : ℝ)) := by
    exact_mod_cast hcard
  linarith

end Reduction

#check @Reduction.card_shell_not_good_le
#print axioms Reduction.card_shell_not_good_le
#check @Reduction.card_shell_le_gaps_decay
#check @Reduction.card_shell_gaps_le_decay
#print axioms Reduction.card_shell_le_gaps_decay
#print axioms Reduction.card_shell_gaps_le_decay
#check @Reduction.card_shell_sum_le_decay
#print axioms Reduction.card_shell_sum_le_decay
#print axioms Reduction.one_le_pow_mul_pow
#print axioms Reduction.moment_upper_eq
#check @Reduction.card_shell_le_sum_decay
#print axioms Reduction.card_shell_le_sum_decay

/-! ### The exact formula for the odd terms, in integers -/

namespace Reduction

/-- `S_l`: the sum of the first `l` exponents of the orbit of `y`. -/
def expoSum (y l : ℕ) : ℕ := ∑ k ∈ Finset.range l, expo y k

theorem expoSum_succ (y l : ℕ) : expoSum y (l + 1) = expoSum y l + expo y l := by
  unfold expoSum
  rw [Finset.sum_range_succ]

theorem expoSum_eq_sum_word (y l : ℕ) : expoSum y l = (word l y).sum :=
  sum_expo_eq_sum_word y l

/-- The accelerated step, cleared of its division. -/
theorem two_pow_mul_syr (y : ℕ) : 2 ^ padicValNat 2 (3 * y + 1) * syr y = 3 * y + 1 := by
  obtain ⟨w, hw, _⟩ := exists_odd_cofactor (n := 3 * y + 1) (by omega)
  have hsyr : syr y = w := by
    unfold syr
    generalize padicValNat 2 (3 * y + 1) = v at hw ⊢
    rw [hw]
    exact Nat.mul_div_cancel_left _ (by positivity)
  rw [hsyr]
  exact hw.symm

/-- The offset of formula (4): `F_0 = 0`, `F_(l+1) = 3 F_l + 2^(S_l)`. -/
def offset (y : ℕ) : ℕ → ℕ
  | 0 => 0
  | l + 1 => 3 * offset y l + 2 ^ expoSum y l

/-- Formula (4) of the proof page, in integers: `2^(S_l) y_l = 3^l y + F_l`. -/
theorem two_pow_mul_iterate (y : ℕ) :
    ∀ l : ℕ, 2 ^ expoSum y l * syr^[l] y = 3 ^ l * y + offset y l := by
  intro l
  induction l with
  | zero => simp [expoSum, offset]
  | succ l ih =>
    have hstep := two_pow_mul_syr (syr^[l] y)
    have hexpo : expo y l = padicValNat 2 (3 * syr^[l] y + 1) := rfl
    rw [expoSum_succ, pow_add, Function.iterate_succ_apply', hexpo, mul_assoc, hstep, offset,
      pow_succ]
    have h3 : 2 ^ expoSum y l * (3 * syr^[l] y + 1) =
        3 * (2 ^ expoSum y l * syr^[l] y) + 2 ^ expoSum y l := by ring
    rw [h3, ih]
    ring

/-- The lower bound of formula (4): the product over the odd terms is at least 1. -/
theorem three_pow_mul_le (y l : ℕ) : 3 ^ l * y ≤ 2 ^ expoSum y l * syr^[l] y := by
  rw [two_pow_mul_iterate]
  exact Nat.le_add_right _ _

/-- The upper bound of formula (4): if the first `l` odd terms are at least `Y`, then
`2^(S_l) y_l Y^l ≤ y (3Y + 1)^l`. -/
theorem two_pow_mul_iterate_le (y Y : ℕ) :
    ∀ l : ℕ, (∀ k < l, Y ≤ syr^[k] y) →
      2 ^ expoSum y l * syr^[l] y * Y ^ l ≤ y * (3 * Y + 1) ^ l := by
  intro l
  induction l with
  | zero =>
    intro _
    simp [expoSum]
  | succ l ih =>
    intro hY
    have hprev := ih fun k hk => hY k (by omega)
    have hYl : Y ≤ syr^[l] y := hY l (by omega)
    have hstep := two_pow_mul_syr (syr^[l] y)
    have hexpo : expo y l = padicValNat 2 (3 * syr^[l] y + 1) := rfl
    have hnext : 2 ^ expoSum y (l + 1) * syr^[l + 1] y =
        2 ^ expoSum y l * (3 * syr^[l] y + 1) := by
      rw [expoSum_succ, pow_add, Function.iterate_succ_apply', hexpo, mul_assoc, hstep]
    rw [hnext]
    -- 2^S (3 y_l + 1) Y ≤ 2^S y_l (3 Y + 1), since Y ≤ y_l
    have hone : (3 * syr^[l] y + 1) * Y ≤ syr^[l] y * (3 * Y + 1) := by nlinarith
    calc 2 ^ expoSum y l * (3 * syr^[l] y + 1) * Y ^ (l + 1)
        = 2 ^ expoSum y l * ((3 * syr^[l] y + 1) * Y) * Y ^ l := by
          rw [pow_succ]
          ring
      _ ≤ 2 ^ expoSum y l * (syr^[l] y * (3 * Y + 1)) * Y ^ l :=
          Nat.mul_le_mul_right _ (Nat.mul_le_mul_left _ hone)
      _ = 2 ^ expoSum y l * syr^[l] y * Y ^ l * (3 * Y + 1) := by ring
      _ ≤ y * (3 * Y + 1) ^ l * (3 * Y + 1) := Nat.mul_le_mul_right _ hprev
      _ = y * (3 * Y + 1) ^ (l + 1) := by
          rw [pow_succ]
          ring

/-- The floor of a block: if the first `l` exponents sum to at most `m`, the `l`-th odd term is
at least `3^l y / 2^m`. -/
theorem three_pow_mul_le_of_sum_le {y l m : ℕ} (hsum : expoSum y l ≤ m) :
    3 ^ l * y ≤ 2 ^ m * syr^[l] y :=
  (three_pow_mul_le y l).trans
    (Nat.mul_le_mul_right _ (Nat.pow_le_pow_right (by norm_num) hsum))

/-- The drop of a block: if the first `l` exponents sum to at least `m` and the first `l` odd
terms are at least `Y`, then `2^m y_l Y^l ≤ y (3Y + 1)^l`. -/
theorem two_pow_mul_iterate_le_of_le_sum {y Y l m : ℕ} (hY : ∀ k < l, Y ≤ syr^[k] y)
    (hsum : m ≤ expoSum y l) : 2 ^ m * syr^[l] y * Y ^ l ≤ y * (3 * Y + 1) ^ l :=
  (Nat.mul_le_mul_right _
    (Nat.mul_le_mul_right _ (Nat.pow_le_pow_right (by norm_num) hsum))).trans
    (two_pow_mul_iterate_le y Y l hY)

/-- A start is good on its block when condition (3) of the proof page holds at every length
up to `h / 8`, with the tolerance `h / N`. -/
def GoodBlock (N h y : ℕ) : Prop :=
  ∀ l ∈ Finset.range (h / 8 + 1),
    (word l y).sum < 2 * l + h / N ∧ 2 * l < (word l y).sum + h / N ∧
      2 * gaps (word l y) < l + 2 * (h / N) ∧ l < 2 * gaps (word l y) + 2 * (h / N)

instance (N h y : ℕ) : Decidable (GoodBlock N h y) := by
  unfold GoodBlock
  infer_instance

/-- The starts of the shell that are not good on their block: the union over the lengths of
the bound at one length. -/
theorem card_shell_not_goodBlock_le {N h : ℕ} (hN : 4 ≤ N) (hh : 4 ≤ h) :
    (((shell h).filter fun y => ¬ GoodBlock N h y).card : ℝ) ≤
      ∑ l ∈ Finset.range (h / 8 + 1), 2 ^ (h - 2) *
        (3 * ((1 + 1 / (N : ℝ)) ^ (l / (N / 4) + 1) / (1 + 1 / (N : ℝ)) ^ (h / N)) +
          2 * ((1 + 1 / (N : ℝ)) ^ (l / (N / 4) + 1) / (1 + 1 / (N : ℝ)) ^ (2 * (h / N)) +
            (1 + 1 / (N : ℝ)) ^ (2 * l + (l / (N / 4) + 1)) /
              (1 + 1 / (N : ℝ)) ^ (h - 2))) := by
  have hsub : ((shell h).filter fun y => ¬ GoodBlock N h y) ⊆
      (Finset.range (h / 8 + 1)).biUnion fun l => (shell h).filter fun y =>
        ¬ ((word l y).sum < 2 * l + h / N ∧ 2 * l < (word l y).sum + h / N ∧
          2 * gaps (word l y) < l + 2 * (h / N) ∧
          l < 2 * gaps (word l y) + 2 * (h / N)) := by
    intro y hy
    obtain ⟨hys, hbad⟩ := Finset.mem_filter.mp hy
    by_contra hcon
    apply hbad
    intro l hl
    by_contra hg
    exact hcon (Finset.mem_biUnion.mpr ⟨l, hl, Finset.mem_filter.mpr ⟨hys, hg⟩⟩)
  have hcard := (Finset.card_le_card hsub).trans Finset.card_biUnion_le
  have hcast : (((shell h).filter fun y => ¬ GoodBlock N h y).card : ℝ) ≤
      ∑ l ∈ Finset.range (h / 8 + 1), (((shell h).filter fun y =>
        ¬ ((word l y).sum < 2 * l + h / N ∧ 2 * l < (word l y).sum + h / N ∧
          2 * gaps (word l y) < l + 2 * (h / N) ∧
          l < 2 * gaps (word l y) + 2 * (h / N))).card : ℝ) := by
    exact_mod_cast hcard
  refine hcast.trans (Finset.sum_le_sum fun l hl => ?_)
  have hl8 : 8 * l ≤ h := by
    have := Finset.mem_range.mp hl
    omega
  exact card_shell_not_good_le hN hh hl8

/-- `(4/3)^l ≤ 2^⌈l/2⌉`, in integers. -/
theorem four_pow_le (l : ℕ) : 4 ^ l ≤ 3 ^ l * 2 ^ ((l + 1) / 2) := by
  have hpair : ∀ j : ℕ, 16 ^ j ≤ 9 ^ j * 2 ^ j := by
    intro j
    rw [← Nat.mul_pow]
    exact Nat.pow_le_pow_left (by norm_num) j
  obtain ⟨j, rfl | rfl⟩ := Nat.even_or_odd' l
  · have h1 : (2 * j + 1) / 2 = j := by omega
    rw [h1, pow_mul, pow_mul]
    norm_num
    exact hpair j
  · have h1 : (2 * j + 1 + 1) / 2 = j + 1 := by omega
    rw [h1, pow_succ, pow_mul, pow_succ (3 : ℕ), pow_mul, pow_succ (2 : ℕ)]
    norm_num
    calc 16 ^ j * 4 ≤ 9 ^ j * 2 ^ j * 4 := Nat.mul_le_mul_right _ (hpair j)
      _ ≤ 9 ^ j * 2 ^ j * 6 := Nat.mul_le_mul_left _ (by norm_num)
      _ = 9 ^ j * 3 * (2 ^ j * 2) := by ring

/-- The floor of a good block: every odd term of the block is at least
`2^(h - 1) / 2^(⌈l/2⌉ + h/N)`. -/
theorem goodBlock_floor {N h v : ℕ} (hv : 2 ^ (h - 1) ≤ v) (hgood : GoodBlock N h v) {l : ℕ}
    (hl : l ∈ Finset.range (h / 8 + 1)) :
    2 ^ (h - 1) ≤ 2 ^ ((l + 1) / 2 + h / N) * syr^[l] v := by
  have hsum : expoSum v l ≤ 2 * l + h / N := by
    rw [expoSum_eq_sum_word]
    exact (hgood l hl).1.le
  have h1 := three_pow_mul_le_of_sum_le (y := v) hsum
  -- 3^l 2^(h-1) ≤ 3^l v ≤ 2^(2l + t) y_l = 4^l 2^t y_l ≤ 3^l 2^((l+1)/2) 2^t y_l
  have h2 : 3 ^ l * 2 ^ (h - 1) ≤ 3 ^ l * (2 ^ ((l + 1) / 2 + h / N) * syr^[l] v) := by
    calc 3 ^ l * 2 ^ (h - 1) ≤ 3 ^ l * v := Nat.mul_le_mul_left _ hv
      _ ≤ 2 ^ (2 * l + h / N) * syr^[l] v := h1
      _ = 4 ^ l * (2 ^ (h / N) * syr^[l] v) := by
          rw [pow_add, pow_mul]
          norm_num
          ring
      _ ≤ 3 ^ l * 2 ^ ((l + 1) / 2) * (2 ^ (h / N) * syr^[l] v) :=
          Nat.mul_le_mul_right _ (four_pow_le l)
      _ = 3 ^ l * (2 ^ ((l + 1) / 2 + h / N) * syr^[l] v) := by
          rw [pow_add]
          ring
  exact Nat.le_of_mul_le_mul_left h2 (by positivity)

/-- The drop of a good block at the length `l`: if the odd terms before it are at least `Y`,
then `4^l y_l Y^l ≤ 2^(h/N) v (3Y + 1)^l`. -/
theorem goodBlock_drop {N h v Y : ℕ} (hgood : GoodBlock N h v) {l : ℕ}
    (hl : l ∈ Finset.range (h / 8 + 1)) (hY : ∀ k < l, Y ≤ syr^[k] v) :
    4 ^ l * syr^[l] v * Y ^ l ≤ 2 ^ (h / N) * (v * (3 * Y + 1) ^ l) := by
  have hsum : 2 * l ≤ expoSum v l + h / N := by
    rw [expoSum_eq_sum_word]
    exact (hgood l hl).2.1.le
  have h1 := two_pow_mul_iterate_le v Y l hY
  have hpow : 4 ^ l ≤ 2 ^ (h / N) * 2 ^ expoSum v l := by
    rw [← pow_add, show (4 : ℕ) = 2 ^ 2 by norm_num, ← pow_mul]
    exact Nat.pow_le_pow_right (by norm_num) (by omega)
  calc 4 ^ l * syr^[l] v * Y ^ l
      ≤ 2 ^ (h / N) * 2 ^ expoSum v l * syr^[l] v * Y ^ l :=
        Nat.mul_le_mul_right _ (Nat.mul_le_mul_right _ hpow)
    _ = 2 ^ (h / N) * (2 ^ expoSum v l * syr^[l] v * Y ^ l) := by ring
    _ ≤ 2 ^ (h / N) * (v * (3 * Y + 1) ^ l) := Nat.mul_le_mul_left _ h1

/-- `(1 + 1/(3Y))^r (1 - r/(3Y)) ≤ 1`, in integers, for `r ≤ Y`. -/
theorem succ_pow_mul_sub_le (Y : ℕ) :
    ∀ r : ℕ, r ≤ Y → (3 * Y + 1) ^ r * (3 * Y - r) ≤ (3 * Y) ^ r * (3 * Y) := by
  intro r
  induction r with
  | zero =>
    intro _
    simp
  | succ r ih =>
    intro hr
    have hih := ih (by omega)
    obtain ⟨a, ha⟩ : ∃ a, 3 * Y = a + r + 1 := ⟨3 * Y - r - 1, by omega⟩
    have e1 : 3 * Y - (r + 1) = a := by omega
    have e2 : 3 * Y - r = a + 1 := by omega
    rw [e2] at hih
    rw [e1]
    have hkey : (3 * Y + 1) * a ≤ 3 * Y * (a + 1) := by
      rw [ha]
      nlinarith
    calc (3 * Y + 1) ^ (r + 1) * a = (3 * Y + 1) ^ r * ((3 * Y + 1) * a) := by
          rw [pow_succ]
          ring
      _ ≤ (3 * Y + 1) ^ r * (3 * Y * (a + 1)) := Nat.mul_le_mul_left _ hkey
      _ = 3 * Y * ((3 * Y + 1) ^ r * (a + 1)) := by ring
      _ ≤ 3 * Y * ((3 * Y) ^ r * (3 * Y)) := Nat.mul_le_mul_left _ hih
      _ = (3 * Y) ^ (r + 1) * (3 * Y) := by
          rw [pow_succ]
          ring

/-- `(1 + 1/(3Y))^r ≤ 3/2` for `r ≤ Y`, in integers. -/
theorem two_mul_succ_pow_le {Y r : ℕ} (hY : 1 ≤ Y) (hr : r ≤ Y) :
    2 * (3 * Y + 1) ^ r ≤ 3 * (3 * Y) ^ r := by
  have h := succ_pow_mul_sub_le Y r hr
  have hsub : 2 * Y ≤ 3 * Y - r := by omega
  have h2 : (3 * Y + 1) ^ r * (2 * Y) ≤ (3 * Y) ^ r * (3 * Y) :=
    (Nat.mul_le_mul_left _ hsub).trans h
  have h3 : 2 * (3 * Y + 1) ^ r * Y ≤ 3 * (3 * Y) ^ r * Y := by
    calc 2 * (3 * Y + 1) ^ r * Y = (3 * Y + 1) ^ r * (2 * Y) := by ring
      _ ≤ (3 * Y) ^ r * (3 * Y) := h2
      _ = 3 * (3 * Y) ^ r * Y := by ring
  exact Nat.le_of_mul_le_mul_right h3 (by omega)

/-- The drop of a good block, without the floor in the bound: if the odd terms before the
length `l` are at least `Y ≥ l`, then `2 * 4^l y_l ≤ 3^(l+1) 2^(h/N) v`. -/
theorem goodBlock_drop_le {N h v Y : ℕ} (hgood : GoodBlock N h v) {l : ℕ}
    (hl : l ∈ Finset.range (h / 8 + 1)) (hY : ∀ k < l, Y ≤ syr^[k] v) (hY1 : 1 ≤ Y)
    (hlY : l ≤ Y) : 2 * 4 ^ l * syr^[l] v ≤ 3 ^ (l + 1) * 2 ^ (h / N) * v := by
  have hd := goodBlock_drop hgood hl hY
  have hp := two_mul_succ_pow_le hY1 hlY
  have h1 : 2 * 4 ^ l * syr^[l] v * Y ^ l ≤ 3 ^ (l + 1) * 2 ^ (h / N) * v * Y ^ l := by
    calc 2 * 4 ^ l * syr^[l] v * Y ^ l = 2 * (4 ^ l * syr^[l] v * Y ^ l) := by ring
      _ ≤ 2 * (2 ^ (h / N) * (v * (3 * Y + 1) ^ l)) := Nat.mul_le_mul_left _ hd
      _ = 2 ^ (h / N) * v * (2 * (3 * Y + 1) ^ l) := by ring
      _ ≤ 2 ^ (h / N) * v * (3 * (3 * Y) ^ l) := Nat.mul_le_mul_left _ hp
      _ = 3 ^ (l + 1) * 2 ^ (h / N) * v * Y ^ l := by
          rw [mul_pow, pow_succ]
          ring
  exact Nat.le_of_mul_le_mul_right h1 (by positivity)

/-- `(3/4)^r ≤ 2^(-3 ⌊r/8⌋)`, in integers. -/
theorem three_pow_mul_le_four_pow (r : ℕ) : 3 ^ r * 8 ^ (r / 8) ≤ 4 ^ r := by
  have h8 : ∀ i : ℕ, 3 ^ (8 * i) * 8 ^ i ≤ 4 ^ (8 * i) := by
    intro i
    rw [pow_mul, pow_mul, ← Nat.mul_pow]
    exact Nat.pow_le_pow_left (by norm_num) i
  have hdm := Nat.div_add_mod r 8
  have e3 : 3 ^ r = 3 ^ (8 * (r / 8)) * 3 ^ (r % 8) := by rw [← pow_add, hdm]
  have e4 : 4 ^ r = 4 ^ (8 * (r / 8)) * 4 ^ (r % 8) := by rw [← pow_add, hdm]
  calc 3 ^ r * 8 ^ (r / 8) = 3 ^ (8 * (r / 8)) * 8 ^ (r / 8) * 3 ^ (r % 8) := by
        rw [e3]
        ring
    _ ≤ 4 ^ (8 * (r / 8)) * 3 ^ (r % 8) := Nat.mul_le_mul_right _ (h8 (r / 8))
    _ ≤ 4 ^ (8 * (r / 8)) * 4 ^ (r % 8) :=
        Nat.mul_le_mul_left _ (Nat.pow_le_pow_left (by norm_num) _)
    _ = 4 ^ r := e4.symm

/-- The end of a good block, in bits: at `r = h / 8` the odd term satisfies
`y_r 8^⌊r/8⌋ < 2^(h + h/N + 1)`, when the earlier terms are at least `Y ≥ r`. -/
theorem goodBlock_end_lt {N h v Y : ℕ} (hv : v < 2 ^ h) (hgood : GoodBlock N h v)
    (hY : ∀ k < h / 8, Y ≤ syr^[k] v) (hY1 : 1 ≤ Y) (hrY : h / 8 ≤ Y) :
    syr^[h / 8] v * 8 ^ (h / 8 / 8) < 2 ^ (h + h / N + 1) := by
  have hl : h / 8 ∈ Finset.range (h / 8 + 1) := Finset.mem_range.mpr (by omega)
  have hd := goodBlock_drop_le hgood hl hY hY1 hrY
  have h3 := three_pow_mul_le_four_pow (h / 8)
  have h1 : 4 ^ (h / 8) * (2 * (syr^[h / 8] v * 8 ^ (h / 8 / 8))) ≤
      4 ^ (h / 8) * (3 * 2 ^ (h / N) * v) := by
    calc 4 ^ (h / 8) * (2 * (syr^[h / 8] v * 8 ^ (h / 8 / 8)))
        = 2 * 4 ^ (h / 8) * syr^[h / 8] v * 8 ^ (h / 8 / 8) := by ring
      _ ≤ 3 ^ (h / 8 + 1) * 2 ^ (h / N) * v * 8 ^ (h / 8 / 8) := Nat.mul_le_mul_right _ hd
      _ = 3 ^ (h / 8) * 8 ^ (h / 8 / 8) * (3 * 2 ^ (h / N) * v) := by
          rw [pow_succ]
          ring
      _ ≤ 4 ^ (h / 8) * (3 * 2 ^ (h / N) * v) := Nat.mul_le_mul_right _ h3
  have h2 : 2 * (syr^[h / 8] v * 8 ^ (h / 8 / 8)) ≤ 3 * 2 ^ (h / N) * v :=
    Nat.le_of_mul_le_mul_left h1 (by positivity)
  have h4 : 3 * 2 ^ (h / N) * v < 2 * 2 ^ (h + h / N + 1) := by
    calc 3 * 2 ^ (h / N) * v < 3 * 2 ^ (h / N) * 2 ^ h :=
          (Nat.mul_lt_mul_left (by positivity)).mpr hv
      _ ≤ 4 * 2 ^ (h / N) * 2 ^ h :=
          Nat.mul_le_mul_right _ (Nat.mul_le_mul_right _ (by norm_num))
      _ = 2 * 2 ^ (h + h / N + 1) := by
          rw [pow_succ, pow_add]
          ring
  exact Nat.lt_of_mul_lt_mul_left (lt_of_le_of_lt h2 h4)

/-- The end of a good block that starts in the shell: after `h / 8` odd steps the term is
below `2^(h + h/N + 1 - 3 ⌊h/64⌋)`. The floor of the block is supplied by `goodBlock_floor`. -/
theorem goodBlock_end {N h v : ℕ} (hN : 4 ≤ N) (hh : 8 ≤ h) (hv : v ∈ shell h)
    (hgood : GoodBlock N h v) :
    syr^[h / 8] v < 2 ^ (h + h / N + 1 - 3 * (h / 8 / 8)) := by
  obtain ⟨hico, _⟩ := Finset.mem_filter.mp hv
  obtain ⟨hlow, hupp⟩ := Finset.mem_Ico.mp hico
  have ht4 : h / N ≤ h / 4 := Nat.div_le_div_left hN (by norm_num)
  have hE : (h / 8 + 1) / 2 + h / N ≤ h - 1 := by omega
  have hY : ∀ k < h / 8, 2 ^ (h - 1 - ((h / 8 + 1) / 2 + h / N)) ≤ syr^[k] v := by
    intro k hk
    have hfl := goodBlock_floor hlow hgood (l := k) (Finset.mem_range.mpr (by omega))
    have hmono : 2 ^ ((k + 1) / 2 + h / N) ≤ 2 ^ ((h / 8 + 1) / 2 + h / N) :=
      Nat.pow_le_pow_right (by norm_num) (by omega)
    have hsplit : 2 ^ (h - 1) =
        2 ^ ((h / 8 + 1) / 2 + h / N) * 2 ^ (h - 1 - ((h / 8 + 1) / 2 + h / N)) := by
      rw [← pow_add]
      congr 1
      omega
    have h1 : 2 ^ ((h / 8 + 1) / 2 + h / N) * 2 ^ (h - 1 - ((h / 8 + 1) / 2 + h / N)) ≤
        2 ^ ((h / 8 + 1) / 2 + h / N) * syr^[k] v := by
      rw [← hsplit]
      exact hfl.trans (Nat.mul_le_mul_right _ hmono)
    exact Nat.le_of_mul_le_mul_left h1 (by positivity)
  have hY1 : 1 ≤ 2 ^ (h - 1 - ((h / 8 + 1) / 2 + h / N)) := Nat.one_le_two_pow
  have hrY : h / 8 ≤ 2 ^ (h - 1 - ((h / 8 + 1) / 2 + h / N)) := by
    have h1 : h / 8 ≤ h - 1 - ((h / 8 + 1) / 2 + h / N) := by omega
    exact h1.trans Nat.lt_two_pow_self.le
  have hend := goodBlock_end_lt hupp hgood hY hY1 hrY
  have h8 : (8 : ℕ) ^ (h / 8 / 8) = 2 ^ (3 * (h / 8 / 8)) := by
    rw [show (8 : ℕ) = 2 ^ 3 by norm_num, ← pow_mul]
  have h3 : 3 * (h / 8 / 8) ≤ h + h / N + 1 := by
    have h3a : 3 * (h / 8 / 8) ≤ h := by omega
    exact h3a.trans (by rw [Nat.add_assoc]; exact Nat.le_add_right _ _)
  have hsplit2 : 2 ^ (h + h / N + 1) =
      2 ^ (h + h / N + 1 - 3 * (h / 8 / 8)) * 2 ^ (3 * (h / 8 / 8)) := by
    rw [← pow_add]
    congr 1
    omega
  rw [h8, hsplit2] at hend
  exact Nat.lt_of_mul_lt_mul_right hend

end Reduction

#check @Reduction.two_pow_mul_iterate
#check @Reduction.two_pow_mul_iterate_le
#print axioms Reduction.card_shell_not_goodBlock_le
#print axioms Reduction.goodBlock_drop_le
#check @Reduction.goodBlock_end_lt
#print axioms Reduction.goodBlock_end_lt
#check @Reduction.goodBlock_end
#print axioms Reduction.goodBlock_end
#print axioms Reduction.goodBlock_floor
#print axioms Reduction.goodBlock_drop
#print axioms Reduction.three_pow_mul_le_of_sum_le
#print axioms Reduction.two_pow_mul_iterate_le_of_le_sum
#print axioms Reduction.two_pow_mul_iterate
#print axioms Reduction.three_pow_mul_le
#print axioms Reduction.two_pow_mul_iterate_le

/-! ### The descent: successive block starts -/

namespace Reduction

/-- The index, among `0, ..., r`, of the first least value of `f`. -/
def argminUpTo (f : ℕ → ℕ) : ℕ → ℕ
  | 0 => 0
  | r + 1 => if f (r + 1) < f (argminUpTo f r) then r + 1 else argminUpTo f r

theorem argminUpTo_le (f : ℕ → ℕ) : ∀ r : ℕ, argminUpTo f r ≤ r := by
  intro r
  induction r with
  | zero => simp [argminUpTo]
  | succ r ih =>
    simp only [argminUpTo]
    split_ifs
    · exact le_rfl
    · omega

theorem argminUpTo_min (f : ℕ → ℕ) : ∀ r l : ℕ, l ≤ r → f (argminUpTo f r) ≤ f l := by
  intro r
  induction r with
  | zero =>
    intro l hl
    have h0 : l = 0 := by omega
    rw [h0]
    simp [argminUpTo]
  | succ r ih =>
    intro l hl
    simp only [argminUpTo]
    split_ifs with hlt
    · rcases Nat.lt_or_ge l (r + 1) with h1 | h1
      · exact hlt.le.trans (ih l (by omega))
      · have h2 : l = r + 1 := by omega
        rw [h2]
    · rcases Nat.lt_or_ge l (r + 1) with h1 | h1
      · exact ih l (by omega)
      · have h2 : l = r + 1 := by omega
        rw [h2]
        exact Nat.le_of_not_lt hlt

/-- The positions of the successive block starts on the accelerated orbit of `n`: a block of
`⌊b/8⌋` odd steps from a start of `b` bits ends at the first least value it meets. -/
def blockPos (n : ℕ) : ℕ → ℕ
  | 0 => 0
  | j + 1 => blockPos n j +
      argminUpTo (fun l => syr^[blockPos n j + l] n) (bitLength (syr^[blockPos n j] n) / 8)

/-- The length allowed to block `j`: one eighth of the bit length of its start. -/
def blockLen (n j : ℕ) : ℕ := bitLength (syr^[blockPos n j] n) / 8

theorem blockPos_succ (n j : ℕ) : blockPos n (j + 1) =
    blockPos n j + argminUpTo (fun l => syr^[blockPos n j + l] n) (blockLen n j) := rfl

theorem blockPos_succ_le (n j : ℕ) : blockPos n (j + 1) ≤ blockPos n j + blockLen n j := by
  rw [blockPos_succ]
  exact Nat.add_le_add_left (argminUpTo_le _ _) _

theorem blockPos_le_succ (n j : ℕ) : blockPos n j ≤ blockPos n (j + 1) := by
  rw [blockPos_succ]
  exact Nat.le_add_right _ _

/-- The start of block `j + 1` is at most every value of block `j`. -/
theorem blockStart_le_block (n j : ℕ) {l : ℕ} (hl : l ≤ blockLen n j) :
    syr^[blockPos n (j + 1)] n ≤ syr^[blockPos n j + l] n := by
  rw [blockPos_succ]
  exact argminUpTo_min (fun l => syr^[blockPos n j + l] n) (blockLen n j) l hl

/-- Every block start is a minimum of its whole history. -/
theorem blockStart_le_history (n : ℕ) :
    ∀ j k : ℕ, k ≤ blockPos n j → syr^[blockPos n j] n ≤ syr^[k] n := by
  intro j
  induction j with
  | zero =>
    intro k hk
    have h0 : k = 0 := by simpa [blockPos] using hk
    rw [h0]
    simp [blockPos]
  | succ j ih =>
    intro k hk
    rcases Nat.lt_or_ge k (blockPos n j) with h1 | h1
    · have h0 := blockStart_le_block n j (l := 0) (Nat.zero_le _)
      rw [Nat.add_zero] at h0
      exact h0.trans (ih k h1.le)
    · obtain ⟨l, rfl⟩ : ∃ l, k = blockPos n j + l := ⟨k - blockPos n j, by omega⟩
      have hl : l ≤ blockLen n j := by
        have h2 := blockPos_succ_le n j
        omega
      exact blockStart_le_block n j hl

/-- An odd number lies in the shell of its bit length. -/
theorem mem_shell_bitLength {y : ℕ} (hy : ¬ 2 ∣ y) : y ∈ shell (bitLength y) := by
  have hy0 : y ≠ 0 := by
    rintro rfl
    exact hy (dvd_zero 2)
  unfold shell bitLength
  rw [Finset.mem_filter, Finset.mem_Ico, Nat.add_sub_cancel]
  exact ⟨⟨Nat.pow_log_le_self 2 hy0, Nat.lt_pow_succ_log_self (by norm_num) y⟩, hy⟩

/-- A number below `2^m` has at most `m` bits. -/
theorem bitLength_le_of_lt {y m : ℕ} (hm : 1 ≤ m) (h : y < 2 ^ m) : bitLength y ≤ m := by
  unfold bitLength
  by_cases hy0 : y = 0
  · rw [hy0, Nat.log_zero_right]
    omega
  · have hlog : Nat.log 2 y < m := Nat.log_lt_of_lt_pow hy0 h
    omega

/-- The start of block `j + 1` is at most the end of block `j`. -/
theorem blockStart_le_end (n j : ℕ) :
    syr^[blockPos n (j + 1)] n ≤ syr^[blockLen n j] (syr^[blockPos n j] n) := by
  have h := blockStart_le_block n j (l := blockLen n j) le_rfl
  have e : syr^[blockPos n j + blockLen n j] n =
      syr^[blockLen n j] (syr^[blockPos n j] n) := by
    rw [Nat.add_comm (blockPos n j) (blockLen n j), Function.iterate_add_apply]
  rwa [e] at h

/-- A good block loses bits: if the start of block `j` is good on its shell of `h ≥ 8` bits,
the next start has at most `h + h/N + 1 - 3 ⌊h/64⌋` bits. -/
theorem bitLength_blockStart_succ_le {N n j : ℕ} (hN : 4 ≤ N) (hn : ¬ 2 ∣ n)
    (hh : 8 ≤ bitLength (syr^[blockPos n j] n))
    (hgood : GoodBlock N (bitLength (syr^[blockPos n j] n)) (syr^[blockPos n j] n)) :
    bitLength (syr^[blockPos n (j + 1)] n) ≤
      bitLength (syr^[blockPos n j] n) + bitLength (syr^[blockPos n j] n) / N + 1 -
        3 * (bitLength (syr^[blockPos n j] n) / 8 / 8) := by
  have hodd : ¬ 2 ∣ syr^[blockPos n j] n := not_two_dvd_iterate_syr hn _
  have hmem := mem_shell_bitLength hodd
  have hend := goodBlock_end hN hh hmem hgood
  have hle := blockStart_le_end n j
  have hlt : syr^[blockPos n (j + 1)] n <
      2 ^ (bitLength (syr^[blockPos n j] n) + bitLength (syr^[blockPos n j] n) / N + 1 -
        3 * (bitLength (syr^[blockPos n j] n) / 8 / 8)) := lt_of_le_of_lt hle hend
  refine bitLength_le_of_lt ?_ hlt
  have h3 : 3 * (bitLength (syr^[blockPos n j] n) / 8 / 8) ≤
      bitLength (syr^[blockPos n j] n) := by omega
  have h4 : bitLength (syr^[blockPos n j] n) ≤
      bitLength (syr^[blockPos n j] n) + bitLength (syr^[blockPos n j] n) / N :=
    Nat.le_add_right _ _
  omega

end Reduction

#print axioms Reduction.blockStart_le_history
#check @Reduction.bitLength_blockStart_succ_le
#print axioms Reduction.bitLength_blockStart_succ_le

/-! ### The descent: good paths, the sum of the entering bit lengths, the clock -/

namespace Reduction

/-- The start of block `j` on the accelerated orbit of `n`. -/
def blockStart (n j : ℕ) : ℕ := syr^[blockPos n j] n

/-- The bit length of the start of block `j`. -/
def blockBits (n j : ℕ) : ℕ := bitLength (blockStart n j)

theorem blockLen_eq (n j : ℕ) : blockLen n j = blockBits n j / 8 := rfl

theorem blockStart_succ_le (n j : ℕ) : blockStart n (j + 1) ≤ blockStart n j := by
  have h0 := blockStart_le_block n j (l := 0) (Nat.zero_le _)
  rw [Nat.add_zero] at h0
  exact h0

theorem blockStart_add_le (n i : ℕ) : ∀ d : ℕ, blockStart n (i + d) ≤ blockStart n i := by
  intro d
  induction d with
  | zero => exact le_rfl
  | succ d ih => exact (blockStart_succ_le n (i + d)).trans ih

theorem bitLength_mono {a b : ℕ} (h : a ≤ b) : bitLength a ≤ bitLength b := by
  unfold bitLength
  exact Nat.add_le_add_right (Nat.log_mono_right h) 1

theorem lt_two_pow_bitLength (y : ℕ) : y < 2 ^ bitLength y := by
  unfold bitLength
  exact Nat.lt_pow_succ_log_self (by norm_num) y

/-- The bit lengths of the block starts do not increase. -/
theorem blockBits_antitone (n : ℕ) {i j : ℕ} (hij : i ≤ j) : blockBits n j ≤ blockBits n i := by
  obtain ⟨d, rfl⟩ := Nat.exists_eq_add_of_le hij
  exact bitLength_mono (blockStart_add_le n i d)

theorem blockStart_ne_zero {n : ℕ} (hn : ¬ 2 ∣ n) (j : ℕ) : blockStart n j ≠ 0 := by
  have hodd : ¬ 2 ∣ blockStart n j := not_two_dvd_iterate_syr hn _
  intro h0
  rw [h0] at hodd
  exact hodd (dvd_zero 2)

/-- The path of `n` is good down to `T` bits: every block that starts above `T` bits is good. -/
def GoodPath (N T n : ℕ) : Prop :=
  ∀ j : ℕ, T < blockBits n j → GoodBlock N (blockBits n j) (blockStart n j)

/-- A good block of at least 64 bits loses at least one part in 128 of its bits. -/
theorem blockBits_succ_le {N n j : ℕ} (hN : 64 ≤ N) (hn : ¬ 2 ∣ n) (hh : 64 ≤ blockBits n j)
    (hgood : GoodBlock N (blockBits n j) (blockStart n j)) :
    blockBits n j + 128 * blockBits n (j + 1) ≤ 128 * blockBits n j := by
  have hh8 : 8 ≤ bitLength (syr^[blockPos n j] n) := le_trans (by norm_num) hh
  have h1 : blockBits n (j + 1) ≤
      blockBits n j + blockBits n j / N + 1 - 3 * (blockBits n j / 8 / 8) :=
    bitLength_blockStart_succ_le (N := N) (n := n) (j := j) (le_trans (by norm_num) hN) hn hh8
      hgood
  obtain ⟨t, ht⟩ : ∃ t, blockBits n j / N = t := ⟨_, rfl⟩
  have hq : t ≤ blockBits n j / 64 := by
    rw [← ht]
    exact Nat.div_le_div_left hN (by norm_num)
  rw [ht] at h1
  omega

/-- The sum of the entering bit lengths of a good path is at most 128 times the first. -/
theorem sum_blockBits_le {N T n : ℕ} (hN : 64 ≤ N) (hT : 64 ≤ T) (hn : ¬ 2 ∣ n)
    (hgood : GoodPath N T n) :
    ∀ J : ℕ, (∀ j < J, T < blockBits n j) →
      ∑ j ∈ Finset.range J, blockBits n j + 128 * blockBits n J ≤ 128 * blockBits n 0 := by
  intro J
  induction J with
  | zero =>
    intro _
    simp
  | succ J ih =>
    intro hJ
    have hprev := ih fun j hj => hJ j (by omega)
    have hTJ : T < blockBits n J := hJ J (by omega)
    have hstep := blockBits_succ_le hN hn (by omega) (hgood J hTJ)
    rw [Finset.sum_range_succ]
    omega

/-- On a good path every block above `T` bits loses a bit. -/
theorem blockBits_add_le {N T n : ℕ} (hN : 64 ≤ N) (hT : 64 ≤ T) (hn : ¬ 2 ∣ n)
    (hgood : GoodPath N T n) :
    ∀ J : ℕ, (∀ j < J, T < blockBits n j) → blockBits n J + J ≤ blockBits n 0 := by
  intro J
  induction J with
  | zero =>
    intro _
    exact le_rfl
  | succ J ih =>
    intro hJ
    have hprev := ih fun j hj => hJ j (by omega)
    have hTJ : T < blockBits n J := hJ J (by omega)
    have hstep := blockBits_succ_le hN hn (by omega) (hgood J hTJ)
    omega

/-- A good path reaches a block start of at most `T` bits. -/
theorem exists_blockBits_le {N T n : ℕ} (hN : 64 ≤ N) (hT : 64 ≤ T) (hn : ¬ 2 ∣ n)
    (hgood : GoodPath N T n) : ∃ J : ℕ, blockBits n J ≤ T := by
  by_contra hcon
  have hall : ∀ j : ℕ, T < blockBits n j := fun j => Nat.lt_of_not_le fun h => hcon ⟨j, h⟩
  have h := blockBits_add_le hN hT hn hgood (blockBits n 0 + 1) fun j _ => hall j
  omega

open Classical in
/-- The index of the first block start of at most `T` bits (`0` if there is none). -/
noncomputable def stopIndex (T n : ℕ) : ℕ :=
  if h : ∃ J : ℕ, blockBits n J ≤ T then Nat.find h else 0

theorem stopIndex_spec {T n : ℕ} (hex : ∃ J : ℕ, blockBits n J ≤ T) :
    blockBits n (stopIndex T n) ≤ T ∧ ∀ j < stopIndex T n, T < blockBits n j := by
  unfold stopIndex
  rw [dite_eq_left hex]
  exact ⟨Nat.find_spec hex, fun j hj => Nat.lt_of_not_le (Nat.find_min hex hj)⟩

/-- The position of a block start is at most one eighth of the sum of the entering bit
lengths. -/
theorem eight_mul_blockPos_le (n : ℕ) :
    ∀ J : ℕ, 8 * blockPos n J ≤ ∑ j ∈ Finset.range J, blockBits n j := by
  intro J
  induction J with
  | zero => simp [blockPos]
  | succ J ih =>
    have h1 := blockPos_succ_le n J
    rw [blockLen_eq] at h1
    rw [Finset.sum_range_succ]
    omega

theorem expo_add (y a k : ℕ) : expo y (a + k) = expo (syr^[a] y) k := by
  unfold expo
  rw [Nat.add_comm a k, Function.iterate_add_apply]

theorem expoSum_add (y a b : ℕ) :
    expoSum y (a + b) = expoSum y a + expoSum (syr^[a] y) b := by
  unfold expoSum
  rw [Finset.sum_range_add]
  congr 1
  exact Finset.sum_congr rfl fun k _ => expo_add y a k

theorem word_add (y a b : ℕ) : word (a + b) y = word a y ++ word b (syr^[a] y) := by
  unfold word
  rw [List.range_add, List.map_append, List.map_map]
  congr 1
  exact List.map_congr_left fun k _ => expo_add y a k

theorem gaps_append (es fs : List ℕ) : gaps (es ++ fs) = gaps es + gaps fs := by
  unfold gaps
  rw [List.countP_append]

/-- The sum of the tolerances of the first `J` blocks. -/
def tolSum (N n J : ℕ) : ℕ := ∑ j ∈ Finset.range J, blockBits n j / N

theorem mul_tolSum_le (N n J : ℕ) :
    N * tolSum N n J ≤ ∑ j ∈ Finset.range J, blockBits n j := by
  unfold tolSum
  rw [Finset.mul_sum]
  exact Finset.sum_le_sum fun j _ => Nat.mul_div_le _ _

/-- Along a good path, at every prefix up to the start of block `J`: the sum of the exponents
is within the sum of the tolerances of twice the length, and twice the number of gaps is within
twice that sum of the length. -/
theorem path_bounds {N T n : ℕ} (hgood : GoodPath N T n) :
    ∀ J : ℕ, (∀ j < J, T < blockBits n j) → ∀ l ≤ blockPos n J,
      expoSum n l ≤ 2 * l + tolSum N n J ∧ 2 * l ≤ expoSum n l + tolSum N n J ∧
        2 * gaps (word l n) ≤ l + 2 * tolSum N n J ∧
        l ≤ 2 * gaps (word l n) + 2 * tolSum N n J := by
  intro J
  induction J with
  | zero =>
    intro _ l hl
    have h0 : l = 0 := by simpa [blockPos] using hl
    subst h0
    simp [expoSum, word, gaps, tolSum]
  | succ J ih =>
    intro hJ l hl
    have hprev := ih fun j hj => hJ j (by omega)
    obtain ⟨t, ht⟩ : ∃ t, blockBits n J / N = t := ⟨_, rfl⟩
    have htol : tolSum N n (J + 1) = tolSum N n J + t := by
      unfold tolSum
      rw [Finset.sum_range_succ, ht]
    rcases Nat.lt_or_ge (blockPos n J) l with h1 | h1
    · obtain ⟨l', rfl⟩ : ∃ l', l = blockPos n J + l' := ⟨l - blockPos n J, by omega⟩
      have hl' : l' ≤ blockBits n J / 8 := by
        have h2 := blockPos_succ_le n J
        rw [blockLen_eq] at h2
        omega
      obtain ⟨ha, hb, hc, hd⟩ := hprev (blockPos n J) le_rfl
      have hg : (word l' (syr^[blockPos n J] n)).sum < 2 * l' + blockBits n J / N ∧
          2 * l' < (word l' (syr^[blockPos n J] n)).sum + blockBits n J / N ∧
          2 * gaps (word l' (syr^[blockPos n J] n)) < l' + 2 * (blockBits n J / N) ∧
          l' < 2 * gaps (word l' (syr^[blockPos n J] n)) + 2 * (blockBits n J / N) :=
        hgood J (hJ J (by omega)) l' (Finset.mem_range.mpr (by omega))
      rw [ht] at hg
      obtain ⟨ga, gb, gc, gd⟩ := hg
      have es : expoSum n (blockPos n J + l') =
          expoSum n (blockPos n J) + (word l' (syr^[blockPos n J] n)).sum := by
        rw [expoSum_add, expoSum_eq_sum_word (syr^[blockPos n J] n) l']
      have eg : gaps (word (blockPos n J + l') n) =
          gaps (word (blockPos n J) n) + gaps (word l' (syr^[blockPos n J] n)) := by
        rw [word_add, gaps_append]
      rw [htol, es, eg]
      omega
    · obtain ⟨ha, hb, hc, hd⟩ := hprev l h1
      rw [htol]
      omega

/-- A good block of at least 64 bits ends above `2^(h/2)`. -/
theorem two_pow_half_le_blockStart_succ {N n J : ℕ} (hN : 64 ≤ N) (hn : ¬ 2 ∣ n)
    (hh : 64 ≤ blockBits n J) (hgood : GoodBlock N (blockBits n J) (blockStart n J)) :
    2 ^ (blockBits n J / 2) ≤ blockStart n (J + 1) := by
  have hv0 := blockStart_ne_zero hn J
  have hlow : 2 ^ (blockBits n J - 1) ≤ blockStart n J := by
    unfold blockBits bitLength
    rw [Nat.add_sub_cancel]
    exact Nat.pow_log_le_self 2 hv0
  obtain ⟨m, hm, hpos⟩ :
      ∃ m, m ≤ blockBits n J / 8 ∧ blockPos n (J + 1) = blockPos n J + m :=
    ⟨argminUpTo (fun l => syr^[blockPos n J + l] n) (blockLen n J), argminUpTo_le _ _,
      blockPos_succ n J⟩
  have hfl := goodBlock_floor hlow hgood (l := m) (Finset.mem_range.mpr (by omega))
  have hval : syr^[m] (blockStart n J) = blockStart n (J + 1) := by
    unfold blockStart
    rw [hpos, Nat.add_comm (blockPos n J) m, Function.iterate_add_apply]
  rw [hval] at hfl
  obtain ⟨t, ht⟩ : ∃ t, blockBits n J / N = t := ⟨_, rfl⟩
  have hq : t ≤ blockBits n J / 64 := by
    rw [← ht]
    exact Nat.div_le_div_left hN (by norm_num)
  rw [ht] at hfl
  have hE : (m + 1) / 2 + t + blockBits n J / 2 ≤ blockBits n J - 1 := by omega
  have h2 : 2 ^ ((m + 1) / 2 + t) * 2 ^ (blockBits n J / 2) ≤
      2 ^ ((m + 1) / 2 + t) * blockStart n (J + 1) := by
    rw [← pow_add]
    exact (Nat.pow_le_pow_right (by norm_num) hE).trans hfl
  exact Nat.le_of_mul_le_mul_left h2 (by positivity)

/-- The clock of a good path, from below: `3^p n ≤ 2^(2p + E) y_p` at the start of block `J`,
where `p` is its position and `E` the sum of the tolerances. -/
theorem path_clock_lower {N T n : ℕ} (hgood : GoodPath N T n) {J : ℕ}
    (hJ : ∀ j < J, T < blockBits n j) :
    3 ^ blockPos n J * n ≤ 2 ^ (2 * blockPos n J + tolSum N n J) * blockStart n J := by
  obtain ⟨ha, _, _, _⟩ := path_bounds hgood J hJ (blockPos n J) le_rfl
  exact three_pow_mul_le_of_sum_le ha

/-- The clock of a good path, from above: `2 * 4^p y_p ≤ 3^(p+1) 2^E n` at the start of block
`J`, when the position `p` is at most the value `y_p`. -/
theorem path_clock_upper {N T n : ℕ} (hn : ¬ 2 ∣ n) (hgood : GoodPath N T n) {J : ℕ}
    (hJ : ∀ j < J, T < blockBits n j) (hp : blockPos n J ≤ blockStart n J) :
    2 * 4 ^ blockPos n J * blockStart n J ≤ 3 ^ (blockPos n J + 1) * 2 ^ tolSum N n J * n := by
  obtain ⟨_, hb, _, _⟩ := path_bounds hgood J hJ (blockPos n J) le_rfl
  have hY : ∀ k < blockPos n J, blockStart n J ≤ syr^[k] n :=
    fun k hk => blockStart_le_history n J k hk.le
  have hY1 : 1 ≤ blockStart n J := Nat.one_le_iff_ne_zero.mpr (blockStart_ne_zero hn J)
  have h1 : 2 ^ expoSum n (blockPos n J) * blockStart n J * blockStart n J ^ blockPos n J ≤
      n * (3 * blockStart n J + 1) ^ blockPos n J :=
    two_pow_mul_iterate_le n (blockStart n J) (blockPos n J) hY
  have hp2 := two_mul_succ_pow_le hY1 hp
  have hpow : 4 ^ blockPos n J ≤ 2 ^ tolSum N n J * 2 ^ expoSum n (blockPos n J) := by
    rw [← pow_add, show (4 : ℕ) = 2 ^ 2 by norm_num, ← pow_mul]
    exact Nat.pow_le_pow_right (by norm_num) (by omega)
  have h2 : 2 * 4 ^ blockPos n J * blockStart n J * blockStart n J ^ blockPos n J ≤
      3 ^ (blockPos n J + 1) * 2 ^ tolSum N n J * n * blockStart n J ^ blockPos n J := by
    calc 2 * 4 ^ blockPos n J * blockStart n J * blockStart n J ^ blockPos n J
        ≤ 2 * (2 ^ tolSum N n J * 2 ^ expoSum n (blockPos n J)) * blockStart n J *
            blockStart n J ^ blockPos n J :=
          Nat.mul_le_mul_right _ (Nat.mul_le_mul_right _ (Nat.mul_le_mul_left _ hpow))
      _ = 2 * 2 ^ tolSum N n J * (2 ^ expoSum n (blockPos n J) * blockStart n J *
            blockStart n J ^ blockPos n J) := by ring
      _ ≤ 2 * 2 ^ tolSum N n J * (n * (3 * blockStart n J + 1) ^ blockPos n J) :=
          Nat.mul_le_mul_left _ h1
      _ = 2 ^ tolSum N n J * n * (2 * (3 * blockStart n J + 1) ^ blockPos n J) := by ring
      _ ≤ 2 ^ tolSum N n J * n * (3 * (3 * blockStart n J) ^ blockPos n J) :=
          Nat.mul_le_mul_left _ hp2
      _ = 3 ^ (blockPos n J + 1) * 2 ^ tolSum N n J * n * blockStart n J ^ blockPos n J := by
          rw [mul_pow, pow_succ]
          ring
  exact Nat.le_of_mul_le_mul_right h2 (pow_pos hY1 _)

/-- The stop of a good path that starts above `T` bits is above `2^(T/2)`. -/
theorem two_pow_half_le_blockStart_stop {N T n : ℕ} (hN : 64 ≤ N) (hT : 64 ≤ T)
    (hn : ¬ 2 ∣ n) (hgood : GoodPath N T n) (hB : T < bitLength n) :
    2 ^ (T / 2) ≤ blockStart n (stopIndex T n) := by
  obtain ⟨hle, hlt⟩ := stopIndex_spec (exists_blockBits_le hN hT hn hgood)
  obtain ⟨J', hJ'⟩ : ∃ J', stopIndex T n = J' + 1 := by
    refine Nat.exists_eq_succ_of_ne_zero ?_
    intro h0
    rw [h0] at hle
    have h00 : blockBits n 0 = bitLength n := rfl
    omega
  rw [hJ'] at hlt ⊢
  have hTJ := hlt J' (by omega)
  have h1 := two_pow_half_le_blockStart_succ hN hn (by omega) (hgood J' hTJ)
  exact (Nat.pow_le_pow_right (by norm_num) (by omega)).trans h1

/-- The descent of a good path, in one statement. With `J` the index of the first block start
of at most `T` bits and `p` its position: that start has at most `T` bits; the entering bit
lengths sum to at most 128 times the bit length of `n`; `8 p` and `N` times the sum of the
tolerances are at most that sum; and the start is at most every earlier odd term. -/
theorem goodPath_descent {N T n : ℕ} (hN : 64 ≤ N) (hT : 64 ≤ T) (hn : ¬ 2 ∣ n)
    (hgood : GoodPath N T n) :
    blockBits n (stopIndex T n) ≤ T ∧ (∀ j < stopIndex T n, T < blockBits n j) ∧
      ∑ j ∈ Finset.range (stopIndex T n), blockBits n j ≤ 128 * bitLength n ∧
      8 * blockPos n (stopIndex T n) ≤ 128 * bitLength n ∧
      N * tolSum N n (stopIndex T n) ≤ 128 * bitLength n ∧
      ∀ k ≤ blockPos n (stopIndex T n), blockStart n (stopIndex T n) ≤ syr^[k] n := by
  obtain ⟨hle, hlt⟩ := stopIndex_spec (exists_blockBits_le hN hT hn hgood)
  have hsum := sum_blockBits_le hN hT hn hgood (stopIndex T n) hlt
  have h00 : blockBits n 0 = bitLength n := rfl
  rw [h00] at hsum
  have hsum' : ∑ j ∈ Finset.range (stopIndex T n), blockBits n j ≤ 128 * bitLength n := by
    omega
  exact ⟨hle, hlt, hsum', (eight_mul_blockPos_le n _).trans hsum',
    (mul_tolSum_le N n _).trans hsum', fun k hk => blockStart_le_history n _ k hk⟩

end Reduction

#print axioms Reduction.path_bounds
#print axioms Reduction.path_clock_lower
#print axioms Reduction.path_clock_upper
#print axioms Reduction.two_pow_half_le_blockStart_stop
#check @Reduction.goodPath_descent
#print axioms Reduction.goodPath_descent

/-! ### The clock of a good path, with logarithms -/

namespace Reduction

theorem mul_logb_add_lt {p B M : ℕ} (h : 3 ^ p * 2 ^ B < 2 ^ M) :
    (p : ℝ) * Real.logb 2 3 + (B : ℝ) < (M : ℝ) := by
  have hc : (3 : ℝ) ^ p * (2 : ℝ) ^ B < (2 : ℝ) ^ M := by exact_mod_cast h
  have h3 : (3 : ℝ) ^ p ≠ 0 := by positivity
  have h2 : (2 : ℝ) ^ B ≠ 0 := by positivity
  have h1 := Real.logb_lt_logb (b := 2) (by norm_num) (by positivity) hc
  rw [Real.logb_mul h3 h2, Real.logb_pow, Real.logb_pow, Real.logb_pow,
    Real.logb_self_eq_one (by norm_num)] at h1
  linarith

theorem lt_mul_logb_add {M q K : ℕ} (h : 2 ^ M < 3 ^ q * 2 ^ K) :
    (M : ℝ) < (q : ℝ) * Real.logb 2 3 + (K : ℝ) := by
  have hc : (2 : ℝ) ^ M < (3 : ℝ) ^ q * (2 : ℝ) ^ K := by exact_mod_cast h
  have h3 : (3 : ℝ) ^ q ≠ 0 := by positivity
  have h2 : (2 : ℝ) ^ K ≠ 0 := by positivity
  have h1 := Real.logb_lt_logb (b := 2) (by norm_num) (by positivity) hc
  rw [Real.logb_mul h3 h2, Real.logb_pow, Real.logb_pow, Real.logb_pow,
    Real.logb_self_eq_one (by norm_num)] at h1
  linarith

/-- The clock of a good path at a block start of at most `T` bits, with `p` its position, `B`
the bit length of `n` and `E` the sum of the tolerances:
`|(2 - log₂ 3) p - B| < E + T + 1`. -/
theorem path_clock_real {N T n : ℕ} (hn : ¬ 2 ∣ n) (hgood : GoodPath N T n) {J : ℕ}
    (hJ : ∀ j < J, T < blockBits n j) (hstop : blockBits n J ≤ T)
    (hp : blockPos n J ≤ blockStart n J) :
    |(2 - Real.logb 2 3) * (blockPos n J : ℝ) - (bitLength n : ℝ)| <
      (tolSum N n J : ℝ) + (T : ℝ) + 1 := by
  have hn0 : n ≠ 0 := by
    rintro rfl
    exact hn (dvd_zero 2)
  have hlo := path_clock_lower (N := N) hgood hJ
  have hup := path_clock_upper (N := N) hn hgood hJ hp
  have hY1 : 1 ≤ blockStart n J := Nat.one_le_iff_ne_zero.mpr (blockStart_ne_zero hn J)
  have hyT : blockStart n J < 2 ^ T :=
    (lt_two_pow_bitLength _).trans_le (Nat.pow_le_pow_right (by norm_num) hstop)
  have hnB : n < 2 ^ bitLength n := lt_two_pow_bitLength n
  have hBn : 2 ^ bitLength n ≤ 2 * n := by
    unfold bitLength
    rw [pow_succ, Nat.mul_comm]
    exact Nat.mul_le_mul_left 2 (Nat.pow_log_le_self 2 hn0)
  have h1 : 3 ^ blockPos n J * 2 ^ bitLength n <
      2 ^ (2 * blockPos n J + tolSum N n J + T + 1) := by
    calc 3 ^ blockPos n J * 2 ^ bitLength n ≤ 3 ^ blockPos n J * (2 * n) :=
          Nat.mul_le_mul_left _ hBn
      _ = 2 * (3 ^ blockPos n J * n) := by ring
      _ ≤ 2 * (2 ^ (2 * blockPos n J + tolSum N n J) * blockStart n J) :=
          Nat.mul_le_mul_left _ hlo
      _ < 2 * (2 ^ (2 * blockPos n J + tolSum N n J) * 2 ^ T) :=
          (Nat.mul_lt_mul_left (by norm_num)).mpr
            ((Nat.mul_lt_mul_left (by positivity)).mpr hyT)
      _ = 2 ^ (2 * blockPos n J + tolSum N n J + T + 1) := by ring
  have e4 : (4 : ℕ) ^ blockPos n J = 2 ^ (2 * blockPos n J) := by
    rw [pow_mul]
    norm_num
  have h2 : 2 ^ (2 * blockPos n J + 1) <
      3 ^ (blockPos n J + 1) * 2 ^ (tolSum N n J + bitLength n) := by
    calc 2 ^ (2 * blockPos n J + 1) = 2 * 4 ^ blockPos n J * 1 := by
          rw [e4]
          ring
      _ ≤ 2 * 4 ^ blockPos n J * blockStart n J := Nat.mul_le_mul_left _ hY1
      _ ≤ 3 ^ (blockPos n J + 1) * 2 ^ tolSum N n J * n := hup
      _ < 3 ^ (blockPos n J + 1) * 2 ^ tolSum N n J * 2 ^ bitLength n :=
          (Nat.mul_lt_mul_left (by positivity)).mpr hnB
      _ = 3 ^ (blockPos n J + 1) * 2 ^ (tolSum N n J + bitLength n) := by ring
  have r1 := mul_logb_add_lt h1
  have r2 := lt_mul_logb_add h2
  push_cast at r1 r2
  have hL := logb_two_three_lt
  have hT0 : (0 : ℝ) ≤ (T : ℝ) := Nat.cast_nonneg T
  rw [abs_lt]
  constructor
  · linarith
  · linarith

/-- The clock at the stop of a good path that starts above `T` bits, when `16 B ≤ 2^(T/2)`:
`|(2 - log₂ 3) p₀ - B| < E + T + 1`, with `N E ≤ 128 B` by `goodPath_descent`. -/
theorem goodPath_clock {N T n : ℕ} (hN : 64 ≤ N) (hT : 64 ≤ T) (hn : ¬ 2 ∣ n)
    (hgood : GoodPath N T n) (hB : T < bitLength n) (hTB : 16 * bitLength n ≤ 2 ^ (T / 2)) :
    |(2 - Real.logb 2 3) * (blockPos n (stopIndex T n) : ℝ) - (bitLength n : ℝ)| <
      (tolSum N n (stopIndex T n) : ℝ) + (T : ℝ) + 1 := by
  obtain ⟨hle, hlt, _, hpos, _, _⟩ := goodPath_descent hN hT hn hgood
  have hfloor := two_pow_half_le_blockStart_stop hN hT hn hgood hB
  exact path_clock_real hn hgood hlt hle (by omega)

end Reduction

#check @Reduction.path_bounds
#check @Reduction.goodPath_clock
#print axioms Reduction.goodPath_clock

/-! ### The exceptional set: the starts with a failed block -/

namespace Reduction

theorem bitLength_eq_of_mem_shell {B n : ℕ} (hn : n ∈ shell B) : bitLength n = B := by
  obtain ⟨hico, _⟩ := Finset.mem_filter.mp hn
  obtain ⟨hlow, hupp⟩ := Finset.mem_Ico.mp hico
  have hB : 1 ≤ B := by
    by_contra h0
    have hB0 : B = 0 := by omega
    have e1 : (2 : ℕ) ^ (0 - 1) = 1 := by norm_num
    have e2 : (2 : ℕ) ^ 0 = 1 := by norm_num
    rw [hB0, e1] at hlow
    rw [hB0, e2] at hupp
    omega
  have hlog : Nat.log 2 n = B - 1 := by
    refine Nat.log_eq_of_pow_le_of_lt_pow hlow ?_
    rw [Nat.sub_add_cancel hB]
    exact hupp
  unfold bitLength
  omega

/-- The algebra of the enclosure: with `X = 3^i`, `P = v^i`, `C = (3v)^i`, `D = (3v+1)^i` and
`F` the offset of formula (4), `2 v F ≤ n i 3^i`. -/
theorem enclosure_algebra {F n C D v i P X : ℕ} (hC : C = X * P)
    (hA : (X * n + F) * P ≤ n * D) (hB : D * (3 * v - i) ≤ C * (3 * v)) (hi : i ≤ 3 * v)
    (hD : 2 * D ≤ 3 * C) (hP : 0 < P) : 2 * v * F ≤ n * i * X := by
  subst hC
  have b1 : D * (3 * v) ≤ X * P * (3 * v) + D * i := by
    have e : D * (3 * v) = D * (3 * v - i) + D * i := by
      rw [← Nat.mul_add, Nat.sub_add_cancel hi]
    rw [e]
    exact Nat.add_le_add_right hB _
  have p1 := Nat.mul_le_mul_left (6 * v) hA
  have p2 := Nat.mul_le_mul_left (2 * n) b1
  have p3 := Nat.mul_le_mul_left (n * i) hD
  have h3 : 2 * v * F * (3 * P) ≤ n * i * X * (3 * P) := by nlinarith
  exact Nat.le_of_mul_le_mul_right h3 (Nat.mul_pos (by norm_num) hP)

/-- The facts about a start `n` of `B` bits at a block `j` above `T` bits before which every
block above `T` bits is good: the block start `v` has at most `B` bits, its position `i` is at
most `16 B`, the exponent sum `s` before it is at most `34 B`, and `n` lies in the integer
window `[2^s v / 3^i - 16 B 2^(B - h), 2^s v / 3^i]`. -/
theorem fail_facts {N T B n j : ℕ} (hN : 64 ≤ N) (hT : 64 ≤ T) (hTB : 16 * B ≤ 2 ^ T)
    (hn : n ∈ shell B) (hjT : T < blockBits n j)
    (hmin : ∀ k < j, T < blockBits n k → GoodBlock N (blockBits n k) (blockStart n k)) :
    blockBits n j ≤ B ∧ blockPos n j ≤ 16 * B ∧ expoSum n (blockPos n j) ≤ 34 * B ∧
      n ≤ 2 ^ expoSum n (blockPos n j) * blockStart n j / 3 ^ blockPos n j ∧
      2 ^ expoSum n (blockPos n j) * blockStart n j / 3 ^ blockPos n j - n ≤
        16 * B * 2 ^ (B - blockBits n j) := by
  have hB := bitLength_eq_of_mem_shell hn
  have hodd : ¬ 2 ∣ n := (Finset.mem_filter.mp hn).2
  have hnlt : n < 2 ^ B := (Finset.mem_Ico.mp (Finset.mem_filter.mp hn).1).2
  have h00 : blockBits n 0 = B := hB
  have hgoodk : ∀ k < j, GoodBlock N (blockBits n k) (blockStart n k) := fun k hk =>
    hmin k hk (lt_of_lt_of_le hjT (blockBits_antitone n hk.le))
  have hstrict : ∀ k < j, blockBits n j < blockBits n k := by
    intro k hk
    have hk64 : 64 ≤ blockBits n k := by
      have := blockBits_antitone n hk.le
      omega
    have h1 := blockBits_succ_le hN hodd hk64 (hgoodk k hk)
    have h2 := blockBits_antitone n (show k + 1 ≤ j from hk)
    omega
  have hpath : GoodPath N (blockBits n j) n := by
    intro k hk
    rcases Nat.lt_or_ge k j with h1 | h1
    · exact hgoodk k h1
    · have := blockBits_antitone n h1
      omega
  have hh64 : 64 ≤ blockBits n j := by omega
  have hsum := sum_blockBits_le hN hh64 hodd hpath j hstrict
  rw [h00] at hsum
  have hpos := eight_mul_blockPos_le n j
  have htol := mul_tolSum_le N n j
  obtain ⟨hs, _, _, _⟩ := path_bounds hpath j hstrict (blockPos n j) le_rfl
  have htol2 : 64 * tolSum N n j ≤ N * tolSum N n j := Nat.mul_le_mul_right _ hN
  have hi16 : blockPos n j ≤ 16 * B := by omega
  have hs34 : expoSum n (blockPos n j) ≤ 34 * B := by omega
  have hhist : ∀ k < blockPos n j, blockStart n j ≤ syr^[k] n :=
    fun k hk => blockStart_le_history n j k hk.le
  have hvn : blockStart n j ≤ n := blockStart_le_history n j 0 (Nat.zero_le _)
  have hhB : blockBits n j ≤ B := by
    rw [← hB]
    exact bitLength_mono hvn
  have hv0 := blockStart_ne_zero hodd j
  have hv1 : 1 ≤ blockStart n j := Nat.one_le_iff_ne_zero.mpr hv0
  have hvlow : 2 ^ (blockBits n j - 1) ≤ blockStart n j := by
    unfold blockBits bitLength
    rw [Nat.add_sub_cancel]
    exact Nat.pow_log_le_self 2 hv0
  have hiv : blockPos n j ≤ blockStart n j := by
    have h1 : 2 ^ T ≤ 2 ^ (blockBits n j - 1) :=
      Nat.pow_le_pow_right (by norm_num) (by omega)
    omega
  have hform : 2 ^ expoSum n (blockPos n j) * blockStart n j =
      3 ^ blockPos n j * n + offset n (blockPos n j) := two_pow_mul_iterate n (blockPos n j)
  have hupper : 2 ^ expoSum n (blockPos n j) * blockStart n j * blockStart n j ^ blockPos n j ≤
      n * (3 * blockStart n j + 1) ^ blockPos n j :=
    two_pow_mul_iterate_le n (blockStart n j) (blockPos n j) hhist
  have hA : (3 ^ blockPos n j * n + offset n (blockPos n j)) * blockStart n j ^ blockPos n j ≤
      n * (3 * blockStart n j + 1) ^ blockPos n j := by
    rw [← hform]
    exact hupper
  have hkey : 2 * blockStart n j * offset n (blockPos n j) ≤
      n * blockPos n j * 3 ^ blockPos n j :=
    enclosure_algebra (mul_pow 3 (blockStart n j) (blockPos n j)) hA
      (succ_pow_mul_sub_le (blockStart n j) (blockPos n j) hiv) (by omega)
      (two_mul_succ_pow_le hv1 hiv) (pow_pos hv1 _)
  have h3pos : 0 < 3 ^ blockPos n j := by positivity
  have hdiv : 2 ^ expoSum n (blockPos n j) * blockStart n j / 3 ^ blockPos n j =
      n + offset n (blockPos n j) / 3 ^ blockPos n j := by
    rw [hform]
    exact Nat.mul_add_div h3pos _ _
  refine ⟨hhB, hi16, hs34, ?_, ?_⟩
  · rw [hdiv]
    exact Nat.le_add_right _ _
  · rw [hdiv, Nat.add_sub_cancel_left]
    have hd : 3 ^ blockPos n j * (offset n (blockPos n j) / 3 ^ blockPos n j) ≤
        offset n (blockPos n j) := Nat.mul_div_le _ _
    have h1 : 2 * blockStart n j * (offset n (blockPos n j) / 3 ^ blockPos n j) *
        3 ^ blockPos n j ≤ n * blockPos n j * 3 ^ blockPos n j := by
      calc 2 * blockStart n j * (offset n (blockPos n j) / 3 ^ blockPos n j) *
            3 ^ blockPos n j
          = 2 * blockStart n j *
              (3 ^ blockPos n j * (offset n (blockPos n j) / 3 ^ blockPos n j)) := by ring
        _ ≤ 2 * blockStart n j * offset n (blockPos n j) := Nat.mul_le_mul_left _ hd
        _ ≤ n * blockPos n j * 3 ^ blockPos n j := hkey
    have h2 : 2 * blockStart n j * (offset n (blockPos n j) / 3 ^ blockPos n j) ≤
        n * blockPos n j := Nat.le_of_mul_le_mul_right h1 h3pos
    have h2h : 2 ^ blockBits n j ≤ 2 * blockStart n j := by
      have e : 2 ^ blockBits n j = 2 * 2 ^ (blockBits n j - 1) := by
        rw [← pow_succ', Nat.sub_add_cancel (by omega)]
      rw [e]
      exact Nat.mul_le_mul_left 2 hvlow
    have e2 : 2 ^ B = 2 ^ (B - blockBits n j) * 2 ^ blockBits n j := by
      rw [← pow_add, Nat.sub_add_cancel hhB]
    have h3 : offset n (blockPos n j) / 3 ^ blockPos n j * 2 ^ blockBits n j ≤
        16 * B * 2 ^ (B - blockBits n j) * 2 ^ blockBits n j := by
      calc offset n (blockPos n j) / 3 ^ blockPos n j * 2 ^ blockBits n j
          ≤ offset n (blockPos n j) / 3 ^ blockPos n j * (2 * blockStart n j) :=
            Nat.mul_le_mul_left _ h2h
        _ = 2 * blockStart n j * (offset n (blockPos n j) / 3 ^ blockPos n j) := by ring
        _ ≤ n * blockPos n j := h2
        _ ≤ 2 ^ B * (16 * B) := Nat.mul_le_mul hnlt.le hi16
        _ = 16 * B * 2 ^ (B - blockBits n j) * 2 ^ blockBits n j := by
            rw [e2]
            ring
    exact Nat.le_of_mul_le_mul_right h3 (by positivity)

/-- The starts of the shell that are not good on their block. -/
def badStarts (N h : ℕ) : Finset ℕ := (shell h).filter fun y => ¬ GoodBlock N h y

open Classical in
/-- The index of the first failed block above `T` bits (`0` if there is none). -/
noncomputable def failIndex (N T n : ℕ) : ℕ :=
  if h : ∃ j : ℕ, T < blockBits n j ∧ ¬ GoodBlock N (blockBits n j) (blockStart n j) then
    Nat.find h
  else 0

theorem failIndex_spec {N T n : ℕ} (hbad : ¬ GoodPath N T n) :
    T < blockBits n (failIndex N T n) ∧
      ¬ GoodBlock N (blockBits n (failIndex N T n)) (blockStart n (failIndex N T n)) ∧
      ∀ k < failIndex N T n, T < blockBits n k →
        GoodBlock N (blockBits n k) (blockStart n k) := by
  have hex : ∃ j : ℕ, T < blockBits n j ∧
      ¬ GoodBlock N (blockBits n j) (blockStart n j) := by
    by_contra hcon
    apply hbad
    intro j hj
    by_contra hg
    exact hcon ⟨j, hj, hg⟩
  unfold failIndex
  rw [dite_eq_left hex]
  refine ⟨(Nat.find_spec hex).1, (Nat.find_spec hex).2, fun k hk hkT => ?_⟩
  by_contra hg
  exact Nat.find_min hex hk ⟨hkT, hg⟩

open Classical in
/-- The starts of `B` bits whose path is not good down to `T` bits. -/
noncomputable def badPaths (N T B : ℕ) : Finset ℕ :=
  (shell B).filter fun n => ¬ GoodPath N T n

open Classical in
theorem mem_badPaths {N T B n : ℕ} :
    n ∈ badPaths N T B ↔ n ∈ shell B ∧ ¬ GoodPath N T n := by
  unfold badPaths
  exact Finset.mem_filter

/-- The code of a start with a failed block: the start `v` of the first failed block, its
position `i`, the sum `s` of the exponents before it, and the distance of `n` below
`2^s v / 3^i`. -/
noncomputable def failCode (N T n : ℕ) : ℕ × ℕ × ℕ × ℕ :=
  (blockStart n (failIndex N T n), blockPos n (failIndex N T n),
    expoSum n (blockPos n (failIndex N T n)),
    2 ^ expoSum n (blockPos n (failIndex N T n)) * blockStart n (failIndex N T n) /
      3 ^ blockPos n (failIndex N T n) - n)

/-- The starts of `B` bits whose first failed block starts at `h` bits: at most the number of
bad starts of `h` bits, times the number of positions, of exponent sums and of places in the
window. -/
theorem card_badPaths_fiber_le {N T B : ℕ} (hN : 64 ≤ N) (hT : 64 ≤ T)
    (hTB : 16 * B ≤ 2 ^ T) (h : ℕ) :
    ((badPaths N T B).filter fun n => blockBits n (failIndex N T n) = h).card ≤
      (badStarts N h).card *
        ((16 * B + 1) * ((34 * B + 1) * (16 * B * 2 ^ (B - h) + 1))) := by
  have hmaps : ∀ n ∈ (badPaths N T B).filter (fun n => blockBits n (failIndex N T n) = h),
      failCode N T n ∈ (badStarts N h) ×ˢ (Finset.range (16 * B + 1) ×ˢ
        (Finset.range (34 * B + 1) ×ˢ Finset.range (16 * B * 2 ^ (B - h) + 1))) := by
    intro n hn
    obtain ⟨hnb, hbh⟩ := Finset.mem_filter.mp hn
    obtain ⟨hns, hbad⟩ := mem_badPaths.mp hnb
    obtain ⟨hjT, hjbad, hmin⟩ := failIndex_spec hbad
    obtain ⟨_, hi16, hs34, _, hd⟩ := fail_facts hN hT hTB hns hjT hmin
    have hodd : ¬ 2 ∣ n := (Finset.mem_filter.mp hns).2
    have hvs : blockStart n (failIndex N T n) ∈ shell (blockBits n (failIndex N T n)) :=
      mem_shell_bitLength (not_two_dvd_iterate_syr hodd _)
    rw [hbh] at hvs hjbad hd
    unfold failCode
    exact Finset.mem_product.mpr ⟨Finset.mem_filter.mpr ⟨hvs, hjbad⟩, Finset.mem_product.mpr
      ⟨Finset.mem_range.mpr (Nat.lt_succ_of_le hi16), Finset.mem_product.mpr
        ⟨Finset.mem_range.mpr (Nat.lt_succ_of_le hs34),
          Finset.mem_range.mpr (Nat.lt_succ_of_le hd)⟩⟩⟩
  have hinj : Set.InjOn (failCode N T)
      ↑((badPaths N T B).filter fun n => blockBits n (failIndex N T n) = h) := by
    intro n hn n' hn' heq
    obtain ⟨hnb, _⟩ := Finset.mem_filter.mp (Finset.mem_coe.mp hn)
    obtain ⟨hnb', _⟩ := Finset.mem_filter.mp (Finset.mem_coe.mp hn')
    obtain ⟨hns, hbad⟩ := mem_badPaths.mp hnb
    obtain ⟨hns', hbad'⟩ := mem_badPaths.mp hnb'
    obtain ⟨hjT, _, hmin⟩ := failIndex_spec hbad
    obtain ⟨hjT', _, hmin'⟩ := failIndex_spec hbad'
    obtain ⟨_, _, _, hle, _⟩ := fail_facts hN hT hTB hns hjT hmin
    obtain ⟨_, _, _, hle', _⟩ := fail_facts hN hT hTB hns' hjT' hmin'
    simp only [failCode, Prod.mk.injEq] at heq
    obtain ⟨hv, hi, hs, hd⟩ := heq
    rw [hs, hv, hi] at hd hle
    omega
  have hcard := Finset.card_le_card_of_injOn (failCode N T) hmaps hinj
  rw [Finset.card_product, Finset.card_product, Finset.card_product, Finset.card_range,
    Finset.card_range, Finset.card_range] at hcard
  exact hcard

/-- The number of starts of `B` bits whose path is not good down to `T` bits: a sum over the
bit lengths `h` of the first failed block. -/
theorem card_badPaths_le {N T B : ℕ} (hN : 64 ≤ N) (hT : 64 ≤ T) (hTB : 16 * B ≤ 2 ^ T) :
    (badPaths N T B).card ≤ ∑ h ∈ Finset.Ioc T B, (badStarts N h).card *
      ((16 * B + 1) * ((34 * B + 1) * (16 * B * 2 ^ (B - h) + 1))) := by
  have hsub : badPaths N T B ⊆ (Finset.Ioc T B).biUnion fun h =>
      (badPaths N T B).filter fun n => blockBits n (failIndex N T n) = h := by
    intro n hn
    obtain ⟨hns, hbad⟩ := mem_badPaths.mp hn
    obtain ⟨hjT, _, hmin⟩ := failIndex_spec hbad
    obtain ⟨hhB, _⟩ := fail_facts hN hT hTB hns hjT hmin
    exact Finset.mem_biUnion.mpr ⟨blockBits n (failIndex N T n),
      Finset.mem_Ioc.mpr ⟨hjT, hhB⟩, Finset.mem_filter.mpr ⟨hn, rfl⟩⟩
  exact (Finset.card_le_card hsub).trans (Finset.card_biUnion_le.trans
    (Finset.sum_le_sum fun h _ => card_badPaths_fiber_le hN hT hTB h))

end Reduction

#print axioms Reduction.fail_facts
#check @Reduction.card_badPaths_le
#print axioms Reduction.card_badPaths_le

/-! ### The exceptional set: the decay of the count -/

namespace Reduction

theorem pow_div_pow_le {w : ℝ} (hw : 1 ≤ w) {p q r s : ℕ} (h : p + s ≤ r + q) :
    w ^ p / w ^ q ≤ w ^ r / w ^ s := by
  have hw0 : 0 < w := lt_of_lt_of_le one_pos hw
  rw [div_le_div_iff₀ (pow_pos hw0 q) (pow_pos hw0 s), ← pow_add, ← pow_add]
  exact pow_le_pow_right₀ hw h

/-- For `N ≥ 64` and `8 l ≤ h`: `⌊l / ⌊N/4⌋⌋ + ⌊⌊h/N⌋ / 4⌋ ≤ ⌊h/N⌋ + 1`. -/
theorem quot_bound {N h l : ℕ} (hN : 64 ≤ N) (hl : 8 * l ≤ h) :
    l / (N / 4) + h / N / 4 ≤ h / N + 1 := by
  obtain ⟨m, hm⟩ : ∃ m, N / 4 = m := ⟨_, rfl⟩
  obtain ⟨a, ha⟩ : ∃ a, h / N = a := ⟨_, rfl⟩
  have hm16 : 16 ≤ m := by omega
  have hNm : N ≤ 4 * m + 3 := by omega
  have hlt : h < N * (a + 1) := by
    rw [← ha]
    exact Nat.lt_mul_div_succ h (by omega)
  rw [hm, ha]
  obtain ⟨x, hx⟩ : ∃ x, l / m = x := ⟨_, rfl⟩
  have hxm : x * m ≤ l := by
    rw [← hx]
    exact Nat.div_mul_le_self l m
  rw [hx]
  have h1 : 8 * (x * m) < (4 * m + 3) * (a + 1) := by
    calc 8 * (x * m) ≤ 8 * l := Nat.mul_le_mul_left 8 hxm
      _ ≤ h := hl
      _ < N * (a + 1) := hlt
      _ ≤ (4 * m + 3) * (a + 1) := Nat.mul_le_mul_right _ hNm
  have h2 : 128 * x < 67 * (a + 1) := by
    by_contra hcon
    have h3 : 67 * (a + 1) ≤ 128 * x := Nat.le_of_not_lt hcon
    have h4 := Nat.mul_le_mul_right m h3
    have h5 := Nat.mul_le_mul_right (a + 1) hm16
    nlinarith
  omega

/-- The bad starts of `h` bits: at most `(h/8 + 1) 2^(h-2) 7 w^2 / w^⌊⌊h/N⌋/4⌋` of them, with
`w = 1 + 1/N`. -/
theorem card_badStarts_le {N h : ℕ} (hN : 64 ≤ N) (hh : 64 ≤ h) :
    ((badStarts N h).card : ℝ) ≤
      ((h / 8 + 1 : ℕ) : ℝ) * (2 ^ (h - 2) *
        (7 * ((1 + 1 / (N : ℝ)) ^ 2 / (1 + 1 / (N : ℝ)) ^ (h / N / 4)))) := by
  have hw : (1 : ℝ) ≤ 1 + 1 / (N : ℝ) := by
    have : (0 : ℝ) ≤ 1 / (N : ℝ) := by positivity
    linarith
  have h0 := card_shell_not_goodBlock_le (N := N) (h := h) (by omega) (by omega)
  have hterm : ∀ l ∈ Finset.range (h / 8 + 1),
      (2 : ℝ) ^ (h - 2) *
        (3 * ((1 + 1 / (N : ℝ)) ^ (l / (N / 4) + 1) / (1 + 1 / (N : ℝ)) ^ (h / N)) +
          2 * ((1 + 1 / (N : ℝ)) ^ (l / (N / 4) + 1) / (1 + 1 / (N : ℝ)) ^ (2 * (h / N)) +
            (1 + 1 / (N : ℝ)) ^ (2 * l + (l / (N / 4) + 1)) /
              (1 + 1 / (N : ℝ)) ^ (h - 2))) ≤
      2 ^ (h - 2) * (7 * ((1 + 1 / (N : ℝ)) ^ 2 / (1 + 1 / (N : ℝ)) ^ (h / N / 4))) := by
    intro l hl
    have hl8 : 8 * l ≤ h := by
      have := Finset.mem_range.mp hl
      omega
    have hq := quot_bound hN hl8
    obtain ⟨x, hx⟩ : ∃ x, l / (N / 4) = x := ⟨_, rfl⟩
    obtain ⟨a, ha⟩ : ∃ a, h / N = a := ⟨_, rfl⟩
    have hxl : x ≤ l := by
      rw [← hx]
      exact Nat.div_le_self _ _
    have ha64 : a ≤ h / 64 := by
      rw [← ha]
      exact Nat.div_le_div_left hN (by norm_num)
    rw [hx, ha] at hq
    rw [hx, ha]
    have b1 := pow_div_pow_le hw (p := x + 1) (q := a) (r := 2) (s := a / 4) (by omega)
    have b2 := pow_div_pow_le hw (p := x + 1) (q := 2 * a) (r := 2) (s := a / 4) (by omega)
    have b3 := pow_div_pow_le hw (p := 2 * l + (x + 1)) (q := h - 2) (r := 2) (s := a / 4)
      (by omega)
    have h2pos : (0 : ℝ) ≤ 2 ^ (h - 2) := by positivity
    refine mul_le_mul_of_nonneg_left ?_ h2pos
    linarith
  refine h0.trans ((Finset.sum_le_sum hterm).trans (le_of_eq ?_))
  rw [Finset.sum_const, Finset.card_range, nsmul_eq_mul]

theorem fiber_real_algebra {c K P R X Y Z : ℝ} (hK0 : 0 ≤ K) (hP : 0 ≤ P) (hR : 0 ≤ R)
    (hX : 0 ≤ X) (hc : c ≤ P * (X * R)) (hK : K ≤ P ^ 3 * Y) (hXY : X * Y ≤ Z) :
    c * K ≤ P ^ 4 * R * Z := by
  have h1 : c * K ≤ P * (X * R) * (P ^ 3 * Y) :=
    mul_le_mul hc hK hK0 (mul_nonneg hP (mul_nonneg hX hR))
  have h2 : P * (X * R) * (P ^ 3 * Y) = P ^ 4 * R * (X * Y) := by ring
  rw [h2] at h1
  exact h1.trans (mul_le_mul_of_nonneg_left hXY (mul_nonneg (pow_nonneg hP 4) hR))

/-- The exceptional set of the descent. For `N ≥ 64`, `T ≥ 64` and `16 B ≤ 2^T`, the starts of
`B` bits whose path is not good down to `T` bits number at most
`(34 B + 1)^5 · 7 w^2 / w^⌊⌊T/N⌋/4⌋ · 2^B`, with `w = 1 + 1/N`. -/
theorem card_badPaths_le_decay {N T B : ℕ} (hN : 64 ≤ N) (hT : 64 ≤ T)
    (hTB : 16 * B ≤ 2 ^ T) :
    ((badPaths N T B).card : ℝ) ≤
      ((34 * B + 1 : ℕ) : ℝ) ^ 5 *
        (7 * ((1 + 1 / (N : ℝ)) ^ 2 / (1 + 1 / (N : ℝ)) ^ (T / N / 4))) * 2 ^ B := by
  have hw : (1 : ℝ) ≤ 1 + 1 / (N : ℝ) := by
    have : (0 : ℝ) ≤ 1 / (N : ℝ) := by positivity
    linarith
  have hcard := card_badPaths_le hN hT hTB
  have hcast : ((badPaths N T B).card : ℝ) ≤ ∑ h ∈ Finset.Ioc T B,
      (((badStarts N h).card : ℝ) *
        (((16 * B + 1) * ((34 * B + 1) * (16 * B * 2 ^ (B - h) + 1)) : ℕ) : ℝ)) := by
    exact_mod_cast hcard
  obtain ⟨R, hRdef⟩ : ∃ R : ℝ,
      R = 7 * ((1 + 1 / (N : ℝ)) ^ 2 / (1 + 1 / (N : ℝ)) ^ (T / N / 4)) := ⟨_, rfl⟩
  obtain ⟨P, hPdef⟩ : ∃ P : ℝ, P = ((34 * B + 1 : ℕ) : ℝ) := ⟨_, rfl⟩
  rw [← hRdef, ← hPdef]
  have hR0 : 0 ≤ R := by
    rw [hRdef]
    positivity
  have hP0 : 0 ≤ P := by
    rw [hPdef]
    exact Nat.cast_nonneg _
  have hterm : ∀ h ∈ Finset.Ioc T B,
      ((badStarts N h).card : ℝ) *
        (((16 * B + 1) * ((34 * B + 1) * (16 * B * 2 ^ (B - h) + 1)) : ℕ) : ℝ) ≤
      P ^ 4 * R * 2 ^ B := by
    intro h hh
    obtain ⟨hTh, hhB⟩ := Finset.mem_Ioc.mp hh
    have c1 := card_badStarts_le hN (h := h) (by omega)
    have c2 : ((h / 8 + 1 : ℕ) : ℝ) ≤ P := by
      rw [hPdef]
      exact_mod_cast (show h / 8 + 1 ≤ 34 * B + 1 by omega)
    have c3 : 7 * ((1 + 1 / (N : ℝ)) ^ 2 / (1 + 1 / (N : ℝ)) ^ (h / N / 4)) ≤ R := by
      rw [hRdef]
      have hexp : T / N / 4 ≤ h / N / 4 :=
        Nat.div_le_div_right (Nat.div_le_div_right hTh.le)
      have h3 := pow_div_pow_le hw (p := 2) (q := h / N / 4) (r := 2) (s := T / N / 4)
        (by omega)
      linarith
    have c4 : (16 * B + 1) * ((34 * B + 1) * (16 * B * 2 ^ (B - h) + 1)) ≤
        (34 * B + 1) ^ 3 * 2 ^ (B - h) := by
      have hX : 1 ≤ 2 ^ (B - h) := Nat.one_le_two_pow
      have h1 : 16 * B * 2 ^ (B - h) + 1 ≤ (34 * B + 1) * 2 ^ (B - h) := by nlinarith
      calc (16 * B + 1) * ((34 * B + 1) * (16 * B * 2 ^ (B - h) + 1))
          ≤ (34 * B + 1) * ((34 * B + 1) * ((34 * B + 1) * 2 ^ (B - h))) :=
            Nat.mul_le_mul (by omega) (Nat.mul_le_mul_left _ h1)
        _ = (34 * B + 1) ^ 3 * 2 ^ (B - h) := by ring
    have c4' : (((16 * B + 1) * ((34 * B + 1) * (16 * B * 2 ^ (B - h) + 1)) : ℕ) : ℝ) ≤
        P ^ 3 * 2 ^ (B - h) := by
      rw [hPdef]
      exact_mod_cast c4
    have c5 : (2 : ℝ) ^ (h - 2) * 2 ^ (B - h) ≤ 2 ^ B := by
      rw [← pow_add]
      exact pow_le_pow_right₀ (by norm_num) (by omega)
    have h2a : (0 : ℝ) ≤ 2 ^ (h - 2) := by positivity
    have hK0 : (0 : ℝ) ≤
        (((16 * B + 1) * ((34 * B + 1) * (16 * B * 2 ^ (B - h) + 1)) : ℕ) : ℝ) :=
      Nat.cast_nonneg _
    have hnn : (0 : ℝ) ≤ 2 ^ (h - 2) *
        (7 * ((1 + 1 / (N : ℝ)) ^ 2 / (1 + 1 / (N : ℝ)) ^ (h / N / 4))) := by positivity
    have d1 : ((badStarts N h).card : ℝ) ≤ P * (2 ^ (h - 2) * R) :=
      c1.trans (mul_le_mul c2 (mul_le_mul_of_nonneg_left c3 h2a) hnn hP0)
    exact fiber_real_algebra hK0 hP0 hR0 h2a d1 c4' c5
  refine hcast.trans ((Finset.sum_le_sum hterm).trans ?_)
  rw [Finset.sum_const, Nat.card_Ioc, nsmul_eq_mul]
  have hBT : ((B - T : ℕ) : ℝ) ≤ P := by
    rw [hPdef]
    exact_mod_cast (show B - T ≤ 34 * B + 1 by omega)
  have hnn : (0 : ℝ) ≤ P ^ 4 * R * 2 ^ B :=
    mul_nonneg (mul_nonneg (pow_nonneg hP0 4) hR0) (by positivity)
  calc ((B - T : ℕ) : ℝ) * (P ^ 4 * R * 2 ^ B) ≤ P * (P ^ 4 * R * 2 ^ B) :=
        mul_le_mul_of_nonneg_right hBT hnn
    _ = P ^ 5 * R * 2 ^ B := by ring

end Reduction

#check @Reduction.card_badPaths_le_decay
#print axioms Reduction.card_badPaths_le_decay

/-! ### The exceptional set as a power saving -/

namespace Reduction

/-- For `B ≥ 128 M^2` the threshold `T = ⌊B/M⌋` satisfies the two conditions of the descent. -/
theorem sixteen_mul_le_two_pow {M B : ℕ} (hM : 1 ≤ M) (hB : 128 * M * M ≤ B) :
    64 ≤ B / M ∧ 16 * B ≤ 2 ^ (B / M) := by
  obtain ⟨q, hq⟩ : ∃ q, B / M = q := ⟨_, rfl⟩
  have hq128 : 128 * M ≤ q := by
    rw [← hq]
    exact (Nat.le_div_iff_mul_le (by omega)).mpr hB
  have hBlt : B < M * (q + 1) := by
    rw [← hq]
    exact Nat.lt_mul_div_succ B (by omega)
  rw [hq]
  obtain ⟨r, hr⟩ : ∃ r, q / 2 = r := ⟨_, rfl⟩
  have hr1 : r + 1 ≤ 2 ^ r := Nat.succ_le_of_lt Nat.lt_two_pow_self
  have hpow : 2 ^ r * 2 ^ r ≤ 2 ^ q := by
    rw [← pow_add]
    exact Nat.pow_le_pow_right (by norm_num) (by omega)
  have hsq : (r + 1) * (r + 1) ≤ 2 ^ r * 2 ^ r := Nat.mul_le_mul hr1 hr1
  have h1 : q + 1 ≤ 2 * (r + 1) := by omega
  have h2 : 64 * M ≤ r + 1 := by omega
  have hkey : 16 * (M * (q + 1)) ≤ (r + 1) * (r + 1) := by
    calc 16 * (M * (q + 1)) ≤ 16 * (M * (2 * (r + 1))) :=
          Nat.mul_le_mul_left _ (Nat.mul_le_mul_left _ h1)
      _ = 32 * M * (r + 1) := by ring
      _ ≤ 64 * M * (r + 1) := Nat.mul_le_mul_right _ (by omega)
      _ ≤ (r + 1) * (r + 1) := Nat.mul_le_mul_right _ h2
  refine ⟨by omega, ?_⟩
  calc 16 * B ≤ 16 * (M * (q + 1)) := Nat.mul_le_mul_left 16 hBlt.le
    _ ≤ (r + 1) * (r + 1) := hkey
    _ ≤ 2 ^ r * 2 ^ r := hsq
    _ ≤ 2 ^ q := hpow

/-- A fifth power is at most a constant times an exponential. -/
theorem exists_pow_le_mul_pow {r : ℝ} (hr : 1 < r) :
    ∃ C : ℝ, 0 ≤ C ∧ ∀ B : ℕ, ((34 * B + 1 : ℕ) : ℝ) ^ 5 ≤ C * r ^ B := by
  have ht := tendsto_pow_const_div_const_pow_of_one_lt 5 hr
  obtain ⟨C0, hC0⟩ := ht.bddAbove_range
  have hr0 : 0 < r := lt_trans one_pos hr
  have hb : ∀ n : ℕ, (n : ℝ) ^ 5 ≤ C0 * r ^ n := by
    intro n
    have h1 : (n : ℝ) ^ 5 / r ^ n ≤ C0 := hC0 (Set.mem_range_self n)
    rwa [div_le_iff₀ (pow_pos hr0 n)] at h1
  have hC00 : 0 ≤ C0 := by
    have h0 : ((0 : ℕ) : ℝ) ^ 5 / r ^ 0 ≤ C0 := hC0 (Set.mem_range_self 0)
    norm_num at h0
    exact h0
  refine ⟨34 ^ 5 * C0 * r, mul_nonneg (mul_nonneg (by norm_num) hC00) hr0.le, fun B => ?_⟩
  have h1 : ((34 * B + 1 : ℕ) : ℝ) ≤ 34 * ((B + 1 : ℕ) : ℝ) := by
    push_cast
    linarith
  have h2 := hb (B + 1)
  calc ((34 * B + 1 : ℕ) : ℝ) ^ 5 ≤ (34 * ((B + 1 : ℕ) : ℝ)) ^ 5 :=
        pow_le_pow_left₀ (Nat.cast_nonneg _) h1 5
    _ = 34 ^ 5 * ((B + 1 : ℕ) : ℝ) ^ 5 := by ring
    _ ≤ 34 ^ 5 * (C0 * r ^ (B + 1)) := mul_le_mul_of_nonneg_left h2 (by norm_num)
    _ = 34 ^ 5 * C0 * r * r ^ B := by ring

/-- The exceptional set of the descent as a power saving. For `N ≥ 64` and `M ≥ 1` there are
`C` and `δ > 0` such that, at every `B`, the starts of `B` bits whose path is not good down to
`⌊B/M⌋` bits number at most `C 2^((1 - δ) B)`. -/
theorem exists_card_badPaths_le {N M : ℕ} (hN : 64 ≤ N) (hM : 1 ≤ M) :
    ∃ C δ : ℝ, 0 < δ ∧ ∀ B : ℕ,
      ((badPaths N (B / M) B).card : ℝ) ≤ C * (2 : ℝ) ^ ((1 - δ) * (B : ℝ)) := by
  obtain ⟨w, hwdef⟩ : ∃ w : ℝ, w = 1 + 1 / (N : ℝ) := ⟨_, rfl⟩
  have hN0 : (0 : ℝ) < (N : ℝ) := by exact_mod_cast (show 0 < N by omega)
  have hw1 : 1 < w := by
    rw [hwdef]
    have : (0 : ℝ) < 1 / (N : ℝ) := div_pos one_pos hN0
    linarith
  have hw0 : 0 < w := lt_trans one_pos hw1
  obtain ⟨k, hkdef⟩ : ∃ k : ℕ, k = 4 * M * N := ⟨_, rfl⟩
  have hk1 : 1 ≤ k := by
    have := Nat.mul_le_mul (Nat.mul_le_mul_left 4 hM) (show 1 ≤ N by omega)
    rw [hkdef]
    omega
  have hk0 : (0 : ℝ) < (k : ℝ) := by exact_mod_cast hk1
  obtain ⟨r, hrdef⟩ : ∃ r : ℝ, r = w ^ ((1 : ℝ) / (2 * (k : ℝ))) := ⟨_, rfl⟩
  have hr1 : 1 < r := by
    rw [hrdef]
    exact Real.one_lt_rpow hw1 (div_pos one_pos (mul_pos two_pos hk0))
  have hr0 : 0 < r := lt_trans one_pos hr1
  have hrk : r ^ (2 * k) = w := by
    have hc : ((2 * k : ℕ) : ℝ) = 2 * (k : ℝ) := by norm_num
    have e : (1 : ℝ) / (2 * (k : ℝ)) * ((2 * k : ℕ) : ℝ) = 1 := by
      rw [hc]
      exact one_div_mul_cancel (mul_ne_zero (by norm_num) (ne_of_gt hk0))
    rw [← Real.rpow_natCast, hrdef, ← Real.rpow_mul hw0.le, e, Real.rpow_one]
  obtain ⟨δ, hδdef⟩ : ∃ δ : ℝ, δ = Real.logb 2 r := ⟨_, rfl⟩
  have hδ0 : 0 < δ := by
    rw [hδdef]
    exact Real.logb_pos (by norm_num) hr1
  have h2δ : (2 : ℝ) ^ δ = r := by
    rw [hδdef]
    exact Real.rpow_logb (by norm_num) (by norm_num) hr0
  have hX : ∀ B : ℕ, (2 : ℝ) ^ ((1 - δ) * (B : ℝ)) = 2 ^ B / r ^ B := by
    intro B
    have e : (1 - δ) * (B : ℝ) = (B : ℝ) - δ * (B : ℝ) := by ring
    rw [e, Real.rpow_sub (show (0 : ℝ) < 2 by norm_num), Real.rpow_natCast,
      Real.rpow_mul (show (0 : ℝ) ≤ 2 by norm_num), h2δ, Real.rpow_natCast]
  obtain ⟨C1, hC10, hC1⟩ := exists_pow_le_mul_pow hr1
  have hA0 : 0 ≤ 7 * w ^ 3 * C1 :=
    mul_nonneg (mul_nonneg (by norm_num) (pow_nonneg hw0.le 3)) hC10
  refine ⟨7 * w ^ 3 * C1 + r ^ (128 * M * M), δ, hδ0, fun B => ?_⟩
  rw [hX]
  have hrBpos : 0 < r ^ B := pow_pos hr0 B
  have hrne : r ^ B ≠ 0 := ne_of_gt hrBpos
  have hXpos : (0 : ℝ) ≤ 2 ^ B / r ^ B := div_nonneg (by positivity) hrBpos.le
  have hR0 : 0 ≤ r ^ (128 * M * M) := pow_nonneg hr0.le _
  rcases Nat.lt_or_ge B (128 * M * M) with hsmall | hlarge
  · have hc : (badPaths N (B / M) B).card ≤ 2 ^ B := by
      have h1 : badPaths N (B / M) B ⊆ Finset.Ico (2 ^ (B - 1)) (2 ^ B) := by
        intro n hn
        exact (Finset.mem_filter.mp (mem_badPaths.mp hn).1).1
      have h2 := Finset.card_le_card h1
      rw [Nat.card_Ico] at h2
      exact h2.trans (Nat.sub_le _ _)
    have hcr : ((badPaths N (B / M) B).card : ℝ) ≤ 2 ^ B := by exact_mod_cast hc
    have hrB : r ^ B ≤ r ^ (128 * M * M) := pow_le_pow_right₀ hr1.le hsmall.le
    have e1 : (2 : ℝ) ^ B = 2 ^ B / r ^ B * r ^ B := by field_simp
    calc ((badPaths N (B / M) B).card : ℝ) ≤ 2 ^ B := hcr
      _ = 2 ^ B / r ^ B * r ^ B := e1
      _ ≤ 2 ^ B / r ^ B * r ^ (128 * M * M) := mul_le_mul_of_nonneg_left hrB hXpos
      _ ≤ (7 * w ^ 3 * C1 + r ^ (128 * M * M)) * (2 ^ B / r ^ B) := by
          nlinarith [mul_nonneg hA0 hXpos]
  · obtain ⟨hT64, hTB⟩ := sixteen_mul_le_two_pow hM hlarge
    have hd := card_badPaths_le_decay hN hT64 hTB
    rw [← hwdef] at hd
    obtain ⟨m, hm⟩ : ∃ m, B / M / N / 4 = m := ⟨_, rfl⟩
    rw [hm] at hd
    have hmk : B < k * (m + 1) := by
      have h1 : B / M / N / 4 = B / k := by
        rw [Nat.div_div_eq_div_mul, Nat.div_div_eq_div_mul, hkdef]
        congr 1
        ring
      rw [← hm, h1]
      exact Nat.lt_mul_div_succ B (by omega)
    have hwm : r ^ (2 * B) ≤ w ^ m * w := by
      have h1 : w ^ m * w = r ^ (2 * k * (m + 1)) := by
        rw [← hrk]
        ring
      have h2 : 2 * B ≤ 2 * k * (m + 1) := by
        calc 2 * B ≤ 2 * (k * (m + 1)) := Nat.mul_le_mul_left 2 hmk.le
          _ = 2 * k * (m + 1) := by ring
      rw [h1]
      exact pow_le_pow_right₀ hr1.le h2
    have hq : w ^ 2 / w ^ m ≤ w ^ 3 / r ^ (2 * B) := by
      rw [div_le_div_iff₀ (pow_pos hw0 m) (pow_pos hr0 (2 * B))]
      calc w ^ 2 * r ^ (2 * B) ≤ w ^ 2 * (w ^ m * w) :=
            mul_le_mul_of_nonneg_left hwm (pow_nonneg hw0.le 2)
        _ = w ^ 3 * w ^ m := by ring
    have hq0 : 0 ≤ 7 * (w ^ 2 / w ^ m) :=
      mul_nonneg (by norm_num) (div_nonneg (pow_nonneg hw0.le 2) (pow_nonneg hw0.le m))
    have hP := hC1 B
    have e2 : r ^ (2 * B) = r ^ B * r ^ B := by rw [two_mul, pow_add]
    have e3 : C1 * r ^ B * (7 * (w ^ 3 / r ^ (2 * B))) * 2 ^ B =
        7 * w ^ 3 * C1 * (2 ^ B / r ^ B) := by
      rw [e2]
      field_simp
    calc ((badPaths N (B / M) B).card : ℝ)
        ≤ ((34 * B + 1 : ℕ) : ℝ) ^ 5 * (7 * (w ^ 2 / w ^ m)) * 2 ^ B := hd
      _ ≤ C1 * r ^ B * (7 * (w ^ 3 / r ^ (2 * B))) * 2 ^ B := by
          refine mul_le_mul_of_nonneg_right ?_ (by positivity)
          exact mul_le_mul hP (mul_le_mul_of_nonneg_left hq (by norm_num)) hq0
            (mul_nonneg hC10 hrBpos.le)
      _ = 7 * w ^ 3 * C1 * (2 ^ B / r ^ B) := e3
      _ ≤ (7 * w ^ 3 * C1 + r ^ (128 * M * M)) * (2 ^ B / r ^ B) := by
          nlinarith [mul_nonneg hR0 hXpos]

end Reduction

#check @Reduction.exists_card_badPaths_le
#print axioms Reduction.exists_card_badPaths_le

/-! ### Section 2: the counted incoming paths -/

namespace Reduction

/-- The statement of L13522 that the reduction uses, with its constant `D`: for `t` prime to 3
and `X ≥ D t` there are at least `X / (t^(25/11) D)` odd starts in `[X/32, X)` that reach the
odd part of `t` by accelerated steps, and on each path the value `i` steps before the end is
at least `2^(3i/202)`. -/
def Link (D : ℝ) : Prop :=
  ∀ {t : ℕ}, ¬ 3 ∣ t → ∀ {X : ℝ}, D * t ≤ X →
    ∃ S : Finset ℕ, X / ((t : ℝ) ^ (25 / 11 : ℝ) * D) ≤ (S.card : ℝ) ∧
      ∀ x ∈ S, Odd x ∧ X / 32 ≤ (x : ℝ) ∧ (x : ℝ) < X ∧
        ∃ p : ℕ, syr^[p] x = t / 2 ^ padicValNat 2 t ∧
          ∀ s ≤ p, 2 ^ (3 * (p - s)) ≤ (syr^[s] x) ^ 202

theorem gaps_le_length (es : List ℕ) : gaps es ≤ es.length := by
  unfold gaps
  exact List.countP_le_length

/-- For `b ≥ 256 M^2` the threshold `T = ⌊b/M⌋` satisfies the conditions of the clock. -/
theorem sixteen_mul_le_two_pow_half {M b : ℕ} (hM : 1 ≤ M) (hb : 256 * M * M ≤ b) :
    64 ≤ b / M ∧ 16 * b ≤ 2 ^ (b / M / 2) := by
  obtain ⟨q, hq⟩ : ∃ q, b / M = q := ⟨_, rfl⟩
  have hq256 : 256 * M ≤ q := by
    rw [← hq]
    exact (Nat.le_div_iff_mul_le (by omega)).mpr hb
  have hblt : b < M * (q + 1) := by
    rw [← hq]
    exact Nat.lt_mul_div_succ b (by omega)
  rw [hq]
  obtain ⟨u, hu⟩ : ∃ u, q / 2 = u := ⟨_, rfl⟩
  rw [hu]
  obtain ⟨r, hr⟩ : ∃ r, u / 2 = r := ⟨_, rfl⟩
  have hr1 : r + 1 ≤ 2 ^ r := Nat.succ_le_of_lt Nat.lt_two_pow_self
  have hpow : 2 ^ r * 2 ^ r ≤ 2 ^ u := by
    rw [← pow_add]
    exact Nat.pow_le_pow_right (by norm_num) (by omega)
  have hsq : (r + 1) * (r + 1) ≤ 2 ^ r * 2 ^ r := Nat.mul_le_mul hr1 hr1
  have h1 : q + 1 ≤ 4 * (r + 1) := by omega
  have h2 : 64 * M ≤ r + 1 := by omega
  have hkey : 16 * (M * (q + 1)) ≤ (r + 1) * (r + 1) := by
    calc 16 * (M * (q + 1)) ≤ 16 * (M * (4 * (r + 1))) :=
          Nat.mul_le_mul_left _ (Nat.mul_le_mul_left _ h1)
      _ = 64 * M * (r + 1) := by ring
      _ ≤ (r + 1) * (r + 1) := Nat.mul_le_mul_right _ h2
  refine ⟨by omega, ?_⟩
  calc 16 * b ≤ 16 * (M * (q + 1)) := Nat.mul_le_mul_left 16 hblt.le
    _ ≤ (r + 1) * (r + 1) := hkey
    _ ≤ 2 ^ r * 2 ^ r := hsq
    _ ≤ 2 ^ u := hpow

/-- The exceptional set as a power saving, with `0 < C` and `δ ≤ 1`. -/
theorem exists_card_badPaths_le' {N M : ℕ} (hN : 64 ≤ N) (hM : 1 ≤ M) :
    ∃ C δ : ℝ, 0 < C ∧ 0 < δ ∧ δ ≤ 1 ∧ ∀ B : ℕ,
      ((badPaths N (B / M) B).card : ℝ) ≤ C * (2 : ℝ) ^ ((1 - δ) * (B : ℝ)) := by
  obtain ⟨C, δ, hδ, hb⟩ := exists_card_badPaths_le hN hM
  refine ⟨|C| + 1, min δ 1, by positivity, lt_min hδ one_pos, min_le_right _ _, fun B => ?_⟩
  have h1 : (2 : ℝ) ^ ((1 - δ) * (B : ℝ)) ≤ (2 : ℝ) ^ ((1 - min δ 1) * (B : ℝ)) := by
    apply Real.rpow_le_rpow_of_exponent_le (by norm_num)
    have hmin : min δ 1 ≤ δ := min_le_left _ _
    have hB0 : (0 : ℝ) ≤ (B : ℝ) := Nat.cast_nonneg B
    nlinarith [mul_nonneg (sub_nonneg.mpr hmin) hB0]
  have h2 : (0 : ℝ) ≤ (2 : ℝ) ^ ((1 - δ) * (B : ℝ)) := by positivity
  calc ((badPaths N (B / M) B).card : ℝ) ≤ C * 2 ^ ((1 - δ) * (B : ℝ)) := hb B
    _ ≤ (|C| + 1) * 2 ^ ((1 - δ) * (B : ℝ)) :=
        mul_le_mul_of_nonneg_right (by linarith [le_abs_self C]) h2
    _ ≤ (|C| + 1) * 2 ^ ((1 - min δ 1) * (B : ℝ)) :=
        mul_le_mul_of_nonneg_left h1 (by positivity)

/-- A start with a good path that reaches a small target `t` after `p` accelerated steps, with
the arc bound of the link: the clock `p` and the gaps of every prefix of the path. -/
theorem retained_path {N M B x t p : ℕ} (hN : 64 ≤ N) (hM : 2 ≤ M) (hodd : ¬ 2 ∣ x)
    (hb4 : B ≤ bitLength x + 4) (hbB : bitLength x ≤ B) (hbig : 256 * M * M ≤ bitLength x)
    (hgood : GoodPath N (bitLength x / M) x) (ht : t < 2 ^ ((B - 4) / M / 2))
    (hp : syr^[p] x = t) (harc : ∀ s ≤ p, 2 ^ (3 * (p - s)) ≤ (syr^[s] x) ^ 202) :
    |(2 - Real.logb 2 3) * (p : ℝ) - (B : ℝ)| ≤
        ((128 * B / N : ℕ) : ℝ) + 69 * ((B / M : ℕ) : ℝ) + 5 ∧
      ∀ l ≤ p, 2 * gaps (word l x) ≤ l + (2 * (128 * B / N) + 68 * (B / M)) ∧
        l ≤ 2 * gaps (word l x) + (2 * (128 * B / N) + 68 * (B / M)) := by
  obtain ⟨hT64, hTB⟩ := sixteen_mul_le_two_pow_half (show 1 ≤ M by omega) hbig
  have hb0 : 0 < bitLength x := by
    unfold bitLength
    omega
  have hTlt : bitLength x / M < bitLength x := Nat.div_lt_self hb0 (by omega)
  have hTle : (B - 4) / M / 2 ≤ bitLength x / M / 2 :=
    Nat.div_le_div_right (Nat.div_le_div_right (by omega))
  have hTM : bitLength x / M ≤ B / M := Nat.div_le_div_right hbB
  obtain ⟨T, hTdef⟩ : ∃ T, bitLength x / M = T := ⟨_, rfl⟩
  rw [hTdef] at hT64 hTB hTlt hTle hTM hgood
  obtain ⟨hle, hlt, _, hpos, htol, hhist⟩ := goodPath_descent hN hT64 hodd hgood
  have hfloor := two_pow_half_le_blockStart_stop hN hT64 hodd hgood hTlt
  have hclock := goodPath_clock hN hT64 hodd hgood hTlt hTB
  obtain ⟨J, hJdef⟩ : ∃ J, stopIndex T x = J := ⟨_, rfl⟩
  rw [hJdef] at hle hlt hpos htol hhist hfloor hclock
  have hbounds := path_bounds hgood J hlt
  obtain ⟨E, hEdef⟩ : ∃ E, tolSum N x J = E := ⟨_, rfl⟩
  rw [hEdef] at htol hclock hbounds
  obtain ⟨p0, hp0def⟩ : ∃ p0, blockPos x J = p0 := ⟨_, rfl⟩
  have hy0 : blockStart x J = syr^[p0] x := by
    unfold blockStart
    rw [hp0def]
  rw [hp0def] at hpos hhist hclock hbounds
  rw [hy0] at hhist hfloor
  have htT : t < 2 ^ (T / 2) :=
    lt_of_lt_of_le ht (Nat.pow_le_pow_right (by norm_num) hTle)
  have hp0p : p0 < p := by
    by_contra hcon
    have h1 := hhist p (by omega)
    rw [hp] at h1
    omega
  have hy0lt : syr^[p0] x < 2 ^ T := by
    rw [← hy0]
    exact (lt_two_pow_bitLength _).trans_le (Nat.pow_le_pow_right (by norm_num) hle)
  have hd : p - p0 ≤ 68 * T := by
    have h1 : 2 ^ (3 * (p - p0)) < 2 ^ (202 * T) := by
      calc 2 ^ (3 * (p - p0)) ≤ (syr^[p0] x) ^ 202 := harc p0 hp0p.le
        _ < (2 ^ T) ^ 202 := Nat.pow_lt_pow_left hy0lt (by norm_num)
        _ = 2 ^ (202 * T) := by rw [← pow_mul, Nat.mul_comm]
    have h2 := (Nat.pow_lt_pow_iff_right (by norm_num)).mp h1
    omega
  obtain ⟨e1, he1⟩ : ∃ e1, 128 * B / N = e1 := ⟨_, rfl⟩
  obtain ⟨e2, he2⟩ : ∃ e2, B / M = e2 := ⟨_, rfl⟩
  rw [he1, he2]
  rw [he2] at hTM
  have hEe1 : E ≤ e1 := by
    rw [← he1]
    refine (Nat.le_div_iff_mul_le (by omega)).mpr ?_
    calc E * N = N * E := Nat.mul_comm _ _
      _ ≤ 128 * bitLength x := htol
      _ ≤ 128 * B := Nat.mul_le_mul_left _ hbB
  have hL1 := one_lt_logb_two_three
  have hL2 := logb_two_three_lt
  have hpd : (p : ℝ) = (p0 : ℝ) + ((p - p0 : ℕ) : ℝ) := by
    rw [← Nat.cast_add]
    congr 1
    omega
  have hdr : ((p - p0 : ℕ) : ℝ) ≤ 68 * (T : ℝ) := by exact_mod_cast hd
  have hd0 : (0 : ℝ) ≤ ((p - p0 : ℕ) : ℝ) := Nat.cast_nonneg _
  have hbBr : ((bitLength x : ℕ) : ℝ) ≤ (B : ℝ) := by exact_mod_cast hbB
  have hb4r : (B : ℝ) ≤ ((bitLength x : ℕ) : ℝ) + 4 := by exact_mod_cast hb4
  have hEr : (E : ℝ) ≤ (e1 : ℝ) := by exact_mod_cast hEe1
  have hTr : (T : ℝ) ≤ (e2 : ℝ) := by exact_mod_cast hTM
  have hT0 : (0 : ℝ) ≤ (T : ℝ) := Nat.cast_nonneg _
  have hν1 : (2 - Real.logb 2 3) * ((p - p0 : ℕ) : ℝ) ≤ ((p - p0 : ℕ) : ℝ) :=
    mul_le_of_le_one_left hd0 (by linarith)
  have hν0 : 0 ≤ (2 - Real.logb 2 3) * ((p - p0 : ℕ) : ℝ) :=
    mul_nonneg (by linarith) hd0
  rw [abs_lt] at hclock
  obtain ⟨hc1, hc2⟩ := hclock
  refine ⟨?_, ?_⟩
  · rw [abs_le, hpd]
    constructor
    · linarith
    · linarith
  · intro l hl
    rcases Nat.lt_or_ge p0 l with h1 | h1
    · obtain ⟨l', rfl⟩ : ∃ l', l = p0 + l' := ⟨l - p0, by omega⟩
      obtain ⟨_, _, hc, hd'⟩ := hbounds p0 le_rfl
      have eg : gaps (word (p0 + l') x) =
          gaps (word p0 x) + gaps (word l' (syr^[p0] x)) := by
        rw [word_add, gaps_append]
      have hg : gaps (word l' (syr^[p0] x)) ≤ l' := by
        have h3 := gaps_le_length (word l' (syr^[p0] x))
        rwa [word_length] at h3
      rw [eg]
      omega
    · obtain ⟨_, _, hc, hd'⟩ := hbounds l h1
      omega

/-- **Section 2.** Given the link with its constant `D`, for `N ≥ 64` and `M ≥ 2` there are
`C` and `δ > 0` such that, for every odd `t` prime to 3 and every `B ≥ 256 M^2 + 4` with
`D t ≤ 2^B`, `10 C t^(25/11) D ≤ 2^(δ B)` and `t < 2^(⌊(B-4)/M⌋/2)`: at least
`2^B / (2 t^(25/11) D)` odd starts `x` in `[2^B/32, 2^B)` reach `t` after `p` accelerated
steps, with `|(2 - log₂ 3) p - B| ≤ ⌊128 B/N⌋ + 69 ⌊B/M⌋ + 5` and, at every prefix `l ≤ p`,
twice the number of gaps within `2 ⌊128 B/N⌋ + 68 ⌊B/M⌋` of `l`. -/
theorem section_two {N M : ℕ} {D : ℝ} (hN : 64 ≤ N) (hM : 2 ≤ M) (hD : 0 < D)
    (hlink : Link D) :
    ∃ C δ : ℝ, 0 < C ∧ 0 < δ ∧ ∀ t B : ℕ, ¬ 2 ∣ t → ¬ 3 ∣ t → 256 * M * M + 4 ≤ B →
      D * (t : ℝ) ≤ (2 : ℝ) ^ B →
      10 * C * ((t : ℝ) ^ (25 / 11 : ℝ) * D) ≤ (2 : ℝ) ^ (δ * (B : ℝ)) →
      t < 2 ^ ((B - 4) / M / 2) →
      ∃ S : Finset ℕ, (2 : ℝ) ^ B / (2 * ((t : ℝ) ^ (25 / 11 : ℝ) * D)) ≤ (S.card : ℝ) ∧
        ∀ x ∈ S, ¬ 2 ∣ x ∧ 2 ^ B ≤ 32 * x ∧ x < 2 ^ B ∧
          ∃ p : ℕ, syr^[p] x = t ∧
            |(2 - Real.logb 2 3) * (p : ℝ) - (B : ℝ)| ≤
              ((128 * B / N : ℕ) : ℝ) + 69 * ((B / M : ℕ) : ℝ) + 5 ∧
            ∀ l ≤ p, 2 * gaps (word l x) ≤ l + (2 * (128 * B / N) + 68 * (B / M)) ∧
              l ≤ 2 * gaps (word l x) + (2 * (128 * B / N) + 68 * (B / M)) := by
  obtain ⟨C, δ, hC, hδ, hδ1, hexc⟩ := exists_card_badPaths_le' hN (show 1 ≤ M by omega)
  refine ⟨C, δ, hC, hδ, fun t B ht2 ht3 hB hDt hsave htsmall => ?_⟩
  obtain ⟨S, hScard, hS⟩ := hlink ht3 hDt
  have hMM : 4 ≤ M * M := Nat.mul_le_mul hM hM
  have hB5 : 1028 ≤ B := by nlinarith
  have htend : t / 2 ^ padicValNat 2 t = t := by
    rw [padicValNat.eq_zero_of_not_dvd ht2, pow_zero, Nat.div_one]
  have hmem : ∀ x ∈ S, ¬ 2 ∣ x ∧ 2 ^ B ≤ 32 * x ∧ x < 2 ^ B := by
    intro x hx
    obtain ⟨hodd, hlo, hhi, _⟩ := hS x hx
    refine ⟨fun h => (Nat.not_even_iff_odd.mpr hodd) (even_iff_two_dvd.mpr h), ?_, ?_⟩
    · have h1 : (2 : ℝ) ^ B ≤ 32 * (x : ℝ) := by linarith
      exact_mod_cast h1
    · exact_mod_cast hhi
  have hbits : ∀ x ∈ S, B ≤ bitLength x + 4 ∧ bitLength x ≤ B := by
    intro x hx
    obtain ⟨hodd, hlo, hhi⟩ := hmem x hx
    have hx0 : x ≠ 0 := by
      rintro rfl
      exact hodd (dvd_zero 2)
    constructor
    · have e : 2 ^ B = 32 * 2 ^ (B - 5) := by
        rw [show (32 : ℕ) = 2 ^ 5 by norm_num, ← pow_add]
        congr 1
        omega
      have h1 : 2 ^ (B - 5) ≤ x := by omega
      have h2 : B - 5 ≤ Nat.log 2 x := Nat.le_log_of_pow_le (by norm_num) h1
      unfold bitLength
      omega
    · exact bitLength_le_of_lt (by omega) hhi
  classical
  obtain ⟨Exc, hExcdef⟩ : ∃ Exc : Finset ℕ,
      Exc = S.filter fun x => x ∈ badPaths N (bitLength x / M) (bitLength x) := ⟨_, rfl⟩
  have hExcsub : Exc ⊆ (Finset.Icc (B - 4) B).biUnion fun b => badPaths N (b / M) b := by
    intro x hx
    rw [hExcdef] at hx
    obtain ⟨hxS, hxbad⟩ := Finset.mem_filter.mp hx
    obtain ⟨h1, h2⟩ := hbits x hxS
    exact Finset.mem_biUnion.mpr ⟨bitLength x, Finset.mem_Icc.mpr ⟨by omega, h2⟩, hxbad⟩
  have hExccard : (Exc.card : ℝ) ≤ 5 * (C * (2 : ℝ) ^ ((1 - δ) * (B : ℝ))) := by
    have h1 := (Finset.card_le_card hExcsub).trans Finset.card_biUnion_le
    have h2 : (Exc.card : ℝ) ≤
        ∑ b ∈ Finset.Icc (B - 4) B, ((badPaths N (b / M) b).card : ℝ) := by
      exact_mod_cast h1
    have h3 : ∀ b ∈ Finset.Icc (B - 4) B, ((badPaths N (b / M) b).card : ℝ) ≤
        C * (2 : ℝ) ^ ((1 - δ) * (B : ℝ)) := by
      intro b hb
      have hbB : b ≤ B := (Finset.mem_Icc.mp hb).2
      refine (hexc b).trans (mul_le_mul_of_nonneg_left ?_ hC.le)
      apply Real.rpow_le_rpow_of_exponent_le (by norm_num)
      have hbBr : (b : ℝ) ≤ (B : ℝ) := by exact_mod_cast hbB
      nlinarith [mul_le_mul_of_nonneg_left hbBr (sub_nonneg.mpr hδ1)]
    refine h2.trans ((Finset.sum_le_sum h3).trans ?_)
    rw [Finset.sum_const, Nat.card_Icc, nsmul_eq_mul]
    have h5 : ((B + 1 - (B - 4) : ℕ) : ℝ) ≤ 5 := by
      exact_mod_cast (show B + 1 - (B - 4) ≤ 5 by omega)
    exact mul_le_mul_of_nonneg_right h5 (mul_nonneg hC.le (by positivity))
  refine ⟨S \ Exc, ?_, ?_⟩
  · have hsub : Exc ⊆ S := by
      rw [hExcdef]
      exact Finset.filter_subset _ _
    have hcardeq : ((S \ Exc).card : ℝ) = (S.card : ℝ) - (Exc.card : ℝ) := by
      have hadd := Finset.card_sdiff_add_card_eq_card hsub
      have hadd' : ((S \ Exc).card : ℝ) + (Exc.card : ℝ) = (S.card : ℝ) := by
        exact_mod_cast hadd
      linarith
    rw [hcardeq]
    obtain ⟨K, hKdef⟩ : ∃ K : ℝ, K = (t : ℝ) ^ (25 / 11 : ℝ) * D := ⟨_, rfl⟩
    rw [← hKdef] at hScard hsave ⊢
    have ht0 : (0 : ℝ) < (t : ℝ) := by
      have htne : t ≠ 0 := by
        rintro rfl
        exact ht2 (dvd_zero 2)
      exact_mod_cast Nat.pos_of_ne_zero htne
    have hK0 : 0 < K := by
      rw [hKdef]
      exact mul_pos (Real.rpow_pos_of_pos ht0 _) hD
    have hsplit : (2 : ℝ) ^ B =
        (2 : ℝ) ^ ((1 - δ) * (B : ℝ)) * (2 : ℝ) ^ (δ * (B : ℝ)) := by
      rw [← Real.rpow_add (show (0 : ℝ) < 2 by norm_num), ← Real.rpow_natCast]
      congr 1
      ring
    obtain ⟨Y, hYdef⟩ : ∃ Y : ℝ, Y = (2 : ℝ) ^ ((1 - δ) * (B : ℝ)) := ⟨_, rfl⟩
    obtain ⟨Z, hZdef⟩ : ∃ Z : ℝ, Z = (2 : ℝ) ^ (δ * (B : ℝ)) := ⟨_, rfl⟩
    rw [← hYdef] at hExccard hsplit
    rw [← hZdef] at hsave hsplit
    have hY0 : 0 < Y := by
      rw [hYdef]
      positivity
    have h1 : 5 * (C * Y) ≤ (2 : ℝ) ^ B / (2 * K) := by
      rw [le_div_iff₀ (mul_pos two_pos hK0), hsplit]
      nlinarith [mul_le_mul_of_nonneg_left hsave hY0.le]
    have h2 : (2 : ℝ) ^ B / K = (2 : ℝ) ^ B / (2 * K) + (2 : ℝ) ^ B / (2 * K) := by
      rw [← add_div, ← two_mul, mul_div_mul_left _ _ two_ne_zero]
    linarith
  · intro x hx
    obtain ⟨hxS, hxE⟩ := Finset.mem_sdiff.mp hx
    obtain ⟨hodd, hlo, hhi⟩ := hmem x hxS
    obtain ⟨hb4, hbB⟩ := hbits x hxS
    obtain ⟨_, _, _, p, hp, harc⟩ := hS x hxS
    rw [htend] at hp
    have hgood : GoodPath N (bitLength x / M) x := by
      by_contra hbad
      apply hxE
      rw [hExcdef]
      exact Finset.mem_filter.mpr
        ⟨hxS, mem_badPaths.mpr ⟨mem_shell_bitLength hodd, hbad⟩⟩
    have hbig : 256 * M * M ≤ bitLength x := by omega
    exact ⟨hodd, hlo, hhi, p, hp,
      retained_path hN hM hodd hb4 hbB hbig hgood htsmall hp harc⟩

end Reduction

#check @Reduction.section_two
#print axioms Reduction.section_two

/-! ### Section 3: the shortcut orbit of an odd start, by its odd terms -/

namespace Reduction

open Collatz

/-- The shortcut orbit of an odd `y` reaches its `k`-th odd term at the time `S_k`. -/
theorem collatzT_iterate_expoSum {y : ℕ} (hy : ¬ 2 ∣ y) :
    ∀ k : ℕ, collatzT^[expoSum y k] y = syr^[k] y := by
  intro k
  induction k with
  | zero => simp [expoSum]
  | succ k ih =>
    have hodd : syr^[k] y % 2 = 1 := by
      have := not_two_dvd_iterate_syr hy k
      omega
    rw [expoSum_succ, Nat.add_comm (expoSum y k) (expo y k),
      Function.iterate_add_apply collatzT (expo y k) (expoSum y k) y, ih,
      Function.iterate_succ_apply']
    exact collatzT_iterate_expo hodd

/-- Between two odd terms the shortcut orbit is `2^(e_k - i) y_(k+1)`. -/
theorem collatzT_iterate_expoSum_add {y : ℕ} (hy : ¬ 2 ∣ y) (k : ℕ) {i : ℕ} (hi1 : 1 ≤ i)
    (hi : i ≤ expo y k) :
    collatzT^[expoSum y k + i] y = 2 ^ (expo y k - i) * syr^[k + 1] y := by
  have hodd : syr^[k] y % 2 = 1 := by
    have := not_two_dvd_iterate_syr hy k
    omega
  have hw : 3 * syr^[k] y + 1 = 2 ^ expo y k * syr^[k + 1] y := by
    rw [Function.iterate_succ_apply']
    exact (two_pow_mul_syr (syr^[k] y)).symm
  rw [Nat.add_comm (expoSum y k) i, Function.iterate_add_apply collatzT i (expoSum y k) y,
    collatzT_iterate_expoSum hy k]
  exact collatzT_iterate_of_odd hodd hw i hi1 hi

/-- Every time before `S_K` is `S_k + i` for some `k < K` and `i < e_k`. -/
theorem exists_expoSum_add (y : ℕ) : ∀ K s : ℕ, s < expoSum y K →
    ∃ k < K, ∃ i < expo y k, s = expoSum y k + i := by
  intro K
  induction K with
  | zero =>
    intro s hs
    simp [expoSum] at hs
  | succ K ih =>
    intro s hs
    rw [expoSum_succ] at hs
    rcases Nat.lt_or_ge s (expoSum y K) with h1 | h1
    · obtain ⟨k, hk, i, hi, hsk⟩ := ih s h1
      exact ⟨k, by omega, i, hi, hsk⟩
    · exact ⟨K, by omega, s - expoSum y K, by omega, by omega⟩

theorem expoSum_mono (y : ℕ) {k k' : ℕ} (h : k ≤ k') : expoSum y k ≤ expoSum y k' := by
  obtain ⟨d, rfl⟩ := Nat.exists_eq_add_of_le h
  rw [expoSum_add]
  exact Nat.le_add_right _ _

theorem expoSum_lt {y : ℕ} (hy : ¬ 2 ∣ y) {k k' : ℕ} (h : k < k') :
    expoSum y k < expoSum y k' := by
  have h1 := expoSum_mono y (show k + 1 ≤ k' from h)
  rw [expoSum_succ] at h1
  have h2 := one_le_expo hy k
  omega

theorem le_expoSum {y : ℕ} (hy : ¬ 2 ∣ y) : ∀ K : ℕ, K ≤ expoSum y K := by
  intro K
  induction K with
  | zero => exact Nat.zero_le _
  | succ K ih =>
    rw [expoSum_succ]
    have h2 := one_le_expo hy K
    omega

/-- The normal form of a state of the shortcut orbit of an odd `y`: at a time `s ≤ S_K` the
state is `2^c y_r` with `r ≤ K` and `s + c = S_r`. -/
theorem exists_normal_form {y : ℕ} (hy : ¬ 2 ∣ y) {K s : ℕ} (hs : s ≤ expoSum y K) :
    ∃ r ≤ K, ∃ c : ℕ, s + c = expoSum y r ∧ collatzT^[s] y = 2 ^ c * syr^[r] y := by
  rcases Nat.lt_or_ge s (expoSum y K) with h1 | h1
  · obtain ⟨k, hk, i, hi, hsk⟩ := exists_expoSum_add y K s h1
    rcases Nat.eq_zero_or_pos i with h0 | h0
    · refine ⟨k, hk.le, 0, by omega, ?_⟩
      have hsk' : s = expoSum y k := by omega
      rw [hsk', collatzT_iterate_expoSum hy k, pow_zero, one_mul]
    · refine ⟨k + 1, hk, expo y k - i, ?_, ?_⟩
      · rw [expoSum_succ]
        omega
      · rw [hsk]
        exact collatzT_iterate_expoSum_add hy k h0 hi.le
  · have hs' : s = expoSum y K := le_antisymm hs h1
    refine ⟨K, le_rfl, 0, by omega, ?_⟩
    rw [hs', collatzT_iterate_expoSum hy K, pow_zero, one_mul]

theorem two_pow_mul_odd_inj {c c' m m' : ℕ} (hm : ¬ 2 ∣ m) (hm' : ¬ 2 ∣ m')
    (h : 2 ^ c * m = 2 ^ c' * m') : c = c' ∧ m = m' := by
  have hm0 : m ≠ 0 := by
    rintro rfl
    exact hm (dvd_zero 2)
  have hm0' : m' ≠ 0 := by
    rintro rfl
    exact hm' (dvd_zero 2)
  have hv : padicValNat 2 (2 ^ c * m) = c := by
    rw [padicValNat.mul (by positivity) hm0, padicValNat.prime_pow,
      padicValNat.eq_zero_of_not_dvd hm, Nat.add_zero]
  have hv' : padicValNat 2 (2 ^ c' * m') = c' := by
    rw [padicValNat.mul (by positivity) hm0', padicValNat.prime_pow,
      padicValNat.eq_zero_of_not_dvd hm', Nat.add_zero]
  have hc : c = c' := by
    have h1 := congrArg (padicValNat 2) h
    rw [hv, hv'] at h1
    exact h1
  subst hc
  exact ⟨rfl, Nat.eq_of_mul_eq_mul_left (by positivity) h⟩

/-- Distinct odd sources give distinct shortcut states: if the first `q ≥ 1` odd terms of an
odd `y` are distinct, the shortcut orbit of `y` has no repeat before the time `τ_q`. -/
theorem noRepeatBefore_consumedTime {y q : ℕ} (hy : ¬ 2 ∣ y)
    (hinj : ∀ k < q, ∀ k' < q, syr^[k] y = syr^[k'] y → k = k') (hq : 1 ≤ q) :
    NoRepeatBefore y (consumedTime y q) := by
  intro s hs s' hs' heq
  have hct : consumedTime y q = 1 + expoSum y (q - 1) := rfl
  have hs1 : s ≤ expoSum y (q - 1) := by
    have h1 : s < consumedTime y q := hs
    omega
  have hs1' : s' ≤ expoSum y (q - 1) := by
    have h1 : s' < consumedTime y q := hs'
    omega
  obtain ⟨r, hr, c, hc, hval⟩ := exists_normal_form hy hs1
  obtain ⟨r', hr', c', hc', hval'⟩ := exists_normal_form hy hs1'
  have heq' : collatzT^[s] y = collatzT^[s'] y := heq
  rw [hval, hval'] at heq'
  obtain ⟨hcc, hmm⟩ := two_pow_mul_odd_inj (not_two_dvd_iterate_syr hy r)
    (not_two_dvd_iterate_syr hy r') heq'
  have hrr : r = r' := hinj r (by omega) r' (by omega) hmm
  subst hcc
  subst hrr
  omega

end Reduction

#check @Reduction.noRepeatBefore_consumedTime
#print axioms Reduction.noRepeatBefore_consumedTime

/-! ### Section 3: from a prefix of a shortcut orbit to its odd sources -/

namespace Reduction

open Collatz

/-- Halving: `T^s (2^c m) = 2^(c - s) m` for `s ≤ c`. -/
theorem collatzT_iterate_two_pow_mul (m : ℕ) : ∀ s c : ℕ, s ≤ c →
    collatzT^[s] (2 ^ c * m) = 2 ^ (c - s) * m := by
  intro s
  induction s with
  | zero =>
    intro c _
    simp
  | succ s ih =>
    intro c hc
    obtain ⟨c', rfl⟩ : ∃ c', c = c' + 1 := ⟨c - 1, by omega⟩
    have hform : 2 ^ (c' + 1) * m = 2 ^ c' * m * 2 := by
      rw [pow_succ]
      ring
    have heven : (2 ^ (c' + 1) * m) % 2 = 0 := by
      rw [hform]
      exact Nat.mul_mod_left _ _
    have hstep : collatzT (2 ^ (c' + 1) * m) = 2 ^ c' * m := by
      rw [collatzT_of_even heven, hform]
      exact Nat.mul_div_cancel _ (by norm_num)
    rw [Function.iterate_succ_apply, hstep, ih c' (by omega)]
    congr 2
    omega

theorem not_three_dvd_syr (x : ℕ) : ¬ 3 ∣ syr x := by
  intro h
  have h1 := two_pow_mul_syr x
  have h2 : 3 ∣ 3 * x + 1 := by
    rw [← h1]
    exact Dvd.dvd.mul_left h _
  omega

theorem syr_le_two_mul {x : ℕ} (hx : ¬ 2 ∣ x) : syr x ≤ 2 * x := by
  have h1 := two_pow_mul_syr x
  have he : 1 ≤ padicValNat 2 (3 * x + 1) := one_le_expo hx 0
  have h2 : 2 * syr x ≤ 2 ^ padicValNat 2 (3 * x + 1) * syr x :=
    Nat.mul_le_mul_right _ (by
      calc 2 = 2 ^ 1 := by norm_num
        _ ≤ 2 ^ padicValNat 2 (3 * x + 1) := Nat.pow_le_pow_right (by norm_num) he)
  omega

/-- The odd sources of a prefix of the shortcut orbit of `n ≥ 1` with no repeat. With `n'` the
odd part of `n`, there is a number `F` of odd terms `syr^[k] n'`, `k < F`, all distinct, with
at least as many of them as odd terms in the prefix, and with no more runs than the prefix. -/
theorem exists_odd_sources {n t : ℕ} (hn : 1 ≤ n) (hrep : NoRepeatBefore n t) :
    ∃ n' F : ℕ, ¬ 2 ∣ n' ∧ n' ≤ n ∧ oddCount n t ≤ F ∧
      (1 ≤ F → 1 + gapCount n' (F - 1) ≤ runCount n t) ∧
      ∀ k < F, ∀ k' < F, syr^[k] n' = syr^[k'] n' → k = k' := by
  obtain ⟨n', hn', hodd⟩ := exists_odd_cofactor (n := n) (by omega)
  obtain ⟨α, hα⟩ : ∃ α, padicValNat 2 n = α := ⟨_, rfl⟩
  rw [hα] at hn'
  have hle : n' ≤ n := by
    have h1 : n' ≤ 2 ^ α * n' := Nat.le_mul_of_pos_left n' (by positivity)
    omega
  have h0s : collatzT^[α] n = n' := by
    have h := collatzT_iterate_two_pow_mul n' α α le_rfl
    rw [Nat.sub_self, pow_zero, one_mul, ← hn'] at h
    exact h
  have hshift : ∀ s : ℕ, collatzT^[α + s] n = collatzT^[s] n' := by
    intro s
    rw [Nat.add_comm α s, Function.iterate_add_apply collatzT s α n, h0s]
  have hearly : ∀ s < α, ¬ Odd (collatzT^[s] n) := by
    intro s hs
    have h := collatzT_iterate_two_pow_mul n' s α hs.le
    rw [← hn'] at h
    obtain ⟨c, hc⟩ : ∃ c, α - s = c + 1 := ⟨α - s - 1, by omega⟩
    rw [h, hc, pow_succ, Nat.not_odd_iff_even, even_iff_two_dvd]
    exact Dvd.dvd.mul_right (Dvd.intro_left _ rfl) _
  have hstate : ∀ k, collatzT^[α + expoSum n' k] n = syr^[k] n' := fun k => by
    rw [hshift, collatzT_iterate_expoSum hodd k]
  have hexF : ∃ k, t ≤ α + expoSum n' k := ⟨t, by
    have := le_expoSum hodd t
    omega⟩
  classical
  obtain ⟨F, hF, hFmin⟩ : ∃ F, t ≤ α + expoSum n' F ∧ ∀ k < F, α + expoSum n' k < t :=
    ⟨Nat.find hexF, Nat.find_spec hexF, fun k hk => Nat.lt_of_not_le (Nat.find_min hexF hk)⟩
  have e0 : expoSum n' 0 = 0 := by simp [expoSum]
  have hoddtime : ∀ s, s < t → Odd (collatzT^[s] n) → ∃ k < F, s = α + expoSum n' k := by
    intro s hst hso
    have hsα : α ≤ s := by
      by_contra hcon
      exact hearly s (by omega) hso
    obtain ⟨s0, rfl⟩ : ∃ s0, s = α + s0 := ⟨s - α, by omega⟩
    rw [hshift] at hso
    obtain ⟨r, _, c, hc, hval⟩ := exists_normal_form hodd (le_expoSum hodd s0)
    rw [hval] at hso
    have hc0 : c = 0 := by
      by_contra hcne
      obtain ⟨c', rfl⟩ : ∃ c', c = c' + 1 := ⟨c - 1, by omega⟩
      rw [pow_succ, mul_assoc] at hso
      exact (Nat.not_even_iff_odd.mpr hso)
        (even_iff_two_dvd.mpr (Dvd.dvd.mul_left (Dvd.intro _ rfl) _))
    subst hc0
    refine ⟨r, ?_, by omega⟩
    by_contra hrF
    have h1 := expoSum_mono n' (Nat.le_of_not_lt hrF)
    omega
  have hO : oddCount n t ≤ F := by
    unfold oddCount
    have hsub : {s : ℕ | s < t ∧ Odd (collatzT^[s] n)} ⊆
        ↑((Finset.range F).image fun k => α + expoSum n' k) := by
      intro s hs
      obtain ⟨k, hk, rfl⟩ := hoddtime s hs.1 hs.2
      exact Finset.mem_coe.mpr (Finset.mem_image.mpr ⟨k, Finset.mem_range.mpr hk, rfl⟩)
    calc Set.ncard {s : ℕ | s < t ∧ Odd (collatzT^[s] n)}
        ≤ Set.ncard (↑((Finset.range F).image fun k => α + expoSum n' k) : Set ℕ) :=
          Set.ncard_le_ncard hsub (Finset.finite_toSet _)
      _ = ((Finset.range F).image fun k => α + expoSum n' k).card := Set.ncard_coe_finset _
      _ ≤ (Finset.range F).card := Finset.card_image_le
      _ = F := Finset.card_range F
  have hdist : ∀ k < F, ∀ k' < F, syr^[k] n' = syr^[k'] n' → k = k' := by
    intro k hk k' hk' heq
    have h1 : collatzT^[α + expoSum n' k] n = collatzT^[α + expoSum n' k'] n := by
      rw [hstate, hstate, heq]
    have h2 : α + expoSum n' k = α + expoSum n' k' := hrep (hFmin k hk) (hFmin k' hk') h1
    by_contra hne
    rcases Nat.lt_or_gt_of_ne hne with h3 | h3
    · have := expoSum_lt hodd h3
      omega
    · have := expoSum_lt hodd h3
      omega
  have hR : 1 ≤ F → 1 + gapCount n' (F - 1) ≤ runCount n t := by
    intro hF1
    unfold gapCount runCount
    have hstart0 : IsRunStart n α := by
      refine ⟨?_, ?_⟩
      · rw [h0s]
        exact Nat.odd_iff.mpr (by omega)
      · rcases Nat.eq_zero_or_pos α with h0 | h0
        · exact Or.inl h0
        · exact Or.inr (hearly (α - 1) (by omega))
    have hstartk : ∀ k, k < F - 1 → 1 < expo n' k →
        IsRunStart n (α + expoSum n' (k + 1)) := by
      intro k hk hgap
      refine ⟨?_, Or.inr ?_⟩
      · rw [hstate]
        exact Nat.odd_iff.mpr (by
          have := not_two_dvd_iterate_syr hodd (k + 1)
          omega)
      · have hprev : α + expoSum n' (k + 1) - 1 = α + (expoSum n' k + (expo n' k - 1)) := by
          rw [expoSum_succ]
          omega
        rw [hprev, hshift, collatzT_iterate_expoSum_add hodd k (by omega) (by omega)]
        have he : expo n' k - (expo n' k - 1) = 1 := by omega
        rw [he, pow_one, Nat.not_odd_iff_even]
        exact even_two_mul _
    have hsub : insert α ((fun k => α + expoSum n' (k + 1)) ''
        {k : ℕ | k < F - 1 ∧ 1 < expo n' k}) ⊆ {s : ℕ | s < t ∧ IsRunStart n s} := by
      intro s hs
      rcases Set.mem_insert_iff.mp hs with rfl | ⟨k, ⟨hk, hgap⟩, rfl⟩
      · have h := hFmin 0 (by omega)
        exact ⟨by omega, hstart0⟩
      · exact ⟨hFmin (k + 1) (by omega), hstartk k hk hgap⟩
    have hfin : {s : ℕ | s < t ∧ IsRunStart n s}.Finite :=
      (Set.finite_Iio t).subset fun s hs => hs.1
    have hinjf : Set.InjOn (fun k => α + expoSum n' (k + 1))
        {k : ℕ | k < F - 1 ∧ 1 < expo n' k} := by
      intro k _ k' _ heq
      have heq' : α + expoSum n' (k + 1) = α + expoSum n' (k' + 1) := heq
      by_contra hne
      rcases Nat.lt_or_gt_of_ne hne with h3 | h3
      · have := expoSum_lt hodd (show k + 1 < k' + 1 by omega)
        omega
      · have := expoSum_lt hodd (show k' + 1 < k + 1 by omega)
        omega
    have hGfin : {k : ℕ | k < F - 1 ∧ 1 < expo n' k}.Finite :=
      (Set.finite_Iio (F - 1)).subset fun k hk => hk.1
    have hnotmem : α ∉ (fun k => α + expoSum n' (k + 1)) ''
        {k : ℕ | k < F - 1 ∧ 1 < expo n' k} := by
      rintro ⟨k, _, hk⟩
      have h1 := le_expoSum hodd (k + 1)
      have hk' : α + expoSum n' (k + 1) = α := hk
      omega
    calc 1 + Set.ncard {k : ℕ | k < F - 1 ∧ 1 < expo n' k}
        = Set.ncard ((fun k => α + expoSum n' (k + 1)) ''
            {k : ℕ | k < F - 1 ∧ 1 < expo n' k}) + 1 := by
          rw [hinjf.ncard_image, Nat.add_comm]
      _ = Set.ncard (insert α ((fun k => α + expoSum n' (k + 1)) ''
            {k : ℕ | k < F - 1 ∧ 1 < expo n' k})) :=
          (Set.ncard_insert_of_notMem hnotmem (hGfin.image _)).symm
      _ ≤ Set.ncard {s : ℕ | s < t ∧ IsRunStart n s} := Set.ncard_le_ncard hsub hfin
  exact ⟨n', F, hodd, hle, hO, hR, hdist⟩

/-- The record of a prefix without repeat that has at least two odd terms: an odd `y` prime to
3, at most `2 n`, with `F'` distinct odd terms, one fewer than the prefix at most, and no more
runs than the prefix. -/
theorem exists_record {n t : ℕ} (hn : 1 ≤ n) (hrep : NoRepeatBefore n t)
    (hO2 : 2 ≤ oddCount n t) :
    ∃ y F' : ℕ, ¬ 2 ∣ y ∧ ¬ 3 ∣ y ∧ y ≤ 2 * n ∧ 1 ≤ F' ∧ oddCount n t ≤ F' + 1 ∧
      1 + gapCount y (F' - 1) ≤ runCount n t ∧
      ∀ k < F', ∀ k' < F', syr^[k] y = syr^[k'] y → k = k' := by
  obtain ⟨n', F, hodd, hle, hO, hR, hdist⟩ := exists_odd_sources hn hrep
  by_cases h3 : 3 ∣ n'
  · refine ⟨syr n', F - 1, not_two_dvd_iterate_syr hodd 1, not_three_dvd_syr n', ?_, by omega,
      by omega, ?_, ?_⟩
    · have := syr_le_two_mul hodd
      omega
    · have hRF := hR (by omega)
      have hg : gapCount (syr n') (F - 1 - 1) ≤ gapCount n' (F - 1) := by
        unfold gapCount
        have hinj : Set.InjOn (fun k : ℕ => k + 1)
            {k : ℕ | k < F - 1 - 1 ∧ 1 < expo (syr n') k} :=
          fun a _ b _ h => Nat.succ_injective h
        have himg : (fun k : ℕ => k + 1) '' {k : ℕ | k < F - 1 - 1 ∧ 1 < expo (syr n') k} ⊆
            {k : ℕ | k < F - 1 ∧ 1 < expo n' k} := by
          rintro _ ⟨k, ⟨hk, hgap⟩, rfl⟩
          have h1 : k + 1 < F - 1 := by omega
          have h2 : 1 < expo n' (k + 1) := by
            rw [expo_succ]
            exact hgap
          exact ⟨h1, h2⟩
        rw [← hinj.ncard_image]
        exact Set.ncard_le_ncard himg ((Set.finite_Iio (F - 1)).subset fun k hk => hk.1)
      omega
    · intro k hk k' hk' heq
      have h1 : syr^[k + 1] n' = syr^[k' + 1] n' := by
        rw [Function.iterate_succ_apply, Function.iterate_succ_apply]
        exact heq
      have := hdist (k + 1) (by omega) (k' + 1) (by omega) h1
      omega
  · exact ⟨n', F, hodd, h3, by omega, by omega, by omega, hR (by omega), hdist⟩

end Reduction

#check @Reduction.exists_record
#print axioms Reduction.exists_record

/-! ### Section 3: a nonperiodic parent -/

namespace Reduction

/-- If `3u + 1 = 2^f w` with `w` odd, then `syr u = w`. -/
theorem syr_eq_of_mul {u f w : ℕ} (hw : ¬ 2 ∣ w) (h : 3 * u + 1 = 2 ^ f * w) : syr u = w := by
  have hw0 : w ≠ 0 := by
    rintro rfl
    exact hw (dvd_zero 2)
  unfold syr
  rw [h, padicValNat.mul (by positivity) hw0, padicValNat.prime_pow,
    padicValNat.eq_zero_of_not_dvd hw, Nat.add_zero]
  exact Nat.mul_div_cancel_left w (by positivity)

/-- A parent from an exponent: if `2^e y ≡ 4 or 7 (mod 9)` with `y` odd and `e ≥ 1`, then
`t = (2^e y - 1)/3` is odd, prime to 3, and `syr t = y`. -/
theorem parent_of_mod_nine {y e : ℕ} (hy : ¬ 2 ∣ y) (he : 1 ≤ e)
    (h9 : 2 ^ e * y % 9 = 4 ∨ 2 ^ e * y % 9 = 7) :
    ∃ t : ℕ, 3 * t + 1 = 2 ^ e * y ∧ ¬ 2 ∣ t ∧ ¬ 3 ∣ t ∧ syr t = y := by
  obtain ⟨t, ht⟩ : ∃ t, 3 * t + 1 = 2 ^ e * y := ⟨(2 ^ e * y - 1) / 3, by omega⟩
  have heven : 2 ∣ 2 ^ e * y := Dvd.dvd.mul_right (dvd_pow_self 2 (by omega)) y
  exact ⟨t, ht, by omega, by omega, syr_eq_of_mul hy ht⟩

/-- An odd `y` prime to 3 has two exponents up to 6 that give parents prime to 3. -/
theorem exists_two_parent_exponents {y : ℕ} (hy2 : ¬ 2 ∣ y) (hy3 : ¬ 3 ∣ y) :
    ∃ e1 e2 : ℕ, 1 ≤ e1 ∧ e1 < e2 ∧ e2 ≤ 6 ∧
      (2 ^ e1 * y % 9 = 4 ∨ 2 ^ e1 * y % 9 = 7) ∧
      (2 ^ e2 * y % 9 = 4 ∨ 2 ^ e2 * y % 9 = 7) := by
  have h9 : y % 9 = 1 ∨ y % 9 = 2 ∨ y % 9 = 4 ∨ y % 9 = 5 ∨ y % 9 = 7 ∨ y % 9 = 8 := by omega
  rcases h9 with h | h | h | h | h | h
  · exact ⟨2, 4, by norm_num, by norm_num, by norm_num, by omega, by omega⟩
  · exact ⟨1, 3, by norm_num, by norm_num, by norm_num, by omega, by omega⟩
  · exact ⟨2, 6, by norm_num, by norm_num, by norm_num, by omega, by omega⟩
  · exact ⟨3, 5, by norm_num, by norm_num, by norm_num, by omega, by omega⟩
  · exact ⟨4, 6, by norm_num, by norm_num, by norm_num, by omega, by omega⟩
  · exact ⟨1, 5, by norm_num, by norm_num, by norm_num, by omega, by omega⟩

/-- Two periodic parents of one number are equal. -/
theorem parents_not_both_periodic {t t' y k k' : ℕ} (ht : syr t = y) (ht' : syr t' = y)
    (hk : 1 ≤ k) (hk' : 1 ≤ k') (hper : syr^[k] t = t) (hper' : syr^[k'] t' = t') :
    t = t' := by
  obtain ⟨a, rfl⟩ : ∃ a, k = a + 1 := ⟨k - 1, by omega⟩
  obtain ⟨b, rfl⟩ : ∃ b, k' = b + 1 := ⟨k' - 1, by omega⟩
  have hta : syr^[a] y = t := by
    rw [← ht, ← Function.iterate_succ_apply]
    exact hper
  have htb : syr^[b] y = t' := by
    rw [← ht', ← Function.iterate_succ_apply]
    exact hper'
  have hyk : syr^[a + 1] y = y := by
    rw [Function.iterate_succ_apply', hta, ht]
  have hyk' : syr^[b + 1] y = y := by
    rw [Function.iterate_succ_apply', htb, ht']
  have h1 : syr^[(a + 1) * b] y = y := by
    rw [Function.iterate_mul]
    exact Function.iterate_fixed hyk b
  have h2 : syr^[(b + 1) * a] y = y := by
    rw [Function.iterate_mul]
    exact Function.iterate_fixed hyk' a
  have e1 : syr^[a + (a + 1) * b] y = t := by
    rw [Function.iterate_add_apply, h1, hta]
  have e2 : syr^[b + (b + 1) * a] y = t' := by
    rw [Function.iterate_add_apply, h2, htb]
  have e3 : a + (a + 1) * b = b + (b + 1) * a := by ring
  rw [← e1, ← e2, e3]

/-- Every odd `y` prime to 3 has an odd parent `t`, prime to 3 and below `2^6 y`, that is not
periodic for the accelerated map. -/
theorem exists_nonperiodic_parent {y : ℕ} (hy2 : ¬ 2 ∣ y) (hy3 : ¬ 3 ∣ y) :
    ∃ t : ℕ, ¬ 2 ∣ t ∧ ¬ 3 ∣ t ∧ syr t = y ∧ t < 2 ^ 6 * y ∧
      ∀ k : ℕ, 1 ≤ k → syr^[k] t ≠ t := by
  obtain ⟨e1, e2, he1, he12, he2, h1, h2⟩ := exists_two_parent_exponents hy2 hy3
  obtain ⟨t1, ht1, ht1o, ht1u, hs1⟩ := parent_of_mod_nine hy2 he1 h1
  obtain ⟨t2, ht2, ht2o, ht2u, hs2⟩ := parent_of_mod_nine hy2 (by omega) h2
  have hy0 : 0 < y := Nat.pos_of_ne_zero (by
    rintro rfl
    exact hy2 (dvd_zero 2))
  have hne : t1 ≠ t2 := by
    intro heq
    have h3 : 2 ^ e1 * y = 2 ^ e2 * y := by rw [← ht1, ← ht2, heq]
    have h4 : 2 ^ e1 = 2 ^ e2 := Nat.eq_of_mul_eq_mul_right hy0 h3
    have h5 : e1 = e2 := Nat.pow_right_injective (le_refl 2) h4
    omega
  have hb1 : t1 < 2 ^ 6 * y := by
    have h3 : 2 ^ e1 * y ≤ 2 ^ 6 * y :=
      Nat.mul_le_mul_right _ (Nat.pow_le_pow_right (by norm_num) (by omega))
    omega
  have hb2 : t2 < 2 ^ 6 * y := by
    have h3 : 2 ^ e2 * y ≤ 2 ^ 6 * y :=
      Nat.mul_le_mul_right _ (Nat.pow_le_pow_right (by norm_num) he2)
    omega
  by_cases hp1 : ∀ k : ℕ, 1 ≤ k → syr^[k] t1 ≠ t1
  · exact ⟨t1, ht1o, ht1u, hs1, hb1, hp1⟩
  · refine ⟨t2, ht2o, ht2u, hs2, hb2, fun k' hk' hper' => ?_⟩
    obtain ⟨k, hk⟩ := not_forall.mp hp1
    obtain ⟨hk1, hper⟩ := Classical.not_imp.mp hk
    exact hne (parents_not_both_periodic hs1 hs2 hk1 hk' (not_not.mp hper) hper')

end Reduction

#check @Reduction.exists_nonperiodic_parent
#print axioms Reduction.exists_nonperiodic_parent

/-! ### Section 3: the padding to an exact bit length -/

namespace Reduction

theorem two_pow_add_three (n : ℕ) : 2 ^ (n + 3) = 8 * 2 ^ n := by
  rw [pow_add]
  ring

/-- The scale of the padding: an `s ≥ 9` with `2^s v < 9 · 2^h` and
`9 · 2^(h-1) + 2^(s-3) + 3 ≤ 2^s v`. -/
theorem exists_padding_scale {v h : ℕ} (hv2 : ¬ 2 ∣ v) (hv3 : ¬ 3 ∣ v)
    (hh : bitLength v + 12 ≤ h) :
    ∃ s : ℕ, 9 ≤ s ∧ 2 ^ s * v < 9 * 2 ^ h ∧
      9 * 2 ^ (h - 1) + 2 ^ (s - 3) + 3 ≤ 2 ^ s * v := by
  have hv0 : v ≠ 0 := by
    rintro rfl
    exact hv2 (dvd_zero 2)
  have hv1 : 1 ≤ v := Nat.one_le_iff_ne_zero.mpr hv0
  have hvlt : v < 2 ^ bitLength v := lt_two_pow_bitLength v
  have hP0 : 0 < 2 ^ (h - 1) := by positivity
  have e8 : 2 ^ (h + 2) = 8 * 2 ^ (h - 1) := by
    obtain ⟨g, rfl⟩ : ∃ g, h = g + 1 := ⟨h - 1, by omega⟩
    rw [Nat.add_sub_cancel, show g + 1 + 2 = g + 3 by omega, two_pow_add_three]
  have e2 : 2 ^ h = 2 * 2 ^ (h - 1) := by
    obtain ⟨g, rfl⟩ : ∃ g, h = g + 1 := ⟨h - 1, by omega⟩
    rw [Nat.add_sub_cancel, pow_succ]
    ring
  have hex : ∃ s, 9 * 2 ^ (h - 1) < 2 ^ s * v := by
    refine ⟨h + 3, ?_⟩
    have h1 : 2 ^ (h + 3) = 2 * 2 ^ (h + 2) := by
      rw [show h + 3 = h + 2 + 1 by omega, pow_succ]
      ring
    have h2 : 2 ^ (h + 3) * 1 ≤ 2 ^ (h + 3) * v := Nat.mul_le_mul_left _ hv1
    omega
  classical
  obtain ⟨s, hs, hsmin⟩ : ∃ s, 9 * 2 ^ (h - 1) < 2 ^ s * v ∧
      ∀ r < s, 2 ^ r * v ≤ 9 * 2 ^ (h - 1) :=
    ⟨Nat.find hex, Nat.find_spec hex, fun r hr => Nat.le_of_not_lt (Nat.find_min hex hr)⟩
  have hs15 : 15 ≤ s := by
    by_contra hcon
    have h1 : 2 ^ s * v < 2 ^ s * 2 ^ bitLength v :=
      (Nat.mul_lt_mul_left (by positivity)).mpr hvlt
    have h2 : 2 ^ s * 2 ^ bitLength v ≤ 2 ^ (h + 2) := by
      rw [← pow_add]
      exact Nat.pow_le_pow_right (by norm_num) (by omega)
    omega
  obtain ⟨σ, rfl⟩ : ∃ σ, s = σ + 3 := ⟨s - 3, by omega⟩
  have hQ : 2 ^ 12 ≤ 2 ^ σ := Nat.pow_le_pow_right (by norm_num) (by omega)
  have eX : 2 ^ (σ + 3) = 8 * 2 ^ σ := two_pow_add_three σ
  have hmin := hsmin (σ + 2) (by omega)
  have eX2 : 2 ^ (σ + 2) = 4 * 2 ^ σ := by
    rw [pow_add]
    ring
  have hupper : 2 ^ (σ + 3) * v < 9 * 2 ^ h := by
    have hle : 2 ^ (σ + 3) * v ≤ 9 * 2 ^ h := by
      have h1 : 2 ^ (σ + 3) * v = 2 * (2 ^ (σ + 2) * v) := by
        rw [eX, eX2]
        ring
      omega
    have hne : 2 ^ (σ + 3) * v ≠ 9 * 2 ^ h := by
      intro heq
      have hdvd : 3 ∣ 2 ^ (σ + 3) * v := by
        rw [heq]
        exact Dvd.dvd.mul_right (by norm_num) _
      rcases (Nat.Prime.dvd_mul Nat.prime_three).mp hdvd with h3 | h3
      · have := Nat.Prime.dvd_of_dvd_pow Nat.prime_three h3
        omega
      · exact hv3 h3
    omega
  refine ⟨σ + 3, by omega, hupper, ?_⟩
  rw [Nat.add_sub_cancel]
  rcases Nat.lt_or_ge (h + 2) (σ + 3) with hcase | hcase
  · -- then v = 1 and σ = h
    have hpow : 2 ^ (h + 2) ≤ 2 ^ (σ + 2) := Nat.pow_le_pow_right (by norm_num) (by omega)
    have h1 : 2 ^ (h + 2) * v ≤ 2 ^ (σ + 2) * v := Nat.mul_le_mul_right v hpow
    have h2 : 2 ^ (h - 1) * (8 * v) ≤ 2 ^ (h - 1) * 9 := by
      calc 2 ^ (h - 1) * (8 * v) = 2 ^ (h + 2) * v := by
            rw [e8]
            ring
        _ ≤ 2 ^ (σ + 2) * v := h1
        _ ≤ 9 * 2 ^ (h - 1) := hmin
        _ = 2 ^ (h - 1) * 9 := by ring
    have h3 : 8 * v ≤ 9 := Nat.le_of_mul_le_mul_left h2 hP0
    have hv_eq : v = 1 := by omega
    subst hv_eq
    have h4 : 2 ^ (σ + 2) < 2 ^ (h + 3) := by
      have h5 : 2 ^ (h + 3) = 2 * 2 ^ (h + 2) := by
        rw [show h + 3 = h + 2 + 1 by omega, pow_succ]
        ring
      omega
    have h6 := (Nat.pow_lt_pow_iff_right (by norm_num)).mp h4
    have hσ : σ = h := by omega
    subst hσ
    omega
  · -- the common factor `2^σ`
    obtain ⟨c, hc⟩ : ∃ c, h - 1 = σ + c := ⟨h - 1 - σ, by omega⟩
    have eP : 2 ^ (h - 1) = 2 ^ σ * 2 ^ c := by rw [hc, pow_add]
    have hQ0 : 0 < 2 ^ σ := by positivity
    have hlt : 2 ^ σ * (9 * 2 ^ c) < 2 ^ σ * (8 * v) := by
      calc 2 ^ σ * (9 * 2 ^ c) = 9 * 2 ^ (h - 1) := by
            rw [eP]
            ring
        _ < 2 ^ (σ + 3) * v := hs
        _ = 2 ^ σ * (8 * v) := by
            rw [eX]
            ring
    have hlt' : 9 * 2 ^ c < 8 * v := Nat.lt_of_mul_lt_mul_left hlt
    have hm : 9 * 2 ^ c + 2 ≤ 8 * v := by
      by_contra hcon
      rcases Nat.eq_zero_or_pos c with hc0 | hc0
      · rw [hc0, pow_zero] at hlt' hcon
        omega
      · obtain ⟨c', rfl⟩ : ∃ c', c = c' + 1 := ⟨c - 1, by omega⟩
        rw [pow_succ] at hlt' hcon
        omega
    have h3 := Nat.mul_le_mul_left (2 ^ σ) hm
    rw [eP, eX]
    nlinarith

theorem exists_exponent_mod_nine : ∀ a c : Fin 9, a.val % 3 ≠ 0 → c.val % 3 ≠ 0 →
    ∃ i : Fin 6, (a.val * 2 ^ i.val + 3) % 9 = c.val := by decide

/-- **The padding.** For an odd `v` prime to 3 and `h ≥ b(v) + 12` there is an odd `u` of
exactly `h` bits with `S(S(u)) = v`. -/
theorem exists_padding {v h : ℕ} (hv2 : ¬ 2 ∣ v) (hv3 : ¬ 3 ∣ v)
    (hh : bitLength v + 12 ≤ h) :
    ∃ u : ℕ, ¬ 2 ∣ u ∧ bitLength u = h ∧ syr (syr u) = v := by
  obtain ⟨s, hs9, hupper, hslack⟩ := exists_padding_scale hv2 hv3 hh
  have h3pow : ∀ n : ℕ, ¬ 3 ∣ 2 ^ n := fun n hdvd => by
    have := Nat.Prime.dvd_of_dvd_pow Nat.prime_three hdvd
    omega
  have ha : (2 ^ (s - 8) % 9) % 3 ≠ 0 := by
    have := h3pow (s - 8)
    omega
  have hc : (2 ^ s * v % 9) % 3 ≠ 0 := by
    have h1 : ¬ 3 ∣ 2 ^ s * v := fun hdvd => by
      rcases (Nat.Prime.dvd_mul Nat.prime_three).mp hdvd with h | h
      · exact h3pow s h
      · exact hv3 h
    omega
  obtain ⟨i, hi⟩ := exists_exponent_mod_nine ⟨2 ^ (s - 8) % 9, Nat.mod_lt _ (by norm_num)⟩
    ⟨2 ^ s * v % 9, Nat.mod_lt _ (by norm_num)⟩ ha hc
  have hi' : (2 ^ (s - 8) % 9 * 2 ^ i.val + 3) % 9 = 2 ^ s * v % 9 := hi
  have hi6 : i.val < 6 := i.isLt
  obtain ⟨e, he⟩ : ∃ e, e = 8 - i.val := ⟨_, rfl⟩
  obtain ⟨f, hf⟩ : ∃ f, f = s - e := ⟨_, rfl⟩
  have hfe : s = e + f := by omega
  have hf1 : 1 ≤ f := by omega
  have he3 : 3 ≤ e := by omega
  have hfpow : 2 ^ f = 2 ^ (s - 8) * 2 ^ i.val := by
    rw [← pow_add]
    congr 1
    omega
  have hmod : (2 ^ f + 3) % 9 = 2 ^ s * v % 9 := by
    rw [hfpow, ← hi']
    exact (((Nat.mod_modEq (2 ^ (s - 8)) 9).mul_right (2 ^ i.val)).add_right 3).symm
  have hXf : 2 ^ s * v = 2 ^ f * (2 ^ e * v) := by
    rw [hfe, pow_add]
    ring
  have hsf : 2 ^ f ≤ 2 ^ (s - 3) := Nat.pow_le_pow_right (by norm_num) (by omega)
  have hP0 : 0 < 2 ^ (h - 1) := by positivity
  have hf0 : 0 < 2 ^ f := by positivity
  obtain ⟨X, hX⟩ : ∃ X, X = 2 ^ s * v := ⟨_, rfl⟩
  rw [← hX] at hupper hslack hmod hXf
  obtain ⟨u, hu⟩ : ∃ u, 9 * u + 2 ^ f + 3 = X := ⟨(X - 2 ^ f - 3) / 9, by omega⟩
  have hY0 : 0 < 2 ^ e * v := by
    have hv0 : v ≠ 0 := by
      rintro rfl
      exact hv2 (dvd_zero 2)
    positivity
  obtain ⟨Y', hY'⟩ : ∃ Y', 2 ^ e * v = Y' + 1 := ⟨2 ^ e * v - 1, by omega⟩
  have hexp : 2 ^ f * (Y' + 1) = 2 ^ f * Y' + 2 ^ f := by ring
  have hfY : 2 ^ f * Y' = 9 * u + 3 := by
    rw [hY', hexp] at hXf
    omega
  have h3dvd : 3 ∣ 2 ^ f * Y' := by
    rw [hfY]
    exact ⟨3 * u + 1, by ring⟩
  obtain ⟨w, hw⟩ : 3 ∣ Y' := by
    rcases (Nat.Prime.dvd_mul Nat.prime_three).mp h3dvd with h | h
    · exact absurd h (h3pow f)
    · exact h
  have hw_eq : 3 * w + 1 = 2 ^ e * v := by
    rw [hY', hw]
  have hu_eq : 3 * u + 1 = 2 ^ f * w := by
    have h1 : 2 ^ f * (3 * w) = 3 * (2 ^ f * w) := by ring
    rw [hw, h1] at hfY
    omega
  have hwodd : ¬ 2 ∣ w := by
    have h1 : 2 ∣ 2 ^ e * v := Dvd.dvd.mul_right (dvd_pow_self 2 (by omega)) v
    omega
  have huodd : ¬ 2 ∣ u := by
    have h1 : 2 ∣ 2 ^ f * w := Dvd.dvd.mul_right (dvd_pow_self 2 (by omega)) w
    omega
  have e2 : 2 ^ h = 2 * 2 ^ (h - 1) := by
    obtain ⟨g, rfl⟩ : ∃ g, h = g + 1 := ⟨h - 1, by omega⟩
    rw [Nat.add_sub_cancel, pow_succ]
    ring
  have hulow : 2 ^ (h - 1) ≤ u := by omega
  have huupp : u < 2 ^ (h - 1 + 1) := by
    rw [Nat.sub_add_cancel (by omega)]
    omega
  refine ⟨u, huodd, ?_, ?_⟩
  · have hlog : Nat.log 2 u = h - 1 := Nat.log_eq_of_pow_le_of_lt_pow hulow huupp
    unfold bitLength
    omega
  · rw [syr_eq_of_mul hwodd hu_eq, syr_eq_of_mul hv2 hw_eq]

end Reduction

#check @Reduction.exists_padding
#print axioms Reduction.exists_padding

/-! ### Section 3: gap counts along a path, and the first maximizer -/

namespace Reduction

/-- The gap count splits along the orbit. -/
theorem gapCount_add (z a m : ℕ) :
    gapCount z (a + m) = gapCount z a + gapCount (syr^[a] z) m := by
  rw [gapCount_eq_gaps, gapCount_eq_gaps, gapCount_eq_gaps, word_add, gaps_append]

theorem gapCount_zero (z : ℕ) : gapCount z 0 = 0 := by
  rw [gapCount_eq_gaps]
  simp [word, gaps]

theorem gapCount_le_self (z m : ℕ) : gapCount z m ≤ m := by
  rw [gapCount_eq_gaps]
  have h := gaps_le_length (word m z)
  rwa [word_length] at h

theorem gapCount_le_succ (z m : ℕ) : gapCount z m ≤ gapCount z (m + 1) := by
  rw [gapCount_add]
  exact Nat.le_add_right _ _

theorem gapCount_succ_le (z m : ℕ) : gapCount z (m + 1) ≤ gapCount z m + 1 := by
  rw [gapCount_add]
  exact Nat.add_le_add_left (gapCount_le_self _ 1) _

/-- **The first maximizer.** Let `G` be a nondecreasing count with `G 0 = 0`, and
`D i = i - A (1 + G (i - 1))`. If `a (1 + G (F - 1)) < F + 1` with `1 < A < a`, and
`γ F ≥ 1` for `γ = 1 - A/a`, then the first maximizer `j` of `D` on `0, …, F` satisfies:
`1 ≤ j ≤ F`; every suffix that ends at `j` has positive score; the whole score
`j - A G (j - 1)` exceeds `γ j - 1 + A`; and `j > γ F - 1`. -/
theorem exists_first_maximizer {G : ℕ → ℕ} (hG0 : G 0 = 0) (hGmono : ∀ i, G i ≤ G (i + 1))
    {A a : ℝ} (hA : 1 < A) (hAa : A < a) {F : ℕ} (hF : 1 ≤ F)
    (hrec : a * (1 + (G (F - 1) : ℝ)) < (F : ℝ) + 1) (hγF : 1 ≤ (1 - A / a) * (F : ℝ)) :
    ∃ j : ℕ, 1 ≤ j ∧ j ≤ F ∧
      (∀ i < j, A * ((G (j - 1) : ℝ) - (G i : ℝ)) < (j : ℝ) - (i : ℝ)) ∧
      (1 - A / a) * (j : ℝ) - 1 + A < (j : ℝ) - A * (G (j - 1) : ℝ) ∧
      (1 - A / a) * (F : ℝ) - 1 < (j : ℝ) := by
  classical
  have hA0 : 0 < A := by linarith
  have ha0 : 0 < a := by linarith
  have hAa1 : A / a < 1 := (div_lt_one ha0).mpr hAa
  have hAa0 : 0 < A / a := div_pos hA0 ha0
  obtain ⟨D, hD⟩ : ∃ D : ℕ → ℝ, ∀ i, D i = (i : ℝ) - A * (1 + (G (i - 1) : ℝ)) :=
    ⟨_, fun _ => rfl⟩
  have hDF : (1 - A / a) * (F : ℝ) - A / a < D F := by
    rw [hD F]
    have h2 : A / a * (a * (1 + (G (F - 1) : ℝ))) < A / a * ((F : ℝ) + 1) :=
      mul_lt_mul_of_pos_left hrec hAa0
    have h3 : A / a * (a * (1 + (G (F - 1) : ℝ))) = A * (1 + (G (F - 1) : ℝ)) := by
      field_simp
    rw [h3] at h2
    linarith
  obtain ⟨i0, hi0, hmax0⟩ := Finset.exists_max_image (Finset.range (F + 1)) D
    ⟨0, Finset.mem_range.mpr (by omega)⟩
  have hex : ∃ i, i ≤ F ∧ ∀ k ≤ F, D k ≤ D i :=
    ⟨i0, by
      have := Finset.mem_range.mp hi0
      omega, fun k hk => hmax0 k (Finset.mem_range.mpr (by omega))⟩
  obtain ⟨j, ⟨hjF, hjmax⟩, hjmin⟩ : ∃ j, (j ≤ F ∧ ∀ k ≤ F, D k ≤ D j) ∧
      ∀ i < j, ¬ (i ≤ F ∧ ∀ k ≤ F, D k ≤ D i) :=
    ⟨Nat.find hex, Nat.find_spec hex, fun i hi => Nat.find_min hex hi⟩
  have hlt : ∀ i < j, D i < D j := by
    intro i hi
    by_contra hcon
    exact hjmin i hi ⟨by omega, fun k hk => (hjmax k hk).trans (not_lt.mp hcon)⟩
  have hDj : (1 - A / a) * (F : ℝ) - A / a < D j := lt_of_lt_of_le hDF (hjmax F le_rfl)
  have hDle : ∀ i, D i ≤ (i : ℝ) - A := by
    intro i
    rw [hD i]
    have hG : (0 : ℝ) ≤ (G (i - 1) : ℝ) := Nat.cast_nonneg _
    have h1 := mul_nonneg hA0.le hG
    linarith
  have hjpos : (0 : ℝ) < (j : ℝ) := by
    have h1 := hDle j
    linarith
  have hj1 : 1 ≤ j := by exact_mod_cast hjpos
  have hjFr : (j : ℝ) ≤ (F : ℝ) := by exact_mod_cast hjF
  have hγ0 : 0 < 1 - A / a := by linarith
  have hγj : (1 - A / a) * (j : ℝ) ≤ (1 - A / a) * (F : ℝ) :=
    mul_le_mul_of_nonneg_left hjFr hγ0.le
  have hDjval := hD j
  refine ⟨j, hj1, hjF, ?_, ?_, ?_⟩
  · intro i hi
    rcases Nat.eq_zero_or_pos i with h0 | h0
    · have key : A * (G (j - 1) : ℝ) < (j : ℝ) := by linarith
      rw [h0, hG0]
      simpa using key
    · have h1 := hlt i hi
      rw [hD i, hD j] at h1
      have hmono : (G (i - 1) : ℝ) ≤ (G i : ℝ) := by
        have h2 := hGmono (i - 1)
        rw [Nat.sub_add_cancel h0] at h2
        exact_mod_cast h2
      have h3 := mul_nonneg hA0.le (sub_nonneg.mpr hmono)
      linarith
  · linarith
  · have h1 := hDle j
    linarith

end Reduction

#check @Reduction.exists_first_maximizer
#print axioms Reduction.exists_first_maximizer

/-! ### Section 3: a padded start is counted -/

namespace Reduction

/-- **A padded start is counted.** The path of `u` is `u, w, syr x, …, t, y, …`: two padding
steps, the incoming path of `x` from its second term to the parent `t` of `y` (`p` terms), and
the core of `j` odd terms from `y`. If the core is distinct with positive suffix scores, `t` is
not periodic, the prefix gap counts of `x` are within `W` of half the length, the number
`q = j + p + 2` of odd terms is in the window of `u`, and the score of the core exceeds
`A W + 3A - 3 + (A/2 - 1)₊ p`, then `u` is counted at `(A, L)`. -/
theorem isCounted_of_path {A : ℝ} {L y j t x p u W : ℕ} (hA1 : 1 < A)
    (hj : 1 ≤ j)
    (hcore : ∀ k < j, ∀ k' < j, syr^[k] y = syr^[k'] y → k = k')
    (hsuffix : ∀ i < j,
      A * ((gapCount y (j - 1) : ℝ) - (gapCount y i : ℝ)) < (j : ℝ) - (i : ℝ))
    (ht : syr t = y) (htper : ∀ k : ℕ, 1 ≤ k → syr^[k] t ≠ t)
    (hp : 1 ≤ p) (hxp : syr^[p] x = t)
    (hgaps : ∀ l ≤ p, 2 * gaps (word l x) ≤ l + W ∧ l ≤ 2 * gaps (word l x) + W)
    (hu : ¬ 2 ∣ u) (huv : syr (syr u) = syr x)
    (hwin1 : L * bitLength u ≤ j + p + 2) (hwin2 : j + p + 2 ≤ L * (bitLength u + 1))
    (hscore : A * (W : ℝ) + 3 * A - 3 + max (A / 2 - 1) 0 * (p : ℝ) <
      (j : ℝ) - A * (gapCount y (j - 1) : ℝ)) :
    IsCounted A L u := by
  have hA0 : 0 < A := by linarith
  have hu2 : syr^[2] u = syr x := huv
  have huk : ∀ k, syr^[2 + k] u = syr^[1 + k] x := by
    intro k
    rw [Nat.add_comm 2 k, Function.iterate_add_apply syr k 2 u, hu2, Nat.add_comm 1 k,
      Function.iterate_succ_apply]
  have hut : syr^[p + 1] u = t := by
    have h := huk (p - 1)
    rw [show 2 + (p - 1) = p + 1 by omega, show 1 + (p - 1) = p by omega, hxp] at h
    exact h
  have hup2 : syr^[p + 2] u = y := by
    have e : syr^[p + 2] u = syr (syr^[p + 1] u) := Function.iterate_succ_apply' syr (p + 1) u
    rw [e, hut, ht]
  have huy : ∀ l, syr^[p + 2 + l] u = syr^[l] y := by
    intro l
    rw [Nat.add_comm (p + 2) l, Function.iterate_add_apply syr l (p + 2) u, hup2]
  have key : ∀ a b, a < b → b < j + p + 2 → syr^[a] u ≠ syr^[b] u := by
    intro a b hab hb heq
    rcases Nat.lt_or_ge a (p + 2) with ha | ha
    · obtain ⟨c, hc⟩ : ∃ c, b = c + 1 + a := ⟨b - a - 1, by omega⟩
      obtain ⟨r, hr⟩ : ∃ r, p + 1 = r + a := ⟨p + 1 - a, by omega⟩
      have hper : syr^[c + 1] (syr^[a] u) = syr^[a] u := by
        calc syr^[c + 1] (syr^[a] u) = syr^[c + 1 + a] u :=
              (Function.iterate_add_apply syr (c + 1) a u).symm
          _ = syr^[b] u := by rw [← hc]
          _ = syr^[a] u := heq.symm
      have htr : t = syr^[r] (syr^[a] u) := by
        calc t = syr^[p + 1] u := hut.symm
          _ = syr^[r + a] u := by rw [hr]
          _ = syr^[r] (syr^[a] u) := Function.iterate_add_apply syr r a u
      have hfinal : syr^[c + 1] t = t := by
        calc syr^[c + 1] t = syr^[c + 1] (syr^[r] (syr^[a] u)) := by rw [← htr]
          _ = syr^[c + 1 + r] (syr^[a] u) :=
              (Function.iterate_add_apply syr (c + 1) r (syr^[a] u)).symm
          _ = syr^[r + (c + 1)] (syr^[a] u) := by rw [Nat.add_comm (c + 1) r]
          _ = syr^[r] (syr^[c + 1] (syr^[a] u)) :=
              Function.iterate_add_apply syr r (c + 1) (syr^[a] u)
          _ = syr^[r] (syr^[a] u) := by rw [hper]
          _ = t := htr.symm
      exact htper (c + 1) (by omega) hfinal
    · obtain ⟨a', rfl⟩ : ∃ a', a = p + 2 + a' := ⟨a - (p + 2), by omega⟩
      obtain ⟨b', rfl⟩ : ∃ b', b = p + 2 + b' := ⟨b - (p + 2), by omega⟩
      rw [huy, huy] at heq
      have h1 := hcore a' (by omega) b' (by omega) heq
      omega
  have hdist : ∀ k < j + p + 2, ∀ k' < j + p + 2, syr^[k] u = syr^[k'] u → k = k' := by
    intro k hk k' hk' heq
    by_contra hne
    rcases Nat.lt_or_gt_of_ne hne with h | h
    · exact key k k' h hk' heq
    · exact key k' k h hk heq.symm
  refine ⟨Nat.odd_iff.mpr (by omega), j + p + 2, hwin1, hwin2,
    noRepeatBefore_consumedTime hu hdist (by omega), ?_⟩
  intro i hi
  have hq1 : j + p + 2 - 1 = 2 + (p + j - 1) := by omega
  rw [hq1]
  have F1 : ∀ m, gapCount u (2 + m) = gapCount u 2 + gapCount (syr x) m := fun m => by
    rw [gapCount_add, hu2]
  have F2 : ∀ m, gapCount x (1 + m) = gapCount x 1 + gapCount (syr x) m :=
    fun m => gapCount_add x 1 m
  have hxy : syr^[p + 1] x = y := by
    rw [Function.iterate_succ_apply', hxp, ht]
  have F3 : ∀ m, gapCount x (p + 1 + m) = gapCount x (p + 1) + gapCount y m := fun m => by
    rw [gapCount_add, hxy]
  have hU1 : gapCount u 1 ≤ 1 := gapCount_le_self u 1
  have hU2 : gapCount u 2 ≤ gapCount u 1 + 1 := gapCount_succ_le u 1
  have hXp : gapCount x (p + 1) ≤ gapCount x p + 1 := gapCount_succ_le x p
  have hUq : gapCount u (2 + (p + j - 1)) + gapCount x 1 =
      gapCount u 2 + gapCount x (p + 1) + gapCount y (j - 1) := by
    have h1 := F1 (p + j - 1)
    have h2 := F2 (p + j - 1)
    have h3 := F3 (j - 1)
    rw [show 1 + (p + j - 1) = p + 1 + (j - 1) by omega] at h2
    omega
  have hG : ∀ l ≤ p, 2 * gapCount x l ≤ l + W ∧ l ≤ 2 * gapCount x l + W := fun l hl => by
    rw [gapCount_eq_gaps]
    exact hgaps l hl
  have hd0 : 0 ≤ max (A / 2 - 1) 0 := le_max_right _ _
  have hd1 : A / 2 - 1 ≤ max (A / 2 - 1) 0 := le_max_left _ _
  obtain ⟨d, hddef⟩ : ∃ d : ℝ, d = max (A / 2 - 1) 0 := ⟨_, rfl⟩
  rw [← hddef] at hscore hd0 hd1
  have hmid : ∀ k, 1 ≤ k → k ≤ p →
      A * (((gapCount x (p + 1) : ℝ) + (gapCount y (j - 1) : ℝ)) - (gapCount x k : ℝ)) +
          2 * (A - 1) < (j : ℝ) + ((p : ℝ) - (k : ℝ)) + 1 := by
    intro k hk1 hkp
    obtain ⟨hp1, _⟩ := hG p le_rfl
    obtain ⟨_, hk2⟩ := hG k hkp
    have hnat : 2 * gapCount x (p + 1) + k ≤ 2 * gapCount x k + p + 2 * W + 2 := by omega
    have hreal : 2 * (gapCount x (p + 1) : ℝ) + (k : ℝ) ≤
        2 * (gapCount x k : ℝ) + (p : ℝ) + 2 * (W : ℝ) + 2 := by
      exact_mod_cast hnat
    have hkr : (k : ℝ) ≤ (p : ℝ) := by exact_mod_cast hkp
    have hk0 : (0 : ℝ) ≤ (k : ℝ) := Nat.cast_nonneg k
    have hprod1 := mul_le_mul_of_nonneg_left hreal hA0.le
    have hprod2 : (A / 2 - 1) * ((p : ℝ) - (k : ℝ)) ≤ d * (p : ℝ) := by
      calc (A / 2 - 1) * ((p : ℝ) - (k : ℝ)) ≤ d * ((p : ℝ) - (k : ℝ)) :=
            mul_le_mul_of_nonneg_right hd1 (by linarith)
        _ ≤ d * (p : ℝ) := mul_le_mul_of_nonneg_left (by linarith) hd0
    nlinarith
  have hUqr : (gapCount u (2 + (p + j - 1)) : ℝ) + (gapCount x 1 : ℝ) =
      (gapCount u 2 : ℝ) + (gapCount x (p + 1) : ℝ) + (gapCount y (j - 1) : ℝ) := by
    exact_mod_cast hUq
  have hmid1 := hmid 1 le_rfl hp
  push_cast at hmid1
  rcases Nat.lt_or_ge i 2 with hi2 | hi2
  · rcases Nat.eq_zero_or_pos i with h0 | h0
    · subst h0
      rw [gapCount_zero]
      have hU2r : (gapCount u 2 : ℝ) ≤ 2 := by
        exact_mod_cast (show gapCount u 2 ≤ 2 by omega)
      have hle : (gapCount u (2 + (p + j - 1)) : ℝ) ≤
          2 + ((gapCount x (p + 1) : ℝ) + (gapCount y (j - 1) : ℝ) - (gapCount x 1 : ℝ)) := by
        linarith
      have hprod := mul_le_mul_of_nonneg_left hle hA0.le
      push_cast
      linarith
    · have hi1 : i = 1 := by omega
      subst hi1
      have hU21 : (gapCount u 2 : ℝ) ≤ (gapCount u 1 : ℝ) + 1 := by exact_mod_cast hU2
      have hle : (gapCount u (2 + (p + j - 1)) : ℝ) - (gapCount u 1 : ℝ) ≤
          1 + ((gapCount x (p + 1) : ℝ) + (gapCount y (j - 1) : ℝ) - (gapCount x 1 : ℝ)) := by
        linarith
      have hprod := mul_le_mul_of_nonneg_left hle hA0.le
      push_cast
      linarith
  · obtain ⟨m, rfl⟩ : ∃ m, i = 2 + m := ⟨i - 2, by omega⟩
    have h1 := F1 m
    have h2 := F2 m
    have hnat : gapCount u (2 + (p + j - 1)) + gapCount x (1 + m) =
        gapCount u (2 + m) + gapCount x (p + 1) + gapCount y (j - 1) := by omega
    have hreal : (gapCount u (2 + (p + j - 1)) : ℝ) + (gapCount x (1 + m) : ℝ) =
        (gapCount u (2 + m) : ℝ) + (gapCount x (p + 1) : ℝ) + (gapCount y (j - 1) : ℝ) := by
      exact_mod_cast hnat
    rcases Nat.lt_or_ge m p with hmp | hmp
    · have hm := hmid (1 + m) (by omega) (by omega)
      have heq : (gapCount u (2 + (p + j - 1)) : ℝ) - (gapCount u (2 + m) : ℝ) =
          (gapCount x (p + 1) : ℝ) + (gapCount y (j - 1) : ℝ) - (gapCount x (1 + m) : ℝ) := by
        linarith
      rw [heq]
      push_cast
      push_cast at hm
      linarith
    · obtain ⟨i', rfl⟩ : ∃ i', m = p + i' := ⟨m - p, by omega⟩
      have h3 := F3 i'
      rw [show p + 1 + i' = 1 + (p + i') by omega] at h3
      have hs := hsuffix i' (by omega)
      have h3r : (gapCount x (1 + (p + i')) : ℝ) =
          (gapCount x (p + 1) : ℝ) + (gapCount y i' : ℝ) := by
        exact_mod_cast h3
      have heq : (gapCount u (2 + (p + j - 1)) : ℝ) - (gapCount u (2 + (p + i')) : ℝ) =
          (gapCount y (j - 1) : ℝ) - (gapCount y i' : ℝ) := by
        linarith
      rw [heq]
      push_cast
      linarith

end Reduction

#check @Reduction.isCounted_of_path
#print axioms Reduction.isCounted_of_path

/-! ### Section 3: the multiplicity, and the arithmetic of the constants -/

namespace Reduction

/-- At most `B + 2` odd numbers below `2^B` share one image under `syr`. -/
theorem card_syr_fiber_le (S : Finset ℕ) {B : ℕ} (hS : ∀ x ∈ S, ¬ 2 ∣ x ∧ x < 2 ^ B)
    (v : ℕ) : (S.filter fun x => syr x = v).card ≤ B + 2 := by
  have hmaps : ∀ x ∈ S.filter (fun x => syr x = v), expo x 0 ∈ Finset.range (B + 2) := by
    intro x hx
    obtain ⟨hxS, _⟩ := Finset.mem_filter.mp hx
    obtain ⟨hodd, hlt⟩ := hS x hxS
    have h1 : 2 ^ expo x 0 * syr x = 3 * x + 1 := two_pow_mul_syr x
    have hso : ¬ 2 ∣ syr x := not_two_dvd_iterate_syr hodd 1
    have hsyr1 : 1 ≤ syr x := by omega
    have h3 : 2 ^ expo x 0 * 1 ≤ 2 ^ expo x 0 * syr x := Nat.mul_le_mul_left _ hsyr1
    have h4 : 2 ^ (B + 2) = 4 * 2 ^ B := by
      rw [pow_add]
      ring
    have h2 : 2 ^ expo x 0 < 2 ^ (B + 2) := by omega
    exact Finset.mem_range.mpr ((Nat.pow_lt_pow_iff_right (by norm_num)).mp h2)
  have hinj : Set.InjOn (fun x => expo x 0) ↑(S.filter fun x => syr x = v) := by
    intro x hx x' hx' heq
    obtain ⟨_, hxv⟩ := Finset.mem_filter.mp (Finset.mem_coe.mp hx)
    obtain ⟨_, hxv'⟩ := Finset.mem_filter.mp (Finset.mem_coe.mp hx')
    have h1 : 2 ^ expo x 0 * syr x = 3 * x + 1 := two_pow_mul_syr x
    have h1' : 2 ^ expo x' 0 * syr x' = 3 * x' + 1 := two_pow_mul_syr x'
    have heq' : expo x 0 = expo x' 0 := heq
    rw [hxv, heq'] at h1
    rw [hxv'] at h1'
    omega
  have hcard := Finset.card_le_card_of_injOn (fun x => expo x 0) hmaps hinj
  rwa [Finset.card_range] at hcard

/-- From the retained starts to the count: if every `x` of a finite set `S` of odd numbers
below `2^B` has a counted `u` below `2^H` with `S(S(u)) = S(x)`, then
`card S ≤ (B + 2) E_{A,L}(H)`. -/
theorem card_le_mul_exceptionalCount {A : ℝ} {L B H : ℕ} (S : Finset ℕ)
    (hS : ∀ x ∈ S, ¬ 2 ∣ x ∧ x < 2 ^ B)
    (hu : ∀ x ∈ S, ∃ u : ℕ, u < 2 ^ H ∧ IsCounted A L u ∧ syr (syr u) = syr x) :
    S.card ≤ (B + 2) * exceptionalCount A L H := by
  classical
  choose! f hf using hu
  have hfiber : ∀ u0 ∈ S.image f, (S.filter fun x => f x = u0).card ≤ B + 2 := by
    intro u0 _
    refine le_trans (Finset.card_le_card ?_) (card_syr_fiber_le S hS (syr (syr u0)))
    intro x hx
    obtain ⟨hxS, hxu⟩ := Finset.mem_filter.mp hx
    refine Finset.mem_filter.mpr ⟨hxS, ?_⟩
    rw [← hxu]
    exact (hf x hxS).2.2.symm
  have h1 := Finset.card_le_mul_card_image S (B + 2) hfiber
  have h2 : (S.image f).card ≤ exceptionalCount A L H := by
    unfold exceptionalCount
    rw [← Set.ncard_coe_finset (S.image f)]
    refine Set.ncard_le_ncard ?_ ((Set.finite_Iio (2 ^ H)).subset fun y hy => hy.1)
    intro u0 hu0
    obtain ⟨x, hxS, rfl⟩ := Finset.mem_image.mp (Finset.mem_coe.mp hu0)
    exact ⟨(hf x hxS).1, (hf x hxS).2.1⟩
  exact h1.trans (Nat.mul_le_mul_left _ h2)

/-- The arithmetic of section 3. With `μ = γ (L - κ) - κ d > 0` the margin of the strict
assumption, `E` and `W` the errors of section 2, `B = ⌊j / (L - κ + ξ)⌋` and `c0` the score of
the core: the score condition, the window, the bound on the horizon, and `p ≥ 1`. -/
theorem section_three_numerics {A Lr κ γ d μ ξ B E W j p c0 : ℝ}
    (hA2 : A < 7 / 3) (hL : 3 ≤ Lr) (hκ1 : 1 < κ) (hκ2 : κ < 5 / 2)
    (hγ : 0 < γ) (hd0 : 0 ≤ d) (hd1 : d ≤ 1 / 6) (hμ : μ = γ * (Lr - κ) - κ * d)
    (hξ : 0 < ξ) (hB : 0 ≤ B)
    (hp1 : p ≤ κ * (B + E + 5)) (hp2 : κ * (B - E - 5) ≤ p)
    (hE1 : κ * E ≤ ξ * B / 2) (hE2 : d * κ * E + A * W ≤ μ * B / 2)
    (hj1 : (Lr - κ + ξ) * B ≤ j) (hj2 : j ≤ (Lr - κ + ξ) * (B + 1))
    (hc0 : γ * j - 1 + A < c0)
    (hB1 : 10 ≤ μ * B) (hB2 : 26 * Lr + 25 + 2 * ξ ≤ ξ * B) (hB3 : 12 ≤ B)
    (hE3 : E ≤ B / 2) :
    A * W + 3 * A - 3 + d * p < c0 ∧ Lr * (B + 13) ≤ j + p + 2 ∧
      j + p + 2 ≤ Lr * B + 2 * ξ * B ∧ 1 ≤ p := by
  subst hμ
  have hdp : d * p ≤ d * (κ * (B + E + 5)) := mul_le_mul_of_nonneg_left hp1 hd0
  have hγj : γ * ((Lr - κ + ξ) * B) ≤ γ * j := mul_le_mul_of_nonneg_left hj1 hγ.le
  have hdκ : d * κ ≤ 5 / 12 := by
    calc d * κ ≤ 1 / 6 * κ := mul_le_mul_of_nonneg_right hd1 (by linarith)
      _ ≤ 1 / 6 * (5 / 2) := by linarith
      _ = 5 / 12 := by norm_num
  have hγξB : 0 ≤ γ * ξ * B := mul_nonneg (mul_nonneg hγ.le hξ.le) hB
  have hpos : 1 ≤ B - E - 5 := by linarith
  have hκle : B - E - 5 ≤ κ * (B - E - 5) :=
    le_mul_of_one_le_left (by linarith) hκ1.le
  refine ⟨?_, ?_, ?_, ?_⟩
  · nlinarith
  · nlinarith
  · nlinarith
  · linarith

/-- An exponential beats a linear function: for `K` and `c > 0`, eventually
`K (B + 2) < 2^(c B)`. -/
theorem exists_mul_lt_two_rpow (K : ℝ) {c : ℝ} (hc : 0 < c) :
    ∃ B0 : ℕ, ∀ B : ℕ, B0 ≤ B → K * ((B : ℝ) + 2) < (2 : ℝ) ^ (c * (B : ℝ)) := by
  obtain ⟨r, hrdef⟩ : ∃ r : ℝ, r = (2 : ℝ) ^ (c / 2) := ⟨_, rfl⟩
  have hr1 : 1 < r := by
    rw [hrdef]
    exact Real.one_lt_rpow (by norm_num) (by linarith)
  have hr0 : 0 < r := lt_trans one_pos hr1
  obtain ⟨C1, hC10, hC1⟩ := exists_pow_le_mul_pow hr1
  obtain ⟨n0, hn0⟩ := pow_unbounded_of_one_lt (|K| * (2 * C1)) hr1
  refine ⟨n0, fun B hB => ?_⟩
  have hrB : r ^ n0 ≤ r ^ B := pow_le_pow_right₀ hr1.le hB
  have hrpow : (2 : ℝ) ^ (c * (B : ℝ)) = r ^ B * r ^ B := by
    rw [hrdef, ← Real.rpow_natCast, ← Real.rpow_mul (by norm_num), ← Real.rpow_add (by norm_num)]
    congr 1
    ring
  have hB2 : (B : ℝ) + 2 ≤ 2 * ((34 * B + 1 : ℕ) : ℝ) ^ 5 := by
    have h1 : (1 : ℝ) ≤ ((34 * B + 1 : ℕ) : ℝ) := by
      exact_mod_cast Nat.le_add_left 1 (34 * B)
    have h2 : ((34 * B + 1 : ℕ) : ℝ) ≤ ((34 * B + 1 : ℕ) : ℝ) ^ 5 := le_self_pow₀ h1 (by norm_num)
    have h3 : (B : ℝ) + 2 ≤ 2 * ((34 * B + 1 : ℕ) : ℝ) := by
      have h4 : (0 : ℝ) ≤ (B : ℝ) := Nat.cast_nonneg B
      push_cast
      linarith
    linarith
  have hBpos : (0 : ℝ) ≤ (B : ℝ) + 2 := by positivity
  have hrBpos : 0 < r ^ B := pow_pos hr0 B
  have hB3 : (B : ℝ) + 2 ≤ 2 * C1 * r ^ B := by
    have h5 := hC1 B
    linarith
  calc K * ((B : ℝ) + 2) ≤ |K| * ((B : ℝ) + 2) :=
        mul_le_mul_of_nonneg_right (le_abs_self K) hBpos
    _ ≤ |K| * (2 * C1 * r ^ B) := mul_le_mul_of_nonneg_left hB3 (abs_nonneg K)
    _ = |K| * (2 * C1) * r ^ B := by ring
    _ < r ^ B * r ^ B := mul_lt_mul_of_pos_right (lt_of_lt_of_le hn0 hrB) hrBpos
    _ = (2 : ℝ) ^ (c * (B : ℝ)) := hrpow.symm

/-- A power `25/11` of a number below `2^β` is at most `2^(3β)`. -/
theorem rpow_le_two_pow {t β : ℕ} (ht1 : 1 ≤ t) (ht : t < 2 ^ β) :
    (t : ℝ) ^ (25 / 11 : ℝ) ≤ (2 : ℝ) ^ (3 * β) := by
  have ht1r : (1 : ℝ) ≤ (t : ℝ) := by exact_mod_cast ht1
  have h1 : (t : ℝ) ^ (25 / 11 : ℝ) ≤ (t : ℝ) ^ (3 : ℕ) := by
    rw [← Real.rpow_natCast]
    exact Real.rpow_le_rpow_of_exponent_le ht1r (by norm_num)
  have h2 : (t : ℝ) ≤ (2 : ℝ) ^ β := by exact_mod_cast ht.le
  have h3 : (t : ℝ) ^ (3 : ℕ) ≤ ((2 : ℝ) ^ β) ^ (3 : ℕ) :=
    pow_le_pow_left₀ (by linarith) h2 3
  calc (t : ℝ) ^ (25 / 11 : ℝ) ≤ (t : ℝ) ^ (3 : ℕ) := h1
    _ ≤ ((2 : ℝ) ^ β) ^ (3 : ℕ) := h3
    _ = (2 : ℝ) ^ (3 * β) := by rw [← pow_mul, Nat.mul_comm]

end Reduction

#check @Reduction.card_le_mul_exceptionalCount
#print axioms Reduction.card_le_mul_exceptionalCount
#print axioms Reduction.section_three_numerics
#print axioms Reduction.exists_mul_lt_two_rpow

/-! ### Section 3: the counted start of a retained source, and clause (b) -/

namespace Reduction

set_option maxHeartbeats 1600000 in
/-- The counted start of one retained source. With the constants of section 3 in place, a
retained source `x` of the incoming paths to the parent `t` of the record gives a counted
start `u` below `2^H` with `S(S(u)) = S(x)`. -/
theorem exists_counted_of_retained {A γ ξ : ℝ} {L N B H j y t x p : ℕ}
    (hA1 : 1 < A) (hA2 : A < 7 / 3) (hL : 3 ≤ L) (hγ : 0 < γ) (hξ : 0 < ξ)
    (hμB : 10 ≤ (γ * ((L : ℝ) - kappa) - kappa * max (A / 2 - 1) 0) * (B : ℝ))
    (hξB : 26 * (L : ℝ) + 25 + 2 * ξ ≤ ξ * (B : ℝ)) (hB12 : 12 ≤ B)
    (hN : 394 ≤ N) (hNξ : 394 * kappa ≤ ξ * (N : ℝ))
    (hNμ : 2 * (197 * max (A / 2 - 1) 0 * kappa + 324 * A) ≤
      (γ * ((L : ℝ) - kappa) - kappa * max (A / 2 - 1) 0) * (N : ℝ))
    (hj : 1 ≤ j) (hjB1 : ((L : ℝ) - kappa + ξ) * (B : ℝ) ≤ (j : ℝ))
    (hjB2 : (j : ℝ) ≤ ((L : ℝ) - kappa + ξ) * ((B : ℝ) + 1))
    (hcore : ∀ k < j, ∀ k' < j, syr^[k] y = syr^[k'] y → k = k')
    (hsuffix : ∀ i < j,
      A * ((gapCount y (j - 1) : ℝ) - (gapCount y i : ℝ)) < (j : ℝ) - (i : ℝ))
    (hc0 : γ * (j : ℝ) - 1 + A < (j : ℝ) - A * (gapCount y (j - 1) : ℝ))
    (ht : syr t = y) (htper : ∀ k : ℕ, 1 ≤ k → syr^[k] t ≠ t)
    (hx : ¬ 2 ∣ x) (hxB : x < 2 ^ B) (hxp : syr^[p] x = t)
    (hclock : |(2 - Real.logb 2 3) * (p : ℝ) - (B : ℝ)| ≤
      ((128 * B / N : ℕ) : ℝ) + 69 * ((B / N : ℕ) : ℝ) + 5)
    (hgaps : ∀ l ≤ p, 2 * gaps (word l x) ≤ l + (2 * (128 * B / N) + 68 * (B / N)) ∧
      l ≤ 2 * gaps (word l x) + (2 * (128 * B / N) + 68 * (B / N)))
    (hH : ∀ h : ℕ, (L : ℝ) * (h : ℝ) ≤ (L : ℝ) * (B : ℝ) + 2 * ξ * (B : ℝ) → h ≤ H) :
    ∃ u : ℕ, u < 2 ^ H ∧ IsCounted A L u ∧ syr (syr u) = syr x := by
  obtain ⟨hκ1, hκ2⟩ := kappa_bounds
  have hκν : kappa * (2 - Real.logb 2 3) = 1 := by
    unfold kappa
    have h1 := logb_two_three_lt
    have hne : (2 : ℝ) - Real.logb 2 3 ≠ 0 := by linarith
    field_simp
  obtain ⟨κ, hκdef⟩ : ∃ κ : ℝ, κ = kappa := ⟨_, rfl⟩
  rw [← hκdef] at hκ1 hκ2 hκν hμB hNξ hNμ hjB1 hjB2
  obtain ⟨d, hddef⟩ : ∃ d : ℝ, d = max (A / 2 - 1) 0 := ⟨_, rfl⟩
  have hd0 : 0 ≤ d := by
    rw [hddef]
    exact le_max_right _ _
  have hd1 : d ≤ 1 / 6 := by
    rw [hddef]
    exact max_le (by linarith) (by norm_num)
  rw [← hddef] at hμB hNμ
  obtain ⟨μ, hμdef⟩ : ∃ μ : ℝ, μ = γ * ((L : ℝ) - κ) - κ * d := ⟨_, rfl⟩
  rw [← hμdef] at hμB hNμ
  have hLr : (3 : ℝ) ≤ (L : ℝ) := by exact_mod_cast hL
  have hN0 : (0 : ℝ) < (N : ℝ) := by exact_mod_cast (show 0 < N by omega)
  have hNr : (394 : ℝ) ≤ (N : ℝ) := by exact_mod_cast hN
  have hB0 : (0 : ℝ) ≤ (B : ℝ) := Nat.cast_nonneg B
  have hB12r : (12 : ℝ) ≤ (B : ℝ) := by exact_mod_cast hB12
  have hκ0 : (0 : ℝ) ≤ κ := by linarith
  obtain ⟨E, hEdef⟩ : ∃ E : ℝ, E = 197 * (B : ℝ) / (N : ℝ) := ⟨_, rfl⟩
  have he1 : ((128 * B / N : ℕ) : ℝ) ≤ 128 * (B : ℝ) / (N : ℝ) := by
    have h : ((128 * B / N : ℕ) : ℝ) ≤ ((128 * B : ℕ) : ℝ) / (N : ℝ) := Nat.cast_div_le
    push_cast at h
    exact h
  have he2 : ((B / N : ℕ) : ℝ) ≤ (B : ℝ) / (N : ℝ) := Nat.cast_div_le
  have herr : ((128 * B / N : ℕ) : ℝ) + 69 * ((B / N : ℕ) : ℝ) + 5 ≤ E + 5 := by
    rw [hEdef]
    have h3 : 128 * (B : ℝ) / (N : ℝ) + 69 * ((B : ℝ) / (N : ℝ)) =
        197 * (B : ℝ) / (N : ℝ) := by ring
    linarith
  obtain ⟨W, hWdef⟩ : ∃ W : ℕ, W = 2 * (128 * B / N) + 68 * (B / N) := ⟨_, rfl⟩
  rw [← hWdef] at hgaps
  have hWr : (W : ℝ) ≤ 324 * (B : ℝ) / (N : ℝ) := by
    have h3 : 2 * (128 * (B : ℝ) / (N : ℝ)) + 68 * ((B : ℝ) / (N : ℝ)) =
        324 * (B : ℝ) / (N : ℝ) := by ring
    have h4 : (W : ℝ) = 2 * ((128 * B / N : ℕ) : ℝ) + 68 * ((B / N : ℕ) : ℝ) := by
      rw [hWdef]
      norm_num
    linarith
  rw [abs_le] at hclock
  obtain ⟨hcl1, hcl2⟩ := hclock
  have hκp : κ * ((2 - Real.logb 2 3) * (p : ℝ)) = (p : ℝ) := by
    rw [← mul_assoc, hκν, one_mul]
  have hp1 : (p : ℝ) ≤ κ * ((B : ℝ) + E + 5) := by
    have h1 : (2 - Real.logb 2 3) * (p : ℝ) ≤ (B : ℝ) + E + 5 := by linarith
    have h2 := mul_le_mul_of_nonneg_left h1 hκ0
    linarith
  have hp2 : κ * ((B : ℝ) - E - 5) ≤ (p : ℝ) := by
    have h1 : (B : ℝ) - E - 5 ≤ (2 - Real.logb 2 3) * (p : ℝ) := by linarith
    have h2 := mul_le_mul_of_nonneg_left h1 hκ0
    linarith
  have hE1 : κ * E ≤ ξ * (B : ℝ) / 2 := by
    rw [hEdef, show κ * (197 * (B : ℝ) / (N : ℝ)) = 197 * κ * (B : ℝ) / (N : ℝ) by ring,
      div_le_iff₀ hN0]
    linarith [mul_le_mul_of_nonneg_right hNξ hB0]
  have hE2 : d * κ * E + A * (W : ℝ) ≤ μ * (B : ℝ) / 2 := by
    have hAW : A * (W : ℝ) ≤ A * (324 * (B : ℝ) / (N : ℝ)) :=
      mul_le_mul_of_nonneg_left hWr (by linarith)
    have h1 : d * κ * E + A * (324 * (B : ℝ) / (N : ℝ)) =
        (197 * d * κ + 324 * A) * (B : ℝ) / (N : ℝ) := by
      rw [hEdef]
      ring
    have h2 : (197 * d * κ + 324 * A) * (B : ℝ) / (N : ℝ) ≤ μ * (B : ℝ) / 2 := by
      rw [div_le_iff₀ hN0]
      linarith [mul_le_mul_of_nonneg_right hNμ hB0]
    linarith
  have hE3 : E ≤ (B : ℝ) / 2 := by
    rw [hEdef, div_le_iff₀ hN0]
    linarith [mul_le_mul_of_nonneg_left hNr hB0]
  obtain ⟨hO1, hO2, hO3, hO4⟩ := section_three_numerics (A := A) (Lr := (L : ℝ)) (κ := κ)
    (γ := γ) (d := d) (μ := μ) (ξ := ξ) (B := (B : ℝ)) (E := E) (W := (W : ℝ))
    (j := (j : ℝ)) (p := (p : ℝ)) (c0 := (j : ℝ) - A * (gapCount y (j - 1) : ℝ))
    hA2 hLr hκ1 hκ2 hγ hd0 hd1 hμdef hξ hB0 hp1 hp2 hE1 hE2 hjB1 hjB2 hc0 hμB hξB hB12r hE3
  have hp1n : 1 ≤ p := by exact_mod_cast hO4
  have hwinn : L * (B + 13) ≤ j + p + 2 := by exact_mod_cast hO2
  obtain ⟨h, hhdef⟩ : ∃ h, h = (j + p + 2) / L := ⟨_, rfl⟩
  have hL0 : 0 < L := by omega
  have hhB : B + 13 ≤ h := by
    rw [hhdef]
    refine (Nat.le_div_iff_mul_le hL0).mpr ?_
    rw [Nat.mul_comm]
    exact hwinn
  have hLh : L * h ≤ j + p + 2 := by
    rw [hhdef]
    exact Nat.mul_div_le _ _
  have hLh1 : j + p + 2 ≤ L * (h + 1) := by
    rw [hhdef]
    exact (Nat.lt_mul_div_succ _ hL0).le
  have hhH : h ≤ H := by
    apply hH
    have h1 : (L : ℝ) * (h : ℝ) ≤ ((j + p + 2 : ℕ) : ℝ) := by exact_mod_cast hLh
    push_cast at h1
    linarith
  have hv2 : ¬ 2 ∣ syr x := not_two_dvd_iterate_syr hx 1
  have hv3 : ¬ 3 ∣ syr x := not_three_dvd_syr x
  have hvB : bitLength (syr x) ≤ B + 1 := by
    apply bitLength_le_of_lt (by omega)
    have h1 := syr_le_two_mul hx
    have h2 : 2 ^ (B + 1) = 2 * 2 ^ B := by
      rw [pow_succ]
      ring
    omega
  obtain ⟨u, hu2, hubits, husyr⟩ := exists_padding hv2 hv3 (h := h) (by omega)
  refine ⟨u, ?_, ?_, husyr⟩
  · have h1 := lt_two_pow_bitLength u
    rw [hubits] at h1
    exact lt_of_lt_of_le h1 (Nat.pow_le_pow_right (by norm_num) hhH)
  · rw [← hubits] at hLh hLh1
    have hscore : A * (W : ℝ) + 3 * A - 3 + max (A / 2 - 1) 0 * (p : ℝ) <
        (j : ℝ) - A * (gapCount y (j - 1) : ℝ) := by
      rw [← hddef]
      exact hO1
    exact isCounted_of_path hA1 hj hcore hsuffix ht htper hp1n hxp hgaps hu2 husyr hLh hLh1
      hscore

set_option maxHeartbeats 6400000 in
/-- **Clause (b), from the link.** Given the statement of L13522 with a constant `D > 0`, a
power saving for the count at `(A, L)` makes every slope above the critical one admissible. -/
theorem clauseB_of_link {D : ℝ} (hD : 0 < D) (hlink : Link D) : ClauseB := by
  intro A L hA1 hA2 hL hPS a hcrit
  by_contra hnot
  obtain ⟨hκ1, hκ2⟩ := kappa_bounds
  have hLr : (3 : ℝ) ≤ (L : ℝ) := by exact_mod_cast hL
  have hA0 : 0 < A := by linarith
  have hd0 : 0 ≤ max (A / 2 - 1) 0 := le_max_right _ _
  have hd1 : max (A / 2 - 1) 0 ≤ 1 / 6 := max_le (by linarith) (by norm_num)
  have hκd : kappa * max (A / 2 - 1) 0 ≤ 5 / 12 := by
    calc kappa * max (A / 2 - 1) 0 ≤ 5 / 2 * max (A / 2 - 1) 0 :=
          mul_le_mul_of_nonneg_right hκ2.le hd0
      _ ≤ 5 / 2 * (1 / 6) := by linarith
      _ = 5 / 12 := by norm_num
  have hden : 0 < (L : ℝ) - kappa - kappa * max (A / 2 - 1) 0 := by linarith
  have hLκ : 0 < (L : ℝ) - kappa := by linarith
  have hmul : A * ((L : ℝ) - kappa) <
      a * ((L : ℝ) - kappa - kappa * max (A / 2 - 1) 0) := by
    have h1 := hcrit
    unfold criticalSlope at h1
    exact (div_lt_iff₀ hden).mp h1
  have ha0 : 0 < a := by
    by_contra hcon
    have ha' : a ≤ 0 := not_lt.mp hcon
    have h1 := mul_nonneg (neg_nonneg.mpr ha') hden.le
    have h2 := mul_pos hA0 hLκ
    linarith
  have hAa : A < a := by
    by_contra hcon
    have ha' : a ≤ A := not_lt.mp hcon
    have h1 := mul_le_mul_of_nonneg_right ha' hLκ.le
    have h2 := mul_nonneg (mul_nonneg ha0.le (by linarith : (0 : ℝ) ≤ kappa)) hd0
    linarith
  obtain ⟨γ, hγdef⟩ : ∃ γ : ℝ, γ = 1 - A / a := ⟨_, rfl⟩
  have hAa1 : A / a < 1 := (div_lt_one ha0).mpr hAa
  have hAa0 : 0 < A / a := div_pos hA0 ha0
  have hγ0 : 0 < γ := by
    rw [hγdef]
    linarith
  have hγ1 : γ < 1 := by
    rw [hγdef]
    linarith
  obtain ⟨μ, hμdef⟩ : ∃ μ : ℝ, μ = γ * ((L : ℝ) - kappa) - kappa * max (A / 2 - 1) 0 :=
    ⟨_, rfl⟩
  have hμ0 : 0 < μ := by
    have h1 : A / a * ((L : ℝ) - kappa) <
        (L : ℝ) - kappa - kappa * max (A / 2 - 1) 0 := by
      rw [div_mul_eq_mul_div, div_lt_iff₀ ha0]
      linarith
    rw [hμdef, hγdef]
    linarith
  -- the power saving, with `δ ≤ 1/2` and `C ≥ 1`
  obtain ⟨δ0, hδ0, C0, hPS0⟩ := hPS
  obtain ⟨δ, hδdef⟩ : ∃ δ : ℝ, δ = min δ0 (1 / 2) := ⟨_, rfl⟩
  have hδpos : 0 < δ := by
    rw [hδdef]
    exact lt_min hδ0 (by norm_num)
  have hδhalf : δ ≤ 1 / 2 := by
    rw [hδdef]
    exact min_le_right _ _
  obtain ⟨C, hCdef⟩ : ∃ C : ℝ, C = |C0| + 1 := ⟨_, rfl⟩
  have hC1 : 1 ≤ C := by
    rw [hCdef]
    linarith [abs_nonneg C0]
  have hPS' : ∀ H : ℕ, (exceptionalCount A L H : ℝ) ≤ C * (2 : ℝ) ^ ((1 - δ) * (H : ℝ)) := by
    intro H
    have h1 : (2 : ℝ) ^ ((1 - δ0) * (H : ℝ)) ≤ (2 : ℝ) ^ ((1 - δ) * (H : ℝ)) := by
      apply Real.rpow_le_rpow_of_exponent_le (by norm_num)
      have hle : δ ≤ δ0 := by
        rw [hδdef]
        exact min_le_left _ _
      have hH0 : (0 : ℝ) ≤ (H : ℝ) := Nat.cast_nonneg H
      linarith [mul_nonneg (sub_nonneg.mpr hle) hH0]
    have h2 : (0 : ℝ) ≤ (2 : ℝ) ^ ((1 - δ0) * (H : ℝ)) := by positivity
    have h3 : C0 ≤ C := by
      rw [hCdef]
      linarith [le_abs_self C0]
    calc (exceptionalCount A L H : ℝ) ≤ C0 * (2 : ℝ) ^ ((1 - δ0) * (H : ℝ)) := hPS0 H
      _ ≤ C * (2 : ℝ) ^ ((1 - δ0) * (H : ℝ)) := mul_le_mul_of_nonneg_right h3 h2
      _ ≤ C * (2 : ℝ) ^ ((1 - δ) * (H : ℝ)) := mul_le_mul_of_nonneg_left h1 (by linarith)
  -- ξ, then N = M
  obtain ⟨ξ, hξdef⟩ : ∃ ξ : ℝ, ξ = δ * (L : ℝ) / 4 := ⟨_, rfl⟩
  have hξ0 : 0 < ξ := by
    rw [hξdef]
    exact div_pos (mul_pos hδpos (by linarith)) (by norm_num)
  have hξL : ξ ≤ (L : ℝ) / 8 := by
    rw [hξdef]
    have h1 := mul_le_mul_of_nonneg_right hδhalf (by linarith : (0 : ℝ) ≤ (L : ℝ))
    linarith
  obtain ⟨n1, hn1⟩ := exists_nat_ge
    (max (2 * (197 * max (A / 2 - 1) 0 * kappa + 324 * A) / μ) (394 * kappa / ξ))
  obtain ⟨N, hNdef⟩ : ∃ N : ℕ, N = n1 + 394 := ⟨_, rfl⟩
  have hN394 : 394 ≤ N := by omega
  have hN0 : (0 : ℝ) < (N : ℝ) := by exact_mod_cast (show 0 < N by omega)
  have hNr : (n1 : ℝ) ≤ (N : ℝ) := by exact_mod_cast (show n1 ≤ N by omega)
  have hNμ : 2 * (197 * max (A / 2 - 1) 0 * kappa + 324 * A) ≤ μ * (N : ℝ) := by
    have h1 : 2 * (197 * max (A / 2 - 1) 0 * kappa + 324 * A) / μ ≤ (N : ℝ) :=
      (le_max_left _ _).trans (hn1.trans hNr)
    have h2 := (div_le_iff₀ hμ0).mp h1
    linarith
  have hNξ : 394 * kappa ≤ ξ * (N : ℝ) := by
    have h1 : 394 * kappa / ξ ≤ (N : ℝ) := (le_max_right _ _).trans (hn1.trans hNr)
    have h2 := (div_le_iff₀ hξ0).mp h1
    linarith
  obtain ⟨C2, δ2, hC2, hδ2, hsec2⟩ :=
    section_two (N := N) (M := N) (by omega) (by omega) hD hlink
  -- the thresholds
  obtain ⟨Ba, hBa⟩ := exists_mul_lt_two_rpow D (c := 1 / 2) (by norm_num)
  obtain ⟨Bb, hBb⟩ := exists_mul_lt_two_rpow (10 * C2 * D) (c := δ2 / 2) (by linarith)
  obtain ⟨Bc, hBc⟩ := exists_mul_lt_two_rpow (2 * C * D) (c := δ / 4) (by linarith)
  obtain ⟨Bd, hBd⟩ := exists_nat_ge (10 / μ)
  obtain ⟨Be, hBe⟩ := exists_nat_ge ((26 * (L : ℝ) + 25 + 2 * ξ) / ξ)
  obtain ⟨B0, hB0def⟩ : ∃ B0 : ℕ, B0 = 256 * N * N + 4 + Ba + Bb + Bc + Bd + Be + 12 :=
    ⟨_, rfl⟩
  obtain ⟨θ, hθdef⟩ : ∃ θ : ℝ,
      θ = min (min (1 / 2) (δ2 / 6)) (min (1 / (4 * (N : ℝ))) (δ / 12)) := ⟨_, rfl⟩
  have hθ0 : 0 < θ := by
    rw [hθdef]
    exact lt_min (lt_min (by norm_num) (by linarith))
      (lt_min (div_pos one_pos (mul_pos (by norm_num) hN0)) (by linarith))
  have hθ1 : θ ≤ 1 / 2 := by
    rw [hθdef]
    exact (min_le_left _ _).trans (min_le_left _ _)
  have hθ2 : θ ≤ δ2 / 6 := by
    rw [hθdef]
    exact (min_le_left _ _).trans (min_le_right _ _)
  have hθ3 : θ ≤ 1 / (4 * (N : ℝ)) := by
    rw [hθdef]
    exact (min_le_right _ _).trans (min_le_left _ _)
  have hθ4 : θ ≤ δ / 12 := by
    rw [hθdef]
    exact (min_le_right _ _).trans (min_le_right _ _)
  -- the record, at a large `m`
  obtain ⟨Mx, hMxdef⟩ : ∃ Mx : ℝ, Mx = max (10 / θ) ((B0 : ℝ) + 2) := ⟨_, rfl⟩
  have hMx1 : (B0 : ℝ) + 2 ≤ Mx := by
    rw [hMxdef]
    exact le_max_right _ _
  have hMx2 : 10 / θ ≤ Mx := by
    rw [hMxdef]
    exact le_max_left _ _
  have hB0nn : (0 : ℝ) ≤ (B0 : ℝ) := Nat.cast_nonneg B0
  have hMx0 : 2 ≤ Mx := by linarith
  obtain ⟨m0, hm0⟩ := exists_nat_ge (2 * (L : ℝ) * Mx / γ)
  obtain ⟨m, hmdef⟩ : ∃ m : ℕ, m = m0 + 2 := ⟨_, rfl⟩
  have hm2 : 2 ≤ m := by omega
  have hm2r : (2 : ℝ) ≤ (m : ℝ) := by exact_mod_cast hm2
  have hmr : 2 * (L : ℝ) * Mx ≤ γ * (m : ℝ) := by
    have h1 : 2 * (L : ℝ) * Mx / γ ≤ (m : ℝ) :=
      hm0.trans (by exact_mod_cast (show m0 ≤ m by omega))
    have h2 := (div_le_iff₀ hγ0).mp h1
    linarith
  have hfailm : ¬ ∀ n : ℕ, 1 ≤ n → ∀ t : ℕ, NoRepeatBefore n t →
      (oddCount n t : ℝ) ≤ a * runCount n t + (m : ℝ) * Real.logb 2 (n + 1) + (m : ℝ) :=
    fun h => hnot ⟨(m : ℝ), (m : ℝ), h⟩
  obtain ⟨n, hn⟩ := not_forall.mp hfailm
  obtain ⟨hn1, hn2⟩ := Classical.not_imp.mp hn
  obtain ⟨t0, ht0⟩ := not_forall.mp hn2
  obtain ⟨hrep, hfail⟩ := Classical.not_imp.mp ht0
  have hfail' := not_le.mp hfail
  obtain ⟨ℓ, hℓdef⟩ : ∃ ℓ : ℝ, ℓ = Real.logb 2 ((n : ℝ) + 1) := ⟨_, rfl⟩
  rw [← hℓdef] at hfail'
  have hn1r : (1 : ℝ) ≤ (n : ℝ) := by exact_mod_cast hn1
  have hℓ1 : 1 ≤ ℓ := by
    rw [hℓdef]
    have h1 : Real.logb 2 2 ≤ Real.logb 2 ((n : ℝ) + 1) :=
      Real.logb_le_logb_of_le (by norm_num) (by norm_num) (by linarith)
    rwa [Real.logb_self_eq_one (by norm_num)] at h1
  have hR0 : (0 : ℝ) ≤ (runCount n t0 : ℝ) := Nat.cast_nonneg _
  have haR := mul_nonneg ha0.le hR0
  have hmℓ : 2 * (m : ℝ) ≤ (m : ℝ) * (ℓ + 1) := by
    have h1 := mul_nonneg (by linarith : (0 : ℝ) ≤ (m : ℝ)) (by linarith : (0 : ℝ) ≤ ℓ - 1)
    linarith
  have hO : (m : ℝ) * (ℓ + 1) < (oddCount n t0 : ℝ) := by linarith
  have hO2 : 2 ≤ oddCount n t0 := by
    have h1 : (2 : ℝ) < (oddCount n t0 : ℝ) := by linarith
    exact_mod_cast h1.le
  obtain ⟨y, F', hy2, hy3, hyn, hF1, hOF, hRF, hdist⟩ := exists_record hn1 hrep hO2
  have hRFr : (1 : ℝ) + (gapCount y (F' - 1) : ℝ) ≤ (runCount n t0 : ℝ) := by
    exact_mod_cast hRF
  have hOFr : (oddCount n t0 : ℝ) ≤ (F' : ℝ) + 1 := by exact_mod_cast hOF
  have hrec : a * (1 + (gapCount y (F' - 1) : ℝ)) < (F' : ℝ) + 1 := by
    have h1 := mul_le_mul_of_nonneg_left hRFr ha0.le
    linarith
  have hF'big : (m : ℝ) * (ℓ + 1) - 1 < (F' : ℝ) := by linarith
  have hLMx : (6 : ℝ) ≤ (L : ℝ) * Mx := by
    have h1 := mul_le_mul hLr hMx0 (by norm_num) (by linarith)
    linarith
  have hγF : 1 ≤ (1 - A / a) * (F' : ℝ) := by
    rw [← hγdef]
    have h1 : (m : ℝ) ≤ (F' : ℝ) := by linarith
    have h2 := mul_le_mul_of_nonneg_left h1 hγ0.le
    linarith
  obtain ⟨j, hj1, hjF, hsuffix, hc0, hjbig⟩ := exists_first_maximizer (G := gapCount y)
    (gapCount_zero y) (gapCount_le_succ y) hA1 hAa hF1 hrec hγF
  rw [← hγdef] at hc0 hjbig
  have hcore : ∀ k < j, ∀ k' < j, syr^[k] y = syr^[k'] y → k = k' :=
    fun k hk k' hk' h => hdist k (by omega) k' (by omega) h
  obtain ⟨t, ht2, ht3, hty, htlt, htper⟩ := exists_nonperiodic_parent hy2 hy3
  -- the bit length `B`
  have hden2 : 0 < (L : ℝ) - kappa + ξ := by linarith
  obtain ⟨B, hBdef⟩ : ∃ B : ℕ, B = ⌊(j : ℝ) / ((L : ℝ) - kappa + ξ)⌋₊ := ⟨_, rfl⟩
  have hjB1 : ((L : ℝ) - kappa + ξ) * (B : ℝ) ≤ (j : ℝ) := by
    have h1 : (B : ℝ) ≤ (j : ℝ) / ((L : ℝ) - kappa + ξ) := by
      rw [hBdef]
      exact Nat.floor_le (div_nonneg (Nat.cast_nonneg j) hden2.le)
    have h2 := (le_div_iff₀ hden2).mp h1
    linarith
  have hjB2 : (j : ℝ) ≤ ((L : ℝ) - kappa + ξ) * ((B : ℝ) + 1) := by
    have h1 : (j : ℝ) / ((L : ℝ) - kappa + ξ) < (B : ℝ) + 1 := by
      rw [hBdef]
      exact Nat.lt_floor_add_one _
    have h2 := (div_lt_iff₀ hden2).mp h1
    linarith
  have hB0r : (0 : ℝ) ≤ (B : ℝ) := Nat.cast_nonneg B
  have hjle : (j : ℝ) ≤ 2 * (L : ℝ) * ((B : ℝ) + 1) := by
    have h1 : ((L : ℝ) - kappa + ξ) * ((B : ℝ) + 1) ≤ 2 * (L : ℝ) * ((B : ℝ) + 1) :=
      mul_le_mul_of_nonneg_right (by linarith) (by linarith)
    linarith
  have hjlow : γ * ((m : ℝ) * (ℓ + 1)) - 2 < (j : ℝ) := by
    have h1 := mul_lt_mul_of_pos_left hF'big hγ0
    linarith
  have hprod : 2 * (L : ℝ) * Mx * (ℓ + 1) ≤ γ * (m : ℝ) * (ℓ + 1) :=
    mul_le_mul_of_nonneg_right hmr (by linarith)
  have hBlow : Mx * (ℓ + 1) - 2 < (B : ℝ) := by
    have h1 : 2 * (L : ℝ) * (Mx * (ℓ + 1) - 1) < 2 * (L : ℝ) * ((B : ℝ) + 1) := by
      linarith
    have h2 := lt_of_mul_lt_mul_left h1 (by linarith : (0 : ℝ) ≤ 2 * (L : ℝ))
    linarith
  have hMxℓ := mul_nonneg (by linarith : (0 : ℝ) ≤ Mx) (by linarith : (0 : ℝ) ≤ ℓ)
  have hBB0 : B0 ≤ B := by
    have h1 : (B0 : ℝ) < (B : ℝ) := by linarith
    exact_mod_cast h1.le
  -- the bit length of `y` and of `t`
  have hy0 : y ≠ 0 := by
    rintro rfl
    exact hy2 (dvd_zero 2)
  have hybits : (bitLength y : ℝ) < ℓ + 2 := by
    have h1 : 2 ^ (bitLength y - 1) ≤ y := by
      unfold bitLength
      rw [Nat.add_sub_cancel]
      exact Nat.pow_log_le_self 2 hy0
    have h3 : 2 ^ (bitLength y - 1) < 2 * (n + 1) := by omega
    have h2 : (2 : ℝ) ^ (bitLength y - 1) < 2 * ((n : ℝ) + 1) := by exact_mod_cast h3
    have h4 := Real.logb_lt_logb (b := 2) (by norm_num) (by positivity) h2
    rw [Real.logb_pow, Real.logb_self_eq_one (by norm_num),
      Real.logb_mul (by norm_num) (by positivity), Real.logb_self_eq_one (by norm_num),
      ← hℓdef] at h4
    have hb1 : 1 ≤ bitLength y := by
      unfold bitLength
      omega
    have h5 : ((bitLength y - 1 : ℕ) : ℝ) = (bitLength y : ℝ) - 1 := by
      rw [Nat.cast_sub hb1, Nat.cast_one]
    rw [h5] at h4
    linarith
  obtain ⟨β, hβdef⟩ : ∃ β : ℕ, β = bitLength y + 6 := ⟨_, rfl⟩
  have htβ : t < 2 ^ β := by
    have h1 := lt_two_pow_bitLength y
    rw [hβdef, pow_add]
    omega
  have hβθ : (β : ℝ) ≤ θ * (B : ℝ) := by
    have h1 := (div_le_iff₀ hθ0).mp hMx2
    have h2 := mul_lt_mul_of_pos_left hBlow hθ0
    have h3 := mul_le_mul_of_nonneg_right h1 (by linarith : (0 : ℝ) ≤ ℓ + 1)
    have h4 : (β : ℝ) = (bitLength y : ℝ) + 6 := by
      rw [hβdef]
      norm_num
    rw [h4]
    linarith
  have ht1 : 1 ≤ t := by omega
  have htr : (t : ℝ) ≤ (2 : ℝ) ^ β := by exact_mod_cast htβ.le
  have hpowβ : ∀ c : ℝ, (β : ℝ) ≤ c → (2 : ℝ) ^ β ≤ (2 : ℝ) ^ c := by
    intro c hc
    rw [← Real.rpow_natCast]
    exact Real.rpow_le_rpow_of_exponent_le (by norm_num) hc
  have htpow : ∀ c : ℝ, 3 * (β : ℝ) ≤ c → (t : ℝ) ^ (25 / 11 : ℝ) ≤ (2 : ℝ) ^ c := by
    intro c hc
    have h1 := rpow_le_two_pow ht1 htβ
    have h2 : (2 : ℝ) ^ (3 * β) = (2 : ℝ) ^ ((3 * β : ℕ) : ℝ) :=
      (Real.rpow_natCast 2 (3 * β)).symm
    rw [h2] at h1
    refine h1.trans (Real.rpow_le_rpow_of_exponent_le (by norm_num) ?_)
    push_cast
    exact hc
  -- the thresholds at `B`
  have hBT1 : 256 * N * N + 4 ≤ B := by omega
  have hBa' := hBa B (by omega)
  have hBb' := hBb B (by omega)
  have hBc' := hBc B (by omega)
  have hBd' : 10 ≤ μ * (B : ℝ) := by
    have h1 : 10 / μ ≤ (B : ℝ) := hBd.trans (by exact_mod_cast (show Bd ≤ B by omega))
    have h2 := (div_le_iff₀ hμ0).mp h1
    linarith
  have hBe' : 26 * (L : ℝ) + 25 + 2 * ξ ≤ ξ * (B : ℝ) := by
    have h1 : (26 * (L : ℝ) + 25 + 2 * ξ) / ξ ≤ (B : ℝ) :=
      hBe.trans (by exact_mod_cast (show Be ≤ B by omega))
    have h2 := (div_le_iff₀ hξ0).mp h1
    linarith
  have hB12 : 12 ≤ B := by omega
  have hB12r : (12 : ℝ) ≤ (B : ℝ) := by exact_mod_cast hB12
  have hθB1 := mul_le_mul_of_nonneg_right hθ1 hB0r
  have hθB2 := mul_le_mul_of_nonneg_right hθ2 hB0r
  have hθB3 := mul_le_mul_of_nonneg_right hθ3 hB0r
  have hθB4 := mul_le_mul_of_nonneg_right hθ4 hB0r
  -- the hypotheses of section 2
  have hDle : D ≤ (2 : ℝ) ^ (1 / 2 * (B : ℝ)) := by
    have h1 : D * 1 ≤ D * ((B : ℝ) + 2) := mul_le_mul_of_nonneg_left (by linarith) hD.le
    linarith
  have hDt : D * (t : ℝ) ≤ (2 : ℝ) ^ B := by
    have h1 : (t : ℝ) ≤ (2 : ℝ) ^ (1 / 2 * (B : ℝ)) := htr.trans (hpowβ _ (by linarith))
    have h2 := mul_le_mul hDle h1 (Nat.cast_nonneg t) (by positivity)
    have h3 : (2 : ℝ) ^ (1 / 2 * (B : ℝ)) * (2 : ℝ) ^ (1 / 2 * (B : ℝ)) = (2 : ℝ) ^ B := by
      rw [← Real.rpow_add (show (0 : ℝ) < 2 by norm_num), ← Real.rpow_natCast]
      congr 1
      ring
    rw [h3] at h2
    exact h2
  have h10 : (0 : ℝ) ≤ 10 * C2 * D := mul_nonneg (mul_nonneg (by norm_num) hC2.le) hD.le
  have hsave : 10 * C2 * ((t : ℝ) ^ (25 / 11 : ℝ) * D) ≤ (2 : ℝ) ^ (δ2 * (B : ℝ)) := by
    have h1 := htpow (δ2 / 2 * (B : ℝ)) (by linarith)
    have h2 : 10 * C2 * D ≤ (2 : ℝ) ^ (δ2 / 2 * (B : ℝ)) := by
      have h3 : 10 * C2 * D * 1 ≤ 10 * C2 * D * ((B : ℝ) + 2) :=
        mul_le_mul_of_nonneg_left (by linarith) h10
      linarith
    have h4 := mul_le_mul h1 h2 h10 (by positivity)
    have h5 : (2 : ℝ) ^ (δ2 / 2 * (B : ℝ)) * (2 : ℝ) ^ (δ2 / 2 * (B : ℝ)) =
        (2 : ℝ) ^ (δ2 * (B : ℝ)) := by
      rw [← Real.rpow_add (show (0 : ℝ) < 2 by norm_num)]
      congr 1
      ring
    rw [h5] at h4
    linarith
  have htsmall : t < 2 ^ ((B - 4) / N / 2) := by
    have h2 : (β : ℝ) ≤ (B : ℝ) / (4 * (N : ℝ)) := by
      have h3 : 1 / (4 * (N : ℝ)) * (B : ℝ) = (B : ℝ) / (4 * (N : ℝ)) := by ring
      linarith
    have h3 := (le_div_iff₀ (mul_pos (by norm_num) hN0)).mp h2
    have h4 : (2 * N * β + 4 : ℝ) ≤ (B : ℝ) := by linarith
    have hnat : 2 * N * β + 4 ≤ B := by exact_mod_cast h4
    have hcomm : β * 2 * N = 2 * N * β := by ring
    have hβnat : β ≤ (B - 4) / N / 2 :=
      (Nat.le_div_iff_mul_le (by norm_num)).mpr
        ((Nat.le_div_iff_mul_le (by omega)).mpr (by omega))
    exact lt_of_lt_of_le htβ (Nat.pow_le_pow_right (by norm_num) hβnat)
  obtain ⟨S, hScard, hS⟩ := hsec2 t B ht2 ht3 hBT1 hDt hsave htsmall
  -- the horizon
  obtain ⟨H, hHdef⟩ : ∃ H : ℕ, H = ⌊(B : ℝ) + δ * (B : ℝ) / 2⌋₊ := ⟨_, rfl⟩
  have hδB := mul_nonneg hδpos.le hB0r
  have hHprop : ∀ h : ℕ,
      (L : ℝ) * (h : ℝ) ≤ (L : ℝ) * (B : ℝ) + 2 * ξ * (B : ℝ) → h ≤ H := by
    intro h hh
    rw [hHdef]
    apply Nat.le_floor
    have hL0 : (0 : ℝ) < (L : ℝ) := by linarith
    have h1 : (L : ℝ) * (h : ℝ) ≤ (L : ℝ) * ((B : ℝ) + δ * (B : ℝ) / 2) := by
      rw [hξdef] at hh
      linarith
    exact le_of_mul_le_mul_left h1 hL0
  have hcounted : ∀ x ∈ S,
      ∃ u : ℕ, u < 2 ^ H ∧ IsCounted A L u ∧ syr (syr u) = syr x := by
    intro x hxS
    obtain ⟨hx2, _, hxB, p, hxp, hclock, hgaps⟩ := hS x hxS
    exact exists_counted_of_retained hA1 hA2 hL hγ0 hξ0 (by rw [← hμdef]; exact hBd') hBe'
      hB12 hN394 hNξ (by rw [← hμdef]; exact hNμ) hj1 hjB1 hjB2 hcore hsuffix hc0 hty htper
      hx2 hxB hxp hclock hgaps hHprop
  have hcount := card_le_mul_exceptionalCount (A := A) (L := L) (H := H) S
    (fun x hx => ⟨(hS x hx).1, (hS x hx).2.2.1⟩) hcounted
  have hcountr : (S.card : ℝ) ≤ ((B : ℝ) + 2) * (exceptionalCount A L H : ℝ) := by
    exact_mod_cast hcount
  have hE := hPS' H
  have hHr : (H : ℝ) ≤ (B : ℝ) + δ * (B : ℝ) / 2 := by
    rw [hHdef]
    exact Nat.floor_le (by linarith)
  have hexp : (1 - δ) * (H : ℝ) ≤ (1 - δ / 2) * (B : ℝ) := by
    have h1 := mul_le_mul_of_nonneg_left hHr (by linarith : (0 : ℝ) ≤ 1 - δ)
    linarith [mul_nonneg (mul_nonneg hδpos.le hδpos.le) hB0r]
  have hpowH : (2 : ℝ) ^ ((1 - δ) * (H : ℝ)) ≤ (2 : ℝ) ^ ((1 - δ / 2) * (B : ℝ)) :=
    Real.rpow_le_rpow_of_exponent_le (by norm_num) hexp
  obtain ⟨Y, hYdef⟩ : ∃ Y : ℝ, Y = (2 : ℝ) ^ ((1 - δ / 2) * (B : ℝ)) := ⟨_, rfl⟩
  obtain ⟨Z, hZdef⟩ : ∃ Z : ℝ, Z = (2 : ℝ) ^ (δ / 4 * (B : ℝ)) := ⟨_, rfl⟩
  have hY0 : 0 < Y := by
    rw [hYdef]
    positivity
  have hZ0 : 0 < Z := by
    rw [hZdef]
    positivity
  have hYZ : Y * (Z * Z) = (2 : ℝ) ^ B := by
    rw [hYdef, hZdef, ← Real.rpow_add (show (0 : ℝ) < 2 by norm_num),
      ← Real.rpow_add (show (0 : ℝ) < 2 by norm_num), ← Real.rpow_natCast]
    congr 1
    ring
  rw [← hYdef] at hpowH
  rw [← hZdef] at hBc'
  obtain ⟨K, hKdef⟩ : ∃ K : ℝ, K = (t : ℝ) ^ (25 / 11 : ℝ) * D := ⟨_, rfl⟩
  rw [← hKdef] at hScard
  have ht0r : (0 : ℝ) < (t : ℝ) := by exact_mod_cast ht1
  have hK0 : 0 < K := by
    rw [hKdef]
    exact mul_pos (Real.rpow_pos_of_pos ht0r _) hD
  have hKZ : K ≤ Z * D := by
    rw [hKdef, hZdef]
    exact mul_le_mul_of_nonneg_right (htpow _ (by linarith)) hD.le
  have hB2pos : (0 : ℝ) ≤ (B : ℝ) + 2 := by linarith
  have hC0 : (0 : ℝ) ≤ C := by linarith
  have hS2 : (S.card : ℝ) ≤ ((B : ℝ) + 2) * (C * Y) := by
    have h1 : (exceptionalCount A L H : ℝ) ≤ C * Y :=
      hE.trans (mul_le_mul_of_nonneg_left hpowH hC0)
    exact hcountr.trans (mul_le_mul_of_nonneg_left h1 hB2pos)
  have h2B : (2 : ℝ) ^ B ≤ 2 * K * (((B : ℝ) + 2) * (C * Y)) := by
    have h1 := hScard.trans hS2
    rw [div_le_iff₀ (mul_pos two_pos hK0)] at h1
    linarith
  rw [← hYZ] at h2B
  have hZZ : Z * Z ≤ 2 * K * (((B : ℝ) + 2) * C) := by
    have h1 : Y * (Z * Z) ≤ Y * (2 * K * (((B : ℝ) + 2) * C)) := by linarith
    exact le_of_mul_le_mul_left h1 hY0
  have hlast : 2 * K * (((B : ℝ) + 2) * C) < Z * Z := by
    have hnn : (0 : ℝ) ≤ ((B : ℝ) + 2) * C := mul_nonneg hB2pos hC0
    have h1 := mul_le_mul_of_nonneg_right hKZ hnn
    have h2 : 2 * (Z * D * (((B : ℝ) + 2) * C)) = Z * (2 * C * D * ((B : ℝ) + 2)) := by ring
    have h3 := mul_lt_mul_of_pos_left hBc' hZ0
    linarith
  linarith

end Reduction

#check @Reduction.clauseB_of_link
#print axioms Reduction.clauseB_of_link

/-
The arc bound along the counted paths of the positive-density development.

This file is compiled against the repository AxiomMath/CollatzPositiveDensity
and is not part of it. Parts of it are adapted from files of that repository,
which are Copyright (c) 2026 Axiom Math and released under the Apache 2.0
license:

* `le_two_pow_mul_inverseOrbit`, `two_pow_le_inverseOrbit_append` and the
  induction of `two_pow_le_inverseOrbit_fullWord` follow the private lemmas
  and the main theorem of `CollatzPosDens/OrdinaryTime/OrbitLarge.lean`, with
  the bound `2^{3 (i + 1)} ≤ R_i^{202}` in place of `4096 ≤ R_i`;
* `exists_path_of_isSelectedPair` and the end of the proof of
  `exists_odd_starts_arc_bound` use lines of
  `CollatzPosDens/OrdinaryTime/CkAccelTime.lean`;
* `two_pow_le_tower`, `two_pow_le_three_pow`, `tower_bounds` and
  `exists_seedFactor` are the private lemmas of
  `CollatzPosDens/Main/MnInternal.lean` under other names, and
  `exists_goodSeed_sources` is the first part of the proof of that file's main
  theorem, with the source set kept in the conclusion.

The last theorem, `exists_odd_starts_arc_bound`, is stated with the
accelerated map `collatzAccel` and with nothing else of the repository.
-/

namespace LinkDeduction

open CollatzPosDens

/-! ### The values along one block -/

/-- Along a word `v` started from `R ≥ 2 · 2^{|v|}`, the inverse orbit loses at most a factor
`2` per step: `R ≤ 2^i R_i` for `i ≤ |v|`. -/
theorem le_two_pow_mul_inverseOrbit {v : Word} {R : ℚ}
    (hR : 2 ^ v.length * 2 ≤ R) {i : ℕ} (hi : i ≤ v.length) :
    R ≤ 2 ^ i * inverseOrbit v R i := by
  induction i with
  | zero => simp
  | succ i ih =>
    have hlt : i < v.length := hi
    have ih := ih hlt.le
    rw [inverseOrbit_succ v R hlt, invStep]
    set x := inverseOrbit v R i
    set a : ℕ := (v[i] : ℕ)
    have ha : 1 ≤ a := v[i].pos
    have h2i : (2 : ℚ) ^ (i + 1) ≤ 2 ^ v.length := pow_le_pow_right₀ (by norm_num) hlt
    have hpos : (0 : ℚ) < 2 ^ i := by positivity
    have hx : 2 ≤ x := by
      have : (2 : ℚ) ^ i * 2 * 2 ≤ 2 ^ i * x := by
        rw [pow_succ] at h2i; linarith
      nlinarith
    have h2a : (2 : ℚ) * x ≤ 2 ^ a * x := by
      have : (2 : ℚ) ≤ 2 ^ a := by
        calc (2 : ℚ) = 2 ^ 1 := by norm_num
          _ ≤ 2 ^ a := pow_le_pow_right₀ (by norm_num) ha
      nlinarith
    have hstep : x / 2 ≤ (2 ^ a * x - 1) / 3 := by
      rw [div_le_div_iff₀ (by norm_num) (by norm_num)]; linarith
    calc R ≤ 2 ^ i * x := ih
      _ = 2 ^ (i + 1) * (x / 2) := by rw [pow_succ]; ring
      _ ≤ 2 ^ (i + 1) * ((2 ^ a * x - 1) / 3) := by gcongr

/-- A block `v` with `5 |v| ≤ 8 b`, started from `R ≥ 16^b` with `b ≥ 1`: every value `y` of
its inverse orbit is positive and satisfies `2^{12 b} ≤ y^5`. -/
theorem two_pow_le_inverseOrbit_pow_five {v : Word} {R : ℚ} {b : ℕ}
    (hv : 5 * v.length ≤ 8 * b) (hb : 1 ≤ b) (hR : (16 : ℚ) ^ b ≤ R) {i : ℕ}
    (hi : i ≤ v.length) :
    0 < inverseOrbit v R i ∧ (2 : ℚ) ^ (12 * b) ≤ inverseOrbit v R i ^ 5 := by
  have h16 : (16 : ℚ) ^ b = 2 ^ (4 * b) := by rw [pow_mul]; norm_num
  have hR4 : (2 : ℚ) ^ (4 * b) ≤ R := h16 ▸ hR
  have hstart : (2 : ℚ) ^ v.length * 2 ≤ R := by
    calc (2 : ℚ) ^ v.length * 2 = 2 ^ (v.length + 1) := by rw [pow_succ]
      _ ≤ 2 ^ (4 * b) := pow_le_pow_right₀ (by norm_num) (by omega)
      _ ≤ R := hR4
  have key := le_two_pow_mul_inverseOrbit hstart hi
  have hRpos : (0 : ℚ) < R := lt_of_lt_of_le (by positivity) hR4
  set y := inverseOrbit v R i
  have hy : 0 < y := pos_of_mul_pos_right (hRpos.trans_le key) (by positivity)
  refine ⟨hy, ?_⟩
  have h5 : (2 : ℚ) ^ (8 * b) * 2 ^ (12 * b) ≤ 2 ^ (8 * b) * y ^ 5 := by
    calc (2 : ℚ) ^ (8 * b) * 2 ^ (12 * b) = (2 ^ (4 * b)) ^ 5 := by
          rw [← pow_add, ← pow_mul]; congr 1; ring
      _ ≤ (2 ^ i * y) ^ 5 := pow_le_pow_left₀ (by positivity) (hR4.trans key) 5
      _ = 2 ^ (5 * i) * y ^ 5 := by rw [mul_pow, ← pow_mul]; congr 2; ring
      _ ≤ 2 ^ (8 * b) * y ^ 5 :=
          mul_le_mul_of_nonneg_right (pow_le_pow_right₀ (by norm_num) (by omega))
            (by positivity)
  exact le_of_mul_le_mul_left h5 (by positivity)

/-- The arithmetic that turns the bound of a block into the bound of the path: if
`2^{12 b} ≤ y^5` and `15 (i + 1) ≤ 2424 b`, then `2^{3 (i + 1)} ≤ y^{202}`. -/
theorem two_pow_le_pow_of_block {y : ℚ} {b i : ℕ} (hy : 0 < y)
    (hb : (2 : ℚ) ^ (12 * b) ≤ y ^ 5) (hi : 15 * (i + 1) ≤ 2424 * b) :
    (2 : ℚ) ^ (3 * (i + 1)) ≤ y ^ 202 := by
  have h1 : ((2 : ℚ) ^ (3 * (i + 1))) ^ 5 ≤ (y ^ 202) ^ 5 := by
    calc ((2 : ℚ) ^ (3 * (i + 1))) ^ 5 = 2 ^ (15 * (i + 1)) := by
          rw [← pow_mul]; congr 1; ring
      _ ≤ 2 ^ (2424 * b) := pow_le_pow_right₀ (by norm_num) hi
      _ = (2 ^ (12 * b)) ^ 202 := by rw [← pow_mul]; congr 1; ring
      _ ≤ (y ^ 5) ^ 202 := pow_le_pow_left₀ (by positivity) hb 202
      _ = (y ^ 202) ^ 5 := by rw [← pow_mul, ← pow_mul]
  exact le_of_pow_le_pow_left₀ (by norm_num) (by positivity) h1

/-! ### Appending a block -/

/-- If the bound holds along `u` from `R`, where `5 |u| ≤ 8 s`, and `v` is a block with
`5 |v| ≤ 8 b` that starts from `src(u, R) ≥ 16^b`, where `24 s + 15 ≤ 2400 b`, then the bound
holds along `u v` from `R`. -/
theorem two_pow_le_inverseOrbit_append {u v : Word} {R : ℚ} {b s : ℕ}
    (hu : ∀ i ≤ u.length, (2 : ℚ) ^ (3 * (i + 1)) ≤ inverseOrbit u R i ^ 202)
    (hlen : 5 * u.length ≤ 8 * s) (hv : 5 * v.length ≤ 8 * b) (hb : 1 ≤ b)
    (hsum : 24 * s + 15 ≤ 2400 * b) (hR : (16 : ℚ) ^ b ≤ src u R) :
    ∀ i ≤ (u ++ v).length, (2 : ℚ) ^ (3 * (i + 1)) ≤ inverseOrbit (u ++ v) R i ^ 202 := by
  intro i hi
  rcases le_or_gt i u.length with hiu | hiu
  · rw [inverseOrbit_append_of_le_length u v R hiu]
    exact hu i hiu
  · obtain ⟨j, rfl⟩ := Nat.exists_eq_add_of_lt hiu
    have hj : j + 1 ≤ v.length := by simp at hi; omega
    rw [show u.length + j + 1 = u.length + (j + 1) by omega, inverseOrbit_append_length_add]
    obtain ⟨hy, hy5⟩ := two_pow_le_inverseOrbit_pow_five hv hb hR hj
    exact two_pow_le_pow_of_block hy hy5 (by omega)

/-! ### The bound along the full word -/

/-- **The arc bound along a full word.** Let `t₁` be an odd integer with `t₁ ≥ targetFloor` and
`(h, w)` a selected pair of level `(t₁, n, X)` with full word `𝐰` of length `d`. Then the inverse
orbit `R₀ = t₁, R₁, …, R_d` of `𝐰` from `t₁` satisfies `2^{3 (i + 1)} ≤ R_i^{202}` for every
`0 ≤ i ≤ d`. -/
theorem two_pow_le_inverseOrbit_fullWord {n : ℕ} {t₁ : ℤ} (hodd : Odd t₁)
    (ht₁ : (targetFloor : ℤ) ≤ t₁) {X : ℝ} {h : Fin n → Word} {w : Word}
    (hp : IsSelectedPair n X t₁ h w) {i : ℕ} (hi : i ≤ (fullWord h w).length) :
    (2 : ℚ) ^ (3 * (i + 1)) ≤ inverseOrbit (fullWord h w) t₁ i ^ 202 := by
  have hh := hp.mem_centralHistories
  have hend : ∀ j ≤ n, (16 : ℚ) ^ scale j ≤ historyEndpointAt t₁ h j := by
    intro j hj
    obtain ⟨m, hm, -, hmge⟩ := historyEndpointAt_large hodd ht₁ hh hj
    rw [hm]; exact_mod_cast hmge
  have ht₀ : (2 : ℚ) ≤ t₁ := by
    have : (2 : ℤ) ≤ t₁ :=
      calc (2 : ℤ) ≤ 16 ^ 1 := by norm_num
        _ ≤ 16 ^ 16544 := pow_le_pow_right₀ (by norm_num) (by norm_num)
        _ ≤ t₁ := targetFloor_le_iff.1 ht₁
    exact_mod_cast this
  have h0 := sixteen544_le_scale 0
  have hpre : ∀ k ≤ n,
      5 * ((List.ofFn h).take k).flatten.length ≤ 8 * ∑ m ∈ Finset.range k, scale m ∧
      ∀ i ≤ ((List.ofFn h).take k).flatten.length,
        (2 : ℚ) ^ (3 * (i + 1)) ≤ inverseOrbit ((List.ofFn h).take k).flatten t₁ i ^ 202 := by
    intro k
    induction k with
    | zero =>
      intro _
      refine ⟨by simp, ?_⟩
      intro i hi
      simp only [List.take_zero, List.flatten_nil, List.length_nil, Nat.le_zero] at hi
      subst hi
      rw [inverseOrbit_zero]
      calc (2 : ℚ) ^ (3 * (0 + 1)) = 2 ^ 3 := by norm_num
        _ ≤ 2 ^ 202 := pow_le_pow_right₀ (by norm_num) (by norm_num)
        _ ≤ (t₁ : ℚ) ^ 202 := pow_le_pow_left₀ (by norm_num) ht₀ 202
    | succ k ih =>
      intro hk
      have hkn : k < n := hk
      obtain ⟨hlen, hbound⟩ := ih hkn.le
      have hvlen := length_le_hb_of_mem_firstCrossing
        (centralFamily_subset_firstCrossing _ _
          (selectedTuples_mem_centralFamily hh.1 ⟨k, hkn⟩))
      rw [hb_eq] at hvlen
      have h5 : 5 * (h ⟨k, hkn⟩).length ≤ 8 * scale k := by
        simp only at hvlen
        omega
      have hs := sum_range_scale_add_le k
      have hk0 := sixteen544_le_scale k
      rw [flatten_take_succ_ofFn h hkn]
      refine ⟨?_, ?_⟩
      · rw [List.length_append, Finset.sum_range_succ]; omega
      · have hR := hend k hkn.le
        rw [historyEndpointAt] at hR
        exact two_pow_le_inverseOrbit_append hbound hlen h5 (by omega) (by omega) hR
  have hfull : ((List.ofFn h).take n).flatten = concatWord h := by
    rw [List.take_of_length_le List.length_ofFn.le, concatWord]
  obtain ⟨hlen, hbound⟩ := hpre n le_rfl
  rw [hfull] at hlen hbound
  have hR := hend n le_rfl
  rw [historyEndpointAt, hfull] at hR
  have hwlen := length_le_hb_of_mem_firstCrossing hp.mem_firstCrossing
  rw [hb_eq] at hwlen
  have hs := sum_range_scale_add_le n
  have hn0 := sixteen544_le_scale n
  rw [fullWord] at hi ⊢
  exact two_pow_le_inverseOrbit_append hbound hlen (by omega) (by omega) (by omega) hR i hi

/-! ### The forward path of a source -/

/-- Let `W` be admissible from a positive odd integer `R`, with source `m`. After `|W| - i`
accelerated steps the source stands at the term `R_i` of the inverse orbit. -/
theorem collatzAccel_iterate_eq_inverseOrbit {R : ℤ} {W : Word} (hW : Admissible (R : ℚ) W)
    (hpos : 0 < R) (hodd : Odd R) {m : ℕ} (hm : src W (R : ℚ) = m) {i : ℕ}
    (hi : i ≤ W.length) :
    ((collatzAccel^[W.length - i] m : ℕ) : ℚ) = inverseOrbit W R i := by
  obtain ⟨k, hk, hkpos, hkodd⟩ := hW.exists_inverseOrbit_eq_pos_odd hpos hodd hi
  have hsplit : Admissible (R : ℚ) (W.take i ++ W.drop i) := by rwa [List.take_append_drop]
  obtain ⟨-, hdrop⟩ := admissible_append.1 hsplit
  have hsrc : src (W.take i) (R : ℚ) = k := hk
  rw [hsrc] at hdrop
  obtain ⟨m', hm', hiter⟩ := hdrop.exists_collatzAccel_iterate_src hkpos hkodd
  have hmm : (m' : ℚ) = m := by
    rw [← hm', ← hm, ← hsrc, ← src_append, List.take_append_drop]
  have hmeq : m' = m := by exact_mod_cast hmm
  subst hmeq
  rw [List.length_drop] at hiter
  rw [hk]
  exact_mod_cast hiter

/-- **The path of a source.** Let `t₁` be a positive odd natural number with `t₁ ≥ targetFloor`
and `x` the source of a selected pair of level `(t₁, n, X)`. Then `x` reaches `t₁` after some
number `L` of accelerated steps, and the value `y` reached after `s ≤ L` steps satisfies
`2^{3 (L - s + 1)} ≤ y^{202}`. -/
theorem exists_path_of_isSelectedPair {t₁ : ℕ} (hpos : 0 < t₁) (hodd : Odd t₁)
    (hfloor : targetFloor ≤ t₁) {n : ℕ} {X : ℝ} {h : Fin n → Word} {w : Word}
    (hp : IsSelectedPair n X (t₁ : ℚ) h w) {x : ℤ}
    (hx : src w (historyEndpoint (t₁ : ℚ) h) = x) :
    ∃ L : ℕ, collatzAccel^[L] x.toNat = t₁ ∧
      ∀ s ≤ L, 2 ^ (3 * (L - s + 1)) ≤ (collatzAccel^[s] x.toNat) ^ 202 := by
  have hadm : Admissible (t₁ : ℚ) (fullWord h w) := by
    rw [fullWord, admissible_append]
    refine ⟨hp.mem_centralHistories.2, ?_⟩
    have := hp.admissible
    rwa [historyEndpoint_eq_src] at this
  have hsrcW : src (fullWord h w) (t₁ : ℚ) = x := by
    rw [← hx, historyEndpoint_eq_src, fullWord, src_append]
  have hadmZ : Admissible ((t₁ : ℤ) : ℚ) (fullWord h w) := by rwa [Int.cast_natCast]
  have hposZ : (0 : ℤ) < t₁ := by exact_mod_cast hpos
  have hoddZ : Odd (t₁ : ℤ) := by exact_mod_cast hodd
  have hfloorZ : (targetFloor : ℤ) ≤ t₁ := by exact_mod_cast hfloor
  have hpZ : IsSelectedPair n X ((t₁ : ℤ) : ℚ) h w := by rwa [Int.cast_natCast]
  obtain ⟨m, hm, hmt₁⟩ := hadmZ.exists_collatzAccel_iterate_src hposZ hoddZ
  have hxm : x = m := by
    have hm' := hm
    rw [Int.cast_natCast] at hm'
    have := hsrcW.symm.trans hm'
    exact_mod_cast this
  subst hxm
  rw [Int.toNat_natCast]
  refine ⟨(fullWord h w).length, by exact_mod_cast hmt₁, ?_⟩
  intro s hs
  have hi : (fullWord h w).length - s ≤ (fullWord h w).length := Nat.sub_le _ _
  have hval := collatzAccel_iterate_eq_inverseOrbit hadmZ hposZ hoddZ hm hi
  rw [Nat.sub_sub_self hs] at hval
  have hbound := two_pow_le_inverseOrbit_fullWord hoddZ hfloorZ hpZ hi
  rw [← hval] at hbound
  exact_mod_cast hbound

/-! ### The count with its source set -/

/-- The exponent comparisons behind the tower constant, for variables `q`, `L`, `E` with `5 ≤ q`,
`L ≤ 3^q` and `16·3^q < 2^2^E`: `2^5 · 2^L · 2^{5·3^q} ≤ tow₃(E)` and
`2^{212} · (2^{5·3^q})^3 ≤ tow₃(E)`. -/
theorem two_pow_le_tower {q L E : ℕ} (hq : 5 ≤ q) (hL : L ≤ 3 ^ q)
    (hT : 16 * 3 ^ q < 2 ^ 2 ^ E) :
    2 ^ 5 * 2 ^ L * 2 ^ (5 * 3 ^ q) ≤ tower 3 E ∧
      2 ^ 212 * (2 ^ (5 * 3 ^ q)) ^ 3 ≤ tower 3 E := by
  have h5 : 3 ^ 5 ≤ 3 ^ q := Nat.pow_le_pow_right (by norm_num) hq
  rw [tower_three, ← pow_add, ← pow_add, ← pow_mul, ← pow_add]
  generalize 3 ^ q = x at h5 hL hT ⊢
  generalize 2 ^ 2 ^ E = T at hT ⊢
  norm_num at h5
  exact ⟨Nat.pow_le_pow_right (by norm_num) (by omega),
    Nat.pow_le_pow_right (by norm_num) (by omega)⟩

/-- `2^n ≤ 3^q` for variables `n ≤ q`. -/
theorem two_pow_le_three_pow {n q : ℕ} (hq : n ≤ q) : 2 ^ n ≤ 3 ^ q :=
  (Nat.pow_le_pow_right Nat.two_pos hq).trans (Nat.pow_le_pow_left (by decide) q)

/-- The real form of `two_pow_le_tower`, with the factor `P = 2^{5·3^q}`: `1 ≤ P`,
`32 · 2^L · P ≤ tow₃(E)` and `2^{212} · P^3 ≤ tow₃(E)`. -/
theorem tower_bounds {q L E : ℕ} (hq : 5 ≤ q) (hL : L ≤ 3 ^ q)
    (hT : 16 * 3 ^ q < 2 ^ 2 ^ E) :
    1 ≤ 2 ^ (5 * 3 ^ q) ∧ (32 : ℝ) * 2 ^ L * ((2 ^ (5 * 3 ^ q) : ℕ) : ℝ) ≤ (tower 3 E : ℝ) ∧
      (2 : ℝ) ^ 212 * ((2 ^ (5 * 3 ^ q) : ℕ) : ℝ) ^ 3 ≤ (tower 3 E : ℝ) := by
  obtain ⟨h1, h2⟩ := two_pow_le_tower hq hL hT
  refine ⟨Nat.one_le_two_pow, ?_, ?_⟩
  · have h1' : ((2 ^ 5 * 2 ^ L * 2 ^ (5 * 3 ^ q) : ℕ) : ℝ) ≤ (tower 3 E : ℝ) := by
      exact_mod_cast h1
    rw [Nat.cast_mul, Nat.cast_mul, Nat.cast_pow, Nat.cast_pow] at h1'
    norm_num at h1' ⊢
    exact h1'
  · have h2' : ((2 ^ 212 * (2 ^ (5 * 3 ^ q)) ^ 3 : ℕ) : ℝ) ≤ (tower 3 E : ℝ) := by
      exact_mod_cast h2
    rw [Nat.cast_mul, Nat.cast_pow, Nat.cast_pow] at h2'
    exact_mod_cast h2'

/-- The seed factor of the count: `𝓜(t) = P t` for a natural number `P ≥ 1` with
`32 · 2^{Λ_cov} · P ≤ D_A` and `2^{212} · P^3 ≤ D_A` (namely `P = 2^{5·3^{q_*}}`). -/
theorem exists_seedFactor (t : ℕ) :
    ∃ P : ℕ, 1 ≤ P ∧ (32 : ℝ) * 2 ^ covExp * P ≤ towerConstant ∧
      (2 : ℝ) ^ 212 * (P : ℝ) ^ 3 ≤ towerConstant ∧ seedBound t = P * t := by
  have hq : 352 ≤ CollatzPosDens.conductor := three_hundred_fifty_two_le_conductor
  have hL : covExp ≤ 3 ^ CollatzPosDens.conductor := covExp_def ▸ two_pow_le_three_pow hq
  obtain ⟨h1, h2, h3⟩ := tower_bounds (le_trans (by norm_num) hq) hL
    sixteen_mul_three_pow_conductor_lt_two_pow_two_pow_towerExp
  rw [towerConstant_eq_tower]
  exact ⟨_, h1, h2, h3, seedBound_def t⟩

/-- **The count with its source set.** For `t` not divisible by `3` and every real `X ≥ D_A t`
there are a `t`-good seed `M` and a generation `j` such that the source set `𝒮_{j,X/32}(M)` has
at least `X / (t ^ κ_t D_A)` members, all of them in `[X / 32, X)`; here `D_A = towerConstant`
and `κ_t = targetExp`. -/
theorem exists_goodSeed_sources {t : ℕ} (ht3 : ¬ 3 ∣ t) {X : ℝ}
    (hX : (towerConstant : ℝ) * t ≤ X) :
    ∃ M j : ℕ, GoodSeed t M ∧ targetFloor ≤ M ∧
      X / ((t : ℝ) ^ (targetExp : ℝ) * towerConstant) ≤
        ((sources j (X / 32) (M : ℚ)).ncard : ℝ) ∧
      ∀ x ∈ sources j (X / 32) (M : ℚ), X / 32 ≤ (x : ℝ) ∧ (x : ℝ) < X := by
  have ht : 0 < t := Nat.pos_of_ne_zero (by rintro rfl; exact ht3 (dvd_zero 3))
  obtain ⟨P, hP1, hD1R, hD2R, hseed⟩ := exists_seedFactor t
  obtain ⟨M, hM⟩ := exists_goodSeed t ht ht3
  have h16 : targetFloor ≤ M := by
    have hlow := hM.lower
    rw [seedShift_def] at hlow
    rw [targetFloor_def]
    generalize scale 0 = b at hlow ⊢
    have h2 : 16 ^ b = 2 ^ (4 * b) := by rw [pow_mul]; norm_num
    rw [h2]
    exact (Nat.le_mul_of_pos_right _ ht).trans hlow.le
  have hMpos : (0 : ℝ) < M := by exact_mod_cast hM.pos
  have hupper : M < P * t := hseed ▸ hM.upper
  have hupperR : (M : ℝ) < P * t := by exact_mod_cast hupper
  have hP1R : (1 : ℝ) ≤ P := by exact_mod_cast hP1
  have htR : (1 : ℝ) ≤ t := by exact_mod_cast ht
  have hC : (0 : ℝ) ≤ 2 ^ covExp := by positivity
  generalize (towerConstant : ℝ) = D at hX hD1R hD2R ⊢
  have hZge : (2 : ℝ) ^ covExp * (M : ℝ) ≤ X / 32 := by
    rw [le_div_iff₀ (by norm_num)]
    generalize (2 : ℝ) ^ covExp = C at hD1R hC ⊢
    calc C * M * 32 ≤ C * (P * t) * 32 := by gcongr
      _ = (32 * C * P) * t := by ring
      _ ≤ D * t := by gcongr
      _ ≤ X := hX
  have hX0 : 0 < X := by
    have h32 : (32 : ℝ) ≤ 32 * 2 ^ covExp * P := by
      have hC1 : (1 : ℝ) ≤ 2 ^ covExp := one_le_pow₀ (by norm_num)
      generalize (2 : ℝ) ^ covExp = C at hC1 ⊢
      nlinarith
    nlinarith
  obtain ⟨j, hj, hZ⟩ := exists_isAdmissibleScale_of_goodSeed hM.odd h16 hZge
  have hZpos : 0 < X / 32 := hZ.pos
  have hU := lt_unweightedMass_of_goodSeed hM.odd h16 hM.not_syrPeriodic
    hM.lt_weightedCentralSum hj hZ
  have hch := mul_unweightedMass_le_of_odd hM.odd h16 hM.not_syrPeriodic hZ
  refine ⟨M, j, hM, h16, ?_, ?_⟩
  · have hκ : (targetExp : ℝ) = 25 / 11 := targetExp_cast
    set κ : ℝ := (targetExp : ℝ) with hκdef
    set e : ℝ := (M : ℝ) ^ (-κ) with he
    have hsplit : (M : ℝ) ^ (1 - κ) = M * e := by
      rw [he, sub_eq_add_neg, Real.rpow_add hMpos, Real.rpow_one]
    rw [hsplit] at hU
    have h1 : M * ((2 : ℝ) ^ (-(countExp : ℤ)) * e * (X / 32)) ≤
        M * ((sources j (X / 32) (M : ℚ)).ncard : ℝ) := by
      calc M * ((2 : ℝ) ^ (-(countExp : ℤ)) * e * (X / 32))
          = X / 32 * ((2 : ℝ) ^ (-(countExp : ℤ)) * (M * e)) := by ring
        _ ≤ X / 32 * unweightedMass j (X / 32) M := mul_le_mul_of_nonneg_left hU.le hZpos.le
        _ ≤ M * (sources j (X / 32) (M : ℚ)).ncard := hch
    have h2 : (2 : ℝ) ^ (-(countExp : ℤ)) * e * (X / 32) ≤
        (sources j (X / 32) (M : ℚ)).ncard := le_of_mul_le_mul_left h1 hMpos
    rw [countExp_def] at h2
    have hPt : (0 : ℝ) < P * t := by positivity
    set A : ℝ := ((P : ℝ) * t) ^ κ with hAdef
    have hA : 0 < A := Real.rpow_pos_of_pos hPt _
    have hAe : A⁻¹ ≤ e := by
      rw [hAdef, ← Real.rpow_neg hPt.le]
      exact Real.rpow_le_rpow_of_nonpos hMpos hupperR.le (by rw [hκ]; norm_num)
    have hPκ : (P : ℝ) ^ κ ≤ (P : ℝ) ^ (3 : ℕ) := by
      rw [← Real.rpow_natCast]
      exact Real.rpow_le_rpow_of_exponent_le hP1R (by rw [hκ]; norm_num)
    have htκ : 0 ≤ (t : ℝ) ^ κ := by positivity
    have hden : (2 : ℝ) ^ 212 * A ≤ (t : ℝ) ^ κ * D := by
      rw [hAdef, Real.mul_rpow (by positivity) (by positivity)]
      calc (2 : ℝ) ^ 212 * ((P : ℝ) ^ κ * (t : ℝ) ^ κ)
          ≤ (2 : ℝ) ^ 212 * ((P : ℝ) ^ 3 * (t : ℝ) ^ κ) := by gcongr
        _ = (t : ℝ) ^ κ * ((2 : ℝ) ^ 212 * (P : ℝ) ^ 3) := by ring
        _ ≤ (t : ℝ) ^ κ * D := by gcongr
    calc X / ((t : ℝ) ^ κ * D) ≤ X / ((2 : ℝ) ^ 212 * A) :=
          div_le_div_of_nonneg_left hX0.le (by positivity) hden
      _ = (2 : ℝ) ^ (-((207 : ℕ) : ℤ)) * A⁻¹ * (X / 32) := by
          rw [zpow_neg, zpow_natCast]
          field_simp
          ring
      _ ≤ (2 : ℝ) ^ (-((207 : ℕ) : ℤ)) * e * (X / 32) := by gcongr
      _ ≤ (sources j (X / 32) (M : ℚ)).ncard := h2
  · intro x hx
    have hwin := sources_subset_Ico_of_odd (t := (M : ℤ)) (by exact_mod_cast hM.odd)
      (by exact_mod_cast h16) (by simpa only [Int.cast_natCast] using hZ)
      ⟨x, by simpa only [Int.cast_natCast] using hx, rfl⟩
    obtain ⟨hlo, hhi⟩ := hwin
    exact ⟨hlo, by linarith⟩

/-! ### The statement that the link uses -/

/-- **The counted starts with their arc bound.** Let `t` be a natural number not divisible by `3`
and `X ≥ 2^2^2^163 t` real. There is a finite set of at least `X / (t^{25/11} 2^2^2^163)` odd
numbers in `[X / 32, X)`, each of which reaches the odd part of `t` after some number `p` of
accelerated steps, such that the value `y` reached after `s` steps, which stands `p - s` steps
before the end, satisfies `2^{3 (p - s)} ≤ y^{202}`, for every `0 ≤ s ≤ p`. -/
theorem exists_odd_starts_arc_bound {t : ℕ} (ht3 : ¬ 3 ∣ t) {X : ℝ}
    (hX : (2 : ℝ) ^ 2 ^ 2 ^ 163 * t ≤ X) :
    ∃ S : Finset ℕ,
      X / ((t : ℝ) ^ (25 / 11 : ℝ) * 2 ^ 2 ^ 2 ^ 163) ≤ (S.card : ℝ) ∧
      ∀ x ∈ S, Odd x ∧ X / 32 ≤ (x : ℝ) ∧ (x : ℝ) < X ∧
        ∃ p : ℕ, collatzAccel^[p] x = t / 2 ^ padicValNat 2 t ∧
          ∀ s ≤ p, 2 ^ (3 * (p - s)) ≤ (collatzAccel^[s] x) ^ 202 := by
  have ht : 0 < t := Nat.pos_of_ne_zero (by rintro rfl; exact ht3 (dvd_zero 3))
  have hD : (towerConstant : ℝ) = (2 : ℝ) ^ 2 ^ 2 ^ 163 := by
    rw [towerConstant_def, towerExp_def, Nat.cast_pow, Nat.cast_ofNat]
  have hκ : (targetExp : ℝ) = 25 / 11 := targetExp_cast
  have hX' : (towerConstant : ℝ) * t ≤ X := by rw [hD]; exact hX
  obtain ⟨M, j, hM, h16, hcount, hwin⟩ := exists_goodSeed_sources ht3 hX'
  rw [hD, hκ] at hcount
  have hfin : (sources j (X / 32) (M : ℚ)).Finite := sources_finite _ _ _
  have hinj : Set.InjOn Int.toNat (sources j (X / 32) (M : ℚ)) := by
    intro a ha b hb hab
    have ha0 : 0 ≤ a := (hM.pos_odd_of_mem_sources ha).1.le
    have hb0 : 0 ≤ b := (hM.pos_odd_of_mem_sources hb).1.le
    simpa [Int.toNat_of_nonneg ha0, Int.toNat_of_nonneg hb0] using
      congrArg (fun k : ℕ => (k : ℤ)) hab
  classical
  refine ⟨hfin.toFinset.image Int.toNat, ?_, ?_⟩
  · have hcard : (hfin.toFinset.image Int.toNat).card =
        (sources j (X / 32) (M : ℚ)).ncard := by
      rw [Finset.card_image_of_injOn (by rw [Set.Finite.coe_toFinset]; exact hinj),
        Set.ncard_eq_toFinset_card _ hfin]
    rw [hcard]
    exact hcount
  · intro n hn
    obtain ⟨x, hxT, rfl⟩ := Finset.mem_image.1 hn
    rw [Set.Finite.mem_toFinset] at hxT
    obtain ⟨hlo, hhi⟩ := hwin x hxT
    obtain ⟨hx', hxodd⟩ := hM.odd_toNat_of_mem_sources hxT
    have hcast : ((x.toNat : ℕ) : ℝ) = (x : ℝ) := by rw [← Int.cast_natCast, hx']
    refine ⟨hxodd, by rw [hcast]; exact hlo, by rw [hcast]; exact hhi, ?_⟩
    obtain ⟨⟨h, w⟩, hpair, hsrc⟩ := hxT
    dsimp only at hsrc
    obtain ⟨L, hL, hbound⟩ := exists_path_of_isSelectedPair hM.pos hM.odd h16 hpair hsrc
    obtain ⟨a, -, ha⟩ := hM.two_pow_mul
    have hMt : collatzAccel M = t / 2 ^ padicValNat 2 t := by
      rw [collatzAccel_def, ha, padicValNat.mul (by positivity) ht.ne', padicValNat.prime_pow,
        pow_add, Nat.mul_div_mul_left _ _ (by positivity)]
    refine ⟨L + 1, by rw [Function.iterate_succ_apply', hL, hMt], ?_⟩
    intro s hs
    rcases Nat.lt_or_ge s (L + 1) with hlt | hge
    · have hsL : s ≤ L := Nat.lt_succ_iff.1 hlt
      have hb := hbound s hsL
      rwa [show L + 1 - s = L - s + 1 by omega]
    · have hs' : s = L + 1 := le_antisymm hs hge
      subst hs'
      rw [Nat.sub_self, Nat.mul_zero, pow_zero, Function.iterate_succ_apply', hL, hMt]
      have hdvd : 2 ^ padicValNat 2 t ∣ t := pow_padicValNat_dvd
      have hpos : 0 < t / 2 ^ padicValNat 2 t :=
        Nat.div_pos (Nat.le_of_dvd ht hdvd) (by positivity)
      exact Nat.one_le_pow _ _ hpos

end LinkDeduction

/-! ### The link, from the positive-density development -/

namespace Reduction

/-- The accelerated map of the positive-density development is the map `syr`. -/
theorem collatzAccel_eq_syr : collatzAccel = syr := funext fun _ => rfl

/-- The hypothesis of section 2 holds with the constant `2^2^2^163`. -/
theorem link : Link ((2 : ℝ) ^ 2 ^ 2 ^ 163) := by
  intro t ht3 X hX
  have h := LinkDeduction.exists_odd_starts_arc_bound ht3 hX
  rw [collatzAccel_eq_syr] at h
  exact h

/-- **Section 2, from the link.** The statement of `section_two` with the constant
`2^2^2^163` and no hypothesis on the link. -/
theorem section_two_link {N M : ℕ} (hN : 64 ≤ N) (hM : 2 ≤ M) :
    ∃ C δ : ℝ, 0 < C ∧ 0 < δ ∧ ∀ t B : ℕ, ¬ 2 ∣ t → ¬ 3 ∣ t → 256 * M * M + 4 ≤ B →
      (2 : ℝ) ^ 2 ^ 2 ^ 163 * (t : ℝ) ≤ (2 : ℝ) ^ B →
      10 * C * ((t : ℝ) ^ (25 / 11 : ℝ) * (2 : ℝ) ^ 2 ^ 2 ^ 163) ≤ (2 : ℝ) ^ (δ * (B : ℝ)) →
      t < 2 ^ ((B - 4) / M / 2) →
      ∃ S : Finset ℕ,
        (2 : ℝ) ^ B / (2 * ((t : ℝ) ^ (25 / 11 : ℝ) * (2 : ℝ) ^ 2 ^ 2 ^ 163)) ≤ (S.card : ℝ) ∧
        ∀ x ∈ S, ¬ 2 ∣ x ∧ 2 ^ B ≤ 32 * x ∧ x < 2 ^ B ∧
          ∃ p : ℕ, syr^[p] x = t ∧
            |(2 - Real.logb 2 3) * (p : ℝ) - (B : ℝ)| ≤
              ((128 * B / N : ℕ) : ℝ) + 69 * ((B / M : ℕ) : ℝ) + 5 ∧
            ∀ l ≤ p, 2 * gaps (word l x) ≤ l + (2 * (128 * B / N) + 68 * (B / M)) ∧
              l ≤ 2 * gaps (word l x) + (2 * (128 * B / N) + 68 * (B / M)) :=
  section_two hN hM (by positivity) link

end Reduction

#print axioms Reduction.link
#check @Reduction.section_two_link
#print axioms Reduction.section_two_link

/-! ### The goal: clause (b), and L527 from a power saving -/

namespace Reduction

open Collatz

/-- Clause (b): a power saving for the count makes every slope above the critical one
admissible. -/
theorem admissible_of_powerSaving {A : ℝ} {L : ℕ} (hA1 : 1 < A) (hA2 : A < 7 / 3) (hL : 3 ≤ L)
    (h : PowerSaving A L) {a : ℝ} (ha : criticalSlope A L < a) : Admissible a :=
  clauseB_of_link (by positivity) link hA1 hA2 hL h ha

/-- The goal of the side project: a power saving for `E_{9/4,32}` gives L527. -/
theorem l527_of_powerSaving (h : PowerSaving (9 / 4) 32) : L527.statement :=
  l527_of_powerSaving_of_clauseB (clauseB_of_link (by positivity) link) h

end Reduction

#check @Reduction.admissible_of_powerSaving
#print axioms Reduction.admissible_of_powerSaving
#check @Reduction.l527_of_powerSaving
#print axioms Reduction.l527_of_powerSaving

/-! ### The definitions of the statements, as Lean elaborated them

The commands below prove nothing. They print the definitions that the three
final statements use, with the type of every numeral and of every coercion. -/

section

set_option pp.numericTypes true
set_option pp.coercions.types true

#print Collatz.collatzT
#print Collatz.L527.statement
#print Reduction.oddCount
#print Reduction.IsRunStart
#print Reduction.runCount
#print Reduction.NoRepeatBefore
#print Reduction.Admissible
#print Reduction.syr
#print Reduction.expo
#print Reduction.gapCount
#print Reduction.consumedTime
#print Reduction.bitLength
#print Reduction.IsCounted
#print Reduction.exceptionalCount
#print Reduction.PowerSaving
#print Reduction.kappa
#print Reduction.criticalSlope

end
