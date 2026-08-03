/-
The dyadic occupancy condition and the fifth equivalence in the filed L325
package.
-/
import Collatz.G2Divergence.L325_DivcloseEquivalencePackage.AnalyticEquivalences

namespace Collatz

open scoped BigOperators Topology

/-! ## Dyadic blocks and occupancies -/

/-- Indices whose odd point belongs to the `j`-th dyadic block.  The
definition by `Nat.log` makes the partition canonical; the interval form is
proved below. -/
def divcloseBlockSet (n j : ℕ) : Set ℕ :=
  {p | Nat.log 2 (oddPointNat n p) = j}

/-- The filed occupancy `V_j`.  On a divergent positive orbit the type is
finite, as proved below. -/
noncomputable def divcloseOccupancy (n j : ℕ) : ℕ :=
  Nat.card (divcloseBlockSet n j)

/-- The reciprocal sum inside one dyadic block. -/
noncomputable def divcloseBlockReciprocal (n j : ℕ) : ℝ :=
  ∑' p : divcloseBlockSet n j, (oddPointValue n p.1)⁻¹

/-- The filed occupancy weight `V_j/2^j`. -/
noncomputable def divcloseOccupancyWeight (n j : ℕ) : ℝ :=
  (divcloseOccupancy n j : ℝ) / (2 : ℝ) ^ j

/-- (5) Summability of the dyadic occupancy weights. -/
def divcloseOccupancySummable (n : ℕ) : Prop :=
  Summable (divcloseOccupancyWeight n)

/-- The `Nat.log` coordinate is exactly the filed half-open dyadic block. -/
theorem divclose_mem_block_iff {n : ℕ} (hn : 1 ≤ n) (p j : ℕ) :
    p ∈ divcloseBlockSet n j ↔
      2 ^ j ≤ oddPointNat n p ∧ oddPointNat n p < 2 ^ (j + 1) := by
  change Nat.log 2 (oddPointNat n p) = j ↔ _
  constructor
  · intro hlog
    constructor
    · rw [← hlog]
      exact Nat.pow_log_le_self 2 (by
        have := oddPointNat_pos hn p
        omega)
    · rw [← hlog]
      exact Nat.lt_pow_succ_log_self Nat.one_lt_two _
  · rintro ⟨hlo, hhi⟩
    exact Nat.log_eq_of_pow_le_of_lt_pow hlo hhi

/-- Each block is finite when the odd points are pairwise distinct: their
indices inject into the finite interval below `2^(j+1)`. -/
theorem divcloseBlockSet_finite {n : ℕ} (hn : 1 ≤ n)
    (hinj : Function.Injective (oddPointNat n)) (j : ℕ) :
    Finite (divcloseBlockSet n j) := by
  let f : divcloseBlockSet n j → Fin (2 ^ (j + 1)) := fun p =>
    ⟨oddPointNat n p.1, (divclose_mem_block_iff hn p.1 j).1 p.2 |>.2⟩
  apply Finite.of_injective f
  intro a b hab
  apply Subtype.ext
  apply hinj
  exact congrArg Fin.val hab

/-- The dyadic blocks form a unique partition of all odd-point indices. -/
theorem divcloseBlockSet_partition (n : ℕ) :
    ∀ p : ℕ, ∃! j : ℕ, p ∈ divcloseBlockSet n j := by
  intro p
  refine ⟨Nat.log 2 (oddPointNat n p), rfl, ?_⟩
  intro j hj
  exact hj.symm

private theorem divclose_block_tsum_const {n : ℕ} (hn : 1 ≤ n)
    (hinj : Function.Injective (oddPointNat n)) (j : ℕ) (c : ℝ) :
    (∑' _p : divcloseBlockSet n j, c) =
      (divcloseOccupancy n j : ℝ) * c := by
  letI : Finite (divcloseBlockSet n j) := divcloseBlockSet_finite hn hinj j
  letI : Fintype (divcloseBlockSet n j) := Fintype.ofFinite _
  rw [tsum_fintype, divcloseOccupancy, Nat.card_eq_fintype_card]
  simp

private theorem divclose_block_recip_lower {n : ℕ} (hn : 1 ≤ n)
    (j : ℕ) (p : divcloseBlockSet n j) :
    1 / (2 : ℝ) ^ (j + 1) < (oddPointValue n p.1)⁻¹ := by
  have hnat := (divclose_mem_block_iff hn p.1 j).1 p.2 |>.2
  have hreal : oddPointValue n p.1 < (2 : ℝ) ^ (j + 1) := by
    change (oddPointNat n p.1 : ℝ) < (2 : ℝ) ^ (j + 1)
    exact_mod_cast hnat
  simpa [one_div] using
    one_div_lt_one_div_of_lt (oddPointValue_pos hn p.1) hreal

private theorem divclose_block_recip_upper {n : ℕ} (hn : 1 ≤ n)
    (j : ℕ) (p : divcloseBlockSet n j) :
    (oddPointValue n p.1)⁻¹ ≤ 1 / (2 : ℝ) ^ j := by
  have hnat := (divclose_mem_block_iff hn p.1 j).1 p.2 |>.1
  have hreal : (2 : ℝ) ^ j ≤ oddPointValue n p.1 := by
    change (2 : ℝ) ^ j ≤ (oddPointNat n p.1 : ℝ)
    exact_mod_cast hnat
  simpa [one_div] using
    one_div_le_one_div_of_le (show 0 < (2 : ℝ) ^ j by positivity) hreal

/-- Per-block lower half of the filed dyadic bracket. -/
theorem divclose_block_lower_bound {n : ℕ} (hn : 1 ≤ n)
    (hinj : Function.Injective (oddPointNat n)) (j : ℕ) :
    (divcloseOccupancy n j : ℝ) / (2 : ℝ) ^ (j + 1) ≤
      divcloseBlockReciprocal n j := by
  letI : Finite (divcloseBlockSet n j) := divcloseBlockSet_finite hn hinj j
  have h := Summable.tsum_le_tsum
    (fun p : divcloseBlockSet n j =>
      (divclose_block_recip_lower hn j p).le)
    (Summable.of_finite : Summable
      (fun _p : divcloseBlockSet n j => 1 / (2 : ℝ) ^ (j + 1)))
    (Summable.of_finite : Summable
      (fun p : divcloseBlockSet n j => (oddPointValue n p.1)⁻¹))
  rw [divclose_block_tsum_const hn hinj j] at h
  simpa [divcloseBlockReciprocal, div_eq_mul_inv] using h

/-- Per-block upper half of the filed dyadic bracket. -/
theorem divclose_block_upper_bound {n : ℕ} (hn : 1 ≤ n)
    (hinj : Function.Injective (oddPointNat n)) (j : ℕ) :
    divcloseBlockReciprocal n j ≤ divcloseOccupancyWeight n j := by
  letI : Finite (divcloseBlockSet n j) := divcloseBlockSet_finite hn hinj j
  have h := Summable.tsum_le_tsum
    (fun p : divcloseBlockSet n j => divclose_block_recip_upper hn j p)
    (Summable.of_finite : Summable
      (fun p : divcloseBlockSet n j => (oddPointValue n p.1)⁻¹))
    (Summable.of_finite : Summable
      (fun _p : divcloseBlockSet n j => 1 / (2 : ℝ) ^ j))
  rw [divclose_block_tsum_const hn hinj j] at h
  simpa [divcloseBlockReciprocal, divcloseOccupancyWeight, div_eq_mul_inv]
    using h

/-- The lower block bound is strict for the block containing the initial odd
point, so the eventual global lower bracket is strict. -/
theorem divclose_initial_block_lower_strict {n : ℕ} (hn : 1 ≤ n)
    (hinj : Function.Injective (oddPointNat n)) :
    (divcloseOccupancy n (Nat.log 2 (oddPointNat n 0)) : ℝ) /
        (2 : ℝ) ^ (Nat.log 2 (oddPointNat n 0) + 1) <
      divcloseBlockReciprocal n (Nat.log 2 (oddPointNat n 0)) := by
  let j := Nat.log 2 (oddPointNat n 0)
  letI : Finite (divcloseBlockSet n j) := divcloseBlockSet_finite hn hinj j
  let p0 : divcloseBlockSet n j := ⟨0, rfl⟩
  have h := Summable.tsum_lt_tsum
    (fun p : divcloseBlockSet n j => (divclose_block_recip_lower hn j p).le)
    (divclose_block_recip_lower hn j p0)
    (Summable.of_finite : Summable
      (fun _p : divcloseBlockSet n j => 1 / (2 : ℝ) ^ (j + 1)))
    (Summable.of_finite : Summable
      (fun p : divcloseBlockSet n j => (oddPointValue n p.1)⁻¹))
  rw [divclose_block_tsum_const hn hinj j] at h
  simpa [j, divcloseBlockReciprocal, div_eq_mul_inv] using h

/-! ## Regrouping and summability equivalence -/

/-- Summability is unchanged by the canonical dyadic partition. -/
theorem divclose_odd_reciprocal_iff_block_reciprocal {n : ℕ} (hn : 1 ≤ n)
    (hinj : Function.Injective (oddPointNat n)) :
    divcloseOddReciprocalSummable n ↔
      Summable (divcloseBlockReciprocal n) := by
  rw [divcloseOddReciprocalSummable,
    summable_partition (fun p => inv_nonneg.mpr (oddPointValue_pos hn p).le)
      (divcloseBlockSet_partition n)]
  constructor
  · exact fun h => h.2
  · intro h
    refine ⟨?_, h⟩
    intro j
    letI : Finite (divcloseBlockSet n j) := divcloseBlockSet_finite hn hinj j
    exact Summable.of_finite

/-- The total reciprocal odd-point sum equals the iterated block sum. -/
theorem divclose_tsum_odd_eq_tsum_blocks {n : ℕ}
    (hsum : divcloseOddReciprocalSummable n) :
    (∑' p, (oddPointValue n p)⁻¹) =
      ∑' j, divcloseBlockReciprocal n j := by
  let s : ℕ → Set ℕ := divcloseBlockSet n
  have hpart : ∀ p : ℕ, ∃! j : ℕ, p ∈ s j := divcloseBlockSet_partition n
  let e := Set.sigmaEquiv s hpart
  have hsigma : Summable
      (fun q : (j : ℕ) × s j => (oddPointValue n q.2.1)⁻¹) := by
    have hsigma' : Summable
        ((fun p : ℕ => (oddPointValue n p)⁻¹) ∘ e) :=
      (e.summable_iff).2 hsum
    simpa [Function.comp_def, e, Set.sigmaEquiv] using hsigma'
  calc
    (∑' p, (oddPointValue n p)⁻¹) =
        ∑' q : (j : ℕ) × s j, (oddPointValue n q.2.1)⁻¹ := by
      symm
      simpa [e, Set.sigmaEquiv] using
        (e.tsum_eq (fun p : ℕ => (oddPointValue n p)⁻¹))
    _ = ∑' j, ∑' p : s j, (oddPointValue n p.1)⁻¹ := hsigma.tsum_sigma
    _ = ∑' j, divcloseBlockReciprocal n j := rfl

private theorem divclose_occupancy_weight_nonneg (n j : ℕ) :
    0 ≤ divcloseOccupancyWeight n j := by
  unfold divcloseOccupancyWeight
  positivity

private theorem divclose_block_reciprocal_nonneg (n j : ℕ) :
    0 ≤ divcloseBlockReciprocal n j := by
  unfold divcloseBlockReciprocal
  exact tsum_nonneg fun p => inv_nonneg.mpr (Nat.cast_nonneg _)

private theorem divclose_weight_le_two_blocks {n : ℕ} (hn : 1 ≤ n)
    (hinj : Function.Injective (oddPointNat n)) (j : ℕ) :
    divcloseOccupancyWeight n j ≤ 2 * divcloseBlockReciprocal n j := by
  have hlo := divclose_block_lower_bound hn hinj j
  have hid : divcloseOccupancyWeight n j =
      2 * ((divcloseOccupancy n j : ℝ) / (2 : ℝ) ^ (j + 1)) := by
    unfold divcloseOccupancyWeight
    rw [pow_succ]
    field_simp
  rw [hid]
  exact mul_le_mul_of_nonneg_left hlo (by norm_num)

/-- Block reciprocal summability is equivalent to the filed occupancy
condition. -/
theorem divclose_block_reciprocal_iff_occupancy {n : ℕ} (hn : 1 ≤ n)
    (hinj : Function.Injective (oddPointNat n)) :
    Summable (divcloseBlockReciprocal n) ↔ divcloseOccupancySummable n := by
  constructor
  · intro hblock
    exact Summable.of_nonneg_of_le
      (divclose_occupancy_weight_nonneg n)
      (divclose_weight_le_two_blocks hn hinj)
      (hblock.mul_left 2)
  · intro hweight
    exact Summable.of_nonneg_of_le
      (divclose_block_reciprocal_nonneg n)
      (divclose_block_upper_bound hn hinj)
      hweight

/-- Conditions (1) and (5) are equivalent. -/
theorem divclose_odd_reciprocal_iff_occupancy {n : ℕ} (hn : 1 ≤ n)
    (hinj : Function.Injective (oddPointNat n)) :
    divcloseOddReciprocalSummable n ↔ divcloseOccupancySummable n :=
  (divclose_odd_reciprocal_iff_block_reciprocal hn hinj).trans
    (divclose_block_reciprocal_iff_occupancy hn hinj)

/-- The exact filed dyadic bracket, including its strict lower inequality. -/
theorem divclose_dyadic_tsum_bracket {n : ℕ} (hn : 1 ≤ n)
    (hinj : Function.Injective (oddPointNat n))
    (hsum : divcloseOddReciprocalSummable n) :
    (∑' j, (divcloseOccupancy n j : ℝ) / (2 : ℝ) ^ (j + 1)) <
        ∑' p, (oddPointValue n p)⁻¹ ∧
      (∑' p, (oddPointValue n p)⁻¹) ≤
        ∑' j, divcloseOccupancyWeight n j := by
  have hblocks : Summable (divcloseBlockReciprocal n) :=
    (divclose_odd_reciprocal_iff_block_reciprocal hn hinj).1 hsum
  have hweight : Summable (divcloseOccupancyWeight n) :=
    (divclose_block_reciprocal_iff_occupancy hn hinj).1 hblocks
  have heq := divclose_tsum_odd_eq_tsum_blocks hsum
  constructor
  · have hstrict := Summable.tsum_lt_tsum_of_nonneg
      (fun j => by positivity :
        ∀ j : ℕ, 0 ≤ (divcloseOccupancy n j : ℝ) / (2 : ℝ) ^ (j + 1))
      (divclose_block_lower_bound hn hinj)
      (divclose_initial_block_lower_strict hn hinj)
      hblocks
    rwa [← heq] at hstrict
  · have hupper := Summable.tsum_le_tsum
      (divclose_block_upper_bound hn hinj) hblocks hweight
    rwa [← heq] at hupper

/-- The filed five-way equivalence, displayed as adjacent equivalences in
the exact order (1)--(5). -/
theorem divclose_five_way_equivalent {n : ℕ} (hn : 1 ≤ n)
    (hinj : Function.Injective (oddPointNat n)) :
    (divcloseOddReciprocalSummable n ↔ divcloseProductFinite n) ∧
      (divcloseProductFinite n ↔ divcloseYFinite n) ∧
      (divcloseYFinite n ↔ divcloseRReciprocalSummable n) ∧
      (divcloseRReciprocalSummable n ↔ divcloseOccupancySummable n) := by
  have h12 := divclose_odd_reciprocal_iff_product_finite hn
  have h23 := divclose_product_finite_iff_Y_finite hn
  have h34 := divclose_Y_finite_iff_R_reciprocal hn
  have h15 := divclose_odd_reciprocal_iff_occupancy hn hinj
  exact ⟨h12, h23, h34,
    h34.symm.trans (h23.symm.trans (h12.symm.trans h15))⟩

/-- Divergent-orbit specialization explicitly witnessing the parenthetical
"in particular any divergent orbit" in the filed clause. -/
theorem divclose_five_way_equivalent_of_diverges {n : ℕ} (hn : 1 ≤ n)
    (hdiv : TOrbitDiverges n) :
    (divcloseOddReciprocalSummable n ↔ divcloseProductFinite n) ∧
      (divcloseProductFinite n ↔ divcloseYFinite n) ∧
      (divcloseYFinite n ↔ divcloseRReciprocalSummable n) ∧
      (divcloseRReciprocalSummable n ↔ divcloseOccupancySummable n) :=
  divclose_five_way_equivalent hn (oddPointNat_injective hn hdiv)

end Collatz
