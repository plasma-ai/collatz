/-
Collatz/G1Tower/L3164_TwoVectorSquarefreeSelection/Statement.lean -- the
statement of claim L3164 (two independent short lattice vectors and a
bounded squarefree-pencil criterion).

Wiki claim: wiki/theory/g1_tower/L3164_two_vector_squarefree_selection.
Statement field: If Lambda is a full-rank subgroup of Z^N of index d, N>=2, and
B>=1 is an integer satisfying (B+1)^(N-1)>d, then Lambda contains
two linearly independent vectors of coefficient sup norm at most B.
If p,q in Z[X] are linearly independent, have degree at most n>=1,
and their gcd over Q is squarefree, then p+tq is squarefree for some
integer t in {0,...,2n-2}; its coefficient 1-norm is at most
(2n-1) max(||p||_1,||q||_1). A common repeated factor cannot be
removed by any such pencil. The lattice assertion alone does not
imply the squarefree-gcd hypothesis.

Rendering notes:

* The claim is the conjunction of four named parts: `latticePart`,
  `pencilPart`, `repeatedFactorPart`, `latticeNotEnoughPart`.
* "Full-rank subgroup of Z^N of index d" is `Lam : AddSubgroup (Fin N → ℤ)`
  with `Lam.index = d` and `0 < d`: a subgroup of Z^N has full rank
  exactly when its index is finite, and Mathlib's `index` is `0` for an
  infinite index. `N`, `B`, `d` are naturals with `2 ≤ N`, `1 ≤ B`.
* "Coefficient sup norm at most B" is `|v i| ≤ B` for every coordinate
  `i`; "linearly independent" is `LinearIndependent ℤ ![v, w]`, and
  likewise `![p, q]` in `Z[X]` (equivalent to independence over Q).
* "Degree at most n" is `natDegree ≤ n`, so the zero polynomial has no
  special status (it is excluded by independence).
* The gcd over Q is `EuclideanDomain.gcd` of the images in `Q[X]`
  (`gcdQ`); squarefreeness of the gcd, and of `p + t q`, is
  `Squarefree` in `Q[X]` (`ratMap` is coefficientwise `Int.cast`).
  Over `Z[X]` the content would enter, which the proof's root argument
  does not address, so the squarefreeness is over Q, as "gcd over Q"
  indicates.
* The pencil member is `p + C t * q` for an integer `t`, with
  `0 ≤ t ≤ 2n - 2`. Its coefficient 1-norm is `l1Norm`, the sum of
  absolute values of the coefficients; the bound is stated in `ℤ`.
* "A common repeated factor cannot be removed by any such pencil" is
  `repeatedFactorPart`: under the same hypotheses on `p`, `q`, `n`,
  but with a non-squarefree gcd over Q (a repeated factor), no integer
  `t` makes `p + t q` squarefree.
* "The lattice assertion alone does not imply the squarefree-gcd
  hypothesis" is `latticeNotEnoughPart`: some instance of the lattice
  hypotheses (with `Lam` and `B` as in the first part) has the
  conclusion of the lattice assertion (two independent short vectors
  exist), while the polynomials of every independent pair of short
  vectors of `Lam` (the vector `v` read as `sum v_i X^i`, `coeffPoly`)
  have non-squarefree gcd over Q, so that no pencil member is
  squarefree.
-/
import Mathlib

namespace Collatz.L3164

/-- The coefficient 1-norm of an integer polynomial. -/
def l1Norm (p : Polynomial ℤ) : ℤ :=
  ∑ i ∈ p.support, |p.coeff i|

/-- The polynomial `sum v_i X^i` of a coefficient vector. -/
noncomputable def coeffPoly {N : ℕ} (v : Fin N → ℤ) : Polynomial ℤ :=
  ∑ i : Fin N, Polynomial.monomial (i : ℕ) (v i)

/-- The image of an integer polynomial in `Q[X]`. -/
noncomputable def ratMap (p : Polynomial ℤ) : Polynomial ℚ :=
  Polynomial.map (Int.castRingHom ℚ) p

/-- The gcd over Q of two integer polynomials. -/
noncomputable def gcdQ (p q : Polynomial ℤ) : Polynomial ℚ :=
  EuclideanDomain.gcd (ratMap p) (ratMap q)

/-- A full-rank subgroup of `Z^N` of index `d` with `(B+1)^(N-1) > d`
contains two independent vectors of sup norm at most `B`. -/
def latticePart : Prop :=
  ∀ (N : ℕ) (Lam : AddSubgroup (Fin N → ℤ)) (d B : ℕ),
    2 ≤ N → 0 < d → Lam.index = d → 1 ≤ B → d < (B + 1) ^ (N - 1) →
      ∃ v ∈ Lam, ∃ w ∈ Lam, LinearIndependent ℤ ![v, w] ∧
        (∀ i, |v i| ≤ (B : ℤ)) ∧ (∀ i, |w i| ≤ (B : ℤ))

/-- Independent `p, q` of degree at most `n` with squarefree gcd over Q
have a squarefree pencil member `p + t q`, `0 ≤ t ≤ 2n - 2`, of
controlled 1-norm. -/
def pencilPart : Prop :=
  ∀ (n : ℕ) (p q : Polynomial ℤ), 1 ≤ n → LinearIndependent ℤ ![p, q] →
    p.natDegree ≤ n → q.natDegree ≤ n → Squarefree (gcdQ p q) →
      ∃ t : ℤ, 0 ≤ t ∧ t ≤ 2 * (n : ℤ) - 2 ∧
        Squarefree (ratMap (p + Polynomial.C t * q)) ∧
        l1Norm (p + Polynomial.C t * q) ≤
          (2 * (n : ℤ) - 1) * max (l1Norm p) (l1Norm q)

/-- A common repeated factor survives every pencil member. -/
def repeatedFactorPart : Prop :=
  ∀ (n : ℕ) (p q : Polynomial ℤ), 1 ≤ n → LinearIndependent ℤ ![p, q] →
    p.natDegree ≤ n → q.natDegree ≤ n → ¬ Squarefree (gcdQ p q) →
      ∀ t : ℤ, ¬ Squarefree (ratMap (p + Polynomial.C t * q))

/-- The lattice assertion alone does not give the squarefree gcd: an
instance of the lattice hypotheses whose every independent pair of short
vectors has non-squarefree gcd (hence no squarefree pencil member). -/
def latticeNotEnoughPart : Prop :=
  ∃ (N : ℕ) (Lam : AddSubgroup (Fin N → ℤ)) (d B : ℕ),
    2 ≤ N ∧ 0 < d ∧ Lam.index = d ∧ 1 ≤ B ∧ d < (B + 1) ^ (N - 1) ∧
    (∃ v ∈ Lam, ∃ w ∈ Lam, LinearIndependent ℤ ![v, w] ∧
        (∀ i, |v i| ≤ (B : ℤ)) ∧ (∀ i, |w i| ≤ (B : ℤ))) ∧
    ∀ v ∈ Lam, ∀ w ∈ Lam, LinearIndependent ℤ ![v, w] →
      (∀ i, |v i| ≤ (B : ℤ)) → (∀ i, |w i| ≤ (B : ℤ)) →
        ¬ Squarefree (gcdQ (coeffPoly v) (coeffPoly w)) ∧
        ∀ t : ℤ, ¬ Squarefree
          (ratMap (coeffPoly v + Polynomial.C t * coeffPoly w))

/-- The statement of claim L3164. -/
def statement : Prop :=
  latticePart ∧ pencilPart ∧ repeatedFactorPart ∧ latticeNotEnoughPart

end Collatz.L3164
