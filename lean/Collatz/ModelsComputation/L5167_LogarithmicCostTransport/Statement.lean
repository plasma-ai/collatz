/-
Collatz/ModelsComputation/L5167_LogarithmicCostTransport/Statement.lean -- the
statement of claim L5167 (logarithmic-cost original-record transport).

Wiki claim: wiki/theory/models_computation/sparse_transport/L5167_logarithmic_cost_transport.
Statement field: Use the killed pushforward L, source a(j,v)=2^(-j)*v^(-2), and
labelled positive transport of L5157. Each label starts with record R0=2^j*v,
and actual Q steps leave its record unchanged. A reset z to p has
delta_z-delta_p=(I-L)k and new record Rnew=2^(p_j)*p_v. Permit two rule types
with fixed constants c,d>=0: A has a positive integer charge g>=||k||_1 and
9^g*Rnew^8<=8^g*Rold^8; B has Rnew<=(8/9)*Rold and
||k||_1<=c*ln(Rold)+d. Then every label makes finitely many resets. With
J=sum a ln R0<=4ln2+2 and J2=sum a(1+ln R0)^2<=66, the total weighted
correction is at most [8J+(c+d)J2]/ln(9/8). For w_N=sum_(t<N)L^t a and the
resulting positive distributions f_t, sup_N||w_N-sum_(t<N)f_t||_2 is at most
[16J+2(c+d)J2]/ln(9/8). All labels and unequal-time mergers are retained. This
bounds signed correction cost, not the surviving positive occupation.

Rendering notes:

* `L`, `a`, `w_N`, `||.||_1` and `||.||_2` are the L5150 vocabulary (`pushL`,
  `source`, `occupation N`, `l1norm`, `l2norm`), and `delta_z` is the L5155
  point mass `delta`. The labelled positive transport is the L5157 one: the
  configuration type `Cfg` (position, stored record), the actual `Q` step
  `stepCfg` (the position moves by `stepPos`, killed on landing at `o`, and the
  stored record is kept) and the plan shape (for every label and slot a finite
  list of resets, slot `0` applied initially and slot `t + 1` right after the
  actual `Q` step from time `t` to `t + 1`, the lists applied in order) are
  reused; the resets themselves are redefined here.
* The record of a state `(j, v)` is `record = 2^j v` in `ℕ` (the L5157
  `recordOf`, `H + 1`); `R0` is `record x` for the label `x`, and `Rnew` is
  `record p`. Each label starts at `(some x, record x)` (`initCfg`); a reset
  replaces the position by `p` and the stored record by `record p`
  (`applyReset`); `Rold` is the stored record at that moment.
* A reset is a `Reset`: source `z`, target `p`, an optional charge and the
  correction `k` itself. The charge `some g` is a rule of type A with charge
  `g`; the charge `none` is a rule of type B. The correction `k` is part of the
  reset so that the "total weighted correction" can be stated: it is
  `corrUpTo P x N`, the sum of `||k||_1` over all resets of the label `x` in
  slots `< N`, and the claim bounds `sum_x a(x) corrUpTo P x N` for every `N`
  (all resets of a label lie in finitely many slots, so this is the total).
* `admitted c d cfg r` says the label sits at the source `z` of `r` and, with
  `Rold = cfg.2` the stored record: `k` is summable (`ell1`) with
  `delta_z - delta_p = (I - L) k` pointwise; for type A, `1 <= g`,
  `||k||_1 <= g` and `9^g Rnew^8 <= 8^g Rold^8` in `ℕ`; for type B,
  `Rnew <= (8/9) Rold` in `ℝ` and `||k||_1 <= c ln Rold + d`. The constants are
  `c d : ℝ` with `0 <= c`, `0 <= d`. The rules need no separate collection
  `Rules`: every rule type in the statement is a pointwise condition on a
  reset at the stored record (for type B the bound itself depends on `Rold`),
  and `runValid` asks it of every reset of every list when applied.
* "Every label makes finitely many resets" is `∃ N, ∀ t >= N, P x t = []`.
* "The resulting positive distributions `f_t`" are `projSource P t` (the sum
  over all labels, at their unchanged weight `a(x)`, of the point mass at the
  position after slot `t`, so all labels and unequal-time mergers are
  retained); they are stated summable and nonnegative, so `l2norm` is
  meaningful; the bound holds for every `N`, including `N = 0`.
* `J` is `jMoment` and `J2` is `j2Moment`, `tsum`s over states, stated with
  their summability and the bounds `4 log 2 + 2` and `66` (`moments`); `ln` is
  `Real.log`. The remark that the bound concerns the signed correction cost and
  not the surviving positive occupation is not a mathematical clause.
-/
import Collatz.Core
import Mathlib
import Collatz.ModelsComputation.L5150_PositiveCoreReduction.Statement
import Collatz.ModelsComputation.L5155_ShiftedHeadTransport.Statement
import Collatz.ModelsComputation.L5157_RecordChargedTransport.Statement

namespace Collatz.L5167

open Collatz.L5150

/-- A reset `z to p` with its correction `k`; the charge `some g` is a rule of
type A with charge `g`, `none` a rule of type B. -/
structure Reset where
  src : State
  tgt : State
  charge : Option ℕ
  k : State → ℝ

/-- The record `2^j v` of a state `(j, v)`. -/
def record (x : State) : ℕ :=
  2 ^ x.1.1 * x.1.2

/-- The initial configuration of the label `x`: at `x` with record `2^j v`. -/
def initCfg (x : State) : L5157.Cfg :=
  (some x, record x)

/-- Applying a reset: the position becomes `p`, the record `2^(p_j) p_v`. -/
def applyReset (_ : L5157.Cfg) (r : Reset) : L5157.Cfg :=
  (some r.tgt, record r.tgt)

/-- The side conditions of a rule at the stored record `R`: type A has
`1 <= g`, `||k||_1 <= g` and `9^g Rnew^8 <= 8^g R^8`; type B has
`Rnew <= (8/9) R` and `||k||_1 <= c ln R + d`. -/
def ruleGuard (c d : ℝ) (R : ℕ) (r : Reset) : Prop :=
  match r.charge with
  | some g => 1 ≤ g ∧ l1norm r.k ≤ g ∧ 9 ^ g * record r.tgt ^ 8 ≤ 8 ^ g * R ^ 8
  | none => (record r.tgt : ℝ) ≤ 8 / 9 * R ∧ l1norm r.k ≤ c * Real.log R + d

/-- A reset is admitted: the label sits at its source, `k` is in ell1 with
`delta_z - delta_p = (I - L) k`, and the side conditions hold at the stored
record. -/
def admitted (c d : ℝ) (cfg : L5157.Cfg) (r : Reset) : Prop :=
  cfg.1 = some r.src ∧ Summable r.k ∧
    (∀ y, L5155.delta r.src.1 y - L5155.delta r.tgt.1 y = r.k y - pushL r.k y) ∧
    ruleGuard c d cfg.2 r

/-- Every reset of a list is admitted when applied, in order. -/
def listValid (c d : ℝ) : L5157.Cfg → List Reset → Prop
  | _, [] => True
  | cfg, r :: rs => admitted c d cfg r ∧ listValid c d (applyReset cfg r) rs

/-- A run: for each label and slot, the finite list of resets applied (slot
`0` initially, slot `t + 1` right after the actual `Q` step from `t` to
`t + 1`). -/
abbrev Plan : Type :=
  State → ℕ → List Reset

/-- The configuration of label `x` after the resets of slot `t`. -/
def postCfg (P : Plan) (x : State) : ℕ → L5157.Cfg
  | 0 => (P x 0).foldl applyReset (initCfg x)
  | t + 1 => (P x (t + 1)).foldl applyReset (L5157.stepCfg (postCfg P x t))

/-- The configuration of label `x` just before the resets of slot `t`. -/
def preCfg (P : Plan) (x : State) : ℕ → L5157.Cfg
  | 0 => initCfg x
  | t + 1 => L5157.stepCfg (postCfg P x t)

/-- Every list of resets of the run is admitted. -/
def runValid (c d : ℝ) (P : Plan) : Prop :=
  ∀ x t, listValid c d (preCfg P x t) (P x t)

/-- The total correction norm of the resets of label `x` in slots `< N`. -/
noncomputable def corrUpTo (P : Plan) (x : State) (N : ℕ) : ℝ :=
  ∑ t ∈ Finset.range N, ((P x t).map fun r => l1norm r.k).sum

/-- The distribution `f_t`: every label's weight `a(x)` placed at its
position after slot `t`. -/
noncomputable def projSource (P : Plan) (t : ℕ) (y : State) : ℝ :=
  ∑' x : State, source x * (if (postCfg P x t).1 = some y then 1 else 0)

/-- `J = sum_x a(x) ln R0`. -/
noncomputable def jMoment : ℝ :=
  ∑' x : State, source x * Real.log (record x)

/-- `J2 = sum_x a(x) (1 + ln R0)^2`. -/
noncomputable def j2Moment : ℝ :=
  ∑' x : State, source x * (1 + Real.log (record x)) ^ 2

/-- The moments are finite, `J <= 4 ln 2 + 2` and `J2 <= 66`. -/
def moments : Prop :=
  Summable (fun x : State => source x * Real.log (record x)) ∧ jMoment ≤ 4 * Real.log 2 + 2 ∧
    Summable (fun x : State => source x * (1 + Real.log (record x)) ^ 2) ∧ j2Moment ≤ 66

/-- For every pair of constants `c, d >= 0` and every admitted run: finitely
many resets per label, the total weighted correction bound, positivity of
`f_t`, and the occupation error bound. -/
def transport : Prop :=
  ∀ c d : ℝ, 0 ≤ c → 0 ≤ d → ∀ P : Plan, runValid c d P →
    (∀ x, ∃ N, ∀ t, N ≤ t → P x t = []) ∧
    (∀ N, Summable (fun x : State => source x * corrUpTo P x N) ∧
      ∑' x : State, source x * corrUpTo P x N ≤
        (8 * jMoment + (c + d) * j2Moment) / Real.log (9 / 8)) ∧
    (∀ t, Summable (projSource P t) ∧ 0 ≤ projSource P t) ∧
    ∀ N : ℕ,
      l2norm (occupation N source - ∑ t ∈ Finset.range N, projSource P t) ≤
        (16 * jMoment + 2 * (c + d) * j2Moment) / Real.log (9 / 8)

/-- The full claim: the moment bounds and the logarithmic-cost transport. -/
def statement : Prop :=
  moments ∧ transport

end Collatz.L5167
