/-
Collatz/ModelsComputation/L12727_OneRowOriginalTailConsumer/Statement.lean --
the statement of claim L12727 (a row-relative first-tail certificate consumes
one original row).

Wiki claim: wiki/theory/models_computation/burst_compression/L12727_one_row_original_tail_consumer.
Statement field: Fix one infinite binary word, n>=2, M=8n, d=2n, q=8/9,
z=128/243 and Phi(h)=binom(h,2)+C_(M+h)-C_M. Let r be a nonzero integral row
killing m_i(r)=sum_k r_k q^Phi(i-k) for i=1,...,n, and put
b(r)=min_(r_k!=0)(v2(r_k)+3Phi(n+1-k)). If v2(m_(n+1)(r))-b(r)<21n+10, the
first term of Q_r(z)F_2(z)-P_r(z) has strictly smaller valuation than every
subsequent term, so the complete original tail is nonzero with that exact
valuation. Consequently, if cofinally in n an integral profile row R in L_t has
this certificate after r=9^D R(q) and Credit(n,t)-log2 H(R) tends to infinity,
then F_2(z) is not rational. This conditional supplier conclusion excludes an
eligible fixed ordinary increasing-ramp source with rational pin; it supplies
no arbitrary-H2 or language coverage.

Rendering notes:

* The word is any `ε : ℕ → Bool`, and `C_j`, `q`, `z`, `F_2(z)` and `Q_r`,
  `P_r` are those of claims L4471, L9978 and L9979 (`prefixCount`, `qBase`,
  `zPoint`, `twoAdicF`, `polyQ`, `polyP`, `seriesF`), at `M = 8n`, `d = 2n`
  (so `Q_r = polyQ (8 * n) (2 * n) r` and `P_r = polyP ε (8 * n) (2 * n) r`,
  the truncation of `Q_r F` to degrees `≤ M`). A row is `r : Fin (2 * n + 1) →
  ℤ` (integral, indices `k = 0, …, 2n`), and "nonzero" is `r ≠ 0`.
* `Φ(h) = binom(h,2) + C_(M+h) - C_M` is `phi ε n h`, an integer (`binom(h,2) =
  h(h-1)/2` with exact integer division, `C_(M+h)` taken at `(M+h).toNat`, which
  is exact for every `h ≥ -M`, the only range used); `q^Φ(h)` is the integer
  power `qBase ^ phi ε n h` in ℚ. `m_i(r)` is `mval ε n r i`, `∑_k r_k q^Φ(i-k)`
  over `k = 0, …, 2n`, and "killing" is `killing ε n r`: `m_i(r) = 0` for
  `i = 1, …, n`.
* `v2` is `padicValRat 2` of the rational `m_(n+1)(r)` and `padicValInt 2` of
  `r_k`; `b(r)` is `bval ε n r`, the infimum `sInf` of the finite set of the
  integers `v2(r_k) + 3Φ(n+1-k)` over the `k` with `r_k ≠ 0` (their minimum for
  `r ≠ 0`). Since `v2(0) = ∞`, the hypothesis `v2(m_(n+1)(r)) - b(r) < 21n+10`
  contains `m_(n+1)(r) ≠ 0` (Lean's `padicValRat 2 0 = 0`), which
  `certificate` states explicitly together with `r ≠ 0`.
* The terms of `Q_r(z)F_2(z) - P_r(z)` are the terms `c_m z^m`, `m > M`, of the
  Cauchy product of the series `Q_r` and `F` beyond the truncation: `c_m` is the
  coefficient of `X^m` in `Q_r F` and `tailTerm ε n r m = c_m z^m` in ℚ. The
  original tail is `tailValue ε n r = Q_r(z) F_2(z) - P_r(z)` in `ℚ_[2]`.
  "The first term" is the term of degree `M+n+1` (the terms of degrees `M+1, …,
  M+n` vanish, which `firstTail` asserts), "every subsequent term" is every
  term of larger degree, and valuations are compared through the 2-adic norm,
  a smaller valuation being a strictly larger norm (this admits terms that are
  zero). "The complete original tail" is the sum of all the terms, stated as a
  `HasSum` in `ℚ_[2]` to `tailValue`; "nonzero with that exact valuation" is
  `tailValue ≠ 0` and equality of its norm with that of the first term.
* "Cofinally in n" is a set `S` of orders that is infinite. For each `n ∈ S`
  there is an integral row `R n : Fin (2n+1) → ℤ[X]` of the profile module
  `L_(t n)`, which is `Collatz.L9981.inBody ε n (t n) (R n)` (the coordinate
  exponent range of the module and the equations `TR = 0`, as in claim L9981);
  `t : ℕ → ℕ` may vary with `n` (a fixed `t` is a special case). "Has this
  certificate after `r = 9^D R(q)`" is the existence of an integral row `r` with
  `r_k = 9^D R_k(8/9)`, `D = rowDeg (R n)`, as in claim L9981, satisfying
  `certificate`; that `r` kills `m_1, …, m_n` is a consequence of
  `TR = 0` and is not assumed. `H(R)` is `maxL1 (R n)` and `Credit(n,t)` is
  `credit n t`, with `log2 = Real.logb 2`; "tends to infinity" along the
  orders `n ∈ S` is read as: for every real bound, all large `n ∈ S` exceed it.
  "F_2(z) is not rational" is `twoAdicF ε ≠ x` for every `x : ℚ`, as in L9978.
* The last sentence ("excludes an eligible fixed ordinary increasing-ramp
  source with rational pin; it supplies no arbitrary-H2 or language coverage")
  is a remark on the scope of the conditional conclusion, naming objects of the
  surrounding research pages; it has no content to state beyond the
  non-rationality of `F_2(z)`, and the statement asserts nothing further.
-/
import Collatz.ModelsComputation.L9981_CoefficientProfileConditionalPrice.Statement

namespace Collatz.L12727

open Polynomial
open Collatz.L4471 (qBase zPoint prefixCount seriesF)
open Collatz.L9978 (polyQ polyP twoAdicF intRow)
open Collatz.L9979 (rowDeg maxL1)
open Collatz.L9981 (inBody)

/-- `Φ(h) = binom(h,2) + C_(M+h) - C_M` with `M = 8n`, as an integer. -/
def phi (ε : ℕ → Bool) (n : ℕ) (h : ℤ) : ℤ :=
  h * (h - 1) / 2 + (prefixCount ε (((8 * n : ℕ) : ℤ) + h).toNat : ℤ) -
    (prefixCount ε (8 * n) : ℤ)

/-- `m_i(r) = ∑_k r_k q^Φ(i-k)`. -/
noncomputable def mval (ε : ℕ → Bool) (n : ℕ) (r : Fin (2 * n + 1) → ℤ) (i : ℕ) : ℚ :=
  ∑ k : Fin (2 * n + 1), (r k : ℚ) * qBase ^ phi ε n ((i : ℤ) - (k : ℕ))

/-- The row `r` kills `m_i(r)` for `i = 1, …, n`. -/
def killing (ε : ℕ → Bool) (n : ℕ) (r : Fin (2 * n + 1) → ℤ) : Prop :=
  ∀ i : ℕ, 1 ≤ i → i ≤ n → mval ε n r i = 0

/-- `b(r) = min_(r_k ≠ 0) (v2(r_k) + 3Φ(n+1-k))`. -/
noncomputable def bval (ε : ℕ → Bool) (n : ℕ) (r : Fin (2 * n + 1) → ℤ) : ℤ :=
  sInf ((fun k : Fin (2 * n + 1) =>
    (padicValInt 2 (r k) : ℤ) + 3 * phi ε n ((n : ℤ) + 1 - (k : ℕ))) '' {k | r k ≠ 0})

/-- The certificate: `r ≠ 0`, `m_(n+1)(r) ≠ 0` and
`v2(m_(n+1)(r)) - b(r) < 21n+10`. -/
def certificate (ε : ℕ → Bool) (n : ℕ) (r : Fin (2 * n + 1) → ℤ) : Prop :=
  r ≠ 0 ∧ mval ε n r (n + 1) ≠ 0 ∧
    padicValRat 2 (mval ε n r (n + 1)) - bval ε n r < 21 * (n : ℤ) + 10

/-- `c_m z^m`, the term of degree `m` of the product `Q_r F` evaluated at `z`. -/
noncomputable def tailTerm (ε : ℕ → Bool) (n : ℕ) (r : Fin (2 * n + 1) → ℤ) (m : ℕ) : ℚ :=
  PowerSeries.coeff m
      ((polyQ (8 * n) (2 * n) (intRow r) : PowerSeries ℚ) * seriesF ε) * zPoint ^ m

/-- The complete original tail `Q_r(z) F_2(z) - P_r(z)` in `ℚ_[2]`. -/
noncomputable def tailValue (ε : ℕ → Bool) (n : ℕ) (r : Fin (2 * n + 1) → ℤ) : ℚ_[2] :=
  (((polyQ (8 * n) (2 * n) (intRow r)).eval zPoint : ℚ) : ℚ_[2]) * twoAdicF ε -
    (((polyP ε (8 * n) (2 * n) (intRow r)).eval zPoint : ℚ) : ℚ_[2])

/-- `Credit(n,t) = (118.5-66log2 3)n^2+(73.5-46log2 3)n+7-log2 5-2t log2 3`. -/
noncomputable def credit (n t : ℕ) : ℝ :=
  (118.5 - 66 * Real.logb 2 3) * (n : ℝ) ^ 2 + (73.5 - 46 * Real.logb 2 3) * n + 7 -
    Real.logb 2 5 - 2 * t * Real.logb 2 3

/-- A row killing `m_1, …, m_n` with the certificate: the terms of degrees
`M+1, …, M+n` vanish, the term of degree `M+n+1` has strictly smaller valuation
than every later term, and the complete tail is nonzero with the valuation of
that term. -/
def firstTail : Prop :=
  ∀ (ε : ℕ → Bool) (n : ℕ), 2 ≤ n → ∀ r : Fin (2 * n + 1) → ℤ,
    killing ε n r → certificate ε n r →
      (∀ m : ℕ, 8 * n < m → m ≤ 8 * n + n → tailTerm ε n r m = 0) ∧
      (∀ m : ℕ, 8 * n + n + 1 < m →
        ‖((tailTerm ε n r m : ℚ) : ℚ_[2])‖ <
          ‖((tailTerm ε n r (8 * n + n + 1) : ℚ) : ℚ_[2])‖) ∧
      HasSum (fun j : ℕ => ((tailTerm ε n r (8 * n + 1 + j) : ℚ) : ℚ_[2]))
        (tailValue ε n r) ∧
      tailValue ε n r ≠ 0 ∧
      ‖tailValue ε n r‖ = ‖((tailTerm ε n r (8 * n + n + 1) : ℚ) : ℚ_[2])‖

/-- The consumer: cofinally many orders with a profile row `R` in `L_t` carrying
the certificate after `r = 9^D R(q)`, with `Credit(n,t) - log2 H(R)` tending to
infinity, exclude every rational value of `F_2(z)`. -/
def consumer : Prop :=
  ∀ (ε : ℕ → Bool) (S : Set ℕ) (t : ℕ → ℕ) (R : (n : ℕ) → Fin (2 * n + 1) → ℤ[X]),
    S.Infinite →
    (∀ n ∈ S, 2 ≤ n ∧ inBody ε n (t n) (R n) ∧
      ∃ r : Fin (2 * n + 1) → ℤ,
        (∀ k, (r k : ℚ) = 9 ^ rowDeg (R n) * (R n k).eval₂ (Int.castRingHom ℚ) qBase) ∧
        certificate ε n r) →
    (∀ B : ℝ, ∃ N : ℕ, ∀ n ∈ S, N ≤ n →
      B ≤ credit n (t n) - Real.logb 2 (maxL1 (R n) : ℝ)) →
    ∀ x : ℚ, twoAdicF ε ≠ (x : ℚ_[2])

/-- The full claim: the first-tail certificate and the one-row consumer. -/
def statement : Prop :=
  firstTail ∧ consumer

end Collatz.L12727
