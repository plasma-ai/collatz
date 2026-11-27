/-
Collatz/ModelsComputation/L5162_PaidExcursionExtension/Statement.lean -- the
statement of claim L5162 (full excursions with an eighth-power record budget).

Wiki claim: wiki/theory/models_computation/sparse_transport/L5162_paid_excursion_extension.
Statement field: Use the core D, quotient Q and killed pushforward L of L5150,
and H(j,v)=2^j*v-1. For x in D put t=H(x)+1, d=v3(t-2)>=1, u=(t-2)/3^d,
s=v3(2+4^d*u)>=0, P=(s+1,(1+2^(2d-1)*u)/3^s) and rho=2^(2d+s)/3^(d+s). Then
Q^d(P)=x, and H(P)+1=rho*t+2*(2/3)^s*(1-(4/3)^d)<rho*t. If s>=1, P is core and
the correction k=-sum_(i<d)L^i delta_P has norm d. The map x to P is injective
with the reconstruction in the proof, and every prescribed d,s>=1 occurs for
infinitely many sources (r,1). If 2^(13d+8s)<=3^(6d+8s), in particular if
4s>=3d, then 9^d*(H(P)+1)^8<8^d*t^8. More generally, keep every original label
and weight, follow actual killed Q between resets z to p satisfying
delta_z-delta_p=(I-L)k, assign a positive integer charge g with ||k||_1<=g, and
admit a reset only when 9^g*R_new^8<=8^g*R_old^8 for R_new=H(p)+1. This
transport has total weighted correction at most 8J(a)/log(9/8) and uniform
occupation error at most 16J(a)/log(9/8), where
J(a)=sum_x a(x)*log(H(x)+1)<=4log(2)+2 for a(j,v)=2^(-j)*v^(-2). Each record
starts at the original H(x)+1 and does not increase between resets. Multiplying
L5157 charges by eight permits the old rules and this family in one transport.

Rendering notes:

* The vocabulary of L5150 (`State`, `burstSucc`, `pushL`, `setD`, `l1norm`,
  `l2norm`, `occupation`, `source`), L5156 (`headVal`, `tVal`, `depth`, `uVal`,
  `sVal`, `headMap`, `kVec`, `delta`, `preN`, `preE`, `preU`, `preT`, `recover`;
  these are defined on pairs of naturals and do not use the hypothesis
  `s >= d` of L5156) and L5157 (`ResetRule`, `Plan`, the configurations
  `preCfg`, `postCfg`, `recordOf`, `chargeUpTo`, `projSource`, `jMoment`) is
  reused unchanged. `H(P)+1` is `headVal (headMap x) + 1`, `t` is `tVal x`,
  `d` is `depth x`, `s` is `sVal x`, `P` is `headMap x`; the exactness of
  the division defining `P` is stated as the divisibility `3^s | 1 + 2^(2d-1) u`.
* The phrase "d=v3(t-2)>=1" is a restriction of the domain, not a fact about
  every core state: `inDom x` says `x` is a state of `D` with `1 <= depth x`.
  Unlike L5156 there is no condition `s >= d`; `s >= 0` is arbitrary. All
  parts about `x` quantify over `inDom` states.
* `Q^d(P)=x` is `burstSucc^[d] (headMap x) = x`; `P` is the pair of a state
  for every `s >= 0` (`formula`); `P` lies in `D` exactly when `s >= 1`
  (the part `coreCorrection` asserts it under `s >= 1`). `rho` is the real
  number `2^(2d+s)/3^(d+s)`, and the displayed identity and strict
  inequality are read in `ℝ`.
* The correction `k = -sum_(i<d) L^i delta_P` is `kVec x`. The identity
  `delta_x - delta_P = (I - L) k` is the pointwise identity
  `delta_x z - delta_P z = k z - (L k) z` and `||k||_1 = d` is
  `l1norm (kVec x) = d`; both are asserted for `s >= 1`, as the card says.
* "Injective with the reconstruction in the proof" is three parts:
  `injective` on `inDom` (for every `s >= 0`); `reconstruction`, the forward
  formulas `v2(N)=2d` and `recover P = x` for `N = 3^(h-1) w - 1`,
  `P = (h, w)`, `u = N/2^(2d-1)`, `t = 2 + 3^d u`; and the converse
  `preimage`, `preimageIs`: for a state `p = (h, w)` a preimage exists exactly
  when `v2(N)` is positive even, `N` is a ternary unit when `h = 1` (it is
  automatic for `h >= 2`), and the recovered pair `(v2(t), t/2^v2(t))` is a
  state of `D`; and then the recovered state is in `inDom` and mapped to `p`.
  There is no condition `d <= h-1`.
* "Every prescribed `d, s >= 1` occurs for infinitely many sources `(r,1)`" is
  `sparse`: the set of `r` for which `(r,1)` is a state of `D` with
  `depth = d` and `sVal = s` is infinite.
* The guard inequality is `guardInequality`: in `ℕ`, for every `inDom` state
  with `2^(13d+8s) <= 3^(6d+8s)`; and `four_s` is the clause "in particular if
  `4s >= 3d`" for all naturals `d, s`.
* The transport is the L5157 transport with a different charge scale. A reset
  rule is an L5157 `ResetRule` (source, target, charge `g`). `corrHyp` is
  `g >= 1` and a summable `k` with `delta_z - delta_p = (I - L) k` and
  `||k||_1 <= g`. A configuration is an L5157 `Cfg` (position, stored record);
  an actual `Q` step moves the position and keeps the record; a reset moves to
  `p` and replaces the record by `H(p)+1`. The guard is `guardOK`:
  `9^g R_new^8 <= 8^g R_old^8` in `ℕ`, with `R_new = H(p)+1 = recordOf p` and
  `R_old` the stored record. A run is an L5157 `Plan` (for every label and
  slot a finite list of rules, slot `0` initially and slot `t+1` after the
  step from `t` to `t+1`), `runValid` says every rule of every list is
  admitted when applied. The collection of rules is any `Set ResetRule` (a
  countable set, since the type is countable).
* "Total weighted correction" is `sum_x a(x) * (total charge of x up to N)`,
  stated summable with the bound `8 J/log(9/8)` for every `N`: the charge of a
  label bounds the norms of its corrections, `||k||_1 <= g`. The same total
  charge of each label is at most `8 log(H(x)+1)/log(9/8)`.
* "Uniform occupation error" is the L5157 form: `||occupation N a - sum_(t<N) f_t||_2`
  for every `N`, where `f_t` is `projSource P t`, each summable and
  nonnegative.
* "Each record starts at the original H(x)+1 and does not increase between
  resets": the stored record of a label before slot `0` is `recordOf x`, and
  the stored record after the resets of a slot is at most the record before
  them, which is the record after the previous slot (an actual `Q` step keeps
  the record); hence by induction it is at most `recordOf x` at all times.
* `J(a)` is `jMoment`; `jBound` asserts its summability and `J(a) <= 4 log 2 + 2`.
* "Multiplying L5157 charges by eight permits the old rules and this family
  in one transport": `scaledOld` says an L5157 rule satisfying its correction
  hypotheses (`||k||_1 <= 8c`), with charge `c`, becomes a rule of charge `8c`
  that satisfies `corrHyp`, and its new guard at every stored record is
  equivalent to the old guard; `excursionRule` says the excursion rule of
  this card (`x` to `P`, charge `d`, for `s >= 1` and
  `2^(13d+8s) <= 3^(6d+8s)`) satisfies `corrHyp` and its guard at every
  stored record at least `t`. Since the transport quantifies over every set
  of rules satisfying `corrHyp`, the old rules (rescaled) and this family
  together form one such set.
-/
import Mathlib
import Collatz.Core
import Collatz.ModelsComputation.L5150_PositiveCoreReduction.Statement
import Collatz.ModelsComputation.L5155_ShiftedHeadTransport.Statement
import Collatz.ModelsComputation.L5156_ExcursionHeadFamily.Statement
import Collatz.ModelsComputation.L5157_RecordChargedTransport.Statement

namespace Collatz.L5162

open Collatz.L5150 Collatz.L5156

/-- The domain: a state of `D` with `d = v3(t-2) >= 1`. -/
def inDom (x : State) : Prop :=
  x ∈ setD ∧ 1 ≤ depth x.1

/-- `rho = 2^(2d+s)/3^(d+s)`. -/
noncomputable def rho (x : ℕ × ℕ) : ℝ :=
  (2 : ℝ) ^ (2 * depth x + sVal x) / 3 ^ (depth x + sVal x)

/-- The excursion formula: `P` is a state, `3^s` divides the numerator,
`Q^d P = x`, and `H(P)+1 = rho t + 2 (2/3)^s (1 - (4/3)^d) < rho t`. -/
def formula : Prop :=
  ∀ x : State, inDom x →
    (∃ y : State, y.1 = headMap x.1) ∧
    3 ^ sVal x.1 ∣ 1 + 2 ^ (2 * depth x.1 - 1) * uVal x.1 ∧
    burstSucc^[depth x.1] (headMap x.1) = x.1 ∧
    (headVal (headMap x.1) : ℝ) + 1 =
      rho x.1 * (tVal x.1 : ℝ) + 2 * (2 / 3 : ℝ) ^ sVal x.1 * (1 - (4 / 3 : ℝ) ^ depth x.1) ∧
    (headVal (headMap x.1) : ℝ) + 1 < rho x.1 * (tVal x.1 : ℝ)

/-- If `s >= 1`, `P` is core and the correction `k = -sum_(i<d) L^i delta_P`
has `delta_x - delta_P = (I - L) k` and norm `d`. -/
def coreCorrection : Prop :=
  ∀ x : State, inDom x → 1 ≤ sVal x.1 →
    (∃ y : State, y.1 = headMap x.1 ∧ y ∈ setD) ∧
    (∀ z : State, delta x.1 z - delta (headMap x.1) z = kVec x.1 z - pushL (kVec x.1) z) ∧
    l1norm (kVec x.1) = (depth x.1 : ℝ)

/-- The map `x ↦ P` is injective. -/
def injective : Prop :=
  ∀ x y : State, inDom x → inDom y → headMap x.1 = headMap y.1 → x = y

/-- The reconstruction: `v2(N) = 2d` and the recovered pair is `x`. -/
def reconstruction : Prop :=
  ∀ x : State, inDom x → preE (headMap x.1) = 2 * depth x.1 ∧ recover (headMap x.1) = x.1

/-- A state `p = (h, w)` has a preimage exactly when `v2(N)` is positive even,
`N` is a ternary unit if `h = 1`, and the recovered pair is a state of `D`. -/
def preimage : Prop :=
  ∀ p : State,
    ((∃ x : State, inDom x ∧ headMap x.1 = p.1) ↔
      (Even (preE p.1) ∧ 0 < preE p.1 ∧ (p.1.1 = 1 → ¬ 3 ∣ preN p.1) ∧
        ∃ x : State, x.1 = recover p.1 ∧ x ∈ setD))

/-- The recovered state lies in the domain and is mapped to `p`. -/
def preimageIs : Prop :=
  ∀ p : State, Even (preE p.1) → 0 < preE p.1 → (p.1.1 = 1 → ¬ 3 ∣ preN p.1) →
    ∀ x : State, x.1 = recover p.1 → x ∈ setD → inDom x ∧ headMap x.1 = p.1

/-- Every prescribed `d, s >= 1` occurs for infinitely many sources `(r, 1)`. -/
def sparse : Prop :=
  ∀ d s : ℕ, 1 ≤ d → 1 ≤ s →
    {r : ℕ | ∃ x : State, x.1 = (r, 1) ∧ x ∈ setD ∧ depth x.1 = d ∧ sVal x.1 = s}.Infinite

/-- If `2^(13d+8s) <= 3^(6d+8s)` then `9^d (H(P)+1)^8 < 8^d t^8`. -/
def guardInequality : Prop :=
  ∀ x : State, inDom x → 2 ^ (13 * depth x.1 + 8 * sVal x.1) ≤ 3 ^ (6 * depth x.1 + 8 * sVal x.1) →
    9 ^ depth x.1 * (headVal (headMap x.1) + 1) ^ 8 < 8 ^ depth x.1 * tVal x.1 ^ 8

/-- In particular if `4s >= 3d`, then `2^(13d+8s) <= 3^(6d+8s)`. -/
def four_s : Prop :=
  ∀ d s : ℕ, 3 * d ≤ 4 * s → 2 ^ (13 * d + 8 * s) ≤ 3 ^ (6 * d + 8 * s)

/-- A reset rule `z to p` with charge `g` has `g >= 1` and a correction `k` in
ell1 with `delta_z - delta_p = (I - L) k` and `||k||_1 <= g`. -/
def corrHyp (r : L5157.ResetRule) : Prop :=
  1 ≤ r.charge ∧ ∃ k : State → ℝ, Summable k ∧
    (∀ y, L5155.delta r.src.1 y - L5155.delta r.tgt.1 y = k y - pushL k y) ∧
    l1norm k ≤ r.charge

/-- The guard `9^g R_new^8 <= 8^g R_old^8` with `R_new = H(p) + 1`. -/
def guardOK (r : L5157.ResetRule) (R : ℕ) : Prop :=
  9 ^ r.charge * (L5157.recordOf r.tgt) ^ 8 ≤ 8 ^ r.charge * R ^ 8

/-- A reset is admitted: its rule is in the collection, the label sits at its
source and the guard holds against the stored record. -/
def applyValid (Rules : Set L5157.ResetRule) (c : L5157.Cfg) (r : L5157.ResetRule) : Prop :=
  r ∈ Rules ∧ c.1 = some r.src ∧ guardOK r c.2

/-- Every reset of a list is admitted when applied, in order. -/
def listValid (Rules : Set L5157.ResetRule) : L5157.Cfg → List L5157.ResetRule → Prop
  | _, [] => True
  | c, r :: rs => applyValid Rules c r ∧ listValid Rules (L5157.applyRule c r) rs

/-- Every list of resets of the run is admitted. -/
def runValid (Rules : Set L5157.ResetRule) (P : L5157.Plan) : Prop :=
  ∀ x t, listValid Rules (L5157.preCfg P x t) (P x t)

/-- The source moment is finite and `J(a) <= 4 log 2 + 2`. -/
def jBound : Prop :=
  Summable (fun x : State => source x * Real.log (L5157.recordOf x)) ∧
    L5157.jMoment ≤ 4 * Real.log 2 + 2

/-- For every collection of rules with `corrHyp` and every admitted run: the
records start at `H(x)+1` and do not increase, the total charge, the total
weighted correction, positivity of `f_t`, and the occupation error. -/
def transport : Prop :=
  ∀ (Rules : Set L5157.ResetRule) (P : L5157.Plan), (∀ r ∈ Rules, corrHyp r) → runValid Rules P →
    (∀ x, (L5157.preCfg P x 0).2 = L5157.recordOf x) ∧
    (∀ x t, (L5157.postCfg P x t).2 ≤ (L5157.preCfg P x t).2 ∧
      (L5157.preCfg P x t).2 ≤ L5157.recordOf x) ∧
    (∀ x N, (L5157.chargeUpTo P x N : ℝ) ≤ 8 * Real.log (L5157.recordOf x) / Real.log (9 / 8)) ∧
    (∀ N, Summable (fun x : State => source x * (L5157.chargeUpTo P x N : ℝ)) ∧
      ∑' x : State, source x * (L5157.chargeUpTo P x N : ℝ) ≤
        8 * L5157.jMoment / Real.log (9 / 8)) ∧
    (∀ t, Summable (L5157.projSource P t) ∧ 0 ≤ L5157.projSource P t) ∧
    ∀ N : ℕ,
      l2norm (occupation N source - ∑ t ∈ Finset.range N, L5157.projSource P t) ≤
        16 * L5157.jMoment / Real.log (9 / 8)

/-- An L5157 rule with charge `c` is a rule of charge `8c` here, with the same
guard. -/
def scaledOld : Prop :=
  ∀ r : L5157.ResetRule, L5157.correctionHyp r →
    corrHyp ⟨r.src, r.tgt, 8 * r.charge⟩ ∧
      ∀ R : ℕ, guardOK ⟨r.src, r.tgt, 8 * r.charge⟩ R ↔ L5157.guardOK r R

/-- The excursion rule of this card, with charge `d`, is a rule here whose
guard holds against every stored record at least `t`. -/
def excursionRule : Prop :=
  ∀ x : State, inDom x → 1 ≤ sVal x.1 →
    2 ^ (13 * depth x.1 + 8 * sVal x.1) ≤ 3 ^ (6 * depth x.1 + 8 * sVal x.1) →
      ∃ y : State, y ∈ setD ∧ y.1 = headMap x.1 ∧ corrHyp ⟨x, y, depth x.1⟩ ∧
        ∀ R : ℕ, L5157.recordOf x ≤ R → guardOK ⟨x, y, depth x.1⟩ R

/-- The full claim. -/
def statement : Prop :=
  formula ∧ coreCorrection ∧ injective ∧ reconstruction ∧ preimage ∧ preimageIs ∧ sparse ∧
    guardInequality ∧ four_s ∧ jBound ∧ transport ∧ scaledOld ∧ excursionRule

end Collatz.L5162
