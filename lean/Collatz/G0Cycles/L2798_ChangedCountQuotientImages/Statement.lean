/-
Collatz/G0Cycles/L2798_ChangedCountQuotientImages/Statement.lean -- the
statement of claim L2798 (changed-count quotient images).

Wiki claim: wiki/theory/g0_cycles/L2798_changed_count_quotient_images.
Statement field: Let a primitive rational odd cycle of an odd map m x+d,
m>=3 and d odd, have K nonzero phases X_i of one sign and common odd
reduced denominator b. Choose integer powers of two P_i, odd p>0,
integer q>=2, R>=0, and require gcd(q,b/gcd(b,p))=1. Form
centered-residue lifts of p P_i X_i modulo q, divide their differences
by q, and remove the power of two. Any directed cycle of actual odd-map
edges on the resulting candidates, embedded in one cyclic subsequence of
the K source phases, has its literal target word, common reduced
denominator exactly b/gcd(b,p), and the decorated inverse
X_i=(q P'_j Y_j+r_j)/(p P_i). Its distinct vertex count is its primitive
period. Integer sources therefore give integer targets with unchanged
forcing. Requiring the source sign, excluding 1 in the positive 3x+1
case, and imposing smaller original lexicographic rank (period, absolute
maximum) gives a nontrivial rank-decreasing literal target. No existence
of an accepted cycle is asserted.

Rendering notes:

* The odd map is `oddMap m d x = (m x + d) / 2 ^ v2(m x + d)` on `ℚ`
  (`padicValRat 2`), with `m d : ℤ`, `3 ≤ m`, `Odd d`. An odd cycle
  (`IsOddCycle`) has phases with odd numerator and denominator, every
  row `m X_i + d` nonzero with 2-adic valuation at least one (the
  exact exponent `e_i >= 1`), and `X_(i+1) = oddMap m d X_i` cyclically
  (`finRotate`). "Primitive" is: nonempty with distinct phases
  (`IsPrimitiveOddCycle`), so the period is `K`.
* "Nonzero phases of one sign" is all `X_i > 0` or all `X_i < 0`
  (nonzero follows); the common reduced denominator is
  `(X i).den = b`.
* `P_i = 2 ^ e i` with `e i : ℕ`: the proof page takes the `P_i` to be
  positive integer powers of two. `p` is a natural number with
  `Odd p` (so `p > 0`), `q R : ℕ` with `2 ≤ q`.
* The centered residue `r_i^0` of `w = p P_i X_i` modulo `q` is
  specified by `IsCenteredResidue q w r`: `-q/2 <= r < q/2` and
  `q ∣ w.num - w.den * r`. Under `gcd(q, b/gcd(b,p)) = 1` (a
  hypothesis; `w.den = b/gcd(b,p)`) exactly one such `r` exists, so
  quantifying over all `r0` satisfying it is the card's choice.
* A candidate from source phase `i` and `z` with `|z| <= R` has lift
  `r = r0_i + q z`, `V = quotientValue (the card's (p P_i X_i - r)/q)`,
  required nonzero, and `Y = oddPart V = V / 2 ^ v2(V)`.
* "Directed cycle of actual odd-map edges on the candidates": a family
  `Y : Fin k → ℚ`, `k >= 1`, of pairwise distinct candidates (each with
  its own source index `ι j` and `z j`), every edge being
  `Y_(j+1) = oddMap m d Y_j` with nonzero numerator and valuation at
  least one. "Embedded in one cyclic subsequence of the K source
  phases" is: the sequence `ι` of source indices has at most one cyclic
  descent, i.e. is strictly increasing after rotating the starting
  vertex; in particular distinct vertices carry distinct source
  indices.
* The literal target word is the row identity
  `2 ^ f_j Y_(j+1) = m Y_j + d`, `f_j = v2(m Y_j + d)`; the decorated
  inverse is stated with `P'_j = 2 ^ v2(V_j)` and `r_j = r0 + q z_j`
  and `P_i = 2 ^ e i`. The vertex count is `(univ.image Y).card`, and
  the primitive period is `Function.minimalPeriod (oddMap m d) (Y 0)`.
* "Integer sources give integer targets" is: `b = 1` (all source phases
  integers) implies every `Y j` is an odd integer; unchanged forcing is
  that the same `m`, `d` appear in the rows.
* The final sentence: with the target of the source's sign (all `Y j`
  of the sign of the source), nontrivial (in the positive `3x+1` case,
  `m = 3`, `d = 1`, source positive, no `Y j` equals `1`) and of
  smaller original rank, namely `k < K` or (`k = K` and the maximum of
  `|Y j|` is below that of `|X i|`, rendered as `∃ i, ∀ j, |Y j| <
  |X i|`), the target is a `IsRankDecreasingTarget`: a primitive odd
  cycle of the same map with these three properties.
-/
import Mathlib

namespace Collatz.L2798

/-- The odd map `x -> (m x + d) / 2 ^ v2(m x + d)` on rationals. -/
noncomputable def oddMap (m d : ℤ) (x : ℚ) : ℚ :=
  ((m : ℚ) * x + d) / (2 : ℚ) ^ padicValRat 2 ((m : ℚ) * x + d)

/-- A cyclic family of odd rationals whose rows are actual edges of the
odd map: nonzero numerator with exact exponent at least one. -/
def IsOddCycle (m d : ℤ) (K : ℕ) (X : Fin K → ℚ) : Prop :=
  ∀ i, Odd (X i).num ∧ Odd (X i).den ∧ (m : ℚ) * X i + d ≠ 0 ∧
    1 ≤ padicValRat 2 ((m : ℚ) * X i + d) ∧
    X (finRotate K i) = oddMap m d (X i)

/-- A primitive odd cycle: nonempty with distinct phases. -/
def IsPrimitiveOddCycle (m d : ℤ) (K : ℕ) (X : Fin K → ℚ) : Prop :=
  0 < K ∧ IsOddCycle m d K X ∧ Function.Injective X

/-- `r` is the centered residue of `w` modulo `q`:
`-q/2 <= r < q/2` and `w ≡ r` modulo `q`. -/
def IsCenteredResidue (q : ℕ) (w : ℚ) (r : ℤ) : Prop :=
  -(q : ℤ) ≤ 2 * r ∧ 2 * r < q ∧ (q : ℤ) ∣ w.num - w.den * r

/-- The difference of `p 2^e x` and the lift `r`, divided by `q`. -/
noncomputable def quotientValue (p q e : ℕ) (x : ℚ) (r : ℤ) : ℚ :=
  ((p : ℚ) * (2 : ℚ) ^ e * x - r) / q

/-- Removal of the power of two. -/
noncomputable def oddPart (V : ℚ) : ℚ :=
  V / (2 : ℚ) ^ padicValRat 2 V

/-- The target has the sign of the source. -/
def SameSign (K k : ℕ) (X : Fin K → ℚ) (Y : Fin k → ℚ) : Prop :=
  ((∀ i, 0 < X i) ∧ ∀ j, 0 < Y j) ∨ ((∀ i, X i < 0) ∧ ∀ j, Y j < 0)

/-- In the positive `3x+1` case the target excludes `1`. -/
def NontrivialTarget (m d : ℤ) (K k : ℕ) (X : Fin K → ℚ)
    (Y : Fin k → ℚ) : Prop :=
  m = 3 → d = 1 → (∀ i, 0 < X i) → ∀ j, Y j ≠ 1

/-- Smaller lexicographic rank (period, absolute maximum). -/
def RankLT (K k : ℕ) (X : Fin K → ℚ) (Y : Fin k → ℚ) : Prop :=
  k < K ∨ (k = K ∧ ∃ i, ∀ j, |Y j| < |X i|)

/-- A nontrivial rank-decreasing target of the source. -/
def IsRankDecreasingTarget (m d : ℤ) (K k : ℕ) (X : Fin K → ℚ)
    (Y : Fin k → ℚ) : Prop :=
  IsPrimitiveOddCycle m d k Y ∧ SameSign K k X Y ∧
    NontrivialTarget m d K k X Y ∧ RankLT K k X Y

/-- Claim L2798. -/
def statement : Prop :=
  ∀ (m d : ℤ), 3 ≤ m → Odd d →
  ∀ (K : ℕ) (X : Fin K → ℚ), IsPrimitiveOddCycle m d K X →
  ((∀ i, 0 < X i) ∨ (∀ i, X i < 0)) →
  ∀ b : ℕ, (∀ i, (X i).den = b) →
  ∀ (e : Fin K → ℕ) (p q R : ℕ), Odd p → 2 ≤ q →
  Nat.Coprime q (b / Nat.gcd b p) →
  ∀ r0 : Fin K → ℤ,
  (∀ i, IsCenteredResidue q ((p : ℚ) * (2 : ℚ) ^ e i * X i) (r0 i)) →
  ∀ (k : ℕ) (hk : 0 < k) (Y : Fin k → ℚ) (ι : Fin k → Fin K)
    (z : Fin k → ℤ),
  (∀ j, |z j| ≤ (R : ℤ)) →
  (∀ j, quotientValue p q (e (ι j)) (X (ι j)) (r0 (ι j) + q * z j) ≠ 0 ∧
    Y j = oddPart
      (quotientValue p q (e (ι j)) (X (ι j)) (r0 (ι j) + q * z j))) →
  (∀ j, (m : ℚ) * Y j + d ≠ 0 ∧ 1 ≤ padicValRat 2 ((m : ℚ) * Y j + d) ∧
    Y (finRotate k j) = oddMap m d (Y j)) →
  Function.Injective Y →
  (Finset.univ.filter fun j : Fin k => ι (finRotate k j) ≤ ι j).card ≤ 1 →
    IsOddCycle m d k Y ∧
    (∀ j, (2 : ℚ) ^ padicValRat 2 ((m : ℚ) * Y j + d) * Y (finRotate k j)
        = (m : ℚ) * Y j + d) ∧
    (∀ j, (Y j).den = b / Nat.gcd b p) ∧
    (∀ j, X (ι j) =
      ((q : ℚ) * (2 : ℚ) ^ padicValRat 2
          (quotientValue p q (e (ι j)) (X (ι j)) (r0 (ι j) + q * z j))
          * Y j + ((r0 (ι j) + q * z j : ℤ) : ℚ))
        / ((p : ℚ) * (2 : ℚ) ^ e (ι j))) ∧
    (Finset.univ.image Y).card = k ∧
    Function.minimalPeriod (oddMap m d) (Y ⟨0, hk⟩) = k ∧
    (b = 1 → ∀ j, ∃ y : ℤ, Odd y ∧ Y j = y) ∧
    (SameSign K k X Y → NontrivialTarget m d K k X Y → RankLT K k X Y →
      IsRankDecreasingTarget m d K k X Y)

end Collatz.L2798
