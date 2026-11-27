/-
Collatz/ModelsComputation/L10435_FixedCutCompleteCompanionBound/Statement.lean --
the statement of claim L10435 (fixed-cut complete companion bound).

Wiki claim: wiki/theory/models_computation/pair_trace/L10435_fixed_cut_complete_companion_bound.
Statement field: For the positive shortcut quantities of L10432, at the fixed cut M=47,
sum_{n>=0}(R_n^[47])_+<4730649.
Therefore B_{r,K}(47)<4730649 for all K and r=0,1, and
P_{r,K}(47)=4730649-B_{r,K}(47) is nonnegative at every horizon.
The second-copy domain is the full M_n at every n, not a truncated set.

Rendering notes:

* Everything of L10432 is imported as vocabulary: `RCut n B` is
  `R_n^[M]` at the cut `M = B`; the cut is the literal `47`. "The positive
  shortcut quantities" are the positive parts `(R_n^[47])_+`, rendered as
  `max (RCut n 47) 0`.
* "sum_{n>=0}(R_n^[47])_+ < 4730649" is asserted as: the series of positive
  parts is `Summable` and its `tsum` is strictly below `4730649`.
* `B_{r,K}(M) = sum_{j=0}^{K-1} R_{r+2j}^[M]` is `Bsum M r K` (the card's
  definition from L10433, which the statement uses without restating), and
  `P_{r,K}(M) = C - B_{r,K}(M)` is `Pdebt C M r K` with the constant `C`
  as an argument; the claim uses `C = 4730649` and `M = 47`.
* "for all K and r = 0, 1" is `∀ r K, r ≤ 1 → ...` with `r, K : ℕ`; the
  bound `B_{r,K}(47) < 4730649` is strict at every `K` (including `K = 0`),
  and "nonnegative at every horizon" is `0 ≤ P_{r,K}(47)` for every `K`.
* "The second-copy domain is the full M_n at every n" is a remark on the
  definitions and carries no separate assertion: `Uf` (the second copy of
  L10432's rows) sums over all of `M n`, and `ECut` pairs the cut `muCut`
  against the full `muState n`; only the first copy is restricted.
-/
import Mathlib
import Collatz.ModelsComputation.L10432_SourceCutEnergyIdentity.Statement

namespace Collatz.L10435

open Collatz.L10432

/-- `B_{r,K}(M) = sum_{j=0}^{K-1} R_{r+2j}^[M]`. -/
noncomputable def Bsum (M r K : ℕ) : ℝ :=
  ∑ j ∈ Finset.range K, RCut (r + 2 * j) M

/-- `P_{r,K}(M) = C - B_{r,K}(M)`. -/
noncomputable def Pdebt (C : ℝ) (M r K : ℕ) : ℝ :=
  C - Bsum M r K

/-- The full claim: the positive parts of `R_n^[47]` have a summable series
below `4730649`, every parity-subsequence partial sum `B_{r,K}(47)` is below
it, and the remaining payment `P_{r,K}(47)` is nonnegative. -/
def statement : Prop :=
  Summable (fun n : ℕ => max (RCut n 47) 0) ∧
  ∑' n : ℕ, max (RCut n 47) 0 < 4730649 ∧
  ∀ r K : ℕ, r ≤ 1 →
    Bsum 47 r K < 4730649 ∧ 0 ≤ Pdebt 4730649 47 r K

end Collatz.L10435
