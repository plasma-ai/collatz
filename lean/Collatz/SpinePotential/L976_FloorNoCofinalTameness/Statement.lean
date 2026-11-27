/-
Collatz/SpinePotential/L976_FloorNoCofinalTameness/Statement.lean -- the
statement of claim L976 (FLOOR: no cofinal tameness).

Wiki claim: wiki/theory/spine_potential/L976_floor_no_cofinal_tameness.
Statement field: Map convention: T(x) = (3x+1)/2 for odd x and T(x) = x/2
for even x, on Z_{>=1}. On the T-clock of a positive T-orbit, for times
s_0 < k put N = k - s_0 and O_k = #odd steps in [s_0, k), and call k
W-tame iff 3^{O_k} <= 2^{N+W}. Then every divergent positive T-orbit has,
for every start s_0 and every fixed W, only finitely many W-tame times
k: no divergent positive T-orbit is cofinally tame. [map: T]

Rendering notes:

* `T` is `collatzT`; the positive T-orbit of `n` is `k ↦ collatzT^[k] n`
  with `1 ≤ n`, and "time" is the iterate index on this T-clock.
* "Divergent" is `TOrbitDiverges n` (the orbit tends to infinity), the
  corpus reading; L325(a) proves it equivalent to unboundedness for every
  positive start.
* `O_k` is `oddStepsBetween n s₀ k`, the number of `i ∈ [s₀, k)` with
  `collatzT^[i] n` odd ("odd step" = a step taken from an odd point), and
  `N = k - s₀` is the natural difference, exact since `s₀ < k` is part of
  `IsTameTime`.
* `W` ranges over all integers (L325's tame-window checks include
  negative `W`); `2^{N+W}` is the real integer power
  `(2 : ℝ) ^ ((N : ℤ) + W)` and the comparison `3^{O_k} <= 2^{N+W}` is
  read in `ℝ`.  For `W ≥ 0` this is the natural-number inequality of
  L325's `TClockTame`.
* "Every start s_0" quantifies `s₀ : ℕ` freely, `s₀` being a fixed
  parameter of "W-tame"; "only finitely many W-tame times k" is
  `Set.Finite`.  The closing clause "no divergent positive T-orbit is
  cofinally tame" (cofinally tame = infinitely many W-tame times for some
  `s₀` and `W`) is a restatement of the finiteness clause and is not a
  separate conjunct.
-/
import Collatz.G2Divergence.OddPointExtraction

namespace Collatz.L976

/-- `O_k`: the number of odd steps of the T-orbit of `n` in `[s₀, k)`. -/
def oddStepsBetween (n s₀ k : ℕ) : ℕ :=
  ((Finset.Ico s₀ k).filter (fun i => Odd (collatzT^[i] n))).card

/-- `k` is a `W`-tame time of the T-orbit of `n` from the start `s₀`:
`s₀ < k` and `3^{O_k} ≤ 2^{N+W}` with `N = k - s₀`. -/
def IsTameTime (n s₀ : ℕ) (W : ℤ) (k : ℕ) : Prop :=
  s₀ < k ∧
    (3 : ℝ) ^ oddStepsBetween n s₀ k ≤ (2 : ℝ) ^ (((k - s₀ : ℕ) : ℤ) + W)

/-- **L976 (FLOOR: no cofinal tameness).** Every divergent positive
T-orbit has, for every start `s₀` and every fixed `W`, only finitely many
`W`-tame times. -/
def statement : Prop :=
  ∀ n : ℕ, 1 ≤ n → TOrbitDiverges n → ∀ s₀ : ℕ, ∀ W : ℤ,
    {k : ℕ | IsTameTime n s₀ W k}.Finite

end Collatz.L976
