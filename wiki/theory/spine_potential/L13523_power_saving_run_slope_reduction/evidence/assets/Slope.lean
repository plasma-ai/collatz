import Mathlib

/-!
An admissible slope at most 7/3 gives the formal statement of L527.

This file is a side project compiled on the Lean version of an outside
development; it is not part of the corpus's Lean tree. Its first part is
copied from that tree, verbatim: the shortcut map with its two unfolding
lemmas (`lean/Collatz/Core/Maps.lean`), the definition of a divergent orbit
(`lean/Collatz/SpinePotential/L529_NoDivergentOrbit/Statement.lean`) and the
whole of `lean/Collatz/SpinePotential/L527_G1TowerKill/Statement.lean`. Its
second part, the namespace `Reduction`, is the proof.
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