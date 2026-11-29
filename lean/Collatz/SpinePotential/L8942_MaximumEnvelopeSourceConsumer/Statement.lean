/-
Collatz/SpinePotential/L8942_MaximumEnvelopeSourceConsumer/Statement.lean --
the statement of claim L8942 (maximum envelope source consumer).

Wiki claim: wiki/theory/spine_potential/L8942_maximum_envelope_source_consumer.
Statement field: Use R, v and L_j from L8933. For N>=1 put S=R^N and H_N(y)=sup{v(m)L_(Nj)(m): m>=1, j>=0, S^j(m)=y}. Then H_N is pointwise finite and is the least h>=v satisfying L_N(m)h(m)<=h(S(m)) for every positive integer m. If sum_y H_N(y)<infinity, every positive integer m has sum_(j>=0)L_(Nj)(m)<infinity; the qualified bridge L6001 therefore gives L529. If sigma_N(m)=min{j>=1:v(S^j(m))>=v(m)L_(Nj)(m)}, with infinity allowed, and Gamma_N=sum_m v(m)sum_(0<=j<sigma_N(m))L_(Nj)(m), then sum_y H_N(y)<=Gamma_N as extended nonnegative sums. No finiteness of either global sum is asserted.

Rendering notes:

* `R` is `L8933.R` and `L_n(m)` is `L8933.LL m n` (the L8933 Lean
  vocabulary); the price `v` is defined here, since L8933's Lean
  statement does not introduce it: `v(m) = a(m) / (m+1)^alpha` with
  `a(m) = 2^v_3(m+1)` (`padicValNat 3 (m+1)`) and `alpha = 5/4`
  (`L8933.alphaExp`), in `ℝ`. `S = R^N` is `S N = R^[N]`, `S^j` is
  `(S N)^[j]`, and `L_(Nj)(m)` is `ell N j m = LL m (N * j)`.
* `H_N(y)` is `H N y : ℝ≥0∞`, the supremum over `m >= 1`, `j >= 0`
  with `S^j(m) = y` of `ofReal (v m * ell N j m)`, the empty supremum
  being `0`. "Pointwise finite" is `H N y < ⊤` for every `y : ℕ`.
* "The least `h >= v` satisfying `L_N(m) h(m) <= h(S(m))` for every
  positive integer `m`" is `IsLeast` of `H N` in the set of all
  `h : ℕ → ℝ≥0∞` with `ofReal (v y) <= h y` for `y >= 1` and
  `ofReal (LL m N) * h m <= h (S N m)` for `m >= 1`, in the pointwise
  order (`ℝ≥0∞`-valued `h` include the finite-valued ones; `H N 0 = 0`
  is below every `h 0`, since `0` has no positive preimage).
* "`sum_y H_N(y) < infinity`" is `∑' y, H N y ≠ ⊤` over all `y : ℕ`;
  "`sum_(j>=0) L_(Nj)(m) < infinity`" is `∑' j, ofReal (ell N j m) ≠ ⊤`
  for every `m >= 1`. "The qualified bridge L6001 therefore gives L529"
  is rendered by its conclusion, L529's statement, that no positive
  `T`-orbit tends to infinity: `∀ m ≥ 1, ¬ L6001.Diverges m`
  (`L6001.Diverges` is the filter-sense divergence of L529).
* `sigma_N(m)` is `sigma N m : ℕ∞`, the infimum of the `j >= 1` with
  `v(m) ell_j(m) <= v(S^j(m))`, `⊤` for the empty set; `Gamma_N` is
  `Gamma N : ℝ≥0∞`, the sum over `m >= 1` of `v(m)` times the sum of
  `ofReal (ell N j m)` over the `j : ℕ` with `j < sigma N m` (as a
  natural cast into `ℕ∞`), all as extended nonnegative sums
  (`ofReal` of the nonnegative reals).
* The statement quantifies over every `N >= 1` and asserts each part
  of the card for it; no finiteness of `∑' y, H N y` or of `Gamma N`
  is asserted outside the stated implication.
-/
import Mathlib
import Collatz.SpinePotential.L8933_ExactSizeRenewalKernel.Statement
import Collatz.ModelsComputation.L6001_CoefficientStoppingDivergenceBridge.Statement

open scoped ENNReal

namespace Collatz.L8942

/-- The price `v(m) = a(m) / (m+1)^alpha`, `a(m) = 2^v_3(m+1)`. -/
noncomputable def vPrice (m : ℕ) : ℝ :=
  (2 : ℝ) ^ padicValNat 3 (m + 1) / ((m : ℝ) + 1) ^ L8933.alphaExp

/-- `S = R^N`. -/
def S (N : ℕ) : ℕ → ℕ := L8933.R^[N]

/-- `ell_j(m) = L_(Nj)(m)`. -/
noncomputable def ell (N j m : ℕ) : ℝ := L8933.LL m (N * j)

/-- `H_N(y) = sup{v(m) L_(Nj)(m) : m >= 1, j >= 0, S^j(m) = y}`. -/
noncomputable def H (N y : ℕ) : ℝ≥0∞ :=
  ⨆ (m : ℕ) (_ : 1 ≤ m) (j : ℕ) (_ : (S N)^[j] m = y),
    ENNReal.ofReal (vPrice m * ell N j m)

/-- `sigma_N(m) = min{j >= 1 : v(S^j(m)) >= v(m) L_(Nj)(m)}`, with
infinity (`⊤`) if this set is empty. -/
noncomputable def sigma (N m : ℕ) : ℕ∞ :=
  ⨅ (j : ℕ) (_ : 1 ≤ j ∧ vPrice m * ell N j m ≤ vPrice ((S N)^[j] m)), (j : ℕ∞)

/-- `Gamma_N = sum_m v(m) sum_(0 <= j < sigma_N(m)) L_(Nj)(m)`. -/
noncomputable def Gamma (N : ℕ) : ℝ≥0∞ :=
  ∑' m : ℕ, if 1 ≤ m then
    ENNReal.ofReal (vPrice m) *
      ∑' j : ℕ, if (j : ℕ∞) < sigma N m then ENNReal.ofReal (ell N j m) else 0
  else 0

/-- `H_N` is pointwise finite. -/
def pointwiseFinite : Prop :=
  ∀ N : ℕ, 1 ≤ N → ∀ y : ℕ, H N y < ⊤

/-- `H_N` is the least `h >= v` with `L_N(m) h(m) <= h(S(m))` for every
positive integer `m`. -/
def leastEnvelope : Prop :=
  ∀ N : ℕ, 1 ≤ N →
    IsLeast {h : ℕ → ℝ≥0∞ | (∀ y : ℕ, 1 ≤ y → ENNReal.ofReal (vPrice y) ≤ h y) ∧
        ∀ m : ℕ, 1 ≤ m → ENNReal.ofReal (L8933.LL m N) * h m ≤ h (S N m)}
      (H N)

/-- A summable `H_N` pays every complete sampled series, and the bridge
L6001 then gives L529. -/
def sourceConsumer : Prop :=
  ∀ N : ℕ, 1 ≤ N → ∑' y : ℕ, H N y ≠ ⊤ →
    (∀ m : ℕ, 1 ≤ m → ∑' j : ℕ, ENNReal.ofReal (ell N j m) ≠ ⊤) ∧
      ∀ m : ℕ, 1 ≤ m → ¬ L6001.Diverges m

/-- `sum_y H_N(y) <= Gamma_N` as extended nonnegative sums. -/
def windowBound : Prop :=
  ∀ N : ℕ, 1 ≤ N → ∑' y : ℕ, H N y ≤ Gamma N

/-- The full claim L8942. -/
def statement : Prop :=
  pointwiseFinite ∧ leastEnvelope ∧ sourceConsumer ∧ windowBound

end Collatz.L8942
