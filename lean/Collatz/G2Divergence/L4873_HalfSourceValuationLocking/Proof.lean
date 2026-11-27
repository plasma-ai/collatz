/-
Collatz/G2Divergence/L4873_HalfSourceValuationLocking/Proof.lean -- proof of
claim L4873.

Wiki claim: wiki/theory/g2_divergence/L4873_half_source_valuation_locking (see
Statement.lean for the statement transcription; the card's _proof.md page
carries the prose proof this module renders).

Proof route:

* Bookkeeping: `oddSteps` is additive along the orbit (`oddSteps_add`), so
  the lag moves by the two parity bits (`lag_succ`) and over a stride by the
  window counts (`lag_window`); `2 (T x + 1) = 3 (x + 1)` at odd `x`
  (`two_mul_T_odd`) and the stride identity `2^k (x_k + 1) = 3^s (x_0 + 1) + R`
  with `0 ≤ R ≤ 2^k 3^s` (`orbit_identity`).
* Exact shifted recurrence, as far as the proof needs it: on a common odd
  step the lag is unchanged and `2 c' = 3 c` (`carry_common`); a zero carry
  with odd output forces odd input (`odd_of_carry_zero`), so zero carry locks
  along an output odd run.
* Complete envelope transfer: along an output odd run with nonzero carry, the
  potential `m + v2(c) + (H + 1)(a + K)` never increases (`counting`), which
  bounds the number of steps by `M = (2K + 1) H + 2K` and yields a zero carry
  within `M` steps (`exists_zero_carry`); locking turns the rest of the run
  into an input odd run (`consec_odd`), and the maximizing time of `D_h(t)`
  gives `D_h(t) ≤ D_n(t + 1) + 5 M` (`envelope_bound`).
* Bounded lag transfers divergence: a non-divergent orbit is eventually
  periodic (`periodic_of_not_tendsto`) with a contracting cycle
  `3^p < 2^l` (`cycle_data`); the weighted sequence `(X_t + 1) / 3^(a_t)`
  contracts along the stride (`real_step`, `bounded_of_contracting`), so `X`
  would be bounded (`diverge_of_bounded_lag`).
* H2 transfers through L4506's frequent-envelope-bound criterion
  (`isH2_transfer`), and the claim composes the three parts.
-/
import Collatz.G2Divergence.L4873_HalfSourceValuationLocking.Statement
import Collatz.G2Divergence.L4506_DepthEnvelopeH2Transfer.Proof

namespace Collatz.L4873

open Filter

/-! Orbit and odd-step bookkeeping -/

theorem orbit_succ (z k : ℕ) : collatzT^[k + 1] z = collatzT (collatzT^[k] z) :=
  Function.iterate_succ_apply' _ _ _

theorem oddSteps_succ (z t : ℕ) :
    oddSteps z (t + 1) = oddSteps z t + collatzT^[t] z % 2 := by
  unfold oddSteps
  rw [Finset.range_add_one, Finset.filter_insert]
  have hn : t ∉ (Finset.range t).filter fun i => collatzT^[i] z % 2 = 1 := by simp
  rcases Nat.mod_two_eq_zero_or_one (collatzT^[t] z) with h | h
  · simp [h]
  · simp [h, Finset.card_insert_of_notMem hn]

theorem oddSteps_add (z a b : ℕ) :
    oddSteps z (a + b) = oddSteps z a + oddSteps (collatzT^[a] z) b := by
  induction b with
  | zero => simp [oddSteps]
  | succ b ih =>
    rw [← Nat.add_assoc, oddSteps_succ, ih, oddSteps_succ, ← Function.iterate_add_apply,
      Nat.add_comm b a]
    ring

theorem lag_succ (n t : ℕ) :
    lag n (t + 1) = lag n t + ((collatzT^[t + 1] n % 2 : ℕ) : ℤ)
      - ((collatzT^[t] ((n - 1) / 2) % 2 : ℕ) : ℤ) := by
  unfold lag
  rw [oddSteps_succ n (t + 1), oddSteps_succ ((n - 1) / 2) t]
  push_cast
  ring

theorem two_mul_T_odd {x : ℕ} (h : x % 2 = 1) : 2 * (collatzT x + 1) = 3 * (x + 1) := by
  rw [collatzT_of_odd h]; omega

theorem orbit_identity (z k : ℕ) :
    ∃ R : ℕ, 2 ^ k * (collatzT^[k] z + 1) = 3 ^ oddSteps z k * (z + 1) + R
      ∧ R ≤ 2 ^ k * 3 ^ oddSteps z k := by
  induction k with
  | zero => exact ⟨0, by simp [oddSteps]⟩
  | succ k ih =>
    obtain ⟨R, hR, hRle⟩ := ih
    rw [oddSteps_succ, orbit_succ]
    have h3 : 1 ≤ 3 ^ oddSteps z k := Nat.one_le_pow _ _ (by norm_num)
    rcases Nat.mod_two_eq_zero_or_one (collatzT^[k] z) with h | h
    · have hT : 2 * (collatzT (collatzT^[k] z) + 1) = (collatzT^[k] z + 1) + 1 := by
        rw [collatzT_of_even h]; omega
      refine ⟨R + 2 ^ k, ?_, ?_⟩
      · rw [h, Nat.add_zero, pow_succ]
        calc 2 ^ k * 2 * (collatzT (collatzT^[k] z) + 1)
            = 2 ^ k * (2 * (collatzT (collatzT^[k] z) + 1)) := by ring
          _ = 2 ^ k * (collatzT^[k] z + 1) + 2 ^ k := by rw [hT]; ring
          _ = _ := by rw [hR]; ring
      · rw [h, pow_succ]
        simp only [Nat.add_zero]
        have : 2 ^ k ≤ 2 ^ k * 3 ^ oddSteps z k := Nat.le_mul_of_pos_right _ h3
        nlinarith
    · have hT := two_mul_T_odd h
      refine ⟨3 * R, ?_, ?_⟩
      · rw [h, pow_succ, pow_succ]
        calc 2 ^ k * 2 * (collatzT (collatzT^[k] z) + 1)
            = 2 ^ k * (2 * (collatzT (collatzT^[k] z) + 1)) := by ring
          _ = 3 * (2 ^ k * (collatzT^[k] z + 1)) := by rw [hT]; ring
          _ = _ := by rw [hR]; ring
      · rw [h, pow_succ, pow_succ]
        nlinarith

/-! Runs of odd steps -/

theorem consec_odd (x : ℕ) : ∀ (m k : ℕ), (∀ j < m, collatzT^[k + j] x % 2 = 1) →
    2 ^ m ∣ collatzT^[k] x + 1 := by
  intro m
  induction m with
  | zero => intro k _; simp
  | succ m ih =>
    intro k hk
    have h0 : collatzT^[k] x % 2 = 1 := by simpa using hk 0 (by omega)
    have h1 : 2 ^ m ∣ collatzT^[k + 1] x + 1 :=
      ih (k + 1) (fun j hj => by
        have := hk (j + 1) (by omega)
        rwa [show k + (j + 1) = k + 1 + j by ring] at this)
    have h2 := two_mul_T_odd h0
    rw [← orbit_succ] at h2
    have h3 : 2 ^ (m + 1) ∣ 3 * (collatzT^[k] x + 1) := by
      rw [← h2, pow_succ, mul_comm]
      exact mul_dvd_mul_left 2 h1
    exact (Nat.Coprime.pow_left _ (by norm_num : Nat.Coprime 2 3)).dvd_of_dvd_mul_left h3

theorem depth_odd_run (h u d : ℕ) (hd : Collatz.L4506.depth h u = d) :
    ∀ j < d, collatzT^[u + j] h % 2 = 1 := by
  have key : ∀ j ≤ d, Collatz.L4506.depth h (u + j) + j = d := by
    intro j
    induction j with
    | zero => intro _; simpa using hd
    | succ j ih =>
      intro hj
      have h1 := ih (by omega)
      have h2 := Collatz.L4506.depth_succ (x₀ := h) (k := u + j) (by omega)
      have h3 : u + (j + 1) = u + j + 1 := by ring
      rw [h3]
      omega
  intro j hj
  have h1 : 1 ≤ Collatz.L4506.depth h (u + j) := by have := key j hj.le; omega
  have h2 : 2 ∣ collatzT^[u + j] h + 1 := dvd_of_one_le_padicValNat h1
  omega

/-! The shifted carry -/

theorem carry_common {n t : ℕ} (hX : collatzT^[t + 1] n % 2 = 1)
    (hY : collatzT^[t] ((n - 1) / 2) % 2 = 1) :
    lag n (t + 1) = lag n t ∧ 2 * carry n (t + 1) = 3 * carry n t := by
  have hl : lag n (t + 1) = lag n t := by rw [lag_succ, hX, hY]; simp
  refine ⟨hl, ?_⟩
  have h1 := two_mul_T_odd hX
  have h2 := two_mul_T_odd hY
  rw [← orbit_succ] at h1 h2
  have h1' : 2 * ((collatzT^[t + 1 + 1] n : ℤ) + 1) = 3 * ((collatzT^[t + 1] n : ℤ) + 1) := by
    exact_mod_cast h1
  have h2' : 2 * ((collatzT^[t + 1] ((n - 1) / 2) : ℤ) + 1)
      = 3 * ((collatzT^[t] ((n - 1) / 2) : ℤ) + 1) := by
    exact_mod_cast h2
  simp only [carry, pw, qw, hl]
  linear_combination ((3 ^ (-lag n t).toNat : ℕ) : ℤ) * h1'
    - ((3 ^ (lag n t).toNat : ℕ) : ℤ) * h2'

theorem odd_of_carry_zero {n t : ℕ} (hc : carry n t = 0)
    (hY : collatzT^[t] ((n - 1) / 2) % 2 = 1) : collatzT^[t + 1] n % 2 = 1 := by
  have h1 : (qw n t : ℤ) * ((collatzT^[t + 1] n : ℤ) + 1)
      = (pw n t : ℤ) * ((collatzT^[t] ((n - 1) / 2) : ℤ) + 1) := by
    unfold carry at hc; linarith
  have h2 : qw n t * (collatzT^[t + 1] n + 1) = pw n t * (collatzT^[t] ((n - 1) / 2) + 1) := by
    exact_mod_cast h1
  have h3 : 2 ∣ qw n t * (collatzT^[t + 1] n + 1) := by
    rw [h2]
    exact Dvd.dvd.mul_left (by omega) _
  rcases (Nat.Prime.dvd_mul Nat.prime_two).1 h3 with h4 | h4
  · exfalso
    have := Nat.Prime.dvd_of_dvd_pow Nat.prime_two h4
    omega
  · omega

/-! Counting steps with nonzero carry along an output odd run -/

theorem padicValInt_le_of_bound {n H t0 : ℕ}
    (hH : ∀ t : ℕ, t0 ≤ t → carry n t ≠ 0 → padicValInt 2 (carry n t) ≤ H)
    {t : ℕ} (ht : t0 ≤ t) : padicValInt 2 (carry n t) ≤ H := by
  by_cases hc : carry n t = 0
  · rw [hc]; simp
  · exact hH t ht hc

theorem padicValInt_of_double {a b : ℤ} (hb : b ≠ 0) (h : 2 * b = 3 * a) :
    padicValInt 2 a = padicValInt 2 b + 1 := by
  have ha : a ≠ 0 := by rintro rfl; omega
  have h1 : padicValInt 2 (2 * b) = padicValInt 2 (3 * a) := by rw [h]
  rw [padicValInt.mul (by norm_num) hb, padicValInt.mul (by norm_num) ha,
    padicValInt.eq_zero_of_not_dvd (by norm_num : ¬ (2 : ℤ) ∣ 3)] at h1
  have h2 : padicValInt 2 (2 : ℤ) = 1 := by
    simpa using padicValInt.self (p := 2) (by norm_num)
  omega

theorem counting {n K H t0 u : ℕ}
    (hH : ∀ t : ℕ, t0 ≤ t → carry n t ≠ 0 → padicValInt 2 (carry n t) ≤ H) (hu : t0 ≤ u) :
    ∀ m : ℕ, (∀ j < m, collatzT^[u + j] ((n - 1) / 2) % 2 = 1) →
      (∀ j < m, carry n (u + j) ≠ 0) →
      (m : ℤ) + (padicValInt 2 (carry n (u + m)) : ℤ) + (H + 1) * (lag n (u + m) + K)
        ≤ H + (H + 1) * (lag n u + K) := by
  intro m
  induction m with
  | zero =>
    intro _ _
    have := padicValInt_le_of_bound hH hu
    simp only [Nat.add_zero, Nat.cast_zero]
    omega
  | succ m ih =>
    intro hY hc
    have ih' := ih (fun j hj => hY j (by omega)) (fun j hj => hc j (by omega))
    have hYm := hY m (by omega)
    have hcm := hc m (by omega)
    have hΨ := padicValInt_le_of_bound hH (t := u + m + 1) (by omega)
    rw [show u + (m + 1) = u + m + 1 by ring]
    rcases Nat.mod_two_eq_zero_or_one (collatzT^[u + m + 1] n) with hX | hX
    · have hl := lag_succ n (u + m)
      rw [hX, hYm] at hl
      simp only [Nat.cast_zero, Nat.cast_one] at hl
      rw [hl]
      push_cast
      nlinarith
    · obtain ⟨hl, hc'⟩ := carry_common hX hYm
      have hv := padicValInt_of_double (a := carry n (u + m))
        (b := carry n (u + m + 1)) (by intro h0; rw [h0] at hc'; omega) (by omega)
      rw [hl]
      push_cast
      omega

theorem exists_zero_carry {n K H t0 u : ℕ} (hK : ∀ t : ℕ, t0 ≤ t → |lag n t| ≤ K)
    (hH : ∀ t : ℕ, t0 ≤ t → carry n t ≠ 0 → padicValInt 2 (carry n t) ≤ H) (hu : t0 ≤ u)
    (hY : ∀ j < (2 * K + 1) * H + 2 * K + 1, collatzT^[u + j] ((n - 1) / 2) % 2 = 1) :
    ∃ δ, δ ≤ (2 * K + 1) * H + 2 * K ∧ carry n (u + δ) = 0 := by
  by_contra hcon
  push Not at hcon
  have h := counting (K := K) hH hu ((2 * K + 1) * H + 2 * K + 1) hY
    (fun j hj => hcon j (by omega))
  have h1 := hK u hu
  have h2 := hK (u + ((2 * K + 1) * H + 2 * K + 1)) (by omega)
  rw [abs_le] at h1 h2
  have h3 : 0 ≤ ((H : ℤ) + 1) * (lag n (u + ((2 * K + 1) * H + 2 * K + 1)) + K) :=
    mul_nonneg (by positivity) (by linarith)
  have h4 : ((H : ℤ) + 1) * (lag n u + K) ≤ ((H : ℤ) + 1) * (2 * K) :=
    mul_le_mul_of_nonneg_left (by linarith) (by positivity)
  push_cast at h
  nlinarith [Int.natCast_nonneg (padicValInt 2 (carry n (u + ((2 * K + 1) * H + 2 * K + 1))))]

/-! The envelope bound -/

theorem envelope_bound {n K H t0 : ℕ} (hK : ∀ t : ℕ, t0 ≤ t → |lag n t| ≤ K)
    (hH : ∀ t : ℕ, t0 ≤ t → carry n t ≠ 0 → padicValInt 2 (carry n t) ≤ H)
    {t : ℕ} (ht : t0 ≤ t) :
    Collatz.L4506.envelope ((n - 1) / 2) t
      ≤ Collatz.L4506.envelope n (t + 1) + 5 * (((2 * K + 1) * H + 2 * K : ℕ) : ℤ) := by
  obtain ⟨u0, hu0⟩ := Collatz.L4506.exists_score_eq ((n - 1) / 2) t
  rw [← hu0]
  set M := (2 * K + 1) * H + 2 * K with hM
  set d := Collatz.L4506.depth ((n - 1) / 2) (t + u0) with hd
  have hnn : 0 ≤ Collatz.L4506.envelope n (t + 1) :=
    le_trans (by positivity) (Collatz.L4506.three_depth_le_envelope n (t + 1))
  simp only [Collatz.L4506.score]
  rw [← hd]
  by_cases hdM : d ≤ M
  · have : (d : ℤ) ≤ M := by exact_mod_cast hdM
    have : 0 ≤ (u0 : ℤ) := by positivity
    linarith
  · push Not at hdM
    have hodd := depth_odd_run ((n - 1) / 2) (t + u0) d hd.symm
    obtain ⟨δ, hδ, hδc⟩ := exists_zero_carry (n := n) (K := K) (H := H) (t0 := t0)
      hK hH (u := t + u0) (by omega) (fun j hj => hodd j (by omega))
    have hlock : ∀ j, j ≤ d - δ → carry n (t + u0 + δ + j) = 0 := by
      intro j
      induction j with
      | zero => intro _; simpa using hδc
      | succ j ih =>
        intro hj
        have hc := ih (by omega)
        have hY : collatzT^[t + u0 + δ + j] ((n - 1) / 2) % 2 = 1 := by
          have := hodd (δ + j) (by omega)
          rwa [show t + u0 + (δ + j) = t + u0 + δ + j by ring] at this
        have hX := odd_of_carry_zero hc hY
        have := (carry_common hX hY).2
        rw [← Nat.add_assoc] 
        omega
    have hrun : ∀ j < d - δ, collatzT^[(t + u0 + δ + 1) + j] n % 2 = 1 := by
      intro j hj
      have hY : collatzT^[t + u0 + δ + j] ((n - 1) / 2) % 2 = 1 := by
        have := hodd (δ + j) (by omega)
        rwa [show t + u0 + (δ + j) = t + u0 + δ + j by ring] at this
      have := odd_of_carry_zero (hlock j hj.le) hY
      rwa [show t + u0 + δ + 1 + j = t + u0 + δ + j + 1 by ring]
    have hdvd := consec_odd n (d - δ) (t + u0 + δ + 1) hrun
    have hdep : d - δ ≤ Collatz.L4506.depth n (t + 1 + (u0 + δ)) := by
      unfold Collatz.L4506.depth
      rw [show t + 1 + (u0 + δ) = t + u0 + δ + 1 by ring]
      exact (padicValNat_dvd_iff_le (by omega)).1 hdvd
    have hs := Collatz.L4506.score_le_envelope n (t + 1) (u0 + δ)
    simp only [Collatz.L4506.score] at hs
    have h1 : ((d - δ : ℕ) : ℤ) ≤ (Collatz.L4506.depth n (t + 1 + (u0 + δ)) : ℤ) := by
      exact_mod_cast hdep
    have h2 : ((d - δ : ℕ) : ℤ) = (d : ℤ) - δ := by omega
    have h3 : (δ : ℤ) ≤ M := by exact_mod_cast hδ
    push_cast at hs
    linarith

/-! Bounded lag transfers divergence -/

/-- A deterministic orbit that does not tend to infinity is eventually periodic. -/
theorem periodic_of_not_tendsto {h : ℕ}
    (hnt : ¬ Tendsto (fun t => collatzT^[t] h) atTop atTop) :
    ∃ i l : ℕ, 1 ≤ l ∧ ∀ t, i ≤ t → collatzT^[t + l] h = collatzT^[t] h := by
  rw [Filter.tendsto_atTop_atTop] at hnt
  push Not at hnt
  obtain ⟨b, hb⟩ := hnt
  have hinf : {t : ℕ | collatzT^[t] h < b}.Infinite := by
    apply Set.infinite_of_forall_exists_gt
    intro a
    obtain ⟨t, ht, htb⟩ := hb (a + 1)
    exact ⟨t, htb, by omega⟩
  obtain ⟨x, -, y, -, hxy, hf⟩ := hinf.exists_ne_map_eq_of_mapsTo
    (f := fun t => collatzT^[t] h) (t := Set.Iio b) (fun t ht => ht) (Set.finite_Iio b)
  rcases Nat.lt_or_gt_of_ne hxy with hlt | hlt
  · refine ⟨x, y - x, by omega, fun t ht => ?_⟩
    obtain ⟨m, rfl⟩ := Nat.exists_eq_add_of_le ht
    have e1 : x + m + (y - x) = m + y := by omega
    have e2 : x + m = m + x := by omega
    rw [e1, e2, Function.iterate_add_apply, Function.iterate_add_apply]
    have hf' : collatzT^[x] h = collatzT^[y] h := hf
    rw [hf']
  · refine ⟨y, x - y, by omega, fun t ht => ?_⟩
    obtain ⟨m, rfl⟩ := Nat.exists_eq_add_of_le ht
    have e1 : y + m + (x - y) = m + x := by omega
    have e2 : y + m = m + y := by omega
    rw [e1, e2, Function.iterate_add_apply, Function.iterate_add_apply]
    have hf' : collatzT^[x] h = collatzT^[y] h := hf
    rw [hf']

/-- Real-arithmetic core of the cycle step for `W_t = (X_t + 1) / 3^(a_t)`. -/
theorem real_step {P Q U U' R' f0 g C : ℝ} (hP : 0 < P) (hQ : 0 < Q) (hf0 : 0 < f0)
    (hg : 0 < g) (hC : 1 ≤ f0 * C)
    (hRle : R' ≤ Q * (P * g / f0)) (h : Q * U' = (P * g / f0) * U + R') :
    U' / g ≤ (P / Q) * (U / f0) + P * C := by
  have hU' : U' = ((P * g / f0) * U + R') / Q := by
    rw [eq_div_iff hQ.ne']; linarith
  have h1 : R' / (Q * g) ≤ P / f0 := by
    rw [div_le_iff₀ (by positivity)]
    calc R' ≤ Q * (P * g / f0) := hRle
      _ = P / f0 * (Q * g) := by field_simp
  have h2 : P / f0 ≤ P * C := by
    rw [div_le_iff₀ hf0]
    nlinarith
  have h3 : U' / g = (P / Q) * (U / f0) + R' / (Q * g) := by
    rw [hU']; field_simp
  rw [h3]
  linarith

/-- Bounded-on-a-window plus a contracting recursion along a stride bounds the
sequence. -/
theorem bounded_of_contracting {V : ℕ → ℝ} {t1 l : ℕ} {ρ B : ℝ} (hl : 0 < l) (hρ0 : 0 ≤ ρ)
    (hρ1 : ρ < 1) (h : ∀ t, t1 ≤ t → V (t + l) ≤ ρ * V t + B) :
    ∃ C : ℝ, ∀ t, t1 ≤ t → V t ≤ C := by
  obtain ⟨C0, hC0⟩ := (((Set.finite_Iio l).image (fun r => V (t1 + r))).bddAbove)
  refine ⟨max C0 (B / (1 - ρ)), fun t ht => ?_⟩
  set C := max C0 (B / (1 - ρ)) with hC
  have hB : B ≤ (1 - ρ) * C := by
    have : B / (1 - ρ) ≤ C := le_max_right _ _
    rw [div_le_iff₀ (by linarith)] at this
    linarith
  have key : ∀ j r, r < l → V (t1 + r + j * l) ≤ C := by
    intro j
    induction j with
    | zero =>
      intro r hr
      have := hC0 ⟨r, hr, rfl⟩
      simp only [Nat.zero_mul, Nat.add_zero]
      exact this.trans (le_max_left _ _)
    | succ j ih =>
      intro r hr
      have h1 := h (t1 + r + j * l) (by omega)
      have h2 := ih r hr
      rw [show t1 + r + (j + 1) * l = t1 + r + j * l + l by ring]
      nlinarith
  have := key ((t - t1) / l) ((t - t1) % l) (Nat.mod_lt _ hl)
  have e : t1 + (t - t1) % l + (t - t1) / l * l = t := by
    have := Nat.mod_add_div (t - t1) l
    have h2 : (t - t1) / l * l = l * ((t - t1) / l) := mul_comm _ _
    omega
  rwa [e] at this

/-- On the periodic part of `h`'s orbit, the odd-step count of a period is
constant and the cycle contracts: `3^p < 2^l`. -/
theorem cycle_data {h i l : ℕ} (hl : 1 ≤ l)
    (hper : ∀ t, i ≤ t → collatzT^[t + l] h = collatzT^[t] h) :
    3 ^ oddSteps (collatzT^[i] h) l < 2 ^ l
      ∧ ∀ t, i ≤ t → oddSteps (collatzT^[t] h) l = oddSteps (collatzT^[i] h) l := by
  constructor
  · obtain ⟨R, hR, -⟩ := orbit_identity (collatzT^[i] h) l
    rw [← Function.iterate_add_apply, Nat.add_comm l i, hper i le_rfl] at hR
    have hle : 3 ^ oddSteps (collatzT^[i] h) l * (collatzT^[i] h + 1)
        ≤ 2 ^ l * (collatzT^[i] h + 1) := by omega
    have hle' := Nat.le_of_mul_le_mul_right hle (Nat.succ_pos _)
    refine lt_of_le_of_ne hle' fun heq => ?_
    have h1 : Odd (3 ^ oddSteps (collatzT^[i] h) l) := Odd.pow (by decide)
    have h2 : Even (2 ^ l) := (Nat.even_pow).2 ⟨even_two, by omega⟩
    rw [heq] at h1
    exact (Nat.not_even_iff_odd.2 h1) h2
  · intro t ht
    induction t, ht using Nat.le_induction with
    | base => rfl
    | succ t ht ih =>
      have h1 := oddSteps_add (collatzT^[t] h) 1 l
      have h2 := oddSteps_succ (collatzT^[t] h) l
      have h3 : collatzT^[l] (collatzT^[t] h) = collatzT^[t] h := by
        rw [← Function.iterate_add_apply, Nat.add_comm l t, hper t ht]
      have h4 : oddSteps (collatzT^[t] h) 1 = collatzT^[t] h % 2 := by
        have := oddSteps_succ (collatzT^[t] h) 0
        simpa [oddSteps] using this
      have h5 : collatzT^[1] (collatzT^[t] h) = collatzT^[t + 1] h := by
        rw [← Function.iterate_add_apply, Nat.add_comm 1 t]
      rw [h3] at h2
      rw [h5, h4, Nat.add_comm 1 l] at h1
      rw [← ih]
      omega

/-- One stride of `l` steps on the input side: the shifted-orbit identity and
the lag drift in terms of the input window's odd-step count. -/
theorem lag_window (n t l : ℕ) :
    lag n (t + l) = lag n t + (oddSteps (collatzT^[t + 1] n) l : ℤ)
      - (oddSteps (collatzT^[t] ((n - 1) / 2)) l : ℤ) := by
  unfold lag
  rw [show t + l + 1 = t + 1 + l by ring, oddSteps_add n (t + 1) l,
    oddSteps_add ((n - 1) / 2) t l]
  push_cast
  ring

theorem diverge_of_bounded_lag {n K t0 : ℕ} (hK : ∀ t : ℕ, t0 ≤ t → |lag n t| ≤ K)
    (hdiv : Tendsto (fun t => collatzT^[t] n) atTop atTop) :
    Tendsto (fun t => collatzT^[t] ((n - 1) / 2)) atTop atTop := by
  by_contra hnt
  obtain ⟨i, l, hl, hper⟩ := periodic_of_not_tendsto hnt
  obtain ⟨hP, hpc⟩ := cycle_data hl hper
  set p := oddSteps (collatzT^[i] ((n - 1) / 2)) l with hp
  set t1 := max i t0 with ht1
  -- the weighted sequence
  set V : ℕ → ℝ := fun t => ((collatzT^[t + 1] n : ℝ) + 1) / (3 : ℝ) ^ (lag n t) with hV
  have hstep : ∀ t, t1 ≤ t →
      V (t + l) ≤ ((3 : ℝ) ^ p / 2 ^ l) * V t + (3 : ℝ) ^ p * (3 : ℝ) ^ K := by
    intro t ht
    have hti : i ≤ t := le_trans (le_max_left _ _) ht
    have htk : t0 ≤ t := le_trans (le_max_right _ _) ht
    have hA := abs_le.1 (hK t htk)
    obtain ⟨R, hR, hRle⟩ := orbit_identity (collatzT^[t + 1] n) l
    rw [← Function.iterate_add_apply, show l + (t + 1) = t + l + 1 by ring] at hR
    have hlw := lag_window n t l
    rw [hpc t hti] at hlw
    set s' := oddSteps (collatzT^[t + 1] n) l with hs'
    have hs : ((s' : ℕ) : ℤ) = (p : ℤ) + lag n (t + l) - lag n t := by
      rw [hlw]; ring
    have h3 : (3 : ℝ) ^ s' = (3 : ℝ) ^ p * (3 : ℝ) ^ (lag n (t + l)) / (3 : ℝ) ^ (lag n t) := by
      rw [← zpow_natCast, hs, zpow_sub₀ (by norm_num), zpow_add₀ (by norm_num),
        zpow_natCast]
    have hR' : (2 : ℝ) ^ l * ((collatzT^[t + l + 1] n : ℝ) + 1)
        = (3 : ℝ) ^ s' * ((collatzT^[t + 1] n : ℝ) + 1) + R := by exact_mod_cast hR
    have hRle' : (R : ℝ) ≤ (2 : ℝ) ^ l * (3 : ℝ) ^ s' := by exact_mod_cast hRle
    rw [h3] at hR' hRle'
    have hC : (1 : ℝ) ≤ (3 : ℝ) ^ (lag n t) * (3 : ℝ) ^ K := by
      rw [← zpow_natCast, ← zpow_add₀ (by norm_num)]
      exact one_le_zpow₀ (by norm_num) (by linarith)
    exact real_step (by positivity) (by positivity) (by positivity) (by positivity) hC hRle'
      hR'
  have hρ : (3 : ℝ) ^ p / 2 ^ l < 1 := by
    rw [div_lt_one (by positivity)]
    exact_mod_cast hP
  obtain ⟨C, hC⟩ := bounded_of_contracting (V := V) (t1 := t1) (by omega) (by positivity) hρ hstep
  have hev := (tendsto_add_atTop_iff_nat 1).2 hdiv
  obtain ⟨t, ht⟩ := ((tendsto_atTop.1 hev (⌈(3 : ℝ) ^ K * max C 0⌉₊ + 1)).and
    (eventually_ge_atTop t1)).exists
  obtain ⟨hbig, ht1⟩ := ht
  have htk : t0 ≤ t := le_trans (le_max_right _ _) ht1
  have hA := abs_le.1 (hK t htk)
  have h1 : (3 : ℝ) ^ (lag n t) ≤ (3 : ℝ) ^ K := by
    rw [← zpow_natCast]
    exact zpow_le_zpow_right₀ (by norm_num) (by linarith)
  have h2 : ((collatzT^[t + 1] n : ℝ) + 1) = (3 : ℝ) ^ (lag n t) * V t := by
    simp only [hV]; field_simp
  have h3 : 0 ≤ V t := by simp only [hV]; positivity
  have h4 := hC t ht1
  have h5 : ((collatzT^[t + 1] n : ℝ) + 1) ≤ (3 : ℝ) ^ K * max C 0 := by
    rw [h2]
    have : V t ≤ max C 0 := h4.trans (le_max_left _ _)
    calc (3 : ℝ) ^ (lag n t) * V t ≤ (3 : ℝ) ^ K * V t :=
          mul_le_mul_of_nonneg_right h1 h3
      _ ≤ (3 : ℝ) ^ K * max C 0 := mul_le_mul_of_nonneg_left this (by positivity)
  have h6 : (3 : ℝ) ^ K * max C 0 ≤ ⌈(3 : ℝ) ^ K * max C 0⌉₊ := Nat.le_ceil _
  have h7 : ((⌈(3 : ℝ) ^ K * max C 0⌉₊ + 1 : ℕ) : ℝ) ≤ (collatzT^[t + 1] n : ℝ) := by
    exact_mod_cast hbig
  push_cast at h7
  linarith

/-! Transfer of H2 -/

theorem isH2_transfer {n K H t0 : ℕ} (hK : ∀ t : ℕ, t0 ≤ t → |lag n t| ≤ K)
    (hH : ∀ t : ℕ, t0 ≤ t → carry n t ≠ 0 → padicValInt 2 (carry n t) ≤ H)
    (h2 : Collatz.L4506.IsH2 n) : Collatz.L4506.IsH2 ((n - 1) / 2) := by
  obtain ⟨B, hB⟩ := Collatz.L4506.frequently_envelope_le_of_isH2 h2
  refine Collatz.L4506.isH2_of_frequently_envelope_le
    ⟨B + 5 * (((2 * K + 1) * H + 2 * K : ℕ) : ℤ), fun N => ?_⟩
  obtain ⟨k, hk, hkB⟩ := hB (N + t0 + 1)
  obtain ⟨t, rfl⟩ : ∃ t, k = t + 1 := ⟨k - 1, by omega⟩
  have := envelope_bound hK hH (t := t) (by omega)
  exact ⟨t, by omega, by linarith⟩

theorem claim : statement := by
  intro n _ _ K H t0 hK
  exact ⟨fun hH t ht => envelope_bound hK hH ht,
    fun hd => diverge_of_bounded_lag hK hd,
    fun hH hd => ⟨diverge_of_bounded_lag hK hd.1, isH2_transfer hK hH hd.2⟩⟩

end Collatz.L4873
