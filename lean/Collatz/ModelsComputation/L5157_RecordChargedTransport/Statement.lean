/-
Collatz/ModelsComputation/L5157_RecordChargedTransport/Statement.lean -- the
statement of claim L5157 (summable corrections from per-source height
records).

Wiki claim: wiki/theory/models_computation/sparse_transport/L5157_record_charged_transport.
Statement field: Use X,Q,L,a,D from L5150 and H(j,v)=2^j v-1. Follow actual
killed Q time with each original source label and its unchanged weight. At
each label initialize R=H(x)+1. Allow any finite or countable collection of
reset rules z to p in X having delta_z-delta_p=(I-L)k, ||k||_1<=8c, and
positive integer charge c, provided the reset is admitted only when
H(p)+1<=(8/9)^c R; then replace R by H(p)+1. Keep records separate when labels
coalesce. Each label has total charge at most log(H(x)+1)/log(9/8). For the
resulting positive projected sources f_t, with finitely many admitted resets
per label initially and after each actual Q step, allowing countably many
labels to reset, sup_N ||sum_(t<N)L^t a-sum_(t<N)f_t||_2<=16
J(a)/log(9/8)<=16(4 log 2+2)/log(9/8), where J(a)=sum_x a(x)log(H(x)+1). The W
rule of L5155 with charge one, the excursion rule of L5156 with charge d, and
the literal (OOE)^k rule with charge k all satisfy the correction hypotheses,
and each has H(p)+1<(8/9)^c(H(z)+1) at its source z, with c its charge, so its
guard holds whenever the label's stored record is at least H(z)+1; at an
evolved state the guard is checked against the stored record. The bound
includes every source, valuation tail, and unequal-time merger, but makes no
sublinear-energy assertion about sum f_t.

Rendering notes:

* `X`, `Q`, `L`, `a`, `D`, `w_N`, `||.||_1` and `||.||_2` are the L5150
  vocabulary: the subtype `State`, `burstSucc`, `pushL`, `source`, `setD`,
  `occupation`, `l1norm` and `l2norm`; `sum_(t<N) L^t a` is
  `occupation N source`. `H(j,v)=2^j v-1` is the L5155 `shiftH`, and
  `H(x)+1` for a state `x` is `recordOf x` (a natural number `2^j v >= 2`).
  `delta_z` is the L5155 point mass `delta` at the pair of a state.
* A reset rule `z to p` with charge `c` is a `ResetRule` (`src`, `tgt`,
  `charge`). The collection is any `Rules : Set ResetRule`; the type of rules
  is countable, so "finite or countable" is no restriction and no
  countability hypothesis is stated. The correction hypotheses are
  `correctionHyp`: `1 <= c` and a vector `k` in ell1 (`Summable`) with
  `delta_z - delta_p = (I - L) k` pointwise (`(I-L)k = k - pushL k`) and
  `||k||_1 <= 8c`.
* The dynamics of a label is a configuration `Cfg = (position, record)`; the
  position is `none` once the label is killed (an actual `Q` step lands on
  `o` or on no state, so no mass is carried: this is the killing in `pushL`).
  An actual `Q` step moves the position by `stepPos` and keeps the stored
  record. A reset replaces the position by `p` and the record by `H(p)+1`;
  it is admitted when the rule is in `Rules`, the position is its source `z`
  and the guard `H(p)+1 <= (8/9)^c R` holds against the stored record `R`
  (`guardOK`, in `ℝ`).
* "Each label is followed separately": the label is the original state `x`;
  its weight is always `source x`; labels that coalesce keep separate
  configurations, indexed by the original state.
* A run is a `Plan`: for each label `x` and slot `t` a finite list of rules.
  Slot `0` holds the resets applied to the initial configuration, and slot
  `t + 1` the resets applied right after the actual `Q` step from time `t` to
  `t + 1`; the lists are applied in order. This is "finitely many admitted
  resets per label initially and after each actual Q step", with any rule
  selection, in particular with any deterministic order. `runValid` says every
  rule of every list is admitted when applied (in `Rules`, at its source, with
  its guard against the stored record at that moment).
* `f_t` is `projSource P t`: the sum over all labels `x` still alive after
  slot `t` of their weight, placed at the label's position
  (`projSource P t y = ∑' x, source x * [position = y]`).
* "total charge at most log(H(x)+1)/log(9/8)" is `chargeUpTo`: the sum of
  the charges of all rules applied to label `x` in slots `< N`, bounded for
  every `N`, hence at any time.
* `J(a)` is `jMoment`, a `tsum` over states, together with the `Summable`
  of its terms (`momentBound`); `||.||_2` of the difference is the corpus
  `l2norm`; to keep that norm meaningful each `f_t` is also stated to be
  summable (ell1) and nonnegative. The bound `sup_N` is stated for every
  `N : ℕ`, including `N = 0`.
* "log" is `Real.log`. The chain `<= 16 J(a)/log(9/8) <= 16(4 log 2+2)/log(9/8)`
  is `recordTransport` and `momentBound`.
* The three rule families are the parts `wFamily`, `excursionFamily` and
  `ooeFamily`. The W rule is `P` on `E_W` of L5155 with charge one; the
  excursion rule is `P` of L5156 on `inDom` with charge `d = v3(t-2)`; the
  literal `(OOE)^k` rule is built here: for `x` in `D`, `t = H(x)+1` and
  `k >= 1` with `9^k | t+4`, `q = (t+4)/9^k`, `y = 8^k q - 5` (`ooeSeed`),
  `p = pi(y)`. Each part asserts a state `p` of `D` and the three
  properties `ruleHyps`: the correction hypotheses with the family's
  charge, `H(p)+1 < (8/9)^c (H(z)+1)`, and the guard against every record
  `R >= H(z)+1`. For `(OOE)^k` it also asserts that the word `OOE` repeated
  `k` times is literal from `y` to `H(x)` (`ooeLiteralPow`; `O(n)=(3n+1)/2` on
  odd `n`, `E(n)=n/2` on even `n`, each letter with the indicated parity),
  and that `Q^k p = x`.
* The prose sentence "at an evolved state the guard is checked against the
  stored record" is the definition of `guardOK` applied to the current
  configuration's record in `applyValid`; the remark that the bound makes no
  sublinear-energy assertion is not a mathematical clause.
-/
import Collatz.Core
import Mathlib
import Collatz.ModelsComputation.L5150_PositiveCoreReduction.Statement
import Collatz.ModelsComputation.L5155_ShiftedHeadTransport.Statement
import Collatz.ModelsComputation.L5156_ExcursionHeadFamily.Statement

namespace Collatz.L5157

open Collatz.L5150

/-- A reset rule `z to p` with positive integer charge `c`. -/
structure ResetRule where
  src : State
  tgt : State
  charge : ℕ

/-- `H(x) + 1 = 2^j v` for a state `x = (j, v)`: the initial record. -/
def recordOf (x : State) : ℕ :=
  L5155.shiftH x.1.1 x.1.2 + 1

/-- The correction hypotheses: `c >= 1` and `delta_z - delta_p = (I - L) k`
with `k` in ell1 and `||k||_1 <= 8c`. -/
def correctionHyp (r : ResetRule) : Prop :=
  1 ≤ r.charge ∧ ∃ k : State → ℝ, Summable k ∧
    (∀ y, L5155.delta r.src.1 y - L5155.delta r.tgt.1 y = k y - pushL k y) ∧
    l1norm k ≤ 8 * r.charge

/-- The guard `H(p) + 1 <= (8/9)^c R` against the stored record `R`. -/
def guardOK (r : ResetRule) (R : ℕ) : Prop :=
  (recordOf r.tgt : ℝ) ≤ (8 / 9 : ℝ) ^ r.charge * R

/-- A configuration of a label: its position (`none` once killed) and its
stored record. -/
abbrev Cfg : Type :=
  Option State × ℕ

/-- One actual `Q` step of a position: killed when `Q` does not land on a
state (that is, on `o`). -/
def stepPos (o : Option State) : Option State :=
  o.bind fun z =>
    if h : 1 ≤ (burstSucc z.1).1 ∧ 1 ≤ (burstSucc z.1).2 ∧
        Nat.Coprime (burstSucc z.1).2 6 ∧ burstSucc z.1 ≠ (1, 1) then
      some ⟨burstSucc z.1, h⟩
    else none

/-- An actual `Q` step: the position moves, the stored record is kept. -/
def stepCfg (c : Cfg) : Cfg :=
  (stepPos c.1, c.2)

/-- Applying a reset: the position becomes `p`, the record `H(p) + 1`. -/
def applyRule (_ : Cfg) (r : ResetRule) : Cfg :=
  (some r.tgt, recordOf r.tgt)

/-- A reset is admitted: its rule is in the collection, the label sits at its
source and the guard holds against the stored record. -/
def applyValid (Rules : Set ResetRule) (c : Cfg) (r : ResetRule) : Prop :=
  r ∈ Rules ∧ c.1 = some r.src ∧ guardOK r c.2

/-- Every reset of a list is admitted when applied, in order. -/
def listValid (Rules : Set ResetRule) : Cfg → List ResetRule → Prop
  | _, [] => True
  | c, r :: rs => applyValid Rules c r ∧ listValid Rules (applyRule c r) rs

/-- A run: for each label and slot, the finite list of resets applied (slot
`0` initially, slot `t + 1` right after the actual `Q` step from `t` to
`t + 1`). -/
abbrev Plan : Type :=
  State → ℕ → List ResetRule

/-- The initial configuration of the label `x`: at `x` with record `H(x) + 1`. -/
def initCfg (x : State) : Cfg :=
  (some x, recordOf x)

/-- The configuration of label `x` after the resets of slot `t`. -/
def postCfg (P : Plan) (x : State) : ℕ → Cfg
  | 0 => (P x 0).foldl applyRule (initCfg x)
  | t + 1 => (P x (t + 1)).foldl applyRule (stepCfg (postCfg P x t))

/-- The configuration of label `x` just before the resets of slot `t`. -/
def preCfg (P : Plan) (x : State) : ℕ → Cfg
  | 0 => initCfg x
  | t + 1 => stepCfg (postCfg P x t)

/-- Every list of resets of the run is admitted. -/
def runValid (Rules : Set ResetRule) (P : Plan) : Prop :=
  ∀ x t, listValid Rules (preCfg P x t) (P x t)

/-- The total charge of the resets of label `x` in slots `< N`. -/
def chargeUpTo (P : Plan) (x : State) (N : ℕ) : ℕ :=
  ∑ t ∈ Finset.range N, ((P x t).map ResetRule.charge).sum

/-- The projected source `f_t`: every label's weight `a(x)` placed at its
position after slot `t`. -/
noncomputable def projSource (P : Plan) (t : ℕ) (y : State) : ℝ :=
  ∑' x : State, source x * (if (postCfg P x t).1 = some y then 1 else 0)

/-- `J(a) = sum_x a(x) log(H(x) + 1)`. -/
noncomputable def jMoment : ℝ :=
  ∑' x : State, source x * Real.log (recordOf x)

/-- For every collection of rules with the correction hypotheses and every
admitted run: the charge budget, positivity of `f_t`, and the occupation
error bound. -/
def recordTransport : Prop :=
  ∀ (Rules : Set ResetRule) (P : Plan), (∀ r ∈ Rules, correctionHyp r) → runValid Rules P →
    (∀ x N, (chargeUpTo P x N : ℝ) ≤ Real.log (recordOf x) / Real.log (9 / 8)) ∧
    (∀ t, Summable (projSource P t) ∧ 0 ≤ projSource P t) ∧
    ∀ N : ℕ,
      l2norm (occupation N source - ∑ t ∈ Finset.range N, projSource P t) ≤
        16 * jMoment / Real.log (9 / 8)

/-- The source moment is finite and `J(a) <= 4 log 2 + 2`, so
`16 J(a)/log(9/8) <= 16 (4 log 2 + 2)/log(9/8)`. -/
def momentBound : Prop :=
  Summable (fun x : State => source x * Real.log (recordOf x)) ∧
    jMoment ≤ 4 * Real.log 2 + 2 ∧
    16 * jMoment / Real.log (9 / 8) ≤ 16 * (4 * Real.log 2 + 2) / Real.log (9 / 8)

/-- `H(p)+1 < (8/9)^c (H(z)+1)` at the source `z` of the rule. -/
def heightContraction (r : ResetRule) : Prop :=
  (recordOf r.tgt : ℝ) < (8 / 9 : ℝ) ^ r.charge * (recordOf r.src : ℝ)

/-- The guard holds whenever the stored record is at least `H(z)+1`. -/
def guardAtRecord (r : ResetRule) : Prop :=
  ∀ R : ℕ, recordOf r.src ≤ R → guardOK r R

/-- The correction hypotheses, the height contraction and the guard. -/
def ruleHyps (r : ResetRule) : Prop :=
  correctionHyp r ∧ heightContraction r ∧ guardAtRecord r

/-- The W rule of L5155 with charge one. -/
def wFamily : Prop :=
  ∀ x ∈ L5155.domEW, ∃ y : State, y ∈ setD ∧ y.1 = L5155.headP x ∧ ruleHyps ⟨x, y, 1⟩

/-- The excursion rule of L5156 with charge `d`. -/
def excursionFamily : Prop :=
  ∀ x : State, L5156.inDom x → ∃ y : State, y ∈ setD ∧ y.1 = L5156.headMap x.1 ∧
    ruleHyps ⟨x, y, L5156.depth x.1⟩

/-- The letter `O(n) = (3n + 1)/2`. -/
def oStep (n : ℕ) : ℕ :=
  (3 * n + 1) / 2

/-- The letter `E(n) = n/2`. -/
def eStep (n : ℕ) : ℕ :=
  n / 2

/-- The word `OOE` is literal from `y` and ends at `z`: `O` on odd, `O` on
odd, `E` on even. -/
def ooeLiteral (y z : ℕ) : Prop :=
  y % 2 = 1 ∧ oStep y % 2 = 1 ∧ oStep (oStep y) % 2 = 0 ∧ eStep (oStep (oStep y)) = z

/-- The word `(OOE)^k` is literal from `y` and ends at `z`. -/
def ooeLiteralPow : ℕ → ℕ → ℕ → Prop
  | 0, y, z => y = z
  | k + 1, y, z => ∃ w, ooeLiteral y w ∧ ooeLiteralPow k w z

/-- `y = 8^k q - 5` with `q = (t + 4)/9^k` and `t = H(x) + 1`. -/
def ooeSeed (x : State) (k : ℕ) : ℕ :=
  8 ^ k * ((recordOf x + 4) / 9 ^ k) - 5

/-- The literal `(OOE)^k` rule with charge `k`. -/
def ooeFamily : Prop :=
  ∀ x : State, x ∈ setD → ∀ k : ℕ, 1 ≤ k → 9 ^ k ∣ recordOf x + 4 →
    ∃ p : State, p ∈ setD ∧ p.1 = burstAddr (ooeSeed x k) ∧
      ooeLiteralPow k (ooeSeed x k) (L5155.shiftH x.1.1 x.1.2) ∧
      burstSucc^[k] p.1 = x.1 ∧ ruleHyps ⟨x, p, k⟩

/-- The full claim: the record-charged transport bound for every admissible
collection of rules and run, the source moment bound, and the three rule
families. -/
def statement : Prop :=
  recordTransport ∧ momentBound ∧ wFamily ∧ excursionFamily ∧ ooeFamily

end Collatz.L5157
