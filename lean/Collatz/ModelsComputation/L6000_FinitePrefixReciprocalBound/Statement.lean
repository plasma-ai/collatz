/-
Collatz/ModelsComputation/L6000_FinitePrefixReciprocalBound/Statement.lean -- the
statement of claim L6000 (finite-prefix reciprocal bound).

Wiki claim: wiki/theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound.
Statement field: For T(n)=n/2 at even n and (3n+1)/2 at odd n, let x_0,...,x_L
 be pairwise distinct positive integers with x_(i+1)=T(x_i) for i<L.
 For every integer k>=0, #{i<=L:x_i<=2^k}<=4*2^(39k/40).
 If x_i>=M>=1 for every i, then sum_(i=0)^L 1/x_i<=K*M^(-1/40),
 where K=8/(1-2^(-1/40)). Consequently, with ln the natural
 logarithm, the logarithmic +1 carry of any such prefix,
 C_L=sum_(0<=i<L, x_i odd) ln(1+1/(3x_i)), is at most
 (K/3)*M^(-1/40). No assertion about
 the trajectory after L, or about a repeatedly traversed cycle, is made.

Rendering notes:

* `T` is the corpus shortcut map `collatzT`. The prefix `x_0, ..., x_L`
  is `x : ℕ → ℕ` read at the indices `i ≤ L` only (`IsDistinctPrefix L x`):
  every `x i` with `i ≤ L` is positive, `i ↦ x i` is injective on
  `{0, ..., L}`, and `x (i + 1) = collatzT (x i)` for `i < L`. The values of
  `x` past `L` are unconstrained and unused, so nothing is asserted about the
  trajectory after `L`; the injectivity hypothesis excludes repeated
  traversal of a cycle. Positive integers are rendered in `ℕ` with `0 < x i`.
* The integer `k ≥ 0` is `k : ℕ`; the census `#{i ≤ L : x_i ≤ 2^k}` is the
  card of the filter of `Finset.range (L + 1)`, compared in `ℝ` with
  `4 * 2 ^ (39 * k / 40)` as a real power of 2.
* `M` is a real number with `1 ≤ M` and `M ≤ x i` for every `i ≤ L` (the
  weakest reading: `M` need not be an integer). `M^(-1/40)` and
  `2^(-1/40)` are real powers (`Real.rpow`); `K` is `reciprocalConst`.
* The carry `C_L` is `prefixCarry L x`: the sum over `i < L` with `x i` odd
  (`x i % 2 = 1`) of `Real.log (1 + 1 / (3 * x i))`, `Real.log` being the
  natural logarithm. The carry bound carries the same hypotheses on `M` as
  the reciprocal bound ("any such prefix").
-/
import Collatz.Core
import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Analysis.SpecialFunctions.Log.Basic

namespace Collatz.L6000

open Finset

/-- "x_0,...,x_L pairwise distinct positive integers with
x_(i+1)=T(x_i) for i<L": the prefix read at the indices `i ≤ L`. -/
def IsDistinctPrefix (L : ℕ) (x : ℕ → ℕ) : Prop :=
  (∀ i ≤ L, 0 < x i) ∧ (∀ i ≤ L, ∀ j ≤ L, x i = x j → i = j) ∧
    ∀ i < L, x (i + 1) = collatzT (x i)

/-- `K = 8 / (1 - 2^(-1/40))`. -/
noncomputable def reciprocalConst : ℝ :=
  8 / (1 - (2 : ℝ) ^ (-(1 : ℝ) / 40))

/-- The logarithmic +1 carry
`C_L = sum_(0<=i<L, x_i odd) ln(1 + 1/(3 x_i))` of the prefix. -/
noncomputable def prefixCarry (L : ℕ) (x : ℕ → ℕ) : ℝ :=
  ∑ i ∈ (range L).filter (fun i => x i % 2 = 1), Real.log (1 + 1 / (3 * (x i : ℝ)))

/-- "For every integer k>=0, #{i<=L:x_i<=2^k}<=4*2^(39k/40)". -/
def censusBound : Prop :=
  ∀ L : ℕ, ∀ x : ℕ → ℕ, IsDistinctPrefix L x → ∀ k : ℕ,
    (((range (L + 1)).filter (fun i => x i ≤ 2 ^ k)).card : ℝ) ≤
      4 * (2 : ℝ) ^ ((39 : ℝ) * k / 40)

/-- "If x_i>=M>=1 for every i, then sum_(i=0)^L 1/x_i<=K*M^(-1/40)". -/
def reciprocalBound : Prop :=
  ∀ L : ℕ, ∀ x : ℕ → ℕ, IsDistinctPrefix L x → ∀ M : ℝ, 1 ≤ M →
    (∀ i ≤ L, M ≤ x i) →
      ∑ i ∈ range (L + 1), 1 / (x i : ℝ) ≤ reciprocalConst * M ^ (-(1 : ℝ) / 40)

/-- "the logarithmic +1 carry of any such prefix ... is at most
(K/3)*M^(-1/40)". -/
def carryBound : Prop :=
  ∀ L : ℕ, ∀ x : ℕ → ℕ, IsDistinctPrefix L x → ∀ M : ℝ, 1 ≤ M →
    (∀ i ≤ L, M ≤ x i) →
      prefixCarry L x ≤ reciprocalConst / 3 * M ^ (-(1 : ℝ) / 40)

/-- The full claim: the census bound, the reciprocal bound and the carry
bound for every finite nonrepeating shortcut prefix. -/
def statement : Prop :=
  censusBound ∧ reciprocalBound ∧ carryBound

end Collatz.L6000
