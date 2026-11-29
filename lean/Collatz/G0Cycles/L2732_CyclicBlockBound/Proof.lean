/-
Collatz/G0Cycles/L2732_CyclicBlockBound/Proof.lean -- proof of claim L2732.

Wiki claim: wiki/theory/g0_cycles/shifted_gcd/L2732_cyclic_block_bound (see
Statement.lean for the statement transcription; the card's _proof.md page
carries the prose proof this module renders).

Proof route:

* From the L2731 conclusions (`part_main`): the integers `U_i` are positive and
  satisfy `2^(e_i) U_(i+1) = 3 U_i + d t_i`, with `rho d = M` and
  `M t_i + 1 = 2^(e_i - 1)`; `d` is odd (`seq_facts`, `rho_facts`).
* One block in integers (`block_nat`): along a run of ones `2 U_(i+1) = 3 U_i`;
  at the letter `1 + b` the numbers `t` and `d` are odd, so `U` is odd there;
  hence `U_start = 2^(a-1) c` with `c` positive and odd, and the block closes by
  `2^(b+1) U_next = 3^a c + d t`.
* Blocks as a cyclic system (`Cyc`, `cyc_inst`): `v_i = rho c_i >= rho` satisfy
  `2^(a_(i+1) + b_i) v_(i+1) = 3^(a_i) v_i + 2^(b_i) - 1`, and the block sums
  are `K` and `E`.
* Real analysis of the system: with `w_i = 2^(a_i) v_i`, `y_i = (alpha - 1) a_i - b_i`
  one has `w_(i+1) = 2^(y_i) w_i + h_i`, `0 < h_i < 1` (`hw`); unrolling once
  around the circle (`unroll`, `w_bound`) gives `v_i < m F 2^(R_i - a_i)` with
  `R_i` the maximal backward sum of `y` (`RR`, `V_bound`). A phase with
  `R = 0` exists (`exists_zero`); with `c = max_i (a_i - R_i)` the recursion
  `R_(i+1) <= max(0, R_i + y_i)` gives `R_(s+j) <= (alpha^j - 1) c`, so
  `c >= K / sum alpha^j` (`main_bound`); `alpha < 8/5` from `3^5 < 2^8`.
* The run bound: at a maximum of `S_j - jE/K` the block prefix sums satisfy
  `sum_(k<u)(a_k + b_k) <= (E/K) P_u` (`hpre` in `claim`), which gives
  `b_0 < a_0`, hence `H <= b_0 < a_0`, `m H <= E - K < K`, and (`RR_m_le`)
  `R = 0` at the rotated phase, so `V_bound` yields `rho c < m F 2^(-L-1)`.
-/
import Collatz.G0Cycles.L2732_CyclicBlockBound.Statement
import Collatz.G0Cycles.L2731_CyclicDenominator.Proof

namespace Collatz.L2732

open Collatz.L2731

section Alpha

theorem alpha_gt_one : 1 < alpha := by
  unfold alpha
  rw [Real.lt_logb_iff_rpow_lt (by norm_num) (by norm_num)]
  norm_num

theorem two_rpow_alpha : (2 : ℝ) ^ alpha = 3 :=
  Real.rpow_logb (by norm_num) (by norm_num) (by norm_num)

theorem alpha_lt : alpha < 8 / 5 := by
  have h3 : (3 : ℝ) ^ (5 : ℝ) = 243 := by
    rw [show (5 : ℝ) = ((5 : ℕ) : ℝ) by norm_num, Real.rpow_natCast]; norm_num
  have h2 : (2 : ℝ) ^ (8 : ℝ) = 256 := by
    rw [show (8 : ℝ) = ((8 : ℕ) : ℝ) by norm_num, Real.rpow_natCast]; norm_num
  have h : (2 : ℝ) ^ (alpha * 5) < (2 : ℝ) ^ (8 : ℝ) := by
    rw [Real.rpow_mul (by norm_num), two_rpow_alpha, h3, h2]; norm_num
  have := (Real.rpow_lt_rpow_left_iff (by norm_num : (1 : ℝ) < 2)).mp h
  linarith

theorem alpha_pow (n : ℕ) : (2 : ℝ) ^ (alpha * n) = 3 ^ n := by
  rw [Real.rpow_mul (by norm_num), two_rpow_alpha, Real.rpow_natCast]

end Alpha

section Analysis

/-- The cyclic block system: periodic block lengths `A`, `B` and the positive
reals `V` satisfying the closing recurrence of the blocks. -/
structure Cyc (m K E : ℕ) (A B : ℕ → ℕ) (V : ℕ → ℝ) : Prop where
  hm : 0 < m
  Aper : ∀ n, A (n + m) = A n
  Bper : ∀ n, B (n + m) = B n
  Vper : ∀ n, V (n + m) = V n
  Apos : ∀ n, 1 ≤ A n
  sumA : ∑ k ∈ Finset.range m, A k = K
  sumAB : ∑ k ∈ Finset.range m, (A k + B k) = E
  hDE : 3 ^ K < 2 ^ E
  step : ∀ n, (2 : ℝ) ^ (A (n + 1) + B n) * V (n + 1) = 3 ^ A n * V n + 2 ^ B n - 1

variable {m K E : ℕ} {A B : ℕ → ℕ} {V : ℕ → ℝ}

/-- `y_n = (alpha - 1) A_n - B_n`. -/
noncomputable def yy (A B : ℕ → ℕ) (n : ℕ) : ℝ := (alpha - 1) * A n - B n

/-- The prefix sums of `y`. -/
noncomputable def pre (A B : ℕ → ℕ) (n : ℕ) : ℝ := ∑ k ∈ Finset.range n, yy A B k

/-- `R_N`: the maximum of the backward sums of `y` of lengths `0, ..., m` ending before `N`. -/
noncomputable def RR (m : ℕ) (A B : ℕ → ℕ) (N : ℕ) : ℝ :=
  (Finset.range (m + 1)).sup' ⟨0, Finset.mem_range.mpr (Nat.succ_pos m)⟩
    (fun t => pre A B N - pre A B (N - t))

/-- `w_n = 2^(A_n) V_n`. -/
noncomputable def ww (V : ℕ → ℝ) (A : ℕ → ℕ) (n : ℕ) : ℝ := (2 : ℝ) ^ A n * V n

/-- `h_n = 1 - 2^(-B_n)`. -/
noncomputable def hh (B : ℕ → ℕ) (n : ℕ) : ℝ := 1 - ((2 : ℝ) ^ B n)⁻¹

theorem sum_window {f : ℕ → ℝ} (hf : ∀ n, f (n + m) = f n) (s : ℕ) :
    ∑ k ∈ Finset.range m, f (s + k) = ∑ k ∈ Finset.range m, f k := by
  induction s with
  | zero => simp
  | succ s ih =>
    have h1 := Finset.sum_range_succ (fun k => f (s + k)) m
    have h2 := Finset.sum_range_succ' (fun k => f (s + k)) m
    have h3 : ∑ k ∈ Finset.range m, f (s + (k + 1)) = ∑ k ∈ Finset.range m, f (s + 1 + k) :=
      Finset.sum_congr rfl (fun k _ => by rw [show s + (k + 1) = s + 1 + k by ring])
    rw [h3, add_zero] at h2
    rw [← ih]
    rw [hf s] at h1
    linarith

theorem yy_per (h : Cyc m K E A B V) (n : ℕ) : yy A B (n + m) = yy A B n := by
  unfold yy; rw [h.Aper, h.Bper]

theorem sum_yy (h : Cyc m K E A B V) :
    ∑ k ∈ Finset.range m, yy A B k = alpha * K - E := by
  have hA : ∑ k ∈ Finset.range m, (A k : ℝ) = K := by exact_mod_cast h.sumA
  have hAB : ∑ k ∈ Finset.range m, ((A k : ℝ) + B k) = E := by exact_mod_cast h.sumAB
  rw [Finset.sum_add_distrib, hA] at hAB
  simp only [yy]
  rw [Finset.sum_sub_distrib, ← Finset.mul_sum, hA]
  linarith

theorem pre_add (h : Cyc m K E A B V) (n : ℕ) :
    pre A B (n + m) = pre A B n + (alpha * K - E) := by
  unfold pre
  rw [Finset.sum_range_add, sum_window (yy_per h) n, sum_yy h]

theorem alphaK_lt (h : Cyc m K E A B V) : alpha * K < E := by
  have h1 : (3 : ℝ) ^ K < 2 ^ E := by exact_mod_cast h.hDE
  have h2 : (2 : ℝ) ^ (alpha * K) < (2 : ℝ) ^ (E : ℝ) := by
    rw [alpha_pow, Real.rpow_natCast]; exact h1
  exact (Real.rpow_lt_rpow_left_iff (by norm_num : (1 : ℝ) < 2)).mp h2

theorem rpow_yy (A B : ℕ → ℕ) (n : ℕ) :
    (2 : ℝ) ^ (yy A B n) = 3 ^ A n / 2 ^ (A n + B n) := by
  have : yy A B n = alpha * (A n : ℕ) - ((A n + B n : ℕ) : ℝ) := by
    unfold yy; push_cast; ring
  rw [this, Real.rpow_sub (by norm_num), alpha_pow, Real.rpow_natCast]

theorem ww_per (h : Cyc m K E A B V) (n : ℕ) : ww V A (n + m) = ww V A n := by
  unfold ww; rw [h.Aper, h.Vper]

theorem hw (h : Cyc m K E A B V) (n : ℕ) :
    ww V A (n + 1) = (2 : ℝ) ^ (yy A B n) * ww V A n + hh B n := by
  have hr := h.step n
  have hp : (0 : ℝ) < 2 ^ B n := by positivity
  have hq : (0 : ℝ) < 2 ^ A n := by positivity
  rw [rpow_yy]
  unfold ww hh
  rw [pow_add] at hr ⊢
  field_simp
  field_simp at hr
  linarith

theorem unroll (h : Cyc m K E A B V) (n t : ℕ) :
    ww V A (n + t) = (2 : ℝ) ^ (pre A B (n + t) - pre A B n) * ww V A n +
      ∑ u ∈ Finset.range t,
        (2 : ℝ) ^ (pre A B (n + t) - pre A B (n + u + 1)) * hh B (n + u) := by
  induction t with
  | zero => simp
  | succ t ih =>
    have hs : pre A B (n + (t + 1)) = pre A B (n + t) + yy A B (n + t) := by
      unfold pre; rw [← add_assoc, Finset.sum_range_succ]
    have key : ∀ x : ℝ, (2 : ℝ) ^ (pre A B (n + (t + 1)) - x) =
        (2 : ℝ) ^ (yy A B (n + t)) * (2 : ℝ) ^ (pre A B (n + t) - x) := by
      intro x
      rw [← Real.rpow_add (by norm_num), hs]
      congr 1; ring
    rw [← add_assoc, hw h, ih, Finset.sum_range_succ]
    rw [← add_assoc] at key hs
    rw [sub_self, Real.rpow_zero, one_mul]
    simp only [key, mul_add, Finset.mul_sum, mul_assoc]
    ring

theorem le_RR (N t : ℕ) (ht : t ≤ m) :
    pre A B N - pre A B (N - t) ≤ RR m A B N :=
  Finset.le_sup' (fun t => pre A B N - pre A B (N - t))
    (Finset.mem_range.mpr (Nat.lt_succ_of_le ht))

theorem RR_nonneg (N : ℕ) : 0 ≤ RR m A B N := by
  have := le_RR (m := m) (A := A) (B := B) N 0 (Nat.zero_le _)
  simpa using this

theorem RR_le {N : ℕ} {x : ℝ} (hx : ∀ t ≤ m, pre A B N - pre A B (N - t) ≤ x) :
    RR m A B N ≤ x :=
  Finset.sup'_le _ _ (fun t ht => hx t (Nat.lt_succ_iff.mp (Finset.mem_range.mp ht)))

theorem RR_succ (N : ℕ) : RR m A B (N + 1) ≤ max 0 (RR m A B N + yy A B N) := by
  refine RR_le (fun t ht => ?_)
  rcases t with _ | t
  · simp
  · have hs : pre A B (N + 1) = pre A B N + yy A B N := by
      unfold pre; rw [Finset.sum_range_succ]
    have := le_RR (m := m) (A := A) (B := B) N t (by omega)
    rw [show N + 1 - (t + 1) = N - t by omega, hs]
    exact le_trans (by linarith) (le_max_right _ _)

theorem w_bound (h : Cyc m K E A B V) (n : ℕ) :
    ww V A n < m * ((2 : ℝ) ^ E / ((2 : ℝ) ^ E - 3 ^ K)) *
      (2 : ℝ) ^ (RR m A B (n + m)) := by
  have hu := unroll h n m
  have e1 : pre A B (n + m) - pre A B n = alpha * K - E := by rw [pre_add h n]; ring
  rw [ww_per h, e1] at hu
  have hΛ : (2 : ℝ) ^ (alpha * K - E) = 3 ^ K / 2 ^ E := by
    rw [Real.rpow_sub (by norm_num), alpha_pow, Real.rpow_natCast]
  rw [hΛ] at hu
  have hE : (3 : ℝ) ^ K < 2 ^ E := by exact_mod_cast h.hDE
  have hE0 : (0 : ℝ) < 2 ^ E := by positivity
  have hS : ∑ u ∈ Finset.range m,
      (2 : ℝ) ^ (pre A B (n + m) - pre A B (n + u + 1)) * hh B (n + u) <
        m * (2 : ℝ) ^ (RR m A B (n + m)) := by
    have hne : (Finset.range m).Nonempty := ⟨0, Finset.mem_range.mpr h.hm⟩
    calc _ < ∑ u ∈ Finset.range m, (2 : ℝ) ^ (RR m A B (n + m)) := by
          refine Finset.sum_lt_sum_of_nonempty hne (fun u hu => ?_)
          have hu' := Finset.mem_range.mp hu
          have h1 := le_RR (m := m) (A := A) (B := B) (n + m) (m - 1 - u) (by omega)
          rw [show n + m - (m - 1 - u) = n + u + 1 by omega] at h1
          have h2 : (2 : ℝ) ^ (pre A B (n + m) - pre A B (n + u + 1)) ≤
              (2 : ℝ) ^ (RR m A B (n + m)) :=
            Real.rpow_le_rpow_of_exponent_le (by norm_num) h1
          have h3 : 0 < (2 : ℝ) ^ (pre A B (n + m) - pre A B (n + u + 1)) :=
            Real.rpow_pos_of_pos (by norm_num) _
          have h4 : hh B (n + u) < 1 := by
            unfold hh
            have : (0 : ℝ) < ((2 : ℝ) ^ B (n + u))⁻¹ := by positivity
            linarith
          calc _ < (2 : ℝ) ^ (pre A B (n + m) - pre A B (n + u + 1)) * 1 :=
                mul_lt_mul_of_pos_left h4 h3
            _ ≤ _ := by rw [mul_one]; exact h2
      _ = _ := by simp
  have h1 : ww V A n * (1 - 3 ^ K / 2 ^ E) < m * (2 : ℝ) ^ (RR m A B (n + m)) := by
    linarith
  have h2 : 1 - (3 : ℝ) ^ K / 2 ^ E = ((2 : ℝ) ^ E - 3 ^ K) / 2 ^ E := by
    field_simp
  have h3 : (0 : ℝ) < (2 : ℝ) ^ E - 3 ^ K := by linarith
  rw [h2] at h1
  have hX : (0 : ℝ) < ((2 : ℝ) ^ E - 3 ^ K) / 2 ^ E := by positivity
  have h4 := (lt_div_iff₀ hX).mpr h1
  have h5 : (m : ℝ) * (2 : ℝ) ^ (RR m A B (n + m)) / (((2 : ℝ) ^ E - 3 ^ K) / 2 ^ E) =
      m * ((2 : ℝ) ^ E / ((2 : ℝ) ^ E - 3 ^ K)) * (2 : ℝ) ^ (RR m A B (n + m)) := by
    field_simp
  rw [h5] at h4
  exact h4

theorem V_bound (h : Cyc m K E A B V) {N : ℕ} (hN : m ≤ N) :
    V N < m * ((2 : ℝ) ^ E / ((2 : ℝ) ^ E - 3 ^ K)) * (2 : ℝ) ^ (RR m A B N - A N) := by
  have h1 := w_bound h (N - m)
  rw [show N - m + m = N by omega] at h1
  have h2 : ww V A (N - m) = ww V A N := by
    have := ww_per h (N - m)
    rw [show N - m + m = N by omega] at this
    exact this.symm
  rw [h2] at h1
  unfold ww at h1
  have hq : (0 : ℝ) < 2 ^ A N := by positivity
  rw [Real.rpow_sub (by norm_num), Real.rpow_natCast]
  rw [← mul_div_assoc, lt_div_iff₀ hq]
  linarith

theorem exists_zero (h : Cyc m K E A B V) : ∃ s0, m ≤ s0 ∧ RR m A B s0 ≤ 0 := by
  obtain ⟨s, hs, hmin⟩ := Finset.exists_min_image (Finset.range m) (pre A B)
    ⟨0, Finset.mem_range.mpr h.hm⟩
  have hl := alphaK_lt h
  refine ⟨s + m, by omega, RR_le (fun t ht => ?_)⟩
  have hs' := Finset.mem_range.mp hs
  have : pre A B (s + m) ≤ pre A B (s + m - t) := by
    rw [pre_add h s]
    by_cases hn : s + m - t < m
    · have := hmin (s + m - t) (Finset.mem_range.mpr hn); linarith
    · obtain ⟨n', hn'⟩ : ∃ n', s + m - t = n' + m := ⟨s + m - t - m, by omega⟩
      rw [hn', pre_add h n']
      have := hmin n' (Finset.mem_range.mpr (by omega)); linarith
  linarith

theorem main_bound (h : Cyc m K E A B V) {ρ : ℝ} (hρ : ∀ n, ρ ≤ V n) :
    ρ < m * ((2 : ℝ) ^ E / ((2 : ℝ) ^ E - 3 ^ K)) *
      (2 : ℝ) ^ (-((K : ℝ) / ∑ j ∈ Finset.range m, alpha ^ j)) := by
  obtain ⟨s0, hs0, hR0⟩ := exists_zero h
  have hne : (Finset.range m).Nonempty := ⟨0, Finset.mem_range.mpr h.hm⟩
  obtain ⟨j0, hj0, hc⟩ := Finset.exists_mem_eq_sup' hne
    (fun j => (A (s0 + j) : ℝ) - RR m A B (s0 + j))
  set c := (Finset.range m).sup' hne (fun j => (A (s0 + j) : ℝ) - RR m A B (s0 + j)) with hcdef
  have hcle : ∀ j < m, (A (s0 + j) : ℝ) - RR m A B (s0 + j) ≤ c := fun j hj =>
    Finset.le_sup' (fun j => (A (s0 + j) : ℝ) - RR m A B (s0 + j)) (Finset.mem_range.mpr hj)
  have hR0' : RR m A B s0 = 0 := le_antisymm hR0 (RR_nonneg _)
  have hα := alpha_gt_one
  have hc0 : 1 ≤ c := by
    have h1 := hcle 0 h.hm
    have h2 : (1 : ℝ) ≤ A s0 := by exact_mod_cast h.Apos s0
    simp only [add_zero, hR0'] at h1
    linarith
  have hind : ∀ j, j < m → RR m A B (s0 + j) ≤ (alpha ^ j - 1) * c := by
    intro j
    induction j with
    | zero => intro _; simp [hR0']
    | succ j ih =>
      intro hj
      have ih' := ih (by omega)
      have hrs := RR_succ (m := m) (A := A) (B := B) (s0 + j)
      have hAj := hcle j (by omega)
      have hy : yy A B (s0 + j) ≤ (alpha - 1) * A (s0 + j) := by
        unfold yy
        have : (0 : ℝ) ≤ B (s0 + j) := Nat.cast_nonneg _
        linarith
      have hpow : 1 ≤ alpha ^ (j + 1) := one_le_pow₀ hα.le
      have h1 : (alpha - 1) * (A (s0 + j) : ℝ) ≤ (alpha - 1) * (RR m A B (s0 + j) + c) :=
        mul_le_mul_of_nonneg_left (by linarith) (by linarith)
      have h2 : alpha * RR m A B (s0 + j) ≤ alpha * ((alpha ^ j - 1) * c) :=
        mul_le_mul_of_nonneg_left ih' (by linarith)
      rw [show s0 + (j + 1) = s0 + j + 1 by ring]
      refine hrs.trans (max_le ?_ ?_)
      · nlinarith
      · rw [pow_succ]; nlinarith
  have hA : ∀ j < m, (A (s0 + j) : ℝ) ≤ alpha ^ j * c := fun j hj => by
    have := hcle j hj
    have := hind j hj
    nlinarith
  have hsumK : (K : ℝ) = ∑ j ∈ Finset.range m, (A (s0 + j) : ℝ) := by
    rw [sum_window (f := fun n => (A n : ℝ)) (fun n => by simp [h.Aper]) s0]
    exact_mod_cast h.sumA.symm
  have hK : (K : ℝ) ≤ c * ∑ j ∈ Finset.range m, alpha ^ j := by
    rw [hsumK, Finset.mul_sum]
    exact Finset.sum_le_sum (fun j hj => by have := hA j (Finset.mem_range.mp hj); linarith)
  have hS : 0 < ∑ j ∈ Finset.range m, alpha ^ j :=
    Finset.sum_pos (fun j _ => pow_pos (by linarith) j) hne
  have hcK : (K : ℝ) / ∑ j ∈ Finset.range m, alpha ^ j ≤ c := by
    rw [div_le_iff₀ hS]; linarith
  have hVb := V_bound h (show m ≤ s0 + j0 by omega)
  have hρ' := hρ (s0 + j0)
  have hexp : RR m A B (s0 + j0) - A (s0 + j0) = -c := by
    have : c = A (s0 + j0) - RR m A B (s0 + j0) := hc
    linarith
  rw [hexp] at hVb
  have hE : (3 : ℝ) ^ K < 2 ^ E := by exact_mod_cast h.hDE
  have hF : (0 : ℝ) ≤ m * ((2 : ℝ) ^ E / ((2 : ℝ) ^ E - 3 ^ K)) := by
    have : (0 : ℝ) < (2 : ℝ) ^ E - 3 ^ K := by linarith
    positivity
  have hmono : (2 : ℝ) ^ (-c) ≤ (2 : ℝ) ^ (-((K : ℝ) / ∑ j ∈ Finset.range m, alpha ^ j)) :=
    Real.rpow_le_rpow_of_exponent_le (by norm_num) (by linarith)
  calc ρ ≤ V (s0 + j0) := hρ'
    _ < _ := hVb
    _ ≤ _ := mul_le_mul_of_nonneg_left hmono hF

end Analysis

section BlockNat

variable {u f tt : ℕ → ℕ} {d M : ℕ}

/-- One block of the word, in integers: `u_p = 2^(a-1) c` with `c` positive and odd, and the
closing equation of the block. -/
theorem block_nat (hM : 0 < M) (hd : Odd d) (hupos : ∀ x, 0 < u x)
    (hrec : ∀ x, 2 ^ f x * u (x + 1) = 3 * u x + d * tt x)
    (hts : ∀ x, M * tt x + 1 = 2 ^ (f x - 1))
    {p a b : ℕ} (ha : 1 ≤ a) (hb : 1 ≤ b)
    (hrun : ∀ r, r + 1 < a → f (p + r) = 1) (hlast : f (p + (a - 1)) = 1 + b) :
    ∃ c, 0 < c ∧ Odd c ∧ u p = 2 ^ (a - 1) * c ∧
      2 ^ (b + 1) * u (p + a) = 3 ^ a * c + d * tt (p + (a - 1)) ∧
      M * tt (p + (a - 1)) + 1 = 2 ^ b := by
  have hrunU : ∀ r, r ≤ a - 1 → 2 ^ r * u (p + r) = 3 ^ r * u p := by
    intro r
    induction r with
    | zero => intro _; simp
    | succ r ih =>
      intro hr
      have ih' := ih (by omega)
      have hf := hrun r (by omega)
      have h1 := hrec (p + r)
      have h2 := hts (p + r)
      rw [hf] at h1 h2
      have ht0 : tt (p + r) = 0 := by
        norm_num at h2
        exact h2.resolve_left hM.ne'
      have h1' : 2 * u (p + r + 1) = 3 * u (p + r) := by simpa [ht0] using h1
      rw [show p + (r + 1) = p + r + 1 by ring]
      calc 2 ^ (r + 1) * u (p + r + 1) = 2 ^ r * (2 * u (p + r + 1)) := by ring
        _ = 3 * (2 ^ r * u (p + r)) := by rw [h1']; ring
        _ = 3 ^ (r + 1) * u p := by rw [ih']; ring
  have ht := hts (p + (a - 1))
  rw [hlast, show 1 + b - 1 = b by omega] at ht
  have hτ : Odd (tt (p + (a - 1))) := by
    have h1 : Even (M * tt (p + (a - 1)) + 1) := by
      rw [ht]; exact (Nat.even_pow.mpr ⟨even_two, by omega⟩)
    have h2 := Nat.even_add_one.mp h1
    rw [Nat.not_even_iff_odd] at h2
    exact (Nat.odd_mul.mp h2).2
  have hl := hrec (p + (a - 1))
  rw [hlast, show p + (a - 1) + 1 = p + a by omega] at hl
  have hlodd : Odd (u (p + (a - 1))) := by
    have hev : Even (3 * u (p + (a - 1)) + d * tt (p + (a - 1))) := by
      rw [← hl]; exact (Nat.even_pow.mpr ⟨even_two, by omega⟩).mul_right _
    have hdodd : Odd (d * tt (p + (a - 1))) := hd.mul hτ
    have h3 : Odd (3 * u (p + (a - 1))) := by
      rcases Nat.even_or_odd (3 * u (p + (a - 1))) with h | h
      · exact absurd hev (by rw [Nat.not_even_iff_odd]; exact h.add_odd hdodd)
      · exact h
    exact (Nat.odd_mul.mp h3).2
  have hr := hrunU (a - 1) le_rfl
  have hdvd : 2 ^ (a - 1) ∣ u p := by
    have h1 : 2 ^ (a - 1) ∣ 3 ^ (a - 1) * u p := ⟨_, hr.symm⟩
    exact (Nat.Coprime.pow (a - 1) (a - 1) (by norm_num : Nat.Coprime 2 3)).dvd_of_dvd_mul_left h1
  obtain ⟨c, hc⟩ := hdvd
  have hul : u (p + (a - 1)) = 3 ^ (a - 1) * c := by
    rw [hc] at hr
    exact Nat.eq_of_mul_eq_mul_left (by positivity : 0 < 2 ^ (a - 1)) (by rw [hr]; ring)
  refine ⟨c, ?_, ?_, hc, ?_, ht⟩
  · have := hupos p
    rw [hc] at this
    exact Nat.pos_of_mul_pos_left this
  · rw [hul] at hlodd
    exact (Nat.odd_mul.mp hlodd).2
  · rw [hul, show 1 + b = b + 1 by ring] at hl
    rw [hl, ← mul_assoc, ← pow_succ', show a - 1 + 1 = a by omega]

end BlockNat

section Bridge

variable {K : ℕ} [NeZero K]

theorem H_pos (e : Fin K → ℕ) (hpos : ∀ i, 0 < e i) (hD : 0 < D e) : 0 < H e := by
  by_contra h0
  have h0' : H e = 0 := Nat.eq_zero_of_not_pos h0
  have h1 : ∀ i, e i = 1 := by
    intro i
    have := (Finset.gcd_eq_zero_iff.mp h0') i (Finset.mem_univ i)
    have := hpos i
    omega
  have hE : E e = K := by simp [E, h1]
  have : D e = 0 := by
    unfold D; rw [hE]; exact Nat.sub_eq_zero_of_le (Nat.pow_le_pow_left (by norm_num) K)
  omega

/-- The letters of the word read from phase `s`, as a sequence on `ℕ`. -/
def ff (e : Fin K → ℕ) (s : Fin K) (x : ℕ) : ℕ := e (s + Fin.ofNat K x)

/-- `U` read from phase `s`, as a sequence on `ℕ`. -/
def uu (e : Fin K → ℕ) (s : Fin K) (x : ℕ) : ℕ := U e (s + Fin.ofNat K x)

/-- `t` read from phase `s`, as a sequence on `ℕ`. -/
def tq (e : Fin K → ℕ) (s : Fin K) (x : ℕ) : ℕ := t e (s + Fin.ofNat K x)

theorem ofNat_succ (x : ℕ) : (Fin.ofNat K (x + 1) : Fin K) = Fin.ofNat K x + 1 := by
  apply Fin.ext; simp [Fin.val_add, Nat.add_mod]

theorem add_ofNat_succ (s : Fin K) (x : ℕ) :
    s + (Fin.ofNat K (x + 1) : Fin K) = s + Fin.ofNat K x + 1 := by
  rw [ofNat_succ, add_assoc]

theorem uu_period (e : Fin K → ℕ) (s : Fin K) (x : ℕ) : uu e s (x + K) = uu e s x := by
  unfold uu; rw [ofNat_period]

section Facts

variable (e : Fin K → ℕ) (hpos : ∀ i, 0 < e i) (hD : 0 < D e)

include hpos hD

theorem D_odd' : Odd (D e) := by
  have := (mkSetting e hpos hD (H_pos e hpos hD)).D_odd
  rwa [mk_D] at this

omit hpos in
theorem dd_pos' : 0 < dd e :=
  Nat.div_pos (Nat.gcd_le_left _ hD) (Nat.gcd_pos_of_pos_left _ hD)

theorem dd_odd : Odd (dd e) :=
  Odd.of_dvd_nat (D_odd' e hpos hD) (Nat.div_dvd_of_dvd (Nat.gcd_dvd_left _ _))

theorem seq_facts (q : ℕ) (n : Fin K → ℕ) (hr : Reduced e q n) (s : Fin K) :
    (∀ x, 0 < uu e s x) ∧
    (∀ x, 2 ^ ff e s x * uu e s (x + 1) = 3 * uu e s x + dd e * tq e s x) ∧
    (∀ x, M e * tq e s x + 1 = 2 ^ (ff e s x - 1)) := by
  obtain ⟨_, hU, _, _, hrec, _⟩ := part_main e hpos hD (H_pos e hpos hD) q n hr
  refine ⟨fun x => hU _, fun x => ?_, fun x => t_spec e _⟩
  unfold ff uu tq
  rw [add_ofNat_succ]
  exact hrec _

theorem rho_facts (q : ℕ) (n : Fin K → ℕ) (hr : Reduced e q n) :
    0 < rho q n ∧ rho q n * dd e = M e := by
  have hH := H_pos e hpos hD
  obtain ⟨_, _, hG, _⟩ := part_main e hpos hD hH q n hr
  have hddpos : (0 : ℝ) < dd e := by exact_mod_cast dd_pos' e hD
  have hMpos : (0 : ℝ) < M e := by exact_mod_cast M_pos e hH
  have h1 : rho q n = (M e : ℝ) / dd e := by
    have h2 : (((G q n : ℕ) : ℚ) / (2 * (q : ℚ)) : ℚ) = ((M e : ℚ) / (dd e : ℚ)) := hG
    have h3 := congrArg (fun r : ℚ => (r : ℝ)) h2
    simp only [Rat.cast_div, Rat.cast_mul, Rat.cast_natCast, Rat.cast_ofNat] at h3
    exact h3
  rw [h1]
  exact ⟨div_pos hMpos hddpos, by field_simp⟩

end Facts

section Blocks

theorem bs_succ (a : ℕ → ℕ) (i : ℕ) : blockStart a (i + 1) = blockStart a i + a i := by
  unfold blockStart; rw [Finset.sum_range_succ]

theorem bs_zero (a : ℕ → ℕ) : blockStart a 0 = 0 := by simp [blockStart]

theorem bs_mono (a : ℕ → ℕ) {u v : ℕ} (h : u ≤ v) : blockStart a u ≤ blockStart a v :=
  Finset.sum_le_sum_of_subset (Finset.range_mono h)

variable {e : Fin K → ℕ} {s : Fin K} {m : ℕ} {a b : ℕ → ℕ}

theorem bs_lt (hsp : IsBlockSplit e s m a b) {u : ℕ} (hu : u < m) : blockStart a u < K := by
  have h1 := (hsp.2 u hu).1
  have h2 := bs_succ a u
  have h3 := bs_mono a (show u + 1 ≤ m by omega)
  rw [hsp.1] at h3
  omega

theorem m_pos (hsp : IsBlockSplit e s m a b) : 0 < m := by
  rcases Nat.eq_zero_or_pos m with h | h
  · have := hsp.1
    rw [h, bs_zero] at this
    exact absurd this.symm (NeZero.ne K)
  · exact h

/-- The prefix sums of the word read from `s` at the block boundaries. -/
theorem blk_sum (hsp : IsBlockSplit e s m a b) :
    ∀ u ≤ m, ∑ x ∈ Finset.range (blockStart a u), ff e s x =
      ∑ k ∈ Finset.range u, (a k + b k) := by
  intro u
  induction u with
  | zero => intro _; simp [bs_zero]
  | succ u ih =>
    intro hu
    have hu' : u < m := by omega
    obtain ⟨ha, hb, hrun, hlast⟩ := hsp.2 u hu'
    rw [bs_succ, Finset.sum_range_add, ih (by omega), Finset.sum_range_succ (fun k => a k + b k)]
    congr 1
    obtain ⟨a', ha'⟩ : ∃ a', a u = a' + 1 := ⟨a u - 1, by omega⟩
    rw [ha', Finset.sum_range_succ]
    have h1 : ∑ r ∈ Finset.range a', ff e s (blockStart a u + r) = ∑ r ∈ Finset.range a', 1 :=
      Finset.sum_congr rfl (fun r hr => hrun r (by have := Finset.mem_range.mp hr; omega))
    have h2 : ff e s (blockStart a u + a') = 1 + b u := by
      have := hlast
      rwa [show a u - 1 = a' by omega] at this
    rw [h1, h2]
    simp
    omega

theorem sum_ff_eq_E (e : Fin K → ℕ) (s : Fin K) : ∑ x ∈ Finset.range K, ff e s x = E e := by
  rw [← Fin.sum_univ_eq_sum_range (fun x => ff e s x) K]
  unfold E
  rw [← Equiv.sum_comp (Equiv.addLeft s) e]
  refine Finset.sum_congr rfl (fun i _ => ?_)
  simp [ff, Fin.ofNat, Nat.mod_eq_of_lt i.isLt]

theorem sum_ab_eq_E (hsp : IsBlockSplit e s m a b) :
    ∑ k ∈ Finset.range m, (a k + b k) = E e := by
  have h := blk_sum hsp m le_rfl
  rw [hsp.1, sum_ff_eq_E] at h
  exact h.symm

theorem uu_next (hsp : IsBlockSplit e s m a b) {i : ℕ} (hi : i < m) :
    uu e s (blockStart a i + a i) = uu e s (blockStart a ((i + 1) % m)) := by
  by_cases h : i + 1 < m
  · rw [Nat.mod_eq_of_lt h, bs_succ]
  · have him : i + 1 = m := by omega
    rw [him, Nat.mod_self, bs_zero, ← bs_succ, him, hsp.1]
    have := uu_period e s 0
    simpa using this

/-- `cof i = u(P_i) / 2^(a_i - 1)`, the odd integer cofactor of block `i`. -/
def cof (e : Fin K → ℕ) (s : Fin K) (a : ℕ → ℕ) (i : ℕ) : ℕ :=
  uu e s (blockStart a i) / 2 ^ (a i - 1)

theorem blk_data (hpos : ∀ i, 0 < e i) (hD : 0 < D e) {q : ℕ} {n : Fin K → ℕ}
    (hr : Reduced e q n) (hsp : IsBlockSplit e s m a b) {i : ℕ} (hi : i < m) :
    0 < cof e s a i ∧ Odd (cof e s a i) ∧
      uu e s (blockStart a i) = 2 ^ (a i - 1) * cof e s a i ∧
      2 ^ (b i + 1) * uu e s (blockStart a i + a i) =
        3 ^ a i * cof e s a i + dd e * tq e s (blockStart a i + (a i - 1)) ∧
      M e * tq e s (blockStart a i + (a i - 1)) + 1 = 2 ^ b i := by
  obtain ⟨hU, hrec, hts⟩ := seq_facts e hpos hD q n hr s
  obtain ⟨ha, hb, hrun, hlast⟩ := hsp.2 i hi
  obtain ⟨c, hc0, hcodd, hc, h4, h5⟩ := block_nat (M_pos e (H_pos e hpos hD))
    (dd_odd e hpos hD) hU hrec hts ha hb hrun hlast
  have hcof : cof e s a i = c := by
    unfold cof; rw [hc]; exact Nat.mul_div_cancel_left c (by positivity)
  rw [hcof]
  exact ⟨hc0, hcodd, hc, h4, h5⟩

theorem cyc_inst (hpos : ∀ i, 0 < e i) (hD : 0 < D e) {q : ℕ} {n : Fin K → ℕ}
    (hr : Reduced e q n) (hsp : IsBlockSplit e s m a b) :
    Cyc m K (E e) (fun k => a (k % m)) (fun k => b (k % m))
      (fun k => rho q n * (cof e s a (k % m) : ℝ)) := by
  have hm := m_pos hsp
  obtain ⟨hρ0, hρd⟩ := rho_facts e hpos hD q n hr
  refine ⟨hm, fun k => by simp, fun k => by simp, fun k => by simp,
    fun k => (hsp.2 _ (Nat.mod_lt _ hm)).1, ?_, ?_, ?_, fun k => ?_⟩
  · rw [← hsp.1]
    exact Finset.sum_congr rfl (fun k hk => by rw [Nat.mod_eq_of_lt (Finset.mem_range.mp hk)])
  · rw [← sum_ab_eq_E hsp]
    exact Finset.sum_congr rfl (fun k hk => by rw [Nat.mod_eq_of_lt (Finset.mem_range.mp hk)])
  · unfold D at hD; omega
  · have hi : k % m < m := Nat.mod_lt _ hm
    have hi' : (k + 1) % m < m := Nat.mod_lt _ hm
    obtain ⟨hc0, hcodd, hc, h4, h5⟩ := blk_data hpos hD hr hsp hi
    obtain ⟨hc0', _, hc', _, _⟩ := blk_data hpos hD hr hsp hi'
    rw [uu_next hsp hi, Nat.mod_add_mod, hc'] at h4
    have ha' := (hsp.2 _ hi').1
    generalize k % m = i at *
    generalize (k + 1) % m = i' at *
    have E1 : (2 : ℝ) ^ (b i + 1) * (2 ^ (a i' - 1) * (cof e s a i' : ℝ)) =
        3 ^ a i * (cof e s a i : ℝ) + dd e * tq e s (blockStart a i + (a i - 1)) := by
      exact_mod_cast h4
    have E3 : (M e : ℝ) * tq e s (blockStart a i + (a i - 1)) + 1 = 2 ^ b i := by
      exact_mod_cast h5
    have E4 : (2 : ℝ) ^ (a i' + b i) = 2 ^ (b i + 1) * 2 ^ (a i' - 1) := by
      rw [← pow_add]; congr 1; omega
    show (2 : ℝ) ^ (a i' + b i) * (rho q n * (cof e s a i' : ℝ)) =
      3 ^ a i * (rho q n * (cof e s a i : ℝ)) + 2 ^ b i - 1
    rw [E4]
    linear_combination rho q n * E1 + (tq e s (blockStart a i + (a i - 1)) : ℝ) * hρd + E3

theorem partialSum_ff (e : Fin K → ℕ) (s : Fin K) (j : Fin K) :
    partialSum (rotate e s) j = ∑ x ∈ Finset.range j.val, ff e s x := by
  rw [partialSum_rotate]
  unfold pS
  refine Finset.sum_congr rfl (fun x _ => ?_)
  unfold ff aN
  congr 1
  apply Fin.ext
  simp [Fin.val_add, Nat.add_mod]

theorem H_le_b (hsp : IsBlockSplit e s m a b) {i : ℕ} (hi : i < m) : H e ≤ b i := by
  obtain ⟨_, hb, _, hlast⟩ := hsp.2 i hi
  have hd : H e ∣ e (s + Fin.ofNat K (blockStart a i + (a i - 1))) - 1 :=
    Finset.gcd_dvd (Finset.mem_univ _)
  rw [hlast, show 1 + b i - 1 = b i by omega] at hd
  exact Nat.le_of_dvd (by omega) hd

theorem pre_eq : ∀ N ≤ m, pre (fun k => a (k % m)) (fun k => b (k % m)) N =
      alpha * blockStart a N - ((∑ k ∈ Finset.range N, (a k + b k) : ℕ) : ℝ) := by
  intro N
  induction N with
  | zero => intro _; simp [pre, bs_zero]
  | succ N ih =>
    intro hN
    have hs : pre (fun k => a (k % m)) (fun k => b (k % m)) (N + 1) =
        pre (fun k => a (k % m)) (fun k => b (k % m)) N +
          yy (fun k => a (k % m)) (fun k => b (k % m)) N := by
      unfold pre; rw [Finset.sum_range_succ]
    rw [hs, ih (by omega), bs_succ, Finset.sum_range_succ]
    unfold yy
    beta_reduce
    rw [Nat.mod_eq_of_lt (show N < m by omega)]
    push_cast
    ring

theorem RR_m_le {V : ℕ → ℝ} (hcyc : Cyc m K (E e) (fun k => a (k % m)) (fun k => b (k % m)) V)
    (hsp : IsBlockSplit e s m a b)
    (hpre : ∀ u ≤ m, ((∑ k ∈ Finset.range u, (a k + b k) : ℕ) : ℝ) ≤
      ((E e : ℝ) / K) * blockStart a u) :
    RR m (fun k => a (k % m)) (fun k => b (k % m)) m ≤ 0 := by
  have hK0 : (0 : ℝ) < K := by exact_mod_cast Nat.pos_of_ne_zero (NeZero.ne K)
  have hαK := alphaK_lt hcyc
  have hEμ : (E e : ℝ) = K * ((E e : ℝ) / K) := by field_simp
  have hαμ : alpha < (E e : ℝ) / K := by
    rw [lt_div_iff₀ hK0]; linarith
  refine RR_le (fun t ht => ?_)
  have hm := pre_eq (m := m) (a := a) (b := b) m le_rfl
  have hu := pre_eq (m := m) (a := a) (b := b) (m - t) (by omega)
  have hQ := hpre (m - t) (by omega)
  rw [hsp.1, sum_ab_eq_E hsp] at hm
  have hPle : (blockStart a (m - t) : ℝ) ≤ K := by
    have := bs_mono a (show m - t ≤ m by omega)
    rw [hsp.1] at this
    exact_mod_cast this
  have hP0 : (0 : ℝ) ≤ blockStart a (m - t) := Nat.cast_nonneg _
  rw [hm, hu]
  nlinarith [mul_nonneg (sub_nonneg.mpr hαμ.le) (sub_nonneg.mpr hPle)]

end Blocks

theorem F_eq (e : Fin K → ℕ) (hD : 0 < D e) :
    F e = (2 : ℝ) ^ E e / ((2 : ℝ) ^ E e - 3 ^ K) := by
  unfold F D
  have : 3 ^ K ≤ 2 ^ E e := by unfold D at hD; omega
  rw [Nat.cast_sub this]
  push_cast
  rfl

end Bridge

/-- Claim L2732: the cyclic run and block bounds. -/
theorem claim : statement := by
  intro K _ e hpos hD q n hr m a b s hsp
  have hm := m_pos hsp
  have hcyc := cyc_inst hpos hD hr hsp
  obtain ⟨hρ0, hρd⟩ := rho_facts e hpos hD q n hr
  have hFe := F_eq e hD
  have hK0 : (0 : ℝ) < K := by exact_mod_cast Nat.pos_of_ne_zero (NeZero.ne K)
  have hE3 : (3 : ℝ) ^ K < 2 ^ E e := by exact_mod_cast hcyc.hDE
  have hF0 : (0 : ℝ) ≤ m * F e := by
    rw [hFe]
    have : (0 : ℝ) < (2 : ℝ) ^ E e - 3 ^ K := by linarith
    positivity
  have hcof : ∀ i < m, (1 : ℝ) ≤ cof e s a i := fun i hi => by
    exact_mod_cast (blk_data hpos hD hr hsp hi).1
  have hVge : ∀ k, rho q n ≤ rho q n * (cof e s a (k % m) : ℝ) := fun k => by
    have := hcof (k % m) (Nat.mod_lt _ hm)
    nlinarith
  have hmain := main_bound hcyc hVge
  rw [← hFe] at hmain
  refine ⟨by have := alphaK_lt hcyc; unfold lam; linarith, ⟨hmain, ?_⟩, ?_⟩
  · refine mul_le_mul_of_nonneg_left (Real.rpow_le_rpow_of_exponent_le (by norm_num) ?_) hF0
    have hα0 : 0 < alpha := by linarith [alpha_gt_one]
    have hS : 0 < ∑ j ∈ Finset.range m, alpha ^ j :=
      Finset.sum_pos (fun j _ => pow_pos hα0 j) ⟨0, Finset.mem_range.mpr hm⟩
    have hsum : ∑ j ∈ Finset.range m, alpha ^ j ≤ Collatz.L2732.C m :=
      Finset.sum_le_sum (fun j _ => pow_le_pow_left₀ hα0.le alpha_lt.le j)
    exact neg_le_neg (div_le_div_of_nonneg_left hK0.le hS hsum)
  · intro hμ hψ
    have hEμ : (E e : ℝ) = K * ((E e : ℝ) / K) := by field_simp
    have hE2 : (E e : ℝ) < 2 * K := by
      rw [div_lt_iff₀ hK0] at hμ; exact hμ
    have hpre : ∀ u ≤ m, ((∑ k ∈ Finset.range u, (a k + b k) : ℕ) : ℝ) ≤
        ((E e : ℝ) / K) * blockStart a u := by
      intro u hu
      by_cases hum : u < m
      · have h1 := hψ ⟨blockStart a u, bs_lt hsp hum⟩
        rw [partialSum_ff] at h1
        simp only at h1
        rw [blk_sum hsp u hu] at h1
        rw [mul_comm]; exact_mod_cast h1
      · have : u = m := by omega
        subst this
        rw [sum_ab_eq_E hsp, hsp.1]
        rw [mul_comm]; exact le_of_eq hEμ
    have hb0 : H e ≤ b 0 := H_le_b hsp hm
    have hlt : b 0 < a 0 := by
      have h1 := hpre 1 hm
      rw [bs_succ, bs_zero, Finset.sum_range_one] at h1
      have h2 := (hsp.2 0 hm).1
      have h3 : ((a 0 : ℝ) + b 0) < 2 * a 0 := by
        push_cast at h1
        have : (0 : ℝ) < a 0 := by exact_mod_cast h2
        nlinarith
      have : (b 0 : ℝ) < a 0 := by linarith
      exact_mod_cast this
    have hHpos : (0 : ℝ) < H e := by exact_mod_cast H_pos e hpos hD
    refine ⟨by omega, ?_, ?_⟩
    · rw [lt_div_iff₀ hHpos]
      have hsumb : m * H e ≤ ∑ k ∈ Finset.range m, b k := by
        have := Finset.sum_le_sum (s := Finset.range m) (f := fun _ => H e) (g := b)
          (fun i hi => H_le_b hsp (Finset.mem_range.mp hi))
        simpa using this
      have hE : E e = K + ∑ k ∈ Finset.range m, b k := by
        rw [← sum_ab_eq_E hsp, Finset.sum_add_distrib, ← hsp.1]; rfl
      have h1 : (m : ℝ) * H e ≤ ∑ k ∈ Finset.range m, (b k : ℝ) := by exact_mod_cast hsumb
      have h2 : (E e : ℝ) = K + ∑ k ∈ Finset.range m, (b k : ℝ) := by exact_mod_cast hE
      linarith
    · obtain ⟨hc0, hcodd, hc, _⟩ := blk_data hpos hD hr hsp hm
      rw [bs_zero] at hc
      have hU : U e s = 2 ^ (a 0 - 1) * cof e s a 0 := by
        have : uu e s 0 = U e s := by simp [uu]
        rw [← this]; exact hc
      refine ⟨cof e s a 0, hc0, hcodd, hU, ?_⟩
      have hVb := V_bound hcyc (N := m) le_rfl
      have hRR := RR_m_le hcyc hsp hpre
      simp only [Nat.mod_self] at hVb
      rw [← hFe] at hVb
      refine hVb.trans_le (mul_le_mul_of_nonneg_left (Real.rpow_le_rpow_of_exponent_le
        (by norm_num) ?_) hF0)
      have ha1 : 1 ≤ a 0 := (hsp.2 0 hm).1
      rw [Nat.cast_sub ha1]
      push_cast
      linarith

end Collatz.L2732
