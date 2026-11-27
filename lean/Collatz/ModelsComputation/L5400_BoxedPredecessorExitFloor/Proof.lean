/-
Collatz/ModelsComputation/L5400_BoxedPredecessorExitFloor/Proof.lean -- proof of
claim L5400.

Wiki claim: wiki/theory/models_computation/moving_scale_hubs/L5400_boxed_predecessor_exit_floor
(see Statement.lean for the statement transcription; the card's _proof.md page
carries the prose proof this module renders).

Proof route:

* Step A (`exists_seed`): the designated children of claim L40 give a fertile
  odd non-cycle `u` with `3u + 1 = 2^e b`, `e ≤ 6`, by the argument of claim
  L52's `exists_seed` (kept here with the exponent bound), so the path
  `u, 2^e b, ..., b` has maximum at most `64 b` (`boxPath_seed`).
* The boxed floor (`part1`): Lemma H4 of claim L149 (`L149.lemmaH`) at the
  seed with `r = x/u` bounds the box set `L52.boxSet u x`; boxed `C`-paths
  compose (`boxPath_trans`), and a boxed `C`-path to a target not `1 (mod 3)`
  is followed by the `T`-orbit, which only skips the vertices `3m + 1`
  (`T_path_of_C_path`, `mem_boxedStarts_of_boxPath`); the constant is the
  certificate `L149.cert_large`.
* The exit floor (`part2`): every boxed start below `A - 1` reaches `b` and
  then shares the first exit of `b`.
* The root (`part3`): an unbounded orbit has an odd step (`exists_odd_step`),
  and the point after it is `2 (mod 3)`.
* Halving rays (`ray_data`, `Phi_le_mul_R`): an exit fibre point lies on the
  halving ray of its odd part, in the same fibre, with at most
  `1 + log_2 (A - 1)` points per ray.
* The implications (`no_upper_bound`, `part4`, `part5`): the exit floor at a
  fixed root, with `eventually_lt` (a power beats `(1 + log_2 A) C A^rho` for
  `rho < theta`), contradicts the upper bound on cofinally many heights.
-/
import Collatz.ModelsComputation.L5400_BoxedPredecessorExitFloor.Statement
import Collatz.G2Divergence.L149_KlLadderRung4.Proof
import Mathlib.Analysis.SpecialFunctions.Pow.Asymptotics
import Mathlib.Analysis.SpecialFunctions.Log.Base

namespace Collatz.L5400

/-- The seed `u` of Step A with its exact branch node `3u + 1 = 2^e b`, `e ≤ 6`. -/
theorem exists_seed {b : ℕ} (hb3 : b % 3 ≠ 0) :
    ∃ u e : ℕ, L52.Fertile u ∧ e ≤ 6 ∧ 3 * u + 1 = 2 ^ e * b := by
  obtain ⟨h1, h1c, h1o, h1lt⟩ := L40.child_spec hb3 (Or.inl rfl)
  obtain ⟨h2, h2c, h2o, h2lt⟩ := L40.child_spec hb3 (Or.inr rfl)
  have r1 := L40.child_reaches hb3 (Or.inl rfl)
  have r2 := L40.child_reaches hb3 (Or.inr rfl)
  have e1 := L40.childExp_spec hb3 (Or.inl rfl)
  have e2 := L40.childExp_spec hb3 (Or.inr rfl)
  by_cases c1 : L52.OnCycle (L40.child b 1)
  · by_cases c2 : L52.OnCycle (L40.child b 2)
    · exact (L52.not_both_in_orbit h1o h2o h1 h2 (by omega) (c1.mem_orbit r1)
        (c2.mem_orbit r2)).elim
    · exact ⟨L40.child b 2, _, ⟨h2o, by omega, c2⟩, e2.2.1, h2⟩
  · exact ⟨L40.child b 1, _, ⟨h1o, by omega, c1⟩, e1.2.1, h1⟩


/-! The box path (Section 1) -/

/-- Boxed `C`-paths compose. -/
theorem boxPath_trans {x : ℝ} {n v w : ℕ} (h1 : L52.BoxPath x n v) (h2 : L52.BoxPath x v w) :
    L52.BoxPath x n w := by
  obtain ⟨k, hk, hX⟩ := h1
  obtain ⟨l, hl, hY⟩ := h2
  refine ⟨l + k, by rw [Function.iterate_add_apply, hk, hl], fun j hj => ?_⟩
  by_cases hjk : j ≤ k
  · exact hX j hjk
  · obtain ⟨i, rfl⟩ : ∃ i, j = k + i := ⟨j - k, by omega⟩
    have := hY i (by omega)
    rwa [add_comm k i, Function.iterate_add_apply, hk]

/-- The path `u, 2^e b, 2^(e-1) b, ..., b` has maximum at most `64 b`. -/
theorem boxPath_seed {x : ℝ} {u e b : ℕ} (hu : u % 2 = 1) (he : e ≤ 6)
    (h : 3 * u + 1 = 2 ^ e * b) (hx : 64 * (b : ℝ) ≤ x) : L52.BoxPath x u b := by
  have h64 : 2 ^ e * b ≤ 64 * b :=
    Nat.mul_le_mul_right b
      (calc 2 ^ e ≤ 2 ^ 6 := Nat.pow_le_pow_right (by norm_num) he
        _ = 64 := by norm_num)
  refine ⟨e + 1, by simpa using L52.iterate_kid_add hu h 0, fun j hj => ?_⟩
  have key : ∀ v : ℕ, v ≤ 64 * b → (v : ℝ) ≤ x := fun v hv =>
    (by exact_mod_cast hv : (v : ℝ) ≤ 64 * (b : ℝ)).trans hx
  rcases j with _ | i
  · exact key _ (by simpa using (by omega : u ≤ 64 * b))
  · have hi : i ≤ e := by omega
    refine key _ ?_
    rw [Function.iterate_succ_apply, collatzC_of_odd hu, h]
    have : 2 ^ e * b = 2 ^ i * (2 ^ (e - i) * b) := by
      rw [← mul_assoc, ← pow_add, Nat.add_sub_cancel' hi]
    rw [this, L40.iterate_two_pow_mul]
    exact (Nat.mul_le_mul_right b (Nat.pow_le_pow_right (by norm_num) (Nat.sub_le e i))).trans
      h64

/-- A boxed `C`-path to a target not `1 (mod 3)` is followed by the `T`-orbit, which only
skips the vertices `3m + 1 ≡ 1 (mod 3)`. -/
theorem T_path_of_C_path {x : ℝ} :
    ∀ (k n m : ℕ), collatzC^[k] n = m → m % 3 ≠ 1 →
      (∀ j ≤ k, ((collatzC^[j] n : ℕ) : ℝ) ≤ x) →
      ∃ k' : ℕ, collatzT^[k'] n = m ∧ ∀ j ≤ k', ((collatzT^[j] n : ℕ) : ℝ) ≤ x := by
  intro k
  induction k using Nat.strong_induction_on with
  | _ k ih =>
  intro n m hk hm hX
  rcases k with _ | k
  · refine ⟨0, hk, fun j hj => ?_⟩
    obtain rfl : j = 0 := by omega
    simpa using hX 0 le_rfl
  · by_cases hev : n % 2 = 0
    · have hC : collatzC n = collatzT n := by rw [collatzC_of_even hev, collatzT_of_even hev]
      have hmov : ∀ j, collatzC^[j + 1] n = collatzC^[j] (collatzT n) := fun j => by
        rw [Function.iterate_succ_apply, hC]
      obtain ⟨k', hk'T, hX'⟩ := ih k (by omega) (collatzT n) m (by rw [← hmov]; exact hk) hm
        (fun j hj => by rw [← hmov]; exact hX (j + 1) (by omega))
      refine ⟨k' + 1, by rw [Function.iterate_succ_apply]; exact hk'T, fun j hj => ?_⟩
      rcases j with _ | j
      · simpa using hX 0 (Nat.zero_le _)
      · rw [Function.iterate_succ_apply]
        exact hX' j (by omega)
    · have hodd : n % 2 = 1 := by omega
      rcases k with _ | k
      · exfalso
        rw [Function.iterate_one, collatzC_of_odd hodd] at hk
        omega
      · have h2 : collatzC (collatzC n) = collatzT n := by
          rw [collatzC_of_odd hodd, collatzC_of_even (by omega), collatzT_of_odd hodd]
        have hmov : ∀ j, collatzC^[j + 2] n = collatzC^[j] (collatzT n) := fun j => by
          rw [Function.iterate_succ_apply, Function.iterate_succ_apply, h2]
        obtain ⟨k', hk'T, hX'⟩ := ih k (by omega) (collatzT n) m (by rw [← hmov]; exact hk) hm
          (fun j hj => by rw [← hmov]; exact hX (j + 2) (by omega))
        refine ⟨k' + 1, by rw [Function.iterate_succ_apply]; exact hk'T, fun j hj => ?_⟩
        rcases j with _ | j
        · simpa using hX 0 (Nat.zero_le _)
        · rw [Function.iterate_succ_apply]
          exact hX' j (by omega)

/-- A boxed `C`-path from `n ≥ 1` to a target `≡ 2 (mod 3)` puts `n` among the boxed starts. -/
theorem mem_boxedStarts_of_boxPath {b : ℕ} (hb : b % 3 = 2) {x : ℝ} {n : ℕ} (h1 : 1 ≤ n)
    (h : L52.BoxPath x n b) : n ∈ boxedStarts b x := by
  obtain ⟨k, hk, hX⟩ := h
  obtain ⟨k', hk', hX'⟩ := T_path_of_C_path k n b hk (by omega) hX
  exact ⟨h1, by simpa using hX' 0 (Nat.zero_le _), k', hk', hX'⟩

/-- The boxed starts form a finite set. -/
theorem boxedStarts_finite (b : ℕ) (x : ℝ) : (boxedStarts b x).Finite :=
  (Set.finite_Iic ⌊x⌋₊).subset fun _ hn => Nat.le_floor hn.2.1

/-! The boxed floor (Section 2) -/

/-- The first sentence: `K_b(x) ≥ c (x/b)^theta` for `b ≡ 2 (mod 3)`, `x ≥ 64 b`. -/
theorem part1 : ∀ b : ℕ, b % 3 = 2 → ∀ x : ℝ, 64 * (b : ℝ) ≤ x →
    (236623599 / 222935164968095780060 : ℝ) * (x / b) ^ ((41 : ℝ) / 64) ≤ (K b x : ℝ) := by
  intro b hb x hx
  have hb3 : b % 3 ≠ 0 := by omega
  have hb1 : 1 ≤ b := by omega
  have hbR : (0 : ℝ) < b := by exact_mod_cast hb1
  have hexp : (0 : ℝ) ≤ 41 / 64 := by norm_num
  have hc0 : (0 : ℝ) ≤ 236623599 / 222935164968095780060 := by norm_num
  obtain ⟨u, e, hu, he, hue⟩ := exists_seed hb3
  have hu1 : 1 ≤ u := by have := hu.1; omega
  have huR : (0 : ℝ) < u := by exact_mod_cast hu1
  have hult : 3 * u < 64 * b := by
    have : 2 ^ e * b ≤ 64 * b :=
      Nat.mul_le_mul_right b
        (calc 2 ^ e ≤ 2 ^ 6 := Nat.pow_le_pow_right (by norm_num) he
          _ = 64 := by norm_num)
    omega
  have hultR : (3 : ℝ) * u < 64 * b := by exact_mod_cast hult
  have hxm0 : 0 ≤ x / b := div_nonneg (by linarith) hbR.le
  have hux : (u : ℝ) ≤ x := by linarith
  have hr1 : 1 ≤ x / u := by rw [le_div_iff₀ huR]; linarith
  have hH := L149.lemmaH hu hr1
  rw [L149.Bound, div_mul_cancel₀ x huR.ne'] at hH
  have hseed : L52.BoxPath x u b := boxPath_seed hu.1 he hue hx
  have hcount : (L52.boxSet u x).card ≤ K b x := by
    unfold K
    rw [← Set.ncard_coe_finset]
    refine Set.ncard_le_ncard (fun n hn => ?_) (boxedStarts_finite b x)
    rw [Finset.mem_coe, L52.mem_boxSet] at hn
    exact mem_boxedStarts_of_boxPath hb hn.1 (boxPath_trans hn.2 hseed)
  have hcountR : ((L52.boxSet u x).card : ℝ) ≤ K b x := by exact_mod_cast hcount
  have hr0 : 0 ≤ (x / u) ^ ((41 : ℝ) / 64) := Real.rpow_nonneg (by linarith) _
  have hcv := L149.one_le_cv hu.2.1
  have hmain : (x / u) ^ ((41 : ℝ) / 64) ≤ L149.bigK * K b x := by
    calc (x / u) ^ ((41 : ℝ) / 64) ≤ L149.cv (u % 81) * (x / u) ^ ((41 : ℝ) / 64) :=
          le_mul_of_one_le_left hr0 hcv
      _ ≤ L149.bigK * (L52.boxSet u x).card := hH
      _ ≤ L149.bigK * K b x := mul_le_mul_of_nonneg_left hcountR L149.bigK_nonneg
  have hxmu : x / b ≤ 64 / 3 * (x / u) := by
    rw [div_le_iff₀ hbR, mul_div_assoc', div_mul_eq_mul_div, le_div_iff₀ huR]
    nlinarith
  have hpow : (x / b) ^ ((41 : ℝ) / 64) ≤
      (64 / 3 : ℝ) ^ ((41 : ℝ) / 64) * (x / u) ^ ((41 : ℝ) / 64) := by
    rw [← Real.mul_rpow (by norm_num) (by linarith)]
    exact Real.rpow_le_rpow hxm0 hxmu hexp
  have hcert := L149.cert_large
  have h64 : 0 ≤ (64 / 3 : ℝ) ^ ((41 : ℝ) / 64) := Real.rpow_nonneg (by norm_num) _
  have hP0 : (0 : ℝ) ≤ K b x := Nat.cast_nonneg _
  calc (236623599 / 222935164968095780060 : ℝ) * (x / b) ^ ((41 : ℝ) / 64)
      ≤ (236623599 / 222935164968095780060 : ℝ) *
        ((64 / 3 : ℝ) ^ ((41 : ℝ) / 64) * (L149.bigK * K b x)) := by
        refine mul_le_mul_of_nonneg_left (hpow.trans ?_) hc0
        exact mul_le_mul_of_nonneg_left hmain h64
    _ = (236623599 / 222935164968095780060 : ℝ) * (64 / 3 : ℝ) ^ ((41 : ℝ) / 64) *
        L149.bigK * K b x := by ring
    _ ≤ 1 * K b x := mul_le_mul_of_nonneg_right hcert hP0
    _ = K b x := one_mul _


/-! The exit floor (Section 3) -/

/-- The exit fibre is finite: it lies below `A`. -/
theorem exitSet_finite (A a : ℕ) (P : ℕ → Prop) :
    {n : ℕ | 1 ≤ n ∧ n < A ∧ P n ∧ ∃ t : ℕ, FirstExit A n t ∧ collatzT^[t] n = a}.Finite :=
  (Set.finite_Iio A).subset fun _ hn => hn.2.1

/-- `Phi` is the cardinality of the exit fibre. -/
theorem Phi_eq (A a : ℕ) :
    Phi A a = {n : ℕ | 1 ≤ n ∧ n < A ∧ True ∧
      ∃ t : ℕ, FirstExit A n t ∧ collatzT^[t] n = a}.ncard := by
  unfold Phi
  simp only [true_and]

/-- The second sentence: the boxed predecessors of `b` below `A - 1` share its first exit. -/
theorem part2 : ∀ b : ℕ, b % 3 = 2 → ∀ A : ℕ, 64 * b + 1 ≤ A → ∀ t : ℕ, FirstExit A b t →
    (236623599 / 222935164968095780060 : ℝ) * (((A : ℝ) - 1) / b) ^ ((41 : ℝ) / 64) ≤
      (Phi A (collatzT^[t] b) : ℝ) := by
  intro b hb A hA t ht
  have hAR : 64 * (b : ℝ) + 1 ≤ A := by exact_mod_cast hA
  have h1 := part1 b hb ((A : ℝ) - 1) (by linarith)
  refine h1.trans ?_
  have hsub : K b ((A : ℝ) - 1) ≤ Phi A (collatzT^[t] b) := by
    rw [Phi_eq]
    refine Set.ncard_le_ncard (fun n hn => ?_) (exitSet_finite A _ _)
    obtain ⟨hn1, hnx, k, hk, hX⟩ := hn
    have hlt : ∀ v : ℕ, (v : ℝ) ≤ (A : ℝ) - 1 → v < A := fun v hv => by
      have : (v : ℝ) < A := by linarith
      exact_mod_cast this
    refine ⟨hn1, hlt n hnx, trivial, k + t, ⟨?_, fun j hj => ?_⟩, ?_⟩
    · rw [add_comm, Function.iterate_add_apply, hk]
      exact ht.1
    · by_cases hjk : j < k
      · exact hlt _ (hX j hjk.le)
      · obtain ⟨i, rfl⟩ : ∃ i, j = k + i := ⟨j - k, by omega⟩
        rw [add_comm k i, Function.iterate_add_apply, hk]
        exact ht.2 i (by omega)
    · rw [add_comm, Function.iterate_add_apply, hk]
  exact_mod_cast hsub


/-! Fixing the root along an unbounded orbit (Section 4) -/

/-- An unbounded `T`-orbit has an odd point: halving alone only decreases. -/
theorem exists_odd_step {n : ℕ} (hunb : ∀ M : ℕ, ∃ k : ℕ, M < collatzT^[k] n) :
    ∃ k : ℕ, collatzT^[k] n % 2 = 1 := by
  by_contra h
  push Not at h
  have hle : ∀ k, collatzT^[k] n ≤ n := by
    intro k
    induction k with
    | zero => simp
    | succ k ih =>
      rw [Function.iterate_succ_apply', collatzT_of_even (by have := h k; omega)]
      omega
  obtain ⟨k, hk⟩ := hunb n
  have := hle k
  omega

/-- The third sentence: the point just after an odd step is `≡ 2 (mod 3)` and still unbounded. -/
theorem part3 : ∀ n : ℕ, 1 ≤ n → (∀ M : ℕ, ∃ k : ℕ, M < collatzT^[k] n) →
    ∃ b : ℕ, b % 3 = 2 ∧ (∃ k : ℕ, collatzT^[k] n = b) ∧
      ∀ M : ℕ, ∃ k : ℕ, M < collatzT^[k] b := by
  intro n _ hunb
  obtain ⟨k, hk⟩ := exists_odd_step hunb
  refine ⟨collatzT^[k + 1] n, ?_, ⟨k + 1, rfl⟩, fun M => ?_⟩
  · rw [Function.iterate_succ_apply', collatzT_of_odd hk]
    omega
  · obtain ⟨k', hk'⟩ := hunb (M + ∑ j ∈ Finset.range (k + 2), collatzT^[j] n)
    have hk2 : k + 2 ≤ k' := by
      by_contra hlt
      push Not at hlt
      have : collatzT^[k'] n ≤ ∑ j ∈ Finset.range (k + 2), collatzT^[j] n :=
        Finset.single_le_sum (f := fun j => collatzT^[j] n) (fun _ _ => Nat.zero_le _)
          (Finset.mem_range.mpr (by omega))
      omega
    refine ⟨k' - (k + 1), ?_⟩
    rw [← Function.iterate_add_apply, Nat.sub_add_cancel (by omega)]
    omega

/-! The asymptotic comparison (Section 5) -/

/-- A power beats `(1 + log_2 A) C A^rho` eventually, for `rho < theta`. -/
theorem eventually_lt {θ ρ c C : ℝ} (hρ : ρ < θ) (hc : 0 < c) (hC : 0 ≤ C) :
    ∃ A1 : ℕ, ∀ A : ℕ, A1 ≤ A →
      (1 + (Nat.log 2 A : ℝ)) * (C * (A : ℝ) ^ ρ) < c * (A : ℝ) ^ θ := by
  set ε : ℝ := (θ - ρ) / 2 with hε
  have hε0 : 0 < ε := by rw [hε]; linarith
  have hlog2 : 0 < Real.log 2 := Real.log_pos (by norm_num)
  set K : ℝ := 1 + 1 / (ε * Real.log 2) with hK
  have hK0 : 0 < K := by positivity
  obtain ⟨X, hX⟩ := Filter.eventually_atTop.mp
    ((tendsto_rpow_atTop hε0).eventually_gt_atTop (K * C / c))
  refine ⟨max ⌈X⌉₊ 1, fun A hA => ?_⟩
  have hA1 : 1 ≤ A := (le_max_right _ _).trans hA
  have hAX : X ≤ A := (Nat.le_ceil X).trans (by exact_mod_cast (le_max_left _ _).trans hA)
  have hAR : (1 : ℝ) ≤ A := by exact_mod_cast hA1
  have hA0 : (0 : ℝ) < A := by linarith
  have hbig := hX A hAX
  have hLlog : (Nat.log 2 A : ℝ) ≤ (A : ℝ) ^ ε / ε / Real.log 2 := by
    calc (Nat.log 2 A : ℝ) ≤ Real.logb 2 A := Real.natLog_le_logb A 2
      _ = Real.log A / Real.log 2 := rfl
      _ ≤ (A : ℝ) ^ ε / ε / Real.log 2 :=
        div_le_div_of_nonneg_right (Real.log_le_rpow_div hA0.le hε0) hlog2.le
  have hpe : (1 : ℝ) ≤ (A : ℝ) ^ ε := Real.one_le_rpow hAR hε0.le
  have hpe0 : (0 : ℝ) < (A : ℝ) ^ ε := by linarith
  have hfac : 1 + (Nat.log 2 A : ℝ) ≤ K * (A : ℝ) ^ ε := by
    have : (A : ℝ) ^ ε / ε / Real.log 2 = 1 / (ε * Real.log 2) * (A : ℝ) ^ ε := by
      field_simp
    rw [hK]
    nlinarith
  have hpow : (A : ℝ) ^ θ = (A : ℝ) ^ ρ * (A : ℝ) ^ ε * (A : ℝ) ^ ε := by
    rw [← Real.rpow_add hA0, ← Real.rpow_add hA0]
    congr 1
    rw [hε]
    ring
  have hr0 : 0 < (A : ℝ) ^ ρ := Real.rpow_pos_of_pos hA0 _
  rw [div_lt_iff₀ hc] at hbig
  calc (1 + (Nat.log 2 A : ℝ)) * (C * (A : ℝ) ^ ρ)
      ≤ K * (A : ℝ) ^ ε * (C * (A : ℝ) ^ ρ) :=
        mul_le_mul_of_nonneg_right hfac (mul_nonneg hC hr0.le)
    _ = (K * C) * ((A : ℝ) ^ ρ * (A : ℝ) ^ ε) := by ring
    _ < (c * (A : ℝ) ^ ε) * ((A : ℝ) ^ ρ * (A : ℝ) ^ ε) :=
        mul_lt_mul_of_pos_right (by linarith) (by positivity)
    _ = c * (A : ℝ) ^ θ := by rw [hpow]; ring


/-! Halving rays (Section 6) -/

/-- `T (2 w) = w`, so `T^i (2^i w) = w`. -/
theorem iterate_T_two_pow_mul (i w : ℕ) : collatzT^[i] (2 ^ i * w) = w := by
  induction i with
  | zero => simp
  | succ i ih =>
    have h : 2 ^ (i + 1) * w = 2 * (2 ^ i * w) := by ring
    rw [Function.iterate_succ_apply, h, collatzT_of_even (by omega)]
    rw [show 2 * (2 ^ i * w) / 2 = 2 ^ i * w by omega, ih]

/-- The odd part of a positive integer is odd. -/
theorem odd_oddPart {n : ℕ} (hn : n ≠ 0) : oddPart n % 2 = 1 := by
  have hdec := two_pow_padicValNat_mul_oddPart n
  have hnd : ¬ 2 ∣ oddPart n := by
    rintro ⟨m, hm⟩
    have : 2 ^ (padicValNat 2 n + 1) ∣ n :=
      ⟨m, by
        calc n = 2 ^ padicValNat 2 n * oddPart n := hdec.symm
          _ = 2 ^ (padicValNat 2 n + 1) * m := by rw [hm]; ring⟩
    exact (pow_succ_padicValNat_not_dvd hn) this
  omega

/-- Every point of an exit fibre lies on the halving ray of an odd point of the same fibre,
with exponent at most `log_2 (A - 1)`. -/
theorem ray_data {A a n t : ℕ} (hn1 : 1 ≤ n) (hnA : n < A) (ht : FirstExit A n t)
    (hta : collatzT^[t] n = a) :
    1 ≤ oddPart n ∧ oddPart n < A ∧ oddPart n % 2 = 1 ∧
      (∃ t' : ℕ, FirstExit A (oddPart n) t' ∧ collatzT^[t'] (oddPart n) = a) ∧
      padicValNat 2 n ≤ Nat.log 2 (A - 1) := by
  have hdec := two_pow_padicValNat_mul_oddPart n
  have hodd : oddPart n % 2 = 1 := odd_oddPart (by omega)
  set v := padicValNat 2 n with hv
  set o := oddPart n with ho
  have ho1 : 1 ≤ o := by omega
  have hpow : 1 ≤ 2 ^ v := Nat.one_le_two_pow
  have hon : o ≤ n := by nlinarith
  have hvn : 2 ^ v ≤ n := by nlinarith
  have hpath : ∀ i ≤ v, collatzT^[i] n = 2 ^ (v - i) * o := fun i hi => by
    have h : n = 2 ^ i * (2 ^ (v - i) * o) := by
      rw [← mul_assoc, ← pow_add, Nat.add_sub_cancel' hi, hdec]
    calc collatzT^[i] n = collatzT^[i] (2 ^ i * (2 ^ (v - i) * o)) := congrArg _ h
      _ = 2 ^ (v - i) * o := iterate_T_two_pow_mul _ _
  have hvt : v ≤ t := by
    by_contra hlt
    have h1 := hpath t (by omega)
    have h2 : 2 ^ (v - t) * o ≤ n := by
      calc 2 ^ (v - t) * o ≤ 2 ^ v * o :=
            Nat.mul_le_mul_right o (Nat.pow_le_pow_right (by norm_num) (Nat.sub_le v t))
        _ = n := hdec
    have := ht.1
    omega
  have hTv : collatzT^[v] n = o := by
    rw [hpath v le_rfl]
    simp
  have hshift : ∀ j, collatzT^[j + v] n = collatzT^[j] o := fun j => by
    rw [Function.iterate_add_apply, hTv]
  refine ⟨ho1, by omega, hodd, ⟨t - v, ⟨?_, fun j hj => ?_⟩, ?_⟩,
    Nat.le_log_of_pow_le (by norm_num) (hvn.trans (by omega))⟩
  · rw [← hshift, Nat.sub_add_cancel hvt]
    exact ht.1
  · rw [← hshift]
    exact ht.2 _ (by omega)
  · rw [← hshift, Nat.sub_add_cancel hvt]
    exact hta


/-- Each exit fibre is a union of halving rays: `Phi_A ≤ (1 + log_2 (A - 1)) R_A`. -/
theorem Phi_le_mul_R (A a : ℕ) : Phi A a ≤ (Nat.log 2 (A - 1) + 1) * R A a := by
  rw [Phi_eq]
  unfold R
  have hfin := exitSet_finite A a (fun n => n % 2 = 1)
  have hle := Set.ncard_le_ncard_of_injOn
    (s := {n : ℕ | 1 ≤ n ∧ n < A ∧ True ∧ ∃ t : ℕ, FirstExit A n t ∧ collatzT^[t] n = a})
    (t := {n : ℕ | 1 ≤ n ∧ n < A ∧ n % 2 = 1 ∧ ∃ t : ℕ, FirstExit A n t ∧ collatzT^[t] n = a} ×ˢ
      ((Finset.range (Nat.log 2 (A - 1) + 1) : Finset ℕ) : Set ℕ))
    (fun n => (oddPart n, padicValNat 2 n))
    (fun n hn => by
      obtain ⟨hn1, hnA, -, t, ht, hta⟩ := hn
      obtain ⟨h1, h2, h3, h4, h5⟩ := ray_data hn1 hnA ht hta
      exact ⟨⟨h1, h2, h3, h4⟩, by simpa [Nat.lt_succ_iff] using h5⟩)
    (fun n hn n' hn' h => by
      have e1 := two_pow_padicValNat_mul_oddPart n
      have e2 := two_pow_padicValNat_mul_oddPart n'
      simp only [Prod.mk.injEq] at h
      rw [← e1, ← e2, h.1, h.2])
    (hfin.prod (Finset.finite_toSet _))
  rwa [Set.ncard_prod, Set.ncard_coe_finset, Finset.card_range, mul_comm] at hle


/-! The implications (Section 7) -/

/-- The fixed-root lower bound contradicts an upper bound `(1 + log_2 (A - 1)) C A^rho` on
cofinally many heights. -/
theorem no_upper_bound {b : ℕ} (hb : b % 3 = 2) (hunb : ∀ M : ℕ, ∃ k : ℕ, M < collatzT^[k] b)
    {ρ : ℝ} (hρ : ρ < (41 : ℝ) / 64) {H : Set ℕ} (hH : ∀ N : ℕ, ∃ A ∈ H, N < A)
    {C : ℝ} (hC : 0 ≤ C) {A0 : ℕ}
    (hbound : ∀ A ∈ H, A0 ≤ A → ∀ a : ℕ,
      (Phi A a : ℝ) ≤ (1 + (Nat.log 2 (A - 1) : ℝ)) * (C * (A : ℝ) ^ ρ)) : False := by
  have hb1 : 1 ≤ b := by omega
  have hbR : (0 : ℝ) < b := by exact_mod_cast hb1
  have h2b : (0 : ℝ) < (2 * b) ^ ((41 : ℝ) / 64) := Real.rpow_pos_of_pos (by positivity) _
  have hc' : (0 : ℝ) < 236623599 / 222935164968095780060 / (2 * b) ^ ((41 : ℝ) / 64) := by
    positivity
  obtain ⟨A1, hA1⟩ := eventually_lt hρ hc' hC
  obtain ⟨A, hAH, hAN⟩ := hH (max (max A0 A1) (64 * b + 1) + 2)
  have hAA0 : A0 ≤ A := by omega
  have hAA1 : A1 ≤ A := by omega
  have hAb : 64 * b + 1 ≤ A := by omega
  have hex : ∃ t : ℕ, A ≤ collatzT^[t] b := by
    obtain ⟨k, hk⟩ := hunb A
    exact ⟨k, hk.le⟩
  have hFE : FirstExit A b (Nat.find hex) :=
    ⟨Nat.find_spec hex, fun j hj => not_le.mp (Nat.find_min hex hj)⟩
  have h2 := part2 b hb A hAb _ hFE
  have h3 := hbound A hAH hAA0 (collatzT^[Nat.find hex] b)
  have h4 := hA1 A hAA1
  have hAR : (2 : ℝ) ≤ A := by exact_mod_cast (by omega : 2 ≤ A)
  have hA0 : (0 : ℝ) < A := by linarith
  have hlow : (A : ℝ) / (2 * b) ≤ ((A : ℝ) - 1) / b := by
    rw [div_le_div_iff₀ (by positivity) hbR]
    nlinarith
  have hpow : (A : ℝ) ^ ((41 : ℝ) / 64) / (2 * b) ^ ((41 : ℝ) / 64) ≤
      (((A : ℝ) - 1) / b) ^ ((41 : ℝ) / 64) := by
    rw [← Real.div_rpow hA0.le (by positivity)]
    exact Real.rpow_le_rpow (by positivity) hlow (by norm_num)
  have hlog : (Nat.log 2 (A - 1) : ℝ) ≤ (Nat.log 2 A : ℝ) := by
    exact_mod_cast Nat.log_mono_right (by omega)
  have hr0 : 0 ≤ C * (A : ℝ) ^ ρ := mul_nonneg hC (Real.rpow_nonneg hA0.le _)
  have hc0 : (0 : ℝ) ≤ 236623599 / 222935164968095780060 := by norm_num
  have h5 : 236623599 / 222935164968095780060 / (2 * b) ^ ((41 : ℝ) / 64) *
      (A : ℝ) ^ ((41 : ℝ) / 64) ≤ (Phi A (collatzT^[Nat.find hex] b) : ℝ) := by
    refine le_trans ?_ h2
    calc 236623599 / 222935164968095780060 / (2 * b) ^ ((41 : ℝ) / 64) *
          (A : ℝ) ^ ((41 : ℝ) / 64)
        = 236623599 / 222935164968095780060 *
          ((A : ℝ) ^ ((41 : ℝ) / 64) / (2 * b) ^ ((41 : ℝ) / 64)) := by ring
      _ ≤ _ := mul_le_mul_of_nonneg_left hpow hc0
  have h6 : (1 + (Nat.log 2 (A - 1) : ℝ)) * (C * (A : ℝ) ^ ρ) ≤
      (1 + (Nat.log 2 A : ℝ)) * (C * (A : ℝ) ^ ρ) :=
    mul_le_mul_of_nonneg_right (by linarith) hr0
  linarith

/-- The fourth sentence. -/
theorem part4 : ∀ ρ : ℝ, ρ < (41 : ℝ) / 64 → ∀ H : Set ℕ, (∀ N : ℕ, ∃ A ∈ H, N < A) →
    (∃ (C : ℝ) (A0 : ℕ), ∀ A ∈ H, A0 ≤ A → ∀ a : ℕ, (Phi A a : ℝ) ≤ C * (A : ℝ) ^ ρ) →
    ∀ n : ℕ, 1 ≤ n → ∃ M : ℕ, ∀ k : ℕ, collatzT^[k] n ≤ M := by
  intro ρ hρ H hH ⟨C, A0, hbound⟩ n hn
  by_contra hcon
  have hunb : ∀ M : ℕ, ∃ k : ℕ, M < collatzT^[k] n := fun M => by
    by_contra h
    exact hcon ⟨M, fun k => not_lt.mp fun hk => h ⟨k, hk⟩⟩
  obtain ⟨b, hb, -, hbunb⟩ := part3 n hn hunb
  refine no_upper_bound hb hbunb hρ hH (C := max C 0) (le_max_right _ _) (A0 := A0)
    (fun A hA hA0 a => ?_)
  have hAr : 0 ≤ (A : ℝ) ^ ρ := Real.rpow_nonneg (Nat.cast_nonneg _) _
  have h1 := hbound A hA hA0 a
  have h2 : C * (A : ℝ) ^ ρ ≤ max C 0 * (A : ℝ) ^ ρ :=
    mul_le_mul_of_nonneg_right (le_max_left _ _) hAr
  have h3 : 0 ≤ max C 0 * (A : ℝ) ^ ρ := mul_nonneg (le_max_right _ _) hAr
  have h4 : (0 : ℝ) ≤ (Nat.log 2 (A - 1) : ℝ) := Nat.cast_nonneg _
  nlinarith

/-- The fifth sentence. -/
theorem part5 : ∀ ρ : ℝ, ρ < (41 : ℝ) / 64 → ∀ H : Set ℕ, (∀ N : ℕ, ∃ A ∈ H, N < A) →
    (∃ (C : ℝ) (A0 : ℕ), ∀ A ∈ H, A0 ≤ A → ∀ a : ℕ, (R A a : ℝ) ≤ C * (A : ℝ) ^ ρ) →
    ∀ n : ℕ, 1 ≤ n → ∃ M : ℕ, ∀ k : ℕ, collatzT^[k] n ≤ M := by
  intro ρ hρ H hH ⟨C, A0, hbound⟩ n hn
  by_contra hcon
  have hunb : ∀ M : ℕ, ∃ k : ℕ, M < collatzT^[k] n := fun M => by
    by_contra h
    exact hcon ⟨M, fun k => not_lt.mp fun hk => h ⟨k, hk⟩⟩
  obtain ⟨b, hb, -, hbunb⟩ := part3 n hn hunb
  refine no_upper_bound hb hbunb hρ hH (C := max C 0) (le_max_right _ _) (A0 := A0)
    (fun A hA hA0 a => ?_)
  have hAr : 0 ≤ (A : ℝ) ^ ρ := Real.rpow_nonneg (Nat.cast_nonneg _) _
  have h1 := hbound A hA hA0 a
  have h2 : C * (A : ℝ) ^ ρ ≤ max C 0 * (A : ℝ) ^ ρ :=
    mul_le_mul_of_nonneg_right (le_max_left _ _) hAr
  have h3 : 0 ≤ max C 0 * (A : ℝ) ^ ρ := mul_nonneg (le_max_right _ _) hAr
  have h5 : (Phi A a : ℝ) ≤ ((Nat.log 2 (A - 1) : ℝ) + 1) * (R A a : ℝ) := by
    exact_mod_cast Phi_le_mul_R A a
  have h4 : (0 : ℝ) ≤ (Nat.log 2 (A - 1) : ℝ) := Nat.cast_nonneg _
  have h6 : ((Nat.log 2 (A - 1) : ℝ) + 1) * (R A a : ℝ) ≤
      ((Nat.log 2 (A - 1) : ℝ) + 1) * (max C 0 * (A : ℝ) ^ ρ) :=
    mul_le_mul_of_nonneg_left (by linarith) (by linarith)
  linarith

/-- The full claim. -/
theorem claim : statement :=
  ⟨part1, part2, part3, part4, part5⟩

end Collatz.L5400
