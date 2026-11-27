/-
Collatz/ModelsComputation/L5413_AnnularFirstDipEnergy/Statement.lean --
the statement of claim L5413 (complete annular first-dip energy is
subcritical).

Wiki claim: wiki/theory/models_computation/moving_scale_hubs/L5413_annular_first_dip_energy.
Statement field: For the shortcut Collatz map, let A>=4 be dyadic, D=A/2,
H=2A, N=3A/4, k=floor(log_3 N), and sigma=log_3 2. For any set S of odd
integers in [D,H), count its distinct starts by their first boundary value
outside [D,H), or by their internal cycle. The sum of squared class sizes is
at most 2kN+4N^(2 sigma). For the new selected starts N_A={n:A<=n<2A, n=1 mod
4, 3n<4A-1}, let w_A(b) count their first boundary values (internal cycles
omitted), and let pi_A(b)=b for b>=2A and pi_A(b)=ell_(2A)(b) otherwise, where
ell_(2A)(b) is the first value >=2A on the orbit of b, or a negative cycle
label when that orbit never reaches 2A. Then L5412's U(A)=D_A+V_A, where
D_A=sum_(b:pi_A(b)>=2A) w_A(b)^2 and V_A=sum_(b!=c, pi_A(b)=pi_A(c)>=2A)
w_A(b)w_A(c). In particular D_A<=2kN+4N^(log_3 4)=o(A^(41/32)/(log A)^2).

Rendering notes:

* The shortcut map is the corpus `collatzT`, its `j`-th iterate is
  `collatzT^[j]`; "dyadic A>=4" is `IsDyadic A` of L5405. Integers are
  natural numbers (all values involved are positive). `D = A/2` and
  `H = 2A` are exact because `A` is a power of two at least 4; the
  annulus `[D,H)` is `InAnnulus A`, i.e. `A / 2 ≤ n ∧ n < 2 * A`.
* "First boundary value outside `[D,H)`" of a start `n` is
  `firstBoundary A n`: the orbit value `collatzT^[t] n` at the least
  `t` with the value outside the annulus, and `none` when the orbit
  never leaves it. An orbit that never leaves the annulus is an
  "internal cycle" start; its cycle is labelled by `cycleMin n`, the
  least value of the orbit that recurs (`collatzT^[p] x = x` with
  `p > 0`), the minimum of the cycle the orbit ends in.
* "Count its distinct starts by their first boundary value, or by their
  internal cycle" is the class function `classLabel A n : ℕ ⊕ ℕ`
  (`Sum.inl b` for the boundary value `b`, `Sum.inr c` for the cycle
  labelled `c`). "The sum of squared class sizes" of a finite set `S`
  is `classEnergy A S`, the sum over the occurring labels of the
  squared number of starts of `S` carrying that label. `S` is a
  `Finset ℕ`, "odd integers in `[D,H)`" is `n % 2 = 1 ∧ InAnnulus A n`.
* `N = 3A/4` is the real `Nreal A`, `k = floor(log_3 N)` is
  `⌊Real.logb 3 (Nreal A)⌋₊` (natural floor; `N ≥ 3` so the logarithm
  is positive) and `sigma = log_3 2` is `Real.logb 3 2`; the bound is
  `2 * k * N + 4 * N ^ (2 * sigma)` (real power).
* `N_A` is `NA A`; `n = 1 mod 4` is `n % 4 = 1` and `3n < 4A-1` is
  `3 * n + 1 < 4 * A`. `w_A(b)` is `w A b`, the number of `n ∈ N_A`
  whose `firstBoundary` is `some b`, so starts with an internal cycle
  are omitted.
* `pi_A` is `piA A : ℕ → ℤ`. For `b < 2A`, `ell_(2A)(b)` is the orbit
  value `collatzT^[t] b` at the least `t` with `2A ≤ collatzT^[t] b`
  (`firstGE A b`); when there is none, the "negative cycle label" is
  `-1 - cycleMin b`, a negative integer determined by the cycle the
  orbit of `b` ends in.
* `U(A)` is `Collatz.L5412.U A` (a natural number). `D_A` is `DA A`
  and `V_A` is `VA A`, both `finsum`s with finite support, in `ℕ`;
  `V_A` runs over ordered pairs `(b, c)` with `b ≠ c`, `pi_A(b) =
  pi_A(c)` and `2A ≤ pi_A(b)` (in `ℤ`). `U A = DA A + VA A` is an
  equality of natural numbers.
* "In particular `D_A <= 2kN+4N^(log_3 4)`" is `DA A ≤ bound A` with
  `bound A = 2 k N + 4 N ^ (log_3 4)`, `Real.logb 3 4`, and
  "`= o(A^(41/32)/(log A)^2)`" is that `bound A` is little-o of
  `A ^ (41/32) / (log A) ^ 2` as `A → ∞` along the dyadic heights
  `A = 2 ^ (j + 2)`, `j → ∞` (real power, natural logarithm).
* The statement is the conjunction of the four parts, the first three
  over all dyadic `A ≥ 4`.
-/
import Mathlib.Analysis.SpecialFunctions.Log.Base
import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Analysis.Asymptotics.Defs
import Mathlib.Algebra.BigOperators.Finprod
import Collatz.ModelsComputation.L5412_SelectedLeafFloor.Statement

namespace Collatz.L5413

open Collatz Collatz.L5405 Collatz.L5412 Filter Asymptotics

/-- The annulus `[D, H) = [A/2, 2A)`. -/
def InAnnulus (A n : ℕ) : Prop :=
  A / 2 ≤ n ∧ n < 2 * A

open Classical in
/-- The first orbit value of `n` outside the annulus, `none` if the
orbit never leaves it. -/
noncomputable def firstBoundary (A n : ℕ) : Option ℕ :=
  if h : ∃ t : ℕ, ¬ InAnnulus A (collatzT^[t] n) then
    some (collatzT^[Nat.find h] n)
  else none

/-- The label of the cycle an orbit ends in: the least recurrent value
of the orbit. -/
noncomputable def cycleMin (n : ℕ) : ℕ :=
  sInf {x : ℕ | (∃ i : ℕ, collatzT^[i] n = x) ∧ ∃ p : ℕ, 0 < p ∧ collatzT^[p] x = x}

/-- The class of a start: its first boundary value, or its internal
cycle. -/
noncomputable def classLabel (A n : ℕ) : ℕ ⊕ ℕ :=
  match firstBoundary A n with
  | some b => Sum.inl b
  | none => Sum.inr (cycleMin n)

/-- The sum of squared class sizes of the starts in `S`. -/
noncomputable def classEnergy (A : ℕ) (S : Finset ℕ) : ℕ :=
  ∑ l ∈ S.image (classLabel A), (S.filter (fun n => classLabel A n = l)).card ^ 2

/-- `N = 3A/4`. -/
noncomputable def Nreal (A : ℕ) : ℝ :=
  3 * (A : ℝ) / 4

/-- `k = floor(log_3 N)`. -/
noncomputable def kA (A : ℕ) : ℕ :=
  ⌊Real.logb 3 (Nreal A)⌋₊

/-- The bound `2kN + 4N^(log_3 4)`. -/
noncomputable def bound (A : ℕ) : ℝ :=
  2 * (kA A : ℝ) * Nreal A + 4 * Nreal A ^ Real.logb 3 4

/-- The new selected starts `N_A`. -/
def NA (A : ℕ) : Finset ℕ :=
  (Finset.Ico A (2 * A)).filter (fun n => n % 4 = 1 ∧ 3 * n + 1 < 4 * A)

open Classical in
/-- `w_A(b)`: the number of new selected starts with first boundary value `b`. -/
noncomputable def w (A b : ℕ) : ℕ :=
  ((NA A).filter (fun n => firstBoundary A n = some b)).card

open Classical in
/-- The first value `>= 2A` on the orbit of `b`, `none` if there is none. -/
noncomputable def firstGE (A b : ℕ) : Option ℕ :=
  if h : ∃ t : ℕ, 2 * A ≤ collatzT^[t] b then
    some (collatzT^[Nat.find h] b)
  else none

/-- `pi_A(b)`: `b` itself from `2A`, else the first value `>= 2A` of the
orbit of `b`, or a negative cycle label. -/
noncomputable def piA (A b : ℕ) : ℤ :=
  if 2 * A ≤ b then (b : ℤ)
  else
    match firstGE A b with
    | some x => (x : ℤ)
    | none => -1 - (cycleMin b : ℤ)

/-- `D_A`, the diagonal of the first-dip energy. -/
noncomputable def DA (A : ℕ) : ℕ :=
  ∑ᶠ b : ℕ, if (2 * A : ℤ) ≤ piA A b then w A b ^ 2 else 0

/-- `V_A`, the off-diagonal of the first-dip energy. -/
noncomputable def VA (A : ℕ) : ℕ :=
  ∑ᶠ p : ℕ × ℕ,
    if p.1 ≠ p.2 ∧ piA A p.1 = piA A p.2 ∧ (2 * A : ℤ) ≤ piA A p.1
    then w A p.1 * w A p.2 else 0

/-- The full claim: the annular chain bound, the identity
`U(A) = D_A + V_A`, and the subcritical bound on `D_A`. -/
def statement : Prop :=
  (∀ A : ℕ, IsDyadic A → ∀ S : Finset ℕ,
    (∀ n ∈ S, n % 2 = 1 ∧ InAnnulus A n) →
      (classEnergy A S : ℝ) ≤
        2 * (kA A : ℝ) * Nreal A + 4 * Nreal A ^ (2 * Real.logb 3 2)) ∧
  (∀ A : ℕ, IsDyadic A → U A = DA A + VA A) ∧
  (∀ A : ℕ, IsDyadic A → (DA A : ℝ) ≤ bound A) ∧
  IsLittleO atTop (fun j : ℕ => bound (2 ^ (j + 2)))
    (fun j : ℕ => (((2 ^ (j + 2) : ℕ) : ℝ) ^ ((41 : ℝ) / 32)) /
      (Real.log ((2 ^ (j + 2) : ℕ) : ℝ)) ^ 2)

end Collatz.L5413
