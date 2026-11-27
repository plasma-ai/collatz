/-
Collatz/ModelsComputation/L10427_IntegerEnergyConsumer/Proof.lean --
proof of claim L10427.

Wiki claim: wiki/theory/models_computation/pair_trace/L10427_integer_energy_consumer
(see Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Orbit calculus: an odd step multiplies `theta` by `1 + 1/(3x)` and an
  even step leaves it fixed (`theta_succ_odd`, `theta_succ_even`), so
  `theta_n <= m exp(S_n / 3)` with `S_n` the reciprocal sum of the odd
  inputs (`theta_le`, `log_theta_le`), and
  `log h_n = (1/4) log x_n - (5/4) log theta_n` (`log_energy`).
* Reciprocal sums: the odd nonmultiples of 3 up to `X` have reciprocal
  sum at most `1 + (log X)/3` (`sum_units6_le`, by tiling `[1, X]` with
  one length-3 interval per unit, `tileEnd`); the `a`-th of them is at
  most `3a` (`le_card_units6`), so any `n` distinct ones sum to at most
  the bound at `3n` (`sum_recip_le_units6`).
* Repeats and the exceptional reciprocal: a repeat makes the later orbit
  periodic (`orbit_repeat`), so a prefix ending at a strict record, and
  any unbounded orbit, never repeats (`injOn_of_record`,
  `injective_of_unbounded`); after the first odd step no state is
  divisible by 3, so at most one odd input is, with reciprocal at most
  1/3, and none if `3 ∤ m` (`excSum_le`, `excSum_eq_zero`,
  `recipSum_le`).
* Record and sup bounds: `recordBound_of_exc` (logarithmic arithmetic),
  and `supBound_of_record` at the first state above the bound, which is
  a strict record.
* Occupation bound: `occupationBound_of_exc` combines the `3n` bound with
  `sum sqrt(x_n) >= (2/3) H^{3/2}` over `H` distinct positive integers
  (`sum_sqrt_ge`).
* Bounded orbits: pigeonhole gives a cycle, on which the odd count gains
  a fixed `c` per period (`oddCount_shift`); `theta` strictly grows over
  a period with an odd step, so the period coefficient `3^c / 2^p` is
  below 1 and `h_n <= lambda_n^{1/4} / m -> 0`
  (`tendsto_energy_of_bounded`).
* Consumers: arbitrarily late records with `x_n >= n + 1`
  (`exists_record_ge`, `succ_le_of_record`) refute the little-o premise
  (`bounded_of_isLittleO`); the occupation bound refutes a zero lower
  limit (`bounded_of_liminf`).
* `claim` composes these, with `e = 1/3` for the general constants and
  `e = 0` for `3 ∤ m`.
-/
import Collatz.ModelsComputation.L10427_IntegerEnergyConsumer.Statement

namespace Collatz.L10427

open Filter Topology

/-! Orbit calculus -/

theorem orbit_zero (m : ℕ) : orbit m 0 = m := rfl

theorem orbit_succ (m n : ℕ) : orbit m (n + 1) = collatzT (orbit m n) :=
  Function.iterate_succ_apply' _ _ _

theorem orbit_add (m a b : ℕ) : orbit m (a + b) = collatzT^[a] (orbit m b) :=
  Function.iterate_add_apply _ _ _ _

theorem collatzT_pos {x : ℕ} (hx : 0 < x) : 0 < collatzT x := by
  unfold collatzT; split_ifs <;> omega

theorem orbit_pos {m : ℕ} (hm : 0 < m) (n : ℕ) : 0 < orbit m n := by
  induction n with
  | zero => exact hm
  | succ k ih => rw [orbit_succ]; exact collatzT_pos ih

theorem two_mul_collatzT_odd {x : ℕ} (h : x % 2 = 1) : 2 * collatzT x = 3 * x + 1 := by
  rw [collatzT_of_odd h]; omega

theorem two_mul_collatzT_even {x : ℕ} (h : ¬ x % 2 = 1) : 2 * collatzT x = x := by
  rw [collatzT_of_even (by omega)]; omega

theorem oddCount_succ (m n : ℕ) :
    oddCount m (n + 1) = oddCount m n + if orbit m n % 2 = 1 then 1 else 0 := by
  unfold oddCount
  rw [Finset.range_add_one, Finset.filter_insert]
  split_ifs with h
  · rw [Finset.card_insert_of_notMem (by simp)]
  · rfl

theorem lam_pos (m n : ℕ) : 0 < lam m n := by
  unfold lam; positivity

theorem lam_succ_odd {m n : ℕ} (h : orbit m n % 2 = 1) :
    lam m (n + 1) = 3 / 2 * lam m n := by
  unfold lam; rw [oddCount_succ, ite_eq_left h, pow_succ, pow_succ]; field_simp

theorem lam_succ_even {m n : ℕ} (h : ¬ orbit m n % 2 = 1) :
    lam m (n + 1) = lam m n / 2 := by
  unfold lam; rw [oddCount_succ, ite_eq_right h, add_zero, pow_succ]; field_simp

theorem theta_pos {m : ℕ} (hm : 0 < m) (n : ℕ) : 0 < theta m n := by
  unfold theta
  have := orbit_pos hm n
  have := lam_pos m n
  positivity

theorem theta_zero (m : ℕ) : theta m 0 = m := by
  simp [theta, lam, oddCount, orbit_zero]

theorem theta_succ_odd {m n : ℕ} (h : orbit m n % 2 = 1) :
    theta m (n + 1) = theta m n * (1 + 1 / (3 * (orbit m n : ℝ))) := by
  have hx : (0 : ℝ) < orbit m n := by
    have : 0 < orbit m n := by omega
    exact_mod_cast this
  have h2 : (2 : ℝ) * (orbit m (n + 1) : ℝ) = 3 * orbit m n + 1 := by
    rw [orbit_succ]; exact_mod_cast two_mul_collatzT_odd h
  have hl := lam_pos m n
  unfold theta
  rw [lam_succ_odd h]
  have : (orbit m (n + 1) : ℝ) = (3 * orbit m n + 1) / 2 := by linarith
  rw [this]
  field_simp

theorem theta_succ_even {m n : ℕ} (h : ¬ orbit m n % 2 = 1) :
    theta m (n + 1) = theta m n := by
  have h2 : (2 : ℝ) * (orbit m (n + 1) : ℝ) = orbit m n := by
    rw [orbit_succ]; exact_mod_cast two_mul_collatzT_even h
  have hl := lam_pos m n
  unfold theta
  rw [lam_succ_even h]
  have : (orbit m (n + 1) : ℝ) = orbit m n / 2 := by linarith
  rw [this]
  field_simp

/-- `S_n`: the reciprocal sum of the odd inputs before time `n`. -/
noncomputable def recipSum (m n : ℕ) : ℝ :=
  ∑ j ∈ (Finset.range n).filter (fun j => orbit m j % 2 = 1), (1 : ℝ) / orbit m j

theorem recipSum_succ (m n : ℕ) :
    recipSum m (n + 1) = recipSum m n + if orbit m n % 2 = 1 then (1 : ℝ) / orbit m n else 0 := by
  unfold recipSum
  rw [Finset.range_add_one, Finset.filter_insert]
  split_ifs with h
  · rw [Finset.sum_insert (by simp), add_comm]
  · simp

/-- Equation (1): `theta_n <= m exp(S_n / 3)`. -/
theorem theta_le {m : ℕ} (hm : 0 < m) (n : ℕ) :
    theta m n ≤ m * Real.exp (recipSum m n / 3) := by
  induction n with
  | zero => simp [theta_zero, recipSum]
  | succ k ih =>
    rw [recipSum_succ]
    by_cases h : orbit m k % 2 = 1
    · rw [theta_succ_odd h, ite_eq_left h]
      have h1 : 1 + 1 / (3 * (orbit m k : ℝ)) ≤ Real.exp (1 / (3 * (orbit m k : ℝ))) := by
        have := Real.add_one_le_exp (1 / (3 * (orbit m k : ℝ))); linarith
      have h0 : (0 : ℝ) ≤ 1 + 1 / (3 * (orbit m k : ℝ)) := by positivity
      calc theta m k * (1 + 1 / (3 * (orbit m k : ℝ)))
          ≤ (m * Real.exp (recipSum m k / 3)) * Real.exp (1 / (3 * (orbit m k : ℝ))) :=
            mul_le_mul ih h1 h0 (by positivity)
        _ = m * Real.exp ((recipSum m k + 1 / (orbit m k : ℝ)) / 3) := by
            rw [mul_assoc, ← Real.exp_add]; congr 2; ring
    · rw [theta_succ_even h, ite_eq_right h, add_zero]; exact ih

theorem theta_mono {m : ℕ} (hm : 0 < m) : Monotone (theta m) := by
  refine monotone_nat_of_le_succ fun n => ?_
  by_cases h : orbit m n % 2 = 1
  · rw [theta_succ_odd h]
    have := theta_pos hm n
    have : (0 : ℝ) ≤ 1 / (3 * (orbit m n : ℝ)) := by positivity
    nlinarith
  · rw [theta_succ_even h]

theorem m_le_theta {m : ℕ} (hm : 0 < m) (n : ℕ) : (m : ℝ) ≤ theta m n := by
  rw [← theta_zero]; exact theta_mono hm (Nat.zero_le n)

theorem log_theta_le {m : ℕ} (hm : 0 < m) (n : ℕ) :
    Real.log (theta m n) ≤ Real.log m + recipSum m n / 3 := by
  have hm' : (0 : ℝ) < m := by exact_mod_cast hm
  calc Real.log (theta m n) ≤ Real.log (m * Real.exp (recipSum m n / 3)) :=
        Real.log_le_log (theta_pos hm n) (theta_le hm n)
    _ = Real.log m + recipSum m n / 3 := by
        rw [Real.log_mul hm'.ne' (Real.exp_pos _).ne', Real.log_exp]

theorem energy_pos {m : ℕ} (hm : 0 < m) (n : ℕ) : 0 < energy m n := by
  unfold energy
  have := lam_pos m n
  have := theta_pos hm n
  positivity

/-- `log h_n = (1/4) log x_n - (5/4) log theta_n`. -/
theorem log_energy {m : ℕ} (hm : 0 < m) (n : ℕ) :
    Real.log (energy m n) = Real.log (orbit m n) / 4 - 5 / 4 * Real.log (theta m n) := by
  have hx : (0 : ℝ) < orbit m n := by exact_mod_cast orbit_pos hm n
  have hl := lam_pos m n
  have ht : Real.log (theta m n) = Real.log (orbit m n) - Real.log (lam m n) := by
    unfold theta; rw [Real.log_div hx.ne' hl.ne']
  unfold energy
  rw [Real.log_div (Real.rpow_pos_of_pos hl _).ne' (theta_pos hm n).ne', Real.log_rpow hl, ht]
  ring

/-! The reciprocal sum over odd nonmultiples of 3 -/

/-- The positive odd nonmultiples of 3 up to `N`. -/
def units6 (N : ℕ) : Finset ℕ :=
  (Finset.range (N + 1)).filter (fun k => k % 2 = 1 ∧ k % 3 ≠ 0)

/-- The right end of the tiling reached at `N`: the unit `6j+5` owns
`[6j+1, 6j+4]` and the unit `6j+7` owns `[6j+4, 6j+7]`. -/
def tileEnd (N : ℕ) : ℕ :=
  if N % 6 = 0 then N - 2 else if N % 6 = 1 then N else if N % 6 = 2 then N - 1
  else if N % 6 = 3 then N - 2 else if N % 6 = 4 then N - 3 else N - 1

theorem tileEnd_unit {N : ℕ} (hN : 1 ≤ N) (h : (N + 1) % 2 = 1 ∧ (N + 1) % 3 ≠ 0) :
    tileEnd (N + 1) = tileEnd N + 3 ∧ tileEnd (N + 1) ≤ N + 1 ∧ 1 ≤ tileEnd N := by
  unfold tileEnd; split_ifs <;> omega

theorem tileEnd_nonunit {N : ℕ} (hN : 1 ≤ N) (h : ¬ ((N + 1) % 2 = 1 ∧ (N + 1) % 3 ≠ 0)) :
    tileEnd (N + 1) = tileEnd N := by
  unfold tileEnd; split_ifs <;> omega

theorem tileEnd_le (N : ℕ) : tileEnd N ≤ N := by
  unfold tileEnd; split_ifs <;> omega

theorem one_le_tileEnd {N : ℕ} (hN : 1 ≤ N) : 1 ≤ tileEnd N := by
  unfold tileEnd; split_ifs <;> omega

theorem recip_le_log_gap {a k : ℝ} (ha : 0 < a) (hk : a + 3 ≤ k) :
    1 / k ≤ (Real.log (a + 3) - Real.log a) / 3 := by
  have h := Real.one_sub_inv_le_log_of_pos (x := (a + 3) / a) (by positivity)
  rw [Real.log_div (by positivity) ha.ne'] at h
  have e : 1 - ((a + 3) / a)⁻¹ = 3 / (a + 3) := by field_simp; ring
  rw [e] at h
  have : 1 / k ≤ 1 / (a + 3) := one_div_le_one_div_of_le (by positivity) hk
  have e2 : 1 / (a + 3) = 3 / (a + 3) / 3 := by ring
  linarith

theorem sum_units6_le_tile {N : ℕ} (hN : 1 ≤ N) :
    ∑ k ∈ units6 N, (1 : ℝ) / k ≤ 1 + Real.log (tileEnd N) / 3 := by
  induction N, hN using Nat.le_induction with
  | base =>
    rw [show units6 1 = {1} by decide]
    simp [tileEnd]
  | succ N hN ih =>
    have hU : units6 (N + 1) = if (N + 1) % 2 = 1 ∧ (N + 1) % 3 ≠ 0 then
        insert (N + 1) (units6 N) else units6 N := by
      unfold units6; rw [Finset.range_add_one, Finset.filter_insert]
    rw [hU]
    split_ifs with h
    · obtain ⟨h1, h2, h3⟩ := tileEnd_unit hN h
      rw [Finset.sum_insert (by simp [units6])]
      have h3' : (0 : ℝ) < tileEnd N := by exact_mod_cast h3
      have h2' : (tileEnd N : ℝ) + 3 ≤ ((N + 1 : ℕ) : ℝ) := by
        have : tileEnd N + 3 ≤ N + 1 := h1 ▸ h2
        exact_mod_cast this
      have := recip_le_log_gap h3' h2'
      rw [h1]; push_cast at this ⊢; linarith
    · rw [tileEnd_nonunit hN h]; exact ih

/-- `sum_{k<=X, k odd, 3 not dividing k} 1/k <= 1 + (log X)/3`. -/
theorem sum_units6_le {X : ℕ} (hX : 1 ≤ X) :
    ∑ k ∈ units6 X, (1 : ℝ) / k ≤ 1 + Real.log X / 3 := by
  have h1 : (0 : ℝ) < tileEnd X := by exact_mod_cast one_le_tileEnd hX
  have h2 : (tileEnd X : ℝ) ≤ X := by exact_mod_cast tileEnd_le X
  have := Real.log_le_log h1 h2
  have := sum_units6_le_tile hX
  linarith

/-- The `a`-th positive odd nonmultiple of 3 is at most `3a`. -/
theorem le_card_units6 (n : ℕ) : n ≤ (units6 (3 * n)).card := by
  have := Finset.card_le_card_of_injOn (s := Finset.range n) (t := units6 (3 * n))
    (fun i => 3 * i + 1 + i % 2)
    (fun i hi => by simp only [Finset.coe_range, Set.mem_Iio] at hi; simp [units6]; omega)
    (fun a _ b _ h => by simp only at h; omega)
  simpa using this

/-- Rearrangement: `n` distinct odd nonmultiples of 3 have reciprocal sum
at most that of the first `n`, all of which are at most `3n`. -/
theorem sum_recip_le_units6 {A : Finset ℕ} {n : ℕ}
    (hA : ∀ k ∈ A, k % 2 = 1 ∧ k % 3 ≠ 0) (hcard : A.card ≤ n) (hn : 1 ≤ n) :
    ∑ k ∈ A, (1 : ℝ) / k ≤ ∑ k ∈ units6 (3 * n), (1 : ℝ) / k := by
  have hB := le_card_units6 n
  set B := units6 (3 * n) with hBdef
  have hn' : (0 : ℝ) < 3 * n := by positivity
  rw [← Finset.sum_sdiff (Finset.inter_subset_left : A ∩ B ⊆ A),
    ← Finset.sum_sdiff (Finset.inter_subset_right : A ∩ B ⊆ B)]
  have h1 : ∑ k ∈ A \ (A ∩ B), (1 : ℝ) / k ≤ (A \ (A ∩ B)).card • ((1 : ℝ) / (3 * n)) := by
    refine Finset.sum_le_card_nsmul _ _ _ fun k hk => ?_
    simp only [Finset.mem_sdiff, Finset.mem_inter, not_and] at hk
    have hkB := hk.2 hk.1
    have hu := hA k hk.1
    have : 3 * n < k := by
      by_contra hc
      exact hkB (by simp only [hBdef, units6, Finset.mem_filter, Finset.mem_range]; exact ⟨by omega, hu⟩)
    exact one_div_le_one_div_of_le hn' (by exact_mod_cast this.le)
  have h2 : (B \ (A ∩ B)).card • ((1 : ℝ) / (3 * n)) ≤ ∑ k ∈ B \ (A ∩ B), (1 : ℝ) / k := by
    refine Finset.card_nsmul_le_sum _ _ _ fun k hk => ?_
    simp only [Finset.mem_sdiff] at hk
    have hkB := hk.1
    rw [hBdef] at hkB
    simp only [units6, Finset.mem_filter, Finset.mem_range] at hkB
    have : 1 ≤ k := by omega
    exact one_div_le_one_div_of_le (by exact_mod_cast this) (by exact_mod_cast (by omega : k ≤ 3 * n))
  have h3 : (A \ (A ∩ B)).card ≤ (B \ (A ∩ B)).card := by
    have e1 := Finset.card_sdiff_add_card_eq_card (Finset.inter_subset_left : A ∩ B ⊆ A)
    have e2 := Finset.card_sdiff_add_card_eq_card (Finset.inter_subset_right : A ∩ B ⊆ B)
    omega
  rw [nsmul_eq_mul] at h1 h2
  have h3' : ((A \ (A ∩ B)).card : ℝ) ≤ (B \ (A ∩ B)).card := by exact_mod_cast h3
  have : ((A \ (A ∩ B)).card : ℝ) * (1 / (3 * n)) ≤ (B \ (A ∩ B)).card * (1 / (3 * n)) :=
    mul_le_mul_of_nonneg_right h3' (by positivity)
  linarith

/-! Repeats, records and the exceptional reciprocal -/

/-- A repeat `x_i = x_j` with `i < j` makes the later orbit periodic: every
later state is one of `x_i, …, x_{j-1}`. -/
theorem orbit_repeat {m i j : ℕ} (hij : i < j) (heq : orbit m i = orbit m j) :
    ∀ t, i ≤ t → ∃ k, i ≤ k ∧ k < j ∧ orbit m t = orbit m k := by
  intro t
  induction t using Nat.strong_induction_on with
  | _ t ih =>
    intro hit
    by_cases htj : t < j
    · exact ⟨t, hit, htj, rfl⟩
    · have h1 : orbit m ((t - j) + j) = orbit m ((t - j) + i) := by
        rw [orbit_add, orbit_add, heq]
      rw [show t - j + j = t by omega, show t - j + i = t - (j - i) by omega] at h1
      obtain ⟨k, hk1, hk2, hk3⟩ := ih (t - (j - i)) (by omega) (by omega)
      exact ⟨k, hk1, hk2, h1.trans hk3⟩

/-- A prefix ending at a strict record has no repeat. -/
theorem injOn_of_record {m n : ℕ} (hr : IsStrictRecord m n) :
    Set.InjOn (orbit m) (Finset.range n) := by
  intro a ha b hb hab
  simp only [Finset.coe_range, Set.mem_Iio] at ha hb
  by_contra hne
  rcases lt_or_gt_of_ne hne with h | h
  · obtain ⟨k, -, hk, hx⟩ := orbit_repeat h hab n (by omega)
    have := hr k (by omega); omega
  · obtain ⟨k, -, hk, hx⟩ := orbit_repeat h hab.symm n (by omega)
    have := hr k (by omega); omega

/-- An unbounded orbit never repeats. -/
theorem injective_of_unbounded {m : ℕ} (hu : ¬ BoundedOrbit m) : Function.Injective (orbit m) := by
  intro a b hab
  by_contra hne
  apply hu
  wlog h : a < b generalizing a b
  · exact this hab.symm (Ne.symm hne) (by omega)
  refine ⟨∑ k ∈ Finset.range b, orbit m k, fun t => ?_⟩
  have hle : ∀ k < b, orbit m k ≤ ∑ k ∈ Finset.range b, orbit m k := fun k hk =>
    Finset.single_le_sum (fun _ _ => Nat.zero_le _) (Finset.mem_range.2 hk)
  by_cases ht : t < b
  · exact hle t ht
  · obtain ⟨k, -, hk, hx⟩ := orbit_repeat h hab t (by omega)
    rw [hx]; exact hle k hk

theorem not_three_dvd_collatzT {x : ℕ} (h : ¬ 3 ∣ x) : ¬ 3 ∣ collatzT x := by
  unfold collatzT; split_ifs <;> omega

theorem not_three_dvd_collatzT_odd {x : ℕ} (h : x % 2 = 1) : ¬ 3 ∣ collatzT x := by
  rw [collatzT_of_odd h]; omega

/-- After the first odd step no state is divisible by 3. -/
theorem not_three_dvd_after {m a : ℕ} (h : orbit m a % 2 = 1) :
    ∀ t, ¬ 3 ∣ orbit m (a + 1 + t) := by
  intro t
  induction t with
  | zero => rw [add_zero, orbit_succ]; exact not_three_dvd_collatzT_odd h
  | succ t ih => rw [← add_assoc, orbit_succ]; exact not_three_dvd_collatzT ih

theorem not_three_dvd_orbit {m : ℕ} (h : ¬ 3 ∣ m) (t : ℕ) : ¬ 3 ∣ orbit m t := by
  induction t with
  | zero => exact h
  | succ t ih => rw [orbit_succ]; exact not_three_dvd_collatzT ih

/-- The exceptional part of `S_n`: the odd inputs divisible by 3. -/
noncomputable def excSum (m n : ℕ) : ℝ :=
  ∑ j ∈ ((Finset.range n).filter (fun j => orbit m j % 2 = 1)).filter (fun j => 3 ∣ orbit m j),
    (1 : ℝ) / orbit m j

/-- At most one odd input is divisible by 3, and its reciprocal is at most 1/3. -/
theorem excSum_le {m : ℕ} (hm : 0 < m) (n : ℕ) : excSum m n ≤ 1 / 3 := by
  unfold excSum
  set s := ((Finset.range n).filter (fun j => orbit m j % 2 = 1)).filter
    (fun j => 3 ∣ orbit m j)
  have hcard : s.card ≤ 1 := Finset.card_le_one.2 fun a ha b hb => by
    simp only [s, Finset.mem_filter, Finset.mem_range] at ha hb
    by_contra hne
    rcases lt_or_gt_of_ne hne with h | h
    · have := not_three_dvd_after ha.1.2 (b - a - 1)
      rw [show a + 1 + (b - a - 1) = b by omega] at this
      exact this hb.2
    · have := not_three_dvd_after hb.1.2 (a - b - 1)
      rw [show b + 1 + (a - b - 1) = a by omega] at this
      exact this ha.2
  have hterm : ∀ j ∈ s, (1 : ℝ) / orbit m j ≤ 1 / 3 := fun j hj => by
    simp only [s, Finset.mem_filter] at hj
    have : 3 ≤ orbit m j := Nat.le_of_dvd (orbit_pos hm j) hj.2
    exact one_div_le_one_div_of_le (by norm_num) (by exact_mod_cast this)
  calc _ ≤ s.card • ((1 : ℝ) / 3) := Finset.sum_le_card_nsmul _ _ _ hterm
    _ ≤ 1 / 3 := by
      rw [nsmul_eq_mul]
      have : (s.card : ℝ) ≤ 1 := by exact_mod_cast hcard
      nlinarith

/-- There is no exceptional reciprocal if 3 does not divide `m`. -/
theorem excSum_eq_zero {m : ℕ} (h3 : ¬ 3 ∣ m) (n : ℕ) : excSum m n = 0 :=
  Finset.sum_eq_zero fun j hj => absurd (Finset.mem_filter.1 hj).2 (not_three_dvd_orbit h3 j)

/-- The odd nonmultiples of 3 among the inputs before time `n`. -/
def unitInputs (m n : ℕ) : Finset ℕ :=
  (((Finset.range n).filter (fun j => orbit m j % 2 = 1)).filter
    (fun j => ¬ 3 ∣ orbit m j)).image (orbit m)

theorem mem_unitInputs {m n k : ℕ} (hk : k ∈ unitInputs m n) :
    ∃ j < n, orbit m j = k ∧ k % 2 = 1 ∧ k % 3 ≠ 0 := by
  simp only [unitInputs, Finset.mem_image, Finset.mem_filter, Finset.mem_range] at hk
  obtain ⟨j, ⟨⟨hj, ho⟩, h3⟩, rfl⟩ := hk
  exact ⟨j, hj, rfl, ho, by omega⟩

theorem card_unitInputs_le (m n : ℕ) : (unitInputs m n).card ≤ n :=
  Finset.card_image_le.trans ((Finset.card_filter_le _ _).trans
    ((Finset.card_filter_le _ _).trans (Finset.card_range n).le))

/-- On a nonrepeating prefix, `S_n` splits into the exceptional part and
a sum over distinct odd nonmultiples of 3. -/
theorem recipSum_le {m n : ℕ} (hinj : Set.InjOn (orbit m) (Finset.range n)) :
    recipSum m n ≤ excSum m n + ∑ k ∈ unitInputs m n, (1 : ℝ) / k := by
  unfold recipSum excSum unitInputs
  rw [← Finset.sum_filter_add_sum_filter_not _ (fun j => 3 ∣ orbit m j), Finset.sum_image]
  intro a ha b hb hab
  simp only [Finset.coe_filter, Finset.mem_filter, Finset.mem_range] at ha hb
  exact hinj (by simp [ha.1.1]) (by simp [hb.1.1]) hab

/-! The record consumer -/

/-- The record bound with the exceptional reciprocal bounded by `e`:
`h_n >= exp(-(5/12)(e+1)) m^{-5/4} x_n^{1/9}` at every strict record. -/
theorem recordBound_of_exc {m : ℕ} (hm : 0 < m) {e : ℝ} (he : ∀ n, excSum m n ≤ e) :
    recordBound m (-(5 / 12) * (e + 1)) := by
  intro n hn hr
  have hinj := injOn_of_record hr
  have hxR : (0 : ℝ) < orbit m n := by exact_mod_cast orbit_pos hm n
  have hmR : (0 : ℝ) < m := by exact_mod_cast hm
  have hsub : unitInputs m n ⊆ units6 (orbit m n) := fun k hk => by
    obtain ⟨j, hj, rfl, h2, h3⟩ := mem_unitInputs hk
    have := hr j hj
    simp only [units6, Finset.mem_filter, Finset.mem_range]
    exact ⟨by omega, h2, h3⟩
  have hU : ∑ k ∈ unitInputs m n, (1 : ℝ) / k ≤ 1 + Real.log (orbit m n) / 3 :=
    (Finset.sum_le_sum_of_subset_of_nonneg hsub (fun _ _ _ => by positivity)).trans
      (sum_units6_le (orbit_pos hm n))
  have hS := recipSum_le hinj
  have hθ := log_theta_le hm n
  have hE := log_energy hm n
  have hen := he n
  have hlhs : 0 < Real.exp (-(5 / 12) * (e + 1)) * (m : ℝ) ^ (-(5 / 4 : ℝ)) *
      (orbit m n : ℝ) ^ ((1 : ℝ) / 9) := by positivity
  rw [← Real.log_le_log_iff hlhs (energy_pos hm n),
    Real.log_mul (by positivity) (by positivity), Real.log_mul (by positivity) (by positivity),
    Real.log_exp, Real.log_rpow hmR, Real.log_rpow hxR]
  linarith

/-- Bounding `h` bounds every record, hence every state. -/
theorem supBound_of_record {m : ℕ} (hm : 0 < m) {c : ℝ} (hrec : recordBound m c) :
    supBound m (-9 * c) := by
  classical
  intro C hC n
  have hmR : (0 : ℝ) < m := by exact_mod_cast hm
  set M := max (m : ℝ) (Real.exp (-9 * c) * C ^ 9 * (m : ℝ) ^ ((45 : ℝ) / 4))
  by_contra hcon
  push Not at hcon
  have hex : ∃ k, M < orbit m k := ⟨n, hcon⟩
  have hk : M < orbit m (Nat.find hex) := Nat.find_spec hex
  have hmin : ∀ j < Nat.find hex, (orbit m j : ℝ) ≤ M := fun j hj =>
    not_lt.1 (Nat.find_min hex hj)
  have hk0 : Nat.find hex ≠ 0 := by
    intro h0
    rw [h0, orbit_zero] at hk
    exact absurd hk (not_lt.2 (le_max_left _ _))
  have hrk : IsStrictRecord m (Nat.find hex) := fun j hj => by
    exact_mod_cast lt_of_le_of_lt (hmin j hj) hk
  have hb := (hrec _ (by omega) hrk).trans (hC _)
  have hxR : (0 : ℝ) < orbit m (Nat.find hex) := by exact_mod_cast orbit_pos hm _
  have hpos : 0 < Real.exp c * (m : ℝ) ^ (-(5 / 4 : ℝ)) *
      (orbit m (Nat.find hex) : ℝ) ^ ((1 : ℝ) / 9) := by positivity
  have hC0 : 0 < C := lt_of_lt_of_le hpos hb
  have hlog := Real.log_le_log hpos hb
  rw [Real.log_mul (by positivity) (by positivity), Real.log_mul (by positivity) (by positivity),
    Real.log_exp, Real.log_rpow hmR, Real.log_rpow hxR] at hlog
  have hx : (orbit m (Nat.find hex) : ℝ) ≤
      Real.exp (-9 * c) * C ^ 9 * (m : ℝ) ^ ((45 : ℝ) / 4) := by
    rw [← Real.log_le_log_iff hxR (by positivity),
      Real.log_mul (by positivity) (by positivity), Real.log_mul (by positivity) (by positivity),
      Real.log_exp, Real.log_pow, Real.log_rpow hmR]
    push_cast
    linarith
  exact absurd (lt_of_lt_of_le hk (hx.trans (le_max_right _ _))) (lt_irrefl _)

/-! Records of an unbounded orbit -/

/-- An unbounded orbit has arbitrarily late strict records. -/
theorem exists_record_ge {m : ℕ} (hu : ¬ BoundedOrbit m) (N : ℕ) :
    ∃ n, N ≤ n ∧ 1 ≤ n ∧ IsStrictRecord m n := by
  classical
  set M := ∑ k ∈ Finset.range (N + 1), orbit m k
  have hex : ∃ k, M < orbit m k := by
    by_contra h
    push Not at h
    exact hu ⟨M, h⟩
  have hn : M < orbit m (Nat.find hex) := Nat.find_spec hex
  have hmin : ∀ k < Nat.find hex, orbit m k ≤ M := fun k hk => not_lt.1 (Nat.find_min hex hk)
  have hle : ∀ k ≤ N, orbit m k ≤ M := fun k hk =>
    Finset.single_le_sum (fun _ _ => Nat.zero_le _) (Finset.mem_range.2 (by omega))
  have hNn : N < Nat.find hex := by
    by_contra h
    push Not at h
    exact absurd (hle _ h) (not_le.2 hn)
  exact ⟨Nat.find hex, hNn.le, by omega, fun j hj => lt_of_le_of_lt (hmin j hj) hn⟩

/-- At a strict record of a nonrepeating orbit, `x_n >= n + 1`. -/
theorem succ_le_of_record {m n : ℕ} (hm : 0 < m) (hinj : Function.Injective (orbit m))
    (hr : IsStrictRecord m n) : n + 1 ≤ orbit m n := by
  have hsub : (Finset.range (n + 1)).image (orbit m) ⊆ Finset.Icc 1 (orbit m n) := fun k hk => by
    simp only [Finset.mem_image, Finset.mem_range] at hk
    obtain ⟨j, hj, rfl⟩ := hk
    have := orbit_pos hm j
    rcases Nat.lt_or_ge j n with h | h
    · have := hr j h; simp only [Finset.mem_Icc]; omega
    · obtain rfl : j = n := by omega
      simp only [Finset.mem_Icc]; omega
  have := Finset.card_le_card hsub
  rw [Finset.card_image_of_injective _ hinj] at this
  simpa using this

/-! The occupation consumer -/

theorem sqrt_step {c : ℝ} (hc : 0 ≤ c) :
    2 / 3 * (c + 1) * Real.sqrt (c + 1) ≤ Real.sqrt (c + 1) + 2 / 3 * c * Real.sqrt c := by
  have ha : 0 ≤ Real.sqrt c := Real.sqrt_nonneg _
  have hab : Real.sqrt c ≤ Real.sqrt (c + 1) := Real.sqrt_le_sqrt (by linarith)
  have ha2 : Real.sqrt c ^ 2 = c := Real.sq_sqrt hc
  have hb2 : Real.sqrt (c + 1) ^ 2 = c + 1 := Real.sq_sqrt (by linarith)
  set a := Real.sqrt c
  set b := Real.sqrt (c + 1)
  rw [← hb2, ← ha2]
  have h1 : b ^ 2 - a ^ 2 = 1 := by rw [ha2, hb2]; ring
  have key : b = b * (b ^ 2 - a ^ 2) := by rw [h1, mul_one]
  nlinarith [mul_nonneg (sq_nonneg (b - a)) (by linarith : 0 ≤ b + 2 * a)]

/-- `H` distinct positive integers have `sum sqrt >= (2/3) H^{3/2}`. -/
theorem sum_sqrt_ge (S : Finset ℕ) (hS : ∀ k ∈ S, 1 ≤ k) :
    2 / 3 * (S.card : ℝ) * Real.sqrt S.card ≤ ∑ k ∈ S, Real.sqrt k := by
  induction S using Finset.induction_on_max with
  | empty => simp
  | insert a s ha ih =>
    have hs : ∀ k ∈ s, 1 ≤ k := fun k hk => hS k (Finset.mem_insert_of_mem hk)
    have hnot : a ∉ s := fun h => lt_irrefl a (ha a h)
    rw [Finset.card_insert_of_notMem hnot, Finset.sum_insert hnot]
    have hcard : s.card + 1 ≤ a := by
      have hsub : s ⊆ Finset.Ico 1 a := fun k hk => Finset.mem_Ico.2 ⟨hs k hk, ha k hk⟩
      have := Finset.card_le_card hsub
      have ha1 := hS a (Finset.mem_insert_self a s)
      simp only [Nat.card_Ico] at this
      omega
    have h1 : Real.sqrt ((s.card : ℝ) + 1) ≤ Real.sqrt a :=
      Real.sqrt_le_sqrt (by exact_mod_cast hcard)
    have h2 := sqrt_step (c := (s.card : ℝ)) (by positivity)
    have h3 := ih hs
    push_cast
    linarith

/-- The occupation bound with the exceptional reciprocal bounded by `e`. -/
theorem occupationBound_of_exc {m : ℕ} (hm : 0 < m) {e : ℝ} (he : ∀ n, excSum m n ≤ e) :
    occupationBound m (-(5 / 6) * (e + 1)) := by
  intro hu H hH
  have hinj := injective_of_unbounded hu
  have hmR : (0 : ℝ) < m := by exact_mod_cast hm
  have hHR : (0 : ℝ) < H := by exact_mod_cast hH
  set K : ℝ := Real.exp (-(5 / 6) * (e + 1)) * (m : ℝ) ^ (-(5 / 2 : ℝ)) *
    (3 * H : ℝ) ^ (-(5 / 18 : ℝ)) with hK
  have hterm : ∀ n ∈ Finset.Icc 1 H, K * Real.sqrt (orbit m n) ≤ energy m n ^ 2 := by
    intro n hn
    obtain ⟨hn1, hnH⟩ := Finset.mem_Icc.1 hn
    have hxR : (0 : ℝ) < orbit m n := by exact_mod_cast orbit_pos hm n
    have hnR : (0 : ℝ) < n := by exact_mod_cast hn1
    have hU : ∑ k ∈ unitInputs m n, (1 : ℝ) / k ≤ 1 + Real.log (3 * n) / 3 := by
      have := (sum_recip_le_units6 (fun k hk => by
        obtain ⟨_, _, _, h⟩ := mem_unitInputs hk
        exact h)
        (card_unitInputs_le m n) hn1).trans (sum_units6_le (X := 3 * n) (by omega))
      push_cast at this
      exact this
    have hS := recipSum_le (hinj.injOn (s := (Finset.range n : Set ℕ)))
    have hθ := log_theta_le hm n
    have hE := log_energy hm n
    have hen := he n
    have hlog3 : Real.log (3 * n) ≤ Real.log (3 * H) :=
      Real.log_le_log (by positivity) (by gcongr)
    rw [← Real.log_le_log_iff (by positivity) (pow_pos (energy_pos hm n) 2), Real.log_pow,
      hK, Real.log_mul (by positivity) (by positivity), Real.log_mul (by positivity) (by positivity),
      Real.log_mul (by positivity) (by positivity), Real.log_exp, Real.log_rpow hmR,
      Real.log_rpow (by positivity), Real.log_sqrt hxR.le]
    push_cast
    linarith
  have hsqrt : 2 / 3 * (H : ℝ) * Real.sqrt H ≤ ∑ n ∈ Finset.Icc 1 H, Real.sqrt (orbit m n) := by
    have := sum_sqrt_ge ((Finset.Icc 1 H).image (orbit m)) (fun k hk => by
      obtain ⟨j, -, rfl⟩ := Finset.mem_image.1 hk
      exact orbit_pos hm j)
    rw [Finset.card_image_of_injective _ hinj, Finset.sum_image (fun a _ b _ h => hinj h),
      Nat.card_Icc] at this
    simpa using this
  have hsum : K * (2 / 3 * (H : ℝ) * Real.sqrt H) ≤ ∑ n ∈ Finset.Icc 1 H, energy m n ^ 2 := by
    calc K * (2 / 3 * (H : ℝ) * Real.sqrt H)
        ≤ K * ∑ n ∈ Finset.Icc 1 H, Real.sqrt (orbit m n) := by
          gcongr
      _ = ∑ n ∈ Finset.Icc 1 H, K * Real.sqrt (orbit m n) := Finset.mul_sum _ _ _
      _ ≤ ∑ n ∈ Finset.Icc 1 H, energy m n ^ 2 := Finset.sum_le_sum hterm
  refine le_of_eq_of_le ?_ hsum
  rw [hK, Real.mul_rpow (by norm_num) hHR.le, Real.sqrt_eq_rpow,
    show ((11 : ℝ) / 9) = -(5 / 18) + 1 + 1 / 2 by norm_num, Real.rpow_add hHR,
    Real.rpow_add hHR, Real.rpow_one]
  ring

/-! Bounded orbits: the cycle contraction -/

theorem oddCount_mono (m : ℕ) : Monotone (oddCount m) := fun _ _ hab =>
  Finset.card_le_card (Finset.filter_subset_filter _ (Finset.range_mono hab))

theorem orbit_periodic {m i p : ℕ} (h : orbit m (i + p) = orbit m i) (t : ℕ) (ht : i ≤ t) :
    orbit m (t + p) = orbit m t := by
  have e1 : t + p = (t - i) + (i + p) := by omega
  have e2 : t = (t - i) + i := by omega
  rw [e1, orbit_add, h, ← orbit_add, ← e2]

/-- Along the cycle the odd count gains the same `c` every period. -/
theorem oddCount_shift {m i p : ℕ} (h : orbit m (i + p) = orbit m i) (t : ℕ) (ht : i ≤ t) :
    oddCount m (t + p) = oddCount m t + (oddCount m (i + p) - oddCount m i) := by
  induction t, ht using Nat.le_induction with
  | base => have := oddCount_mono m (Nat.le_add_right i p); omega
  | succ t ht ih =>
    rw [show t + 1 + p = (t + p) + 1 by ring, oddCount_succ, oddCount_succ, ih,
      orbit_periodic h t ht]
    ring

theorem exists_odd_of_oddCount_lt {m a b : ℕ} (hab : a ≤ b) (hlt : oddCount m a < oddCount m b) :
    ∃ s, a ≤ s ∧ s < b ∧ orbit m s % 2 = 1 := by
  induction b, hab using Nat.le_induction with
  | base => omega
  | succ b hab ih =>
    rw [oddCount_succ] at hlt
    by_cases hs : orbit m b % 2 = 1
    · exact ⟨b, hab, by omega, hs⟩
    · rw [ite_eq_right hs] at hlt
      obtain ⟨s, h1, h2, h3⟩ := ih (by omega)
      exact ⟨s, h1, by omega, h3⟩

theorem lam_eq {m : ℕ} (hm : 0 < m) (n : ℕ) : lam m n = orbit m n / theta m n := by
  have hx : (0 : ℝ) < orbit m n := by exact_mod_cast orbit_pos hm n
  have hl := lam_pos m n
  unfold theta
  field_simp

/-- A bounded orbit has `h_n -> 0`: it is eventually periodic, the total
coefficient of a positive cycle is `< 1`, and `h_n <= lambda_n^{1/4} / m`. -/
theorem tendsto_energy_of_bounded {m : ℕ} (hm : 0 < m) (hb : BoundedOrbit m) :
    Tendsto (energy m) atTop (𝓝 0) := by
  obtain ⟨B, hB⟩ := hb
  obtain ⟨i, j, hij, heq⟩ : ∃ i j, i < j ∧ orbit m i = orbit m j := by
    have hmaps : Set.MapsTo (orbit m) (Finset.range (B + 2) : Set ℕ) (Finset.range (B + 1)) :=
      fun a _ => Finset.mem_range.2 (Nat.lt_succ_of_le (hB a))
    obtain ⟨a, -, b, -, hne, hab⟩ :=
      Finset.exists_ne_map_eq_of_card_lt_of_maps_to (by simp) hmaps
    rcases lt_or_gt_of_ne hne with h | h
    · exact ⟨a, b, h, hab⟩
    · exact ⟨b, a, h, hab.symm⟩
  set p := j - i with hpdef
  have hp : 0 < p := by omega
  have hper : orbit m (i + p) = orbit m i := by rw [show i + p = j by omega]; exact heq.symm
  set c := oddCount m (i + p) - oddCount m i with hcdef
  set μ : ℝ := (3 : ℝ) ^ c / 2 ^ p with hμdef
  have hμ0 : 0 ≤ μ := by positivity
  have hshift : ∀ t, i ≤ t → lam m (t + p) = μ * lam m t := fun t ht => by
    unfold lam
    rw [oddCount_shift hper t ht, pow_add, pow_add, hμdef, ← hcdef]
    field_simp
  have hμ1 : μ < 1 := by
    rcases Nat.eq_zero_or_pos c with hc | hc
    · rw [hμdef, hc, pow_zero]
      have : (2 : ℝ) ≤ 2 ^ p := by
        calc (2 : ℝ) = 2 ^ 1 := by norm_num
          _ ≤ 2 ^ p := pow_le_pow_right₀ (by norm_num) hp
      rw [div_lt_one (by positivity)]
      linarith
    · obtain ⟨s, hs1, hs2, hs3⟩ :=
        exists_odd_of_oddCount_lt (m := m) (Nat.le_add_right i p) (by omega)
      have hθs : theta m s < theta m (s + 1) := by
        rw [theta_succ_odd hs3]
        have := theta_pos hm s
        have : (0 : ℝ) < 1 / (3 * (orbit m s : ℝ)) := by
          have : (0 : ℝ) < orbit m s := by exact_mod_cast orbit_pos hm s
          positivity
        nlinarith
      have hθ : theta m i < theta m (i + p) :=
        lt_of_le_of_lt (theta_mono hm hs1) (lt_of_lt_of_le hθs (theta_mono hm (by omega)))
      have hxR : (0 : ℝ) < orbit m i := by exact_mod_cast orbit_pos hm i
      have hlt : lam m (i + p) < lam m i := by
        rw [lam_eq hm, lam_eq hm, hper]
        exact div_lt_div_of_pos_left hxR (theta_pos hm i) hθ
      rw [hshift i le_rfl] at hlt
      have := lam_pos m i
      nlinarith
  have hiter : ∀ k r, lam m (i + r + p * k) = μ ^ k * lam m (i + r) := by
    intro k r
    induction k with
    | zero => simp
    | succ k ih =>
      rw [show i + r + p * (k + 1) = (i + r + p * k) + p by ring, hshift _ (by omega), ih]
      ring
  set L := ∑ r ∈ Finset.range p, lam m (i + r)
  have hmR : (0 : ℝ) < m := by exact_mod_cast hm
  have hbound : ∀ n, i ≤ n → energy m n ≤ (μ ^ ((n - i) / p) * L) ^ ((1 : ℝ) / 4) / m := by
    intro n hn
    have hn' : n = i + (n - i) % p + p * ((n - i) / p) := by
      have := Nat.mod_add_div (n - i) p
      omega
    have hlam : lam m n = μ ^ ((n - i) / p) * lam m (i + (n - i) % p) := by
      conv_lhs => rw [hn']
      exact hiter _ _
    have hL : lam m (i + (n - i) % p) ≤ L :=
      Finset.single_le_sum (f := fun r => lam m (i + r)) (fun _ _ => (lam_pos m _).le)
        (Finset.mem_range.2 (Nat.mod_lt _ hp))
    have hlamL : lam m n ≤ μ ^ ((n - i) / p) * L := by
      rw [hlam]; exact mul_le_mul_of_nonneg_left hL (by positivity)
    have hl := lam_pos m n
    unfold energy
    calc lam m n ^ ((1 : ℝ) / 4) / theta m n ≤ lam m n ^ ((1 : ℝ) / 4) / m := by
          gcongr
          exact m_le_theta hm n
      _ ≤ (μ ^ ((n - i) / p) * L) ^ ((1 : ℝ) / 4) / m := by
          gcongr
  have hk : Tendsto (fun n => (n - i) / p) atTop atTop := by
    refine Filter.tendsto_atTop_atTop.2 fun K => ⟨i + K * p, fun n hn => ?_⟩
    exact (Nat.le_div_iff_mul_le hp).2 (Nat.le_sub_of_add_le' hn)
  have hlim : Tendsto (fun n => (μ ^ ((n - i) / p) * L) ^ ((1 : ℝ) / 4) / m) atTop (𝓝 0) := by
    have h1 : Tendsto (fun n => μ ^ ((n - i) / p) * L) atTop (𝓝 0) := by
      have := ((tendsto_pow_atTop_nhds_zero_of_lt_one hμ0 hμ1).comp hk).mul_const L
      simpa using this
    have h2 := (h1.rpow_const (Or.inr (by norm_num : (0 : ℝ) ≤ 1 / 4))).div_const (m : ℝ)
    simpa using h2
  exact tendsto_of_tendsto_of_tendsto_of_le_of_le' tendsto_const_nhds hlim
    (Eventually.of_forall fun n => (energy_pos hm n).le) (eventually_atTop.2 ⟨i, hbound⟩)

/-! The two consumers of the occupation and record bounds -/

/-- `h_n^2 = o(n^{2/9})` excludes an unbounded orbit. -/
theorem bounded_of_isLittleO {m : ℕ} (hm : 0 < m)
    (h : (fun n => energy m n ^ 2) =o[atTop] (fun n : ℕ => (n : ℝ) ^ ((2 : ℝ) / 9))) :
    BoundedOrbit m := by
  by_contra hu
  have hrec := recordBound_of_exc hm (fun n => excSum_le hm n)
  set c0 := Real.exp (-(5 / 12) * (1 / 3 + 1)) * (m : ℝ) ^ (-(5 / 4 : ℝ)) with hc0def
  have hc0 : 0 < c0 := by positivity
  obtain ⟨N, hN⟩ := eventually_atTop.1 (h.def (by positivity : 0 < c0 ^ 2 / 2))
  obtain ⟨n, hNn, hn1, hr⟩ := exists_record_ge hu N
  have hb := hN n hNn
  have hrb := hrec n hn1 hr
  have hxn := succ_le_of_record hm (injective_of_unbounded hu) hr
  have hnR : (0 : ℝ) < n := by exact_mod_cast hn1
  have h1 : c0 * (n : ℝ) ^ ((1 : ℝ) / 9) ≤ energy m n := by
    refine le_trans ?_ hrb
    rw [hc0def]
    gcongr
    exact_mod_cast (by omega : n ≤ orbit m n)
  have h2 : c0 ^ 2 * (n : ℝ) ^ ((2 : ℝ) / 9) ≤ energy m n ^ 2 := by
    have e : (n : ℝ) ^ ((2 : ℝ) / 9) = ((n : ℝ) ^ ((1 : ℝ) / 9)) ^ 2 := by
      rw [← Real.rpow_natCast, ← Real.rpow_mul hnR.le]
      norm_num
    rw [e, ← mul_pow]
    exact pow_le_pow_left₀ (by positivity) h1 2
  rw [Real.norm_of_nonneg (by positivity), Real.norm_of_nonneg (by positivity)] at hb
  have : 0 < c0 ^ 2 * (n : ℝ) ^ ((2 : ℝ) / 9) := by positivity
  linarith

/-- A zero lower limit of `H^{-11/9} sum_{n=1}^H h_n^2` excludes an
unbounded orbit. -/
theorem bounded_of_liminf {m : ℕ} (hm : 0 < m)
    (h : ∀ ε : ℝ, 0 < ε → ∃ᶠ H : ℕ in atTop,
      (H : ℝ) ^ (-(11 / 9 : ℝ)) * ∑ n ∈ Finset.Icc 1 H, energy m n ^ 2 < ε) :
    BoundedOrbit m := by
  by_contra hu
  have hocc := occupationBound_of_exc hm (fun n => excSum_le hm n) hu
  set c1 := (2 / 3 : ℝ) * Real.exp (-(5 / 6) * (1 / 3 + 1)) * (3 : ℝ) ^ (-(5 / 18 : ℝ)) *
    (m : ℝ) ^ (-(5 / 2 : ℝ)) with hc1def
  have hc1 : 0 < c1 := by positivity
  obtain ⟨H, hlt, hH1⟩ := ((h c1 hc1).and_eventually (eventually_ge_atTop 1)).exists
  have hb := hocc H hH1
  have hHR : (0 : ℝ) < H := by exact_mod_cast hH1
  have : c1 ≤ (H : ℝ) ^ (-(11 / 9 : ℝ)) * ∑ n ∈ Finset.Icc 1 H, energy m n ^ 2 := by
    calc c1 = (H : ℝ) ^ (-(11 / 9 : ℝ)) * (c1 * (H : ℝ) ^ ((11 : ℝ) / 9)) := by
          rw [Real.rpow_neg hHR.le]
          have : (0 : ℝ) < (H : ℝ) ^ ((11 : ℝ) / 9) := by positivity
          field_simp
      _ ≤ _ := by gcongr
  linarith

/-! The claim -/

theorem claim : statement := by
  intro m hm
  have hrec : recordBound m (-5 / 9) := by
    have := recordBound_of_exc hm (fun n => excSum_le hm n)
    convert this using 2; norm_num
  have hsup : supBound m 5 := by
    have := supBound_of_record hm hrec
    convert this using 2; norm_num
  have hlim := tendsto_energy_of_bounded (m := m) hm
  refine ⟨hrec, hsup, hlim, ⟨fun ⟨C, hC⟩ => ?_, fun hb => ?_⟩, ?_, bounded_of_isLittleO hm,
    bounded_of_liminf hm, fun h3 => ⟨?_, ?_, ?_⟩⟩
  · refine ⟨⌈max (m : ℝ) (Real.exp 5 * C ^ 9 * (m : ℝ) ^ ((45 : ℝ) / 4))⌉₊, fun n => ?_⟩
    exact_mod_cast (hsup C hC n).trans (Nat.le_ceil _)
  · obtain ⟨C, hC⟩ := (hlim hb).bddAbove_range
    exact ⟨C, fun n => hC ⟨n, rfl⟩⟩
  · have := occupationBound_of_exc hm (fun n => excSum_le hm n)
    convert this using 2; norm_num
  · have := recordBound_of_exc hm (e := 0) (fun n => (excSum_eq_zero h3 n).le)
    convert this using 2; norm_num
  · have := supBound_of_record hm (recordBound_of_exc hm (e := 0) (fun n => (excSum_eq_zero h3 n).le))
    convert this using 2; norm_num
  · have := occupationBound_of_exc hm (e := 0) (fun n => (excSum_eq_zero h3 n).le)
    convert this using 2; norm_num

end Collatz.L10427
