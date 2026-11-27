/-
Collatz/SpinePotential/L686_TapeFormG2pHorn/Statement.lean -- the
statement of claim L686 (the G2-prime horn L528 in tape coordinates).

Wiki claim: wiki/theory/spine_potential/L686_tape_form_g2p_horn.
Statement field: Map convention: `T(x) = (3x+1)/2` for odd `x` and
`T(x)=x/2` for even `x`, on `Z_{>=1}`; the parity word records parity
before each step. Use L601's tape vocabulary: `ν(w) in Z_2` is the
2-adic seed, `DIV*(w)` is the positional cylinder-scale divergence
condition, and `H1(w)` is the positional form of L527's condition that
checkpoint depths tend to infinity along pd times. Let `L528TapeForm`
state that for every parity word `w`, if `DIV*(w)` holds and `ν(w)` has
finite binary support, then `H1(w)` holds. Then L528's statement that
no divergent positive T-orbit has a bounded-depth pd subsequence is
equivalent to `L528TapeForm`. An equivalence, never a reduction.
[map: T]

Rendering notes:

* The map `T` is the Core constant `collatzT`, through which L528's
  statement and L601's realizer vocabulary are both phrased; the
  prose domain `Z_{>=1}` enters L528's statement as its `1 ≤ n`
  hypothesis.
* "L601's tape vocabulary" is read literally as L601's kernel
  definitions: a parity word is `L601.Word` (an unrestricted Boolean
  stream, `true` for odd), `ν(w)` is `L601.nu w : ℤ_[2]`, `DIV*(w)` is
  `L601.DivStar w`, `H1(w)` is `L601.WordH1 w` (the repaired, eventual
  "tends to infinity" quantifiers in implication form), and "has finite
  binary support" is `L601.HasFiniteBinarySupport`. L601's
  Statement.lean records those definitions' own rendering conventions.
* "For every parity word" quantifies over every `L601.Word`, with no
  realizability or eventuality restriction.
* "L528's statement" is the corpus constant `Collatz.L528.statement`,
  and "equivalent" is `↔`.
-/
import Collatz.G1Tower.L601_TapeInfinitudeForm.Statement
import Collatz.SpinePotential.L528_G2PrimeTopDensityKill.Statement

namespace Collatz.L686

/-- `L528TapeForm`: every parity word whose cylinder scale diverges
(`DIV*`) and whose 2-adic seed has finite binary support satisfies the
positional H1 condition. -/
def L528TapeForm : Prop :=
  ∀ w : L601.Word, L601.DivStar w →
    L601.HasFiniteBinarySupport (L601.nu w) → L601.WordH1 w

/-- **L686 (the G2-prime horn in tape coordinates).** L528's statement
is equivalent to its tape form. -/
def statement : Prop :=
  L528.statement ↔ L528TapeForm

end Collatz.L686
