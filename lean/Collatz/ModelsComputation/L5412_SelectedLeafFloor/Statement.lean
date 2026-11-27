/-
Collatz/ModelsComputation/L5412_SelectedLeafFloor/Statement.lean -- the
statement of claim L5412 (selected return leaves alone carry predecessor
pressure).

Wiki claim: wiki/theory/models_computation/moving_scale_hubs/L5412_selected_leaf_floor.
Statement field: Use the shortcut map T and the selected leaves and transport
of L5405. Put U(A)=sum_a (K_A eta_A)(a)^2, C0=2^40, B0=9330, theta=41/64 and
c=236623599/222935164968095780060 (the constant of L5400). For dyadic A>=4,
b=2 mod 3, and X=(A-1)/C0>=64b, if the orbit of b reaches 4A, then
U(A)+U(2A)>=(c^2/(2 B0^2 (2+floor(log_2 X))^2)) * (X/b)^(41/32).
Consequently U(A)<=D A^(5/4) for some fixed finite D at every sufficiently
large dyadic A implies boundedness of every positive integer orbit and
M(m)<8m^42 for every sufficiently large m, where M(m)=sup_j T^j(m).

Rendering notes:

* `T` is the corpus shortcut map `collatzT`, `T^j` is `collatzT^[j]`. The
  selected leaves `eta_A`, the transport `K_A` and "dyadic A>=4"
  (`IsDyadic`) are the L5405 definitions `selected`, `transport` and
  `IsDyadic`, imported from the L5405 statement module and not restated.
* `U(A)` is `U A`, the `finsum` over `a : ℕ` of the square of
  `transport A (selected A) a` (`K_A eta_A`, a function `ℕ → ℕ`), in `ℕ`;
  the support is finite (it lies below `3A`), so the `finsum` is the sum.
  `U` is cast to `ℝ` where it is compared with reals.
* `C0 = 2^40`, `B0 = 9330`, `theta = 41/64` and `c` are the literals
  `2 ^ 40`, `9330`, and the displayed rational, written out; `theta` enters
  only as `2 * theta = 41/32`, written as the real exponent `41/32`. The
  height is the real `X = (A-1)/2^40`, and `floor(log_2 X)` is the integer
  floor of `Real.logb 2 X` cast to `ℝ` (`X >= 128` here, so the argument is
  positive).
* "`b = 2 mod 3`" is `b % 3 = 2`; "the orbit of `b` reaches `4A`" is
  `∃ k, 4 * A ≤ collatzT^[k] b`; `X >= 64b` is `64 * b ≤ X` in `ℝ`.
* "Consequently ... implies": `D` and the threshold `A0` ("sufficiently
  large") are universally quantified hypotheses, which is the statement
  "for some `D`, `A0`, the bound holds"; `D` is real, the hypothesis is
  `U A ≤ D * A ^ (5/4)` for every dyadic `A ≥ A0` (real power).
* "Boundedness of every positive integer orbit" is
  `∀ n, 1 ≤ n → ∃ M, ∀ k, T^k n ≤ M`. "`M(m) < 8m^42` for every
  sufficiently large `m`" is: some `m0` such that every `m ≥ m0` has an
  upper bound `M < 8 * m ^ 42` of its whole orbit, `∀ j, T^j m ≤ M`
  (so the supremum `M(m)` exists and is `< 8 m^42`; a supremum over `ℕ`
  of an unbounded orbit would be a junk value, so it is not used).
* The statement is the conjunction of the lower bound and the
  implication, whose conclusion is the conjunction of its two parts.
-/
import Mathlib.Analysis.SpecialFunctions.Log.Base
import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Algebra.BigOperators.Finprod
import Collatz.ModelsComputation.L5405_PrimitiveReturnLeafRecurrence.Statement

namespace Collatz.L5412

open Collatz Collatz.L5405

/-- `U(A) = ∑_a (K_A eta_A)(a)^2`. -/
noncomputable def U (A : ℕ) : ℕ :=
  ∑ᶠ a : ℕ, (transport A (selected A) a) ^ 2

/-- The full claim: the selected-leaf floor for `U(A) + U(2A)` and its
two consequences from an eventual bound `U(A) ≤ D A^(5/4)`. -/
def statement : Prop :=
  (∀ A : ℕ, IsDyadic A → ∀ b : ℕ, b % 3 = 2 →
    64 * (b : ℝ) ≤ ((A : ℝ) - 1) / 2 ^ 40 →
    (∃ k : ℕ, 4 * A ≤ collatzT^[k] b) →
      ((236623599 / 222935164968095780060 : ℝ) ^ 2 /
          (2 * (9330 : ℝ) ^ 2 * (2 + (⌊Real.logb 2 (((A : ℝ) - 1) / 2 ^ 40)⌋ : ℝ)) ^ 2)) *
        ((((A : ℝ) - 1) / 2 ^ 40) / b) ^ ((41 : ℝ) / 32) ≤ (U A : ℝ) + (U (2 * A) : ℝ)) ∧
  (∀ (D : ℝ) (A0 : ℕ),
    (∀ A : ℕ, IsDyadic A → A0 ≤ A → (U A : ℝ) ≤ D * (A : ℝ) ^ ((5 : ℝ) / 4)) →
      (∀ n : ℕ, 1 ≤ n → ∃ M : ℕ, ∀ k : ℕ, collatzT^[k] n ≤ M) ∧
      ∃ m0 : ℕ, ∀ m : ℕ, m0 ≤ m →
        ∃ M : ℕ, M < 8 * m ^ 42 ∧ ∀ j : ℕ, collatzT^[j] m ≤ M)

end Collatz.L5412
