/-
Collatz/SpinePotential/L27_SchemaV1Impossibility/Statement.lean -- the
statement of claim L27 (schema v1 impossibility).

Wiki claim: wiki/theory/spine_potential/L27_schema_v1_impossibility.
Statement field: For the potential family Phi(n) = n^alpha *
gamma(n mod 2^tau) -- exponent alpha > 0, gauge depth tau >= 0, gamma a
table of positive rationals on the odd residues mod 2^tau (constantly 1
when tau = 0), margin 0 < q < 1 -- with t(n) the trailing-ones count of
odd n: (i) pointwise, for EVERY alpha > 0, every window length L >= 1,
and every odd n with t(n) >= L + max(tau, 1), the L-block window
strictly increases Phi: Phi(Syr^L(n)) > Phi(n); such n inhabit every
class -1 mod 2^d beyond every threshold. (ii) NO schema-v1 certificate
(conditions (C1)-(C4) of L26, whose potential form is the alpha = 1
member) exists -- trailing-ones chains defeat every finite adaptive
partition, every choice of per-class window lengths, every bounded-DEPTH
gauge, and every margin. [map: Syr]

Rendering notes:

* The gauge data (depth `tau`, the table `gamma`, the margin `q`) and
  the certificate conditions (C1)-(C4) are L26's own definitions
  (`Collatz.L26.gaugeTable`, `margin`, `classList`, `partitionC1`,
  `windowsC2`, `gaugeLegibleC3`, `decreaseC4`), imported unchanged: the
  statement's "conditions (C1)-(C4) of L26" and its table of positive
  rationals constantly 1 at `tau = 0`.
* The exponent `alpha` is a real number (`Real.rpow`), the intended
  scope of "every alpha > 0"; the rational exponents of the proof page's
  theorem are instances. `potential alpha tau gamma n` is
  `n ^ alpha * gamma (n % 2 ^ tau)` in `ℝ`, the table value cast from `ℚ`.
* `t(n)` is `trailingOnes n`, the number of trailing 1-bits of the
  natural `n` (the recursion `t(n) = t(n/2) + 1` for odd `n`, `0` for
  even `n`); part (i) only applies it to odd `n`.
* Part (i) pointwise is `pointwiseIncrease`: for all real `alpha > 0`,
  gauge data `(tau, gamma)`, window length `L >= 1` and odd `n` with
  `L + max tau 1 <= t(n)`, `Phi(n) < Phi(Syr^L(n))` (`Syr^L` is
  `syracuse^[L]`). The margin plays no role in (i).
* "Such n inhabit every class -1 mod 2^d beyond every threshold" is
  `trailingOnesInhabit`: for all `tau`, `d`, `L >= 1` and every bound
  `N`, some `n > N` is odd, lies in the class `-1 mod 2^d` (rendered
  `n % 2 ^ d = 2 ^ d - 1`, ℕ subtraction exact as `2 ^ d >= 1`), and has
  `L + max tau 1 <= t(n)`.
* Part (ii) is `noCertificate`: no `tau`, table `gamma`, margin `q` and
  class list satisfy the data shape and (C1)-(C4) together. The
  certificate's potential form is the `alpha = 1` member with gauge
  `gamma`, as in L26's (C4); "every finite adaptive partition, every
  window length, every bounded-depth gauge, every margin" are the
  quantifiers over `classes`, `tau`/`gamma`, `q` inside the negated
  existential. (C5) is not part of the certificate conditions here.
-/
import Collatz.Core
import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Collatz.SpinePotential.L26_SchemaV1Reduction.Statement

namespace Collatz.L27

/-- The trailing-ones count `t(n)`: the number of trailing 1-bits of
`n` (`t(n) = t(n/2) + 1` for odd `n`, `0` for even `n`). -/
def trailingOnes (n : ℕ) : ℕ :=
  if h : n % 2 = 1 then trailingOnes (n / 2) + 1 else 0
termination_by n
decreasing_by omega

/-- The potential `Phi(n) = n^alpha * gamma(n mod 2^tau)` (real
exponent, the rational table value cast to `ℝ`). -/
noncomputable def potential (alpha : ℝ) (tau : ℕ) (gamma : ℕ → ℚ)
    (n : ℕ) : ℝ :=
  (n : ℝ) ^ alpha * (gamma (n % 2 ^ tau) : ℝ)

/-- **Part (i), pointwise.** For every `alpha > 0`, gauge, window
length `L >= 1` and odd `n` with `t(n) >= L + max(tau, 1)`, the
`L`-block window strictly increases `Phi`. -/
def pointwiseIncrease : Prop :=
  ∀ (alpha : ℝ) (tau : ℕ) (gamma : ℕ → ℚ), 0 < alpha →
    L26.gaugeTable tau gamma →
    ∀ L n : ℕ, 1 ≤ L → n % 2 = 1 → L + max tau 1 ≤ trailingOnes n →
      potential alpha tau gamma n < potential alpha tau gamma (syracuse^[L] n)

/-- **Part (i), inhabitation.** Such `n` inhabit every class
`-1 mod 2^d` beyond every threshold `N`. -/
def trailingOnesInhabit : Prop :=
  ∀ tau d L N : ℕ, 1 ≤ L →
    ∃ n : ℕ, N < n ∧ n % 2 = 1 ∧ n % 2 ^ d = 2 ^ d - 1 ∧
      L + max tau 1 ≤ trailingOnes n

/-- **Part (ii).** No schema-v1 certificate -- gauge depth, positive
gauge table, margin `0 < q < 1`, finite class list satisfying
(C1)-(C4) of L26 -- exists. -/
def noCertificate : Prop :=
  ¬ ∃ (tau : ℕ) (gamma : ℕ → ℚ) (q : ℚ) (classes : List (ℕ × ℕ × ℕ)),
    L26.gaugeTable tau gamma ∧ L26.margin q ∧ L26.classList classes ∧
    L26.partitionC1 classes ∧ L26.windowsC2 classes ∧
    L26.gaugeLegibleC3 tau classes ∧ L26.decreaseC4 tau gamma q classes

/-- **L27 (schema v1 impossibility).** Pointwise increase of the
potential over trailing-ones windows, their inhabitation of every class
`-1 mod 2^d`, and the emptiness of schema v1. -/
def statement : Prop :=
  pointwiseIncrease ∧ trailingOnesInhabit ∧ noCertificate

end Collatz.L27
