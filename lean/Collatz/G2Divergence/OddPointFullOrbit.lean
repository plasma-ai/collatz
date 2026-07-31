/-
Full-orbit reciprocal mass of an actual shortcut-`T` orbit, reduced to its
odd-point mass.

Scratch candidate for iteration 70.5 (CONVERGE seat).  Plain `Collatz`
namespace throughout: this is interface vocabulary for the L683 assembly, not
a claim surface.  It proves no summability estimate — it proves that the two
conjuncts of the filed L683 sentence ("convergent reciprocal sum over its odd
points ... and in fact the full actual-orbit reciprocal sum converges") are
equivalent for every positive start, so the second is a corollary of the
first however the odd-point estimate lands.
-/
import Collatz.G2Divergence.OddPointExtraction

namespace Collatz

/-! ## The block index: the first odd point at or after a given time -/

/-- Odd times are cofinal, so every time is at or before some odd time. -/
theorem exists_oddPointTime_ge {n : ℕ} (hn : 1 ≤ n) (k : ℕ) :
    ∃ j : ℕ, k ≤ oddPointTime n j :=
  ⟨k, (oddPointTime_strictMono hn).le_apply⟩

/-- The index of the first odd point at or after time `k`. -/
def nextOddIndex {n : ℕ} (hn : 1 ≤ n) (k : ℕ) : ℕ :=
  Nat.find (exists_oddPointTime_ge hn k)

theorem le_oddPointTime_nextOddIndex {n : ℕ} (hn : 1 ≤ n) (k : ℕ) :
    k ≤ oddPointTime n (nextOddIndex hn k) :=
  Nat.find_spec (exists_oddPointTime_ge hn k)

theorem oddPointTime_lt_of_lt_nextOddIndex {n : ℕ} (hn : 1 ≤ n) {k i : ℕ}
    (hi : i < nextOddIndex hn k) :
    oddPointTime n i < k := by
  have := Nat.find_min (exists_oddPointTime_ge hn k) hi
  omega

/-! ## The block value law -/

/-- Every orbit value is its next odd point, doubled once per remaining
shortcut step: `T^k(n) = 2^(t_j - k) · x_j` for the first odd time
`t_j ≥ k`.  Inside the initial halving block this is the descent to the odd
part; inside an odd-to-odd block it is the exact-division identity. -/
theorem orbit_eq_two_pow_mul_oddPoint {n : ℕ} (hn : 1 ≤ n) (k : ℕ) :
    collatzT^[k] n =
      2 ^ (oddPointTime n (nextOddIndex hn k) - k) *
        oddPointNat n (nextOddIndex hn k) := by
  have hk := le_oddPointTime_nextOddIndex hn k
  cases hj : nextOddIndex hn k with
  | zero =>
      -- the initial halving block: `k ≤ v₂(n)` and `T^k(n) = n / 2^k`
      rw [hj] at hk
      rw [oddPointTime_zero] at hk ⊢
      have hsplit :
          n = 2 ^ k * (2 ^ (padicValNat 2 n - k) * oddPart n) := by
        rw [← mul_assoc, ← pow_add, Nat.add_sub_cancel' hk]
        exact (two_pow_padicValNat_mul_oddPart n).symm
      rw [iterate_T_div_pow_plain k n hk]
      conv_lhs => rw [hsplit]
      rw [Nat.mul_div_cancel_left _ (Nat.pow_pos (by norm_num : 0 < 2))]
      rfl
  | succ i =>
      -- an odd-to-odd block: `t_i < k ≤ t_i + v_i`
      have hlt : oddPointTime n i < k :=
        oddPointTime_lt_of_lt_nextOddIndex hn (by omega)
      rw [hj] at hk
      rw [oddPointTime_succ] at hk ⊢
      obtain ⟨r, hr⟩ : ∃ r : ℕ, k = (r + 1) + oddPointTime n i :=
        ⟨k - oddPointTime n i - 1, by omega⟩
      have hrv : r + 1 ≤ oddPointValuation n i := by omega
      have hodd : (oddPointNat n i) % 2 = 1 :=
        Nat.odd_iff.mp (oddPointNat_odd hn i)
      have hstep :
          collatzT^[r + 1] (oddPointNat n i) =
            (3 * oddPointNat n i + 1) / 2 ^ (r + 1) :=
        iterate_T_of_odd_plain hodd (by omega) hrv
      have hexact :
          3 * oddPointNat n i + 1 =
            2 ^ (r + 1) *
              (2 ^ (oddPointValuation n i - (r + 1)) *
                oddPointNat n (i + 1)) := by
        rw [← mul_assoc, ← pow_add, Nat.add_sub_cancel' hrv]
        exact (oddPointNat_step_mul n i).symm
      have hexp :
          oddPointValuation n i + oddPointTime n i -
              (r + 1 + oddPointTime n i) =
            oddPointValuation n i - (r + 1) := by omega
      rw [hr, Function.iterate_add_apply, oddPointTime_orbit hn i, hstep,
        hexact, Nat.mul_div_cancel_left _ (Nat.pow_pos (by norm_num : 0 < 2)),
        hexp]

/-- The reciprocal at any time is the next odd point's reciprocal damped by
the dyadic distance to that odd point. -/
theorem tOrbitReciprocal_eq_oddPointValue_mul {n : ℕ} (hn : 1 ≤ n) (k : ℕ) :
    tOrbitReciprocal n k =
      (oddPointValue n (nextOddIndex hn k))⁻¹ *
        (1 / 2 : ℝ) ^ (oddPointTime n (nextOddIndex hn k) - k) := by
  have hval := orbit_eq_two_pow_mul_oddPoint hn k
  rw [tOrbitReciprocal, hval]
  push_cast [oddPointValue]
  simp [one_div]

/-! ## The index injection -/

/-- Time is recoverable from (block index, dyadic distance), so the block
coordinates of distinct times are distinct. -/
theorem nextOddIndex_pair_injective {n : ℕ} (hn : 1 ≤ n) :
    Function.Injective
      (fun k : ℕ =>
        (nextOddIndex hn k, oddPointTime n (nextOddIndex hn k) - k)) := by
  intro k k' hkk'
  have h1 : nextOddIndex hn k = nextOddIndex hn k' :=
    congrArg Prod.fst hkk'
  have h2 :
      oddPointTime n (nextOddIndex hn k) - k =
        oddPointTime n (nextOddIndex hn k') - k' :=
    congrArg Prod.snd hkk'
  have hk := le_oddPointTime_nextOddIndex hn k
  have hk' := le_oddPointTime_nextOddIndex hn k'
  rw [h1] at hk h2
  omega

/-! ## The equivalence -/

/-- Odd-point reciprocal summability forces full-orbit reciprocal
summability: the times of a block carry a geometric share of their block's
odd point. -/
theorem summable_tOrbitReciprocal_of_oddPointValues {n : ℕ} (hn : 1 ≤ n)
    (h : Summable (fun j : ℕ => (oddPointValue n j)⁻¹)) :
    Summable (tOrbitReciprocal n) := by
  have hgeom : Summable (fun d : ℕ => (1 / 2 : ℝ) ^ d) := summable_geometric_two
  have hnonneg : (0 : ℕ → ℝ) ≤ fun j : ℕ => (oddPointValue n j)⁻¹ := by
    intro j
    exact inv_nonneg.mpr (oddPointValue_pos hn j).le
  have hgeomNonneg : (0 : ℕ → ℝ) ≤ fun d : ℕ => (1 / 2 : ℝ) ^ d := by
    intro d
    positivity
  have hpair :
      Summable
        (fun p : ℕ × ℕ =>
          (oddPointValue n p.1)⁻¹ * (1 / 2 : ℝ) ^ p.2) :=
    h.mul_of_nonneg hgeom hnonneg hgeomNonneg
  have hcomp := hpair.comp_injective (nextOddIndex_pair_injective hn)
  refine hcomp.congr fun k => ?_
  exact (tOrbitReciprocal_eq_oddPointValue_mul hn k).symm

/-- Full-orbit reciprocal summability forces odd-point reciprocal
summability: the odd points are a subfamily. -/
theorem summable_oddPointValues_of_tOrbitReciprocal {n : ℕ} (hn : 1 ≤ n)
    (h : Summable (tOrbitReciprocal n)) :
    Summable (fun j : ℕ => (oddPointValue n j)⁻¹) := by
  have hcomp := h.comp_injective (oddPointTime_strictMono hn).injective
  refine hcomp.congr fun j => ?_
  simp [Function.comp_apply, tOrbitReciprocal, oddPointValue,
    oddPointTime_orbit hn j]

/-- **The filed L683 sentence's two conjuncts are equivalent.**  For every
positive start, the full actual-orbit reciprocal sum converges exactly when
the odd-point reciprocal sum does. -/
theorem summable_tOrbitReciprocal_iff_oddPointValues {n : ℕ} (hn : 1 ≤ n) :
    Summable (tOrbitReciprocal n) ↔
      Summable (fun j : ℕ => (oddPointValue n j)⁻¹) :=
  ⟨summable_oddPointValues_of_tOrbitReciprocal hn,
    summable_tOrbitReciprocal_of_oddPointValues hn⟩

/-- The same equivalence in the odd-TIME subtype coordinates the L683
reduction's first conjunct uses. -/
theorem summable_tOrbitReciprocal_iff_oddTimes {n : ℕ} (hn : 1 ≤ n) :
    Summable (tOrbitReciprocal n) ↔
      Summable (fun k : OddTOrbitTime n => tOrbitReciprocal n k.1) := by
  rw [summable_tOrbitReciprocal_iff_oddPointValues hn,
    summable_oddTimes_iff_oddPointValues n hn]

/-- The same equivalence in the L393 reciprocal-coordinate vocabulary. -/
theorem summable_tOrbitReciprocal_iff_l393ReciprocalConvergent {n : ℕ}
    (hn : 1 ≤ n) :
    Summable (tOrbitReciprocal n) ↔
      L393ReciprocalConvergent (oddPointValue n) := by
  rw [summable_tOrbitReciprocal_iff_oddTimes hn,
    summable_oddTimes_iff_l393ReciprocalConvergent n hn]

/-! ## The quantitative sandwich -/

/-- The odd-point mass is a lower bound for the full-orbit mass. -/
theorem tsum_oddPointValues_le_tsum_tOrbitReciprocal {n : ℕ} (hn : 1 ≤ n)
    (h : Summable (fun j : ℕ => (oddPointValue n j)⁻¹)) :
    ∑' j : ℕ, (oddPointValue n j)⁻¹ ≤ ∑' k : ℕ, tOrbitReciprocal n k := by
  refine h.tsum_le_tsum_of_inj (oddPointTime n)
    (oddPointTime_strictMono hn).injective (fun k _ => ?_) (fun j => ?_)
    (summable_tOrbitReciprocal_of_oddPointValues hn h)
  · exact inv_nonneg.mpr (Nat.cast_nonneg _)
  · rw [tOrbitReciprocal, oddPointTime_orbit hn j, oddPointValue]

/-- The full-orbit mass is at most twice the odd-point mass: each block spends
a geometric share of its own endpoint. -/
theorem tsum_tOrbitReciprocal_le_two_mul {n : ℕ} (hn : 1 ≤ n)
    (h : Summable (fun j : ℕ => (oddPointValue n j)⁻¹)) :
    ∑' k : ℕ, tOrbitReciprocal n k ≤
      2 * ∑' j : ℕ, (oddPointValue n j)⁻¹ := by
  have hgeom : Summable (fun d : ℕ => (1 / 2 : ℝ) ^ d) := summable_geometric_two
  have hnonneg : (0 : ℕ → ℝ) ≤ fun j : ℕ => (oddPointValue n j)⁻¹ := by
    intro j
    exact inv_nonneg.mpr (oddPointValue_pos hn j).le
  have hgeomNonneg : (0 : ℕ → ℝ) ≤ fun d : ℕ => (1 / 2 : ℝ) ^ d := by
    intro d
    positivity
  have hpair :
      Summable
        (fun p : ℕ × ℕ =>
          (oddPointValue n p.1)⁻¹ * (1 / 2 : ℝ) ^ p.2) :=
    h.mul_of_nonneg hgeom hnonneg hgeomNonneg
  have hprod :
      (∑' j : ℕ, (oddPointValue n j)⁻¹) * ∑' d : ℕ, (1 / 2 : ℝ) ^ d =
        ∑' p : ℕ × ℕ, (oddPointValue n p.1)⁻¹ * (1 / 2 : ℝ) ^ p.2 :=
    h.tsum_mul_tsum hgeom hpair
  have hgeomSum : ∑' d : ℕ, (1 / 2 : ℝ) ^ d = 2 := by
    rw [tsum_geometric_of_lt_one (by norm_num) (by norm_num)]
    norm_num
  have hle :
      ∑' k : ℕ, tOrbitReciprocal n k ≤
        ∑' p : ℕ × ℕ, (oddPointValue n p.1)⁻¹ * (1 / 2 : ℝ) ^ p.2 := by
    refine (summable_tOrbitReciprocal_of_oddPointValues hn h).tsum_le_tsum_of_inj
      (fun k : ℕ =>
        (nextOddIndex hn k, oddPointTime n (nextOddIndex hn k) - k))
      (nextOddIndex_pair_injective hn) (fun p _ => ?_) (fun k => ?_) hpair
    · exact mul_nonneg (hnonneg p.1) (hgeomNonneg p.2)
    · exact le_of_eq (tOrbitReciprocal_eq_oddPointValue_mul hn k)
  rw [hgeomSum] at hprod
  calc
    ∑' k : ℕ, tOrbitReciprocal n k ≤
        ∑' p : ℕ × ℕ, (oddPointValue n p.1)⁻¹ * (1 / 2 : ℝ) ^ p.2 := hle
    _ = (∑' j : ℕ, (oddPointValue n j)⁻¹) * 2 := hprod.symm
    _ = 2 * ∑' j : ℕ, (oddPointValue n j)⁻¹ := by ring

end Collatz
