import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Mixing.ConductorDFT

/-!
# L715 support: Mixing.ConductorIndex

Adapted from Lech Mazur (2026),
`Explicit Positive-Density Collatz Convergence in Logarithmic Time`,
upstream module `Erdos1135/Tao/Section6/ConductorIndex.lean` (Apache-2.0).
This excerpt retains selected source declarations, with imports and namespace
roots changed for the corpus. Retained declaration statements are preserved
under that relocation. Proof-script adjustments and edits to retained source
comments are listed in the claim folder's `Attribution/CHANGES.md`; exact edits
and selection are recorded beside it. Original notices are preserved.
-/



/-!
# Section 6 Conductor Index Arithmetic

This leaf packages the subtraction-free natural-number arithmetic used when
Tao's stopped tail has length `T = r + j`.  The structural hypotheses identify
the tail and its conductor; the two coarse linear bounds record the numerical
separation needed to compare decay in `r` with decay in the ambient level `n`.

No stopping event, frequency factorization, or Fourier estimate is proved here.
-/

namespace Collatz.L715
namespace Tao

/-- The additive conductor convention expected by `ConductorDFT`, together
with positivity of the reduced level. -/
theorem taoSection6_conductor_add_eq_tail_and_positive
    {n m k T j r : ℕ}
    (htail : k + 1 + T = n) (hconductor : j + r = T)
    (hhead : k + 1 ≤ m) (hfrequency : j < n - m) :
    r + j = T ∧ 1 ≤ r := by
  omega

/-- A frequency excluded from the level-`m` fiber average leaves at least
`m-k` digits in the reduced conductor. -/
theorem taoSection6_m_sub_k_le_conductor
    {n m k T j r : ℕ}
    (htail : k + 1 + T = n) (hconductor : j + r = T)
    (hhead : k + 1 ≤ m) (hfrequency : j < n - m) :
    m - k ≤ r := by
  omega

/-- Combined source indexing for a stopped head of length `k+1`, a discarded
frequency valuation `j`, and a reduced conductor `r`. -/
theorem taoSection6_head_add_frequency_add_conductor_eq
    {n k T j r : ℕ}
    (htail : k + 1 + T = n) (hconductor : j + r = T) :
    k + j + 1 + r = n := by
  omega

/-- The coarse source-regime bounds `m ≥ 0.9n` and `k ≤ 0.85n` leave a gap
of at least `n/20` between `m` and `k`. -/
theorem taoSection6_n_le_twenty_mul_m_sub_k
    {n m k : ℕ} (hhead : k + 1 ≤ m)
    (hm : 9 * n ≤ 10 * m) (hk : 20 * k ≤ 17 * n) :
    n ≤ 20 * (m - k) := by
  omega

/-- Complete additive conductor-index packet for the later stopped-tail decay
consumer.  In particular, the checked primitive estimate at level `r` is
available and `r` is at least a fixed positive fraction of `n`. -/
theorem taoSection6_conductor_index_bounds
    {n m k T j r : ℕ}
    (htail : k + 1 + T = n) (hconductor : j + r = T)
    (hhead : k + 1 ≤ m) (hfrequency : j < n - m)
    (hm : 9 * n ≤ 10 * m) (hk : 20 * k ≤ 17 * n) :
    r + j = T ∧
      1 ≤ r ∧
      m - k ≤ r ∧
      n ≤ 20 * (m - k) ∧
      n ≤ 20 * r := by
  have hadd_pos :=
    taoSection6_conductor_add_eq_tail_and_positive
      htail hconductor hhead hfrequency
  have hmkr :=
    taoSection6_m_sub_k_le_conductor
      htail hconductor hhead hfrequency
  have hnmk := taoSection6_n_le_twenty_mul_m_sub_k hhead hm hk
  omega

end Tao
end Collatz.L715
