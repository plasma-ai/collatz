/-
Collatz/ModelsComputation/L12107_UnimodularProfileBoundaryCharts/Statement.lean
-- the statement of claim L12107 (unimodular charts at both profile
boundaries).

Wiki claim: wiki/theory/models_computation/burst_compression/L12107_unimodular_profile_boundary_charts.
Statement field: For every binary word and n>=2, normalize each row of T by its minimum o_k+Phi(i-k). The bottom zero-exponent matrix has a determinant-one minor in columns 2,4,...,2n. Normalize instead by the maximum s_k+Phi(i-k), reverse the rows, and use X=Y^(-1); the top zero-exponent matrix has a determinant-one minor in columns 0,2,...,2n-2. Both inverse minors have entries in {0,1,-1}, and both integral boundary kernels have free-coordinate identity bases with entries of magnitude at most two. Each basis vector has an integral formal lift whose coordinate coefficient-l1 height through relative order L>=0 is at most 4*16^(L+n). Finite polynomial closure within both coordinate profiles is not asserted.

Rendering notes:

* The binary word is `ε : ℕ → Bool` (`true` is the letter 1) and
  `n ≥ 2` is a natural number; `C_j = ∑_{a<j} ε_a` is `prefixCount`,
  `M = 8n`, and `Φ(h) = binom(h,2) + C_(M+h) - C_M` is `phi` with
  `binom(h,2) = h(h-1)/2` for integer `h` (the division is exact);
  `(8n+h).toNat` is the index `M+h` (always non-negative here).
* `T_(i,k) = Y^Φ(i-k)` for `1 ≤ i ≤ n`, `0 ≤ k ≤ 2n`; `o_k` is
  `n^2 - floor(k^2/4)` (`bottomOrder`, ℕ division is the floor) and
  `s_k = floor(n^2+nk-3k^2/4)` is `topOrder`, the floor of
  `(4n^2+4nk-3k^2)/4` (integer division by 4 is the floor).
* Rows are indexed from 0: row `r` of the bottom chart is the equation
  `i = r+1`; row `r` of the top chart is the equation `i = n-r`, i.e.
  the rows `i = n, ..., 1` in this order ("reverse the rows"). The
  zero-exponent matrices `Θ` are the 0/1 matrices `if ex r k = 0 then 1
  else 0` of the normalized exponents `ex`: `bottomEx` is
  `o_k+Φ(i-k)` minus its minimum over `0 ≤ k ≤ 2n`, `topEx` is
  `s_k+Φ(i-k)` subtracted from its maximum over `0 ≤ k ≤ 2n`.
  Exponents are natural numbers (the difference is non-negative).
* The minor in the pivot columns is the `n × n` matrix with entries
  `Θ r (2s+δ)`, `δ = 2` (bottom: columns 2,4,...,2n) and `δ = 0`
  (top: columns 0,2,...,2n-2). "Determinant one" is `A.det = 1`; "both
  inverse minors have entries in {0,1,-1}" is the entrywise statement
  for `A⁻¹` (Mathlib's `Matrix.inv`, the true inverse as `det = 1`).
* The free coordinates are the columns `0 ≤ k ≤ 2n` that are not pivot
  columns (`IsFree`): column 0 and the odd columns for the bottom
  chart, the odd columns and column `2n` for the top chart. Vectors are
  functions `ℕ → ℤ` read on the coordinates `k < 2n+1`. The boundary
  kernel is `{w | Θ w = 0}` over ℤ. A "free-coordinate identity basis"
  `v f` (`f` free) is a family of kernel vectors with `v f f = 1`,
  `v f f' = 0` for the other free `f'` and every entry of absolute
  value at most two, spanning the kernel: every kernel vector `w`
  equals `∑_f w f • v f` on all coordinates.
* The formal lift of `v f` is a family `U` of integral power series
  (`PowerSeries ℤ`, the variable standing for `Y` at the bottom and for
  `X = Y⁻¹` at the top), with constant coefficients `v f k`, solving
  the normalized formal kernel equations `∑_k X^(ex r k) U_k = 0` for
  every row `r` (the equations `T R = 0` for `R_k = Y^o_k U_k` at the
  bottom, `R_k = Y^(s_k+t) U_k(X)` at the top, each divided by the
  monomial of its row normalization; the cards' conventions multiply
  each equation by a monomial to obtain the same kernel).
* The coordinate coefficient-l1 height through relative order `L` is,
  for each coordinate `k`, `∑_{e ≤ L} |[X^e] U_k|`; the bound
  `4 * 16^(L+n)` is asserted for every coordinate and every `L ≥ 0`.
* The closing sentence (finite polynomial closure within both
  coordinate profiles is not asserted) is a non-assertion and has no
  rendering in `statement`.
-/
import Mathlib

namespace Collatz.L12107

/-- `C_j = ∑_{a<j} ε_a`. -/
def prefixCount (ε : ℕ → Bool) (j : ℕ) : ℤ :=
  ∑ a ∈ Finset.range j, if ε a then 1 else 0

/-- `Φ(h) = binom(h,2) + C_(M+h) - C_M` with `M = 8n`. -/
def phi (ε : ℕ → Bool) (n : ℕ) (h : ℤ) : ℤ :=
  h * (h - 1) / 2 + (prefixCount ε (8 * n + h).toNat - prefixCount ε (8 * n))

/-- `o_k = n^2 - floor(k^2/4)`. -/
def bottomOrder (n k : ℕ) : ℤ :=
  (n : ℤ) ^ 2 - ((k ^ 2 / 4 : ℕ) : ℤ)

/-- `s_k = floor(n^2 + n k - 3 k^2 / 4)`. -/
def topOrder (n k : ℕ) : ℤ :=
  (4 * (n : ℤ) ^ 2 + 4 * n * k - 3 * (k : ℤ) ^ 2) / 4

/-- The exponent `o_k + Φ(i-k)` of the entry `T_(i,k)` after the
bottom order shift. -/
def bottomVal (ε : ℕ → Bool) (n i k : ℕ) : ℤ :=
  bottomOrder n k + phi ε n ((i : ℤ) - k)

/-- The exponent `s_k + Φ(i-k)`. -/
def topVal (ε : ℕ → Bool) (n i k : ℕ) : ℤ :=
  topOrder n k + phi ε n ((i : ℤ) - k)

/-- The row minimum of `o_k + Φ(i-k)` over `0 ≤ k ≤ 2n`. -/
def bottomMin (ε : ℕ → Bool) (n i : ℕ) : ℤ :=
  (Finset.range (2 * n + 1)).inf' ⟨0, by simp⟩ (bottomVal ε n i)

/-- The row maximum of `s_k + Φ(i-k)` over `0 ≤ k ≤ 2n`. -/
def topMax (ε : ℕ → Bool) (n i : ℕ) : ℤ :=
  (Finset.range (2 * n + 1)).sup' ⟨0, by simp⟩ (topVal ε n i)

/-- The bottom normalized exponents: row `r` is the equation `i = r+1`
normalized by its minimum. -/
def bottomEx (ε : ℕ → Bool) (n r k : ℕ) : ℕ :=
  (bottomVal ε n (r + 1) k - bottomMin ε n (r + 1)).toNat

/-- The top normalized exponents: row `r` is the equation `i = n-r`
(rows reversed) normalized by its maximum. -/
def topEx (ε : ℕ → Bool) (n r k : ℕ) : ℕ :=
  (topMax ε n (n - r) - topVal ε n (n - r) k).toNat

/-- A column `f` is free for the pivot columns `2s+δ`, `s < n`. -/
abbrev IsFree (n δ f : ℕ) : Prop :=
  f < 2 * n + 1 ∧ ∀ s < n, 2 * s + δ ≠ f

/-- The zero-exponent entry `Θ_(r,k)`. -/
def zeroEntry (ex : ℕ → ℕ → ℕ) (r k : ℕ) : ℤ :=
  if ex r k = 0 then 1 else 0

/-- The statement of one boundary chart with normalized exponents `ex`
and pivot columns `2s+δ`: the pivot minor has determinant one with
inverse entries in `{0,1,-1}`; the integral kernel has a
free-coordinate identity basis with entries of magnitude at most two;
each basis vector has an integral formal lift of coefficient-l1 height
at most `4 * 16^(L+n)` through every relative order `L`. -/
def ChartStatement (n δ : ℕ) (ex : ℕ → ℕ → ℕ) : Prop :=
  (Matrix.of fun r s : Fin n => zeroEntry ex r (2 * s + δ)).det = 1 ∧
  (∀ r s : Fin n,
    (Matrix.of fun r s : Fin n => zeroEntry ex r (2 * s + δ))⁻¹ r s = 0 ∨
    (Matrix.of fun r s : Fin n => zeroEntry ex r (2 * s + δ))⁻¹ r s = 1 ∨
    (Matrix.of fun r s : Fin n => zeroEntry ex r (2 * s + δ))⁻¹ r s = -1) ∧
  ∃ v : ℕ → ℕ → ℤ,
    (∀ f, IsFree n δ f →
      (∀ r < n, ∑ k ∈ Finset.range (2 * n + 1), zeroEntry ex r k * v f k = 0) ∧
      v f f = 1 ∧ (∀ f', IsFree n δ f' → f' ≠ f → v f f' = 0) ∧
      ∀ k < 2 * n + 1, |v f k| ≤ 2) ∧
    (∀ w : ℕ → ℤ, (∀ r < n, ∑ k ∈ Finset.range (2 * n + 1), zeroEntry ex r k * w k = 0) →
      ∀ k < 2 * n + 1,
        w k = ∑ f ∈ (Finset.range (2 * n + 1)).filter (IsFree n δ), w f * v f k) ∧
    (∀ f, IsFree n δ f → ∃ U : ℕ → PowerSeries ℤ,
      (∀ k < 2 * n + 1, PowerSeries.constantCoeff (U k) = v f k) ∧
      (∀ r < n, ∑ k ∈ Finset.range (2 * n + 1), PowerSeries.X ^ ex r k * U k = 0) ∧
      ∀ (L : ℕ), ∀ k < 2 * n + 1,
        ∑ e ∈ Finset.range (L + 1), |PowerSeries.coeff e (U k)| ≤ 4 * 16 ^ (L + n))

/-- The full claim: for every binary word and `n ≥ 2`, the bottom chart
(pivot columns 2,4,...,2n) and the top chart (pivot columns
0,2,...,2n-2) both satisfy the chart statement. -/
def statement : Prop :=
  ∀ (ε : ℕ → Bool) (n : ℕ), 2 ≤ n →
    ChartStatement n 2 (bottomEx ε n) ∧ ChartStatement n 0 (topEx ε n)

end Collatz.L12107
