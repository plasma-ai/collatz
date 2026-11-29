/-
Collatz/ModelsComputation/L5418_ExitPairDistance/Statement.lean -- the
statement of claim L5418 (complete entrance-pair distance and integer
spacing).

Wiki claim: wiki/theory/models_computation/moving_scale_hubs/L5418_exit_pair_distance.
Statement field: Use the lower support S_A^- and J(A) of L5416, retaining only
endpoints with an upper exit. Put H=2A, K=log_2 H, and let N_s count those
surviving endpoints. Compress each path to odd vertices, stopping before the
first ordinary upper exit. For same-exit endpoints b,c let d_A(b,c) sum
omega(v)=2^(-floor(log_2 v)) over the two odd prefixes before their first common
odd vertex, and let Z(A) be the sum over ordered same-exit pairs. If h(v) counts
these sources reaching v and g(v) counts all sources with v's upper label, then
Z=2 sum_v omega(v)h(v)(g(v)-h(v))<=(K+1)(J-N_s)/2. For 0<eta<=1/4,
J<=(3A/4)(1+4A eta)(1+2A eta)+Z/eta. Consequently J<=(25/4)A(1+Z)^(2/3).

Rendering notes:

* `A` is dyadic, `IsDyadic A` of L5405 (`A = 2 ^ k`, `k >= 2`), as in L5416,
  whose `S_A^-` is `SA A` and `J(A)` is `JA A` (imported, not restated);
  integers are natural numbers and `T` is the corpus shortcut map `collatzT`.
  `H = 2A` and `K = log_2 H` is the real `Real.logb 2 (2 * A)`.
* "Surviving endpoints" are the `b ∈ SA A` with an upper exit, that is
  `2A <= piA A b` in `ℤ` (the orbit of `b` reaches `[2A, infinity)`; the other
  labels of `piA` are negative cycle labels). `Surv A` is that finset and
  `N_s` is its cardinality `(Surv A).card`.
* The path of an endpoint `b` is its `collatzT` orbit `b, T b, T^2 b, ...`
  stopped before its first ordinary upper exit, the least `t` with
  `2A <= T^t b` (`exitTime A b`); "compress to odd vertices" keeps the odd
  values among `T^i b`, `i < t`, in order (`oddPath A b`, a list). The leading
  even halvings of `b` are thereby dropped, and the last odd vertex is the one
  whose image is the exit value, which is `>= 2A`.
* `omega v = 2^(-floor(log_2 v))` is `1 / 2 ^ Nat.log 2 v` in `ℝ`.
* "Same-exit endpoints" are `b, c ∈ Surv A` with `piA A b = piA A c`. The
  prefix of `oddPath A b` before the first common odd vertex is the longest
  initial segment of `oddPath A b` whose members are not in `oddPath A c`
  (`List.takeWhile`), and `d_A(b,c)` is the sum of `omega` over this prefix
  and the corresponding prefix of `oddPath A c` (`pairDist A b c`).
  `Z(A)` is the sum of `pairDist A b c` over ordered pairs `(b, c)` of
  same-exit endpoints with `b ≠ c` (the diagonal contributes `0`).
* `h(v)` is the number of surviving endpoints whose odd path contains `v`
  (`hCount A v`) and `g(v)` is the number of surviving endpoints with the
  upper label of `v` (`gCount A v`), the label of an odd vertex `v < 2A`
  being `piA A v`, the first value `>= 2A` of its orbit; it is the exit value
  of every path through `v`, and `v` below `2A` carries no other positive
  weight. The sum over `v` runs over the odd `v < 2A`, which contains every
  vertex of every path; `g(v) - h(v)` is the difference of the two counts in
  `ℝ`.
* The statement is the conjunction, for every dyadic `A >= 4`, of the
  identity, the bound `Z <= (K+1)(J-N_s)/2` with `J = JA A` and
  `N_s = (Surv A).card`, the spacing inequality for every real `eta` with
  `0 < eta <= 1/4`, and the final bound `J <= (25/4) A (1+Z)^(2/3)` (real
  power).
-/
import Mathlib.Analysis.SpecialFunctions.Log.Base
import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Algebra.BigOperators.Finprod
import Collatz.ModelsComputation.L5416_UnitEntranceCap.Statement

namespace Collatz.L5418

open Collatz Collatz.L5405 Collatz.L5413 Collatz.L5416

open Classical in
/-- The surviving endpoints: the lower support `S_A^-` restricted to the
endpoints with an upper exit. -/
noncomputable def Surv (A : ℕ) : Finset ℕ :=
  (SA A).filter (fun b => (2 * A : ℤ) ≤ piA A b)

open Classical in
/-- The number of ordinary steps before the first upper exit of the
orbit of `b`: the least `t` with `2A <= T^t b`. -/
noncomputable def exitTime (A b : ℕ) : ℕ :=
  if h : ∃ t : ℕ, 2 * A ≤ collatzT^[t] b then Nat.find h else 0

/-- The path of `b` compressed to its odd vertices, stopped before the
first ordinary upper exit. -/
noncomputable def oddPath (A b : ℕ) : List ℕ :=
  ((List.range (exitTime A b)).map (fun i => collatzT^[i] b)).filter
    (fun x => x % 2 = 1)

/-- `omega(v) = 2^(-floor(log_2 v))`. -/
noncomputable def omega (v : ℕ) : ℝ :=
  1 / 2 ^ Nat.log 2 v

/-- `d_A(b, c)`: the `omega`-weight of the two odd prefixes before the
first common odd vertex. -/
noncomputable def pairDist (A b c : ℕ) : ℝ :=
  (((oddPath A b).takeWhile (fun v => decide (v ∉ oddPath A c))).map omega).sum +
    (((oddPath A c).takeWhile (fun v => decide (v ∉ oddPath A b))).map omega).sum

open Classical in
/-- `Z(A)`: the sum of `d_A` over ordered same-exit pairs. -/
noncomputable def Z (A : ℕ) : ℝ :=
  ∑ p ∈ ((Surv A) ×ˢ (Surv A)).filter
      (fun p => p.1 ≠ p.2 ∧ piA A p.1 = piA A p.2), pairDist A p.1 p.2

open Classical in
/-- `h(v)`: the surviving endpoints reaching the odd vertex `v`. -/
noncomputable def hCount (A v : ℕ) : ℕ :=
  ((Surv A).filter (fun b => v ∈ oddPath A b)).card

open Classical in
/-- `g(v)`: the surviving endpoints with the upper label of `v`. -/
noncomputable def gCount (A v : ℕ) : ℕ :=
  ((Surv A).filter (fun b => piA A b = piA A v)).card

/-- The full claim: the exact cut identity, the comparison with `J - N_s`,
the integer-spacing inequality, and the consequence
`J <= (25/4) A (1+Z)^(2/3)`. -/
def statement : Prop :=
  ∀ A : ℕ, IsDyadic A →
    (Z A = 2 * ∑ v ∈ (Finset.range (2 * A)).filter (fun v => v % 2 = 1),
        omega v * (hCount A v : ℝ) * ((gCount A v : ℝ) - (hCount A v : ℝ)) ∧
      2 * ∑ v ∈ (Finset.range (2 * A)).filter (fun v => v % 2 = 1),
        omega v * (hCount A v : ℝ) * ((gCount A v : ℝ) - (hCount A v : ℝ)) ≤
        (Real.logb 2 (2 * (A : ℝ)) + 1) * ((JA A : ℝ) - ((Surv A).card : ℝ)) / 2) ∧
    (∀ η : ℝ, 0 < η → η ≤ 1 / 4 →
      (JA A : ℝ) ≤ (3 * (A : ℝ) / 4) * (1 + 4 * (A : ℝ) * η) * (1 + 2 * (A : ℝ) * η) +
        Z A / η) ∧
    (JA A : ℝ) ≤ (25 / 4) * (A : ℝ) * (1 + Z A) ^ ((2 : ℝ) / 3)

end Collatz.L5418
