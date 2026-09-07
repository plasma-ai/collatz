import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Mixing.Corollary63

/-!
# L715 support: Mixing.HeadGate

Adapted from Lech Mazur (2026),
`Explicit Positive-Density Collatz Convergence in Logarithmic Time`,
upstream module `Erdos1135/Tao/Section6/HeadGate.lean` (Apache-2.0).
This excerpt retains selected source declarations, with imports and namespace
roots changed for the corpus. Retained declaration statements are preserved
under that relocation. Proof-script adjustments and edits to retained source
comments are listed in the claim folder's `Attribution/CHANGES.md`; exact edits
and selection are recorded beside it. Original notices are preserved.
-/



/-!
# Section 6 Fixed Head Gate

This deterministic leaf records Tao's head-only event `E_k ∩ B_k ∩ C_{k,l}`.
It contains no tail, PMF, residue map, Fourier declaration, or star-range
hypothesis.
-/

namespace Collatz.L715
namespace Tao

noncomputable section

/-- Tao's exact fixed-head gate: source length, inclusive typicality, the two
sides of the stopping crossing, and exact total weight. -/
noncomputable def taoSection6HeadGate
    (CA : ℝ) (n k l : ℕ) (head : List ℕ+) : Prop :=
  head.length = k + 1 ∧
    taoCor63StarInclusiveTypical CA n head ∧
    ((taoTupleWeight (head.take k) : ℕ) : ℝ) ≤ taoCor63StarQ CA n ∧
    taoCor63StarQ CA n < ((taoTupleWeight head : ℕ) : ℝ) ∧
    taoTupleWeight head = l

theorem taoSection6HeadGate_length
    {CA : ℝ} {n k l : ℕ} {head : List ℕ+}
    (h : taoSection6HeadGate CA n k l head) :
    head.length = k + 1 :=
  h.1

theorem taoSection6HeadGate_typical
    {CA : ℝ} {n k l : ℕ} {head : List ℕ+}
    (h : taoSection6HeadGate CA n k l head) :
    taoCor63StarInclusiveTypical CA n head :=
  h.2.1

theorem taoSection6HeadGate_crossing
    {CA : ℝ} {n k l : ℕ} {head : List ℕ+}
    (h : taoSection6HeadGate CA n k l head) :
    ((taoTupleWeight (head.take k) : ℕ) : ℝ) ≤ taoCor63StarQ CA n ∧
      taoCor63StarQ CA n < ((taoTupleWeight head : ℕ) : ℝ) :=
  ⟨h.2.2.1, h.2.2.2.1⟩

theorem taoSection6HeadGate_weight
    {CA : ℝ} {n k l : ℕ} {head : List ℕ+}
    (h : taoSection6HeadGate CA n k l head) :
    taoTupleWeight head = l :=
  h.2.2.2.2

end

end Tao
end Collatz.L715
