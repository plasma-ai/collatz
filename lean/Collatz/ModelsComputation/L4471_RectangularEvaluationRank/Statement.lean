/-
Collatz/ModelsComputation/L4471_RectangularEvaluationRank/Statement.lean -- the
statement of claim L4471 (two-dimensional evaluation of the full rectangular
kernel).

Wiki claim: wiki/theory/models_computation/burst_compression/L4471_rectangular_evaluation_rank.
Statement field: For every infinite binary sequence epsilon, put
C_j=sum_{i<j} epsilon_i, q=8/9, z=128/243, a_j=q^(j*(j-1)/2+C_j), and
F(X)=sum a_j*X^j. For n>=1 set M=8n and d=2n, and let K be the rational
vectors r for which Q=sum_{k=0}^d r_k*q^(kM)*X^k and P=[QF]_(degree<=M)
satisfy ord_0(QF-P)>=M+n+1. Then dim_Q(K)=n+1. For n>=2 the map
r -> (P(z),Q(z)) from K to Q^2 has rank two. The proof uses the zero-block
statement: for every integer h>=0 and nonzero U in Q[X] of degree at most h,
the coefficient sequence of U*F has no h+2 consecutive zeros beyond its first
nonzero coefficient.

Rendering notes:

* The binary sequence is `ε : ℕ → Bool` (`true` is the bit 1), and
  `C_j = prefixCount ε j` sums `(ε i).toNat` over `i < j`. The exponent
  `j*(j-1)/2` is ℕ division, exact since `j*(j-1)` is even.
* `F` is the formal power series `seriesF ε` over ℚ with coefficients
  `a_j = coeffA ε j`; `U*F` and `QF` are products of formal power series,
  with the polynomial coerced.
* `M = 8n` and `d = 2n` are written out; `r` is a rational vector
  `Fin (2n+1) → ℚ` with `r_k = r k` for `k = 0, …, d`, and `Q = polyQ n r`.
* `[QF]_(degree<=M)` is `PowerSeries.trunc (M+1)`, which keeps the
  coefficients of `X^m` for `m ≤ M`; `ord_0` is `PowerSeries.order`
  (valued in `ℕ∞`, with `ord_0 0 = ⊤`).
* `K` is the set `kernelSet ε n`. "dim_Q(K) = n+1" is read as: `K` is the
  carrier of a ℚ-subspace of `ℚ^(d+1)` of finite rank `n+1` (a subspace
  with a given carrier is unique).
* "The map r -> (P(z),Q(z)) from K to Q^2 has rank two" is read as: the
  ℚ-span of the image of `K` in `ℚ × ℚ` has finrank 2. The map is linear
  and `K` is a subspace, so this span is the image itself and its finrank
  is the rank of the restricted map.
* The zero-block statement is stated as part of the claim for the `F` of
  every `ε`: "degree at most h" is `U.natDegree ≤ h` for `U ≠ 0`, and "no
  h+2 consecutive zeros beyond its first nonzero coefficient" is: whenever
  index `m < b` carries a nonzero coefficient, one of the `h+2`
  coefficients at `b, …, b+h+1` is nonzero.
-/
import Mathlib

namespace Collatz.L4471

open Polynomial

/-- `q = 8/9`. -/
def qBase : ℚ := 8 / 9

/-- `z = 128/243`. -/
def zPoint : ℚ := 128 / 243

/-- `C_j = ∑_{i<j} ε_i`. -/
def prefixCount (ε : ℕ → Bool) (j : ℕ) : ℕ :=
  ∑ i ∈ Finset.range j, (ε i).toNat

/-- `a_j = q^(j*(j-1)/2 + C_j)`. -/
def coeffA (ε : ℕ → Bool) (j : ℕ) : ℚ :=
  qBase ^ (j * (j - 1) / 2 + prefixCount ε j)

/-- `F(X) = ∑ a_j X^j`, a formal power series over ℚ. -/
noncomputable def seriesF (ε : ℕ → Bool) : PowerSeries ℚ :=
  PowerSeries.mk (coeffA ε)

/-- `Q = ∑_{k=0}^{d} r_k q^(kM) X^k` with `M = 8n` and `d = 2n`. -/
noncomputable def polyQ (n : ℕ) (r : Fin (2 * n + 1) → ℚ) : ℚ[X] :=
  ∑ k : Fin (2 * n + 1), C (r k * qBase ^ ((k : ℕ) * (8 * n))) * X ^ (k : ℕ)

/-- `P = [QF]_(degree ≤ M)`, the truncation keeping degrees `≤ M = 8n`. -/
noncomputable def polyP (ε : ℕ → Bool) (n : ℕ) (r : Fin (2 * n + 1) → ℚ) : ℚ[X] :=
  PowerSeries.trunc (8 * n + 1) ((polyQ n r : PowerSeries ℚ) * seriesF ε)

/-- `K`: the rational vectors `r` with `ord_0(QF - P) ≥ M + n + 1`. -/
def kernelSet (ε : ℕ → Bool) (n : ℕ) : Set (Fin (2 * n + 1) → ℚ) :=
  {r | ((8 * n + n + 1 : ℕ) : ℕ∞) ≤
    ((polyQ n r : PowerSeries ℚ) * seriesF ε - (polyP ε n r : PowerSeries ℚ)).order}

/-- "For n>=1 ... dim_Q(K) = n+1". -/
def kernelDim (ε : ℕ → Bool) : Prop :=
  ∀ n : ℕ, 1 ≤ n → ∃ K : Submodule ℚ (Fin (2 * n + 1) → ℚ),
    (K : Set (Fin (2 * n + 1) → ℚ)) = kernelSet ε n ∧ Module.finrank ℚ K = n + 1

/-- "For n>=2 the map r -> (P(z),Q(z)) from K to Q^2 has rank two". -/
def evalRank (ε : ℕ → Bool) : Prop :=
  ∀ n : ℕ, 2 ≤ n →
    Module.finrank ℚ (Submodule.span ℚ
      ((fun r => ((polyP ε n r).eval zPoint, (polyQ n r).eval zPoint)) ''
        kernelSet ε n)) = 2

/-- The zero-block statement: for every `h ≥ 0` and nonzero `U ∈ ℚ[X]` of
degree at most `h`, the coefficients of `U*F` have no `h+2` consecutive
zeros beyond the first nonzero coefficient. -/
def zeroBlock (ε : ℕ → Bool) : Prop :=
  ∀ h : ℕ, ∀ U : ℚ[X], U ≠ 0 → U.natDegree ≤ h →
    ∀ b m : ℕ, m < b → PowerSeries.coeff m ((U : PowerSeries ℚ) * seriesF ε) ≠ 0 →
      ∃ j < h + 2, PowerSeries.coeff (b + j) ((U : PowerSeries ℚ) * seriesF ε) ≠ 0

/-- The full claim: for every binary sequence, the kernel dimension, the
evaluation rank two for `n ≥ 2`, and the zero-block statement. -/
def statement : Prop :=
  ∀ ε : ℕ → Bool, kernelDim ε ∧ evalRank ε ∧ zeroBlock ε

end Collatz.L4471
