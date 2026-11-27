/-
Collatz/G0Cycles/L2623_OrderedTransportCapacity/Proof.lean -- proof of
claim L2623.

Wiki claim: wiki/theory/g0_cycles/L2623_ordered_transport_capacity (see
Statement.lean for the statement transcription; the card's _proof.md page
carries the prose proof this module renders).

Proof route:

* Index shifts and periodic sums (`outSum_shift`, `outSum_period`,
  `outCarry_add_period`), then the unrolling of the literal unit cycle
  forward (`unroll_out`) and backward (`unroll_in`), and the common
  denominator `D = 2^E - 3^K` with numerators `N_i = C_{i,K}`
  (`y_mul_D`, `Nz_out`, `Nz_row`, `Nz_in`); `D` and `N_i` are odd and `D`
  is prime to six.
* Cylinder calculus: both CRT congruences of the card are equivalent to
  `M_i ∣ r D - N_i` (`isResidue_iff`, via the two unrolling identities),
  so the residue exists (`exists_residue`), and the cylinder is exactly
  `M_i ∣ p D - N_i` (`inClass_iff`); its elements are odd
  (`inClass_odd`).
* Greedy ceiling: `ceilPt` is the least cylinder element above a bound
  (`ceilPt_inClass`, `le_ceilPt`, `ceilPt_le`); the greedy chain is
  strictly increasing by at least two (`greedy_step`) and is coordinatewise
  least among ordered assignments, by induction on rank using parity
  (`greedy_le`). The greedy chain is itself an assignment when every
  value is below its upper endpoint (`exists_admissible`), giving the
  exactness test (`admissible_iff`).
* Record phase: the incoming unrolling at phase 0 gives
  `y_0 (1 - rho) = SUM 3^{j-1} / 2^{B_j} < K / 3`, i.e. `y_0 < H`
  (`ninc_le`, `y_zero_lt_H`); a phase minimizing `3^m / 2^{S_m}` is a
  record phase (`exists_record_phase`).
* Integer cycles: an integer-valued literal cycle is an ordered assignment
  (`no_integer_cycle`), since `y_i D = N_i` puts it in every cylinder.
* Overlap: the row defect of cylinder representatives is divisible by the
  source modulus, since `2^{e_i} M_{i+1} = 2^{e_{i+f}} M_i`
  (`modulus_dvd_shift`, `row_dvd_gen`, `rowDefect_dvd`), and the transported
  coordinates `z_i = (p_i - beta_i) / u_i` in `[1, H)` give the strict
  bounds `R_i = 3 u_i (z_{i+1} - z_i)` and
  `R_{K-1} = 2^{e_{K-1}} [z_0 - rho z_{K-1} - (1 - rho) y_0]`
  (`rowDefect_bounds`).
* Windows: nested moduli make the intersection of the windows
  `f + h <= B` the cylinder `f = h = B - 1` (`window_intersection`).
-/
import Collatz.G0Cycles.L2623_OrderedTransportCapacity.Statement
import Mathlib

namespace Collatz.L2623

/-! Index shifts and sums -/

theorem outSum_succ (e : ℤ → ℕ) (i : ℤ) (f : ℕ) :
    outSum e i (f + 1) = outSum e i f + e (i + f) := by
  simp [outSum, Finset.sum_range_succ]

theorem inSum_succ (e : ℤ → ℕ) (i : ℤ) (j : ℕ) :
    inSum e i (j + 1) = inSum e i j + e (i - 1 - j) := by
  simp [inSum, Finset.sum_range_succ]

theorem outSum_add (e : ℤ → ℕ) (i : ℤ) (a b : ℕ) :
    outSum e i (a + b) = outSum e i a + outSum e (i + a) b := by
  simp only [outSum, Finset.sum_range_add]
  congr 1
  refine Finset.sum_congr rfl fun t _ => ?_
  congr 1
  push_cast
  ring

theorem outSum_shift (e : ℤ → ℕ) (i : ℤ) (f : ℕ) :
    outSum e (i + 1) f + e i = outSum e i f + e (i + f) := by
  induction f with
  | zero => simp [outSum]
  | succ f ih =>
    rw [outSum_succ, outSum_succ]
    have : i + 1 + (f : ℤ) = i + ((f : ℤ) + 1) := by ring
    rw [this]
    have h2 : i + ((f + 1 : ℕ) : ℤ) = i + ((f : ℤ) + 1) := by push_cast; ring
    rw [h2]
    omega

theorem outSum_add_period {K : ℕ} {e : ℤ → ℕ} (hper : ∀ i, e (i + K) = e i)
    (i : ℤ) (f : ℕ) : outSum e (i + K) f = outSum e i f := by
  unfold outSum
  refine Finset.sum_congr rfl fun t _ => ?_
  rw [show i + (K : ℤ) + t = (i + t) + K by ring]
  exact hper _

theorem outSum_period {K : ℕ} {e : ℤ → ℕ} (hper : ∀ i, e (i + K) = e i)
    (i : ℤ) : outSum e i K = outSum e 0 K := by
  have step : ∀ i : ℤ, outSum e (i + 1) K = outSum e i K := by
    intro i
    have := outSum_shift e i K
    have h2 := hper i
    omega
  induction i using Int.induction_on with
  | zero => rfl
  | succ n ih => rw [step, ih]
  | pred n ih =>
    have := step (-(n : ℤ) - 1)
    rw [show -(n : ℤ) - 1 + 1 = -n by ring] at this
    rw [← this]
    exact ih

theorem outCarry_add_period {K : ℕ} {e : ℤ → ℕ} (hper : ∀ i, e (i + K) = e i)
    (i : ℤ) (f : ℕ) : outCarry e (i + K) f = outCarry e i f := by
  induction f with
  | zero => rfl
  | succ f ih => simp only [outCarry, ih, outSum_add_period hper]


/-! Unrolling the literal cycle -/

/-- The numerator `N_i = C_{i,K}` of `y_i` over `D = 2^E - 3^K`. -/
def Nz (e : ℤ → ℕ) (K : ℕ) (i : ℤ) : ℤ := (outCarry e i K : ℤ)

/-- The denominator `D = 2^E - 3^K`. -/
def Dz (e : ℤ → ℕ) (K : ℕ) : ℤ := 2 ^ outSum e 0 K - 3 ^ K

theorem unroll_out {K : ℕ} {e : ℤ → ℕ} {y : ℤ → ℚ} (hy : UnitCycle e K y)
    (i : ℤ) (f : ℕ) :
    (2 : ℚ) ^ outSum e i f * y (i + f) = 3 ^ f * y i + outCarry e i f := by
  induction f with
  | zero => simp [outSum, outCarry]
  | succ f ih =>
    have hrow := hy.2 (i + f)
    have h1 : i + ((f + 1 : ℕ) : ℤ) = i + f + 1 := by push_cast; ring
    rw [h1, outSum_succ, pow_add, mul_assoc, hrow]
    simp only [outCarry]
    push_cast
    linear_combination 3 * ih

theorem y_mul_D {K : ℕ} {e : ℤ → ℕ} (hw : IsWord e K) {y : ℤ → ℚ}
    (hy : UnitCycle e K y) (i : ℤ) :
    y i * (Dz e K : ℚ) = (Nz e K i : ℚ) := by
  have h := unroll_out hy i K
  rw [hy.1 i, outSum_period hw.2.2.1 i] at h
  unfold Dz Nz
  push_cast
  linear_combination h

theorem Nz_out {K : ℕ} {e : ℤ → ℕ} (hw : IsWord e K) {y : ℤ → ℚ}
    (hy : UnitCycle e K y) (i : ℤ) (f : ℕ) :
    (2 : ℤ) ^ outSum e i f * Nz e K (i + f) =
      3 ^ f * Nz e K i + Dz e K * outCarry e i f := by
  have hD := unroll_out hy i f
  have h1 := y_mul_D hw hy i
  have h2 := y_mul_D hw hy (i + f)
  have : ((2 : ℤ) ^ outSum e i f * Nz e K (i + f) : ℤ) =
      ((3 ^ f * Nz e K i + Dz e K * outCarry e i f : ℤ) : ℚ) := by
    push_cast
    rw [← h1, ← h2]
    linear_combination (Dz e K : ℚ) * hD
  exact_mod_cast this

theorem Nz_row {K : ℕ} {e : ℤ → ℕ} (hw : IsWord e K) {y : ℤ → ℚ}
    (hy : UnitCycle e K y) (i : ℤ) :
    (2 : ℤ) ^ e i * Nz e K (i + 1) = 3 * Nz e K i + Dz e K := by
  have := Nz_out hw hy i 1
  simpa [outSum, outCarry] using this

/-- Incoming carries: `Ninc_h = SUM_{j<h} 3^j 2^{B_h - B_{j+1}}`, by recursion. -/
def Ninc (e : ℤ → ℕ) (i : ℤ) : ℕ → ℕ
  | 0 => 0
  | h + 1 => 2 ^ e (i - 1 - h) * Ninc e i h + 3 ^ h

theorem Nz_in {K : ℕ} {e : ℤ → ℕ} (hw : IsWord e K) {y : ℤ → ℚ}
    (hy : UnitCycle e K y) (i : ℤ) (h : ℕ) :
    (2 : ℤ) ^ inSum e i h * Nz e K i =
      3 ^ h * Nz e K (i - h) + Dz e K * Ninc e i h := by
  induction h with
  | zero => simp [inSum, Ninc]
  | succ h ih =>
    have hrow := Nz_row hw hy (i - 1 - h)
    rw [show i - 1 - (h : ℤ) + 1 = i - h by ring] at hrow
    have h1 : i - ((h + 1 : ℕ) : ℤ) = i - 1 - h := by push_cast; ring
    rw [h1, inSum_succ, pow_add, mul_comm ((2 : ℤ) ^ inSum e i h), mul_assoc, ih]
    simp only [Ninc]
    push_cast
    linear_combination (3 : ℤ) ^ h * hrow


/-! Parity and coprimality of the numerators and the denominator -/

theorem outSum_pos {e : ℤ → ℕ} (hpos : ∀ i, 1 ≤ e i) (i : ℤ) (f : ℕ) :
    f ≤ outSum e i f := by
  induction f with
  | zero => simp
  | succ f ih =>
    rw [outSum_succ]
    have := hpos (i + f)
    omega

theorem outCarry_odd {e : ℤ → ℕ} (hpos : ∀ i, 1 ≤ e i) (i : ℤ) (f : ℕ) :
    Odd (outCarry e i (f + 1)) := by
  induction f with
  | zero => simp [outCarry, outSum]
  | succ f ih =>
    rw [outCarry]
    have h1 : 1 ≤ outSum e i (f + 1) := by
      have := outSum_pos hpos i (f + 1)
      omega
    refine Odd.add_even ?_ ?_
    · exact Odd.mul (by decide) ih
    · exact (Nat.even_pow.2 ⟨even_two, by omega⟩)


theorem outSum_ne_zero {K : ℕ} {e : ℤ → ℕ} (hw : IsWord e K) : outSum e 0 K ≠ 0 := by
  intro h
  have := hw.2.2.2
  rw [h] at this
  have : 1 ≤ 3 ^ K := Nat.one_le_pow _ _ (by norm_num)
  omega

theorem Dz_odd {K : ℕ} {e : ℤ → ℕ} (hw : IsWord e K) : Odd (Dz e K) := by
  unfold Dz
  exact Even.sub_odd (Nat.even_pow.2 ⟨even_two, outSum_ne_zero hw⟩ |> fun h => by
    exact_mod_cast h) (Odd.pow (by decide))

theorem Dz_not_dvd_three {K : ℕ} {e : ℤ → ℕ} (hw : IsWord e K) :
    ¬ (3 : ℤ) ∣ Dz e K := by
  intro h
  have hK : K ≠ 0 := by have := hw.1; omega
  have h3 : (3 : ℤ) ∣ 3 ^ K := dvd_pow_self 3 hK
  have h2 : (3 : ℤ) ∣ 2 ^ outSum e 0 K := by
    have := dvd_add h h3
    unfold Dz at this
    simpa using this
  have := Int.prime_three.dvd_of_dvd_pow h2
  omega

theorem Nz_odd {K : ℕ} {e : ℤ → ℕ} (hw : IsWord e K) (i : ℤ) : Odd (Nz e K i) := by
  unfold Nz
  obtain ⟨k, hk⟩ : ∃ k, K = k + 1 := ⟨K - 1, by have := hw.1; omega⟩
  rw [hk]
  exact_mod_cast outCarry_odd hw.2.1 i k

theorem isCoprime_two_of_odd {a : ℤ} (h : Odd a) : IsCoprime a 2 := by
  have : ¬ (2 : ℤ) ∣ a := by
    rw [← even_iff_two_dvd]
    exact Int.not_even_iff_odd.2 h
  exact ((Irreducible.coprime_iff_not_dvd Int.prime_two.irreducible).2 this).symm

theorem isCoprime_Dz_modulus {K : ℕ} {e : ℤ → ℕ} (hw : IsWord e K) (f h : ℕ) (i : ℤ) :
    IsCoprime (Dz e K) (modulus e f h i : ℤ) := by
  unfold modulus
  push_cast
  refine IsCoprime.mul_right (IsCoprime.pow_right (isCoprime_two_of_odd (Dz_odd hw))) ?_
  exact IsCoprime.pow_right
    ((Irreducible.coprime_iff_not_dvd Int.prime_three.irreducible).2
      (Dz_not_dvd_three hw)).symm

theorem isCoprime_three_pow_two_pow (a b : ℕ) :
    IsCoprime ((3 : ℤ) ^ a) (2 ^ b) :=
  IsCoprime.pow (by norm_num [Int.isCoprime_iff_gcd_eq_one])


/-! The residue conditions as divisibility of `r D - N` -/

theorem zmod_eq_inv_iff {n : ℕ} (a : ℕ) (hc : Nat.Coprime a n) (r c : ZMod n) :
    r = c * ((a : ZMod n))⁻¹ ↔ (a : ZMod n) * r = c := by
  have h := ZMod.coe_mul_inv_eq_one a hc
  constructor
  · rintro rfl
    calc (a : ZMod n) * (c * (a : ZMod n)⁻¹) = c * ((a : ZMod n) * (a : ZMod n)⁻¹) := by ring
      _ = c := by rw [h, mul_one]
  · rintro rfl
    calc r = r * ((a : ZMod n) * (a : ZMod n)⁻¹) := by rw [h, mul_one]
      _ = (a : ZMod n) * r * (a : ZMod n)⁻¹ := by ring

theorem res1_iff (e : ℤ → ℕ) (f : ℕ) (i r : ℤ) :
    ((r : ZMod (2 ^ (outSum e i f + 1))) =
      (2 ^ outSum e i f - (outCarry e i f : ZMod (2 ^ (outSum e i f + 1)))) *
        ((3 : ZMod (2 ^ (outSum e i f + 1))) ^ f)⁻¹) ↔
      ((2 : ℤ) ^ (outSum e i f + 1)) ∣
        3 ^ f * r - (2 ^ outSum e i f - outCarry e i f) := by
  have hc : Nat.Coprime (3 ^ f) (2 ^ (outSum e i f + 1)) :=
    Nat.Coprime.pow _ _ (by norm_num)
  have h3 : (3 : ZMod (2 ^ (outSum e i f + 1))) ^ f =
      ((3 ^ f : ℕ) : ZMod (2 ^ (outSum e i f + 1))) := by push_cast; rfl
  rw [h3, zmod_eq_inv_iff _ hc]
  have := ZMod.intCast_zmod_eq_zero_iff_dvd
    (3 ^ f * r - (2 ^ outSum e i f - outCarry e i f)) (2 ^ (outSum e i f + 1))
  push_cast at this
  rw [← this]
  push_cast
  rw [sub_eq_zero]

theorem pow2_mul_inv {n : ℕ} (hn : Nat.Coprime 2 n) (B : ℕ) :
    (2 : ZMod n) ^ B * ((2 : ZMod n) ^ B)⁻¹ = 1 := by
  have h := ZMod.coe_mul_inv_eq_one (2 ^ B) (Nat.Coprime.pow_left B hn)
  push_cast at h
  exact h

theorem ninc_zmod (e : ℤ → ℕ) (i : ℤ) {n : ℕ} (hn : Nat.Coprime 2 n) (h : ℕ) :
    (2 : ZMod n) ^ inSum e i h *
      ∑ j ∈ Finset.range h, 3 ^ j * ((2 : ZMod n) ^ inSum e i (j + 1))⁻¹ =
      (Ninc e i h : ZMod n) := by
  induction h with
  | zero => simp [Ninc]
  | succ h ih =>
    have key := pow2_mul_inv hn (inSum e i (h + 1))
    have hB : (2 : ZMod n) ^ inSum e i (h + 1) =
        (2 : ZMod n) ^ inSum e i h * 2 ^ e (i - 1 - h) := by
      rw [inSum_succ, pow_add]
    rw [Finset.sum_range_succ]
    simp only [Ninc]
    push_cast
    linear_combination (∑ j ∈ Finset.range h, 3 ^ j * ((2 : ZMod n) ^ inSum e i (j + 1))⁻¹) * hB
      + (2 : ZMod n) ^ e (i - 1 - h) * ih + (3 : ZMod n) ^ h * key

theorem res2_iff (e : ℤ → ℕ) (h : ℕ) (i r : ℤ) :
    ((r : ZMod (3 ^ h)) =
      ∑ j ∈ Finset.range h, 3 ^ j * ((2 : ZMod (3 ^ h)) ^ inSum e i (j + 1))⁻¹) ↔
      ((3 : ℤ) ^ h) ∣ 2 ^ inSum e i h * r - Ninc e i h := by
  have hn : Nat.Coprime 2 (3 ^ h) := Nat.Coprime.pow_right _ (by norm_num)
  have hu := pow2_mul_inv hn (inSum e i h)
  have hS := ninc_zmod e i hn h
  set S := ∑ j ∈ Finset.range h, 3 ^ j * ((2 : ZMod (3 ^ h)) ^ inSum e i (j + 1))⁻¹
  have := ZMod.intCast_zmod_eq_zero_iff_dvd (2 ^ inSum e i h * r - Ninc e i h) (3 ^ h)
  push_cast at this
  rw [← this]
  rw [sub_eq_zero]
  constructor
  · intro hr
    rw [hr, hS]
  · intro hr
    rw [← hS] at hr
    have hc : (2 : ZMod (3 ^ h)) ^ inSum e i h * (r : ZMod (3 ^ h)) =
        (2 : ZMod (3 ^ h)) ^ inSum e i h * S := hr
    calc (r : ZMod (3 ^ h)) = ((2 : ZMod (3 ^ h)) ^ inSum e i h)⁻¹ *
          ((2 : ZMod (3 ^ h)) ^ inSum e i h * r) := by
          rw [← mul_assoc, mul_comm _ ((2 : ZMod (3 ^ h)) ^ inSum e i h), hu, one_mul]
      _ = S := by
          rw [hc, ← mul_assoc, mul_comm _ ((2 : ZMod (3 ^ h)) ^ inSum e i h), hu, one_mul]


theorem dvd_iff_of_identity {M k l c X Y : ℤ} (hk : IsCoprime M k) (hl : IsCoprime M l)
    (hid : l * X = k * Y + c) (hc : M ∣ c) : M ∣ X ↔ M ∣ Y := by
  constructor
  · intro h
    have h1 : M ∣ l * X := dvd_mul_of_dvd_right h _
    rw [hid] at h1
    have h2 : M ∣ k * Y := by simpa using dvd_sub h1 hc
    exact hk.dvd_of_dvd_mul_left h2
  · intro h
    have h1 : M ∣ k * Y + c := dvd_add (dvd_mul_of_dvd_right h _) hc
    rw [← hid] at h1
    exact hl.dvd_of_dvd_mul_left h1

theorem isResidue_iff {K : ℕ} {e : ℤ → ℕ} (hw : IsWord e K) {y : ℤ → ℚ}
    (hy : UnitCycle e K y) (f h : ℕ) (i r : ℤ) :
    IsResidue e f h i r ↔ (modulus e f h i : ℤ) ∣ r * Dz e K - Nz e K i := by
  unfold IsResidue
  rw [res1_iff, res2_iff]
  have hA : ((2 : ℤ) ^ (outSum e i f + 1)) ∣ 3 ^ f * r - (2 ^ outSum e i f - outCarry e i f) ↔
      ((2 : ℤ) ^ (outSum e i f + 1)) ∣ r * Dz e K - Nz e K i := by
    refine dvd_iff_of_identity (k := 3 ^ f) (l := Dz e K)
      (c := 2 ^ outSum e i f * (Nz e K (i + f) - Dz e K))
      (isCoprime_three_pow_two_pow f (outSum e i f + 1)).symm
      (IsCoprime.pow_left (isCoprime_two_of_odd (Dz_odd hw)).symm) ?_ ?_
    · have := Nz_out hw hy i f
      linear_combination (-1 : ℤ) * this
    · obtain ⟨k, hk⟩ := (Nz_odd hw (i + f)).sub_odd (Dz_odd hw)
      rw [hk]
      exact ⟨k, by ring⟩
  have hB : ((3 : ℤ) ^ h) ∣ 2 ^ inSum e i h * r - Ninc e i h ↔
      ((3 : ℤ) ^ h) ∣ r * Dz e K - Nz e K i := by
    refine dvd_iff_of_identity (k := 2 ^ inSum e i h) (l := Dz e K)
      (c := 3 ^ h * Nz e K (i - h))
      (isCoprime_three_pow_two_pow h (inSum e i h))
      (IsCoprime.pow_left ((Irreducible.coprime_iff_not_dvd
        Int.prime_three.irreducible).2 (Dz_not_dvd_three hw))) ?_ ?_
    · have := Nz_in hw hy i h
      linear_combination this
    · exact dvd_mul_right _ _
  have hm : (modulus e f h i : ℤ) = 2 ^ (outSum e i f + 1) * 3 ^ h := by
    unfold modulus; push_cast; rfl
  rw [hA, hB, hm]
  exact ⟨fun ⟨a, b⟩ => (isCoprime_three_pow_two_pow h (outSum e i f + 1)).symm.mul_dvd a b,
    fun hd => ⟨dvd_trans (dvd_mul_right _ _) hd, dvd_trans (dvd_mul_left _ _) hd⟩⟩


theorem modulus_pos (e : ℤ → ℕ) (f h : ℕ) (i : ℤ) : 0 < (modulus e f h i : ℤ) := by
  unfold modulus
  positivity

theorem exists_residue {K : ℕ} {e : ℤ → ℕ} (hw : IsWord e K) {y : ℤ → ℚ}
    (hy : UnitCycle e K y) (f h : ℕ) (i : ℤ) :
    ∃ r : ℤ, 0 ≤ r ∧ r < (modulus e f h i : ℤ) ∧ IsResidue e f h i r := by
  obtain ⟨a, b, hab⟩ := isCoprime_Dz_modulus hw f h i
  have hM := modulus_pos e f h i
  refine ⟨a * Nz e K i % (modulus e f h i : ℤ), Int.emod_nonneg _ hM.ne',
    Int.emod_lt_of_pos _ hM, (isResidue_iff hw hy f h i _).2 ?_⟩
  refine ⟨-(b * Nz e K i) - (a * Nz e K i) / (modulus e f h i : ℤ) * Dz e K, ?_⟩
  rw [Int.emod_def]
  linear_combination (Nz e K i) * hab

theorem residue_spec {K : ℕ} {e : ℤ → ℕ} (hw : IsWord e K) {y : ℤ → ℚ}
    (hy : UnitCycle e K y) (f h : ℕ) (i : ℤ) :
    0 ≤ residue e f h i ∧ residue e f h i < (modulus e f h i : ℤ) ∧
      IsResidue e f h i (residue e f h i) :=
  Classical.epsilon_spec (p := fun r : ℤ =>
    0 ≤ r ∧ r < (modulus e f h i : ℤ) ∧ IsResidue e f h i r) (exists_residue hw hy f h i)

theorem inClass_iff {K : ℕ} {e : ℤ → ℕ} (hw : IsWord e K) {y : ℤ → ℚ}
    (hy : UnitCycle e K y) (f h : ℕ) (i p : ℤ) :
    InClass e f h i p ↔ (modulus e f h i : ℤ) ∣ p * Dz e K - Nz e K i := by
  have hr := (isResidue_iff hw hy f h i _).1 (residue_spec hw hy f h i).2.2
  have hcop := isCoprime_Dz_modulus hw f h i
  unfold InClass
  rw [Int.modEq_iff_dvd]
  constructor
  · intro hd
    have : p * Dz e K - Nz e K i =
        (residue e f h i * Dz e K - Nz e K i) - (residue e f h i - p) * Dz e K := by ring
    rw [this]
    exact dvd_sub hr (dvd_mul_of_dvd_left hd _)
  · intro hp
    have : (residue e f h i - p) * Dz e K =
        (residue e f h i * Dz e K - Nz e K i) - (p * Dz e K - Nz e K i) := by ring
    have h2 : (modulus e f h i : ℤ) ∣ (residue e f h i - p) * Dz e K := by
      rw [this]; exact dvd_sub hr hp
    exact hcop.symm.dvd_of_dvd_mul_right h2

theorem inClass_odd {K : ℕ} {e : ℤ → ℕ} (hw : IsWord e K) {y : ℤ → ℚ}
    (hy : UnitCycle e K y) (f h : ℕ) (i p : ℤ) (hp : InClass e f h i p) : Odd p := by
  have hd := (inClass_iff hw hy f h i p).1 hp
  have h2 : (2 : ℤ) ∣ (modulus e f h i : ℤ) := by
    unfold modulus
    push_cast
    exact dvd_mul_of_dvd_left (dvd_pow_self 2 (by omega)) _
  have hev : Even (p * Dz e K - Nz e K i) := even_iff_two_dvd.2 (dvd_trans h2 hd)
  have hodd : Odd (p * Dz e K) := by
    have := (Int.even_sub.1 hev)
    by_contra hc
    have hc' : Even (p * Dz e K) := Int.not_odd_iff_even.1 hc
    have := this.1 hc'
    exact (Int.not_even_iff_odd.2 (Nz_odd hw i)) this
  exact (Int.odd_mul.1 hodd).1


/-! The ceiling onto a cylinder -/

theorem ceilPt_inClass (e : ℤ → ℕ) (f h : ℕ) (i : ℤ) (z : ℚ) :
    InClass e f h i (ceilPt e f h i z) := by
  unfold InClass ceilPt
  rw [Int.modEq_iff_dvd]
  exact ⟨-⌈(z - (residue e f h i : ℚ)) / (modulus e f h i : ℚ)⌉, by ring⟩

theorem le_ceilPt (e : ℤ → ℕ) (f h : ℕ) (i : ℤ) (z : ℚ) :
    z ≤ ((ceilPt e f h i z : ℤ) : ℚ) := by
  have hM : (0 : ℚ) < (modulus e f h i : ℚ) := by
    have := modulus_pos e f h i
    exact_mod_cast this
  unfold ceilPt
  push_cast
  have h1 := Int.le_ceil ((z - (residue e f h i : ℚ)) / (modulus e f h i : ℚ))
  rw [div_le_iff₀ hM] at h1
  linarith

theorem ceilPt_le (e : ℤ → ℕ) (f h : ℕ) (i : ℤ) (z : ℚ) (q : ℤ)
    (hq : InClass e f h i q) (hz : z ≤ (q : ℚ)) : ceilPt e f h i z ≤ q := by
  have hM : (0 : ℚ) < (modulus e f h i : ℚ) := by
    have := modulus_pos e f h i
    exact_mod_cast this
  unfold InClass at hq
  rw [Int.modEq_iff_dvd] at hq
  obtain ⟨k, hk⟩ := hq
  have hk' : (q : ℚ) = (residue e f h i : ℚ) - (modulus e f h i : ℚ) * k := by
    have : q = residue e f h i - (modulus e f h i : ℤ) * k := by linarith
    rw [this]; push_cast; ring
  have hc : ⌈(z - (residue e f h i : ℚ)) / (modulus e f h i : ℚ)⌉ ≤ -k := by
    rw [Int.ceil_le, div_le_iff₀ hM]
    push_cast
    linarith
  unfold ceilPt
  have hMz : (0 : ℤ) < (modulus e f h i : ℤ) := modulus_pos e f h i
  have := mul_le_mul_of_nonneg_left hc hMz.le
  have hq' : q = residue e f h i + (modulus e f h i : ℤ) * (-k) := by linarith
  linarith


/-! The greedy representatives -/

theorem greedy_inClass (e : ℤ → ℕ) (f h σ : ℕ → ℕ) (j : ℕ) :
    InClass e (f (σ j)) (h (σ j)) (σ j) (greedy e f h σ j) := by
  cases j with
  | zero => exact ceilPt_inClass _ _ _ _ _
  | succ j => exact ceilPt_inClass _ _ _ _ _

theorem lower_le_greedy (e : ℤ → ℕ) (f h σ : ℕ → ℕ) (j : ℕ) :
    lower e (σ j) ≤ ((greedy e f h σ j : ℤ) : ℚ) := by
  cases j with
  | zero => exact le_trans (le_max_right _ _) (le_ceilPt _ _ _ _ _)
  | succ j => exact le_trans (le_max_left _ _) (le_ceilPt _ _ _ _ _)

theorem one_le_greedy_zero (e : ℤ → ℕ) (f h σ : ℕ → ℕ) : 1 ≤ greedy e f h σ 0 := by
  have := le_trans (le_max_left _ _) (le_ceilPt e (f (σ 0)) (h (σ 0)) (σ 0)
    (max 1 (lower e (σ 0))))
  exact_mod_cast this

theorem greedy_step (e : ℤ → ℕ) (f h σ : ℕ → ℕ) (j : ℕ) :
    greedy e f h σ j + 2 ≤ greedy e f h σ (j + 1) := by
  have := le_trans (le_max_right _ _) (le_ceilPt e (f (σ (j + 1))) (h (σ (j + 1)))
    (σ (j + 1)) (max (lower e (σ (j + 1))) ((greedy e f h σ j + 2 : ℤ) : ℚ)))
  exact_mod_cast this

theorem one_le_greedy (e : ℤ → ℕ) (f h σ : ℕ → ℕ) (j : ℕ) : 1 ≤ greedy e f h σ j := by
  induction j with
  | zero => exact one_le_greedy_zero e f h σ
  | succ j ih => have := greedy_step e f h σ j; omega

theorem greedy_strictMono (e : ℤ → ℕ) (f h σ : ℕ → ℕ) : StrictMono (greedy e f h σ) :=
  strictMono_nat_of_lt_succ fun j => by have := greedy_step e f h σ j; omega

theorem greedy_le {K : ℕ} {e : ℤ → ℕ} (hw : IsWord e K) {y : ℤ → ℚ}
    (hy : UnitCycle e K y) (f h σ : ℕ → ℕ) (hσ : IsRankOrder K y σ) (q : ℕ → ℤ)
    (hq : Admissible K e y f h q) : ∀ j < K, greedy e f h σ j ≤ q (σ j) := by
  intro j
  induction j with
  | zero =>
    intro hj
    have hs := hσ.1 0 hj
    obtain ⟨h1, h2, _, h4⟩ := hq.1 (σ 0) hs
    exact ceilPt_le _ _ _ _ _ _ h4 (max_le (by exact_mod_cast h1) h2)
  | succ j ih =>
    intro hj
    have hs := hσ.1 (j + 1) hj
    obtain ⟨_, h2, _, h4⟩ := hq.1 (σ (j + 1)) hs
    have hlt : q (σ j) < q (σ (j + 1)) :=
      hq.2 _ (hσ.1 j (by omega)) _ hs (hσ.2.2 j (by omega) (j + 1) hj (by omega))
    have hge := ih (by omega)
    have hodd1 := inClass_odd hw hy _ _ _ _ h4
    have hodd2 := inClass_odd hw hy _ _ _ _ (greedy_inClass e f h σ j)
    obtain ⟨a, ha⟩ := hodd1
    obtain ⟨b, hb⟩ := hodd2
    have : greedy e f h σ j + 2 ≤ q (σ (j + 1)) := by omega
    exact ceilPt_le _ _ _ _ _ _ h4 (max_le h2 (by exact_mod_cast this))


theorem rankOrder_inj {K : ℕ} {y : ℤ → ℚ} {σ : ℕ → ℕ} (hσ : IsRankOrder K y σ)
    {j k : ℕ} (hj : j < K) (hk : k < K) (h : σ j = σ k) : j = k := by
  rcases lt_trichotomy j k with hlt | heq | hgt
  · have := hσ.2.2 j hj k hk hlt
    rw [h] at this
    exact absurd this (lt_irrefl _)
  · exact heq
  · have := hσ.2.2 k hk j hj hgt
    rw [h] at this
    exact absurd this (lt_irrefl _)

theorem exists_admissible {K : ℕ} {e : ℤ → ℕ} {y : ℤ → ℚ}
    (f h σ : ℕ → ℕ) (hσ : IsRankOrder K y σ)
    (hlt : ∀ j < K, ((greedy e f h σ j : ℤ) : ℚ) < upper e K (σ j)) :
    ∃ q : ℕ → ℤ, Admissible K e y f h q := by
  classical
  let rk : ℕ → ℕ := fun i => if hi : ∃ j, j < K ∧ σ j = i then Classical.choose hi else 0
  have hrk : ∀ j < K, rk (σ j) = j := by
    intro j hj
    have hex : ∃ j', j' < K ∧ σ j' = σ j := ⟨j, hj, rfl⟩
    simp only [rk, hex, ↓reduceDIte]
    obtain ⟨h1, h2⟩ := Classical.choose_spec hex
    exact rankOrder_inj hσ h1 hj h2
  refine ⟨fun i => greedy e f h σ (rk i), ?_, ?_⟩
  · intro i hi
    obtain ⟨j, hj, rfl⟩ := hσ.2.1 i hi
    simp only [hrk j hj]
    exact ⟨one_le_greedy e f h σ j, lower_le_greedy e f h σ j, hlt j hj,
      greedy_inClass e f h σ j⟩
  · intro i hi k hk hik
    obtain ⟨a, ha, rfl⟩ := hσ.2.1 i hi
    obtain ⟨b, hb, rfl⟩ := hσ.2.1 k hk
    simp only [hrk a ha, hrk b hb]
    apply greedy_strictMono
    rcases lt_trichotomy a b with hab | hab | hab
    · exact hab
    · subst hab; exact absurd hik (lt_irrefl _)
    · exact absurd (hσ.2.2 b hb a ha hab) (not_lt.2 hik.le)

theorem admissible_iff {K : ℕ} {e : ℤ → ℕ} (hw : IsWord e K) {y : ℤ → ℚ}
    (hy : UnitCycle e K y) (f h σ : ℕ → ℕ) (hσ : IsRankOrder K y σ) :
    (∃ q : ℕ → ℤ, Admissible K e y f h q) ↔
      ∀ j < K, ((greedy e f h σ j : ℤ) : ℚ) < upper e K (σ j) := by
  constructor
  · rintro ⟨q, hq⟩ j hj
    have h1 := greedy_le hw hy f h σ hσ q hq j hj
    have h2 := (hq.1 (σ j) (hσ.1 j hj)).2.2.1
    exact lt_of_le_of_lt (by exact_mod_cast h1) h2
  · exact exists_admissible f h σ hσ


/-! The record phase bounds `1 < y_0 < H` -/

theorem inSum_period {K : ℕ} {e : ℤ → ℕ} (hper : ∀ i, e (i + K) = e i) :
    inSum e 0 K = outSum e 0 K := by
  unfold inSum outSum
  rw [← Finset.sum_range_reflect (fun t : ℕ => e (0 + (t : ℤ))) K]
  refine Finset.sum_congr rfl fun r hr => ?_
  have hr' := Finset.mem_range.1 hr
  have : (0 : ℤ) + ((K - 1 - r : ℕ) : ℤ) = (0 - 1 - (r : ℤ)) + K := by
    push_cast [Nat.cast_sub (by omega : r ≤ K - 1), Nat.cast_sub (by omega : 1 ≤ K)]
    ring
  rw [this, hper]

theorem unroll_in {K : ℕ} {e : ℤ → ℕ} {y : ℤ → ℚ} (hy : UnitCycle e K y)
    (i : ℤ) (h : ℕ) :
    (2 : ℚ) ^ inSum e i h * y i = 3 ^ h * y (i - h) + Ninc e i h := by
  induction h with
  | zero => simp [inSum, Ninc]
  | succ h ih =>
    have hrow := hy.2 (i - 1 - h)
    rw [show i - 1 - (h : ℤ) + 1 = i - h by ring] at hrow
    have h1 : i - ((h + 1 : ℕ) : ℤ) = i - 1 - h := by push_cast; ring
    rw [h1, inSum_succ, pow_add, mul_comm ((2 : ℚ) ^ inSum e i h), mul_assoc, ih]
    simp only [Ninc]
    push_cast
    linear_combination (3 : ℚ) ^ h * hrow

theorem y_zero_mul {K : ℕ} {e : ℤ → ℕ} (hw : IsWord e K) {y : ℤ → ℚ}
    (hy : UnitCycle e K y) :
    y 0 * (2 ^ outSum e 0 K - 3 ^ K) = (Ninc e 0 K : ℚ) := by
  have h := unroll_in hy 0 K
  rw [inSum_period hw.2.2.1] at h
  have h0 : y (0 - (K : ℤ)) = y 0 := by
    have := hy.1 (-(K : ℤ))
    rw [show -(K : ℤ) + K = 0 by ring] at this
    rw [zero_sub]
    exact this.symm
  rw [h0] at h
  linear_combination h

theorem ninc_le {K : ℕ} {e : ℤ → ℕ} (hrec : RecordPhase e K 0) :
    ∀ h, h ≤ K → 3 * Ninc e 0 h ≤ h * 2 ^ inSum e 0 h ∧
      (1 ≤ h → 3 * Ninc e 0 h < h * 2 ^ inSum e 0 h) := by
  intro h
  induction h with
  | zero => intro _; simp [Ninc]
  | succ h ih =>
    intro hK
    obtain ⟨ih1, _⟩ := ih (by omega)
    have hr := hrec (h + 1) (by omega) hK
    have hs : 3 * Ninc e 0 (h + 1) < (h + 1) * 2 ^ inSum e 0 (h + 1) := by
      rw [inSum_succ] at hr ⊢
      simp only [Ninc, pow_add] at hr ⊢
      have h2 : 3 * (2 ^ e (0 - 1 - (h : ℤ)) * Ninc e 0 h + 3 ^ h) =
          2 ^ e (0 - 1 - (h : ℤ)) * (3 * Ninc e 0 h) + 3 * 3 ^ h := by ring
      rw [h2]
      have h3 : 2 ^ e (0 - 1 - (h : ℤ)) * (3 * Ninc e 0 h) ≤
          2 ^ e (0 - 1 - (h : ℤ)) * (h * 2 ^ inSum e 0 h) :=
        Nat.mul_le_mul_left _ ih1
      have h4 : 3 * 3 ^ h = 3 ^ (h + 1) := by ring
      nlinarith
    exact ⟨hs.le, fun _ => hs⟩

theorem y_zero_lt_H {K : ℕ} {e : ℤ → ℕ} (hw : IsWord e K) {y : ℤ → ℚ}
    (hy : UnitCycle e K y) (hrec : RecordPhase e K 0) : y 0 < H e K := by
  have hK : 1 ≤ K := by have := hw.1; omega
  have hN := (ninc_le hrec K le_rfl).2 hK
  rw [inSum_period hw.2.2.1] at hN
  have hN' : (3 : ℚ) * Ninc e 0 K < K * 2 ^ outSum e 0 K := by exact_mod_cast hN
  have hD := y_zero_mul hw hy
  have h2 : (0 : ℚ) < 2 ^ outSum e 0 K := by positivity
  have hρ : rho e K < 1 := by
    unfold rho
    rw [div_lt_one h2]
    exact_mod_cast hw.2.2.2
  have hρ' : (0 : ℚ) < 1 - rho e K := by linarith
  unfold H
  rw [lt_div_iff₀ (by positivity)]
  have hyD : y 0 * (1 - rho e K) = (Ninc e 0 K : ℚ) / 2 ^ outSum e 0 K := by
    unfold rho
    field_simp
    linear_combination hD
  have : y 0 * (3 * (1 - rho e K)) = 3 * (Ninc e 0 K : ℚ) / 2 ^ outSum e 0 K := by
    linear_combination 3 * hyD
  rw [this, div_lt_iff₀ h2]
  exact hN'


/-! Transport data -/

theorem u_pos (e : ℤ → ℕ) (i : ℕ) : 0 < u e i := by
  unfold u
  positivity

theorem u_zero (e : ℤ → ℕ) : u e 0 = 1 := by simp [u, outSum]

theorem beta_zero (e : ℤ → ℕ) : beta e 0 = 0 := by simp [beta, outSum, outCarry]

theorem u_succ (e : ℤ → ℕ) (i : ℕ) : (2 : ℚ) ^ e (i : ℤ) * u e (i + 1) = 3 * u e i := by
  unfold u
  rw [show outSum e 0 (i + 1) = outSum e 0 i + e (i : ℤ) by
    rw [outSum_succ]; simp]
  rw [pow_add, pow_succ]
  field_simp
  rw [pow_add]; ring

theorem beta_succ (e : ℤ → ℕ) (i : ℕ) :
    (2 : ℚ) ^ e (i : ℤ) * beta e (i + 1) = 3 * beta e i + 1 := by
  unfold beta
  rw [show outSum e 0 (i + 1) = outSum e 0 i + e (i : ℤ) by
    rw [outSum_succ]; simp]
  simp only [outCarry]
  rw [pow_add]
  push_cast
  field_simp

theorem y_eq_u {K : ℕ} {e : ℤ → ℕ} {y : ℤ → ℚ} (hy : UnitCycle e K y) (i : ℕ) :
    y i = u e i * y 0 + beta e i := by
  have h := unroll_out hy 0 i
  rw [zero_add] at h
  unfold u beta
  have h2 : (0 : ℚ) < 2 ^ outSum e 0 i := by positivity
  field_simp
  linear_combination h

theorem rho_lt_one {K : ℕ} {e : ℤ → ℕ} (hw : IsWord e K) : rho e K < 1 := by
  unfold rho
  rw [div_lt_one (by positivity)]
  exact_mod_cast hw.2.2.2

theorem rho_pos (e : ℤ → ℕ) (K : ℕ) : 0 < rho e K := by
  unfold rho
  positivity

theorem beta_K {K : ℕ} {e : ℤ → ℕ} {y : ℤ → ℚ} (hy : UnitCycle e K y) :
    beta e K = (1 - rho e K) * y 0 := by
  have h := y_eq_u hy K
  have h0 : y (K : ℤ) = y 0 := by simpa using hy.1 0
  rw [h0] at h
  have : u e K = rho e K := rfl
  rw [this] at h
  linear_combination -h

theorem H_gt_one {K : ℕ} {e : ℤ → ℕ} (hw : IsWord e K) {y : ℤ → ℚ}
    (hy : UnitCycle e K y) (hrec : RecordPhase e K 0) (h0 : 1 < y 0) : 1 < H e K :=
  lt_trans h0 (y_zero_lt_H hw hy hrec)

/-! Part (C): no integer-valued literal cycle -/

theorem no_integer_cycle {K : ℕ} {e : ℤ → ℕ} (hw : IsWord e K) {y : ℤ → ℚ}
    (hy : UnitCycle e K y) (hrec : RecordPhase e K 0) (hY : ∀ i < K, 1 < y i)
    (f h : ℕ → ℕ)
    (hno : ¬ ∃ q : ℕ → ℤ, Admissible K e y f h q) :
    ¬ ∀ i < K, ∃ n : ℤ, y i = n := by
  intro hint
  apply hno
  have hfl : ∀ i < K, ((⌊y i⌋ : ℤ) : ℚ) = y i := by
    intro i hi
    obtain ⟨n, hn⟩ := hint i hi
    rw [hn, Int.floor_intCast]
  have hy0 : 1 < y 0 := by simpa using hY 0 (by have := hw.1; omega)
  have hH := y_zero_lt_H hw hy hrec
  refine ⟨fun i => ⌊y i⌋, ?_, ?_⟩
  · intro i hi
    have h1 := hfl i hi
    have hyi := y_eq_u hy i
    have hu := u_pos e i
    refine ⟨?_, ?_, ?_, ?_⟩
    · have : (1 : ℚ) < ((⌊y i⌋ : ℤ) : ℚ) := by rw [h1]; exact hY i hi
      have : (1 : ℤ) < ⌊y i⌋ := by exact_mod_cast this
      exact this.le
    · unfold lower
      rw [h1, hyi]
      nlinarith
    · unfold upper
      rw [h1, hyi]
      nlinarith
    · rw [inClass_iff hw hy]
      have h2 := y_mul_D hw hy i
      rw [← h1] at h2
      have : ⌊y i⌋ * Dz e K = Nz e K i := by exact_mod_cast h2
      rw [this, sub_self]
      exact dvd_zero _
  · intro i hi k hk hik
    have := hfl i hi
    have := hfl k hk
    have : ((⌊y i⌋ : ℤ) : ℚ) < ((⌊y k⌋ : ℤ) : ℚ) := by simp only [*]
    exact_mod_cast this


/-! Part (D): divisible row defects with strict transported bounds -/

theorem Nz_period {K : ℕ} {e : ℤ → ℕ} (hper : ∀ i, e (i + K) = e i) (i : ℤ) :
    Nz e K (i + K) = Nz e K i := by
  unfold Nz
  rw [outCarry_add_period hper]

theorem modulus_period {K : ℕ} {e : ℤ → ℕ} (hper : ∀ i, e (i + K) = e i) (f h : ℕ)
    (i : ℤ) : modulus e f h (i + K) = modulus e f h i := by
  unfold modulus
  rw [outSum_add_period hper]

theorem modulus_dvd_shift (e : ℤ → ℕ) (f h : ℕ) (a : ℤ) :
    (modulus e f h a : ℤ) ∣ 2 ^ e a * (modulus e f h (a + 1) : ℤ) := by
  have := outSum_shift e a f
  unfold modulus
  push_cast
  refine ⟨2 ^ e (a + f), ?_⟩
  have h1 : (2 : ℤ) ^ (outSum e a f + 1) * 2 ^ e (a + f) =
      2 ^ e a * 2 ^ (outSum e (a + 1) f + 1) := by
    rw [← pow_add, ← pow_add]
    congr 1
    omega
  linear_combination (-1 : ℤ) * (3 : ℤ) ^ h * h1

theorem row_dvd_gen {K : ℕ} {e : ℤ → ℕ} (hw : IsWord e K) {y : ℤ → ℚ}
    (hy : UnitCycle e K y) (f h : ℕ) (a : ℤ) (P Q : ℤ)
    (hP : InClass e f h a P) (hQ : InClass e f h (a + 1) Q) :
    (modulus e f h a : ℤ) ∣ 2 ^ e a * Q - 3 * P - 1 := by
  rw [inClass_iff hw hy] at hP hQ
  have hrow := Nz_row hw hy a
  have hid : Dz e K * (2 ^ e a * Q - 3 * P - 1) =
      2 ^ e a * (Q * Dz e K - Nz e K (a + 1)) - 3 * (P * Dz e K - Nz e K a) := by
    linear_combination hrow
  have h1 : (modulus e f h a : ℤ) ∣ Dz e K * (2 ^ e a * Q - 3 * P - 1) := by
    rw [hid]
    refine dvd_sub ?_ (dvd_mul_of_dvd_right hP _)
    exact dvd_trans (modulus_dvd_shift e f h a) (mul_dvd_mul_left _ hQ)
  exact (isCoprime_Dz_modulus hw f h a).symm.dvd_of_dvd_mul_left h1

theorem rowDefect_dvd {K : ℕ} {e : ℤ → ℕ} (hw : IsWord e K) {y : ℤ → ℚ}
    (hy : UnitCycle e K y) (f h : ℕ) (p : ℕ → ℤ)
    (hp : ∀ i < K, InClass e f h i (p i)) (i : ℕ) (hi : i < K) :
    (modulus e f h i : ℤ) ∣ rowDefect e K p i := by
  unfold rowDefect
  refine row_dvd_gen hw hy f h i (p i) (p ((i + 1) % K)) (hp i hi) ?_
  by_cases h1 : i + 1 < K
  · rw [Nat.mod_eq_of_lt h1]
    simpa using hp (i + 1) h1
  · have h2 : i + 1 = K := by omega
    rw [h2, Nat.mod_self]
    have := hp 0 (by omega)
    have h3 : (i : ℤ) + 1 = 0 + K := by rw [← h2]; push_cast; ring
    rw [h3]
    rw [inClass_iff hw hy] at this ⊢
    rw [modulus_period hw.2.2.1, Nz_period hw.2.2.1]
    exact this


theorem z_facts (e : ℤ → ℕ) (K : ℕ) (P : ℤ) (i : ℕ) (hl : lower e i ≤ (P : ℚ))
    (hu : (P : ℚ) < upper e K i) :
    1 ≤ ((P : ℚ) - beta e i) / u e i ∧ ((P : ℚ) - beta e i) / u e i < H e K ∧
      (P : ℚ) = u e i * (((P : ℚ) - beta e i) / u e i) + beta e i := by
  have hpos := u_pos e i
  refine ⟨?_, ?_, ?_⟩
  · rw [le_div_iff₀ hpos]
    unfold lower at hl
    linarith
  · rw [div_lt_iff₀ hpos]
    unfold upper at hu
    linarith
  · field_simp
    ring

theorem rowDefect_bounds {K : ℕ} {e : ℤ → ℕ} (hw : IsWord e K) {y : ℤ → ℚ}
    (hy : UnitCycle e K y) (hrec : RecordPhase e K 0) (h0 : 1 < y 0) (p : ℕ → ℤ)
    (hp : ∀ i < K, lower e i ≤ (p i : ℚ) ∧ (p i : ℚ) < upper e K i)
    (i : ℕ) (hi : i < K) :
    (i + 1 < K → |(rowDefect e K p i : ℚ)| < 3 * u e i * (H e K - 1)) ∧
      (i + 1 = K → |(rowDefect e K p i : ℚ)| < 2 ^ e i * (H e K - 1)) := by
  have hH := H_gt_one hw hy hrec h0
  have hu := u_pos e i
  obtain ⟨hz1, hz2, hz3⟩ := z_facts e K (p i) i (hp i hi).1 (hp i hi).2
  constructor
  · intro h1
    obtain ⟨hw1, hw2, hw3⟩ := z_facts e K (p (i + 1)) (i + 1) (hp _ h1).1 (hp _ h1).2
    have hR : (rowDefect e K p i : ℚ) = 3 * u e i *
        (((p (i + 1) : ℚ) - beta e (i + 1)) / u e (i + 1) -
          ((p i : ℚ) - beta e i) / u e i) := by
      unfold rowDefect
      rw [Nat.mod_eq_of_lt h1]
      push_cast
      linear_combination (2 : ℚ) ^ e (i : ℤ) * hw3 - 3 * hz3 +
        (((p (i + 1) : ℚ) - beta e (i + 1)) / u e (i + 1)) * u_succ e i + beta_succ e i
    rw [hR, abs_mul, abs_of_pos (by positivity : (0 : ℚ) < 3 * u e i)]
    refine mul_lt_mul_of_pos_left ?_ (by positivity)
    rw [abs_lt]
    constructor <;> linarith
  · intro h1
    obtain ⟨hw1, hw2, hw3⟩ := z_facts e K (p 0) 0 (hp 0 (by omega)).1 (hp 0 (by omega)).2
    have hρ0 := rho_pos e K
    have hρ1 := rho_lt_one hw
    have hbK := beta_K hy
    have hus := u_succ e i
    have hbs := beta_succ e i
    rw [h1] at hus hbs
    have huK : u e K = rho e K := rfl
    rw [huK] at hus
    rw [hbK] at hbs
    have hu0 := u_zero e
    have hb0 := beta_zero e
    rw [hu0, hb0] at hw3 hw1 hw2
    simp only [sub_zero, div_one] at hw1 hw2 hw3
    set z := ((p i : ℚ) - beta e i) / u e i
    have hR : (rowDefect e K p i : ℚ) = 2 ^ e i * ((p 0 : ℚ) -
        (rho e K * z + (1 - rho e K) * y 0)) := by
      unfold rowDefect
      rw [h1, Nat.mod_self]
      push_cast
      linear_combination -3 * hz3 + z * hus + hbs
    have ht1 : 1 < rho e K * z + (1 - rho e K) * y 0 := by nlinarith
    have ht2 : rho e K * z + (1 - rho e K) * y 0 < H e K := by
      have := y_zero_lt_H hw hy hrec
      nlinarith
    rw [hR, abs_mul, abs_of_pos (by positivity : (0 : ℚ) < 2 ^ e i)]
    refine mul_lt_mul_of_pos_left ?_ (by positivity)
    rw [abs_lt]
    constructor <;> linarith


/-! Part (E): the window intersection -/

theorem modulus_dvd_iff (e : ℤ → ℕ) (f h : ℕ) (i x : ℤ) :
    (modulus e f h i : ℤ) ∣ x ↔ (2 : ℤ) ^ (outSum e i f + 1) ∣ x ∧ (3 : ℤ) ^ h ∣ x := by
  have hm : (modulus e f h i : ℤ) = 2 ^ (outSum e i f + 1) * 3 ^ h := by
    unfold modulus; push_cast; rfl
  rw [hm]
  exact ⟨fun hd => ⟨dvd_trans (dvd_mul_right _ _) hd, dvd_trans (dvd_mul_left _ _) hd⟩,
    fun ⟨a, b⟩ => (isCoprime_three_pow_two_pow h (outSum e i f + 1)).symm.mul_dvd a b⟩

theorem outSum_mono (e : ℤ → ℕ) (i : ℤ) {f f' : ℕ} (hf : f ≤ f') :
    outSum e i f ≤ outSum e i f' :=
  Finset.sum_le_sum_of_subset (Finset.range_mono hf)

theorem window_intersection {K : ℕ} {e : ℤ → ℕ} (hw : IsWord e K) {y : ℤ → ℚ}
    (hy : UnitCycle e K y) (i : ℤ) (B : ℕ) (hB : 2 ≤ B) (p : ℤ) :
    (∀ f h : ℕ, 1 ≤ f → 1 ≤ h → f + h ≤ B → InClass e f h i p) ↔
      InClass e (B - 1) (B - 1) i p := by
  simp only [inClass_iff hw hy, modulus_dvd_iff]
  constructor
  · intro H
    have h1 := (H (B - 1) 1 (by omega) le_rfl (by omega)).1
    have h2 := (H 1 (B - 1) le_rfl (by omega) (by omega)).2
    exact ⟨h1, h2⟩
  · rintro ⟨h1, h2⟩ f h hf hh hfh
    exact ⟨dvd_trans (pow_dvd_pow _ (by have := outSum_mono e i (show f ≤ B - 1 by omega); omega)) h1,
      dvd_trans (pow_dvd_pow _ (by omega)) h2⟩


/-! Existence of a record phase -/

theorem inSum_eq_outSum (e : ℤ → ℕ) (i : ℤ) (n : ℕ) : inSum e i n = outSum e (i - n) n := by
  unfold inSum outSum
  rw [← Finset.sum_range_reflect (fun t : ℕ => e (i - n + (t : ℤ))) n]
  refine Finset.sum_congr rfl fun r hr => ?_
  have hr' := Finset.mem_range.1 hr
  congr 1
  push_cast [Nat.cast_sub (by omega : r ≤ n - 1), Nat.cast_sub (by omega : 1 ≤ n)]
  ring

theorem inSum_ge {e : ℤ → ℕ} (hpos : ∀ i, 1 ≤ e i) (i : ℤ) (n : ℕ) : n ≤ inSum e i n := by
  rw [inSum_eq_outSum]
  exact outSum_pos hpos _ n

theorem three_pow_ne_two_pow {n X : ℕ} (hX : 1 ≤ X) : 3 ^ n ≠ 2 ^ X := by
  intro h
  have h1 : Odd (3 ^ n) := Odd.pow (by decide)
  have h2 : Even (2 ^ X) := Nat.even_pow.2 ⟨even_two, by omega⟩
  rw [h] at h1
  exact (Nat.not_even_iff_odd.2 h1) h2

theorem exists_record_phase {K : ℕ} {e : ℤ → ℕ} (hw : IsWord e K) :
    ∃ k : ℤ, RecordPhase e K k := by
  have hK := hw.1
  have hper := hw.2.2.1
  have hpos := hw.2.1
  obtain ⟨k, hk, hmin⟩ := Finset.exists_min_image (Finset.range K)
    (fun m : ℕ => (3 : ℚ) ^ m / 2 ^ outSum e 0 m) ⟨0, by simp; omega⟩
  have hk' := Finset.mem_range.1 hk
  have hmin' : ∀ m < K, 3 ^ k * 2 ^ outSum e 0 m ≤ 3 ^ m * 2 ^ outSum e 0 k := by
    intro m hm
    have := hmin m (Finset.mem_range.2 hm)
    beta_reduce at this
    rw [div_le_div_iff₀ (by positivity) (by positivity)] at this
    exact_mod_cast this
  refine ⟨k, fun n hn1 hnK => ?_⟩
  have hX := inSum_ge hpos (k : ℤ) n
  rw [inSum_eq_outSum] at hX ⊢
  by_cases hnk : n ≤ k
  · -- the window lies inside `[0, k)`
    obtain ⟨a, rfl⟩ : ∃ a, k = a + n := ⟨k - n, by omega⟩
    have h1 : (((a + n : ℕ) : ℤ) - n) = (a : ℤ) := by push_cast; ring
    rw [h1] at hX ⊢
    have hS : outSum e 0 (a + n) = outSum e 0 a + outSum e (a : ℤ) n := by
      rw [outSum_add]; simp
    have hm := hmin' a (by omega)
    set X := outSum e (a : ℤ) n
    rw [hS] at hm
    have e1 : 3 ^ (a + n) * 2 ^ outSum e 0 a = (3 ^ a * 2 ^ outSum e 0 a) * 3 ^ n := by ring
    have e2 : 3 ^ a * 2 ^ (outSum e 0 a + X) = (3 ^ a * 2 ^ outSum e 0 a) * 2 ^ X := by ring
    rw [e1, e2] at hm
    have hle := Nat.le_of_mul_le_mul_left hm (by positivity)
    exact lt_of_le_of_ne hle (three_pow_ne_two_pow (by omega))
  · -- the window wraps around `0`
    obtain ⟨d, rfl⟩ : ∃ d, n = d + k := ⟨n - k, by omega⟩
    obtain ⟨m, hmd⟩ : ∃ m, K = m + d := ⟨K - d, by omega⟩
    have hmK : m < K := by omega
    have h1 : (k : ℤ) - ((d + k : ℕ) : ℤ) = (m : ℤ) - K := by
      have : (K : ℤ) = m + d := by exact_mod_cast hmd
      push_cast
      omega
    rw [h1, outSum_add]
    have h2 : (m : ℤ) - K + d = 0 := by
      have : (K : ℤ) = m + d := by exact_mod_cast hmd
      omega
    rw [h2, ← outSum_add_period hper (m - K : ℤ) d, sub_add_cancel]
    have hSK : outSum e 0 K = outSum e 0 m + outSum e (m : ℤ) d := by
      rw [hmd, outSum_add]; simp
    have hm := hmin' m hmK
    have hK3 := hw.2.2.2
    set Y := outSum e (m : ℤ) d
    refine Nat.lt_of_mul_lt_mul_left (a := 2 ^ outSum e 0 m) ?_
    calc 2 ^ outSum e 0 m * 3 ^ (d + k) = 3 ^ d * (3 ^ k * 2 ^ outSum e 0 m) := by ring
      _ ≤ 3 ^ d * (3 ^ m * 2 ^ outSum e 0 k) := Nat.mul_le_mul_left _ hm
      _ = 3 ^ K * 2 ^ outSum e 0 k := by rw [hmd, pow_add]; ring
      _ < 2 ^ outSum e 0 K * 2 ^ outSum e 0 k :=
          Nat.mul_lt_mul_of_pos_right hK3 (by positivity)
      _ = 2 ^ outSum e 0 m * 2 ^ (Y + outSum e 0 k) := by rw [hSK]; ring


/-! The claim -/

theorem claim : statement := by
  unfold statement
  refine ⟨fun K e hw => exists_record_phase hw, ?_⟩
  intro K e y hw _hprim hy hY _hinj hrec
  have h0 : 1 < y 0 := by simpa using hY 0 (by have := hw.1; omega)
  unfold consequences
  refine ⟨?_, ?_, ?_, ?_, ?_⟩
  · intro f h σ _ hσ q hq j hj
    exact greedy_le hw hy f h σ hσ q hq j hj
  · intro f h σ _ hσ
    exact admissible_iff hw hy f h σ hσ
  · intro f h σ _ hσ hfail
    obtain ⟨j, hj, hle⟩ := hfail
    have hno : ¬ ∃ q : ℕ → ℤ, Admissible K e y f h q := by
      intro hex
      exact not_lt.2 hle ((admissible_iff hw hy f h σ hσ).1 hex j hj)
    exact ⟨hno, no_integer_cycle hw hy hrec hY f h hno⟩
  · intro f h _ _ p hp i hi
    exact ⟨rowDefect_dvd hw hy f h p (fun i hi => (hp i hi).2.2) i hi,
      (rowDefect_bounds hw hy hrec h0 p (fun i hi => ⟨(hp i hi).1, (hp i hi).2.1⟩) i hi).1,
      (rowDefect_bounds hw hy hrec h0 p (fun i hi => ⟨(hp i hi).1, (hp i hi).2.1⟩) i hi).2⟩
  · intro i B hB p
    exact window_intersection hw hy i B hB p

end Collatz.L2623
