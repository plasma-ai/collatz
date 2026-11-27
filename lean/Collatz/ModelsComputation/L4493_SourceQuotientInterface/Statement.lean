/-
Collatz/ModelsComputation/L4493_SourceQuotientInterface/Statement.lean -- the
statement of claim L4493 (integral source-pair interface for binary ramps).

Wiki claim: wiki/theory/models_computation/burst_compression/L4493_source_quotient_interface.
Statement field: For n>=2 and one binary word, use M=18n, q=8/9, z=128/243,
the full-support lattice Lambda and the original pair (A_r,B_r) defined in the proof.
Lambda has rank n+1 and pair rank two. Its pair-zero lattice is exactly
(3^(2M+5)X-2^(3M+7)) times the lattice of integral vectors supported on
0..2n-1 killing rows 0..n. Division decreases degree and does not increase
sup norm. A nonzero paid vector with nonzero pair exists for every n>=2.
If F(z)=w is one fixed ordinary integer, all paid pairs satisfy A_r=wB_r
for sufficiently large n, with R_n, E and V as displayed in the proof.
The first-live-head inequality delta<2M+3-2J-4n is a sufficient
certificate for a negative three-adic pair ratio under its stated support conditions.

Rendering notes:

* The binary word is the infinite sequence `ε : ℕ → Bool` (`true` is the bit
  1), since `F` has all its coefficients; `q`, `z`, `C_j = prefixCount ε j`
  and `a_j = coeffA ε j` are the definitions of claim L4471's statement, and
  `F(X) = ∑ a_j X^j` is `L4471.seriesF ε`. `M = 18n` is `bigM n`; `N = 2n+1`
  is the length of the vectors `r : Fin (2n+1) → ℤ`, with `r_k = r k`.
* `u_h = h(h-1)/2 + C_(M+h) - C_M` is `shiftExp ε n h`, an integer for
  `h : ℤ` (ℤ division, exact since `h(h-1)` is even); `m_i(r)` is
  `rowVal ε n r i = ∑_k r_k q^(u_(i-k))` for `i : ℤ`, the power taken with
  an integer exponent.
* `Λ` is read as the ℤ-submodule of `ℤ^N` whose carrier is the set
  `latticeSet ε n` of vectors with `m_1(r) = ⋯ = m_n(r) = 0`; "rank `n+1`" is
  `Module.finrank ℤ Λ = n+1`.
* `Q_r = ∑ r_k q^(kM) X^k` is `polyQ n r` and `P_r = [Q_r F]_(degree<=M)` is
  `polyP ε n r`, the truncation `PowerSeries.trunc (M+1)` of the product of
  power series; `E = 328n²+106n`, `V = 540n²+160n+7` and
  `R_n = 9^(n²+1) 2^(16n²)` are `EE n`, `VV n` and `RR n`; the pair is
  `(A_r,B_r) = 3^E (P_r(z), Q_r(z))` with `A_r = pairA ε n r` and
  `B_r = pairB ε n r`, rational numbers. "Pair rank two" is read as: the
  ℚ-span of the image of `Λ` under `r ↦ (A_r,B_r)` in `ℚ × ℚ` has `finrank`
  2 (`pairRank`).
* A vector is paid when its sup norm `supNorm n r` (the maximum of the
  `|r_k|`, as a natural number) is at most `R_n`. The degree of a vector is
  the `natDegree` of `vecPoly n r = ∑ r_k X^k`; the factor
  `3^(2M+5)X - 2^(3M+7)` is `primePoly n`, the product is taken in `ℤ[X]`.
* "The pair-zero lattice is exactly `p` times the lattice of integral
  vectors supported on `0..2n-1` killing rows `0..n`" is the set equality
  `pairZeroSet ε n = {r | ∃ s ∈ killSet ε n, vecPoly r = p * vecPoly s}`,
  where `pairZeroSet` is `{r ∈ Λ | A_r = B_r = 0}` and `killSet` is the set of
  `s` with `s_(2n) = 0` and `m_0(s) = ⋯ = m_n(s) = 0`.
* "Division decreases degree and does not increase sup norm" is
  `divisionDescends`: whenever `vecPoly r = p * vecPoly s` with `r ≠ 0`, the
  quotient `s` has smaller `natDegree` and no larger sup norm.
* "A nonzero paid vector with nonzero pair exists" is `paidPairExists`: an
  `r ∈ Λ`, `r ≠ 0`, `supNorm r ≤ R_n`, with `(A_r,B_r) ≠ 0`.
* "`F(z) = w` is one fixed ordinary integer" is `w : ℤ` with `∑ a_j z^j = w`
  as a 2-adic sum: `HasSum` in `ℚ_[2]` of the terms `a_j z^j`. "For
  sufficiently large `n`" is the threshold `n0`, chosen after `ε` and `w`;
  "all paid pairs" is every paid `r ∈ Λ`. The part is stated for `n ≥ n0`
  with `n0` arbitrary (in particular it covers `n ≥ 2`).
* The first-live-head test (`headTest`): `r : ℤ^N` and `J : ℕ` with
  `J + 2n ≤ M - 2`, `m_i(r) = 0` for `1 - J ≤ i ≤ 0` and `m_(-J)(r) ≠ 0`;
  `v_3` is `padicValRat 3`, `τ = headTau` is the minimum over the `k` with
  `r_k ≠ 0` (the terms for `r_k = 0` are infinite and are left out; the
  minimum is `sInf` of a nonempty finite set of integers), `δ = headDelta` and
  `μ = headMu = 2M+3-2J-4n`. If `δ < μ` and `Q_r(z) ≠ 0` then
  `P_r(z) ≠ 0` and `v_3(P_r(z)/Q_r(z)) < 0`. The test is stated for every
  `r : ℤ^N` with these head conditions (not only `r ∈ Λ`); this is stronger
  than a statement for `r ∈ Λ`.
* All parts are asserted for every `ε` and every `n ≥ 2`, the part about `w`
  for every `ε` and every `w`.
-/
import Mathlib
import Collatz.ModelsComputation.L4471_RectangularEvaluationRank.Statement

namespace Collatz.L4493

open Polynomial

/-- `M = 18n`. -/
def bigM (n : ℕ) : ℕ := 18 * n

/-- `u_h = h(h-1)/2 + C_(M+h) - C_M`, with `M = 18n` and `C` the prefix
count of the binary word. -/
def shiftExp (ε : ℕ → Bool) (n : ℕ) (h : ℤ) : ℤ :=
  h * (h - 1) / 2 + (L4471.prefixCount ε ((bigM n : ℤ) + h).toNat : ℤ) -
    (L4471.prefixCount ε (bigM n) : ℤ)

/-- `m_i(r) = ∑_k r_k q^(u_(i-k))`. -/
noncomputable def rowVal (ε : ℕ → Bool) (n : ℕ) (r : Fin (2 * n + 1) → ℤ) (i : ℤ) : ℚ :=
  ∑ k : Fin (2 * n + 1), (r k : ℚ) * L4471.qBase ^ shiftExp ε n (i - (k : ℕ))

/-- The full-support lattice `Λ`: the integral vectors with `m_1 = ⋯ = m_n = 0`. -/
def latticeSet (ε : ℕ → Bool) (n : ℕ) : Set (Fin (2 * n + 1) → ℤ) :=
  {r | ∀ i : ℕ, 1 ≤ i → i ≤ n → rowVal ε n r (i : ℤ) = 0}

/-- `Q_r(X) = ∑ r_k q^(kM) X^k`. -/
noncomputable def polyQ (n : ℕ) (r : Fin (2 * n + 1) → ℤ) : ℚ[X] :=
  ∑ k : Fin (2 * n + 1), C ((r k : ℚ) * L4471.qBase ^ ((k : ℕ) * bigM n)) * X ^ (k : ℕ)

/-- `P_r = [Q_r F]_(degree ≤ M)`. -/
noncomputable def polyP (ε : ℕ → Bool) (n : ℕ) (r : Fin (2 * n + 1) → ℤ) : ℚ[X] :=
  PowerSeries.trunc (bigM n + 1) ((polyQ n r : PowerSeries ℚ) * L4471.seriesF ε)

/-- `E = 328n² + 106n`. -/
def EE (n : ℕ) : ℕ := 328 * n ^ 2 + 106 * n

/-- `V = 540n² + 160n + 7`. -/
def VV (n : ℕ) : ℕ := 540 * n ^ 2 + 160 * n + 7

/-- `R_n = 9^(n²+1) 2^(16n²)`. -/
def RR (n : ℕ) : ℕ := 9 ^ (n ^ 2 + 1) * 2 ^ (16 * n ^ 2)

/-- `A_r = 3^E P_r(z)`. -/
noncomputable def pairA (ε : ℕ → Bool) (n : ℕ) (r : Fin (2 * n + 1) → ℤ) : ℚ :=
  3 ^ EE n * (polyP ε n r).eval L4471.zPoint

/-- `B_r = 3^E Q_r(z)`. -/
noncomputable def pairB (n : ℕ) (r : Fin (2 * n + 1) → ℤ) : ℚ :=
  3 ^ EE n * (polyQ n r).eval L4471.zPoint

/-- The sup norm of an integral vector, as a natural number. -/
def supNorm (n : ℕ) (r : Fin (2 * n + 1) → ℤ) : ℕ :=
  Finset.univ.sup fun k => (r k).natAbs

/-- The polynomial `∑ r_k X^k` of an integral vector. -/
noncomputable def vecPoly (n : ℕ) (r : Fin (2 * n + 1) → ℤ) : ℤ[X] :=
  ∑ k : Fin (2 * n + 1), C (r k) * X ^ (k : ℕ)

/-- `p = 3^(2M+5) X - 2^(3M+7)`. -/
noncomputable def primePoly (n : ℕ) : ℤ[X] :=
  C (3 ^ (2 * bigM n + 5)) * X - C (2 ^ (3 * bigM n + 7))

/-- `{r ∈ Λ | A_r = B_r = 0}`, the pair-zero lattice. -/
def pairZeroSet (ε : ℕ → Bool) (n : ℕ) : Set (Fin (2 * n + 1) → ℤ) :=
  {r | r ∈ latticeSet ε n ∧ pairA ε n r = 0 ∧ pairB n r = 0}

/-- The integral vectors supported on `0..2n-1` killing rows `0..n`. -/
def killSet (ε : ℕ → Bool) (n : ℕ) : Set (Fin (2 * n + 1) → ℤ) :=
  {s | s (Fin.last (2 * n)) = 0 ∧ ∀ i : ℕ, i ≤ n → rowVal ε n s (i : ℤ) = 0}

/-- `Λ` has rank `n+1`. -/
def latticeRank (ε : ℕ → Bool) (n : ℕ) : Prop :=
  ∃ Λ : Submodule ℤ (Fin (2 * n + 1) → ℤ),
    (Λ : Set (Fin (2 * n + 1) → ℤ)) = latticeSet ε n ∧ Module.finrank ℤ Λ = n + 1

/-- The pair image of `Λ` has rank two. -/
def pairRank (ε : ℕ → Bool) (n : ℕ) : Prop :=
  Module.finrank ℚ (Submodule.span ℚ
    ((fun r => (pairA ε n r, pairB n r)) '' latticeSet ε n)) = 2

/-- The pair-zero lattice is exactly `p` times the lattice of vectors
supported on `0..2n-1` killing rows `0..n`. -/
def pairZeroFactor (ε : ℕ → Bool) (n : ℕ) : Prop :=
  pairZeroSet ε n =
    {r | ∃ s ∈ killSet ε n, vecPoly n r = primePoly n * vecPoly n s}

/-- Division by `p` lowers the degree and does not increase the sup norm. -/
def divisionDescends (n : ℕ) : Prop :=
  ∀ r s : Fin (2 * n + 1) → ℤ, vecPoly n r = primePoly n * vecPoly n s → r ≠ 0 →
    (vecPoly n s).natDegree < (vecPoly n r).natDegree ∧ supNorm n s ≤ supNorm n r

/-- A nonzero paid vector of `Λ` with nonzero pair exists. -/
def paidPairExists (ε : ℕ → Bool) (n : ℕ) : Prop :=
  ∃ r ∈ latticeSet ε n, r ≠ 0 ∧ supNorm n r ≤ RR n ∧
    (pairA ε n r, pairB n r) ≠ (0, 0)

/-- If `F(z) = w` is a fixed integer (as a 2-adic sum), every paid pair
satisfies `A_r = w B_r` for all sufficiently large `n`. -/
def integerSource (ε : ℕ → Bool) : Prop :=
  ∀ w : ℤ, HasSum (fun j : ℕ => ((L4471.coeffA ε j * L4471.zPoint ^ j : ℚ) : ℚ_[2]))
      (w : ℚ_[2]) →
    ∃ n0 : ℕ, ∀ n : ℕ, n0 ≤ n → ∀ r ∈ latticeSet ε n, supNorm n r ≤ RR n →
      pairA ε n r = (w : ℚ) * pairB n r

/-- `τ = min_k {v_3(r_k) - 2 u_(-J-k)}` over the `k` with `r_k ≠ 0`. -/
noncomputable def headTau (ε : ℕ → Bool) (n : ℕ) (r : Fin (2 * n + 1) → ℤ) (J : ℕ) : ℤ :=
  sInf {t : ℤ | ∃ k : Fin (2 * n + 1), r k ≠ 0 ∧
    t = padicValRat 3 (r k : ℚ) - 2 * shiftExp ε n (-(J : ℤ) - (k : ℕ))}

/-- `δ = v_3(m_(-J)(r)) - τ`. -/
noncomputable def headDelta (ε : ℕ → Bool) (n : ℕ) (r : Fin (2 * n + 1) → ℤ) (J : ℕ) : ℤ :=
  padicValRat 3 (rowVal ε n r (-(J : ℤ))) - headTau ε n r J

/-- `μ = 2M + 3 - 2J - 4n`. -/
def headMu (n : ℕ) (J : ℕ) : ℤ := 2 * (bigM n : ℤ) + 3 - 2 * J - 4 * n

/-- The first-live-head test: with `J + 2n ≤ M - 2`, rows `1 - J, …, 0`
vanishing and row `-J` nonzero, `δ < μ` and `Q_r(z) ≠ 0` give `P_r(z) ≠ 0`
and a negative three-adic valuation of `P_r(z)/Q_r(z)`. -/
def headTest (ε : ℕ → Bool) (n : ℕ) : Prop :=
  ∀ (r : Fin (2 * n + 1) → ℤ) (J : ℕ), J + 2 * n ≤ bigM n - 2 →
    (∀ i : ℤ, 1 - (J : ℤ) ≤ i → i ≤ 0 → rowVal ε n r i = 0) →
    rowVal ε n r (-(J : ℤ)) ≠ 0 → headDelta ε n r J < headMu n J →
    (polyQ n r).eval L4471.zPoint ≠ 0 →
      (polyP ε n r).eval L4471.zPoint ≠ 0 ∧
        padicValRat 3 ((polyP ε n r).eval L4471.zPoint / (polyQ n r).eval L4471.zPoint) < 0

/-- The full claim. -/
def statement : Prop :=
  ∀ ε : ℕ → Bool,
    (∀ n : ℕ, 2 ≤ n →
      latticeRank ε n ∧ pairRank ε n ∧ pairZeroFactor ε n ∧ divisionDescends n ∧
        paidPairExists ε n ∧ headTest ε n) ∧
    integerSource ε

end Collatz.L4493
