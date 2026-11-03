/-
Collatz/G0Cycles/L975_PeriodicBasinRestrictionRigidity/Statement.lean --
the statement of claim L975 (periodic basin restriction rigidity).

Wiki claim: wiki/theory/g0_cycles/L975_periodic_basin_restriction_rigidity.
Statement field: Let f be a function from the nonnegative integers to
any set, with f(2n)=f(n) and f(2n+1)=f(3n+2) for every n>=0. If the
function g(n)=f(3n+2) is ultimately periodic, meaning that some integers
p>=1 and N>=0 satisfy g(n+p)=g(n) for every n>=N, then f is constant on
the positive integers, and g is constant on all nonnegative integers.
This constancy is also equivalent to f(3n+1)=f(3n+2) for every n>=0. No
assertion about f(0) follows. In particular, if f(0)=0 and the positive
values of f indicate the full basin of an actual positive integer
shortcut cycle C, ultimate periodicity of this restriction forces
C={1,2} and every positive integer to enter C.

Rendering notes:

* "A function from the nonnegative integers to any set" is
  `f : ℕ → α` for `α : Type`, with the two shortcut-invariance
  hypotheses `f (2 * n) = f n` and `f (2 * n + 1) = f (3 * n + 2)` for
  all `n : ℕ` (`ShortcutInvariant f`). `g` is `restriction f`,
  `n ↦ f (3 * n + 2)`.
* "Ultimately periodic" is `UltimatelyPeriodic g`: some `p N : ℕ` with
  `1 ≤ p` and `g (n + p) = g n` for every `n ≥ N`; `N ≥ 0` is the
  natural-number type.
* "f is constant on the positive integers" is
  `ConstantOnPositive f`: `f m = f n` for all `m, n ≥ 1`; "g is constant
  on all nonnegative integers" is `g m = g n` for all `m n : ℕ`.
* "This constancy" is read as the conclusion pair (`f` constant on the
  positive integers and `g` constant), and its equivalence with
  `f (3 * n + 1) = f (3 * n + 2)` for every `n` is stated under the
  shortcut-invariance hypotheses alone, without ultimate periodicity.
* "No assertion about f(0) follows" is `zeroFree`: for every `f`
  satisfying both hypotheses and every value `a`, the function
  `Function.update f 0 a` (equal to `f` off `0`, with value `a` at `0`)
  satisfies both hypotheses as well, so the hypotheses constrain
  nothing about `f 0`.
* "An actual positive integer shortcut cycle C" is
  `IsShortcutCycle C`: `C` is the set of all `collatzT`-iterates of a
  start `c ≥ 1` with `collatzT^[k] c = c` for some `k ≥ 1`. "n enters
  C" is `Enters C n`: some iterate `collatzT^[t] n`, `t ≥ 0`, lies in
  `C`. The full basin is `basin C`, the positive integers that enter
  `C`.
* "The positive values of f indicate the full basin" is read as the
  0/1 indicator: `f n = (basin C).indicator (fun _ => 1) n` for every
  `n ≥ 1`, with `f : ℕ → ℕ` and `f 0 = 0`. The shortcut-invariance
  hypotheses are not assumed in this part: the basin indicator
  satisfies them, and the proof derives them.
* "Forces C={1,2} and every positive integer to enter C" is
  `C = {1, 2}` as a `Set ℕ` together with `Enters C n` for every
  `n ≥ 1`.
-/
import Collatz.Core
import Mathlib.Algebra.Group.Indicator

namespace Collatz.L975

/-- The two shortcut-invariance identities `f(2n) = f(n)` and
`f(2n+1) = f(3n+2)` for every `n ≥ 0`. -/
def ShortcutInvariant {α : Type} (f : ℕ → α) : Prop :=
  ∀ n : ℕ, f (2 * n) = f n ∧ f (2 * n + 1) = f (3 * n + 2)

/-- The restriction `g(n) = f(3n+2)`. -/
def restriction {α : Type} (f : ℕ → α) : ℕ → α :=
  fun n => f (3 * n + 2)

/-- `g` is ultimately periodic: some `p ≥ 1` and `N ≥ 0` satisfy
`g(n+p) = g(n)` for every `n ≥ N`. -/
def UltimatelyPeriodic {α : Type} (g : ℕ → α) : Prop :=
  ∃ p N : ℕ, 1 ≤ p ∧ ∀ n : ℕ, N ≤ n → g (n + p) = g n

/-- `f` is constant on the positive integers. -/
def ConstantOnPositive {α : Type} (f : ℕ → α) : Prop :=
  ∀ m n : ℕ, 1 ≤ m → 1 ≤ n → f m = f n

/-- `C` is an actual positive integer shortcut cycle: the set of all
`collatzT`-iterates of a start `c ≥ 1` that returns to itself after
`k ≥ 1` steps. -/
def IsShortcutCycle (C : Set ℕ) : Prop :=
  ∃ c k : ℕ, 1 ≤ c ∧ 1 ≤ k ∧ collatzT^[k] c = c ∧
    C = {m | ∃ i : ℕ, collatzT^[i] c = m}

/-- `n` enters `C`: some shortcut iterate `T^t(n)`, `t ≥ 0`, lies in
`C`. -/
def Enters (C : Set ℕ) (n : ℕ) : Prop :=
  ∃ t : ℕ, collatzT^[t] n ∈ C

/-- The full basin of `C`: the positive integers that enter `C`. -/
def basin (C : Set ℕ) : Set ℕ :=
  {n | 1 ≤ n ∧ Enters C n}

/-- "If the function g(n)=f(3n+2) is ultimately periodic ... then f is
constant on the positive integers, and g is constant on all nonnegative
integers." -/
def rigidity : Prop :=
  ∀ (α : Type) (f : ℕ → α), ShortcutInvariant f →
    UltimatelyPeriodic (restriction f) →
    ConstantOnPositive f ∧ ∀ m n : ℕ, restriction f m = restriction f n

/-- "This constancy is also equivalent to f(3n+1)=f(3n+2) for every
n>=0." -/
def stateIdentity : Prop :=
  ∀ (α : Type) (f : ℕ → α), ShortcutInvariant f →
    ((ConstantOnPositive f ∧ ∀ m n : ℕ, restriction f m = restriction f n) ↔
      ∀ n : ℕ, f (3 * n + 1) = f (3 * n + 2))

/-- "No assertion about f(0) follows": changing `f 0` to any value
keeps both hypotheses. -/
def zeroFree : Prop :=
  ∀ (α : Type) (f : ℕ → α), ShortcutInvariant f →
    UltimatelyPeriodic (restriction f) → ∀ a : α,
      ShortcutInvariant (Function.update f 0 a) ∧
        UltimatelyPeriodic (restriction (Function.update f 0 a))

/-- "In particular, if f(0)=0 and the positive values of f indicate the
full basin of an actual positive integer shortcut cycle C, ultimate
periodicity of this restriction forces C={1,2} and every positive
integer to enter C." -/
def basinRigidity : Prop :=
  ∀ (C : Set ℕ) (f : ℕ → ℕ), IsShortcutCycle C → f 0 = 0 →
    (∀ n : ℕ, 1 ≤ n → f n = (basin C).indicator (fun _ => 1) n) →
    UltimatelyPeriodic (restriction f) →
    C = {1, 2} ∧ ∀ n : ℕ, 1 ≤ n → Enters C n

/-- The full claim: ultimate periodicity of `g` forces constancy of `f`
on the positive integers and of `g`; that constancy is equivalent to
the state identity `f(3n+1) = f(3n+2)`; the hypotheses leave `f(0)`
free; and for an actual cycle basin the cycle is `{1, 2}` and every
positive integer enters it. -/
def statement : Prop :=
  rigidity ∧ stateIdentity ∧ zeroFree ∧ basinRigidity

end Collatz.L975
