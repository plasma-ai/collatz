/-
Collatz/G0Cycles/L2732_CyclicBlockBound/Statement.lean -- the statement of
claim L2732 (cyclic run and block bounds).

Wiki claim: wiki/theory/g0_cycles/shifted_gcd/L2732_cyclic_block_bound.
Statement field: For a positive rational unit cycle with the notation of L2731, let rho=G/(2q), alpha=log_2(3), lambda=E-K alpha>0 and F=2^E/D. Split the word into m blocks 1^(a_i-1),(1+b_i), a_i,b_i>=1. Then rho < m F 2^(-K/(sum_(j=0)^(m-1) alpha^j)) <= m F 2^(-K/C_m), where C_m=sum_(j=0)^(m-1)(8/5)^j. If E/K<2, rotate to a maximum of S_j-jE/K and let L be the initial run of ones; then L>=H, m<K/H, U_0=2^L c for a positive odd integer c, and rho c < m F 2^(-L-1).

Rendering notes:

* The notation of L2731 is imported (`Collatz.L2731`): a word is
  `e : Fin K → ℕ` with `[NeZero K]`, `E e`, `D e`, `H e`, `U e`, and the
  "positive rational unit cycle" is the hypothesis block of L2731: positive
  letters, `0 < D e`, and a reduced pair `Reduced e q n` (common reduced
  positive odd denominator `q`, odd positive numerators `n i`). The L2731
  hypothesis `0 < H e` is omitted: it follows from `0 < D e` (`H e = 0`
  forces every letter to be `1`, hence `D e = 0`).
* `G = gcd_i (n_i + q)` is `G q n`, `rho = G/(2q)` is `rho q n` in ℝ,
  `alpha = log_2 3` is `alpha`, `lambda = E - K alpha` is `lam e` and
  `F = 2^E/D` is `F e` (real division). The clause "lambda > 0" is asserted
  as the first conjunct. `C_m` is `C m`.
* "Split the word into m blocks 1^(a_i-1),(1+b_i)" is `IsBlockSplit e s m a b`:
  the word read cyclically from the phase `s` is the concatenation of the
  blocks `i < m`, block `i` occupying the positions
  `blockStart a i, ..., blockStart a (i+1) - 1` (relative to `s`), its first
  `a_i - 1` letters equal to `1` and its last letter equal to `1 + b_i`, with
  `a_i, b_i ≥ 1` and the total length `blockStart a m = K`. The start phase
  `s` is quantified, so every rotation at which the word splits is covered;
  `a, b` are ℕ-sequences of which only the values at `i < m` matter. The
  position `blockStart a i + r` is read as the phase `s + Fin.ofNat K (...)`
  (reduction mod `K`, which is exact here since all positions are `< K`).
* The exponent `-K/(sum_j alpha^j)` is the real power `2 ^ (-(K / ∑ alpha^j))`
  (`Real.rpow`), `-K/C_m` likewise; `m` is cast to ℝ.
* The second sentence is the third conjunct, under the hypothesis `E/K < 2`
  (in ℝ). "Rotate to a maximum of S_j - jE/K" is the hypothesis that the
  rotated word `rotate e s` (the word read from phase `s`, the start of the
  split) has `S_j - jE/K ≤ 0 = S_0 - 0` for every `j : Fin K`, where `S_j` is
  `partialSum (rotate e s) j`; that is exactly "phase `s` is a maximum of
  `S_j - jE/K`". At such a phase the last letter is `> 1` (since `E/K > 1`),
  so the word does split at `s`; the split hypothesis therefore adds no
  restriction beyond choosing `m, a, b` for the rotated word.
* The initial run of ones is the first block's `a_0 - 1` leading ones (block 0
  starts at the rotated phase `s`), so `L = a 0 - 1` (exact, since
  `a 0 ≥ 1`). `U_0` is `U e s`, the quantity `U` at the rotated phase. `L ≥ H`
  is `H e ≤ L` in ℕ; `m < K/H` is `(m : ℝ) < K / H e` in ℝ. The conclusion on
  `c` states the existence of a positive odd natural `c` with
  `U e s = 2 ^ L * c` and `rho * c < m F 2^(-L-1)`, the power in ℝ.
-/
import Mathlib
import Collatz.G0Cycles.L2731_CyclicDenominator.Statement

namespace Collatz.L2732

open Collatz.L2731

/-- `G = gcd_i (n_i + q)`. -/
def G {K : ℕ} [NeZero K] (q : ℕ) (n : Fin K → ℕ) : ℕ := Finset.univ.gcd (fun i => n i + q)

/-- `rho = G / (2 q)`. -/
noncomputable def rho {K : ℕ} [NeZero K] (q : ℕ) (n : Fin K → ℕ) : ℝ :=
  (G q n : ℝ) / (2 * (q : ℝ))

/-- `alpha = log_2 3`. -/
noncomputable def alpha : ℝ := Real.logb 2 3

/-- `lambda = E - K alpha`. -/
noncomputable def lam {K : ℕ} [NeZero K] (e : Fin K → ℕ) : ℝ := (E e : ℝ) - K * alpha

/-- `F = 2^E / D`. -/
noncomputable def F {K : ℕ} [NeZero K] (e : Fin K → ℕ) : ℝ := (2 : ℝ) ^ E e / (D e : ℝ)

/-- `C_m = sum_(j<m) (8/5)^j`. -/
noncomputable def C (m : ℕ) : ℝ := ∑ j ∈ Finset.range m, (8 / 5 : ℝ) ^ j

/-- The offset `a_0 + ... + a_(i-1)` of block `i`. -/
def blockStart (a : ℕ → ℕ) (i : ℕ) : ℕ := ∑ l ∈ Finset.range i, a l

/-- The word read cyclically from phase `s` is the concatenation of the `m` blocks
`1^(a_i - 1), (1 + b_i)` with `a_i, b_i ≥ 1`. -/
def IsBlockSplit {K : ℕ} [NeZero K] (e : Fin K → ℕ) (s : Fin K) (m : ℕ) (a b : ℕ → ℕ) : Prop :=
  blockStart a m = K ∧ ∀ i < m, 1 ≤ a i ∧ 1 ≤ b i ∧
    (∀ r, r + 1 < a i → e (s + Fin.ofNat K (blockStart a i + r)) = 1) ∧
    e (s + Fin.ofNat K (blockStart a i + (a i - 1))) = 1 + b i

/-- Claim L2732. -/
def statement : Prop :=
  ∀ (K : ℕ) [NeZero K] (e : Fin K → ℕ), (∀ i, 0 < e i) → 0 < D e →
    ∀ (q : ℕ) (n : Fin K → ℕ), Reduced e q n →
    ∀ (m : ℕ) (a b : ℕ → ℕ) (s : Fin K), IsBlockSplit e s m a b →
      0 < lam e ∧
      (rho q n < m * F e * (2 : ℝ) ^ (-((K : ℝ) / ∑ j ∈ Finset.range m, alpha ^ j)) ∧
        (m : ℝ) * F e * (2 : ℝ) ^ (-((K : ℝ) / ∑ j ∈ Finset.range m, alpha ^ j)) ≤
          m * F e * (2 : ℝ) ^ (-((K : ℝ) / C m))) ∧
      ((E e : ℝ) / K < 2 →
        (∀ j : Fin K, (partialSum (rotate e s) j : ℝ) ≤ j * ((E e : ℝ) / K)) →
          H e ≤ a 0 - 1 ∧ (m : ℝ) < K / H e ∧
          ∃ c : ℕ, 0 < c ∧ Odd c ∧ U e s = 2 ^ (a 0 - 1) * c ∧
            rho q n * c < m * F e * (2 : ℝ) ^ (-((a 0 - 1 : ℕ) : ℝ) - 1))

end Collatz.L2732
