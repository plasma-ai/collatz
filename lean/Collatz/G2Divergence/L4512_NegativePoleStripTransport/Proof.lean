/-
Collatz/G2Divergence/L4512_NegativePoleStripTransport/Proof.lean -- proof of
claim L4512.

Wiki claim: wiki/theory/g2_divergence/L4512_negative_pole_strip_transport (see
Statement.lean for the statement transcription; the card's _proof.md page
carries the prose proof this module renders).

Proof route:

* Branch compositions: the orbit identity `x_(k+m) = p x_k + e` for the exact
  composition `(p, e)` (`branchAff_spec`), `p = P(k+m) / P(k)`
  (`branchAff_fst`), `e ≥ 0` and `e + 1 - p ≥ 0` (`branchAff_nonneg`, the
  shifted-coordinate input word `z ↦ P z + e'` with `e' ≥ 0`), and the
  all-odd output composition `((3/2)^m, (3/2)^m - 1)` (`branchAff_allOdd`).
* Odd-run control: on an all-odd output edge the forced pole gap satisfies
  `delta* ≤ Q delta_j` (`edge_ineq`), hence `Q D_j ≤ D_(j+1) + g_j`; the block
  recursion with `D ≥ ε` and `1 + u ≤ exp u` gives
  `(3/2)^N D_j ≤ D_(j+n) exp(∑ g^+ / ε)` (`block_bound`), the budget `G` and
  `D ≤ M` bound the block length (`block_length`), and two partial boundary
  edges cost at most `2L` (`odd_runs_bounded`).
* Output divergence: a non-divergent positive orbit is eventually periodic
  (`eventually_periodic`), its cycle multiplier is below one by integrality
  (`cumMult_decay`), so `P_y(s) = O(e^(-c s))`; the anchor identity
  `y + 1 = C P_y (x + 1)/P_x + delta` with `delta < 0`, `log^+ C = o(s)` and
  either a bounded `x_t / P_x(t)` or `log(t + 1) = o(s)` contradicts
  `y + 1 ≥ 2` (`diverges_of_bound`).
* Completion: the quotient `x_t / P_x(t)` is at most `x_0 exp(S_t / 3)` for the
  odd reciprocal partial sum `S_t` (`kappa_le`); claim L683 bounds `S_t`
  (`completion_of_diverges`), and a divergent orbit has distinct values, so
  `S_t` is at most the harmonic number `H_t ≤ 1 + log t`
  (`oddRecipSum_le_harmonic`, `hW_of_logclock`).
* H2: depth `v_2(y_s + 1)` is the number of consecutive odd steps from `s`
  (`depth_le_of_runs`), and claim L1012 turns eventual bounded depth into
  cofinal pd times of bounded depth (`h2_of_runs`).
* No resets: the forced rule keeps `C_j` constant and `g_j = 0`
  (`noReset_C_const`, `noReset_budget`), so the special case follows from the
  main assembly (`claim`).
-/
import Collatz.G2Divergence.L4512_NegativePoleStripTransport.Statement
import Collatz.SpinePotential.L683_GarciaTalFloor.Statement
import Collatz.SpinePotential.L683_GarciaTalFloor.Proof
import Collatz.G2Divergence.L1012_ShallowPdGapDepthEquivalence.Proof

namespace Collatz.L4512

/-! Orbit values and the cumulative multiplier -/

theorem orbit_pos {n : ℕ} (hn : 1 ≤ n) (k : ℕ) : 1 ≤ collatzT^[k] n := by
  induction k with
  | zero => simpa
  | succ k ih => rw [Function.iterate_succ_apply']; exact collatzT_pos ih

theorem cast_collatzT_even {u : ℕ} (h : u % 2 = 0) :
    ((collatzT u : ℕ) : ℝ) = (u : ℝ) / 2 := by
  rw [collatzT_of_even h]
  have h1 : u = 2 * (u / 2) := by omega
  have h2 : (u : ℝ) = 2 * ((u / 2 : ℕ) : ℝ) := by exact_mod_cast h1
  linarith

theorem cast_collatzT_odd {u : ℕ} (h : u % 2 = 1) :
    ((collatzT u : ℕ) : ℝ) = (3 * (u : ℝ) + 1) / 2 := by
  rw [collatzT_of_odd h]
  have h1 : 3 * u + 1 = 2 * ((3 * u + 1) / 2) := by omega
  have h2 : (3 * (u : ℝ) + 1) = 2 * (((3 * u + 1) / 2 : ℕ) : ℝ) := by exact_mod_cast h1
  linarith

theorem branchAff_spec (n0 k : ℕ) : ∀ m : ℕ,
    ((collatzT^[k + m] n0 : ℕ) : ℝ) =
      (branchAff n0 k m).1 * ((collatzT^[k] n0 : ℕ) : ℝ) + (branchAff n0 k m).2
  | 0 => by simp [branchAff]
  | m + 1 => by
    have ih := branchAff_spec n0 k m
    rw [show k + (m + 1) = (k + m) + 1 from rfl, Function.iterate_succ_apply']
    by_cases h : collatzT^[k + m] n0 % 2 = 0
    · rw [cast_collatzT_even h, ih]
      simp [branchAff, stepAff, h]
      ring
    · have h1 : collatzT^[k + m] n0 % 2 = 1 := by omega
      rw [cast_collatzT_odd h1, ih]
      simp [branchAff, stepAff, h1]
      ring

theorem oddCount_succ (n t : ℕ) :
    oddCount n (t + 1) = oddCount n t + if collatzT^[t] n % 2 = 1 then 1 else 0 := by
  unfold oddCount
  rw [Finset.range_add_one, Finset.filter_insert]
  split_ifs with h
  · rw [Finset.card_insert_of_notMem (by simp)]
  · simp

theorem cumMult_pos (n t : ℕ) : 0 < cumMult n t := by
  unfold cumMult; positivity

theorem cumMult_succ (n t : ℕ) :
    cumMult n (t + 1) = cumMult n t * (if collatzT^[t] n % 2 = 1 then 3 / 2 else 1 / 2) := by
  unfold cumMult
  rw [oddCount_succ]
  split_ifs <;> simp [pow_succ] <;> field_simp

theorem branchAff_fst (n k : ℕ) : ∀ m : ℕ,
    (branchAff n k m).1 = cumMult n (k + m) / cumMult n k
  | 0 => by simp [branchAff, (cumMult_pos n k).ne']
  | m + 1 => by
    rw [show k + (m + 1) = (k + m) + 1 from rfl, cumMult_succ]
    have ih := branchAff_fst n k m
    have hp := (cumMult_pos n k).ne'
    by_cases h : collatzT^[k + m] n % 2 = 0
    · have h' : ¬ collatzT^[k + m] n % 2 = 1 := by omega
      simp [branchAff, stepAff, h, ih]
      field_simp
    · have h1 : collatzT^[k + m] n % 2 = 1 := by omega
      simp [branchAff, stepAff, h1, ih]
      field_simp

theorem cumMult_mono_bound (n t : ℕ) : cumMult n t ≤ (3 / 2 : ℝ) ^ t := by
  unfold cumMult
  rw [div_pow]
  apply div_le_div_of_nonneg_right _ (by positivity)
  exact pow_le_pow_right₀ (by norm_num) (by
    unfold oddCount
    exact (Finset.card_filter_le _ _).trans (by simp))

/-! Affine structure of branch compositions -/

theorem branchAff_nonneg (n k : ℕ) : ∀ m : ℕ,
    0 ≤ (branchAff n k m).2 ∧ 0 ≤ (branchAff n k m).2 + 1 - (branchAff n k m).1
  | 0 => by simp [branchAff]
  | m + 1 => by
    obtain ⟨h1, h2⟩ := branchAff_nonneg n k m
    by_cases h : collatzT^[k + m] n % 2 = 0
    · simp only [branchAff, stepAff, h, ite_true]
      constructor <;> linarith
    · simp only [branchAff, stepAff, h, ite_false]
      constructor <;> linarith

theorem branchAff_allOdd (n k : ℕ) : ∀ m : ℕ,
    (∀ i, i < m → collatzT^[k + i] n % 2 = 1) →
      branchAff n k m = ((3 / 2 : ℝ) ^ m, (3 / 2 : ℝ) ^ m - 1)
  | 0, _ => by simp [branchAff]
  | m + 1, hodd => by
    have ih := branchAff_allOdd n k m (fun i hi => hodd i (by omega))
    have h1 := hodd m (by omega)
    have h : ¬ collatzT^[k + m] n % 2 = 0 := by omega
    simp only [branchAff, stepAff, h, ite_false, ih, pow_succ]
    ext <;> simp <;> ring

/-! The edge inequality on an all-odd output edge -/

theorem edge_ineq {x0 y0 : ℕ} {t s : ℕ → ℕ} {a b : ℕ → ℝ} {j : ℕ} (ha : 0 < a j)
    (hodd : ∀ i, s j ≤ i → i < s (j + 1) → collatzT^[i] y0 % 2 = 1) :
    (3 / 2 : ℝ) ^ (s (j + 1) - s j) * (-(b j + 1 - a j)) ≤
      -(b (j + 1) + 1 - a (j + 1)) + resetGap x0 y0 t s a b j := by
  have hQ : branchAff y0 (s j) (s (j + 1) - s j) =
      ((3 / 2 : ℝ) ^ (s (j + 1) - s j), (3 / 2 : ℝ) ^ (s (j + 1) - s j) - 1) :=
    branchAff_allOdd y0 (s j) _ fun i hi => by
      have hs : s j ≤ s (j + 1) := by
        by_contra hc
        omega
      exact hodd _ (by omega) (by omega)
  obtain ⟨he, hez⟩ := branchAff_nonneg x0 (t j) (t (j + 1) - t j)
  have hp : 0 < (branchAff x0 (t j) (t (j + 1) - t j)).1 := by
    rw [branchAff_fst]; exact div_pos (cumMult_pos _ _) (cumMult_pos _ _)
  have hq : 0 < (3 / 2 : ℝ) ^ (s (j + 1) - s j) := by positivity
  unfold resetGap forcedGap forcedB forcedA
  rw [hQ]
  simp only
  generalize (3 / 2 : ℝ) ^ (s (j + 1) - s j) = q at *
  generalize (branchAff x0 (t j) (t (j + 1) - t j)).1 = p at *
  generalize (branchAff x0 (t j) (t (j + 1) - t j)).2 = e at *
  have hw0 : 0 ≤ q * a j / p := by positivity
  have hwp : q * a j / p * p = q * a j := by field_simp
  have hwe : q * a j * e / p = q * a j / p * e := by ring
  have h := mul_nonneg hw0 hez
  rw [hwe]
  linarith

/-! Odd-run control -/

theorem block_bound {x0 y0 : ℕ} {t s : ℕ → ℕ} {a b : ℕ → ℝ} {L : ℕ} {M ε : ℝ}
    (hS : Setup x0 y0 t s a b L M ε) (j : ℕ) :
    ∀ n : ℕ, (∀ i, s j ≤ i → i < s (j + n) → collatzT^[i] y0 % 2 = 1) →
      (3 / 2 : ℝ) ^ (s (j + n) - s j) * (-(b j + 1 - a j)) ≤
        (-(b (j + n) + 1 - a (j + n))) *
          Real.exp ((∑ i ∈ Finset.range n, max (resetGap x0 y0 t s a b (j + i)) 0) / ε)
  | 0, _ => by simp
  | n + 1, hodd => by
    have hS' := hS
    obtain ⟨-, -, -, -, hsm, -, hy, hε, -, hδ⟩ := hS'
    rw [show j + (n + 1) = j + n + 1 from rfl] at hodd ⊢
    have hsj : s j ≤ s (j + n) := hsm.monotone (by omega)
    have hsn : s (j + n) ≤ s (j + n + 1) := hsm.monotone (by omega)
    have ih := block_bound hS j n (fun i h1 h2 => hodd i h1 (by omega))
    have hedge := edge_ineq (x0 := x0) (t := t) (b := b) (hy (j + n)).1
      (fun i h1 h2 => hodd i (by omega) h2)
    have hD' : ε ≤ -(b (j + n + 1) + 1 - a (j + n + 1)) := by linarith [(hδ (j + n + 1)).2]
    rw [Finset.sum_range_succ, add_div, Real.exp_add]
    set Q : ℝ := (3 / 2 : ℝ) ^ (s (j + n + 1) - s (j + n)) with hQ
    set D' : ℝ := -(b (j + n + 1) + 1 - a (j + n + 1)) with hD'def
    set gp : ℝ := max (resetGap x0 y0 t s a b (j + n)) 0 with hgp
    set E : ℝ := Real.exp ((∑ i ∈ Finset.range n, max (resetGap x0 y0 t s a b (j + i)) 0) / ε)
      with hE
    have hpow : (3 / 2 : ℝ) ^ (s (j + n + 1) - s j) =
        Q * (3 / 2 : ℝ) ^ (s (j + n) - s j) := by
      rw [hQ, ← pow_add]; congr 1; omega
    have hQpos : 0 < Q := by positivity
    have hgp0 : 0 ≤ gp := le_max_right _ _
    have hggp : resetGap x0 y0 t s a b (j + n) ≤ gp := le_max_left _ _
    have hexp : 1 + gp / ε ≤ Real.exp (gp / ε) := by linarith [Real.add_one_le_exp (gp / ε)]
    have hEpos : 0 < E := Real.exp_pos _
    have h1 : D' + gp ≤ D' * Real.exp (gp / ε) := by
      have : D' * (1 + gp / ε) ≤ D' * Real.exp (gp / ε) :=
        mul_le_mul_of_nonneg_left hexp (by linarith)
      have h2 : gp ≤ D' * (gp / ε) := by
        rw [← mul_div_assoc, le_div_iff₀ hε]
        nlinarith
      nlinarith
    rw [hpow]
    calc Q * (3 / 2 : ℝ) ^ (s (j + n) - s j) * -(b j + 1 - a j)
        = Q * ((3 / 2 : ℝ) ^ (s (j + n) - s j) * -(b j + 1 - a j)) := by ring
      _ ≤ Q * (-(b (j + n) + 1 - a (j + n)) * E) := mul_le_mul_of_nonneg_left ih hQpos.le
      _ = (Q * -(b (j + n) + 1 - a (j + n))) * E := by ring
      _ ≤ (D' + gp) * E := mul_le_mul_of_nonneg_right (by linarith) hEpos.le
      _ ≤ (D' * Real.exp (gp / ε)) * E := mul_le_mul_of_nonneg_right h1 hEpos.le
      _ = D' * (E * Real.exp (gp / ε)) := by ring

theorem block_length {x0 y0 : ℕ} {t s : ℕ → ℕ} {a b : ℕ → ℝ} {L : ℕ} {M ε G : ℝ}
    (hS : Setup x0 y0 t s a b L M ε)
    (hG : ResetBudget x0 y0 t s a b G) (j n : ℕ)
    (hodd : ∀ i, s j ≤ i → i < s (j + n) → collatzT^[i] y0 % 2 = 1) :
    s (j + n) - s j ≤ ⌈(Real.log (M / ε) + G / ε) / Real.log (3 / 2)⌉₊ := by
  rcases Nat.eq_zero_or_pos n with rfl | hn
  · simp
  have hS' := hS
  obtain ⟨-, -, -, -, hsm, -, hy, hε, hεM, hδ⟩ := hS'
  have hb := block_bound hS j n hodd
  have hsum : ∑ i ∈ Finset.range n, max (resetGap x0 y0 t s a b (j + i)) 0 ≤ G := by
    have hIcc : Finset.Icc j (j + n - 1) = Finset.Ico j (j + n) := by
      ext i; simp only [Finset.mem_Icc, Finset.mem_Ico]; omega
    have := hG j (j + n - 1) (by omega) (fun i h1 h2 => hodd i h1 (by
      rw [show j + n - 1 + 1 = j + n by omega] at h2; exact h2))
    rw [hIcc, Finset.sum_Ico_eq_sum_range, show j + n - j = n by omega] at this
    exact this
  have hE : Real.exp ((∑ i ∈ Finset.range n, max (resetGap x0 y0 t s a b (j + i)) 0) / ε) ≤
      Real.exp (G / ε) := Real.exp_le_exp.mpr (div_le_div_of_nonneg_right hsum hε.le)
  have hD0 : ε ≤ -(b j + 1 - a j) := by linarith [(hδ j).2]
  have hDn : -(b (j + n) + 1 - a (j + n)) ≤ M := by linarith [(hδ (j + n)).1]
  have hDnpos : 0 < -(b (j + n) + 1 - a (j + n)) := by linarith [(hδ (j + n)).2]
  have hpow : 0 < (3 / 2 : ℝ) ^ (s (j + n) - s j) := by positivity
  have h1 : (3 / 2 : ℝ) ^ (s (j + n) - s j) * ε ≤ M * Real.exp (G / ε) := by
    calc (3 / 2 : ℝ) ^ (s (j + n) - s j) * ε
        ≤ (3 / 2 : ℝ) ^ (s (j + n) - s j) * (-(b j + 1 - a j)) :=
          mul_le_mul_of_nonneg_left hD0 hpow.le
      _ ≤ _ := hb
      _ ≤ M * Real.exp (G / ε) := by
          apply mul_le_mul hDn hE (Real.exp_pos _).le (by linarith)
  have h2 : (3 / 2 : ℝ) ^ (s (j + n) - s j) ≤ M / ε * Real.exp (G / ε) := by
    rw [div_mul_eq_mul_div, le_div_iff₀ hε]; exact h1
  have h3 := Real.log_le_log hpow h2
  rw [Real.log_pow, Real.log_mul (div_pos (hε.trans_le hεM) hε).ne' (Real.exp_pos _).ne', Real.log_exp] at h3
  have hlog : 0 < Real.log (3 / 2 : ℝ) := Real.log_pos (by norm_num)
  have h4 : ((s (j + n) - s j : ℕ) : ℝ) ≤ (Real.log (M / ε) + G / ε) / Real.log (3 / 2) := by
    rw [le_div_iff₀ hlog]; linarith
  exact_mod_cast h4.trans (Nat.le_ceil _)

theorem odd_runs_bounded {x0 y0 : ℕ} {t s : ℕ → ℕ} {a b : ℕ → ℝ} {L : ℕ} {M ε G : ℝ}
    (hS : Setup x0 y0 t s a b L M ε) (hG : ResetBudget x0 y0 t s a b G) :
    OddRunsBounded y0 (2 * L + ⌈(Real.log (M / ε) + G / ε) / Real.log (3 / 2)⌉₊) := by
  have hS' := hS
  obtain ⟨-, -, -, -, hsm, hgap, -⟩ := hS'
  refine ⟨s 0 + 1, fun r m hr hwin => ?_⟩
  have hex : ∃ j, r ≤ s j := ⟨r, hsm.id_le r⟩
  classical
  obtain ⟨j, hj, hjmin⟩ : ∃ j, r ≤ s j ∧ ∀ i, i < j → ¬ r ≤ s i :=
    ⟨Nat.find hex, Nat.find_spec hex, fun i hi => Nat.find_min hex hi⟩
  have hj0 : j ≠ 0 := by
    intro h0
    rw [h0] at hj
    omega
  have hjprev : s (j - 1) < r := by
    have := hjmin (j - 1) (by omega)
    omega
  have hsj : s j < r + L := by
    have := hgap (j - 1)
    rw [show j - 1 + 1 = j by omega] at this
    have := hsm (show j - 1 < j by omega)
    omega
  by_cases hmj : r + m < s j
  · omega
  have hex2 : ∃ n, r + m < s (j + n) := ⟨r + m, by
    have h1 : j + (r + m) ≤ s (j + (r + m)) := hsm.id_le _
    omega⟩
  obtain ⟨n, hn, hnmin⟩ : ∃ n, r + m < s (j + n) ∧ ∀ i, i < n → ¬ r + m < s (j + i) :=
    ⟨Nat.find hex2, Nat.find_spec hex2, fun i hi => Nat.find_min hex2 hi⟩
  have hn0 : n ≠ 0 := by
    intro h0
    rw [h0, Nat.add_zero] at hn
    omega
  have hnprev : s (j + (n - 1)) ≤ r + m := by
    have := hnmin (n - 1) (by omega)
    omega
  have hnext : s (j + (n - 1) + 1) ≤ s (j + (n - 1)) + L := by
    have := hgap (j + (n - 1))
    have := hsm.monotone (show j + (n - 1) ≤ j + (n - 1) + 1 by omega)
    omega
  have hblock := block_length hS hG j (n - 1) (fun i h1 h2 => by
    have := hwin (i - r) (by omega)
    rwa [show r + (i - r) = i by omega] at this)
  have hmono : s (j + (n - 1) + 1) ≥ s (j + n) := by
    rw [show j + (n - 1) + 1 = j + n by omega]
  omega

/-! A non-divergent orbit is eventually periodic, and its multiplier decays -/

theorem eventually_periodic {n : ℕ} (hn : ¬ TOrbitDiverges n) :
    ∃ s₀ p : ℕ, 0 < p ∧ ∀ i, s₀ ≤ i → collatzT^[i + p] n = collatzT^[i] n := by
  unfold TOrbitDiverges at hn
  rw [Filter.tendsto_atTop_atTop] at hn
  push Not at hn
  obtain ⟨B, hB⟩ := hn
  have hinf : {k : ℕ | collatzT^[k] n < B}.Infinite := by
    apply Set.infinite_of_not_bddAbove
    rintro ⟨N, hN⟩
    obtain ⟨a, ha, haB⟩ := hB (N + 1)
    exact absurd (hN haB) (by omega)
  obtain ⟨x, hx, y, hy, hxy, hf⟩ := hinf.exists_ne_map_eq_of_mapsTo
    (f := fun k => collatzT^[k] n) (t := Set.Iio B) (fun k hk => hk) (Set.finite_Iio B)
  have key : ∀ x y : ℕ, x < y → collatzT^[x] n = collatzT^[y] n →
      ∃ s₀ p : ℕ, 0 < p ∧ ∀ i, s₀ ≤ i → collatzT^[i + p] n = collatzT^[i] n := by
    intro x y hxy hf
    refine ⟨x, y - x, by omega, fun i hi => ?_⟩
    have h1 : i + (y - x) = (i - x) + y := by omega
    have h2 : i = (i - x) + x := by omega
    rw [h1, Function.iterate_add_apply, ← hf, ← Function.iterate_add_apply, ← h2]
  rcases lt_or_gt_of_ne hxy with h | h
  · exact key x y h hf
  · exact key y x h hf.symm

theorem oddCount_mono (n : ℕ) {t t' : ℕ} (h : t ≤ t') : oddCount n t ≤ oddCount n t' := by
  unfold oddCount
  exact Finset.card_le_card (Finset.filter_subset_filter _ (Finset.range_mono h))

theorem cumMult_period {n s₀ p : ℕ}
    (hper : ∀ i, s₀ ≤ i → collatzT^[i + p] n = collatzT^[i] n) :
    ∃ K : ℕ, ∀ i, s₀ ≤ i → cumMult n (i + p) = cumMult n i * ((3 : ℝ) ^ K / 2 ^ p) := by
  obtain ⟨K, hK⟩ : ∃ K, oddCount n (s₀ + p) = oddCount n s₀ + K :=
    ⟨oddCount n (s₀ + p) - oddCount n s₀,
      by have := oddCount_mono n (show s₀ ≤ s₀ + p by omega); omega⟩
  have hd : ∀ d, oddCount n (s₀ + d + p) = oddCount n (s₀ + d) + K := by
    intro d
    induction d with
    | zero => simpa using hK
    | succ d ih =>
      have h1 := oddCount_succ n (s₀ + d + p)
      have h2 := oddCount_succ n (s₀ + d)
      have h3 := hper (s₀ + d) (by omega)
      rw [show s₀ + (d + 1) + p = s₀ + d + p + 1 by omega, h1, ih, show s₀ + (d + 1) = s₀ + d + 1 by omega, h2, h3]
      omega
  refine ⟨K, fun i hi => ?_⟩
  have := hd (i - s₀)
  rw [show s₀ + (i - s₀) = i by omega] at this
  unfold cumMult
  rw [this, pow_add, pow_add]
  field_simp

theorem cumMult_decay {n : ℕ} (hn : 1 ≤ n) (hnd : ¬ TOrbitDiverges n) :
    ∃ c₀ B₁ : ℝ, 0 < c₀ ∧ 0 < B₁ ∧ ∀ s : ℕ, cumMult n s ≤ B₁ * Real.exp (-c₀ * s) := by
  obtain ⟨s₀, p, hp, hper⟩ := eventually_periodic hnd
  obtain ⟨K, hK⟩ := cumMult_period hper
  set r : ℝ := (3 : ℝ) ^ K / 2 ^ p with hr
  have hr0 : 0 < r := by positivity
  -- the ratio is below one
  have hr1 : r < 1 := by
    have hspec := branchAff_spec n s₀ p
    obtain ⟨he, -⟩ := branchAff_nonneg n s₀ p
    rw [branchAff_fst, hper s₀ le_rfl] at hspec
    have hm : cumMult n (s₀ + p) / cumMult n s₀ = r := by
      rw [hK s₀ le_rfl]; field_simp [(cumMult_pos n s₀).ne']
    rw [hm] at hspec
    have hy : (1 : ℝ) ≤ ((collatzT^[s₀] n : ℕ) : ℝ) := by exact_mod_cast orbit_pos hn s₀
    have hle : r ≤ 1 := by nlinarith
    rcases hle.lt_or_eq with h | h
    · exact h
    · exfalso
      have h3 : (3 : ℝ) ^ K = 2 ^ p := by
        rw [hr] at h
        field_simp at h
        exact h
      have h4 : (3 : ℕ) ^ K = 2 ^ p := by exact_mod_cast h3
      have h5 : 2 ∣ 3 ^ K := by rw [h4]; exact dvd_pow_self 2 hp.ne'
      have := Nat.Prime.dvd_of_dvd_pow Nat.prime_two h5
      omega
  -- one step of the geometric decay
  have hgeo : ∀ m i : ℕ, cumMult n (s₀ + i + m * p) = cumMult n (s₀ + i) * r ^ m := by
    intro m i
    induction m with
    | zero => simp
    | succ m ih =>
      rw [show s₀ + i + (m + 1) * p = (s₀ + i + m * p) + p by ring,
        hK _ (by omega), ih, pow_succ]
      ring
  set B₀ : ℝ := (3 / 2 : ℝ) ^ (s₀ + p) with hB₀
  have hB₀pos : 0 < B₀ := by positivity
  have hbound : ∀ s : ℕ, cumMult n s ≤ B₀ * r ^ ((s - s₀) / p) := by
    intro s
    by_cases hs : s₀ ≤ s
    · have hs' : s = s₀ + (s - s₀) % p + (s - s₀) / p * p := by
        have := Nat.mod_add_div (s - s₀) p
        have h2 : p * ((s - s₀) / p) = (s - s₀) / p * p := Nat.mul_comm _ _
        omega
      have hlt : (s - s₀) % p < p := Nat.mod_lt _ hp
      calc cumMult n s = cumMult n (s₀ + (s - s₀) % p + (s - s₀) / p * p) := by rw [← hs']
        _ = cumMult n (s₀ + (s - s₀) % p) * r ^ ((s - s₀) / p) := hgeo _ _
        _ ≤ B₀ * r ^ ((s - s₀) / p) := by
          apply mul_le_mul_of_nonneg_right _ (by positivity)
          exact (cumMult_mono_bound n _).trans
            (pow_le_pow_right₀ (by norm_num) (by omega))
    · have : (s - s₀) / p = 0 := by
        rw [Nat.sub_eq_zero_of_le (by omega)]; simp
      rw [this, pow_zero, mul_one]
      exact (cumMult_mono_bound n s).trans
        (pow_le_pow_right₀ (by norm_num) (by omega))
  set c' : ℝ := -Real.log r with hc'
  have hc'pos : 0 < c' := by
    have := Real.log_neg hr0 hr1
    linarith
  have hpR : (0 : ℝ) < p := by exact_mod_cast hp
  refine ⟨c' / p, B₀ * Real.exp (c' * (s₀ / p + 1)), by positivity, by positivity, fun s => ?_⟩
  have hq : ((s : ℝ) - s₀) / p - 1 ≤ (((s - s₀) / p : ℕ) : ℝ) := by
    have h1 := Nat.mod_add_div (s - s₀) p
    have h2 := Nat.mod_lt (s - s₀) hp
    have h3 : ((s : ℝ) - s₀) ≤ ((s - s₀ : ℕ) : ℝ) := by
      rcases le_total s₀ s with h | h
      · rw [Nat.cast_sub h]
      · rw [Nat.sub_eq_zero_of_le h]; simp; exact_mod_cast h
    have h4 : (((s - s₀ : ℕ) : ℝ)) = (((s - s₀) % p : ℕ) : ℝ) + p * (((s - s₀) / p : ℕ) : ℝ) := by
      exact_mod_cast h1.symm
    have h5 : (((s - s₀) % p : ℕ) : ℝ) < p := by exact_mod_cast h2
    rw [sub_le_iff_le_add, div_le_iff₀ hpR]
    nlinarith
  have hrq : r ^ ((s - s₀) / p) = Real.exp (-c' * (((s - s₀) / p : ℕ) : ℝ)) := by
    rw [← Real.exp_log hr0, ← Real.exp_nat_mul]
    congr 1
    rw [hc']
    ring
  calc cumMult n s ≤ B₀ * r ^ ((s - s₀) / p) := hbound s
    _ = B₀ * Real.exp (-c' * (((s - s₀) / p : ℕ) : ℝ)) := by rw [hrq]
    _ ≤ B₀ * Real.exp (-c' * (((s : ℝ) - s₀) / p - 1)) := by
      apply mul_le_mul_of_nonneg_left _ hB₀pos.le
      apply Real.exp_le_exp.mpr
      nlinarith
    _ = B₀ * Real.exp (c' * (s₀ / p + 1)) * Real.exp (-(c' / p) * s) := by
      rw [mul_assoc, ← Real.exp_add]
      congr 2
      field_simp
      ring

/-! The completion quotient `x_t / P_x(t)` -/

/-- The partial reciprocal sum over the odd values of the orbit before time `t`. -/
noncomputable def oddRecipSum (n t : ℕ) : ℝ :=
  ∑ i ∈ Finset.range t, if collatzT^[i] n % 2 = 1 then ((collatzT^[i] n : ℕ) : ℝ)⁻¹ else 0

theorem kappa_le {n : ℕ} (hn : 1 ≤ n) : ∀ t : ℕ,
    ((collatzT^[t] n : ℕ) : ℝ) / cumMult n t ≤ n * Real.exp (oddRecipSum n t / 3)
  | 0 => by simp [cumMult, oddCount, oddRecipSum]
  | t + 1 => by
    have ih := kappa_le hn t
    have hX : (1 : ℝ) ≤ ((collatzT^[t] n : ℕ) : ℝ) := by exact_mod_cast orbit_pos hn t
    have hcm := cumMult_pos n t
    rw [Function.iterate_succ_apply', cumMult_succ]
    unfold oddRecipSum at ih ⊢
    rw [Finset.sum_range_succ]
    by_cases h : collatzT^[t] n % 2 = 0
    · have hz : (if collatzT^[t] n % 2 = 1 then ((collatzT^[t] n : ℕ) : ℝ)⁻¹ else 0) = 0 := by
        simp [h]
      rw [cast_collatzT_even h, hz, add_zero]
      simp only [h]
      calc ((collatzT^[t] n : ℕ) : ℝ) / 2 / (cumMult n t * (1 / 2))
          = ((collatzT^[t] n : ℕ) : ℝ) / cumMult n t := by field_simp
        _ ≤ _ := ih
    · have h1 : collatzT^[t] n % 2 = 1 := by omega
      rw [cast_collatzT_odd h1]
      simp only [h1, ite_true]
      have hk : (3 * ((collatzT^[t] n : ℕ) : ℝ) + 1) / 2 / (cumMult n t * (3 / 2)) =
          ((collatzT^[t] n : ℕ) : ℝ) / cumMult n t *
            (1 + 1 / (3 * ((collatzT^[t] n : ℕ) : ℝ))) := by
        field_simp
      rw [hk, add_div, Real.exp_add]
      have hu : 1 + 1 / (3 * ((collatzT^[t] n : ℕ) : ℝ)) ≤
          Real.exp ((((collatzT^[t] n : ℕ) : ℝ)⁻¹) / 3) := by
        have := Real.add_one_le_exp ((((collatzT^[t] n : ℕ) : ℝ)⁻¹) / 3)
        have e : (((collatzT^[t] n : ℕ) : ℝ)⁻¹) / 3 = 1 / (3 * ((collatzT^[t] n : ℕ) : ℝ)) := by
          field_simp
        linarith
      have hκ : 0 ≤ ((collatzT^[t] n : ℕ) : ℝ) / cumMult n t := by positivity
      calc ((collatzT^[t] n : ℕ) : ℝ) / cumMult n t *
            (1 + 1 / (3 * ((collatzT^[t] n : ℕ) : ℝ)))
          ≤ (n * Real.exp ((∑ i ∈ Finset.range t,
              if collatzT^[i] n % 2 = 1 then ((collatzT^[i] n : ℕ) : ℝ)⁻¹ else 0) / 3)) *
              Real.exp ((((collatzT^[t] n : ℕ) : ℝ)⁻¹) / 3) :=
            mul_le_mul ih hu (by positivity) (by positivity)
        _ = _ := by ring

theorem oddRecipSum_le_tsum {n : ℕ}
    (hsum : Summable (fun k : OddTOrbitTime n => tOrbitReciprocal n k.1)) (t : ℕ) :
    oddRecipSum n t ≤ ∑' k : OddTOrbitTime n, tOrbitReciprocal n k.1 := by
  classical
  have hnn : ∀ i : OddTOrbitTime n, 0 ≤ tOrbitReciprocal n i.1 := fun i => by
    unfold tOrbitReciprocal; positivity
  have h1 : ∑ x ∈ (Finset.range t).subtype (fun k => Odd (collatzT^[k] n)),
      tOrbitReciprocal n x ≤ ∑' k : OddTOrbitTime n, tOrbitReciprocal n k.1 :=
    Summable.sum_le_tsum (L := SummationFilter.unconditional _) _ (fun i _ => hnn i) hsum
  have h2 : ∑ x ∈ (Finset.range t).subtype (fun k => Odd (collatzT^[k] n)),
      tOrbitReciprocal n x = ∑ x ∈ (Finset.range t).filter (fun k => Odd (collatzT^[k] n)),
      tOrbitReciprocal n x := Finset.sum_subtype_eq_sum_filter (tOrbitReciprocal n)
  have h3 : oddRecipSum n t = ∑ x ∈ (Finset.range t).filter (fun k => Odd (collatzT^[k] n)),
      tOrbitReciprocal n x := by
    unfold oddRecipSum
    rw [Finset.sum_filter]
    refine Finset.sum_congr rfl fun i _ => ?_
    unfold tOrbitReciprocal
    simp only [Nat.odd_iff]
  rw [h3, ← h2]
  exact h1

theorem completion_of_diverges {n : ℕ} (hn : 1 ≤ n) (hdiv : TOrbitDiverges n) : Completion n := by
  obtain ⟨hodd, -⟩ := L683.claim n hn hdiv
  refine ⟨n * Real.exp ((∑' k : OddTOrbitTime n, tOrbitReciprocal n k.1) / 3), ?_⟩
  rintro _ ⟨t, rfl⟩
  refine (kappa_le hn t).trans ?_
  apply mul_le_mul_of_nonneg_left _ (Nat.cast_nonneg n)
  exact Real.exp_le_exp.mpr (div_le_div_of_nonneg_right (oddRecipSum_le_tsum hodd t) (by norm_num))

/-! Divergence of the output -/

theorem diverges_of_bound {x0 y0 : ℕ} {t s : ℕ → ℕ} {a b : ℕ → ℝ} {L : ℕ} {M ε : ℝ}
    (hS : Setup x0 y0 t s a b L M ε) (hC : ClockDrift x0 y0 t s a)
    (hW : ∀ η : ℝ, 0 < η → ∃ B : ℝ, ∃ J : ℕ, 0 < B ∧ ∀ j, J ≤ j →
      (((collatzT^[t j] x0 : ℕ) : ℝ) + 1) / cumMult x0 (t j) ≤ B * Real.exp (η * s j)) :
    TOrbitDiverges y0 := by
  by_contra hnd
  obtain ⟨hx0, hy0, -, -, hsm, -, hy, hε, -, hδ⟩ := hS
  obtain ⟨c₀, B₁, hc₀, hB₁, hdec⟩ := cumMult_decay hy0 hnd
  obtain ⟨B, J, hB, hJ⟩ := hW (c₀ / 4) (by positivity)
  have hclock := hC.def (show 0 < c₀ / 4 by positivity)
  -- the output tends to zero along the anchors
  have hs_tend : Filter.Tendsto (fun j => ((s j : ℕ) : ℝ)) Filter.atTop Filter.atTop :=
    tendsto_natCast_atTop_atTop.comp hsm.tendsto_atTop
  have hsmall : Filter.Tendsto (fun j => B₁ * B * Real.exp (-(c₀ / 2) * ((s j : ℕ) : ℝ)))
      Filter.atTop (nhds 0) := by
    have h1 : Filter.Tendsto (fun j => (c₀ / 2) * ((s j : ℕ) : ℝ)) Filter.atTop Filter.atTop :=
      hs_tend.const_mul_atTop (by positivity)
    have h2 := Real.tendsto_exp_neg_atTop_nhds_zero.comp h1
    have h3 := h2.const_mul (B₁ * B)
    simpa [Function.comp_def, neg_mul] using h3
  have hev := hsmall.eventually (gt_mem_nhds (show (0 : ℝ) < 2 by norm_num))
  obtain ⟨j, hj⟩ := ((Filter.eventually_ge_atTop J).and (hclock.and hev)).exists
  obtain ⟨hj1, hj2, hj3⟩ := hj
  obtain ⟨ha, hyj⟩ := hy j
  have hPx := cumMult_pos x0 (t j)
  have hPy := cumMult_pos y0 (s j)
  have hCpos : 0 < a j * cumMult x0 (t j) / cumMult y0 (s j) := by positivity
  have hCexp : a j * cumMult x0 (t j) / cumMult y0 (s j) ≤ Real.exp (c₀ / 4 * s j) := by
    have h1 : Real.log (a j * cumMult x0 (t j) / cumMult y0 (s j)) ≤ c₀ / 4 * s j := by
      have := hj2
      rw [Real.norm_of_nonneg (le_max_right _ _), Real.norm_of_nonneg (by positivity)] at this
      exact (le_max_left _ _).trans this
    calc _ = Real.exp (Real.log (a j * cumMult x0 (t j) / cumMult y0 (s j))) :=
          (Real.exp_log hCpos).symm
      _ ≤ _ := Real.exp_le_exp.mpr h1
  have hY : (1 : ℝ) ≤ ((collatzT^[s j] y0 : ℕ) : ℝ) := by exact_mod_cast orbit_pos hy0 (s j)
  have hkey : 2 ≤ a j * (((collatzT^[t j] x0 : ℕ) : ℝ) + 1) := by
    have := (hδ j).2
    linarith
  have hid : a j * (((collatzT^[t j] x0 : ℕ) : ℝ) + 1) =
      (a j * cumMult x0 (t j) / cumMult y0 (s j)) * cumMult y0 (s j) *
        ((((collatzT^[t j] x0 : ℕ) : ℝ) + 1) / cumMult x0 (t j)) := by
    field_simp
  have hPy' := hdec (s j)
  have hW' := hJ j hj1
  have hWpos : 0 < (((collatzT^[t j] x0 : ℕ) : ℝ) + 1) / cumMult x0 (t j) := by positivity
  have hfin : a j * (((collatzT^[t j] x0 : ℕ) : ℝ) + 1) ≤
      B₁ * B * Real.exp (-(c₀ / 2) * ((s j : ℕ) : ℝ)) := by
    rw [hid]
    calc (a j * cumMult x0 (t j) / cumMult y0 (s j)) * cumMult y0 (s j) *
          ((((collatzT^[t j] x0 : ℕ) : ℝ) + 1) / cumMult x0 (t j))
        ≤ (Real.exp (c₀ / 4 * s j) * (B₁ * Real.exp (-c₀ * s j))) *
            (B * Real.exp (c₀ / 4 * s j)) := by
          apply mul_le_mul _ hW' hWpos.le (by positivity)
          exact mul_le_mul hCexp hPy' hPy.le (by positivity)
      _ = B₁ * B * Real.exp (-(c₀ / 2) * ((s j : ℕ) : ℝ)) := by
          have : Real.exp (c₀ / 4 * s j) * Real.exp (-c₀ * s j) * Real.exp (c₀ / 4 * s j) =
              Real.exp (-(c₀ / 2) * ((s j : ℕ) : ℝ)) := by
            rw [← Real.exp_add, ← Real.exp_add]; congr 1; ring
          calc _ = B₁ * B * (Real.exp (c₀ / 4 * s j) * Real.exp (-c₀ * s j) *
                Real.exp (c₀ / 4 * s j)) := by ring
            _ = _ := by rw [this]
  linarith

/-! The two completion alternatives -/

theorem W_le {n : ℕ} (hn : 1 ≤ n) (t : ℕ) :
    (((collatzT^[t] n : ℕ) : ℝ) + 1) / cumMult n t ≤ 2 * (((collatzT^[t] n : ℕ) : ℝ) / cumMult n t) := by
  have hX : (1 : ℝ) ≤ ((collatzT^[t] n : ℕ) : ℝ) := by exact_mod_cast orbit_pos hn t
  rw [← mul_div_assoc, div_le_div_iff_of_pos_right (cumMult_pos n t)]
  linarith

theorem hW_of_completion {n : ℕ} (hn : 1 ≤ n) (hc : Completion n) (s : ℕ → ℕ) (t : ℕ → ℕ) :
    ∀ η : ℝ, 0 < η → ∃ B : ℝ, ∃ J : ℕ, 0 < B ∧ ∀ j, J ≤ j →
      (((collatzT^[t j] n : ℕ) : ℝ) + 1) / cumMult n (t j) ≤ B * Real.exp (η * s j) := by
  intro η hη
  obtain ⟨K, hK⟩ := hc
  refine ⟨2 * max K 1, 0, by positivity, fun j _ => ?_⟩
  have h1 := hK (Set.mem_range_self (t j))
  have h2 := W_le hn (t j)
  have h3 : (1 : ℝ) ≤ Real.exp (η * s j) := Real.one_le_exp (by positivity)
  have h4 : 0 ≤ 2 * max K 1 := by positivity
  calc _ ≤ 2 * (((collatzT^[t j] n : ℕ) : ℝ) / cumMult n (t j)) := h2
    _ ≤ 2 * max K 1 := by linarith [le_max_left K 1]
    _ = 2 * max K 1 * 1 := by ring
    _ ≤ _ := mul_le_mul_of_nonneg_left h3 h4

theorem periodic_not_diverges {n i p : ℕ} (hp : 0 < p) (hper : collatzT^[i + p] n = collatzT^[i] n) :
    ¬ TOrbitDiverges n := by
  intro hdiv
  have hm : ∀ m : ℕ, collatzT^[i + m * p] n = collatzT^[i] n := by
    intro m
    induction m with
    | zero => simp
    | succ m ih =>
      rw [show i + (m + 1) * p = (m * p) + (i + p) by ring, Function.iterate_add_apply, hper,
        ← Function.iterate_add_apply, add_comm, ih]
  have := (Filter.tendsto_atTop_atTop.mp hdiv) (collatzT^[i] n + 1)
  obtain ⟨N, hN⟩ := this
  have h1 := hN (i + N * p) (by nlinarith)
  rw [hm N] at h1
  omega

theorem orbit_injective {n : ℕ} (hdiv : TOrbitDiverges n) :
    Function.Injective (fun k => collatzT^[k] n) := by
  have key : ∀ x y : ℕ, x < y → collatzT^[x] n = collatzT^[y] n → False := by
    intro x y hxy hf
    refine periodic_not_diverges (n := n) (i := x) (p := y - x) (by omega) ?_ hdiv
    rw [show x + (y - x) = y by omega, hf]
  intro x y hxy
  by_contra hne
  rcases lt_or_gt_of_ne hne with h | h
  · exact key x y h hxy
  · exact key y x h hxy.symm

theorem recip_sum_le_harmonic : ∀ S : Finset ℕ, (∀ m ∈ S, 1 ≤ m) →
    ∑ m ∈ S, (1 : ℝ) / m ≤ ((harmonic S.card : ℚ) : ℝ) := by
  intro S
  induction S using Finset.induction_on_max with
  | empty => intro _; simp
  | insert m S hlt ih =>
    intro hpos
    have hm : m ∉ S := fun h => lt_irrefl _ (hlt m h)
    rw [Finset.sum_insert hm, Finset.card_insert_of_notMem hm, harmonic_succ]
    have h1 := ih (fun k hk => hpos k (Finset.mem_insert_of_mem hk))
    have h2 : S.card + 1 ≤ m := by
      have hsub : S ⊆ Finset.Ico 1 m := fun k hk =>
        Finset.mem_Ico.mpr ⟨hpos k (Finset.mem_insert_of_mem hk), hlt k hk⟩
      have := Finset.card_le_card hsub
      simp at this
      have hm1 := hpos m (Finset.mem_insert_self _ _)
      omega
    have h3 : (1 : ℝ) / m ≤ (((S.card + 1 : ℕ) : ℚ)⁻¹ : ℚ) := by
      push_cast
      rw [one_div]
      apply inv_anti₀ (by positivity)
      exact_mod_cast h2
    push_cast at h3 ⊢
    linarith

theorem oddRecipSum_le_harmonic {n : ℕ} (hn : 1 ≤ n) (hdiv : TOrbitDiverges n) (t : ℕ) :
    oddRecipSum n t ≤ ((harmonic t : ℚ) : ℝ) := by
  have hinj := orbit_injective hdiv
  have h1 : oddRecipSum n t ≤ ∑ i ∈ Finset.range t, (1 : ℝ) / ((collatzT^[i] n : ℕ) : ℝ) := by
    unfold oddRecipSum
    apply Finset.sum_le_sum
    intro i _
    split_ifs
    · rw [one_div]
    · positivity
  have h2 : ∑ i ∈ Finset.range t, (1 : ℝ) / ((collatzT^[i] n : ℕ) : ℝ) =
      ∑ m ∈ (Finset.range t).image (fun k => collatzT^[k] n), (1 : ℝ) / m := by
    rw [Finset.sum_image (fun x _ y _ h => hinj h)]
  have h3 := recip_sum_le_harmonic ((Finset.range t).image (fun k => collatzT^[k] n)) (by
    intro m hm
    obtain ⟨k, -, rfl⟩ := Finset.mem_image.mp hm
    exact orbit_pos hn k)
  rw [Finset.card_image_of_injective _ hinj, Finset.card_range] at h3
  linarith

theorem hW_of_logclock {n : ℕ} (hn : 1 ≤ n) (hdiv : TOrbitDiverges n) {t s : ℕ → ℕ}
    (hlc : LogClock t s) :
    ∀ η : ℝ, 0 < η → ∃ B : ℝ, ∃ J : ℕ, 0 < B ∧ ∀ j, J ≤ j →
      (((collatzT^[t j] n : ℕ) : ℝ) + 1) / cumMult n (t j) ≤ B * Real.exp (η * s j) := by
  intro η hη
  have hev := hlc.def (show 0 < 3 * η by positivity)
  obtain ⟨J, hJ⟩ := Filter.eventually_atTop.mp hev
  have hn' : (0 : ℝ) < n := by exact_mod_cast hn
  refine ⟨2 * n * Real.exp (1 / 3), J, by positivity, fun j hj => ?_⟩
  have h1 := W_le hn (t j)
  have h2 := kappa_le hn (t j)
  have h3 := oddRecipSum_le_harmonic hn hdiv (t j)
  have h4 : ((harmonic (t j) : ℚ) : ℝ) ≤ 1 + Real.log ((t j : ℝ) + 1) := by
    have := harmonic_le_one_add_log (t j)
    have h5 : Real.log (t j : ℝ) ≤ Real.log ((t j : ℝ) + 1) := by
      rcases Nat.eq_zero_or_pos (t j) with h0 | h0
      · rw [h0]; simp
      · exact Real.log_le_log (by exact_mod_cast h0) (by linarith)
    linarith
  have h6 := hJ j hj
  rw [Real.norm_of_nonneg (Real.log_nonneg (by linarith [(Nat.cast_nonneg (t j) : (0 : ℝ) ≤ t j)])),
    Real.norm_of_nonneg (Nat.cast_nonneg _)] at h6
  have h7 : Real.exp (oddRecipSum n (t j) / 3) ≤ Real.exp (1 / 3) * Real.exp (η * s j) := by
    rw [← Real.exp_add]
    apply Real.exp_le_exp.mpr
    linarith
  calc _ ≤ 2 * (((collatzT^[t j] n : ℕ) : ℝ) / cumMult n (t j)) := h1
    _ ≤ 2 * (n * Real.exp (oddRecipSum n (t j) / 3)) := by linarith
    _ ≤ 2 * (n * (Real.exp (1 / 3) * Real.exp (η * s j))) := by
      apply mul_le_mul_of_nonneg_left _ (by norm_num)
      exact mul_le_mul_of_nonneg_left h7 hn'.le
    _ = _ := by ring

/-! H2 from bounded odd runs -/

theorem depth_le_of_runs {y0 B S : ℕ}
    (hruns : ∀ r m : ℕ, S ≤ r → (∀ i, i < m → collatzT^[r + i] y0 % 2 = 1) → m ≤ B)
    {s : ℕ} (hs : S ≤ s) : L1012.depthSeq y0 s ≤ B := by
  apply hruns s _ hs
  intro i hi
  have hd := L1012.depthSeq_add (n := y0) (u := s) i (by omega)
  have hpos : 0 < L1012.depthSeq y0 (s + i) := by omega
  unfold L1012.depthSeq at hpos
  have hdvd : 2 ∣ collatzT^[s + i] y0 + 1 := by
    by_contra hnd
    have : padicValNat 2 (collatzT^[s + i] y0 + 1) = 0 :=
      padicValNat.eq_zero_of_not_dvd hnd
    omega
  omega

theorem h2_of_runs {y0 B : ℕ} (hdiv : TOrbitDiverges y0) (hr : OddRunsBounded y0 B) : H2 y0 := by
  obtain ⟨S, hS⟩ := hr
  refine ⟨hdiv, B, fun N => ?_⟩
  have hev : L1012.EventuallyAtMost (L1012.depthSeq y0) B :=
    ⟨S, fun t ht => depth_le_of_runs hS ht⟩
  obtain ⟨hcof, hdepth, -⟩ := L1012.bounded_depth_pd (L1012.depthSeq y0) B hev
  obtain ⟨T, hT⟩ := hdepth
  obtain ⟨u, hu, hpd⟩ := hcof (max N T)
  exact ⟨u, le_trans (le_max_left _ _) hu, hpd, hT u (le_trans (le_max_right _ _) hu) hpd⟩

/-! The no-reset special case -/

theorem noReset_C_const {x0 y0 : ℕ} {t s : ℕ → ℕ} {a b : ℕ → ℝ} {L : ℕ} {M ε : ℝ}
    (hS : Setup x0 y0 t s a b L M ε) (hN : NoReset x0 y0 t s a b) (j : ℕ) :
    a (j + 1) * cumMult x0 (t (j + 1)) / cumMult y0 (s (j + 1)) =
      a j * cumMult x0 (t j) / cumMult y0 (s j) := by
  obtain ⟨-, -, -, htm, hsm, -⟩ := hS
  have hts : t j ≤ t (j + 1) := htm.monotone (by omega)
  have hss : s j ≤ s (j + 1) := hsm.monotone (by omega)
  have hA := (hN j).1
  unfold forcedA at hA
  rw [branchAff_fst, branchAff_fst, show t j + (t (j + 1) - t j) = t (j + 1) by omega,
    show s j + (s (j + 1) - s j) = s (j + 1) by omega] at hA
  rw [hA]
  have h1 := cumMult_pos x0 (t j)
  have h2 := cumMult_pos x0 (t (j + 1))
  have h3 := cumMult_pos y0 (s j)
  have h4 := cumMult_pos y0 (s (j + 1))
  field_simp

theorem noReset_C_eq {x0 y0 : ℕ} {t s : ℕ → ℕ} {a b : ℕ → ℝ} {L : ℕ} {M ε : ℝ}
    (hS : Setup x0 y0 t s a b L M ε) (hN : NoReset x0 y0 t s a b) : ∀ j : ℕ,
    a j * cumMult x0 (t j) / cumMult y0 (s j) =
      a 0 * cumMult x0 (t 0) / cumMult y0 (s 0)
  | 0 => rfl
  | j + 1 => by rw [noReset_C_const hS hN j, noReset_C_eq hS hN j]

theorem noReset_clockDrift {x0 y0 : ℕ} {t s : ℕ → ℕ} {a b : ℕ → ℝ} {L : ℕ} {M ε : ℝ}
    (hS : Setup x0 y0 t s a b L M ε) (hN : NoReset x0 y0 t s a b) :
    ClockDrift x0 y0 t s a := by
  have hsm := hS.2.2.2.2.1
  have hfun : (fun j => max (Real.log (a j * cumMult x0 (t j) / cumMult y0 (s j))) 0) =
      fun _ => max (Real.log (a 0 * cumMult x0 (t 0) / cumMult y0 (s 0))) 0 := by
    funext j
    rw [noReset_C_eq hS hN j]
  unfold ClockDrift
  rw [hfun]
  apply Asymptotics.isLittleO_const_left.mpr
  right
  have hs_tend : Filter.Tendsto (fun j => ((s j : ℕ) : ℝ)) Filter.atTop Filter.atTop :=
    tendsto_natCast_atTop_atTop.comp hsm.tendsto_atTop
  exact tendsto_norm_atTop_atTop.comp hs_tend

theorem noReset_budget {x0 y0 : ℕ} {t s : ℕ → ℕ} {a b : ℕ → ℝ}
    (hN : NoReset x0 y0 t s a b) : ResetBudget x0 y0 t s a b 0 := by
  intro j k _ _
  apply le_of_eq
  apply Finset.sum_eq_zero
  intro i _
  have hg : resetGap x0 y0 t s a b i = 0 := by
    unfold resetGap forcedGap
    rw [(hN i).1, (hN i).2]
    ring
  rw [hg]
  simp

/-! The claim -/

theorem transfers_of_completion {x0 y0 : ℕ} {t s : ℕ → ℕ} {a b : ℕ → ℝ} {L : ℕ} {M ε G : ℝ}
    (hS : Setup x0 y0 t s a b L M ε) (hC : ClockDrift x0 y0 t s a)
    (hB : ResetBudget x0 y0 t s a b G) (hc : Completion x0) : Transfers y0 L M ε G := by
  have hdiv := diverges_of_bound hS hC (hW_of_completion hS.1 hc s t)
  have hruns := odd_runs_bounded hS hB
  exact ⟨hdiv, hruns, h2_of_runs hdiv hruns⟩

theorem claim : statement := by
  refine ⟨?_, ?_, ?_, ?_⟩
  · intro x0 y0 t s a b L M ε G hS _ hC hB hc
    exact transfers_of_completion hS hC hB hc
  · intro x0 y0 t s a b L M ε G hS _ hC hB hlc
    have hdiv := diverges_of_bound hS hC (hW_of_logclock hS.1 hS.2.2.1 hlc)
    have hruns := odd_runs_bounded hS hB
    exact ⟨hdiv, hruns, h2_of_runs hdiv hruns⟩
  · intro x0 hx0 hdiv
    exact completion_of_diverges hx0 hdiv
  · intro x0 y0 t s a b L M ε hS hN
    exact transfers_of_completion hS (noReset_clockDrift hS hN) (noReset_budget hN)
      (completion_of_diverges hS.1 hS.2.2.1)

end Collatz.L4512
