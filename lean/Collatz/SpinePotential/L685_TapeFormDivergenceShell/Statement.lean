/-
Collatz/SpinePotential/L685_TapeFormDivergenceShell/Statement.lean -- the
statement of claim L685 (the no-divergence shell L529 in tape coordinates).

Wiki claim: wiki/theory/spine_potential/L685_tape_form_divergence_shell.
Statement field: Map convention: `T(x) = (3x+1)/2` for odd `x` and
`T(x)=x/2` for even `x`, on `Z_{>=1}`; the parity word records parity
before each step. Use L601's tape vocabulary: for a parity word `w`,
`ν(w) in Z_2` is its 2-adic seed and `DIV*(w)` is the positional
condition `P_N(1+S_N) -> infinity`, where `P_N=3^{O_N}/2^N` and
`S_N=sum_{k<N} w_k 2^k 3^{-O_{k+1}}`. Let `DivStarTapeForm` be the
statement that for every parity word `w`, `DIV*(w)` implies that `ν(w)`
has infinitely many nonzero binary digits. Then the statement that no
positive T-orbit tends to infinity (L529) is equivalent to
`DivStarTapeForm`. An equivalence, never a reduction. [map: T]

Rendering notes:

* `T` is the shared `Collatz.collatzT` on `ℕ`; "no positive T-orbit
  tends to infinity" is L529's own surface `Collatz.L529.statement`
  (`∀ n ≥ 1, ¬ DivergentOrbit n`, divergence as `Filter.atTop`
  convergence of `T^k(n)`). The parity-before-each-step convention is
  the one L601's canonical words `wordOf n` record
  (`Collatz.parityVec n k = T^k(n) % 2`); it enters the proof, not the
  word quantifier.
* A parity word is L601's `Word`, an unrestricted Boolean stream
  (`true` is the letter 1); "for every parity word" quantifies over all
  of them, the all-even and all-ones words included, with no
  realizability or eventuality restriction.
* `P_N` is L601's `pValue w N = 3^{O_N}/2^N` and `S_N` is L601's
  `sValue w N = sum_{k<N} w_k 2^k / 3^{O_{k+1}}` in `ℚ`, with
  `O_N = ones w N` the number of ones among the first `N` letters.
  `DIV*(w)` is stated literally as `P_N (1 + S_N) -> infinity`
  (`Filter.Tendsto ... atTop atTop`); L601's `divScale` form of DIV*
  is not used in the statement.
* `ν(w)` is L601's seed `nu w : ℤ_[2]`, the convergent series
  `sum_k -w_k 2^k 3^{-O_{k+1}}` (the limit of the prefix residues
  `-C_N 3^{-O_N}`).
* The binary digit of `z` at position `k` is nonzero exactly when the
  canonical approximants differ, `z.appr (k+1) ≠ z.appr k` (L601's
  `BinaryDigitNonzero`); "infinitely many nonzero binary digits" is
  that the set of such positions `k` is `Set.Infinite`.
* "Equivalent" is `↔`; no direction is dropped.
-/
import Collatz.SpinePotential.L529_NoDivergentOrbit.Statement
import Collatz.G1Tower.L601_TapeInfinitudeForm.Statement

namespace Collatz.L685

open Collatz.L601

/-- `DIV*(w)`: the positional condition `P_N (1 + S_N) → ∞`, with
`P_N = 3^{O_N}/2^N` (`pValue`) and
`S_N = ∑_{k<N} w_k 2^k 3^{-O_{k+1}}` (`sValue`). -/
def DivStarCondition (w : Word) : Prop :=
  Filter.Tendsto (fun N => pValue w N * (1 + sValue w N))
    Filter.atTop Filter.atTop

/-- `z ∈ ℤ₂` has infinitely many nonzero binary digits. -/
def InfinitelyManyNonzeroDigits (z : ℤ_[2]) : Prop :=
  {k : ℕ | BinaryDigitNonzero z k}.Infinite

/-- `DivStarTapeForm`: for every parity word `w`, `DIV*(w)` implies that
the 2-adic seed `ν(w)` has infinitely many nonzero binary digits. -/
def DivStarTapeForm : Prop :=
  ∀ w : Word, DivStarCondition w → InfinitelyManyNonzeroDigits (nu w)

/-- **L685 (the tape form of the divergence shell).** No positive
`T`-orbit tends to infinity (L529) iff `DivStarTapeForm`. -/
def statement : Prop :=
  Collatz.L529.statement ↔ DivStarTapeForm

end Collatz.L685
