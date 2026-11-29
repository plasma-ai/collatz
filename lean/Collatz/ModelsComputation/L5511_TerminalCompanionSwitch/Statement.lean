/-
Collatz/ModelsComputation/L5511_TerminalCompanionSwitch/Statement.lean -- the
statement of claim L5511 (terminal companion switch).

Wiki claim: wiki/theory/models_computation/source_elimination/L5511_terminal_companion_switch.
Statement field: Let N=181549864782+188286357654*j for integer j>=0, A=2N/3+2,K=(2^(N+6)+17)/3^23,n=2^30*K-5,m=2^27*K-5,R=n+1. These are positive integer labels with rho(m)<R. The first visit of m to1 is at N+33, while T^(N+36)(n)=3^A-10 and every source rank through N+36 is at least R. If j=18 modulo2^18, b=2*3^(A+2)-1 has rho(b)=2^(A+3)<R and T^(N+58)(n)=T^23(b)=(3^(A+13)+3522821)/2^22, with no strictly earlier source rank decrease. If j=262162 modulo2^19, the meeting endpoint is odd and also has rank greater than R. The signed switched boundary is delta_n-delta_b and weighted cost is at most256*(N+81)*4^-N.

Rendering notes:

* `T` is the shortcut map `collatzT` of the corpus (the proof writes
  `T(x) = (3x+1)/2` for odd and `x/2` for even positive `x`); `T^k` is
  `collatzT^[k]`. `rho(x)` is `Collatz.L5508.rank x`, the rank of claim
  L5508 (`y` the odd part of `x`, `(y + 1) * (2/3)^(v3 (y + 1))` in ℚ).
* The parameter is `j : ℕ`, universally quantified over every part of the
  claim. `N = Nj j`, `A = Aj j` (natural division, exact since `3 ∣ N`),
  `K = Kj j` (natural division, exact since `3^23 ∣ 2^(N+6)+17`),
  `n = origN j`, `m = compM j` and `R = rankR j` (read in ℚ). "These are
  positive integer labels" is `labels`: `3 ∣ 2*N` (so `A` is an integer),
  `3^23 ∣ 2^(N+6)+17` (so `K` is an integer) and `5 < 2^27*K`, so that the
  truncated ℕ-subtractions in `n` and `m` do not truncate and both are
  positive. The ℕ-subtraction `3^A - 10` never truncates.
* "`rho(m) < R`" is `rank m < R` in ℚ. "The first visit of `m` to `1` is at
  `N+33`" is `T^(N+33) m = 1` and `T^i m ≠ 1` for every `i < N+33`.
  "Every source rank through `N+36` is at least `R`" is
  `R ≤ rank (T^i n)` for every `i ≤ N+36`, the clock `0` point `n`
  included.
* The second guard is `j % 2^18 = 18`, the third `j % 2^19 = 262162`.
  `b = newB j = 2*3^(A+2) - 1` and `rho(b) = 2^(A+3) < R` is
  `rank b = 2^(A+3)` together with `2^(A+3) < R`. The meeting
  `T^(N+58)(n) = T^23(b)` is stated in ℕ, and the displayed value
  `(3^(A+13)+3522821)/2^22` is stated in ℚ without a floor, so integrality
  of the value is part of the claim. "With no strictly earlier source rank
  decrease" is `R ≤ rank (T^i n)` for every clock `i < N+58`.
* "The meeting endpoint is odd and also has rank greater than `R`" is
  `T^(N+58) n % 2 = 1` and `R < rank (T^(N+58) n)`.
* The signed switched boundary is read from the proof: the literal
  source/new-companion prefix difference
  `H = sum_(i<N+58) delta_(T^i n) - sum_(j<23) delta_(T^j b)`, an integer
  combination of point masses (`prefixDiff`, a finitely supported
  function `ℕ →₀ ℤ`). Its boundary `(I - T_*) H`, with `T_*` the push-forward
  of point masses by `T` (`Finsupp.mapDomain collatzT`), is
  `delta_n - delta_b`. Its norm `norm1` is the sum of the absolute values
  of its coefficients, at most `N+81` (the number of letters
  `N+58+23`). The original atom `a_n = 4/R^2` (`atom`, as the proof
  records for the original `n`) times the norm is the weighted cost
  `transportCost`, at most `256*(N+81)*4^-N`. These are stated for the
  guard `j % 2^18 = 18`, where `b` and the merger exist.
-/
import Collatz.Core
import Collatz.ModelsComputation.L5508_UniformPacketMerger.Statement
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Data.Finsupp.Defs
import Mathlib.Algebra.Group.Finsupp

namespace Collatz.L5511

/-- The exponent `N = 181549864782 + 188286357654 * j`. -/
def Nj (j : ℕ) : ℕ :=
  181549864782 + 188286357654 * j

/-- The exponent `A = 2N/3 + 2`. -/
def Aj (j : ℕ) : ℕ :=
  2 * Nj j / 3 + 2

/-- The label `K = (2^(N+6) + 17)/3^23`. -/
def Kj (j : ℕ) : ℕ :=
  (2 ^ (Nj j + 6) + 17) / 3 ^ 23

/-- The original `n = 2^30 * K - 5`. -/
def origN (j : ℕ) : ℕ :=
  2 ^ 30 * Kj j - 5

/-- The old companion `m = 2^27 * K - 5`. -/
def compM (j : ℕ) : ℕ :=
  2 ^ 27 * Kj j - 5

/-- The rank bound `R = n + 1`, read in ℚ. -/
def rankR (j : ℕ) : ℚ :=
  (origN j : ℚ) + 1

/-- The fresh companion `b = 2 * 3^(A+2) - 1`. -/
def newB (j : ℕ) : ℕ :=
  2 * 3 ^ (Aj j + 2) - 1

/-- The labels are positive integers: `A` and `K` are integers and the
subtractions in `n`, `m` do not truncate. -/
def labels : Prop :=
  ∀ j : ℕ, 3 ∣ 2 * Nj j ∧ 3 ^ 23 ∣ 2 ^ (Nj j + 6) + 17 ∧ 5 < 2 ^ 27 * Kj j

/-- `rho(m) < R`, the first visit of `m` to `1` at `N+33`, the value
`T^(N+36)(n) = 3^A - 10` and the source ranks through `N+36`. -/
def deadline : Prop :=
  ∀ j : ℕ, Collatz.L5508.rank (compM j) < rankR j ∧
    collatzT^[Nj j + 33] (compM j) = 1 ∧
    (∀ i : ℕ, i < Nj j + 33 → collatzT^[i] (compM j) ≠ 1) ∧
    collatzT^[Nj j + 36] (origN j) = 3 ^ Aj j - 10 ∧
    ∀ i : ℕ, i ≤ Nj j + 36 → rankR j ≤ Collatz.L5508.rank (collatzT^[i] (origN j))

/-- The signed prefix difference `H` of the source `n` through `N+58` letters
and the new companion `b` through `23` letters. -/
noncomputable def prefixDiff (j : ℕ) : ℕ →₀ ℤ :=
  (∑ i ∈ Finset.range (Nj j + 58), Finsupp.single (collatzT^[i] (origN j)) (1 : ℤ)) -
    ∑ i ∈ Finset.range 23, Finsupp.single (collatzT^[i] (newB j)) (1 : ℤ)

/-- The norm of a finitely supported integer combination of point masses: the
sum of the absolute values of its coefficients. -/
noncomputable def norm1 (H : ℕ →₀ ℤ) : ℕ :=
  ∑ x ∈ H.support, (H x).natAbs

/-- The original atom `a_n = 4/R^2`. -/
noncomputable def atom (j : ℕ) : ℚ :=
  4 / rankR j ^ 2

/-- The weighted transport cost of the prefix difference: the atom times the
norm. -/
noncomputable def transportCost (j : ℕ) : ℚ :=
  atom j * (norm1 (prefixDiff j) : ℚ)

/-- The terminal switch for `j % 2^18 = 18`: `rho(b) = 2^(A+3) < R`, the
merger of `n` and `b` at the clocks `N+58` and `23`, the source ranks before
it, and the signed boundary `delta_n - delta_b` with its norm and cost. -/
def switch : Prop :=
  ∀ j : ℕ, j % 2 ^ 18 = 18 →
    Collatz.L5508.rank (newB j) = (2 : ℚ) ^ (Aj j + 3) ∧
    (2 : ℚ) ^ (Aj j + 3) < rankR j ∧
    collatzT^[Nj j + 58] (origN j) = collatzT^[23] (newB j) ∧
    ((collatzT^[Nj j + 58] (origN j) : ℕ) : ℚ) =
      (3 ^ (Aj j + 13) + 3522821) / 2 ^ 22 ∧
    (∀ i : ℕ, i < Nj j + 58 →
      rankR j ≤ Collatz.L5508.rank (collatzT^[i] (origN j))) ∧
    prefixDiff j - Finsupp.mapDomain collatzT (prefixDiff j) =
      Finsupp.single (origN j) 1 - Finsupp.single (newB j) 1 ∧
    norm1 (prefixDiff j) ≤ Nj j + 81 ∧
    transportCost j ≤ 256 * ((Nj j : ℚ) + 81) * (4 : ℚ)⁻¹ ^ Nj j

/-- For `j % 2^19 = 262162` the meeting endpoint is odd and has rank greater
than `R`. -/
def oddEndpoint : Prop :=
  ∀ j : ℕ, j % 2 ^ 19 = 262162 →
    collatzT^[Nj j + 58] (origN j) % 2 = 1 ∧
    rankR j < Collatz.L5508.rank (collatzT^[Nj j + 58] (origN j))

/-- The full claim. -/
def statement : Prop :=
  labels ∧ deadline ∧ switch ∧ oddEndpoint

end Collatz.L5511
