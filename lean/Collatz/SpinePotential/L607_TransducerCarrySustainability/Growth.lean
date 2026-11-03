/-
Collatz/SpinePotential/L607_TransducerCarrySustainability/Growth.lean --
claim L607, D1, D2, N1, N2 and N21.1: the growth law, the scale law,
length classes, the offset criterion, and the deficit-height identity.

The growth law is the one-step length identity (the append-1 law at odd
steps, the offset's length drop at even steps) summed along the orbit;
the scale law reads `r^(m-1) ≤ x ≤ 2 r^m - 2` off the length classes
and the class-start bounds, and transfers divergence to the deficit
through the monotone, unbounded length `ell`.
-/
import Collatz.SpinePotential.L607_TransducerCarrySustainability.Basic

namespace Collatz.L607

open Filter

/-! ### The one-step length identity and the growth law -/

/-- One `T`-step changes the length by the append-1 law at an odd
value and by minus the offset at an even value. -/
theorem afsLen_collatzT_add (x : ℕ) :
    afsLen (collatzT x) + (if x % 2 = 0 then afsOffset x else 0) =
      afsLen x + (if x % 2 = 1 then 1 else 0) := by
  rcases Nat.mod_two_eq_zero_or_one x with hx | hx
  · have h := afsOffset_add_afsLen_half hx
    rw [collatzT_of_even hx]
    split_ifs <;> omega
  · have h := afsLen_collatzT_of_odd hx
    split_ifs <;> omega

private theorem growth_afsOddCount_succ (n t : ℕ) :
    afsOddCount n (t + 1) =
      afsOddCount n t + (if collatzT^[t] n % 2 = 1 then 1 else 0) := by
  unfold afsOddCount
  rw [Finset.range_add_one, Finset.filter_insert]
  split_ifs with h
  · rw [Finset.card_insert_of_notMem (by simp)]
  · rfl

private theorem growth_afsOffsetSpend_succ (n t : ℕ) :
    afsOffsetSpend n (t + 1) = afsOffsetSpend n t +
      (if collatzT^[t] n % 2 = 0 then afsOffset (collatzT^[t] n) else 0) := by
  unfold afsOffsetSpend
  rw [Finset.range_add_one, Finset.filter_insert]
  split_ifs with h
  · rw [Finset.sum_insert (by simp), Nat.add_comm]
  · rw [Nat.add_zero]

/-- The growth law in `ℕ` form, on every orbit:
`ell(x_t) + sum_{i<E(t)} delta_i = ell(x_0) + O(t)`. -/
theorem afsLen_iterate_add_afsOffsetSpend (n t : ℕ) :
    afsLen (collatzT^[t] n) + afsOffsetSpend n t = afsLen n + afsOddCount n t := by
  induction t with
  | zero => simp [afsOffsetSpend, afsOddCount]
  | succ t ih =>
      have h := afsLen_collatzT_add (collatzT^[t] n)
      rw [Function.iterate_succ_apply', growth_afsOddCount_succ, growth_afsOffsetSpend_succ]
      omega

/-- **D1 (exact growth law).** -/
theorem growthLaw_holds : growthLaw := by
  refine ⟨fun m hm => afsTermCarry_mem hm, afsDigits_two_mul,
    fun x hx => afsDigits_collatzT_of_odd hx, fun n _ t => ?_⟩
  have h := afsLen_iterate_add_afsOffsetSpend n t
  omega

/-! ### The scale law -/

/-- `ell` is unbounded: it tends to infinity. -/
private theorem growth_afsLen_tendsto : Tendsto afsLen atTop atTop :=
  afsLen_mono.tendsto_atTop_atTop fun k => ⟨afsClassStart k, (afsLen_afsClassStart k).ge⟩

/-- Tending to infinity is invariant under `ell`. -/
theorem tendsto_afsLen_comp_iff (y : ℕ → ℕ) :
    Tendsto y atTop atTop ↔ Tendsto (fun t => afsLen (y t)) atTop atTop := by
  refine ⟨fun h => growth_afsLen_tendsto.comp h, fun h => ?_⟩
  rw [tendsto_atTop] at h ⊢
  intro B
  filter_upwards [h (afsLen B + 1)] with t ht
  by_contra hlt
  have := afsLen_mono (le_of_lt (not_le.mp hlt))
  omega

/-- A cast-shifted `ℕ` sequence tends to infinity iff the sequence does. -/
private theorem growth_tendsto_natCast_sub_iff (f : ℕ → ℕ) (c : ℤ) :
    Tendsto (fun t => (f t : ℤ) - c) atTop atTop ↔ Tendsto f atTop atTop := by
  rw [tendsto_atTop, tendsto_atTop]
  constructor
  · intro h b
    filter_upwards [h ((b : ℤ) - c)] with t ht
    have : (b : ℤ) ≤ f t := by linarith
    exact_mod_cast this
  · intro h b
    filter_upwards [h (b + c).toNat] with t ht
    have h1 := Int.self_le_toNat (b + c)
    have h2 : (((b + c).toNat : ℕ) : ℤ) ≤ f t := by exact_mod_cast ht
    linarith

/-- The deficit is the length gain: `Delta(t) = ell(x_t) - ell(x_0)`. -/
theorem afsDeficit_eq (n t : ℕ) :
    afsDeficit n t = (afsLen (collatzT^[t] n) : ℤ) - afsLen n := by
  have h := afsLen_iterate_add_afsOffsetSpend n t
  unfold afsDeficit
  omega

/-- Divergence iff the length tends to infinity iff the deficit does. -/
theorem divergent_iff_tendsto_afsDeficit (n : ℕ) :
    L529.DivergentOrbit n ↔ Tendsto (afsDeficit n) atTop atTop := by
  have h : afsDeficit n = fun t => (afsLen (collatzT^[t] n) : ℤ) - afsLen n :=
    funext (afsDeficit_eq n)
  rw [h, growth_tendsto_natCast_sub_iff (fun t => afsLen (collatzT^[t] n))]
  exact tendsto_afsLen_comp_iff _

/-- C1(10): `r^(m-1) ≤ x ≤ 2 r^m - 2` for `x ≥ 1`, `m = ell(x)`. -/
theorem afsLen_scale {x : ℕ} (hx : 1 ≤ x) :
    ((3 : ℝ) / 2) ^ (afsLen x - 1) ≤ x ∧
      (x : ℝ) ≤ 2 * ((3 : ℝ) / 2) ^ afsLen x - 2 := by
  have hm := one_le_afsLen hx
  have hlo := (afsClassStart_bounds hm).1
  have hhi := (afsClassStart_bounds (Nat.le_add_left 1 (afsLen x))).2
  have h1 : (afsClassStart (afsLen x) : ℝ) ≤ x := by exact_mod_cast afsClassStart_afsLen_le x
  have h2 : (x : ℝ) + 1 ≤ afsClassStart (afsLen x + 1) := by
    exact_mod_cast lt_afsClassStart_afsLen_succ x
  rw [Nat.add_sub_cancel] at hhi
  exact ⟨hlo.trans h1, by linarith⟩

/-- **D2 (scale is height).** -/
theorem scaleLaw_holds : scaleLaw := by
  refine ⟨fun x hx => afsLen_scale hx, fun x hx => ?_, tendsto_afsLen_comp_iff,
    fun n _ => divergent_iff_tendsto_afsDeficit n⟩
  obtain ⟨hlo, hhi⟩ := afsLen_scale hx
  have hm := one_le_afsLen hx
  have hr : (1 : ℝ) < 3 / 2 := by norm_num
  have hxpos : (0 : ℝ) < x := by exact_mod_cast hx
  have hpow : ∀ k : ℕ, Real.logb (3 / 2) (((3 : ℝ) / 2) ^ k) = k := fun k => by
    rw [Real.logb_pow, Real.logb_self_eq_one hr, mul_one]
  constructor
  · -- `x < 2 r^m`, so `log_r x < log_r 2 + m`
    have hlt : (x : ℝ) < 2 * ((3 : ℝ) / 2) ^ afsLen x := by linarith
    have := Real.logb_lt_logb hr hxpos hlt
    rw [Real.logb_mul (by norm_num) (by positivity), hpow] at this
    linarith
  · -- `r^(m-1) ≤ x`, so `m - 1 ≤ log_r x`
    have := Real.logb_le_logb_of_le hr (by positivity) hlo
    rw [hpow, Nat.cast_sub hm, Nat.cast_one] at this
    linarith

/-! ### Length classes and the offset criterion -/

/-- **N1.** -/
theorem lengthClasses_holds : lengthClasses :=
  fun n _ k => afsLen_eq_iff n k

/-- **N2 (the exact offset criterion).** -/
theorem offsetCriterion_holds : offsetCriterion :=
  fun _ hx hx2 =>
    ⟨afsOffset_add_afsLen_half hx, afsOffset_eq_one_iff hx hx2, afsOffset_mem hx hx2⟩

/-! ### The deficit-height identity -/

/-- **N21.1 (the deficit is height).** -/
theorem deficitHeight_holds : deficitHeight := by
  intro n _
  have h : afsDeficit n = fun t => (afsLen (collatzT^[t] n) : ℤ) - afsLen n :=
    funext (afsDeficit_eq n)
  refine ⟨afsDeficit_eq n, ?_, ?_⟩
  · rw [h]
    exact growth_tendsto_natCast_sub_iff (fun t => afsLen (collatzT^[t] n)) _
  · exact (tendsto_afsLen_comp_iff _).symm

end Collatz.L607
