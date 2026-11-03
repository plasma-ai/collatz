/-
Collatz/G2Divergence/L918_FixedResiduePolynomialRankObstruction/Statement.lean --
the statement of claim L918 (fixed-residue polynomial rank obstruction).

Wiki claim: wiki/theory/g2_divergence/L918_fixed_residue_polynomial_rank_obstruction.
Statement field: For the shortcut map T(x)=(3x+1)/2 at odd positive x and T(x)=x/2
at even positive x, fix integers k>=3, d>=1 and B>=2. There is no
map R from positive integers to N^d whose j-th coordinate is a real
polynomial P_(j,r)(x) selected by r=x modulo 2^k, and which strictly
decreases in lexicographic order on every nonhalting guarded step
x->T(x), meaning x>1 and v_2(x+1)<=B. The same nonexistence holds
if descent is required only for x beyond any fixed threshold.
The guard is a local step condition, not a restriction to orbits
whose entire futures obey the cap. [map: shortcut T; depth v_2(x+1)]

Rendering notes:

* `T` is the corpus shortcut map `collatzT`; `v_2(x+1)` is
  `padicValNat 2 (x + 1)`. The integers `k`, `d`, `B` are natural
  numbers with the stated lower bounds.
* `N^d` is `Fin d → ℕ`, and the lexicographic order is Mathlib's
  `Pi.Lex` order on `Lex (Fin d → ℕ)` (first differing coordinate,
  in the order of `Fin d`); "strictly decreases on the step x -> T(x)"
  is `toLex (R (T x)) < toLex (R x)`.
* The map `R` on positive integers is a function `ℕ → Fin d → ℕ`
  whose value at `0` is never read: the polynomial condition is
  imposed at every `x ≥ 1` and descent only at `x > 1`.
* The polynomials are `P : Fin d → ZMod (2 ^ k) → ℝ[X]`, the residue
  `r = x modulo 2^k` being the cast `(x : ZMod (2 ^ k))`; the
  condition reads `(R x j : ℝ) = (P j x).eval x` for every `x ≥ 1`
  and every coordinate `j`.
* A guarded nonhalting step is `1 < x ∧ padicValNat 2 (x + 1) ≤ B`,
  imposed on `x` alone (a local step condition, no condition on the
  future orbit). The threshold form quantifies over every `N : ℕ` and
  requires descent only at guarded steps with `N < x`. The first part
  is stated separately although it is the threshold form at `N = 0`.
-/
import Mathlib.Algebra.Polynomial.Eval.Defs
import Mathlib.Basic.Real.Basic
import Mathlib.Data.ZMod.Defs
import Mathlib.Order.PiLex
import Collatz.Core

namespace Collatz.L918

open Polynomial

/-- `R` is a fixed-residue polynomial rank: at every positive `x`, the
`j`-th coordinate of `R x` is the real polynomial `P j r` evaluated at
`x`, with `r = x` modulo `2^k`. -/
def IsResiduePolyRank (k d : ℕ) (R : ℕ → Fin d → ℕ)
    (P : Fin d → ZMod (2 ^ k) → ℝ[X]) : Prop :=
  ∀ x : ℕ, 1 ≤ x → ∀ j : Fin d, ((R x j : ℕ) : ℝ) = (P j (x : ZMod (2 ^ k))).eval (x : ℝ)

/-- A nonhalting step `x → T(x)` guarded by the depth cap `B`:
`x > 1` and `v_2(x+1) ≤ B`. -/
def IsGuardedStep (B x : ℕ) : Prop :=
  1 < x ∧ padicValNat 2 (x + 1) ≤ B

/-- `R` strictly decreases lexicographically on every guarded step
`x → T(x)` with `x` beyond the threshold `N`. -/
def DescendsBeyond (B N d : ℕ) (R : ℕ → Fin d → ℕ) : Prop :=
  ∀ x : ℕ, N < x → IsGuardedStep B x → toLex (R (collatzT x)) < toLex (R x)

/-- The full claim: no fixed-residue polynomial rank into `N^d`
descends on every guarded step, and none descends on every guarded
step beyond any fixed threshold. -/
def statement : Prop :=
  ∀ k d B : ℕ, 3 ≤ k → 1 ≤ d → 2 ≤ B →
    (¬ ∃ (R : ℕ → Fin d → ℕ) (P : Fin d → ZMod (2 ^ k) → ℝ[X]),
        IsResiduePolyRank k d R P ∧
        ∀ x : ℕ, IsGuardedStep B x → toLex (R (collatzT x)) < toLex (R x)) ∧
    ∀ N : ℕ, ¬ ∃ (R : ℕ → Fin d → ℕ) (P : Fin d → ZMod (2 ^ k) → ℝ[X]),
        IsResiduePolyRank k d R P ∧ DescendsBeyond B N d R

end Collatz.L918
