/-
Collatz/ModelsComputation/L7778_RealizerHarmonicTransport/Proof.lean -- proof of claim L7778.

Wiki claim: wiki/theory/models_computation/pair_trace/L7778_realizer_harmonic_transport
(see Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Orbit recursions and periodicity: `oddCount_succ`, `lam_succ` and
  `hh_succ` give the first-step recursion `h_{n+1}(m) = c(m) h_n(T m)`
  (the branch identities (7), `hh_succ_even`, `hh_succ_odd`); `periodic`
  gives `x_n(m + k 2^n) = x_n(m) + k 3^{o_n(m)}` and the periodicity of
  `o_n`, hence `h_n(2^n k + s) = λ_n(s)^{1/4} / 2^n / (k + u_n(s))` with
  `u_n = x_n / 3^{o_n}` (`hh_block`).
* Canonical residues: `iter_lt` gives `u_n(r) < 1` for `r < 2^n`, i.e.
  the realizer bound (2), and `sum_lam_rpow` the weight sum
  `∑_{r<2^n} λ_n(r)^{1/4} = (a+b)^n` (1), by the bijection `i ↦ (3i+2) mod 2^n`.
* Harmonic finite part: `LL` is the limit of the shifted partial sums
  (`tendsto_Lpart`); `part5` is the termwise subtraction (5); along
  `M = 2^n (K+1)` the harmonic sum `∑_{m<M} h_n(m) - κ^n log M` tends to
  `V_n + κ^n (γ_E - n log 2)` (`tendsto_A_sub`, (6)).
* Residue hierarchy: the doubling step on partial sums (`Sp_succ`, from
  `stE_iff`, `stO_iff` and the parity split) gives convergence of every
  `D_n(r, q)` by induction from the base case `n = 0` (`tendsto_Sp0`,
  (10)) and the recursion (9) (`DD_succ`); iteration gives
  `D_n = K^n D_0 - (γ/q) P_n` and the root recursion (11) (`DD_eq_iter`,
  `part3`).
* Harmonic recursion: the same doubling step on `∑_{m<M} h_n(m)`
  (`AA_succ`, `AA_lim_succ`) gives the limit recursion, which with the
  subsequence value yields `V_{n+1} = κ V_n + γ d_n + (a log 3 / 2) κ^n`
  (`VV_succ`) and (8) (`part6`).
* Regular part and pole: the exact bound `K G_n = G_{n+1}` (`Gb_step`)
  and positivity of `K` give (12) (`Rfun_iter_bounds`); the set recursion
  `Phi_succ` for the sum over `m < q 2^n`, `m ≡ r (q)` gives (13)
  (`J_iter`, `part8`).
* Higher pole: the explicit children `stE_val_*`, `stO_val_*`, the rpow
  identities `F1`-`F3` and `b ≤ 6/7` give `K W ≤ W` (`part9`).
* Conditional consequence: `log θ_n(m) = log m + prefixCarry` (`log_theta`),
  the L6000 carry bound (a hypothesis of the conditional) bounds `θ_n(m)`
  on a divergent orbit, `h_n(m) → ∞`, while `sup_n w_n < ∞` bounds `P_n`
  (`BB_bdd`) and so `B_n` (`part10`).
-/
import Collatz.ModelsComputation.L7778_RealizerHarmonicTransport.Statement
import Mathlib

namespace Collatz.L7778

open Finset Filter Topology

/-- `if p then x else y = x` under `p`. -/
theorem ite_yes {α : Type} {p : Prop} [Decidable p] {x y : α} (h : p) :
    (if p then x else y) = x := by simp [h]

/-- `if p then x else y = y` under `¬ p`. -/
theorem ite_no {α : Type} {p : Prop} [Decidable p] {x y : α} (h : ¬ p) :
    (if p then x else y) = y := by simp [h]

/-! Basic recursions for the orbit data -/

theorem iter_succ (n m : ℕ) : collatzT^[n + 1] m = collatzT^[n] (collatzT m) :=
  Function.iterate_succ_apply collatzT n m

theorem T_even (i : ℕ) : collatzT (2 * i) = i := by
  rw [collatzT_of_even (by omega)]; omega

theorem T_odd (i : ℕ) : collatzT (2 * i + 1) = 3 * i + 2 := by
  rw [collatzT_of_odd (by omega)]; omega

theorem T_pos {m : ℕ} (hm : 1 ≤ m) : 1 ≤ collatzT m := by
  unfold collatzT; split_ifs <;> omega

theorem iterT_pos {m : ℕ} (hm : 1 ≤ m) (n : ℕ) : 1 ≤ collatzT^[n] m := by
  induction n generalizing m with
  | zero => simpa using hm
  | succ n ih => rw [iter_succ]; exact ih (T_pos hm)

theorem T_zero : collatzT 0 = 0 := by simp [collatzT]

theorem iterT_zero (n : ℕ) : collatzT^[n] 0 = 0 := by
  induction n with
  | zero => rfl
  | succ n ih => rw [iter_succ, T_zero, ih]

theorem oddCount_succ (n m : ℕ) :
    oddCount (n + 1) m = oddCount n (collatzT m) + (if m % 2 = 1 then 1 else 0) := by
  unfold oddCount
  rw [Finset.card_filter, Finset.card_filter, Finset.sum_range_succ']
  simp only [iter_succ, Function.iterate_zero, id]
  rfl

theorem oddCount_zero (m : ℕ) : oddCount 0 m = 0 := by simp [oddCount]

theorem oddCount_zero_src (n : ℕ) : oddCount n 0 = 0 := by
  unfold oddCount
  simp [iterT_zero]

theorem lam_pos (n m : ℕ) : 0 < lam n m := by
  unfold lam; positivity

theorem lam_succ (n m : ℕ) :
    lam (n + 1) m = lam n (collatzT m) * (if m % 2 = 1 then 3 / 2 else 1 / 2) := by
  unfold lam
  rw [oddCount_succ]
  split_ifs <;> simp [pow_succ] <;> field_simp

theorem hh_eq (n m : ℕ) :
    hh n m = lam n m ^ ((1 : ℝ) / 4) * lam n m / (collatzT^[n] m : ℝ) := by
  unfold hh theta
  have := lam_pos n m
  field_simp

theorem hh_zero (n : ℕ) : hh n 0 = 0 := by
  rw [hh_eq, iterT_zero]; simp

theorem half_rpow : (1 / 2 : ℝ) ^ ((1 : ℝ) / 4) = b := by
  unfold b
  rw [one_div, Real.inv_rpow (by norm_num), ← Real.rpow_neg (by norm_num)]
  congr 1; ring

theorem beta_eq : (1 / 2 : ℝ) ^ ((1 : ℝ) / 4) * (1 / 2) = beta := by
  rw [half_rpow]; unfold beta; ring

theorem gamma_eq : (3 / 2 : ℝ) ^ ((1 : ℝ) / 4) * (3 / 2) = gamma := by
  unfold gamma a; ring

theorem hh_succ (n m : ℕ) :
    hh (n + 1) m = (if m % 2 = 1 then gamma else beta) * hh n (collatzT m) := by
  rw [hh_eq, hh_eq, lam_succ, iter_succ]
  have hl := lam_pos n (collatzT m)
  split_ifs
  · rw [← gamma_eq, Real.mul_rpow hl.le (by norm_num)]
    ring
  · rw [← beta_eq, Real.mul_rpow hl.le (by norm_num)]
    ring

theorem hh_succ_even (n i : ℕ) : hh (n + 1) (2 * i) = beta * hh n i := by
  rw [hh_succ, T_even]; simp

theorem hh_succ_odd (n i : ℕ) : hh (n + 1) (2 * i + 1) = gamma * hh n (3 * i + 2) := by
  rw [hh_succ, T_odd]; simp

theorem hh_nonneg (n m : ℕ) : 0 ≤ hh n m := by
  rw [hh_eq]
  have := lam_pos n m
  positivity

/-! Periodicity modulo `2^n` -/

theorem periodic (n : ℕ) : ∀ m k : ℕ,
    oddCount n (m + k * 2 ^ n) = oddCount n m ∧
    collatzT^[n] (m + k * 2 ^ n) = collatzT^[n] m + k * 3 ^ oddCount n m := by
  induction n with
  | zero => intro m k; simp [oddCount_zero]
  | succ n ih =>
    intro m k
    have hk : k * 2 ^ (n + 1) = 2 * (k * 2 ^ n) := by ring
    have hpar : (m + k * 2 ^ (n + 1)) % 2 = m % 2 := by omega
    rcases Nat.mod_two_eq_zero_or_one m with h0 | hodd
    · obtain ⟨i, hi⟩ : ∃ i, m = 2 * i := ⟨m / 2, by omega⟩
      have hm' : m + k * 2 ^ (n + 1) = 2 * (i + k * 2 ^ n) := by rw [hi]; omega
      have hT' : collatzT (m + k * 2 ^ (n + 1)) = collatzT m + k * 2 ^ n := by
        rw [hm', hi, T_even, T_even]
      obtain ⟨e1, e2⟩ := ih (collatzT m) k
      rw [oddCount_succ, oddCount_succ, hT', iter_succ, iter_succ, hT', e1, e2, hpar]
      refine ⟨rfl, ?_⟩
      have : m % 2 ≠ 1 := by omega
      simp [this]
    · obtain ⟨i, hi⟩ : ∃ i, m = 2 * i + 1 := ⟨m / 2, by omega⟩
      have hm' : m + k * 2 ^ (n + 1) = 2 * (i + k * 2 ^ n) + 1 := by rw [hi]; omega
      have hT' : collatzT (m + k * 2 ^ (n + 1)) = collatzT m + (3 * k) * 2 ^ n := by
        rw [hm', hi, T_odd, T_odd]; ring
      obtain ⟨e1, e2⟩ := ih (collatzT m) (3 * k)
      rw [oddCount_succ, oddCount_succ, hT', iter_succ, iter_succ, hT', e1, e2, hpar]
      refine ⟨rfl, ?_⟩
      simp [hodd, pow_succ]
      ring

theorem oddCount_periodic (n m k : ℕ) : oddCount n (m + k * 2 ^ n) = oddCount n m :=
  (periodic n m k).1

theorem iter_periodic (n m k : ℕ) :
    collatzT^[n] (m + k * 2 ^ n) = collatzT^[n] m + k * 3 ^ oddCount n m :=
  (periodic n m k).2

theorem lam_periodic (n m k : ℕ) : lam n (m + k * 2 ^ n) = lam n m := by
  unfold lam; rw [oddCount_periodic]

theorem lam_rpow_succ (n m : ℕ) :
    lam (n + 1) m ^ ((1 : ℝ) / 4) =
      (if m % 2 = 1 then a else b) * lam n (collatzT m) ^ ((1 : ℝ) / 4) := by
  rw [lam_succ, Real.mul_rpow (lam_pos _ _).le (by split_ifs <;> norm_num)]
  split_ifs
  · unfold a; ring
  · rw [half_rpow]; ring

theorem lam_mod (n m : ℕ) : lam n m = lam n (m % 2 ^ n) := by
  have h := lam_periodic n (m % 2 ^ n) (m / 2 ^ n)
  have h2 : m % 2 ^ n + m / 2 ^ n * 2 ^ n = m := by
    rw [add_comm]; exact Nat.div_add_mod' m (2 ^ n)
  rw [h2] at h
  exact h

theorem iter_lt (n : ℕ) : ∀ r, r < 2 ^ n → collatzT^[n] r < 3 ^ oddCount n r := by
  induction n with
  | zero =>
    intro r hr
    have : r = 0 := by simpa using hr
    subst this; simp [oddCount_zero]
  | succ n ih =>
    intro r hr
    rw [iter_succ, oddCount_succ]
    rcases Nat.mod_two_eq_zero_or_one r with h0 | hodd
    · obtain ⟨i, hi⟩ : ∃ i, r = 2 * i := ⟨r / 2, by omega⟩
      subst hi
      rw [T_even, ite_no (by omega), add_zero]
      exact ih i (by rw [pow_succ] at hr; omega)
    · obtain ⟨i, hi⟩ : ∃ i, r = 2 * i + 1 := ⟨r / 2, by omega⟩
      subst hi
      rw [T_odd, ite_yes (by omega)]
      have hN : 0 < 2 ^ n := by positivity
      have hs : 3 * i + 2 < 3 * 2 ^ n := by rw [pow_succ] at hr; omega
      have hl : (3 * i + 2) / 2 ^ n < 3 := Nat.div_lt_of_lt_mul (by omega)
      have hmod : (3 * i + 2) % 2 ^ n + (3 * i + 2) / 2 ^ n * 2 ^ n = 3 * i + 2 := by
        rw [add_comm]; exact Nat.div_add_mod' _ _
      have hp := periodic n ((3 * i + 2) % 2 ^ n) ((3 * i + 2) / 2 ^ n)
      rw [hmod] at hp
      obtain ⟨hp1, hp2⟩ := hp
      have hih := ih ((3 * i + 2) % 2 ^ n) (Nat.mod_lt _ hN)
      rw [hp1, hp2, pow_succ]
      have : 0 < 3 ^ oddCount n ((3 * i + 2) % 2 ^ n) := by positivity
      nlinarith

theorem sum_range_even_odd (g : ℕ → ℝ) (N : ℕ) :
    ∑ r ∈ range (2 * N), g r = ∑ i ∈ range N, g (2 * i) + ∑ i ∈ range N, g (2 * i + 1) := by
  induction N with
  | zero => simp
  | succ N ih =>
    rw [show 2 * (N + 1) = 2 * N + 1 + 1 by ring, sum_range_succ, sum_range_succ, ih,
      sum_range_succ, sum_range_succ]
    ring

theorem sum_perm (N : ℕ) (φ : ℕ → ℕ) (hφ : ∀ i < N, φ i < N)
    (hinj : ∀ i < N, ∀ j < N, φ i = φ j → i = j) (g : ℕ → ℝ) :
    ∑ i ∈ range N, g (φ i) = ∑ s ∈ range N, g s := by
  have hI : Set.InjOn φ (range N : Finset ℕ) := by
    intro i hi j hj h
    exact hinj i (by simpa using hi) j (by simpa using hj) h
  rw [← Finset.sum_image hI]
  have : (range N).image φ = range N := by
    apply Finset.eq_of_subset_of_card_le
    · intro x hx
      obtain ⟨i, hi, rfl⟩ := Finset.mem_image.mp hx
      simpa using hφ i (by simpa using hi)
    · rw [Finset.card_image_of_injOn hI]
  rw [this]

theorem sum_lam_mod (n : ℕ) (g : ℕ → ℝ) :
    ∑ i ∈ range (2 ^ n), g ((3 * i + 2) % 2 ^ n) = ∑ s ∈ range (2 ^ n), g s := by
  apply sum_perm
  · intro i _; exact Nat.mod_lt _ (by positivity)
  · intro i hi j hj h
    have h1 : 3 * i + 2 ≡ 3 * j + 2 [MOD 2 ^ n] := h
    have h2 : 3 * i ≡ 3 * j [MOD 2 ^ n] := Nat.ModEq.add_right_cancel' 2 h1
    have hc : Nat.gcd (2 ^ n) 3 = 1 :=
      Nat.Coprime.pow_left n (by norm_num)
    have h3 := Nat.ModEq.cancel_left_of_coprime hc h2
    have := h3
    unfold Nat.ModEq at this
    rwa [Nat.mod_eq_of_lt (by simpa using hi), Nat.mod_eq_of_lt (by simpa using hj)] at this

/-- `∑_{0 ≤ r < 2^n} λ_n(r)^{1/4} = (a + b)^n`. -/
theorem sum_lam_rpow (n : ℕ) :
    ∑ r ∈ range (2 ^ n), lam n r ^ ((1 : ℝ) / 4) = (a + b) ^ n := by
  induction n with
  | zero => simp [lam, oddCount_zero]
  | succ n ih =>
    rw [show 2 ^ (n + 1) = 2 * 2 ^ n by ring, sum_range_even_odd]
    have he : ∀ i, lam (n + 1) (2 * i) ^ ((1 : ℝ) / 4) = b * lam n i ^ ((1 : ℝ) / 4) := by
      intro i; rw [lam_rpow_succ, T_even, ite_no (by omega)]
    have ho : ∀ i, lam (n + 1) (2 * i + 1) ^ ((1 : ℝ) / 4) =
        a * lam n ((3 * i + 2) % 2 ^ n) ^ ((1 : ℝ) / 4) := by
      intro i; rw [lam_rpow_succ, T_odd, ite_yes (by omega), ← lam_mod]
    simp only [he, ho]
    rw [← Finset.mul_sum, ← Finset.mul_sum,
      sum_lam_mod n (fun s => lam n s ^ ((1 : ℝ) / 4)), ih]
    ring

/-! The harmonic finite part `L`, its partial sums, and the harmonic numbers -/

/-- The harmonic number `∑_{k<K} 1/(k+1)`. -/
noncomputable def Hh (K : ℕ) : ℝ := ∑ k ∈ range K, 1 / ((k : ℝ) + 1)

theorem tendsto_Hh_sub_log :
    Tendsto (fun K : ℕ => Hh K - Real.log K) atTop (𝓝 Real.eulerMascheroniConstant) := by
  have h := Real.tendsto_harmonic_sub_log
  convert h using 2 with K
  unfold Hh harmonic
  push_cast
  simp

theorem UU_term_summable {u : ℝ} (hu : 0 ≤ u) :
    Summable (fun k : ℕ => u / (((k : ℝ) + 1) * (((k : ℝ) + 1) + u))) := by
  have hs : Summable (fun k : ℕ => 1 / ((k : ℝ) + 1) ^ 2) := by
    have h := (summable_nat_add_iff 1).mpr
      (Real.summable_one_div_nat_pow.mpr (one_lt_two : 1 < 2))
    simpa using h
  refine Summable.of_nonneg_of_le (fun k => by positivity) (fun k => ?_) (hs.mul_left u)
  have hk : (0 : ℝ) < (k : ℝ) + 1 := by positivity
  rw [div_le_iff₀ (by positivity)]
  have : u * (1 / ((k : ℝ) + 1) ^ 2) * (((k : ℝ) + 1) * (((k : ℝ) + 1) + u)) =
      u + u * u / ((k : ℝ) + 1) := by field_simp
  rw [this]
  have : 0 ≤ u * u / ((k : ℝ) + 1) := by positivity
  linarith

theorem UU_nonneg {u : ℝ} (hu : 0 ≤ u) : 0 ≤ UU u :=
  tsum_nonneg (fun k => by positivity)

theorem UU_le_one {u : ℝ} (hu : 0 ≤ u) (hu1 : u ≤ 1) : UU u ≤ 1 := by
  unfold UU
  apply Real.tsum_le_of_sum_range_le (fun k => by positivity)
  intro N
  have key : ∀ N : ℕ, ∑ k ∈ range N, u / (((k : ℝ) + 1) * (((k : ℝ) + 1) + u)) ≤
      1 - 1 / ((N : ℝ) + 1) := by
    intro N
    induction N with
    | zero => simp
    | succ N ih =>
      rw [sum_range_succ]
      have hN : (0 : ℝ) < (N : ℝ) + 1 := by positivity
      have h1 : u / (((N : ℝ) + 1) * (((N : ℝ) + 1) + u)) ≤
          1 / ((N : ℝ) + 1) - 1 / (((N : ℝ) + 1) + 1) := by
        rw [div_sub_div _ _ hN.ne' (by positivity), div_le_div_iff₀ (by positivity) (by positivity)]
        have : 0 ≤ ((N : ℝ) + 1) * (1 - u) := mul_nonneg hN.le (by linarith)
        nlinarith [mul_nonneg hu hN.le]
      push_cast
      linarith
  have := key N
  have : 0 ≤ 1 / ((N : ℝ) + 1) := by positivity
  linarith

/-- The finite part of the harmonic series: partial sums. -/
theorem Lpart_eq {u : ℝ} (hu : 0 < u) (K : ℕ) :
    ∑ k ∈ range (K + 1), (1 / ((k : ℝ) + u) - 1 / ((k : ℝ) + 1)) =
      1 / u - ∑ k ∈ range K, u / (((k : ℝ) + 1) * (((k : ℝ) + 1) + u)) - 1 / ((K : ℝ) + 1) := by
  induction K with
  | zero => simp
  | succ K ih =>
    rw [sum_range_succ, ih, sum_range_succ _ K]
    have h1 : (0 : ℝ) < (K : ℝ) + 1 := by positivity
    have h2 : (0 : ℝ) < ((K : ℝ) + 1) + u := by positivity
    push_cast
    field_simp
    ring

theorem tendsto_Lpart {u : ℝ} (hu : 0 < u) :
    Tendsto (fun K : ℕ => ∑ k ∈ range (K + 1), (1 / ((k : ℝ) + u) - 1 / ((k : ℝ) + 1)))
      atTop (𝓝 (LL u)) := by
  have hs := (UU_term_summable hu.le).hasSum.tendsto_sum_nat
  have h0 : Tendsto (fun K : ℕ => 1 / ((K : ℝ) + 1)) atTop (𝓝 0) := by
    have := tendsto_one_div_add_atTop_nhds_zero_nat (𝕜 := ℝ)
    exact this
  have := ((tendsto_const_nhds (x := 1 / u)).sub hs).sub h0
  unfold LL UU
  simp only [sub_zero] at this
  refine this.congr (fun K => ?_)
  rw [Lpart_eq hu]

/-! Residue masks, and the doubling step on partial sums -/

/-- The residue mask `1_{m ≡ r (q)}`. -/
noncomputable def mask (r q m : ℕ) : ℝ := if m % q = r then 1 else 0

/-- The partial sum over `m < N` (the source `m = 0` contributes `0`). -/
noncomputable def Sp (n r q N : ℕ) : ℝ :=
  ∑ m ∈ range N, (mask r q m - 1 / (q : ℝ)) * hh n m

theorem partD_eq_Sp (n r q M : ℕ) : partD n r q M = Sp n r q (M + 1) := by
  induction M with
  | zero => simp [partD, Sp, mask, hh_zero]
  | succ M ih =>
    unfold partD at ih ⊢
    rw [Finset.sum_Icc_succ_top (by omega), ih]
    unfold Sp
    rw [sum_range_succ _ (M + 1)]
    rfl

theorem DD_eq {n r q : ℕ} {l : ℝ} (h : Tendsto (Sp n r q) atTop (𝓝 l)) : DD n r q = l := by
  have h2 : Tendsto (partD n r q) atTop (𝓝 l) := by
    have := h.comp (tendsto_add_atTop_nat 1)
    refine this.congr (fun M => ?_)
    simp [Function.comp, partD_eq_Sp]
  exact h2.limUnder_eq

theorem tendsto_partD_of_Sp {n r q : ℕ} {l : ℝ} (h : Tendsto (Sp n r q) atTop (𝓝 l)) :
    Tendsto (partD n r q) atTop (𝓝 l) := by
  have := h.comp (tendsto_add_atTop_nat 1)
  refine this.congr (fun M => ?_)
  simp [Function.comp, partD_eq_Sp]

/-! Arithmetic of the two children -/

theorem two_t (q : ℕ) (hq : q % 2 = 1) : 2 * ((q + 1) / 2) = q + 1 := by omega

theorem stE_iff (q r : ℕ) (hq : q % 2 = 1) (hr : r < q) (i : ℕ) :
    (2 * i) % q = r ↔ i % q = (r * ((q + 1) / 2)) % q := by
  have h2t : (2 : ZMod q) * (((q + 1) / 2 : ℕ) : ZMod q) = 1 := by
    have := two_t q hq
    have h : ((2 * ((q + 1) / 2) : ℕ) : ZMod q) = ((q + 1 : ℕ) : ZMod q) := by rw [this]
    push_cast at h
    rw [h]; simp
  have e1 : (2 * i) % q = r ↔ ((2 * i : ℕ) : ZMod q) = (r : ZMod q) := by
    rw [ZMod.natCast_eq_natCast_iff', Nat.mod_eq_of_lt hr]
  have e2 : i % q = (r * ((q + 1) / 2)) % q ↔
      (i : ZMod q) = ((r * ((q + 1) / 2) : ℕ) : ZMod q) := by
    rw [ZMod.natCast_eq_natCast_iff']
  rw [e1, e2]
  push_cast
  constructor
  · intro h
    linear_combination (((q + 1) / 2 : ℕ) : ZMod q) * h - (i : ZMod q) * h2t
  · intro h
    linear_combination 2 * h + (r : ZMod q) * h2t

theorem stO_iff (q r : ℕ) (hq : q % 2 = 1) (hr : r < q) (i : ℕ) :
    (2 * i + 1) % q = r ↔
      (3 * i + 2) % (3 * q) = ((3 * r + 1) * ((3 * q + 1) / 2)) % (3 * q) := by
  have h2t : (2 : ZMod (3 * q)) * (((3 * q + 1) / 2 : ℕ) : ZMod (3 * q)) = 1 := by
    have : 2 * ((3 * q + 1) / 2) = 3 * q + 1 := by omega
    have h : ((2 * ((3 * q + 1) / 2) : ℕ) : ZMod (3 * q)) = ((3 * q + 1 : ℕ) : ZMod (3 * q)) := by
      rw [this]
    push_cast at h
    rw [h]
    have : ((3 * q : ℕ) : ZMod (3 * q)) = 0 := ZMod.natCast_self _
    push_cast at this
    rw [this]; simp
  have e0 : (2 * i + 1) % q = r ↔ ((3 * (2 * i + 1) : ℕ) : ZMod (3 * q)) = ((3 * r : ℕ) : ZMod (3 * q)) := by
    rw [ZMod.natCast_eq_natCast_iff', Nat.mul_mod_mul_left,
      Nat.mod_eq_of_lt (show 3 * r < 3 * q by omega)]
    constructor
    · intro h; rw [h]
    · intro h; omega
  have e2 : (3 * i + 2) % (3 * q) = ((3 * r + 1) * ((3 * q + 1) / 2)) % (3 * q) ↔
      ((3 * i + 2 : ℕ) : ZMod (3 * q)) =
        (((3 * r + 1) * ((3 * q + 1) / 2) : ℕ) : ZMod (3 * q)) := by
    rw [ZMod.natCast_eq_natCast_iff']
  rw [e0, e2]
  push_cast
  constructor
  · intro h
    linear_combination (((3 * q + 1) / 2 : ℕ) : ZMod (3 * q)) * h - (3 * (i : ZMod (3 * q)) + 2) * h2t
  · intro h
    linear_combination 2 * h + (3 * (r : ZMod (3 * q)) + 1) * h2t

theorem stO_mod3 (q r : ℕ) (hq : q % 2 = 1) :
    (((3 * r + 1) * ((3 * q + 1) / 2)) % (3 * q)) % 3 = 2 := by
  rw [Nat.mod_mod_of_dvd _ (dvd_mul_right 3 q)]
  have ht : ((3 * q + 1) / 2) % 3 = 2 := by omega
  rw [Nat.mul_mod, ht]
  have : (3 * r + 1) % 3 = 1 := by omega
  rw [this]

theorem stE_lt (q r : ℕ) (hq : 0 < q) : (r * ((q + 1) / 2)) % q < q := Nat.mod_lt _ hq

theorem stO_lt (q r : ℕ) (hq : 0 < q) :
    ((3 * r + 1) * ((3 * q + 1) / 2)) % (3 * q) < 3 * q := Nat.mod_lt _ (by omega)

theorem mask_E (q r : ℕ) (hq : q % 2 = 1) (hr : r < q) (i : ℕ) :
    mask r q (2 * i) = mask ((r * ((q + 1) / 2)) % q) q i := by
  unfold mask
  have := stE_iff q r hq hr i
  by_cases h : (2 * i) % q = r
  · rw [ite_yes h, ite_yes (this.mp h)]
  · rw [ite_no h, ite_no (fun h' => h (this.mpr h'))]

theorem mask_O (q r : ℕ) (hq : q % 2 = 1) (hr : r < q) (i : ℕ) :
    mask r q (2 * i + 1) = mask (((3 * r + 1) * ((3 * q + 1) / 2)) % (3 * q)) (3 * q) (3 * i + 2) := by
  unfold mask
  have := stO_iff q r hq hr i
  by_cases h : (2 * i + 1) % q = r
  · rw [ite_yes h, ite_yes (this.mp h)]
  · rw [ite_no h, ite_no (fun h' => h (this.mpr h'))]

theorem mask_O_zero (q r : ℕ) (hq : q % 2 = 1) (k : ℕ) (hk : k % 3 ≠ 2) :
    mask (((3 * r + 1) * ((3 * q + 1) / 2)) % (3 * q)) (3 * q) k = 0 := by
  unfold mask
  rw [ite_no]
  intro h
  apply hk
  have h3 : k % 3 = (k % (3 * q)) % 3 := (Nat.mod_mod_of_dvd _ (dvd_mul_right 3 q)).symm
  rw [h3, h]
  exact stO_mod3 q r hq

/-- Splitting a range sum by parity. -/
theorem sum_range_split (g : ℕ → ℝ) (M : ℕ) :
    ∑ m ∈ range M, g m =
      ∑ i ∈ range ((M + 1) / 2), g (2 * i) + ∑ i ∈ range (M / 2), g (2 * i + 1) := by
  rcases Nat.even_or_odd' M with ⟨P, hP | hP⟩
  · subst hP
    rw [show (2 * P + 1) / 2 = P by omega, show 2 * P / 2 = P by omega]
    exact sum_range_even_odd g P
  · subst hP
    rw [show (2 * P + 1 + 1) / 2 = P + 1 by omega, show (2 * P + 1) / 2 = P by omega,
      sum_range_succ, sum_range_succ, sum_range_even_odd]
    ring

theorem sum_range_three (φ : ℕ → ℝ) (I : ℕ) :
    ∑ i ∈ range I, φ (3 * i + 2) = ∑ k ∈ range (3 * I), (if k % 3 = 2 then φ k else 0) := by
  induction I with
  | zero => simp
  | succ I ih =>
    rw [sum_range_succ, ih, show 3 * (I + 1) = 3 * I + 1 + 1 + 1 by ring,
      sum_range_succ, sum_range_succ, sum_range_succ]
    simp [Nat.add_mod]

/-- The doubling step on partial sums. -/
theorem Sp_succ (n r q M : ℕ) (hq : q % 2 = 1) (hr : r < q) :
    Sp (n + 1) r q M =
      beta * Sp n ((r * ((q + 1) / 2)) % q) q ((M + 1) / 2) +
      gamma * (Sp n (((3 * r + 1) * ((3 * q + 1) / 2)) % (3 * q)) (3 * q) (3 * (M / 2)) -
        1 / (q : ℝ) * Sp n 2 3 (3 * (M / 2))) := by
  have hq0 : (0 : ℝ) < q := by
    have : 0 < q := by omega
    exact_mod_cast this
  unfold Sp
  rw [sum_range_split]
  congr 1
  · rw [Finset.mul_sum]
    refine sum_congr rfl (fun i _ => ?_)
    rw [hh_succ_even, mask_E q r hq hr]
    ring
  · set O := ((3 * r + 1) * ((3 * q + 1) / 2)) % (3 * q) with hO
    set I := M / 2 with hI
    set χ : ℕ → ℝ := fun k => (mask O (3 * q) k - 1 / ((3 * q : ℕ) : ℝ)) * hh n k -
      1 / (q : ℝ) * ((mask 2 3 k - 1 / ((3 : ℕ) : ℝ)) * hh n k) with hχ
    have hzero : ∀ k, k % 3 ≠ 2 → χ k = 0 := by
      intro k hk
      simp only [hχ]
      rw [mask_O_zero q r hq k hk]
      have : mask 2 3 k = 0 := by
        unfold mask
        rw [ite_no (by omega)]
      rw [this]
      push_cast
      field_simp
      ring
    have hone : ∀ i, χ (3 * i + 2) =
        (mask r q (2 * i + 1) - 1 / (q : ℝ)) * hh n (3 * i + 2) := by
      intro i
      simp only [hχ]
      rw [← mask_O q r hq hr i]
      have : mask 2 3 (3 * i + 2) = 1 := by
        unfold mask
        rw [ite_yes (by omega)]
      rw [this]
      push_cast
      field_simp
      ring
    have hsum : ∑ k ∈ range (3 * I), χ k = ∑ i ∈ range I, χ (3 * i + 2) := by
      rw [sum_range_three]
      refine sum_congr rfl (fun k _ => ?_)
      by_cases h : k % 3 = 2
      · rw [ite_yes h]
      · rw [ite_no h, hzero k h]
    have hR : ∑ m ∈ range (3 * I), (mask O (3 * q) m - 1 / ((3 * q : ℕ) : ℝ)) * hh n m -
        1 / (q : ℝ) * ∑ m ∈ range (3 * I), (mask 2 3 m - 1 / ((3 : ℕ) : ℝ)) * hh n m =
        ∑ k ∈ range (3 * I), χ k := by
      rw [Finset.mul_sum, ← Finset.sum_sub_distrib]
    rw [hR, hsum, Finset.mul_sum]
    refine sum_congr rfl (fun i _ => ?_)
    rw [hone, hh_succ_odd]
    ring

/-! The base case `n = 0`: the harmonic series in progressions -/

theorem hh_zero_level (m : ℕ) : hh 0 m = 1 / (m : ℝ) := by
  rw [hh_eq]
  simp [lam, oddCount_zero]

theorem sum_range_block (g : ℕ → ℝ) (q C : ℕ) :
    ∑ m ∈ range (q * C), g m = ∑ k ∈ range C, ∑ s ∈ range q, g (q * k + s) := by
  induction C with
  | zero => simp
  | succ C ih =>
    rw [show q * (C + 1) = q * C + q by ring, Finset.sum_range_add, ih, sum_range_succ]

theorem sum_inv_range (N : ℕ) : ∑ m ∈ range (N + 1), 1 / (m : ℝ) = Hh N := by
  rw [sum_range_succ']
  simp [Hh]

theorem Hh_succ (N : ℕ) : Hh (N + 1) = Hh N + 1 / ((N : ℝ) + 1) := by
  unfold Hh; rw [sum_range_succ]

/-- The masked reciprocal sum over `m < q C` is a sum over the progression. -/
theorem sum_mask_inv (r q C : ℕ) (hr : r < q) :
    ∑ m ∈ range (q * C), mask r q m * (1 / (m : ℝ)) =
      ∑ k ∈ range C, 1 / ((r : ℝ) + k * q) := by
  rw [sum_range_block]
  refine sum_congr rfl (fun k _ => ?_)
  have hq : 0 < q := by omega
  have : ∀ s ∈ range q, mask r q (q * k + s) * (1 / ((q * k + s : ℕ) : ℝ)) =
      if s = r then 1 / ((r : ℝ) + k * q) else 0 := by
    intro s hs
    have hs' : s < q := by simpa using hs
    have hm : (q * k + s) % q = s := by
      rw [Nat.mul_add_mod]; exact Nat.mod_eq_of_lt hs'
    unfold mask
    rw [hm]
    by_cases h : s = r
    · subst h; simp; ring
    · simp [h]
  rw [sum_congr rfl this, Finset.sum_ite_eq' (range q) r]
  simp [hr]

theorem tendsto_cast_mul_succ (q : ℕ) (hq : 0 < q) :
    Tendsto (fun K : ℕ => q * (K + 1)) atTop atTop := by
  apply tendsto_atTop_atTop.mpr
  intro b
  exact ⟨b, fun a ha => by nlinarith⟩

theorem tendsto_Hh_diff (q : ℕ) (hq : 0 < q) :
    Tendsto (fun K : ℕ => Hh (K + 1) - Hh (q * (K + 1))) atTop (𝓝 (-Real.log q)) := by
  have h1 := tendsto_Hh_sub_log.comp (tendsto_add_atTop_nat 1)
  have h2 := tendsto_Hh_sub_log.comp (tendsto_cast_mul_succ q hq)
  have h3 := (h1.sub h2).sub (tendsto_const_nhds (x := Real.log q))
  have hlim : Real.eulerMascheroniConstant - Real.eulerMascheroniConstant - Real.log q =
      -Real.log q := by ring
  rw [hlim] at h3
  refine h3.congr (fun K => ?_)
  simp only [Function.comp]
  have hC : (0 : ℝ) < (K : ℝ) + 1 := by positivity
  have hqr : (0 : ℝ) < q := by exact_mod_cast hq
  have : Real.log (((q * (K + 1) : ℕ)) : ℝ) = Real.log q + Real.log ((K + 1 : ℕ) : ℝ) := by
    push_cast; rw [Real.log_mul hqr.ne' hC.ne']
  rw [this]
  ring

theorem Sp0_block (r q K : ℕ) (hr : r < q) (hq : 0 < q) :
    Sp 0 r q (q * (K + 1)) =
      (1 / (q : ℝ)) * (∑ k ∈ range (K + 1), 1 / ((k : ℝ) + (r : ℝ) / q) -
        (Hh (q * (K + 1)) - 1 / ((q * (K + 1) : ℕ) : ℝ))) := by
  have hqr : (0 : ℝ) < q := by exact_mod_cast hq
  unfold Sp
  have e1 : ∀ m, (mask r q m - 1 / (q : ℝ)) * hh 0 m =
      mask r q m * (1 / (m : ℝ)) - 1 / (q : ℝ) * (1 / (m : ℝ)) := by
    intro m; rw [hh_zero_level]; ring
  simp only [e1]
  rw [sum_sub_distrib, sum_mask_inv r q _ hr, ← Finset.mul_sum]
  have e2 : ∑ m ∈ range (q * (K + 1)), 1 / (m : ℝ) =
      Hh (q * (K + 1)) - 1 / ((q * (K + 1) : ℕ) : ℝ) := by
    obtain ⟨N, hN⟩ : ∃ N, q * (K + 1) = N + 1 := ⟨q * (K + 1) - 1, by
      have : 0 < q * (K + 1) := by positivity
      omega⟩
    rw [hN, sum_inv_range, Hh_succ]
    push_cast
    ring
  rw [e2]
  have e3 : ∑ k ∈ range (K + 1), 1 / ((r : ℝ) + k * q) =
      (1 / (q : ℝ)) * ∑ k ∈ range (K + 1), 1 / ((k : ℝ) + (r : ℝ) / q) := by
    rw [Finset.mul_sum]
    refine sum_congr rfl (fun k _ => ?_)
    field_simp
    ring
  rw [e3]
  ring

theorem LL_one : LL 1 = 0 := by
  have h := tendsto_Lpart (u := 1) one_pos
  have h0 : Tendsto (fun K : ℕ => ∑ k ∈ range (K + 1),
      (1 / ((k : ℝ) + 1) - 1 / ((k : ℝ) + 1))) atTop (𝓝 0) := by simp
  exact tendsto_nhds_unique h h0

theorem tendsto_inv_succ_mul (q : ℕ) (hq : 0 < q) :
    Tendsto (fun K : ℕ => 1 / ((q * (K + 1) : ℕ) : ℝ)) atTop (𝓝 0) :=
  tendsto_one_div_atTop_nhds_zero_nat.comp (tendsto_cast_mul_succ q hq)

theorem tendsto_G (r q : ℕ) (hr : r < q) (hq : 0 < q) :
    Tendsto (fun K : ℕ => Sp 0 r q (q * (K + 1))) atTop
      (𝓝 ((LL ((rstar r q : ℕ) / (q : ℝ)) - Real.log q) / q)) := by
  have hqr : (0 : ℝ) < q := by exact_mod_cast hq
  have hd := tendsto_Hh_diff q hq
  have hi := tendsto_inv_succ_mul q hq
  have hsucc : Tendsto (fun K : ℕ => 1 / ((K : ℝ) + 1)) atTop (𝓝 0) :=
    tendsto_one_div_add_atTop_nhds_zero_nat
  by_cases h0 : r = 0
  · subst h0
    have hrs : rstar 0 q = q := by simp [rstar]
    rw [hrs, div_self hqr.ne', LL_one]
    have h1 := ((hd.sub hsucc).add hi).const_mul (1 / (q : ℝ))
    have hlim : 1 / (q : ℝ) * (-Real.log q - 0 + 0) = (0 - Real.log q) / q := by
      field_simp; ring
    rw [hlim] at h1
    refine h1.congr (fun K => ?_)
    rw [Sp0_block 0 q K hr hq]
    have e : ∑ k ∈ range (K + 1), 1 / ((k : ℝ) + ((0 : ℕ) : ℝ) / q) = Hh K := by
      rw [← sum_inv_range K]; simp
    rw [e, Hh_succ]
    push_cast
    ring
  · have hrs : rstar r q = r := by simp [rstar, h0]
    rw [hrs]
    have hu : 0 < (r : ℝ) / q := by
      have : 0 < r := Nat.pos_of_ne_zero h0
      positivity
    have hL := tendsto_Lpart hu
    have h1 := ((hL.add hd).add hi).const_mul (1 / (q : ℝ))
    have hlim : 1 / (q : ℝ) * (LL ((r : ℝ) / q) + -Real.log q + 0) =
        (LL ((r : ℝ) / q) - Real.log q) / q := by
      field_simp; ring
    rw [hlim] at h1
    refine h1.congr (fun K => ?_)
    rw [Sp0_block r q K hr hq]
    have e : ∑ k ∈ range (K + 1), 1 / ((k : ℝ) + (r : ℝ) / q) =
        ∑ k ∈ range (K + 1), (1 / ((k : ℝ) + (r : ℝ) / q) - 1 / ((k : ℝ) + 1)) + Hh (K + 1) := by
      rw [sum_sub_distrib]; unfold Hh; ring
    rw [e]
    ring

theorem tail_bound (q N : ℕ) (hq : 0 < q) (hN : q ≤ N) (r : ℕ) :
    |Sp 0 r q N - Sp 0 r q (q * (N / q))| ≤ 1 / ((N / q : ℕ) : ℝ) := by
  have hK0 : 1 ≤ N / q := (Nat.le_div_iff_mul_le hq).mpr (by omega)
  have hle : q * (N / q) ≤ N := Nat.mul_div_le N q
  have hsplit := Finset.sum_range_add_sum_Ico
    (fun m => (mask r q m - 1 / (q : ℝ)) * hh 0 m) hle
  unfold Sp
  rw [← hsplit, add_sub_cancel_left]
  have hqr : (1 : ℝ) ≤ q := by exact_mod_cast hq
  have hK0r : (1 : ℝ) ≤ ((N / q : ℕ) : ℝ) := by exact_mod_cast hK0
  have hterm : ∀ m ∈ Ico (q * (N / q)) N,
      |(mask r q m - 1 / (q : ℝ)) * hh 0 m| ≤ 1 / ((q * (N / q) : ℕ) : ℝ) := by
    intro m hm
    have hm1 := (Finset.mem_Ico.mp hm).1
    have hmpos : (0 : ℝ) < m := by
      have : 0 < m := lt_of_lt_of_le (by positivity) hm1
      exact_mod_cast this
    rw [abs_mul, hh_zero_level]
    have hmask : |mask r q m - 1 / (q : ℝ)| ≤ 1 := by
      have h1q : 1 / (q : ℝ) ≤ 1 := by rw [div_le_one (by positivity)]; exact hqr
      have h1q' : 0 ≤ 1 / (q : ℝ) := by positivity
      unfold mask
      split_ifs <;> rw [abs_le] <;> constructor <;> linarith
    have hinv : |1 / (m : ℝ)| ≤ 1 / ((q * (N / q) : ℕ) : ℝ) := by
      rw [abs_of_pos (by positivity)]
      apply one_div_le_one_div_of_le (by positivity)
      exact_mod_cast hm1
    calc |mask r q m - 1 / (q : ℝ)| * |1 / (m : ℝ)|
        ≤ 1 * (1 / ((q * (N / q) : ℕ) : ℝ)) := by
          apply mul_le_mul hmask hinv (abs_nonneg _) zero_le_one
      _ = _ := one_mul _
  have hcard : ((Ico (q * (N / q)) N).card : ℝ) ≤ q := by
    rw [Nat.card_Ico]
    have : N - q * (N / q) < q := by
      have := Nat.mod_lt N hq
      rw [Nat.mod_def] at this; omega
    exact_mod_cast this.le
  calc |∑ m ∈ Ico (q * (N / q)) N, (mask r q m - 1 / (q : ℝ)) * hh 0 m|
      ≤ ∑ m ∈ Ico (q * (N / q)) N, |(mask r q m - 1 / (q : ℝ)) * hh 0 m| :=
        Finset.abs_sum_le_sum_abs _ _
    _ ≤ ∑ m ∈ Ico (q * (N / q)) N, 1 / ((q * (N / q) : ℕ) : ℝ) := Finset.sum_le_sum hterm
    _ = ((Ico (q * (N / q)) N).card : ℝ) * (1 / ((q * (N / q) : ℕ) : ℝ)) := by
        rw [Finset.sum_const, nsmul_eq_mul]
    _ ≤ q * (1 / ((q * (N / q) : ℕ) : ℝ)) := by
        apply mul_le_mul_of_nonneg_right hcard (by positivity)
    _ = 1 / ((N / q : ℕ) : ℝ) := by
        push_cast
        have : (0 : ℝ) < ((N / q : ℕ) : ℝ) := by linarith
        field_simp

theorem tendsto_Sp0 (r q : ℕ) (hr : r < q) (hq : 0 < q) :
    Tendsto (Sp 0 r q) atTop (𝓝 ((LL ((rstar r q : ℕ) / (q : ℝ)) - Real.log q) / q)) := by
  have hG := tendsto_G r q hr hq
  have hdiv : Tendsto (fun N : ℕ => N / q - 1) atTop atTop := by
    apply tendsto_atTop_atTop.mpr
    intro b
    refine ⟨q * (b + 1), fun N hN => ?_⟩
    have : b + 1 ≤ N / q := (Nat.le_div_iff_mul_le hq).mpr (by linarith)
    omega
  have h1 := hG.comp hdiv
  have hdiv2 : Tendsto (fun N : ℕ => N / q) atTop atTop := by
    apply tendsto_atTop_atTop.mpr
    intro b
    exact ⟨q * b, fun N hN => (Nat.le_div_iff_mul_le hq).mpr (by linarith)⟩
  have h2 : Tendsto (fun N : ℕ => 1 / ((N / q : ℕ) : ℝ)) atTop (𝓝 0) :=
    tendsto_one_div_atTop_nhds_zero_nat.comp hdiv2
  have h3 : Tendsto (fun N : ℕ => Sp 0 r q N - Sp 0 r q (q * (N / q))) atTop (𝓝 0) := by
    apply squeeze_zero_norm' _ h2
    filter_upwards [eventually_ge_atTop q] with N hN
    exact tail_bound q N hq hN r
  have h4 := h1.add h3
  rw [add_zero] at h4
  refine h4.congr' ?_
  filter_upwards [eventually_ge_atTop q] with N hN
  have hK0 : 1 ≤ N / q := (Nat.le_div_iff_mul_le hq).mpr (by omega)
  simp only [Function.comp]
  rw [show N / q - 1 + 1 = N / q by omega]
  ring

theorem tendsto_half_succ : Tendsto (fun M : ℕ => (M + 1) / 2) atTop atTop :=
  tendsto_atTop_atTop.mpr fun b => ⟨2 * b, fun a ha => by omega⟩

theorem tendsto_three_half : Tendsto (fun M : ℕ => 3 * (M / 2)) atTop atTop :=
  tendsto_atTop_atTop.mpr fun b => ⟨2 * b, fun a ha => by omega⟩

theorem Sp_succ_tendsto (n q r : ℕ) (hq : q % 2 = 1) (hr : r < q) {lE lO l23 : ℝ}
    (hE : Tendsto (Sp n ((r * ((q + 1) / 2)) % q) q) atTop (𝓝 lE))
    (hO : Tendsto (Sp n (((3 * r + 1) * ((3 * q + 1) / 2)) % (3 * q)) (3 * q)) atTop (𝓝 lO))
    (h23 : Tendsto (Sp n 2 3) atTop (𝓝 l23)) :
    Tendsto (Sp (n + 1) r q) atTop
      (𝓝 (beta * lE + gamma * (lO - 1 / (q : ℝ) * l23))) := by
  have h1 := (hE.comp tendsto_half_succ).const_mul beta
  have h2 := ((hO.comp tendsto_three_half).sub
    ((h23.comp tendsto_three_half).const_mul (1 / (q : ℝ)))).const_mul gamma
  refine (h1.add h2).congr (fun M => ?_)
  rw [Sp_succ n r q M hq hr]
  rfl

theorem conv_all (n : ℕ) : ∀ q r : ℕ, q % 2 = 1 → r < q →
    ∃ l : ℝ, Tendsto (Sp n r q) atTop (𝓝 l) := by
  induction n with
  | zero =>
    intro q r hq hr
    exact ⟨_, tendsto_Sp0 r q hr (by omega)⟩
  | succ n ih =>
    intro q r hq hr
    have hq0 : 0 < q := by omega
    obtain ⟨lE, hE⟩ := ih q ((r * ((q + 1) / 2)) % q) hq (stE_lt q r hq0)
    obtain ⟨lO, hO⟩ := ih (3 * q) (((3 * r + 1) * ((3 * q + 1) / 2)) % (3 * q)) (by omega)
      (stO_lt q r hq0)
    obtain ⟨l23, h23⟩ := ih 3 2 (by norm_num) (by norm_num)
    exact ⟨_, Sp_succ_tendsto n q r hq hr hE hO h23⟩

theorem DD_succ (n q r : ℕ) (hq : q % 2 = 1) (hr : r < q) :
    DD (n + 1) r q =
      beta * DD n ((r * ((q + 1) / 2)) % q) q +
        gamma * (DD n (((3 * r + 1) * ((3 * q + 1) / 2)) % (3 * q)) (3 * q) -
          1 / (q : ℝ) * DD n 2 3) := by
  have hq0 : 0 < q := by omega
  obtain ⟨lE, hE⟩ := conv_all n q ((r * ((q + 1) / 2)) % q) hq (stE_lt q r hq0)
  obtain ⟨lO, hO⟩ := conv_all n (3 * q) (((3 * r + 1) * ((3 * q + 1) / 2)) % (3 * q)) (by omega)
    (stO_lt q r hq0)
  obtain ⟨l23, h23⟩ := conv_all n 3 2 (by norm_num) (by norm_num)
  rw [DD_eq (Sp_succ_tendsto n q r hq hr hE hO h23), DD_eq hE, DD_eq hO, DD_eq h23]

theorem DD_zero (q r : ℕ) (hq : q % 2 = 1) (hr : r < q) :
    DD 0 r q = (LL ((rstar r q : ℕ) / (q : ℝ)) - Real.log q) / q :=
  DD_eq (tendsto_Sp0 r q hr (by omega))

theorem odd_three_pow (j : ℕ) : 3 ^ j % 2 = 1 := by
  rw [Nat.pow_mod]; norm_num

theorem part1 : ∀ n j r : ℕ, 1 ≤ j → r < 3 ^ j → ∃ l : ℝ, Tendsto (partD n r (3 ^ j)) atTop (𝓝 l) := by
  intro n j r _ hr
  obtain ⟨l, hl⟩ := conv_all n (3 ^ j) r (odd_three_pow j) hr
  exact ⟨l, tendsto_partD_of_Sp hl⟩

theorem part2 : ∀ n j r : ℕ, 1 ≤ j → r < 3 ^ j →
    DD (n + 1) r (3 ^ j) =
      Kop (fun s => DD n s.1 s.2) (r, 3 ^ j) - gamma / (3 : ℝ) ^ j * DD n 2 3 := by
  intro n j r _ hr
  rw [DD_succ n (3 ^ j) r (odd_three_pow j) hr]
  unfold Kop stE stO
  simp only
  push_cast
  ring

theorem part4 : ∀ j r : ℕ, 1 ≤ j → r < 3 ^ j →
    DD 0 r (3 ^ j) =
      (LL ((rstar r (3 ^ j) : ℝ) / (3 : ℝ) ^ j) - Real.log ((3 : ℝ) ^ j)) / (3 : ℝ) ^ j := by
  intro j r _ hr
  rw [DD_zero (3 ^ j) r (odd_three_pow j) hr]
  push_cast
  rfl

theorem kappa_eq : kappa = beta + gamma / 3 := by
  unfold kappa beta gamma; ring

theorem stE_snd (s : ℕ × ℕ) : (stE s).2 = s.2 := rfl

theorem stO_snd (s : ℕ × ℕ) : (stO s).2 = 3 * s.2 := rfl

theorem Kop_inv (s : ℕ × ℕ) (c : ℝ) :
    Kop (fun t => c / (t.2 : ℝ)) s = kappa * (c / (s.2 : ℝ)) := by
  unfold Kop
  simp only [stE_snd, stO_snd]
  rw [kappa_eq]
  push_cast
  by_cases h : (s.2 : ℝ) = 0
  · simp [h]
  · field_simp

theorem Kop_add (F G : ℕ × ℕ → ℝ) (s : ℕ × ℕ) : Kop (fun t => F t + G t) s = Kop F s + Kop G s := by
  unfold Kop; ring

theorem Kop_sub (F G : ℕ × ℕ → ℝ) (s : ℕ × ℕ) : Kop (fun t => F t - G t) s = Kop F s - Kop G s := by
  unfold Kop; ring

theorem Kop_smul (c : ℝ) (F : ℕ × ℕ → ℝ) (s : ℕ × ℕ) : Kop (fun t => c * F t) s = c * Kop F s := by
  unfold Kop; ring

theorem DD_eq_iter (n : ℕ) : ∀ q r : ℕ, q % 2 = 1 → r < q →
    DD n r q = Kop^[n] (fun s => DD 0 s.1 s.2) (r, q) - gamma / (q : ℝ) * PP n := by
  induction n with
  | zero => intro q r _ _; simp [PP]
  | succ n ih =>
    intro q r hq hr
    have hq0 : 0 < q := by omega
    have hE : DD n (stE (r, q)).1 q =
        Kop^[n] (fun s => DD 0 s.1 s.2) (stE (r, q)) - gamma / (q : ℝ) * PP n :=
      ih q _ hq (stE_lt q r hq0)
    have hO : DD n (stO (r, q)).1 (3 * q) =
        Kop^[n] (fun s => DD 0 s.1 s.2) (stO (r, q)) - gamma / ((3 * q : ℕ) : ℝ) * PP n :=
      ih (3 * q) _ (by omega) (stO_lt q r hq0)
    have hD := DD_succ n q r hq hr
    have hK : Kop^[n + 1] (fun s => DD 0 s.1 s.2) (r, q) =
        beta * Kop^[n] (fun s => DD 0 s.1 s.2) (stE (r, q)) +
          gamma * Kop^[n] (fun s => DD 0 s.1 s.2) (stO (r, q)) := by
      rw [Function.iterate_succ_apply']; rfl
    have hP : PP (n + 1) = kappa * PP n + DD n 2 3 := rfl
    have hD' : DD (n + 1) r q =
        beta * DD n (stE (r, q)).1 q +
          gamma * (DD n (stO (r, q)).1 (3 * q) - 1 / (q : ℝ) * DD n 2 3) := hD
    rw [hD', hE, hO, hK, hP, kappa_eq]
    have hq1 : (q : ℝ) ≠ 0 := by exact_mod_cast hq0.ne'
    push_cast
    field_simp
    ring

theorem part3 : ∀ n : ℕ, PP (n + 1) = beta * PP n + Kop^[n] (fun s => DD 0 s.1 s.2) (2, 3) := by
  intro n
  have h := DD_eq_iter n 3 2 (by norm_num) (by norm_num)
  have : DD n 2 3 = Kop^[n] (fun s => DD 0 s.1 s.2) (2, 3) - gamma / 3 * PP n := by
    rw [h]; push_cast; ring
  show kappa * PP n + DD n 2 3 = _
  rw [this, kappa_eq]
  ring

/-- `θ_n(r) / 2^n = x_n(r) / 3^{o_n(r)}`. -/
noncomputable def uu (n r : ℕ) : ℝ := (collatzT^[n] r : ℝ) / 3 ^ oddCount n r

theorem theta_div (n m : ℕ) : theta n m / 2 ^ n = uu n m := by
  unfold theta lam uu
  field_simp

theorem uu_nonneg (n r : ℕ) : 0 ≤ uu n r := by unfold uu; positivity

theorem uu_lt_one (n r : ℕ) (hr : r < 2 ^ n) : uu n r < 1 := by
  unfold uu
  rw [div_lt_one (by positivity)]
  exact_mod_cast iter_lt n r hr

theorem uu_pos (n r : ℕ) (hr : 1 ≤ r) : 0 < uu n r := by
  unfold uu
  have : 1 ≤ collatzT^[n] r := iterT_pos hr n
  have : (0 : ℝ) < (collatzT^[n] r : ℕ) := by exact_mod_cast this
  positivity

theorem hh_block (n s k : ℕ) :
    hh n (2 ^ n * k + s) = lam n s ^ ((1 : ℝ) / 4) / 2 ^ n / ((k : ℝ) + uu n s) := by
  have hper : 2 ^ n * k + s = s + k * 2 ^ n := by ring
  rw [hh_eq, hper, lam_periodic, iter_periodic]
  have hX : (0 : ℝ) < 3 ^ oddCount n s := by positivity
  have hQ : (0 : ℝ) < 2 ^ n := by positivity
  have hden : (((collatzT^[n] s + k * 3 ^ oddCount n s : ℕ)) : ℝ) =
      3 ^ oddCount n s * ((k : ℝ) + uu n s) := by
    unfold uu; push_cast; field_simp; ring
  rw [hden]
  have hl : lam n s = 3 ^ oddCount n s / 2 ^ n := rfl
  by_cases hz : (k : ℝ) + uu n s = 0
  · rw [hz]; simp
  · rw [hl]
    field_simp

/-- The sum of `h_n` over `m < 2^n (K+1)` as a double sum over residues and lifts. -/
theorem A_block (n K : ℕ) :
    ∑ m ∈ range (2 ^ n * (K + 1)), hh n m =
      ∑ s ∈ range (2 ^ n), lam n s ^ ((1 : ℝ) / 4) / 2 ^ n *
        ∑ k ∈ range (K + 1), 1 / ((k : ℝ) + uu n s) := by
  rw [sum_range_block, Finset.sum_comm]
  refine sum_congr rfl (fun s _ => ?_)
  rw [Finset.mul_sum]
  refine sum_congr rfl (fun k _ => ?_)
  rw [hh_block]
  ring

theorem kappa_pow_eq (n : ℕ) : (a + b) ^ n / 2 ^ n = kappa ^ n := by
  unfold kappa; rw [← div_pow]

/-- The harmonic finite part along the subsequence `M = 2^n (K+1)`. -/
theorem tendsto_A_sub (n : ℕ) :
    Tendsto (fun K : ℕ => ∑ m ∈ range (2 ^ n * (K + 1)), hh n m -
        kappa ^ n * Real.log ((2 ^ n * (K + 1) : ℕ) : ℝ)) atTop
      (𝓝 (VV n + kappa ^ n * (Real.eulerMascheroniConstant - n * Real.log 2))) := by
  have hQ : 0 < 2 ^ n := by positivity
  have hQr : (0 : ℝ) < 2 ^ n := by positivity
  set f : ℕ → ℝ := fun s => lam n s ^ ((1 : ℝ) / 4) with hf
  have hfsum : ∑ s ∈ range (2 ^ n), f s / 2 ^ n = kappa ^ n := by
    rw [← Finset.sum_div, hf]
    simp only
    rw [sum_lam_rpow, kappa_pow_eq]
  -- the closed form
  have hform : ∀ K : ℕ, ∑ m ∈ range (2 ^ n * (K + 1)), hh n m -
        kappa ^ n * Real.log ((2 ^ n * (K + 1) : ℕ) : ℝ) =
      -(f 0 / 2 ^ n) / ((K : ℝ) + 1) +
        kappa ^ n * (Hh (K + 1) - Real.log ((K + 1 : ℕ) : ℝ)) - kappa ^ n * (n * Real.log 2) +
        ∑ s ∈ Ico 1 (2 ^ n), f s / 2 ^ n *
          ∑ k ∈ range (K + 1), (1 / ((k : ℝ) + uu n s) - 1 / ((k : ℝ) + 1)) := by
    intro K
    rw [A_block, Finset.sum_range_eq_add_Ico _ hQ]
    have hlog : Real.log ((2 ^ n * (K + 1) : ℕ) : ℝ) =
        n * Real.log 2 + Real.log ((K + 1 : ℕ) : ℝ) := by
      push_cast
      rw [Real.log_mul (by positivity) (by positivity), Real.log_pow]
    rw [hlog]
    have h0 : ∑ k ∈ range (K + 1), 1 / ((k : ℝ) + uu n 0) = Hh K := by
      have : uu n 0 = 0 := by simp [uu, iterT_zero]
      rw [this]; simp only [add_zero]
      rw [← sum_inv_range K]
    have hs : ∀ s ∈ Ico 1 (2 ^ n), f s / 2 ^ n * ∑ k ∈ range (K + 1), 1 / ((k : ℝ) + uu n s) =
        f s / 2 ^ n * Hh (K + 1) + f s / 2 ^ n *
          ∑ k ∈ range (K + 1), (1 / ((k : ℝ) + uu n s) - 1 / ((k : ℝ) + 1)) := by
      intro s _
      rw [sum_sub_distrib]
      unfold Hh
      ring
    rw [sum_congr rfl hs, sum_add_distrib, ← Finset.sum_mul]
    have hI : ∑ s ∈ Ico 1 (2 ^ n), f s / 2 ^ n = kappa ^ n - f 0 / 2 ^ n := by
      rw [← hfsum, Finset.sum_range_eq_add_Ico _ hQ]; ring
    rw [hI, h0, Hh_succ K]
    push_cast
    ring
  have hlim : Tendsto (fun K : ℕ => -(f 0 / 2 ^ n) / ((K : ℝ) + 1) +
        kappa ^ n * (Hh (K + 1) - Real.log ((K + 1 : ℕ) : ℝ)) - kappa ^ n * (n * Real.log 2) +
        ∑ s ∈ Ico 1 (2 ^ n), f s / 2 ^ n *
          ∑ k ∈ range (K + 1), (1 / ((k : ℝ) + uu n s) - 1 / ((k : ℝ) + 1))) atTop
      (𝓝 (0 + kappa ^ n * Real.eulerMascheroniConstant - kappa ^ n * (n * Real.log 2) +
        ∑ s ∈ Ico 1 (2 ^ n), f s / 2 ^ n * LL (uu n s))) := by
    refine ((Tendsto.add (Tendsto.sub (Tendsto.add ?_ ?_) tendsto_const_nhds) ?_))
    · have := tendsto_one_div_add_atTop_nhds_zero_nat (𝕜 := ℝ)
      have h2 := this.const_mul (-(f 0 / 2 ^ n))
      rw [mul_zero] at h2
      refine h2.congr (fun K => ?_)
      ring
    · exact (tendsto_Hh_sub_log.comp (tendsto_add_atTop_nat 1)).const_mul _
    · refine tendsto_finsetSum _ (fun s hs => ?_)
      have hs1 : 1 ≤ s := (Finset.mem_Ico.mp hs).1
      exact (tendsto_Lpart (uu_pos n s hs1)).const_mul _
  have hV : VV n = ∑ s ∈ Ico 1 (2 ^ n), f s / 2 ^ n * LL (uu n s) := by
    unfold VV
    rw [Finset.mul_sum]
    refine sum_congr rfl (fun s _ => ?_)
    rw [theta_div]
    simp only [hf]
    ring
  rw [hV]
  have := hlim.congr (fun K => (hform K).symm)
  convert this using 2
  ring

/-- The full partial sum `∑_{m<M} h_n(m)`. -/
noncomputable def AA (n M : ℕ) : ℝ := ∑ m ∈ range M, hh n m

theorem tendsto_log_cut (c : ℕ → ℕ) (ρ C : ℝ) (hρ : 0 < ρ)
    (hc : ∀ M : ℕ, |(c M : ℝ) - ρ * M| ≤ C) :
    Tendsto (fun M : ℕ => Real.log (c M) - Real.log M) atTop (𝓝 (Real.log ρ)) := by
  have hr : Tendsto (fun M : ℕ => (c M : ℝ) / M) atTop (𝓝 ρ) := by
    have h0 : Tendsto (fun M : ℕ => C / (M : ℝ)) atTop (𝓝 0) :=
      tendsto_const_div_atTop_nhds_zero_nat C
    rw [tendsto_iff_norm_sub_tendsto_zero]
    refine squeeze_zero' (Eventually.of_forall fun M => norm_nonneg _) ?_ h0
    filter_upwards [eventually_gt_atTop 0] with M hM
    have hMr : (0 : ℝ) < M := by exact_mod_cast hM
    rw [Real.norm_eq_abs, show (c M : ℝ) / M - ρ = ((c M : ℝ) - ρ * M) / M by field_simp,
      abs_div, abs_of_pos hMr]
    exact div_le_div_of_nonneg_right (hc M) hMr.le
  have hl := hr.log hρ.ne'
  have hev : ∀ᶠ M : ℕ in atTop, 0 < M ∧ ρ / 2 < (c M : ℝ) / M :=
    (eventually_gt_atTop 0).and (hr.eventually (lt_mem_nhds (by linarith)))
  refine hl.congr' ?_
  filter_upwards [hev] with M ⟨hM, hM2⟩
  have hMr : (0 : ℝ) < M := by exact_mod_cast hM
  have hcM : (0 : ℝ) < c M := by
    have : 0 < (c M : ℝ) / M := by linarith
    exact (div_pos_iff_of_pos_right hMr).mp this
  rw [Real.log_div hcM.ne' hMr.ne']

theorem AA_succ (n M : ℕ) :
    AA (n + 1) M = beta * AA n ((M + 1) / 2) +
      gamma * (1 / 3 * AA n (3 * (M / 2)) + Sp n 2 3 (3 * (M / 2))) := by
  unfold AA
  rw [sum_range_split]
  congr 1
  · rw [Finset.mul_sum]
    refine sum_congr rfl (fun i _ => ?_)
    rw [hh_succ_even]
  · have h1 : ∀ i, hh (n + 1) (2 * i + 1) = gamma * hh n (3 * i + 2) := fun i => hh_succ_odd n i
    simp only [h1]
    rw [← Finset.mul_sum, sum_range_three (fun k => hh n k)]
    congr 1
    unfold Sp
    rw [Finset.mul_sum, ← Finset.sum_add_distrib]
    refine sum_congr rfl (fun k _ => ?_)
    unfold mask
    by_cases h : k % 3 = 2
    · rw [ite_yes h, ite_yes h]; push_cast; ring
    · rw [ite_no h, ite_no h]; push_cast; ring

theorem cut_half (M : ℕ) : |(((M + 1) / 2 : ℕ) : ℝ) - 1 / 2 * M| ≤ 1 / 2 := by
  have h1 : M ≤ 2 * ((M + 1) / 2) := by omega
  have h2 : 2 * ((M + 1) / 2) ≤ M + 1 := by omega
  have h1' : (M : ℝ) ≤ 2 * (((M + 1) / 2 : ℕ) : ℝ) := by exact_mod_cast h1
  have h2' : 2 * (((M + 1) / 2 : ℕ) : ℝ) ≤ (M : ℝ) + 1 := by exact_mod_cast h2
  rw [abs_le]; constructor <;> linarith

theorem cut_three_half (M : ℕ) : |((3 * (M / 2) : ℕ) : ℝ) - 3 / 2 * M| ≤ 3 / 2 := by
  have h1 : M ≤ 2 * (M / 2) + 1 := by omega
  have h2 : 2 * (M / 2) ≤ M := by omega
  have h1' : (M : ℝ) ≤ 2 * ((M / 2 : ℕ) : ℝ) + 1 := by exact_mod_cast h1
  have h2' : 2 * ((M / 2 : ℕ) : ℝ) ≤ (M : ℝ) := by exact_mod_cast h2
  push_cast
  rw [abs_le]; constructor <;> linarith

theorem AA_lim_succ (n : ℕ) (H : ℝ)
    (hH : Tendsto (fun M : ℕ => AA n M - kappa ^ n * Real.log M) atTop (𝓝 H)) :
    Tendsto (fun M : ℕ => AA (n + 1) M - kappa ^ (n + 1) * Real.log M) atTop
      (𝓝 (beta * H + gamma / 3 * H +
        kappa ^ n * (beta * Real.log (1 / 2) + gamma / 3 * Real.log (3 / 2)) +
        gamma * DD n 2 3)) := by
  have hP := hH.comp tendsto_half_succ
  have hR := hH.comp tendsto_three_half
  have hlP := tendsto_log_cut (fun M => (M + 1) / 2) (1 / 2) (1 / 2) (by norm_num) cut_half
  have hlR := tendsto_log_cut (fun M => 3 * (M / 2)) (3 / 2) (3 / 2) (by norm_num) cut_three_half
  obtain ⟨l, hl⟩ := conv_all n 3 2 (by norm_num) (by norm_num)
  have hS := (hl.comp tendsto_three_half)
  have hbeta : 0 ≤ beta := by unfold beta b; positivity
  have hC := ((hlP.const_mul beta).add (hlR.const_mul (gamma / 3))).const_mul (kappa ^ n)
  have h := (((hP.const_mul beta).add (hR.const_mul (gamma / 3))).add hC).add
    (hS.const_mul gamma)
  have hrw : DD n 2 3 = l := DD_eq hl
  rw [hrw]
  refine h.congr (fun M => ?_)
  simp only [Function.comp]
  rw [AA_succ]
  have hk : kappa = beta + gamma / 3 := kappa_eq
  rw [pow_succ, hk]
  ring

theorem tendsto_Hh_sub_log_add_one :
    Tendsto (fun N : ℕ => Hh N - Real.log ((N : ℝ) + 1)) atTop
      (𝓝 Real.eulerMascheroniConstant) := by
  have h := Real.tendsto_harmonic_sub_log_add_one
  convert h using 2 with K
  unfold Hh harmonic
  push_cast
  simp

theorem AA_base : Tendsto (fun M : ℕ => AA 0 M - kappa ^ 0 * Real.log M) atTop
    (𝓝 Real.eulerMascheroniConstant) := by
  rw [← tendsto_add_atTop_iff_nat 1]
  refine tendsto_Hh_sub_log_add_one.congr (fun N => ?_)
  have : AA 0 (N + 1) = Hh N := by
    unfold AA
    rw [← sum_inv_range N]
    exact sum_congr rfl (fun m _ => hh_zero_level m)
  rw [this]
  push_cast
  simp

theorem AA_exists (n : ℕ) : ∃ H : ℝ,
    Tendsto (fun M : ℕ => AA n M - kappa ^ n * Real.log M) atTop (𝓝 H) := by
  induction n with
  | zero => exact ⟨_, AA_base⟩
  | succ n ih =>
    obtain ⟨H, hH⟩ := ih
    exact ⟨_, AA_lim_succ n H hH⟩

theorem cut_pow_tendsto (n : ℕ) : Tendsto (fun K : ℕ => 2 ^ n * (K + 1)) atTop atTop := by
  apply tendsto_atTop_atTop.mpr
  intro b
  refine ⟨b, fun K hK => ?_⟩
  have : 1 ≤ 2 ^ n := Nat.one_le_two_pow
  nlinarith

/-- The harmonic finite part of level `n`. -/
theorem AA_lim (n : ℕ) :
    Tendsto (fun M : ℕ => AA n M - kappa ^ n * Real.log M) atTop
      (𝓝 (VV n + kappa ^ n * (Real.eulerMascheroniConstant - n * Real.log 2))) := by
  obtain ⟨H, hH⟩ := AA_exists n
  have h1 := hH.comp (cut_pow_tendsto n)
  have h2 := tendsto_A_sub n
  have : H = VV n + kappa ^ n * (Real.eulerMascheroniConstant - n * Real.log 2) :=
    tendsto_nhds_unique h1 h2
  rw [← this]; exact hH

theorem VV_succ (n : ℕ) :
    VV (n + 1) = kappa * VV n + gamma * DD n 2 3 + (a * Real.log 3 / 2) * kappa ^ n := by
  have h1 := AA_lim (n + 1)
  have h2 := AA_lim_succ n _ (AA_lim n)
  have hE := tendsto_nhds_unique h1 h2
  have hl1 : Real.log (1 / 2 : ℝ) = -Real.log 2 := by
    rw [one_div, Real.log_inv]
  have hl2 : Real.log (3 / 2 : ℝ) = Real.log 3 - Real.log 2 :=
    Real.log_div (by norm_num) (by norm_num)
  rw [hl1, hl2] at hE
  push_cast at hE
  have hk : kappa = (a + b) / 2 := rfl
  have hb : beta = b / 2 := rfl
  have hg : gamma = 3 * a / 2 := rfl
  rw [pow_succ] at hE
  rw [hk, hb, hg] at hE
  rw [hk, hg]
  linear_combination hE

theorem part6 : ∀ n : ℕ,
    VV n = gamma * PP n + (a * Real.log 3 / 2) * ((n : ℝ) * kappa ^ (n - 1)) := by
  intro n
  induction n with
  | zero => simp [VV, PP]
  | succ n ih =>
    rw [VV_succ, ih]
    show _ = gamma * (kappa * PP n + DD n 2 3) + _
    rcases n with _ | n
    · simp
      ring
    · simp only [Nat.add_sub_cancel]
      push_cast
      rw [pow_succ]
      ring

/-- The termwise form of `B_n - V_n`. -/
theorem BB_sub_VV (n : ℕ) :
    BB n - VV n = ∑ s ∈ Ico 1 (2 ^ n), lam n s ^ ((1 : ℝ) / 4) / 2 ^ n * UU (uu n s) := by
  unfold BB VV
  rw [Finset.mul_sum, ← sum_sub_distrib]
  refine sum_congr rfl (fun s hs => ?_)
  have hs1 : 1 ≤ s := (Finset.mem_Ico.mp hs).1
  have hpos : 0 < uu n s := uu_pos n s hs1
  have := hh_block n s 0
  rw [mul_zero, zero_add, Nat.cast_zero, zero_add] at this
  rw [this, theta_div]
  unfold LL
  field_simp
  ring

theorem part5 : ∀ n : ℕ, 0 ≤ BB n - VV n ∧ BB n - VV n ≤ kappa ^ n := by
  intro n
  have hQ : 0 < 2 ^ n := by positivity
  rw [BB_sub_VV]
  have hf : ∀ s, 0 ≤ lam n s ^ ((1 : ℝ) / 4) / 2 ^ n := fun s => by
    have := lam_pos n s; positivity
  constructor
  · apply sum_nonneg
    intro s hs
    have hs1 : 1 ≤ s := (Finset.mem_Ico.mp hs).1
    exact mul_nonneg (hf s) (UU_nonneg (uu_nonneg n s))
  · have hle : ∑ s ∈ Ico 1 (2 ^ n), lam n s ^ ((1 : ℝ) / 4) / 2 ^ n * UU (uu n s) ≤
        ∑ s ∈ Ico 1 (2 ^ n), lam n s ^ ((1 : ℝ) / 4) / 2 ^ n := by
      apply sum_le_sum
      intro s hs
      have hs1 : 1 ≤ s := (Finset.mem_Ico.mp hs).1
      have hs2 : s < 2 ^ n := (Finset.mem_Ico.mp hs).2
      have := UU_le_one (uu_nonneg n s) (uu_lt_one n s hs2).le
      calc _ ≤ lam n s ^ ((1 : ℝ) / 4) / 2 ^ n * 1 :=
            mul_le_mul_of_nonneg_left this (hf s)
        _ = _ := mul_one _
    have hI : ∑ s ∈ range (2 ^ n), lam n s ^ ((1 : ℝ) / 4) / 2 ^ n = kappa ^ n := by
      rw [← Finset.sum_div, sum_lam_rpow, kappa_pow_eq]
    rw [Finset.sum_range_eq_add_Ico _ hQ] at hI
    have h0 := hf 0
    linarith

/-! The regular part `R` and the original-integer pole `J` -/

/-- The bound `[(log q + 1) κ^n + n (γ/3) κ^{n-1} log 3] / q`. -/
noncomputable def Gb (n q : ℕ) : ℝ :=
  ((Real.log q + 1) * kappa ^ n + n * (gamma / 3) * kappa ^ (n - 1) * Real.log 3) / q

theorem Gb_step (n q : ℕ) (hq : 0 < q) : beta * Gb n q + gamma * Gb n (3 * q) = Gb (n + 1) q := by
  have hqr : (0 : ℝ) < q := by exact_mod_cast hq
  have hlog : Real.log ((3 * q : ℕ) : ℝ) = Real.log 3 + Real.log q := by
    push_cast; rw [Real.log_mul (by norm_num) hqr.ne']
  unfold Gb
  rw [hlog]
  push_cast
  have hk : kappa = beta + gamma / 3 := kappa_eq
  rcases n with _ | n
  · simp only [Nat.cast_zero, zero_mul, add_zero, pow_zero, mul_one, zero_add]
    rw [hk]
    field_simp
    ring
  · simp only [Nat.add_sub_cancel, Nat.cast_add, Nat.cast_one]
    rw [pow_succ, hk]
    field_simp
    ring

theorem Rfun_bounds (q r : ℕ) (hq : 0 < q) (hr : r < q) :
    0 ≤ Rfun (r, q) ∧ Rfun (r, q) ≤ Gb 0 q := by
  have hqr : (0 : ℝ) < q := by exact_mod_cast hq
  have hu0 : 0 ≤ (r : ℝ) / q := by positivity
  have hu1 : (r : ℝ) / q ≤ 1 := by
    rw [div_le_one hqr]; exact_mod_cast hr.le
  have hlog : 0 ≤ Real.log q := Real.log_nonneg (by exact_mod_cast hq)
  have h1 := UU_nonneg hu0
  have h2 := UU_le_one hu0 hu1
  unfold Rfun Gb
  simp only
  constructor
  · positivity
  · simp only [pow_zero, Nat.cast_zero, zero_mul, add_zero, mul_one]
    apply div_le_div_of_nonneg_right _ hqr.le
    linarith

theorem Rfun_iter_bounds (n : ℕ) : ∀ q r : ℕ, q % 2 = 1 → r < q →
    0 ≤ Kop^[n] Rfun (r, q) ∧ Kop^[n] Rfun (r, q) ≤ Gb n q := by
  induction n with
  | zero =>
    intro q r hq hr
    exact Rfun_bounds q r (by omega) hr
  | succ n ih =>
    intro q r hq hr
    have hq0 : 0 < q := by omega
    have hE : 0 ≤ Kop^[n] Rfun (stE (r, q)) ∧ Kop^[n] Rfun (stE (r, q)) ≤ Gb n q :=
      ih q _ hq (stE_lt q r hq0)
    have hO : 0 ≤ Kop^[n] Rfun (stO (r, q)) ∧ Kop^[n] Rfun (stO (r, q)) ≤ Gb n (3 * q) :=
      ih (3 * q) _ (by omega) (stO_lt q r hq0)
    have hb : 0 ≤ beta := by unfold beta b; positivity
    have hg : 0 ≤ gamma := by unfold gamma a; positivity
    have hK : Kop^[n + 1] Rfun (r, q) =
        beta * Kop^[n] Rfun (stE (r, q)) + gamma * Kop^[n] Rfun (stO (r, q)) := by
      rw [Function.iterate_succ_apply']; rfl
    rw [hK]
    constructor
    · exact add_nonneg (mul_nonneg hb hE.1) (mul_nonneg hg hO.1)
    · rw [← Gb_step n q hq0]
      exact add_le_add (mul_le_mul_of_nonneg_left hE.2 hb) (mul_le_mul_of_nonneg_left hO.2 hg)

theorem part7 : ∀ n j r : ℕ, 1 ≤ j → 1 ≤ r → r < 3 ^ j →
    0 ≤ Kop^[n] Rfun (r, 3 ^ j) ∧
    Kop^[n] Rfun (r, 3 ^ j) ≤
      ((Real.log ((3 : ℝ) ^ j) + 1) * kappa ^ n +
        n * (gamma / 3) * kappa ^ (n - 1) * Real.log 3) / (3 : ℝ) ^ j := by
  intro n j r _ _ hr
  have := Rfun_iter_bounds n (3 ^ j) r (odd_three_pow j) hr
  unfold Gb at this
  push_cast at this
  exact this

/-! The pole `J` as a source sum -/

/-- The sum of `h_n(m)` over `m < q 2^n` with `m ≡ r (q)`. -/
noncomputable def Phi (n q r : ℕ) : ℝ :=
  ∑ m ∈ range (q * 2 ^ n), if m % q = r then hh n m else 0

theorem Phi_succ (n q r : ℕ) (hq : q % 2 = 1) (hr : r < q) :
    Phi (n + 1) q r = beta * Phi n q ((r * ((q + 1) / 2)) % q) +
      gamma * Phi n (3 * q) (((3 * r + 1) * ((3 * q + 1) / 2)) % (3 * q)) := by
  unfold Phi
  rw [show q * 2 ^ (n + 1) = 2 * (q * 2 ^ n) by ring, sum_range_split,
    show (2 * (q * 2 ^ n) + 1) / 2 = q * 2 ^ n by omega,
    show 2 * (q * 2 ^ n) / 2 = q * 2 ^ n by omega]
  congr 1
  · rw [Finset.mul_sum]
    refine sum_congr rfl (fun i _ => ?_)
    rw [hh_succ_even]
    by_cases h : 2 * i % q = r
    · rw [ite_yes h, ite_yes ((stE_iff q r hq hr i).mp h)]
    · rw [ite_no h, ite_no (fun h' => h ((stE_iff q r hq hr i).mpr h'))]
      ring
  · set O := ((3 * r + 1) * ((3 * q + 1) / 2)) % (3 * q) with hO
    set I := q * 2 ^ n with hI
    have hstep : ∀ i, (if (2 * i + 1) % q = r then hh (n + 1) (2 * i + 1) else 0) =
        gamma * (if (3 * i + 2) % (3 * q) = O then hh n (3 * i + 2) else 0) := by
      intro i
      rw [hh_succ_odd]
      by_cases h : (2 * i + 1) % q = r
      · rw [ite_yes h, ite_yes ((stO_iff q r hq hr i).mp h)]
      · rw [ite_no h, ite_no (fun h' => h ((stO_iff q r hq hr i).mpr h'))]
        ring
    simp only [hstep]
    rw [← Finset.mul_sum]
    congr 1
    rw [sum_range_three (fun k => if k % (3 * q) = O then hh n k else 0)]
    rw [show 3 * q * 2 ^ n = 3 * I by rw [hI]; ring]
    refine sum_congr rfl (fun k _ => ?_)
    by_cases h : k % (3 * q) = O
    · have h3 : k % 3 = 2 := by
        have : k % 3 = (k % (3 * q)) % 3 := (Nat.mod_mod_of_dvd _ (dvd_mul_right 3 q)).symm
        rw [this, h, hO]; exact stO_mod3 q r hq
      rw [ite_yes h3]
    · simp [h]

theorem J_iter (n : ℕ) : ∀ q r : ℕ, q % 2 = 1 → r < q →
    Kop^[n] Jfun (r, q) = Phi n q r := by
  induction n with
  | zero =>
    intro q r hq hr
    unfold Phi
    simp only [Function.iterate_zero, id, pow_zero, mul_one]
    have : ∀ m ∈ range q, (if m % q = r then hh 0 m else 0) = if m = r then 1 / (r : ℝ) else 0 := by
      intro m hm
      have hm' : m < q := by simpa using hm
      rw [Nat.mod_eq_of_lt hm', hh_zero_level]
      by_cases h : m = r
      · subst h; simp
      · simp [h]
    rw [sum_congr rfl this, Finset.sum_ite_eq' (range q) r]
    simp [hr, Jfun]
  | succ n ih =>
    intro q r hq hr
    have hq0 : 0 < q := by omega
    have hE : Kop^[n] Jfun (stE (r, q)) = Phi n q (stE (r, q)).1 := ih q _ hq (stE_lt q r hq0)
    have hO : Kop^[n] Jfun (stO (r, q)) = Phi n (3 * q) (stO (r, q)).1 :=
      ih (3 * q) _ (by omega) (stO_lt q r hq0)
    have hK : Kop^[n + 1] Jfun (r, q) =
        beta * Kop^[n] Jfun (stE (r, q)) + gamma * Kop^[n] Jfun (stO (r, q)) := by
      rw [Function.iterate_succ_apply']; rfl
    rw [hK, hE, hO, Phi_succ n q r hq hr]
    rfl

theorem part8 : ∀ n : ℕ, Kop^[n] Jfun (2, 3) =
    ∑ m ∈ (Ico 1 (3 * 2 ^ n)).filter (fun m => m % 3 = 2), hh n m := by
  intro n
  rw [J_iter n 3 2 (by norm_num) (by norm_num)]
  unfold Phi
  rw [Finset.sum_filter, Finset.range_eq_Ico,
    Finset.sum_eq_sum_Ico_succ_bot (by positivity)]
  simp

/-! The higher-pole supersolution -/

theorem a_pos : 0 < a := by unfold a; positivity

theorem b_pos : 0 < b := by unfold b; positivity

theorem b_le : b ≤ 6 / 7 := by
  have h4 : b ^ 4 = 1 / 2 := by
    unfold b
    rw [← Real.rpow_natCast, ← Real.rpow_mul (by norm_num)]
    norm_num
  by_contra h
  replace h := not_le.mp h
  have : (6 / 7 : ℝ) ^ 4 < b ^ 4 := pow_lt_pow_left₀ h (by norm_num) (by norm_num)
  rw [h4] at this
  norm_num at this

theorem beta_rpow : beta = (2 : ℝ) ^ (-(5 : ℝ) / 4) := by
  unfold beta b
  rw [show -(5 : ℝ) / 4 = -(1 : ℝ) / 4 + (-1) by ring, Real.rpow_add (by norm_num),
    Real.rpow_neg_one]
  ring

theorem gamma_rpow : gamma = (2 / 3 : ℝ) ^ (-(5 : ℝ) / 4) := by
  have h1 : (2 / 3 : ℝ) = (3 / 2 : ℝ)⁻¹ := by norm_num
  rw [h1, Real.inv_rpow (by norm_num), show -(5 : ℝ) / 4 = -((5 : ℝ) / 4) by ring,
    Real.rpow_neg (by norm_num), inv_inv,
    show (5 : ℝ) / 4 = (1 : ℝ) / 4 + 1 by norm_num, Real.rpow_add (by norm_num),
    Real.rpow_one]
  unfold gamma a
  ring

theorem F1 (x : ℝ) (hx : 0 < x) : beta * (x / 2) ^ (-(5 : ℝ) / 4) = x ^ (-(5 : ℝ) / 4) := by
  rw [beta_rpow, ← Real.mul_rpow (by norm_num) (by positivity)]
  congr 1; ring

theorem F2 (y : ℝ) (hy : 0 < y) : gamma * (y / 2) ^ (-(5 : ℝ) / 4) = (y / 3) ^ (-(5 : ℝ) / 4) := by
  rw [gamma_rpow, ← Real.mul_rpow (by norm_num) (by positivity)]
  congr 1; ring

theorem F3 (q : ℝ) (hq : 0 < q) :
    beta * q ^ (-(5 : ℝ) / 4) + gamma * (3 * q) ^ (-(5 : ℝ) / 4) = b * q ^ (-(5 : ℝ) / 4) := by
  have : gamma * (3 * q) ^ (-(5 : ℝ) / 4) = beta * q ^ (-(5 : ℝ) / 4) := by
    rw [gamma_rpow, beta_rpow, ← Real.mul_rpow (by norm_num) (by positivity),
      ← Real.mul_rpow (by norm_num) hq.le]
    congr 1; ring
  rw [this]
  unfold beta; ring

theorem stE_val_even (q r i : ℕ) (hq : q % 2 = 1) (hr : r < q) (hi : r = 2 * i) :
    (stE (r, q)).1 = i := by
  have h := (stE_iff q r hq hr i).mp (by rw [hi] at hr ⊢; exact Nat.mod_eq_of_lt hr)
  show (r * ((q + 1) / 2)) % q = i
  rw [← h]
  exact Nat.mod_eq_of_lt (by omega)

theorem stE_val_odd (q r i : ℕ) (hq : q % 2 = 1) (hr : r < q) (hi : r = 2 * i + 1) :
    (stE (r, q)).1 = i + (q + 1) / 2 := by
  have h2 : (2 * (i + (q + 1) / 2)) % q = r := by
    rw [show 2 * (i + (q + 1) / 2) = (2 * i + 1) + q by omega, Nat.add_mod_right, hi.symm]
    exact Nat.mod_eq_of_lt hr
  have h := (stE_iff q r hq hr _).mp h2
  show (r * ((q + 1) / 2)) % q = _
  rw [← h]
  exact Nat.mod_eq_of_lt (by omega)

theorem stO_val_odd (q r i : ℕ) (hq : q % 2 = 1) (hr : r < q) (hi : r = 2 * i + 1) :
    (stO (r, q)).1 = 3 * i + 2 := by
  have h2 : (2 * i + 1) % q = r := by rw [← hi]; exact Nat.mod_eq_of_lt hr
  have h := (stO_iff q r hq hr i).mp h2
  show ((3 * r + 1) * ((3 * q + 1) / 2)) % (3 * q) = _
  rw [← h]
  exact Nat.mod_eq_of_lt (by omega)

theorem stO_val_even (q r i : ℕ) (hq : q % 2 = 1) (hr : r < q) (hi : r = 2 * i) :
    (stO (r, q)).1 = 3 * (i + (q - 1) / 2) + 2 := by
  have h2 : (2 * (i + (q - 1) / 2) + 1) % q = r := by
    rw [show 2 * (i + (q - 1) / 2) + 1 = 2 * i + q by omega, Nat.add_mod_right, ← hi]
    exact Nat.mod_eq_of_lt hr
  have h := (stO_iff q r hq hr _).mp h2
  show ((3 * r + 1) * ((3 * q + 1) / 2)) % (3 * q) = _
  rw [← h]
  exact Nat.mod_eq_of_lt (by omega)

theorem part9 : ∀ j r : ℕ, 1 ≤ j → 1 ≤ r → r < 3 ^ j → Kop Wfun (r, 3 ^ j) ≤ Wfun (r, 3 ^ j) := by
  intro j r _ hr1 hr
  have hq := odd_three_pow j
  generalize 3 ^ j = q at hq hr ⊢
  have hq0 : 0 < q := by omega
  have hqr : (0 : ℝ) < q := by exact_mod_cast hq0
  have hv : 0 < (q : ℝ) ^ (-(5 : ℝ) / 4) := Real.rpow_pos_of_pos hqr _
  have hF3 := F3 q hqr
  have hb := b_le
  unfold Kop Wfun
  simp only [stE_snd, stO_snd]
  push_cast
  have hsplit : beta * (((stE (r, q)).1 : ℝ) ^ (-(5 : ℝ) / 4) + 7 * (q : ℝ) ^ (-(5 : ℝ) / 4)) +
      gamma * (((stO (r, q)).1 : ℝ) ^ (-(5 : ℝ) / 4) + 7 * (3 * (q : ℝ)) ^ (-(5 : ℝ) / 4)) =
      (beta * ((stE (r, q)).1 : ℝ) ^ (-(5 : ℝ) / 4) + gamma * ((stO (r, q)).1 : ℝ) ^ (-(5 : ℝ) / 4))
        + 7 * (beta * (q : ℝ) ^ (-(5 : ℝ) / 4) + gamma * (3 * (q : ℝ)) ^ (-(5 : ℝ) / 4)) := by
    ring
  rw [hsplit, hF3]
  rcases Nat.even_or_odd' r with ⟨i, hi | hi⟩
  · -- r even
    have hE := stE_val_even q r i hq hr hi
    have hO := stO_val_even q r i hq hr hi
    have hrr : (r : ℝ) = 2 * i := by exact_mod_cast hi
    have hi1 : 0 < (i : ℝ) := by
      have : 0 < i := by omega
      exact_mod_cast this
    rw [hE, hO]
    have e1 : beta * ((i : ℕ) : ℝ) ^ (-(5 : ℝ) / 4) = (r : ℝ) ^ (-(5 : ℝ) / 4) := by
      have := F1 (r : ℝ) (by rw [hrr]; positivity)
      rw [show (r : ℝ) / 2 = i by rw [hrr]; ring] at this
      exact this
    have hOr : ((3 * (i + (q - 1) / 2) + 2 : ℕ) : ℝ) = (3 * r + 3 * q + 1) / 2 := by
      have : 2 * (3 * (i + (q - 1) / 2) + 2) = 3 * r + 3 * q + 1 := by omega
      have h' : (2 : ℝ) * ((3 * (i + (q - 1) / 2) + 2 : ℕ) : ℝ) = 3 * r + 3 * q + 1 := by
        exact_mod_cast this
      linarith
    have e2 : gamma * ((3 * (i + (q - 1) / 2) + 2 : ℕ) : ℝ) ^ (-(5 : ℝ) / 4) =
        ((3 * r + 3 * q + 1) / 3 : ℝ) ^ (-(5 : ℝ) / 4) := by
      rw [hOr]; exact F2 _ (by positivity)
    have e3 : ((3 * r + 3 * q + 1) / 3 : ℝ) ^ (-(5 : ℝ) / 4) ≤ (q : ℝ) ^ (-(5 : ℝ) / 4) := by
      apply Real.rpow_le_rpow_of_nonpos hqr _ (by norm_num)
      have : (0 : ℝ) ≤ r := by positivity
      linarith
    rw [e1, e2]
    nlinarith
  · -- r odd
    have hE := stE_val_odd q r i hq hr hi
    have hO := stO_val_odd q r i hq hr hi
    have hrr : (r : ℝ) = 2 * i + 1 := by exact_mod_cast hi
    rw [hE, hO]
    have hEr : (((i + (q + 1) / 2 : ℕ)) : ℝ) = ((r : ℝ) + q) / 2 := by
      have : 2 * (i + (q + 1) / 2) = r + q := by omega
      have h' : (2 : ℝ) * ((i + (q + 1) / 2 : ℕ) : ℝ) = r + q := by exact_mod_cast this
      linarith
    have e1 : beta * (((i + (q + 1) / 2 : ℕ)) : ℝ) ^ (-(5 : ℝ) / 4) =
        ((r : ℝ) + q) ^ (-(5 : ℝ) / 4) := by
      rw [hEr]; exact F1 _ (by positivity)
    have e1' : ((r : ℝ) + q) ^ (-(5 : ℝ) / 4) ≤ (q : ℝ) ^ (-(5 : ℝ) / 4) := by
      apply Real.rpow_le_rpow_of_nonpos hqr _ (by norm_num)
      have : (0 : ℝ) ≤ r := by positivity
      linarith
    have hOr : ((3 * i + 2 : ℕ) : ℝ) = (3 * (r : ℝ) + 1) / 2 := by
      have : 2 * (3 * i + 2) = 3 * r + 1 := by omega
      have h' : (2 : ℝ) * ((3 * i + 2 : ℕ) : ℝ) = 3 * r + 1 := by exact_mod_cast this
      linarith
    have hr0 : (0 : ℝ) < r := by exact_mod_cast hr1
    have e2 : gamma * ((3 * i + 2 : ℕ) : ℝ) ^ (-(5 : ℝ) / 4) =
        ((3 * (r : ℝ) + 1) / 3) ^ (-(5 : ℝ) / 4) := by
      rw [hOr]; exact F2 _ (by positivity)
    have e3 : ((3 * (r : ℝ) + 1) / 3) ^ (-(5 : ℝ) / 4) ≤ (r : ℝ) ^ (-(5 : ℝ) / 4) := by
      apply Real.rpow_le_rpow_of_nonpos hr0 _ (by norm_num)
      linarith
    rw [e1, e2]
    nlinarith

/-! Constants -/

theorem kappa_pos : 0 < kappa := by
  unfold kappa; have := a_pos; have := b_pos; positivity

theorem beta_lt_one : beta < 1 := by
  unfold beta; have := b_le; linarith

theorem beta_nonneg : 0 ≤ beta := by unfold beta; have := b_pos; positivity

theorem gamma_nonneg : 0 ≤ gamma := by unfold gamma; have := a_pos; positivity

theorem a_pow_four : a ^ 4 = 3 / 2 := by
  unfold a
  rw [← Real.rpow_natCast, ← Real.rpow_mul (by norm_num)]
  norm_num

theorem b_pow_four : b ^ 4 = 1 / 2 := by
  unfold b
  rw [← Real.rpow_natCast, ← Real.rpow_mul (by norm_num)]
  norm_num

theorem kappa_lt_one : kappa < 1 := by
  have ha := a_pos
  have hb := b_pos
  have h4 : a ^ 4 + b ^ 4 = 2 := by rw [a_pow_four, b_pow_four]; norm_num
  have hne : a ≠ b := by
    intro h
    have h1 := a_pow_four
    rw [h, b_pow_four] at h1
    norm_num at h1
  have hkey : 16 - (a + b) ^ 4 = (a - b) ^ 2 * (7 * a ^ 2 + 10 * a * b + 7 * b ^ 2) := by
    linear_combination (-8) * h4
  have hpos : 0 < (a - b) ^ 2 * (7 * a ^ 2 + 10 * a * b + 7 * b ^ 2) := by
    apply mul_pos
    · exact lt_of_le_of_ne (sq_nonneg _) (Ne.symm (pow_ne_zero 2 (sub_ne_zero.mpr hne)))
    · positivity
  by_contra h
  have h2 : 2 ≤ a + b := by unfold kappa at h; linarith
  have : (2 : ℝ) ^ 4 ≤ (a + b) ^ 4 := pow_le_pow_left₀ (by norm_num) h2 4
  nlinarith

theorem kappa_pow_le_one (n : ℕ) : kappa ^ n ≤ 1 :=
  pow_le_one₀ kappa_pos.le kappa_lt_one.le

theorem n_kappa_bdd : ∃ C : ℝ, ∀ n : ℕ, (n : ℝ) * kappa ^ (n - 1) ≤ C := by
  have h := tendsto_self_mul_const_pow_of_lt_one kappa_pos.le kappa_lt_one
  have h2 : Tendsto (fun n : ℕ => ((n + 1 : ℕ) : ℝ) * kappa ^ (n + 1 - 1)) atTop (𝓝 0) := by
    have h3 := (h.add (tendsto_pow_atTop_nhds_zero_of_lt_one kappa_pos.le kappa_lt_one))
    rw [add_zero] at h3
    refine h3.congr (fun n => ?_)
    simp only [Nat.add_sub_cancel]
    push_cast
    ring
  have h4 : Tendsto (fun n : ℕ => (n : ℝ) * kappa ^ (n - 1)) atTop (𝓝 0) :=
    (tendsto_add_atTop_iff_nat 1).mp h2
  obtain ⟨C, hC⟩ := h4.bddAbove_range
  exact ⟨C, fun n => hC ⟨n, rfl⟩⟩

theorem BB_bdd (hbdd : BddAbove (Set.range fun n => Kop^[n] (fun s => DD 0 s.1 s.2) (2, 3))) :
    ∃ Bm : ℝ, ∀ n, BB n ≤ Bm := by
  obtain ⟨S, hS⟩ := hbdd
  have hw : ∀ n, Kop^[n] (fun s => DD 0 s.1 s.2) (2, 3) ≤ max S 0 :=
    fun n => (hS ⟨n, rfl⟩).trans (le_max_left _ _)
  have hb1 : 0 < 1 - beta := by have := beta_lt_one; linarith
  set Pm := max S 0 / (1 - beta) with hPm
  have hPm0 : 0 ≤ Pm := div_nonneg (le_max_right _ _) hb1.le
  have hP : ∀ n, PP n ≤ Pm := by
    intro n
    induction n with
    | zero => simp [PP, hPm0]
    | succ n ih =>
      rw [part3]
      have h1 : beta * PP n ≤ beta * Pm := mul_le_mul_of_nonneg_left ih beta_nonneg
      have h2 : beta * Pm + max S 0 = Pm := by
        rw [hPm]; field_simp; ring
      linarith [hw n]
  obtain ⟨C, hC⟩ := n_kappa_bdd
  have hlog : 0 < Real.log 3 := Real.log_pos (by norm_num)
  have hcoef : 0 ≤ a * Real.log 3 / 2 := by have := a_pos; positivity
  refine ⟨gamma * Pm + a * Real.log 3 / 2 * C + 1, fun n => ?_⟩
  have h1 := (part5 n).2
  have h2 := part6 n
  have h3 : gamma * PP n ≤ gamma * Pm := mul_le_mul_of_nonneg_left (hP n) gamma_nonneg
  have h4 : a * Real.log 3 / 2 * ((n : ℝ) * kappa ^ (n - 1)) ≤ a * Real.log 3 / 2 * C :=
    mul_le_mul_of_nonneg_left (hC n) hcoef
  have h5 := kappa_pow_le_one n
  linarith

/-! The positive orbit: `θ` and the carry -/

theorem oddCount_succ_last (n m : ℕ) :
    oddCount (n + 1) m = oddCount n m + (if collatzT^[n] m % 2 = 1 then 1 else 0) := by
  unfold oddCount
  rw [Finset.card_filter, Finset.card_filter, sum_range_succ]

theorem theta_succ_last (n m : ℕ) (hm : 1 ≤ m) :
    theta (n + 1) m =
      theta n m * (if collatzT^[n] m % 2 = 1 then 1 + 1 / (3 * (collatzT^[n] m : ℝ)) else 1) := by
  have hx : (0 : ℝ) < (collatzT^[n] m : ℝ) := by exact_mod_cast iterT_pos hm n
  have hl := lam_pos n m
  unfold theta
  have hlam : lam (n + 1) m = lam n m * (if collatzT^[n] m % 2 = 1 then 3 / 2 else 1 / 2) := by
    unfold lam
    rw [oddCount_succ_last]
    split_ifs <;> simp [pow_succ] <;> field_simp
  rw [hlam, Function.iterate_succ_apply']
  by_cases h : collatzT^[n] m % 2 = 1
  · rw [ite_yes h, ite_yes h, collatzT_of_odd h]
    have : 2 * ((3 * collatzT^[n] m + 1) / 2) = 3 * collatzT^[n] m + 1 := by omega
    have h' : (2 : ℝ) * (((3 * collatzT^[n] m + 1) / 2 : ℕ) : ℝ) = 3 * (collatzT^[n] m : ℝ) + 1 := by
      exact_mod_cast this
    have : (((3 * collatzT^[n] m + 1) / 2 : ℕ) : ℝ) = (3 * (collatzT^[n] m : ℝ) + 1) / 2 := by
      linarith
    rw [this]
    field_simp
  · rw [ite_no h, ite_no h, collatzT_of_even (by omega)]
    have : 2 * (collatzT^[n] m / 2) = collatzT^[n] m := by omega
    have h' : (2 : ℝ) * ((collatzT^[n] m / 2 : ℕ) : ℝ) = (collatzT^[n] m : ℝ) := by
      exact_mod_cast this
    have : ((collatzT^[n] m / 2 : ℕ) : ℝ) = (collatzT^[n] m : ℝ) / 2 := by linarith
    rw [this]
    field_simp

theorem theta_pos (n m : ℕ) (hm : 1 ≤ m) : 0 < theta n m := by
  unfold theta
  have hx : (0 : ℝ) < (collatzT^[n] m : ℝ) := by exact_mod_cast iterT_pos hm n
  have := lam_pos n m
  positivity

theorem log_theta (n m : ℕ) (hm : 1 ≤ m) :
    Real.log (theta n m) =
      Real.log m + Collatz.L6000.prefixCarry n (fun i => collatzT^[i] m) := by
  induction n with
  | zero =>
    simp [theta, lam, oddCount_zero, Collatz.L6000.prefixCarry]
  | succ n ih =>
    have hx : (0 : ℝ) < (collatzT^[n] m : ℝ) := by exact_mod_cast iterT_pos hm n
    have hf : 0 < (if collatzT^[n] m % 2 = 1 then 1 + 1 / (3 * (collatzT^[n] m : ℝ)) else 1 : ℝ) := by
      split_ifs
      · positivity
      · norm_num
    have hcarry : Collatz.L6000.prefixCarry (n + 1) (fun i => collatzT^[i] m) =
        Collatz.L6000.prefixCarry n (fun i => collatzT^[i] m) +
          (if collatzT^[n] m % 2 = 1 then Real.log (1 + 1 / (3 * (collatzT^[n] m : ℝ))) else 0) := by
      unfold Collatz.L6000.prefixCarry
      rw [Finset.sum_filter, Finset.sum_filter, sum_range_succ]
    rw [theta_succ_last n m hm, Real.log_mul (theta_pos n m hm).ne' hf.ne', ih, hcarry]
    split_ifs
    · ring
    · simp

theorem distinct_aux (m : ℕ) (hdiv : Tendsto (fun k => collatzT^[k] m) atTop atTop)
    (i j : ℕ) (hij : i < j) (h : collatzT^[i] m = collatzT^[j] m) : False := by
  have hper : ∀ t, collatzT^[i + t * (j - i)] m = collatzT^[i] m := by
    intro t
    induction t with
    | zero => simp
    | succ t ih =>
      have : i + (t + 1) * (j - i) = (j - i) + (i + t * (j - i)) := by
        have : (t + 1) * (j - i) = t * (j - i) + (j - i) := by ring
        omega
      rw [this, Function.iterate_add_apply, ih, ← Function.iterate_add_apply,
        show j - i + i = j by omega, ← h]
  obtain ⟨N, hN⟩ := eventually_atTop.mp (hdiv.eventually (eventually_gt_atTop (collatzT^[i] m)))
  have h1 := hN (i + N * (j - i)) (by nlinarith [Nat.sub_pos_of_lt hij])
  rw [hper] at h1
  exact lt_irrefl _ h1

theorem distinct_of_div (m : ℕ) (hm : 1 ≤ m) (hdiv : Tendsto (fun k => collatzT^[k] m) atTop atTop) (L : ℕ) :
    Collatz.L6000.IsDistinctPrefix L (fun i => collatzT^[i] m) := by
  refine ⟨fun i _ => iterT_pos hm i, ?_, fun i _ => Function.iterate_succ_apply' collatzT i m⟩
  intro i _ j _ h
  rcases lt_trichotomy i j with hij | hij | hij
  · exact (distinct_aux m hdiv i j hij h).elim
  · exact hij
  · exact (distinct_aux m hdiv j i hij h.symm).elim

theorem hh_ge_of_lam (n m : ℕ) (Y Z : ℝ) (_hY : 0 < Y) (hZ : 0 < Z)
    (hth : theta n m ≤ Y) (hθ : 0 < theta n m) (hlam : Z ^ 4 ≤ lam n m) :
    Z / Y ≤ hh n m := by
  unfold hh
  have h1 : Z ≤ lam n m ^ ((1 : ℝ) / 4) := by
    have h2 : (Z ^ 4) ^ ((1 : ℝ) / 4) = Z := by
      rw [← Real.rpow_natCast, ← Real.rpow_mul hZ.le]
      norm_num
    calc Z = (Z ^ 4) ^ ((1 : ℝ) / 4) := h2.symm
      _ ≤ lam n m ^ ((1 : ℝ) / 4) := Real.rpow_le_rpow (by positivity) hlam (by norm_num)
  calc Z / Y ≤ Z / theta n m := div_le_div_of_nonneg_left hZ.le hθ hth
    _ ≤ lam n m ^ ((1 : ℝ) / 4) / theta n m := div_le_div_of_nonneg_right h1 hθ.le

theorem part10 : Collatz.L6000.statement →
    BddAbove (Set.range fun n => Kop^[n] (fun s => DD 0 s.1 s.2) (2, 3)) →
    Collatz.L529.statement := by
  intro hL hbdd m hm hdiv
  obtain ⟨Bm, hBm⟩ := BB_bdd hbdd
  have hcarry := hL.2.2
  set C0 := Collatz.L6000.reciprocalConst / 3 with hC0
  set Y : ℝ := m * Real.exp C0 with hY
  have hmr : (0 : ℝ) < m := by exact_mod_cast hm
  have hYpos : 0 < Y := by positivity
  -- the bound on theta
  have hth : ∀ n, theta n m ≤ Y := by
    intro n
    have hc := hcarry n (fun i => collatzT^[i] m) (distinct_of_div m hm hdiv n) 1 le_rfl
      (fun i _ => by exact_mod_cast iterT_pos hm i)
    rw [Real.one_rpow, mul_one] at hc
    have hl := log_theta n m hm
    rw [← Real.log_le_log_iff (theta_pos n m hm) hYpos, hY, Real.log_mul hmr.ne' (Real.exp_pos _).ne',
      Real.log_exp, hl]
    linarith
  have hBm0 : 0 ≤ Bm := by
    have := hBm 0
    have h0 : 0 ≤ BB 0 := by simp [BB]
    linarith
  set Z : ℝ := (Bm + 1) * Y with hZ
  have hZpos : 0 < Z := by positivity
  set X0 : ℝ := Y * Z ^ 4 with hX0
  have hev := (hdiv.eventually (eventually_ge_atTop ⌈X0⌉₊)).and (eventually_ge_atTop m)
  obtain ⟨n, hn1, hn2⟩ := hev.exists
  have hxn : X0 ≤ (collatzT^[n] m : ℝ) := by
    calc X0 ≤ (⌈X0⌉₊ : ℝ) := Nat.le_ceil _
      _ ≤ _ := by exact_mod_cast hn1
  have hθ := theta_pos n m hm
  have hx : (0 : ℝ) < (collatzT^[n] m : ℝ) := by exact_mod_cast iterT_pos hm n
  have hlamx : lam n m = (collatzT^[n] m : ℝ) / theta n m := by
    unfold theta
    have := lam_pos n m
    field_simp
  have hlam : Z ^ 4 ≤ lam n m := by
    rw [hlamx, le_div_iff₀ hθ]
    calc Z ^ 4 * theta n m ≤ Z ^ 4 * Y := mul_le_mul_of_nonneg_left (hth n) (by positivity)
      _ = X0 := by rw [hX0]; ring
      _ ≤ _ := hxn
  have hh1 := hh_ge_of_lam n m Y Z hYpos hZpos (hth n) hθ hlam
  have hZY : Z / Y = Bm + 1 := by rw [hZ]; field_simp
  have hmem : m ∈ Ico 1 (2 ^ n) := by
    rw [Finset.mem_Ico]
    exact ⟨hm, lt_of_lt_of_le (Nat.lt_two_pow_self) (Nat.pow_le_pow_right (by norm_num) hn2)⟩
  have hsingle : hh n m ≤ BB n :=
    Finset.single_le_sum (f := fun m => hh n m) (fun i _ => hh_nonneg n i) hmem
  have := hBm n
  linarith

/-- The claim: every part of the statement. -/
theorem claim : statement :=
  ⟨part1, part2, part3, part4, part5, part6, part7, part8, part9, part10⟩

end Collatz.L7778
