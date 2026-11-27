/-
Collatz/ModelsComputation/L5416_UnitEntranceCap/Statement.lean -- the
statement of claim L5416 (removing chain multiplicities from the
entrance-pair problem).

Wiki claim: wiki/theory/models_computation/moving_scale_hubs/L5416_unit_entrance_cap.
Statement field: For dyadic A>=4 use L5413's selected first-boundary weights
w_A, complete future selector pi_A, and energy U(A). Set N=3A/4,
k=floor(log_3 N), alpha=log_3 4, S_A^-={b<A/2:w_A(b)>0},
g_a^-=#{b in S_A^-:pi_A(b)=a}, and J(A)=sum_(a>=2A)(g_a^-)^2. Then
J(A)<=U(A)<=2k^2(J(A)+3A)+8N^alpha. If b=2 mod 3 reaches 4A and
X=(A/2-1)/2^40>=64b, then J(A)+J(2A)>=c^2(X/b)^(41/32)/(2*9330^2*(2+floor(log_2
X))^2), with c=236623599/222935164968095780060.

Rendering notes:

* `w_A`, `pi_A`, `N = 3A/4` and `k = floor(log_3 N)` are the L5413
  definitions `w`, `piA`, `Nreal` and `kA` (`⌊Real.logb 3 (Nreal A)⌋₊`),
  imported and not restated; `U(A)` is `Collatz.L5412.U A`, and "dyadic
  A>=4" is `IsDyadic A` of L5405. `alpha = log_3 4` is `Real.logb 3 4`
  (real power `N ^ alpha`).
* `S_A^-` is the finset `SA A` of `b ∈ Finset.range (A / 2)` (`b < A/2`;
  the natural-number division is exact for dyadic `A >= 4`) with
  `0 < w A b`. `g_a^-` is `gA A a`, the number of `b ∈ SA A` with
  `piA A b = a` (`piA` is integer valued, so the comparison is in `ℤ`).
* `J(A)` is `JA A`, the `finsum` over `a : ℕ` of `(gA A a) ^ 2` restricted
  to `2 * A ≤ a` (the sum over `a >= 2A`); its support is finite (a
  nonzero `g_a^-` needs `a` to be the exit of some `b < A/2`), so the
  `finsum` is the sum. `JA A` and `U A` are natural numbers.
* The first assertion is `JA A ≤ U A` in `ℕ`; the second is
  `(U A : ℝ) ≤ 2 k^2 (J(A) + 3A) + 8 N^alpha`, with `k` cast to `ℝ`.
* "`b = 2 mod 3`" is `b % 3 = 2`; "reaches `4A`" is
  `∃ k, 4 * A ≤ collatzT^[k] b`; `X = (A/2-1)/2^40` is the real
  `((A : ℝ) / 2 - 1) / 2 ^ 40`, and `X >= 64 b` is `64 * (b : ℝ) ≤ X`.
  `floor(log_2 X)` is the integer floor of `Real.logb 2 X` cast to `ℝ`
  (`X >= 128` here, so the argument is positive), the constant `c` and
  `B0 = 9330` are written out as literals, and the power `(X/b)^(41/32)`
  is real.
* The statement is the conjunction of the three parts (`J ≤ U`, the cap
  bound, the pair floor), each over all dyadic `A >= 4`; the third is
  also over all `b`.
-/
import Mathlib.Analysis.SpecialFunctions.Log.Base
import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Algebra.BigOperators.Finprod
import Collatz.ModelsComputation.L5413_AnnularFirstDipEnergy.Statement

namespace Collatz.L5416

open Collatz Collatz.L5405 Collatz.L5412 Collatz.L5413

open Classical in
/-- `S_A^- = {b < A/2 : w_A(b) > 0}`. -/
noncomputable def SA (A : ℕ) : Finset ℕ :=
  (Finset.range (A / 2)).filter (fun b => 0 < w A b)

open Classical in
/-- `g_a^- = #{b ∈ S_A^- : pi_A(b) = a}`. -/
noncomputable def gA (A a : ℕ) : ℕ :=
  ((SA A).filter (fun b => piA A b = (a : ℤ))).card

/-- `J(A) = ∑_(a ≥ 2A) (g_a^-)^2`. -/
noncomputable def JA (A : ℕ) : ℕ :=
  ∑ᶠ a : ℕ, if 2 * A ≤ a then gA A a ^ 2 else 0

/-- The full claim: `J(A) ≤ U(A)`, the cap bound
`U(A) ≤ 2k^2 (J(A) + 3A) + 8 N^alpha`, and the floor for
`J(A) + J(2A)`. -/
def statement : Prop :=
  (∀ A : ℕ, IsDyadic A → JA A ≤ U A) ∧
  (∀ A : ℕ, IsDyadic A →
    (U A : ℝ) ≤ 2 * (kA A : ℝ) ^ 2 * ((JA A : ℝ) + 3 * (A : ℝ)) +
      8 * Nreal A ^ Real.logb 3 4) ∧
  (∀ A : ℕ, IsDyadic A → ∀ b : ℕ, b % 3 = 2 →
    64 * (b : ℝ) ≤ ((A : ℝ) / 2 - 1) / 2 ^ 40 →
    (∃ k : ℕ, 4 * A ≤ collatzT^[k] b) →
      ((236623599 / 222935164968095780060 : ℝ) ^ 2 /
          (2 * (9330 : ℝ) ^ 2 *
            (2 + (⌊Real.logb 2 (((A : ℝ) / 2 - 1) / 2 ^ 40)⌋ : ℝ)) ^ 2)) *
        ((((A : ℝ) / 2 - 1) / 2 ^ 40) / b) ^ ((41 : ℝ) / 32) ≤
          (JA A : ℝ) + (JA (2 * A) : ℝ))

end Collatz.L5416
