/-
Collatz/G2Divergence/L4676_CompletedCarryExcess/Proof.lean -- proof of claim L4676.

Wiki claim: wiki/theory/g2_divergence/L4676_completed_carry_excess (see
Statement.lean for the statement transcription; the card's _proof.md page
carries the prose proof this module renders).

Proof route:

* Coordinate law: with `z_t = T^t(n) + 1`, the step multiplies `P` by
  `3/2` at an odd state and by `1/2` at an even one, and `L` gains
  `1/P(t)` exactly at even states (`P_succ`, `L_succ`). So `L` increases
  from `n + 1`, which gives the first part (`limitPart`) by monotone
  convergence.
* Divergence gives finiteness: a divergent orbit is injective
  (`diverges_injective`), so L6000 applied to each finite prefix bounds
  `sum 1/x_s` by `K`, and `L(t+1) <= L(t) (1 + 1/x_t)` bounds `L`
  (`L_le_of_diverges`).
* Non-divergence gives infinity: the orbit is eventually periodic
  (`not_diverges_periodic`), each period contains an even state, and each
  even state adds at least `1/(B+1)` to `L` (`L_unbounded`).
* The multiplier `P = z / L` tends to infinity with `z` (`multiplierPart`).
* Shift law: `Lambda(T x) = P_x(1) Lambda(x)` (`Lam_collatzT`), iterated to
  `Lambda(T^t n) = P_n(t) Lambda(n)` (`Lam_iterate`).
* Carry: `b_t = P_m(t) (L_m(t) - a0 L_n(t)) = P_m(t) (C + a0 R_n(t) - R_m(t))`
  with `R -> 0`, giving both infinite limits, the cofinal-sequence
  consequence and the `C = 0` identity; `H(T^t n) = P_n(t) R_n(t)` gives the
  excess form of `b_t`; the excess recursion subtracts the coordinate laws.
-/
import Collatz.G2Divergence.L4676_CompletedCarryExcess.Statement
import Collatz.ModelsComputation.L6000_FinitePrefixReciprocalBound.Proof
import Mathlib

namespace Collatz.L4676

open Filter Topology

/-! Coordinate law -/

theorem collatzT_pos {x : ℕ} (hx : 1 ≤ x) : 1 ≤ collatzT x := by
  unfold collatzT; split_ifs <;> omega

theorem iterate_pos {n : ℕ} (hn : 1 ≤ n) (t : ℕ) : 1 ≤ collatzT^[t] n := by
  induction t with
  | zero => exact hn
  | succ t ih => rw [Function.iterate_succ_apply']; exact collatzT_pos ih

theorem oddCount_succ (n t : ℕ) :
    oddCount n (t + 1) = oddCount n t + (if collatzT^[t] n % 2 = 1 then 1 else 0) := by
  unfold oddCount
  rw [Finset.range_add_one, Finset.filter_insert]
  split_ifs with h
  · rw [Finset.card_insert_of_notMem (by simp)]
  · simp

theorem oddCount_zero (n : ℕ) : oddCount n 0 = 0 := by simp [oddCount]

theorem P_zero (n : ℕ) : P n 0 = 1 := by simp [P, oddCount_zero]

theorem P_pos (n t : ℕ) : 0 < P n t := by unfold P; positivity

theorem P_succ (n t : ℕ) :
    P n (t + 1) = P n t * (if collatzT^[t] n % 2 = 1 then 3 / 2 else 1 / 2) := by
  unfold P
  rw [oddCount_succ]
  split_ifs <;> simp [pow_succ] <;> field_simp

theorem cast_collatzT_succ (x : ℕ) :
    ((collatzT x : ℕ) : ℝ) + 1 =
      if x % 2 = 1 then 3 / 2 * ((x : ℝ) + 1) else ((x : ℝ) + 1 + 1) / 2 := by
  by_cases h : x % 2 = 1
  · simp only [h, ite_true]; rw [collatzT_of_odd h]
    obtain ⟨k, hk⟩ : ∃ k, x = 2 * k + 1 := ⟨x / 2, by omega⟩
    subst hk
    have : (3 * (2 * k + 1) + 1) / 2 = 3 * k + 2 := by omega
    rw [this]; push_cast; ring
  · simp only [h, ite_false]; rw [collatzT_of_even (by omega)]
    obtain ⟨k, hk⟩ : ∃ k, x = 2 * k := ⟨x / 2, by omega⟩
    subst hk
    have : 2 * k / 2 = k := by omega
    rw [this]; push_cast; ring

theorem L_zero (n : ℕ) : L n 0 = (n : ℝ) + 1 := by simp [L, P_zero]

theorem L_succ (n t : ℕ) :
    L n (t + 1) = L n t + (if collatzT^[t] n % 2 = 1 then 0 else 1 / P n t) := by
  have hP := P_pos n t
  unfold L
  rw [P_succ, Function.iterate_succ_apply', cast_collatzT_succ]
  by_cases h : collatzT^[t] n % 2 = 1
  · simp only [h, ite_true]; field_simp; try ring
  · simp only [h, ite_false]; field_simp; try ring

theorem L_mono (n : ℕ) : Monotone (L n) := by
  refine monotone_nat_of_le_succ fun t => ?_
  rw [L_succ]
  have := P_pos n t
  split_ifs <;> simp; positivity

theorem L_pos (n t : ℕ) : 0 < L n t := by
  unfold L
  have := P_pos n t
  positivity

theorem P_mul_L (n t : ℕ) : P n t * L n t = ((collatzT^[t] n : ℕ) : ℝ) + 1 := by
  have := P_pos n t
  unfold L; field_simp

theorem L_ge (n t : ℕ) : (n : ℝ) + 1 ≤ L n t := by
  rw [← L_zero]; exact L_mono n (Nat.zero_le t)

/-! The extended limit -/

theorem limitPart_proof : limitPart := by
  intro n _
  exact tendsto_atTop_iSup (fun a b hab => ENNReal.ofReal_le_ofReal (L_mono n hab))

/-! Divergent orbits: injectivity and a bound on `L` -/

theorem periodic_bounded {n i j : ℕ} (hij : i < j)
    (h : collatzT^[i] n = collatzT^[j] n) : ∃ B, ∀ t, collatzT^[t] n ≤ B := by
  obtain ⟨p, rfl⟩ : ∃ p, j = i + p := ⟨j - i, by omega⟩
  have hp : 0 < p := by omega
  have hper : Function.IsPeriodicPt collatzT p (collatzT^[i] n) := by
    show collatzT^[p] (collatzT^[i] n) = collatzT^[i] n
    rw [← Function.iterate_add_apply, add_comm p i]
    exact h.symm
  refine ⟨∑ s ∈ Finset.range (i + p), collatzT^[s] n, fun t => ?_⟩
  by_cases ht : t < i + p
  · exact Finset.single_le_sum (f := fun s => collatzT^[s] n) (fun _ _ => Nat.zero_le _)
      (Finset.mem_range.2 ht)
  · have h1 : collatzT^[t] n = collatzT^[(t - i) % p + i] n := by
      have : t = (t - i) + i := by omega
      conv_lhs => rw [this, Function.iterate_add_apply]
      rw [← hper.iterate_mod_apply, ← Function.iterate_add_apply]
    rw [h1]
    exact Finset.single_le_sum (f := fun s => collatzT^[s] n) (fun _ _ => Nat.zero_le _)
      (Finset.mem_range.2 (by have := Nat.mod_lt (t - i) hp; omega))

theorem not_diverges_of_eq {n i j : ℕ} (hij : i < j)
    (h : collatzT^[i] n = collatzT^[j] n) : ¬ Diverges n := by
  intro hd
  obtain ⟨B, hB⟩ := periodic_bounded hij h
  obtain ⟨t, ht⟩ := (tendsto_atTop.1 hd (B + 1)).exists
  have := hB t
  omega

theorem diverges_injective {n : ℕ} (hd : Diverges n) :
    Function.Injective (fun t => collatzT^[t] n) := by
  intro i j h
  by_contra hne
  rcases lt_or_gt_of_ne hne with hlt | hgt
  · exact not_diverges_of_eq hlt h hd
  · exact not_diverges_of_eq hgt h.symm hd

theorem isDistinctPrefix_iterate {n : ℕ} (hn : 1 ≤ n) (hd : Diverges n) (L : ℕ) :
    L6000.IsDistinctPrefix L (fun t => collatzT^[t] n) :=
  ⟨fun i _ => iterate_pos hn i, fun _ _ _ _ h => diverges_injective hd h,
    fun _ _ => Function.iterate_succ_apply' _ _ _⟩

theorem recip_sum_le {n : ℕ} (hn : 1 ≤ n) (hd : Diverges n) (t : ℕ) :
    ∑ s ∈ Finset.range t, 1 / ((collatzT^[s] n : ℕ) : ℝ) ≤ L6000.reciprocalConst := by
  have h := L6000.claim.2.1 t (fun t => collatzT^[t] n) (isDistinctPrefix_iterate hn hd t) 1
    le_rfl (fun i _ => by exact_mod_cast iterate_pos hn i)
  rw [Real.one_rpow, mul_one] at h
  refine le_trans ?_ h
  rw [Finset.sum_range_succ]
  have : (0 : ℝ) ≤ 1 / ((collatzT^[t] n : ℕ) : ℝ) := by positivity
  linarith

theorem L_succ_le (n t : ℕ) (hn : 1 ≤ n) :
    L n (t + 1) ≤ L n t * Real.exp (1 / ((collatzT^[t] n : ℕ) : ℝ)) := by
  have hx : (1 : ℝ) ≤ ((collatzT^[t] n : ℕ) : ℝ) := by exact_mod_cast iterate_pos hn t
  have hL := L_pos n t
  have hPL := P_mul_L n t
  have hP := P_pos n t
  have hexp := Real.add_one_le_exp (1 / ((collatzT^[t] n : ℕ) : ℝ))
  rw [L_succ]
  split_ifs
  · calc L n t + 0 ≤ L n t * 1 := by simp
      _ ≤ _ := by gcongr; exact Real.one_le_exp (by positivity)
  · have h1 : 1 / P n t = L n t / (((collatzT^[t] n : ℕ) : ℝ) + 1) := by
      rw [← hPL]; field_simp
    have h2 : L n t / (((collatzT^[t] n : ℕ) : ℝ) + 1) ≤ L n t * (1 / ((collatzT^[t] n : ℕ) : ℝ)) := by
      rw [div_eq_mul_one_div]
      gcongr
      · linarith
    calc L n t + 1 / P n t ≤ L n t + L n t * (1 / ((collatzT^[t] n : ℕ) : ℝ)) := by
          rw [h1]; linarith
      _ = L n t * (1 / ((collatzT^[t] n : ℕ) : ℝ) + 1) := by ring
      _ ≤ _ := by gcongr

theorem L_le_exp (n : ℕ) (hn : 1 ≤ n) (t : ℕ) :
    L n t ≤ ((n : ℝ) + 1) * Real.exp (∑ s ∈ Finset.range t, 1 / ((collatzT^[s] n : ℕ) : ℝ)) := by
  induction t with
  | zero => simp [L_zero]
  | succ t ih =>
    rw [Finset.sum_range_succ, Real.exp_add]
    calc L n (t + 1) ≤ L n t * Real.exp (1 / ((collatzT^[t] n : ℕ) : ℝ)) := L_succ_le n t hn
      _ ≤ _ := by rw [← mul_assoc]; gcongr

theorem L_le_of_diverges {n : ℕ} (hn : 1 ≤ n) (hd : Diverges n) (t : ℕ) :
    L n t ≤ ((n : ℝ) + 1) * Real.exp L6000.reciprocalConst :=
  (L_le_exp n hn t).trans (by gcongr; exact recip_sum_le hn hd t)

/-! `Lam` is finite exactly when `L` is bounded -/

theorem Lam_ne_top_iff (n : ℕ) : Lam n ≠ ⊤ ↔ ∃ c : ℝ, ∀ t, L n t ≤ c := by
  constructor
  · intro h
    refine ⟨(Lam n).toReal, fun t => ?_⟩
    rw [← ENNReal.ofReal_le_iff_le_toReal h]
    exact le_iSup (fun t => ENNReal.ofReal (L n t)) t
  · rintro ⟨c, hc⟩
    refine ne_top_of_le_ne_top ENNReal.ofReal_ne_top (iSup_le fun t => ?_ : Lam n ≤ ENNReal.ofReal c)
    exact ENNReal.ofReal_le_ofReal (hc t)

/-! Non-divergent orbits: `L` is unbounded -/

theorem exists_eq_of_not_diverges {n : ℕ} (hd : ¬ Diverges n) :
    ∃ i j, i < j ∧ collatzT^[i] n = collatzT^[j] n := by
  by_contra hne
  push Not at hne
  apply hd
  have hinj : Function.Injective (fun t => collatzT^[t] n) := by
    intro i j h
    by_contra hij
    rcases lt_or_gt_of_ne hij with hlt | hgt
    · exact hne i j hlt h
    · exact hne j i hgt h.symm
  have := hinj.tendsto_cofinite
  rwa [Nat.cofinite_eq_atTop] at this

/-- Inside one period of a periodic orbit there is an even state. -/
theorem exists_even_in_period {n i p : ℕ} (hn : 1 ≤ n) (hp : 0 < p)
    (hper : collatzT^[i + p] n = collatzT^[i] n) :
    ∃ r < p, collatzT^[i + r] n % 2 = 0 := by
  by_contra hne
  push Not at hne
  have key : ∀ r ≤ p, collatzT^[i] n + r ≤ collatzT^[i + r] n := by
    intro r
    induction r with
    | zero => intro _; simp
    | succ r ih =>
      intro hr
      have h1 := ih (by omega)
      have h2 : collatzT^[i + r] n % 2 = 1 := by have := hne r (by omega); omega
      have h3 := iterate_pos hn (i + r)
      rw [show i + (r + 1) = (i + r) + 1 by ring, Function.iterate_succ_apply',
        collatzT_of_odd h2]
      omega
  have := key p le_rfl
  omega

theorem L_unbounded {n : ℕ} (hn : 1 ≤ n) (hd : ¬ Diverges n) : ¬ ∃ c : ℝ, ∀ t, L n t ≤ c := by
  rintro ⟨c, hc⟩
  obtain ⟨i, j, hij, h⟩ := exists_eq_of_not_diverges hd
  obtain ⟨B, hB⟩ := periodic_bounded hij h
  obtain ⟨p, rfl⟩ : ∃ p, j = i + p := ⟨j - i, by omega⟩
  have hp : 0 < p := by omega
  have hper : Function.IsPeriodicPt collatzT p (collatzT^[i] n) := by
    show collatzT^[p] (collatzT^[i] n) = collatzT^[i] n
    rw [← Function.iterate_add_apply, add_comm p i]
    exact h.symm
  have hshift : ∀ N r, collatzT^[r + (N * p + i)] n = collatzT^[i + r] n := by
    intro N r
    have h1 : collatzT^[N * p + i] n = collatzT^[i] n := by
      rw [Function.iterate_add_apply]
      rw [mul_comm]
      exact (hper.mul_const N).eq
    rw [Function.iterate_add_apply, h1, ← Function.iterate_add_apply, add_comm]
  have hgrow : ∀ N : ℕ, (N : ℝ) / (B + 1) ≤ L n (N * p + i) := by
    intro N
    induction N with
    | zero => simpa using (L_pos n i).le
    | succ N ih =>
      obtain ⟨r, hr, hev⟩ := exists_even_in_period (n := n) (i := i) hn hp (by simpa using h.symm)
      have hev' : collatzT^[r + (N * p + i)] n % 2 = 0 := by rw [hshift]; exact hev
      have hodd : ¬ collatzT^[r + (N * p + i)] n % 2 = 1 := by omega
      have h1 : L n (N * p + i) ≤ L n (r + (N * p + i)) := L_mono n (by omega)
      have h2 : 1 / ((B : ℝ) + 1) ≤ 1 / P n (r + (N * p + i)) := by
        have hPL := P_mul_L n (r + (N * p + i))
        have hP := P_pos n (r + (N * p + i))
        have hLge := L_ge n (r + (N * p + i))
        have hz : (((collatzT^[r + (N * p + i)] n : ℕ) : ℝ) + 1) ≤ B + 1 := by
          have := hB (r + (N * p + i)); have : ((collatzT^[r + (N * p + i)] n : ℕ) : ℝ) ≤ B := by exact_mod_cast this
          linarith
        have hn1 : (1 : ℝ) ≤ n := by exact_mod_cast hn
        rw [one_div_le_one_div (by positivity) hP]
        rw [← hPL] at hz
        have : P n (r + (N * p + i)) * 1 ≤ P n (r + (N * p + i)) * L n (r + (N * p + i)) :=
          by gcongr; linarith
        linarith
      have h3 : L n (r + (N * p + i) + 1) = L n (r + (N * p + i)) + 1 / P n (r + (N * p + i)) := by
        rw [L_succ]; simp only [hodd, ite_false]
      have h4 : L n (r + (N * p + i) + 1) ≤ L n ((N + 1) * p + i) := L_mono n (by
        have : (N + 1) * p = N * p + p := by ring
        omega)
      push_cast
      calc ((N : ℝ) + 1) / (B + 1) = N / (B + 1) + 1 / (B + 1) := by ring
        _ ≤ _ := by linarith
  have hB1 : (0 : ℝ) < B + 1 := by positivity
  obtain ⟨N, hN⟩ := exists_nat_gt (c * (B + 1))
  have := hgrow N
  have h2 := hc (N * p + i)
  have : c * (B + 1) < N := hN
  rw [div_le_iff₀ hB1] at *
  nlinarith

/-! The finiteness criterion and the multiplier -/

theorem finitePart_proof : finitePart := by
  intro n hn
  rw [Lam_ne_top_iff]
  constructor
  · intro h
    by_contra hd
    exact L_unbounded hn hd h
  · intro hd
    exact ⟨_, L_le_of_diverges hn hd⟩

theorem multiplierPart_proof : multiplierPart := by
  intro n hn hd
  obtain ⟨c, hc⟩ := (Lam_ne_top_iff n).1 ((finitePart_proof n hn).2 hd)
  have hc0 : 0 < c := lt_of_lt_of_le (L_pos n 0) (hc 0)
  have hz : Tendsto (fun t => ((collatzT^[t] n : ℕ) : ℝ) + 1) atTop atTop :=
    tendsto_atTop_add_const_right _ _ ((tendsto_natCast_atTop_atTop).comp hd)
  refine tendsto_atTop_mono (fun t => ?_) (hz.atTop_div_const hc0)
  have hP := P_pos n t
  have hL := L_pos n t
  have hPL := P_mul_L n t
  rw [div_le_iff₀ hc0, ← hPL]
  nlinarith [hc t]

/-! The one-step shift law for `Lambda` -/

/-- The step multiplier `P_x(1)`. -/
noncomputable def stepMul (x : ℕ) : ℝ := if x % 2 = 1 then 3 / 2 else 1 / 2

theorem stepMul_pos (x : ℕ) : 0 < stepMul x := by unfold stepMul; split_ifs <;> norm_num

theorem oddCount_shift (x s : ℕ) :
    oddCount x (s + 1) = (if x % 2 = 1 then 1 else 0) + oddCount (collatzT x) s := by
  induction s with
  | zero => by_cases h : x % 2 = 1 <;> simp [oddCount_zero, oddCount_succ, h]
  | succ s ih =>
    rw [oddCount_succ, ih, oddCount_succ, Function.iterate_succ_apply]
    ring

theorem P_shift (x s : ℕ) : P x (s + 1) = stepMul x * P (collatzT x) s := by
  unfold P stepMul
  rw [oddCount_shift]
  split_ifs <;> simp [pow_succ, pow_add] <;> field_simp

theorem L_shift (x s : ℕ) : L (collatzT x) s = stepMul x * L x (s + 1) := by
  have h1 := P_pos x (s + 1)
  have h2 := P_pos (collatzT x) s
  have h3 := stepMul_pos x
  have h4 : collatzT^[s] (collatzT x) = collatzT^[s + 1] x := (Function.iterate_succ_apply _ _ _).symm
  unfold L
  rw [h4, P_shift]
  field_simp

theorem Lam_collatzT (x : ℕ) : Lam (collatzT x) = ENNReal.ofReal (stepMul x) * Lam x := by
  unfold Lam
  simp_rw [L_shift, ENNReal.ofReal_mul (stepMul_pos x).le]
  rw [← ENNReal.mul_iSup]
  congr 1
  have hmono : Monotone fun t => ENNReal.ofReal (L x t) :=
    fun a b hab => ENNReal.ofReal_le_ofReal (L_mono x hab)
  exact Monotone.iSup_nat_add hmono 1

theorem Lam_iterate (n t : ℕ) : Lam (collatzT^[t] n) = ENNReal.ofReal (P n t) * Lam n := by
  induction t with
  | zero => simp [P_zero]
  | succ t ih =>
    have h : stepMul (collatzT^[t] n) * P n t =
        P n t * (if collatzT^[t] n % 2 = 1 then 3 / 2 else 1 / 2) := by
      unfold stepMul; ring
    rw [Function.iterate_succ_apply', Lam_collatzT, ih, ← mul_assoc,
      ← ENNReal.ofReal_mul (stepMul_pos _).le, h, P_succ]

theorem lam_iterate (n t : ℕ) : lam (collatzT^[t] n) = P n t * lam n := by
  unfold lam
  rw [Lam_iterate, ENNReal.toReal_mul, ENNReal.toReal_ofReal (P_pos n t).le]

theorem lam_collatzT (x : ℕ) : lam (collatzT x) = stepMul x * lam x := by
  unfold lam
  rw [Lam_collatzT, ENNReal.toReal_mul, ENNReal.toReal_ofReal (stepMul_pos x).le]

/-! The excess recursion -/

theorem excessPart_proof : excessPart := by
  intro x _ _
  unfold excess
  rw [lam_collatzT, cast_collatzT_succ]
  unfold stepMul
  constructor
  · intro hx
    simp only [hx, ite_true]
    ring
  · intro hx
    have : ¬ x % 2 = 1 := by omega
    simp only [this, ite_false]
    ring

/-! The two-source carry comparison -/

theorem tendsto_L {n : ℕ} (hn : 1 ≤ n) (hd : Diverges n) :
    Tendsto (L n) atTop (𝓝 (lam n)) := by
  have h := (ENNReal.tendsto_toReal ((finitePart_proof n hn).2 hd)).comp (limitPart_proof n hn)
  refine h.congr fun t => ?_
  simp [ENNReal.toReal_ofReal (L_pos n t).le]

theorem tendsto_R {n : ℕ} (hn : 1 ≤ n) (hd : Diverges n) : Tendsto (R n) atTop (𝓝 0) := by
  have := (tendsto_const_nhds (x := lam n)).sub (tendsto_L hn hd)
  have h2 : Tendsto (fun t => lam n - L n t) atTop (𝓝 0) := by simpa using this
  exact h2

theorem carryB_eq (a0 : ℝ) (n m t : ℕ) :
    carryB a0 n m t = P m t * (L m t - a0 * L n t) := by
  have hPn := P_pos n t
  have hn := P_mul_L n t
  have hm := P_mul_L m t
  unfold carryB carryA
  rw [← hn, ← hm]
  field_simp

theorem carryB_eq_C (a0 : ℝ) (n m t : ℕ) :
    carryB a0 n m t = P m t * (carryC a0 n m + (a0 * R n t - R m t)) := by
  rw [carryB_eq]
  unfold carryC R
  ring

theorem carryB_tendsto_e {n m : ℕ} (hn : 1 ≤ n) (hm : 1 ≤ m) (hdn : Diverges n)
    (hdm : Diverges m) (a0 : ℝ) :
    Tendsto (fun t => carryC a0 n m + (a0 * R n t - R m t)) atTop (𝓝 (carryC a0 n m)) := by
  have h := ((tendsto_R hn hdn).const_mul a0).sub (tendsto_R hm hdm)
  have := (tendsto_const_nhds (x := carryC a0 n m)).add h
  simpa using this

theorem carry_neg {n m : ℕ} (hn : 1 ≤ n) (hm : 1 ≤ m) (hdn : Diverges n) (hdm : Diverges m)
    (a0 : ℝ) (hC : carryC a0 n m < 0) : Tendsto (carryB a0 n m) atTop atBot := by
  have := (multiplierPart_proof m hm hdm).atTop_mul_neg hC (carryB_tendsto_e hn hm hdn hdm a0)
  exact this.congr fun t => (carryB_eq_C a0 n m t).symm

theorem carry_pos {n m : ℕ} (hn : 1 ≤ n) (hm : 1 ≤ m) (hdn : Diverges n) (hdm : Diverges m)
    (a0 : ℝ) (hC : 0 < carryC a0 n m) : Tendsto (carryB a0 n m) atTop atTop := by
  have := (multiplierPart_proof m hm hdm).atTop_mul_pos hC (carryB_tendsto_e hn hm hdn hdm a0)
  exact this.congr fun t => (carryB_eq_C a0 n m t).symm

theorem carry_bounded {n m : ℕ} (hn : 1 ≤ n) (hm : 1 ≤ m) (hdn : Diverges n) (hdm : Diverges m)
    (a0 : ℝ) (hB : ∃ B : ℝ, ∃ᶠ t in atTop, |carryB a0 n m t| ≤ B) : carryC a0 n m = 0 := by
  obtain ⟨B, hB⟩ := hB
  by_contra hC
  rcases lt_or_gt_of_ne hC with hlt | hgt
  · have := (carry_neg hn hm hdn hdm a0 hlt).eventually (eventually_lt_atBot (-B - 1))
    obtain ⟨t, ht1, ht2⟩ := (hB.and_eventually this).exists
    have := neg_abs_le (carryB a0 n m t)
    linarith [abs_nonneg (carryB a0 n m t)]
  · have := (carry_pos hn hm hdn hdm a0 hgt).eventually (eventually_gt_atTop (B + 1))
    obtain ⟨t, ht1, ht2⟩ := (hB.and_eventually this).exists
    have := le_abs_self (carryB a0 n m t)
    linarith

theorem excess_iterate (n t : ℕ) :
    excess (collatzT^[t] n) = P n t * R n t := by
  have := P_mul_L n t
  unfold excess R
  rw [lam_iterate, ← this]
  ring

theorem carryB_excess {n m : ℕ} (a0 : ℝ) (t : ℕ) :
    carryB a0 n m t = carryC a0 n m * P m t
      + carryA a0 n m t * excess (collatzT^[t] n) - excess (collatzT^[t] m) := by
  rw [excess_iterate, excess_iterate, carryB_eq_C]
  have hPn := P_pos n t
  unfold carryA
  field_simp
  ring

theorem carryPart_proof : carryPart := by
  intro n m hn hm hdn hdm a0 ha0
  refine ⟨carry_neg hn hm hdn hdm a0, carry_pos hn hm hdn hdm a0, fun hC t => ?_,
    carry_bounded hn hm hdn hdm a0, carryB_excess a0⟩
  rw [carryB_eq_C, hC, zero_add]

theorem claim : statement :=
  ⟨limitPart_proof, finitePart_proof, multiplierPart_proof, carryPart_proof, excessPart_proof⟩

end Collatz.L4676
