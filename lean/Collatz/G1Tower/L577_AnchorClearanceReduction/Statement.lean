/-
Collatz/G1Tower/L577_AnchorClearanceReduction/Statement.lean -- the
statement of claim L577 (the anchor-clearance reduction).

Wiki claim: wiki/theory/g1_tower/L577_anchor_clearance_reduction.
Statement field: THE ANCHOR-CLEARANCE REDUCTION — H1 restated exactly on THEOREM U's
anchor stream. Setting: positive shortcut-T orbit x_k = T^k(n)
(T(x) = (3x+1)/2 at odd x, x/2 at even), checkpoint depth
a_k = v_2(x_k + 1), score B_k = 3a_k − 2k; D3(x_k) = max_{j>=k} B_j
+ 2k, an ATTAINED max (kernel-held on L527's statement module:
d3_isGreatest), pd at k iff B_k = max_{j>=k} B_j; pd times recur
beyond every index (exists_isPd_iterate_ge). THE RUN LAW (the
sign-site): for odd x, v_2(T(x)+1) = v_2(x+1) − 1, so depth
decrements by exactly one through an odd run; an ANCHOR is a
maximal-odd-run start (a_r >= 1 and r = 0 or a_{r−1} = 0),
occupying times r, …, r+d−1 at depths d, …, 1 with even exit
e(r) = r + d; anchors are infinite and their blocks tile the times
from the first anchor on. Then: (A) PD IS AN ANCHOR-ONLY RECORD:
pd(k) iff B_k >= B_rho for every anchor rho > k; hence D3(x_k) =
max(3a_k, max_{anchors rho>k}[3a_rho − 2(rho−k)]) — no non-anchor
time carries information about D3, pd, H1 or H2. (B) CLOSED ANCHOR
FORM OF THE CLEARANCE: for an anchor r with depth d and exit
e = e(r), the clearance Q_r := D3(x_e) satisfies Q_r = max(0,
max_{anchors rho>e}[3a_rho − 2(rho − e)]); restricted to anchors
the pd predicate is POSITIONAL: rho_i is pd iff 3a_{rho_j} −
3a_{rho_i} <= 2(rho_j − rho_i) for every later anchor rho_j. (C)
ONE-BLOCK RECURSION (inclusive max; the branches can coincide): for
consecutive anchors r < r' with d' = a_{r'}, gap g = r' − e(r) >= 1:
Q_r = max(0, 3d' − 2g, Q_{r'} − 2(d' + g)) — the clearance RESETS to
the next block's own demand, or is CARRIED with
Q_{r'} = Q_r + 2(d'+g) exactly (two units per elapsed step); the two
branches are NOT exclusive (they attain together at seed 27, anchor
r = 18: d = 4, g = 1, d' = 1, Q_r = 1, Q_{r'} = 5, reset = carry = 1),
so any argument splitting on cases gives reset tie priority — no
statement here asserts "exactly one occurs". (D) THE STREAM IS THEOREM U'S
STREAM: writing x_r + 1 = 2^d m_r (m_r odd), the block exits at
x_{e(r)} = 3^d m_r − 1, g = v_2(3^d m_r − 1), and
m_{r'}·2^{d'+g} = 3^d·m_r + (2^g − 1) — THEOREM U (L379,
quantifier-free per hop) with v = g; the hop is AUTONOMOUS ((d, m)
fixes (g, d', m')) and d' >= 1 always. (E) THE EXACT H1 DEMAND: a
run point of depth a in a block is pd iff 5a >= Q_r; the minimum pd
depth in a pd-anchor block is ceil(Q_r/5) when Q_r > 0; and H1 (the
tower horn in its TENDING form — for every V, eventually every pd
time is deeper than V) holds IFF Q_r -> infinity along pd anchors —
equivalently: for every V there is R such that every pd anchor
r >= R admits a later anchor rho with 3a_rho − 2(rho − e(r)) > V.
(F) PD-ANCHOR RECURRENCE: for every index k there is a pd anchor
rho >= k — pd anchors recur beyond every index; no hypothesis on
the orbit beyond positivity is consumed (neither H1 nor
divergence). FENCES, CARRIED VERBATIM. (1) INITIAL SEGMENT: the block tiling
starts at the FIRST anchor; an even seed's opening even segment
belongs to no block and can contain depth-zero pd times; every
eventual quantifier above is read past the first anchor (legitimate
exactly because H1 is an eventual statement); any argument needing
the initial segment handles it separately. (2) QUANTIFIER
DISCIPLINE: every display is the eventually-always TENDING form,
matching the repaired horn the shell pins — a rate statement
against merely-unbounded depths would overlap L528's H2 and
register false progress (the do-not-weaken warning is
load-bearing). (3) This claim BOUNDS NOTHING: it is an exact
reformulation, equivalent direction, and leaves L527 exactly as
open as it found it. (4) Freshness is NOT claimed: the anchor
stream can freeze a mantissa (L378's zero law covers consecutive
DEEP points only; witnesses 3 -> 1 and 23 -> 5); the priced
replacement is the cofactor law gcd(m, m') | 2^g − 1 (L428's
cofactor_divides_carry lead; the general window form is inside
L381's proof). [map: T]
Rendering notes:

* Everything is relative to the orbit of a seed `n ≥ 1`: `depth n k`
  is `a_k = v2(x_k + 1)`, `score n k` is `B_k = 3 a_k - 2 k` over ℤ,
  `IsPdTime n k` is "pd at k" (`L527.IsPd` of `x_k`), and `D3`,
  `IsPd`, `PdDepthsTendToInfinity` (H1) are L527's own definitions.
  "ATTAINED max" and "max" are `IsGreatest` of the stated set, so the
  maximum's existence is part of what is claimed.
* `IsAnchor n r` is "a_r >= 1 and (r = 0 or a_(r-1) = 0)"; `exitTime`
  is `e(r) = r + a_r`; `clearance n r` is `Q_r := D3(x_(e(r)))`;
  `anchorDemand n e` is the set of terms
  `3 a_rho - 2 (rho - e)` over anchors `rho > e`, so "max(0,
  max_{anchors rho>e}[...])" is `IsGreatest (insert 0 (anchorDemand ..))`
  and (A)'s D3 formula is `IsGreatest (insert (3 a_k) (anchorDemand n
  k)) (D3 (x_k))`.
* "Consecutive anchors r < r'" is `IsNextAnchor n r r'` (both anchors,
  no anchor strictly between); the gap is `g = r' - e(r)`, read in ℤ
  where it enters the recursion, and `g >= 1` is `exitTime n r < r'`.
  "Their blocks tile the times from the first anchor on" is read as
  the partition of the times at or after the first anchor into the
  windows `[r, r')` of consecutive anchors (run window, then even
  gap): every time with an anchor at or before it has a unique last
  anchor at or before it, which is the block it lies in.
* The run law is stated for every natural `x` as
  `v2(T(x)+1) + 1 = v2(x+1)` at odd `x` (the prose's `- 1` without
  truncated subtraction); "`a_k >= 1` iff `x_k` is odd" is stated as
  `1 <= v2(x+1) <-> x odd` for every `x`. The run-structure clause
  (depths `d, …, 1` at times `r, …, r+d−1`, depth zero and even `x` at
  the exit) is stated for every anchor.
* (C)'s "inclusive max" is `max 0 (max (3d'-2g) (Q_{r'} - 2(d'+g)))`;
  the carry/reset dichotomy is the inclusive disjunction
  "`Q_r = max(0, 3d'-2g)` or `Q_{r'} = Q_r + 2(d'+g)`", and the
  non-exclusivity of the branches is the stated seed-27 witness
  (`tieWitness`: anchors 18 and 23, d = 4, g = 1, d' = 1, Q_r = 1,
  Q_{r'} = 5). No clause asserts that exactly one branch occurs.
* (D): `m_r` is `mantissa n r = oddPart (x_r + 1)`; subtraction in
  `3^d m - 1` and `2^g - 1` is natural subtraction on positive
  numbers. "The hop is AUTONOMOUS" is `hopAutonomous`, quantified over
  every pair of seeds and anchor pairs: equal `(d, m)` forces equal
  `(g, d', m')`. "THEOREM U with v = g" is the displayed identity
  `m_{r'} 2^(d'+g) = 3^d m_r + (2^g - 1)`; THEOREM U itself is cited
  by the card, not re-derived, and is not a hypothesis here.
* (E): "a run point of depth a at time e−a" is the time
  `exitTime n r - a` for `1 <= a <= d`; the "minimum pd depth in a
  pd-anchor block" is `IsLeast` over the pd times of the whole block
  `[r, r')`, so it includes the gap times (which the clause shows are
  not pd when `Q_r > 0`), with `ceil(Q_r/5)` as `(Q_r.toNat + 4) / 5`.
  "Q_r -> infinity along pd anchors" is `ClearanceTends`: for every
  natural `V` there is `R` with `V < Q_r` at every pd anchor `r >= R`;
  the "equivalently" form is `AnchorDemandTends` (a later anchor
  whose term exceeds `V`). H1 is `L527.PdDepthsTendToInfinity`. Both
  eventual quantifiers are read past the first anchor, as fence (1)
  says: `ClearanceTends` quantifies over anchors, and H1 is an
  eventual statement.
* (F) is `pdAnchorRecurrence`, for every orbit with `n >= 1`.
* Fence (1)-(3) are the non-claims and scope disclaimers of the card
  and carry no formal content beyond the choices above: the tending
  (not unbounded) form is used throughout, and no bound is asserted.
  Fence (4)'s two witnesses of a frozen mantissa (`frozenMantissa`:
  seed 3 from anchor 0 to anchor 5, seed 23 from anchor 0 to anchor 7,
  with equal `m` at both) are stated; "freshness is NOT claimed" asserts
  nothing further.
* The prose domain is `n >= 1`; the statement hypothesizes `1 ≤ n`.
-/
import Collatz.Core
import Collatz.SpinePotential.L527_G1TowerKill.Statement
import Mathlib.NumberTheory.Padics.PadicVal.Basic

namespace Collatz.L577

/-- The checkpoint depth `a_k = v2(x_k + 1)` of `x_k = T^k(n)`. -/
def depth (n k : ℕ) : ℕ :=
  padicValNat 2 (collatzT^[k] n + 1)

/-- The score `B_k = 3 a_k - 2 k`, over ℤ. -/
def score (n k : ℕ) : ℤ :=
  3 * (depth n k : ℤ) - 2 * k

/-- pd at time `k`: `x_k` is present-dominated (L527's `IsPd`). -/
def IsPdTime (n k : ℕ) : Prop :=
  L527.IsPd (collatzT^[k] n)

/-- An anchor: a maximal-odd-run start, `a_r >= 1` and (`r = 0` or
`a_(r-1) = 0`). -/
def IsAnchor (n r : ℕ) : Prop :=
  1 ≤ depth n r ∧ ∀ s, r = s + 1 → depth n s = 0

/-- The even exit `e(r) = r + a_r` of the block of the anchor `r`. -/
def exitTime (n r : ℕ) : ℕ :=
  r + depth n r

/-- The clearance `Q_r := D3(x_(e(r)))` of the anchor `r`. -/
noncomputable def clearance (n r : ℕ) : ℤ :=
  L527.d3 (collatzT^[exitTime n r] n)

/-- Consecutive anchors: `r < r'` both anchors with no anchor strictly
between them. -/
def IsNextAnchor (n r r' : ℕ) : Prop :=
  IsAnchor n r ∧ IsAnchor n r' ∧ r < r' ∧
    ∀ ρ, IsAnchor n ρ → ρ ≤ r ∨ r' ≤ ρ

/-- The mantissa `m_r` with `x_r + 1 = 2^(a_r) m_r`, `m_r` odd. -/
def mantissa (n r : ℕ) : ℕ :=
  oddPart (collatzT^[r] n + 1)

/-- The anchor terms `3 a_rho - 2 (rho - e)` over anchors `rho > e`. -/
def anchorDemand (n e : ℕ) : Set ℤ :=
  {t | ∃ ρ, IsAnchor n ρ ∧ e < ρ ∧
    t = 3 * (depth n ρ : ℤ) - 2 * ((ρ : ℤ) - e)}

/-- The run law, the sign-site: depth decrements by one through an odd
run, and positive depth is exactly odd `x`. -/
def runLaw : Prop :=
  (∀ x : ℕ, x % 2 = 1 →
    padicValNat 2 (collatzT x + 1) + 1 = padicValNat 2 (x + 1)) ∧
  (∀ x : ℕ, 1 ≤ padicValNat 2 (x + 1) ↔ x % 2 = 1)

/-- The setting: `D3(x_k) = max_{j>=k} B_j + 2k` attained, pd iff
`B_k = max_{j>=k} B_j`, and pd times recur beyond every index. -/
def setting (n : ℕ) : Prop :=
  (∀ k, IsGreatest {s | ∃ j, k ≤ j ∧ s = score n j}
    (L527.d3 (collatzT^[k] n) - 2 * k)) ∧
  (∀ k, IsPdTime n k ↔
    IsGreatest {s | ∃ j, k ≤ j ∧ s = score n j} (score n k)) ∧
  (∀ s, ∃ k, s ≤ k ∧ IsPdTime n k)

/-- The anchor structure: anchors are infinite, an anchor's block has
depths `d, …, 1` then an even exit of depth zero followed by the next
anchor, and the blocks tile the times from the first anchor on. -/
def anchorStructure (n : ℕ) : Prop :=
  (∀ k, ∃ r, k ≤ r ∧ IsAnchor n r) ∧
  (∀ r, IsAnchor n r →
    (∀ i, i < depth n r → depth n (r + i) = depth n r - i) ∧
    depth n (exitTime n r) = 0 ∧
    collatzT^[exitTime n r] n % 2 = 0 ∧
    ∃ r', IsNextAnchor n r r' ∧ exitTime n r < r') ∧
  (∀ k, (∃ ρ, IsAnchor n ρ ∧ ρ ≤ k) →
    ∃! r, IsAnchor n r ∧ r ≤ k ∧ ∀ ρ, IsAnchor n ρ → r < ρ → k < ρ)

/-- (A): pd is an anchor-only record, and `D3` is the stated max. -/
def pdAnchorOnly (n : ℕ) : Prop :=
  (∀ k, IsPdTime n k ↔
    ∀ ρ, IsAnchor n ρ → k < ρ → score n ρ ≤ score n k) ∧
  (∀ k, IsGreatest (insert (3 * (depth n k : ℤ)) (anchorDemand n k))
    (L527.d3 (collatzT^[k] n)))

/-- (B): the clearance in closed anchor form, and the positional pd
predicate on anchors. -/
def clearanceClosedForm (n : ℕ) : Prop :=
  (∀ r, IsAnchor n r →
    IsGreatest (insert 0 (anchorDemand n (exitTime n r))) (clearance n r)) ∧
  (∀ ρ, IsAnchor n ρ → (IsPdTime n ρ ↔
    ∀ ρ', IsAnchor n ρ' → ρ < ρ' →
      3 * (depth n ρ' : ℤ) - 3 * (depth n ρ : ℤ) ≤ 2 * ((ρ' : ℤ) - ρ)))

/-- (C): the one-block recursion for consecutive anchors `r < r'`, with
`d' = a_(r')` and `g = r' - e(r)`; the carry/reset disjunction is
inclusive. -/
def oneBlockRecursion (n : ℕ) : Prop :=
  ∀ r r', IsNextAnchor n r r' →
    exitTime n r < r' ∧
    clearance n r = max 0 (max (3 * (depth n r' : ℤ) - 2 * ((r' : ℤ) - exitTime n r))
      (clearance n r' - 2 * ((depth n r' : ℤ) + ((r' : ℤ) - exitTime n r)))) ∧
    (clearance n r = max 0
        (3 * (depth n r' : ℤ) - 2 * ((r' : ℤ) - exitTime n r)) ∨
      clearance n r' = clearance n r +
        2 * ((depth n r' : ℤ) + ((r' : ℤ) - exitTime n r)))

/-- The seed-27 witness that the two branches of (C) are not
exclusive: anchor 18 (`d = 4`, `g = 1`, `d' = 1`, `Q_r = 1`,
`Q_(r') = 5`), where reset and carry both give `1`. -/
def tieWitness : Prop :=
  IsNextAnchor 27 18 23 ∧ depth 27 18 = 4 ∧ depth 27 23 = 1 ∧
    clearance 27 18 = 1 ∧ clearance 27 23 = 5

/-- (D): the block's anchor coordinates and THEOREM U's identity, with
`g = v2(3^d m_r - 1)` and `d' >= 1`. -/
def theoremUStream (n : ℕ) : Prop :=
  ∀ r r', IsNextAnchor n r r' →
    collatzT^[r] n + 1 = 2 ^ depth n r * mantissa n r ∧
    Odd (mantissa n r) ∧
    collatzT^[exitTime n r] n = 3 ^ depth n r * mantissa n r - 1 ∧
    r' - exitTime n r =
      padicValNat 2 (3 ^ depth n r * mantissa n r - 1) ∧
    collatzT^[r'] n =
      (3 ^ depth n r * mantissa n r - 1) / 2 ^ (r' - exitTime n r) ∧
    mantissa n r' * 2 ^ (depth n r' + (r' - exitTime n r)) =
      3 ^ depth n r * mantissa n r + (2 ^ (r' - exitTime n r) - 1) ∧
    1 ≤ depth n r'

/-- (D): the hop is autonomous, over every pair of seeds: `(d, m)`
fixes `(g, d', m')`. -/
def hopAutonomous : Prop :=
  ∀ n n' r r' s s' : ℕ, 1 ≤ n → 1 ≤ n' →
    IsNextAnchor n r r' → IsNextAnchor n' s s' →
    depth n r = depth n' s → mantissa n r = mantissa n' s →
    r' - exitTime n r = s' - exitTime n' s ∧
    depth n r' = depth n' s' ∧ mantissa n r' = mantissa n' s'

/-- (E), the tending form: `Q_r -> infinity` along pd anchors. -/
def ClearanceTends (n : ℕ) : Prop :=
  ∀ V : ℕ, ∃ R, ∀ r, R ≤ r → IsAnchor n r → IsPdTime n r →
    (V : ℤ) < clearance n r

/-- (E), the equivalent anchor form: every late pd anchor admits a later
anchor `rho` with `3 a_rho - 2 (rho - e(r)) > V`. -/
def AnchorDemandTends (n : ℕ) : Prop :=
  ∀ V : ℕ, ∃ R, ∀ r, R ≤ r → IsAnchor n r → IsPdTime n r →
    ∃ ρ, IsAnchor n ρ ∧ exitTime n r < ρ ∧
      (V : ℤ) < 3 * (depth n ρ : ℤ) - 2 * ((ρ : ℤ) - exitTime n r)

/-- (E): the exact H1 demand. A run point of depth `a` is pd iff
`5a >= Q_r`; the minimum pd depth of a pd-anchor block is `ceil(Q_r/5)`
when `Q_r > 0`; H1 holds iff `Q_r -> infinity` along pd anchors,
equivalently the anchor form. -/
def exactH1Demand (n : ℕ) : Prop :=
  (∀ r, IsAnchor n r → ∀ a, 1 ≤ a → a ≤ depth n r →
    (IsPdTime n (exitTime n r - a) ↔ clearance n r ≤ 5 * (a : ℤ))) ∧
  (∀ r r', IsNextAnchor n r r' → IsPdTime n r → 0 < clearance n r →
    IsLeast {t | ∃ k, r ≤ k ∧ k < r' ∧ IsPdTime n k ∧ t = depth n k}
      (((clearance n r).toNat + 4) / 5)) ∧
  (L527.PdDepthsTendToInfinity n ↔ ClearanceTends n) ∧
  (ClearanceTends n ↔ AnchorDemandTends n)

/-- (F): pd anchors recur beyond every index. -/
def pdAnchorRecurrence (n : ℕ) : Prop :=
  ∀ k, ∃ ρ, k ≤ ρ ∧ IsAnchor n ρ ∧ IsPdTime n ρ

/-- Fence (4): the anchor stream can freeze a mantissa (seed 3, anchors
0 and 5, `x` from 3 to 1; seed 23, anchors 0 and 7, `x` from 23 to 5). -/
def frozenMantissa : Prop :=
  (IsNextAnchor 3 0 5 ∧ mantissa 3 0 = mantissa 3 5) ∧
  (IsNextAnchor 23 0 7 ∧ mantissa 23 0 = mantissa 23 7)

/-- **L577 (the anchor-clearance reduction).** H1 restated exactly on
the anchor stream: parts (A)-(F) of the card, with the run law, the
setting and the anchor structure, for every positive `T`-orbit. -/
def statement : Prop :=
  runLaw ∧ hopAutonomous ∧ tieWitness ∧ frozenMantissa ∧
  ∀ n : ℕ, 1 ≤ n →
    setting n ∧ anchorStructure n ∧ pdAnchorOnly n ∧
    clearanceClosedForm n ∧ oneBlockRecursion n ∧ theoremUStream n ∧
    exactH1Demand n ∧ pdAnchorRecurrence n

end Collatz.L577
