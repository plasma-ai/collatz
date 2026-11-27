/-
Collatz/ModelsComputation/L5151_CoreReturnClock/Statement.lean -- the
statement of claim L5151 (the induced core clock and its sparse source
spikes).

Wiki claim: wiki/theory/models_computation/sparse_transport/L5151_core_return_clock.
Statement field: Use X,Q,L,a,D and the deterministic E-to-parent
reassignment of L5150. For x in D, define R_*(x) by taking Qx and then
reassigning until reaching D or the absorber; define delta(x) as one
plus the sum of the reassignment time lags. Then delta(x)>=0, and if
delta(x)=0, R_*(x) lies in D and delta(R_*(x))>=1. Termination of R_*
from x is equivalent to termination of Q from x; when finite,
tau_Q(x)=delta(x)+tau_Q(R_*(x)). Moreover Q restricted to D is
injective: at (h,u) its only possible D predecessor is (j,N/3^j), where
N=2^(h+1)u-1 and j=v3(N), and it exists exactly when j>=2. For every
r>=5 with r=5 mod 32, R_*(r,1)=(2,(3^(r+1)+7)/32) with lag 2. In
particular no finite C satisfies (R_*)_*a_D<=C a_D pointwise.

Rendering notes:

* `X`, `Q`, `a`, `D` are the L5150 objects: `State`, `burstSucc` (on
  pairs, `o = (1, 1)` a fixed point), `source`, `setD`. `Q` is kept on
  `ℕ × ℕ` so that the absorber `o` is an ordinary pair; `coreD` and
  `coreE` are the images of `setD` and `setA ∪ setB = E` in `ℕ × ℕ`.
* The E-to-parent reassignment of L5150 is `reassign`: on `A` (`j = 1`)
  the parent of `x` is `Q x`; on `B` (`j ≥ 2`) it is `(j - 1, v)`; `o`
  is the absorber (`(2, 1)` has parent `o`, and a parent `Q x = o` of an
  `A` state is `o` as well).
* The time lag of one reassignment is the difference of the Q hitting
  times of the state and of its parent, as recorded in the proof of
  L5150: `+1` for `A`, for `B` with `z = 3^(j-1) v`: `0` if `z ≡ 7`
  mod 8, `-1` if `z ≡ 3` mod 8, and `+1` for the absorbing exception
  `(2, 1)` (`reassignLag`).
* "Taking Qx and then reassigning until reaching D or the absorber" is
  `rstar x = reassign^[k] (Q x)` with `k = stopTime (Q x)` the least
  number of reassignments leaving `coreE` (`sInf`, whose empty-set
  junk value is `0`); that this chain really does stop in `D` or at `o`
  is the first part `rstar_mem` (it fails if the set were empty and
  `Q x ∈ E`). `delta x` is `1 + ∑_{k < stopTime (Q x)} reassignLag` of
  the chain, an integer. `rstar o = o`.
* `tau_Q(x)` is the first hitting time of `o` by the iterates of `Q`:
  `hitTime x n` says `Q^n x = o` and `Q^m x ≠ o` for `m < n`, so "when
  finite" is quantification over hitting times. Part `timeIdentity`
  states `tau_Q(x) = delta(x) + tau_Q(R_*(x))` in both directions:
  a finite hitting time of `x` gives one of `R_* x` with the identity,
  and conversely. "Termination of R_* (resp. Q) from x" is
  `rstar^[k] x = o` (resp. `Q^[n] x = o`) for some `k` (resp. `n`)
  (`termination`).
* "Q restricted to D is injective" is `Set.InjOn burstSucc coreD`. The
  predecessor description is stated for every target `(h, u)` with
  `h, u ≥ 1` and `gcd(u, 6) = 1` (the states of `X` and `o`):
  every `D` state mapping to `(h, u)` is `(j, N / 3^j)` with `j = v3(N)
  ≥ 2`, and conversely if `j ≥ 2` then `(j, N / 3^j)` is in `D` and maps
  to `(h, u)` (`predecessor`). `N = 2^(h+1) u - 1` is exact in `ℕ`.
* The expansion is `sparseSpike`: for `r ≥ 5` with `r % 32 = 5`,
  `rstar (r, 1) = (2, (3^(r+1) + 7) / 32)` (exact `ℕ` division) and
  `delta (r, 1) = 2`.
* `(R_*)_* a_D` is the pushforward `rstarPush` of the function `a_D =
  setD.indicator source` along `rstar`, on `X`, as a `tsum`
  (`(R_*)_* g (y) = ∑_{x ∈ X, R_* x = y} g x`); it is summable, and the
  proof shows it. "Pointwise" is on all `y : State`, and the negation is
  `¬ ∃ C : ℝ` (`noBoundedEnvelope`).
-/
import Collatz.ModelsComputation.L5150_PositiveCoreReduction.Statement
import Mathlib

namespace Collatz.L5151

open Collatz.L5150

/-- `D` as a set of pairs `(j, v)`. -/
def coreD : Set (ℕ × ℕ) :=
  Subtype.val '' setD

/-- `E = A ∪ B` as a set of pairs `(j, v)`. -/
def coreE : Set (ℕ × ℕ) :=
  Subtype.val '' (setA ∪ setB)

/-- The E-to-parent reassignment of L5150: an `A` state `(1, v)` goes to
`Q (1, v)`, a `B` state `(j, v)` to `(j - 1, v)`. -/
def reassign (y : ℕ × ℕ) : ℕ × ℕ :=
  if y.1 = 1 then burstSucc y else (y.1 - 1, y.2)

/-- The Q time lag of one reassignment: `+1` for `A`; for `B` with
`z = 3^(j-1) v` it is `+1` at `(2, 1)` (the parent is `o`), `0` if
`z ≡ 7 mod 8` and `-1` if `z ≡ 3 mod 8`. -/
def reassignLag (y : ℕ × ℕ) : ℤ :=
  if y.1 = 1 then 1
  else if y = (2, 1) then 1
  else if 3 ^ (y.1 - 1) * y.2 % 8 = 7 then 0
  else -1

/-- The number of reassignments from `y` until the chain leaves `E`. -/
noncomputable def stopTime (y : ℕ × ℕ) : ℕ :=
  sInf {k | reassign^[k] y ∉ coreE}

/-- `R_*(x)`: take `Q x`, then reassign until reaching `D` or `o`. -/
noncomputable def rstar (x : ℕ × ℕ) : ℕ × ℕ :=
  reassign^[stopTime (burstSucc x)] (burstSucc x)

/-- `delta(x)`: one plus the sum of the reassignment time lags. -/
noncomputable def delta (x : ℕ × ℕ) : ℤ :=
  1 + ∑ k ∈ Finset.range (stopTime (burstSucc x)), reassignLag (reassign^[k] (burstSucc x))

/-- `n` is the first hitting time of `o` by the iterates of `Q`:
`tau_Q(x) = n`. -/
def hitTime (x : ℕ × ℕ) (n : ℕ) : Prop :=
  burstSucc^[n] x = (1, 1) ∧ ∀ m < n, burstSucc^[m] x ≠ (1, 1)

/-- The pushforward `(R_*)_* g` of a function on `X` along `R_*`. -/
noncomputable def rstarPush (g : State → ℝ) (y : State) : ℝ :=
  ∑' x : State, if rstar x.1 = y.1 then g x else 0

/-- The chain from `Q x` stops in `D` or at the absorber `o`. -/
def rstar_mem : Prop :=
  ∀ x ∈ coreD, rstar x ∈ coreD ∨ rstar x = (1, 1)

/-- `delta(x) ≥ 0`; if `delta(x) = 0` then `R_*(x) ∈ D` and
`delta(R_*(x)) ≥ 1`. -/
def deltaBounds : Prop :=
  ∀ x ∈ coreD, 0 ≤ delta x ∧ (delta x = 0 → rstar x ∈ coreD ∧ 1 ≤ delta (rstar x))

/-- Termination of `R_*` from `x` is equivalent to termination of `Q`
from `x`. -/
def termination : Prop :=
  ∀ x ∈ coreD, (∃ k : ℕ, rstar^[k] x = (1, 1)) ↔ ∃ n : ℕ, burstSucc^[n] x = (1, 1)

/-- `tau_Q(x) = delta(x) + tau_Q(R_*(x))` whenever one side is finite. -/
def timeIdentity : Prop :=
  ∀ x ∈ coreD,
    (∀ n, hitTime x n → ∃ m, hitTime (rstar x) m ∧ (n : ℤ) = delta x + m) ∧
      ∀ m, hitTime (rstar x) m → ∃ n, hitTime x n ∧ (n : ℤ) = delta x + m

/-- `Q` is injective on `D`, and the only possible `D` predecessor of
`(h, u)` is `(j, N / 3^j)`, `N = 2^(h+1) u - 1`, `j = v3(N)`, which
exists exactly when `j ≥ 2`. -/
def predecessor : Prop :=
  Set.InjOn burstSucc coreD ∧
    ∀ h u : ℕ, 1 ≤ h → 1 ≤ u → Nat.Coprime u 6 →
      (∀ x ∈ coreD, burstSucc x = (h, u) →
        2 ≤ padicValNat 3 (2 ^ (h + 1) * u - 1) ∧
          x = (padicValNat 3 (2 ^ (h + 1) * u - 1),
            (2 ^ (h + 1) * u - 1) / 3 ^ padicValNat 3 (2 ^ (h + 1) * u - 1))) ∧
      (2 ≤ padicValNat 3 (2 ^ (h + 1) * u - 1) →
        (padicValNat 3 (2 ^ (h + 1) * u - 1),
            (2 ^ (h + 1) * u - 1) / 3 ^ padicValNat 3 (2 ^ (h + 1) * u - 1)) ∈ coreD ∧
          burstSucc (padicValNat 3 (2 ^ (h + 1) * u - 1),
            (2 ^ (h + 1) * u - 1) / 3 ^ padicValNat 3 (2 ^ (h + 1) * u - 1)) = (h, u))

/-- For `r ≥ 5` with `r ≡ 5 mod 32`, `R_*(r, 1) = (2, (3^(r+1)+7)/32)`
with lag `2`. -/
def sparseSpike : Prop :=
  ∀ r : ℕ, 5 ≤ r → r % 32 = 5 →
    rstar (r, 1) = (2, (3 ^ (r + 1) + 7) / 32) ∧ delta (r, 1) = 2

/-- No finite `C` satisfies `(R_*)_* a_D ≤ C a_D` pointwise. -/
def noBoundedEnvelope : Prop :=
  ¬ ∃ C : ℝ, ∀ y : State,
    rstarPush (setD.indicator source) y ≤ C * setD.indicator source y

/-- The full claim. -/
def statement : Prop :=
  rstar_mem ∧ deltaBounds ∧ termination ∧ timeIdentity ∧ predecessor ∧ sparseSpike ∧
    noBoundedEnvelope

end Collatz.L5151
