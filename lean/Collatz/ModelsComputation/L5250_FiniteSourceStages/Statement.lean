/-
Collatz/ModelsComputation/L5250_FiniteSourceStages/Statement.lean -- the
statement of claim L5250 (canonical-rank source normalization: summable
finite-stage corrections and the exact residual limit).

Wiki claim: wiki/theory/models_computation/source_elimination/L5250_finite_source_stages.
Statement field: Let Q, rho, a, L, and the increasing deterministic
catalogue N_K be as defined in the proof: A/B mergers, all incoming D
folds, the guarded two-burst merger, and at most K induced returns
ending at absorption or at rank at most (8/9) of the initial rank. With
b_0=a and b_K=N_K b_(K-1), every finite J has b_J>=0 and H_J in ell1
with a-b_J=(I-L)H_J. The original log-square moment is at most 66. The
sequence b_J converges in ell1 to b_infinity>=0, whose mass is exactly
the original a-mass of Q-nonterminating states. Consequently residual
extinction is equivalent to termination of every positive integer.

Rendering notes:

* `X`, `Q`, `L`, `a`, `A`, `B`, `D`, `R_*` are the L5150 and L5151
  objects: `State`, `burstSucc` (on pairs, `o = (1, 1)` a fixed point),
  `pushL`, `source`, `setA`, `setB`, `setD`, `rstar` (with its stopping
  rule `stopTime` and the reassignment `reassign`). The rank is
  `rho(j, v) = 2^j v` (`rank`), and the proof's `log` is the natural
  logarithm.
* A cochain is a function `State → ℝ`. `dirac y` is `delta_y` on `X`; it
  is `0` for `y = o`, which renders `delta_o = 0`. A local merger of a
  state `x` into `p` carries a cochain `h` with
  `delta_x - delta_p = (I - L) h`.
* The catalogue at stage `K` is the priority rule `stepMap K` with
  cochain `stepCochain K`, applied to a state `x` that is not `o`:
  first the A/B reassignment `reassign` (cochain `abCochain`: `delta_x`
  on `A` and at `(2, 1)`, `delta_x - delta_p` for `z = 3^(j-1) v = 7 mod
  8`, `delta_x - delta_p - L delta_p` otherwise, with `p` the
  reassigned state); else the incoming D fold when `v3(N) >= 2` for
  `N = 2^(j+1) v - 1` (`foldN`; target `foldPred = (J, N/3^J)`, cochain
  `-delta_p`); else the guarded two-burst merger when `x = (3, 1+32 z)`
  with `z != 1 mod 3` (`twoBurst`; target `pi(5 + 162 z)`, cochain
  `delta_x + L delta_x`); else the least depth `m` with `1 <= m <= K`
  such that `R_*^m x` is the absorber `o` or has rank at most `8/9` of
  the rank of `x` (`returnQualifies`, `returnDepth`); its target is
  `R_*^m x` and its cochain is the sum, over the `m` induced returns, of
  `delta_y` plus the A/B cochains of the reassignments after the `Q`
  step (`retCochain`). The `9 * rank p <= 8 * rank x` form of the
  `8/9` bound is used.
* "Apply rules until none applies": `normStop K x` is the least number
  of steps after which no rule applies (`moves K` fails; `sInf`, whose
  empty-set junk value is `0`; that the set is nonempty, and that the
  rank contracts at every step, is proved in Proof.lean); `normMap K x`
  is the end state, `normCochain K x` the sum of the step cochains.
* `N_K b` is `normPush K b`, the pushforward of `b` along `normMap K`
  with the mass of absorbed states dropped (`o` is not a state). The
  stage cochain is `stageH`: the `b`-weighted sum of the `normCochain`s,
  a `tsum` over states. `bSeq J` is `b_J` (index shift: `bSeq (J+1)` is
  `N_(J+1) (bSeq J)`) and `HSeq J = H_J` is the sum of the first `J`
  stage cochains.
* "In ell1" is `Summable`; `b_J >= 0` is pointwise. `bSeq J` summable
  is stated as well, since convergence in `ell1` presupposes it.
  `||g||_1` is `l1norm g`.
* The log-square moment is `∑ a(x) (1 + log rho(x))^2` and the part
  `logSquareMoment` states its summability and the bound `66`.
* "Converges in ell1 to b_infinity >= 0" is `l1norm (b_J - b_infinity)
  → 0`; the mass of `b_infinity` is its `tsum`. "Q-nonterminating" is
  `¬ Terminates`, `Terminates y` meaning `Q^n y = o` for some `n`; the
  mass identity is the equation of `tsum`s.
* "Residual extinction" is `b_infinity = 0`, and "termination of every
  positive integer" is the corpus's `CollatzConjectureT`: every positive
  integer's `collatzT`-orbit contains `1`. The equivalence is the last
  conjunct, for the limit `b_infinity` named in the preceding ones (the
  limit is unique, being an `ell1` limit).
* The increase of the catalogue with `K` is not a separate conjunct: it
  is the definition of `returnQualifies` (depth `≤ K`).
-/
import Collatz.Core
import Collatz.ModelsComputation.L5151_CoreReturnClock.Statement
import Mathlib

namespace Collatz.L5250

open Collatz.L5150 Collatz.L5151

/-- The rank `rho(j, v) = 2^j v`, the smallest integer of the fiber plus
one. -/
def rank (y : ℕ × ℕ) : ℕ :=
  2 ^ y.1 * y.2

/-- `delta_y` as a function on `X`: `1` at the state `y` and `0`
elsewhere, so `delta_o = 0`. -/
noncomputable def dirac (y : ℕ × ℕ) (z : State) : ℝ :=
  if z.1 = y then 1 else 0

/-- The cochain of one A/B reassignment of `y` (the literal mergers of
L5150): `delta_y` on `A` and at `(2, 1)`; `delta_y - delta_p` for
`3^(j-1) v = 7 mod 8`; `delta_y - delta_p - L delta_p` otherwise. -/
noncomputable def abCochain (y : ℕ × ℕ) : State → ℝ :=
  if y.1 = 1 ∨ y = (2, 1) then dirac y
  else if 3 ^ (y.1 - 1) * y.2 % 8 = 7 then dirac y - dirac (reassign y)
  else dirac y - dirac (reassign y) - pushL (dirac (reassign y))

/-- The cochain of one induced return `R_*` from `x`: `delta_x` plus the
A/B cochains of the reassignments after the `Q` step. -/
noncomputable def retCochain (x : ℕ × ℕ) : State → ℝ :=
  dirac x + ∑ k ∈ Finset.range (stopTime (burstSucc x)),
    abCochain (reassign^[k] (burstSucc x))

/-- `m` induced returns from `x` end at absorption or at rank at most
`8/9` of the rank of `x`, with `1 ≤ m ≤ K`. -/
def returnQualifies (K : ℕ) (x : ℕ × ℕ) (m : ℕ) : Prop :=
  1 ≤ m ∧ m ≤ K ∧ (rstar^[m] x = (1, 1) ∨ 9 * rank (rstar^[m] x) ≤ 8 * rank x)

/-- The least qualifying return depth. -/
noncomputable def returnDepth (K : ℕ) (x : ℕ × ℕ) : ℕ :=
  sInf {m | returnQualifies K x m}

/-- The cochain of the composite of `returnDepth K x` returns. -/
noncomputable def returnCochain (K : ℕ) (x : ℕ × ℕ) : State → ℝ :=
  ∑ i ∈ Finset.range (returnDepth K x), retCochain (rstar^[i] x)

/-- `N = 2^(j+1) v - 1` of the incoming D fold at `x = (j, v)`. -/
def foldN (x : ℕ × ℕ) : ℕ :=
  2 ^ (x.1 + 1) * x.2 - 1

/-- The D predecessor `(J, N / 3^J)` with `J = v3(N)`. -/
def foldPred (x : ℕ × ℕ) : ℕ × ℕ :=
  (padicValNat 3 (foldN x), foldN x / 3 ^ padicValNat 3 (foldN x))

/-- The guard of the two-burst merger: `x = (3, 1 + 32 z)` with
`z != 1 mod 3`. -/
def twoBurst (x : ℕ × ℕ) : Prop :=
  x.1 = 3 ∧ ∃ z : ℕ, x.2 = 1 + 32 * z ∧ z % 3 ≠ 1

/-- The endpoint `pi(5 + 162 z)` of the two-burst merger. -/
def twoBurstEnd (x : ℕ × ℕ) : ℕ × ℕ :=
  burstAddr (5 + 162 * ((x.2 - 1) / 32))

/-- Some rule of the stage-`K` catalogue applies to `x`. -/
def moves (K : ℕ) (x : ℕ × ℕ) : Prop :=
  x ≠ (1, 1) ∧ (x ∈ coreE ∨ 2 ≤ padicValNat 3 (foldN x) ∨ twoBurst x ∨
    ∃ m, returnQualifies K x m)

open Classical in
/-- The target of the first applicable rule: A/B, then an incoming D
fold, then the two-burst merger, then the least qualifying return
depth. -/
noncomputable def stepMap (K : ℕ) (x : ℕ × ℕ) : ℕ × ℕ :=
  if x ∈ coreE then reassign x
  else if 2 ≤ padicValNat 3 (foldN x) then foldPred x
  else if twoBurst x then twoBurstEnd x
  else rstar^[returnDepth K x] x

open Classical in
/-- The cochain of the first applicable rule. -/
noncomputable def stepCochain (K : ℕ) (x : ℕ × ℕ) : State → ℝ :=
  if x ∈ coreE then abCochain x
  else if 2 ≤ padicValNat 3 (foldN x) then -dirac (foldPred x)
  else if twoBurst x then dirac x + pushL (dirac x)
  else returnCochain K x

/-- The number of rule applications until none applies. -/
noncomputable def normStop (K : ℕ) (x : ℕ × ℕ) : ℕ :=
  sInf {n | ¬ moves K ((stepMap K)^[n] x)}

/-- The normal form of `x` at stage `K`. -/
noncomputable def normMap (K : ℕ) (x : ℕ × ℕ) : ℕ × ℕ :=
  (stepMap K)^[normStop K x] x

/-- The total cochain of the normalization of `x`. -/
noncomputable def normCochain (K : ℕ) (x : ℕ × ℕ) : State → ℝ :=
  ∑ i ∈ Finset.range (normStop K x), stepCochain K ((stepMap K)^[i] x)

/-- `N_K b`: the pushforward of `b` along the stage-`K` normal form,
absorbed mass dropped. -/
noncomputable def normPush (K : ℕ) (b : State → ℝ) (y : State) : ℝ :=
  ∑' x : State, if normMap K x.1 = y.1 then b x else 0

/-- The `b`-weighted sum of the normalization cochains of stage `K`. -/
noncomputable def normLift (K : ℕ) (b : State → ℝ) (z : State) : ℝ :=
  ∑' x : State, b x * normCochain K x.1 z

/-- `b_J`: `b_0 = a` and `b_(J+1) = N_(J+1) b_J`. -/
noncomputable def bSeq : ℕ → State → ℝ
  | 0 => source
  | J + 1 => normPush (J + 1) (bSeq J)

/-- The cochain of stage `J + 1`, applied to `b_J`. -/
noncomputable def stageH (J : ℕ) : State → ℝ :=
  normLift (J + 1) (bSeq J)

/-- `H_J`: the sum of the first `J` stage cochains. -/
noncomputable def HSeq (J : ℕ) : State → ℝ :=
  ∑ K ∈ Finset.range J, stageH K

/-- `Q`-termination of `y`: `Q^n y = o` for some `n`. -/
def Terminates (y : ℕ × ℕ) : Prop :=
  ∃ n : ℕ, burstSucc^[n] y = (1, 1)

/-- The log-square weight `(1 + log rho(x))^2`. -/
noncomputable def logSq (x : State) : ℝ :=
  (1 + Real.log (rank x.1)) ^ 2

/-- Every finite `J` has `b_J >= 0` and `H_J` in ell1 with
`a - b_J = (I - L) H_J`. -/
def finiteStages : Prop :=
  ∀ J : ℕ, (∀ x, 0 ≤ bSeq J x) ∧ Summable (bSeq J) ∧ Summable (HSeq J) ∧
    ∀ x, source x - bSeq J x = HSeq J x - pushL (HSeq J) x

/-- The original log-square moment is at most `66`. -/
def logSquareMoment : Prop :=
  Summable (fun x => source x * logSq x) ∧ ∑' x, source x * logSq x ≤ 66

/-- `b_J` converges in ell1 to `b_infinity >= 0` whose mass is the
original `a`-mass of the `Q`-nonterminating states, and residual
extinction is equivalent to termination of every positive integer. -/
def residualLimit : Prop :=
  ∃ binf : State → ℝ, (∀ x, 0 ≤ binf x) ∧ Summable binf ∧
    Filter.Tendsto (fun J => l1norm (fun x => bSeq J x - binf x)) Filter.atTop (nhds 0) ∧
    ∑' x, binf x = ∑' y : State, {y : State | ¬ Terminates y.1}.indicator source y ∧
    (binf = 0 ↔ CollatzConjectureT)

/-- The full claim. -/
def statement : Prop :=
  finiteStages ∧ logSquareMoment ∧ residualLimit

end Collatz.L5250
