/-
Collatz/G0Cycles/L8631_PairedFirstOneDivisionBudget/Statement.lean -- the
statement of claim L8631 (paired first-one division budget).

Wiki claim: wiki/theory/g0_cycles/L8631_paired_first_one_division_budget.
Statement field: Let Y=2^e X-M0 be a positive ordinary odd pair with e>=7 and
0<M0<2^e. Both native exponent words follow the automaton
B--1-->O1--1-->O2, B/O1/O2--2-->T, T--2-->B, starting at any
phases. Let j be the number of initial left twos before its first
one. At an accepted paired cut t=j+r, r>=1, write B_t for the
right division sum and Q_t=B_t-e-2j. If Q_t<=2, or more generally
11e-5Q_t>80, all cuts through t have positive debt d and 0<M<4^d.
If there is no left one, 0<M<2^d persists. For a general entrance
e>=1, 0<M0<4^e, put z_j=M_j/2^d_j after its initial left twos and
C=max(1,z_j). The sufficient condition is instead
11e-5Q_t>80+16log2(C). One may use
C<=1+(3/4)^j max(M0/2^e-1,0), or any larger power of two.
Every first negative row of a positive crossing seed satisfies
M0/2^e<2^(-a)<=1/2, where a is that row's left exponent.
No all-time supply of the sufficient division budget is asserted.

Rendering notes:

* Phases are the inductive type `Phase` (B, O1, O2, T); the automaton
  edges B -1-> O1 -1-> O2, B, O1, O2 -2-> T, T -2-> B are `Step p a q`.
  "Follow the automaton starting at any phases" is `Accepted`: for
  arbitrary phase sequences `pL`, `pR : ℕ → Phase` (so arbitrary start
  phases), every row `i < t` has `Step (pL i) a_i (pL (i+1))` for the
  left exponent and the same for the right. The cut is accepted when
  both words are accepted through its `t` rows.
* A positive ordinary odd pair is `X Y : ℕ` with `Odd X`, `Odd Y`
  (hence positive) and `e : ℕ`; row `i` of the native dynamics is
  `X_i = syracuse^[i] X`, `Y_i = syracuse^[i] Y`, with left and right
  exponents `rowExp X i`, `rowExp Y i` (`v2(3 X_i + 1)`, `v2(3 Y_i + 1)`).
* The debt is `d_i = e + ∑_{k<i} (a_k - b_k)` over ℤ (`debt`), and the
  carry is `M_i = 2^{d_i} X_i - Y_i` over ℝ (`carry`; `M_0 = 2^e X - Y`).
  Powers of two with debt exponents are ℤ-powers in ℝ. "0 < M0 < 2^e"
  and "0 < M0 < 4^e" are bounds on `carry e X Y 0`.
* `j` is the number of initial left twos before the first one:
  `FirstOne X j` says `a_i = 2` for `i < j` and `a_j = 1`. The right
  division sum is `B_t = divSum Y t = ∑_{k<t} b_k` and the right price
  is `price e Y j t = B_t - e - 2j` over ℤ.
* "All cuts through t have positive debt d and 0 < M < 4^d" is
  `Confined e X Y t 4`: every cut `s ≤ t` (the initial cut included)
  has `0 < d_s`, `0 < M_s < 4^{d_s}`. The sufficient price condition is
  `Q ≤ 2 ∨ 80 < 11e - 5Q` (first part); the card's "more generally" is
  kept as a disjunction, since `Q ≤ 2` is not subsumed for `e = 7, 8`.
* "If there is no left one, 0<M<2^d persists" is stated for every cut
  `t` whose first `t` left exponents are all two (`partNoOne`), under
  the first part's hypotheses on the pair and an accepted paired cut `t`;
  the conclusion is `Confined e X Y t 2`.
* For a general entrance (`1 ≤ e`, `0 < M0 < 4^e`), `z_j = M_j/2^{d_j}` is
  `carry e X Y j / 2^{d_j}` (`zAt`), `C = max 1 z_j`, and the condition is
  `80 + 16 log_2 C < 11e - 5Q` with the real `Real.logb 2`. The
  remarks "may use `C ≤ 1 + (3/4)^j max(M0/2^e - 1, 0)`, or any larger
  power of two" are two further parts: the first bound on `C` itself
  (under the initial left twos only), and the sufficient condition with
  `C` replaced by a power `2^k ≥ C` (price condition `80 + 16k < 11e - 5Q`).
* "Every first negative row of a positive crossing seed" is `partSeed`:
  a seed is an odd pair `X Y` with debt `d : ℕ`, positive carry
  `L = Y - 2^d X > 0` and `3L + 1 < 2^d`; its first row has new debt
  `e = d + a - b` (ℤ) and negative-carry entrance
  `M0 = 2^e X' - Y'` with `X' = Syr X`, `Y' = Syr Y`, and the claim is
  `M0 / 2^e < 2^(-a) ≤ 1/2` for `a = rowExp X 0`, `2^(-a)` being
  `(1/2)^a`.
* The closing remark ("no all-time supply of the sufficient division
  budget is asserted") asserts nothing and has no part in `statement`.
-/
import Mathlib.Analysis.SpecialFunctions.Log.Base
import Collatz.Core

namespace Collatz.L8631

/-- The four phases of the paired grammar. -/
inductive Phase : Type
  | B
  | O1
  | O2
  | T

/-- The native grammar edges `B -1-> O1 -1-> O2`, `B, O1, O2 -2-> T`,
`T -2-> B`: phase `p` goes to `q` on the division `a`. -/
inductive Step : Phase → ℕ → Phase → Prop
  | bo1 : Step .B 1 .O1
  | o1o2 : Step .O1 1 .O2
  | bt : Step .B 2 .T
  | o1t : Step .O1 2 .T
  | o2t : Step .O2 2 .T
  | tb : Step .T 2 .B

/-- The exponent of row `i` of the native dynamics of `n`:
`v2(3 n_i + 1)` for `n_i = Syr^i(n)`. -/
def rowExp (n i : ℕ) : ℕ :=
  padicValNat 2 (3 * syracuse^[i] n + 1)

/-- The paired cut `t` is accepted: both exponent words of the pair
`(X, Y)` follow the automaton through their first `t` rows, from the
phases `pL 0`, `pR 0` and along the phase sequences `pL`, `pR`. -/
def Accepted (X Y t : ℕ) (pL pR : ℕ → Phase) : Prop :=
  ∀ i < t, Step (pL i) (rowExp X i) (pL (i + 1)) ∧ Step (pR i) (rowExp Y i) (pR (i + 1))

/-- `j` is the number of initial left twos of `X` before its first
one. -/
def FirstOne (X j : ℕ) : Prop :=
  (∀ i < j, rowExp X i = 2) ∧ rowExp X j = 1

/-- The debt `d_i = e + ∑_{k<i} (a_k - b_k)` of row `i`. -/
def debt (e X Y i : ℕ) : ℤ :=
  e + ∑ k ∈ Finset.range i, ((rowExp X k : ℤ) - (rowExp Y k : ℤ))

/-- The carry `M_i = 2^{d_i} X_i - Y_i` of row `i`. -/
noncomputable def carry (e X Y i : ℕ) : ℝ :=
  (2 : ℝ) ^ debt e X Y i * (syracuse^[i] X : ℝ) - (syracuse^[i] Y : ℝ)

/-- The right division sum `B_t = ∑_{k<t} b_k`. -/
def divSum (Y t : ℕ) : ℤ :=
  ∑ k ∈ Finset.range t, (rowExp Y k : ℤ)

/-- The right price `Q_t = B_t - e - 2j`. -/
def price (e Y j t : ℕ) : ℤ :=
  divSum Y t - e - 2 * j

/-- The normalized carry `z_i = M_i / 2^{d_i}`. -/
noncomputable def zAt (e X Y i : ℕ) : ℝ :=
  carry e X Y i / (2 : ℝ) ^ debt e X Y i

/-- Every cut through `t` has positive debt `d` and `0 < M < base^d`. -/
def Confined (e X Y t : ℕ) (base : ℝ) : Prop :=
  ∀ s ≤ t, 0 < debt e X Y s ∧ 0 < carry e X Y s ∧ carry e X Y s < base ^ debt e X Y s

/-- Part 1: the division budget at an accepted paired cut `t = j + r`. -/
def partBudget : Prop :=
  ∀ (X Y e j r : ℕ) (pL pR : ℕ → Phase), Odd X → Odd Y → 7 ≤ e →
    0 < carry e X Y 0 → carry e X Y 0 < (2 : ℝ) ^ e → FirstOne X j → 1 ≤ r →
    Accepted X Y (j + r) pL pR →
    (price e Y j (j + r) ≤ 2 ∨ 80 < 11 * (e : ℤ) - 5 * price e Y j (j + r)) →
      Confined e X Y (j + r) 4

/-- Part 2: with no left one through the cut, `0 < M < 2^d` persists. -/
def partNoOne : Prop :=
  ∀ (X Y e t : ℕ) (pL pR : ℕ → Phase), Odd X → Odd Y → 7 ≤ e →
    0 < carry e X Y 0 → carry e X Y 0 < (2 : ℝ) ^ e → (∀ i < t, rowExp X i = 2) →
    Accepted X Y t pL pR → Confined e X Y t 2

/-- Part 3: the general entrance, with the actual height `C = max 1 z_j`. -/
def partEntrance : Prop :=
  ∀ (X Y e j r : ℕ) (pL pR : ℕ → Phase), Odd X → Odd Y → 1 ≤ e →
    0 < carry e X Y 0 → carry e X Y 0 < (4 : ℝ) ^ e → FirstOne X j → 1 ≤ r →
    Accepted X Y (j + r) pL pR →
    80 + 16 * Real.logb 2 (max 1 (zAt e X Y j)) <
        11 * (e : ℝ) - 5 * (price e Y j (j + r) : ℝ) →
      Confined e X Y (j + r) 4

/-- Part 4: the bound on `C` from the initial left twos. -/
def partHeight : Prop :=
  ∀ (X Y e j : ℕ), Odd X → Odd Y → (∀ i < j, rowExp X i = 2) →
    max 1 (zAt e X Y j) ≤
      1 + (3 / 4 : ℝ) ^ j * max (carry e X Y 0 / (2 : ℝ) ^ e - 1) 0

/-- Part 5: `C` may be replaced by any larger power of two `2^k`. -/
def partPower : Prop :=
  ∀ (X Y e j r k : ℕ) (pL pR : ℕ → Phase), Odd X → Odd Y → 1 ≤ e →
    0 < carry e X Y 0 → carry e X Y 0 < (4 : ℝ) ^ e → FirstOne X j → 1 ≤ r →
    Accepted X Y (j + r) pL pR → max 1 (zAt e X Y j) ≤ (2 : ℝ) ^ k →
    80 + 16 * (k : ℝ) < 11 * (e : ℝ) - 5 * (price e Y j (j + r) : ℝ) →
      Confined e X Y (j + r) 4

/-- Part 6: the first negative row of a positive crossing seed. -/
def partSeed : Prop :=
  ∀ (X Y d : ℕ), Odd X → Odd Y → 0 < (Y : ℤ) - 2 ^ d * X →
    3 * ((Y : ℤ) - 2 ^ d * X) + 1 < 2 ^ d →
      ((2 : ℝ) ^ ((d : ℤ) + rowExp X 0 - rowExp Y 0) * (syracuse X : ℝ) - (syracuse Y : ℝ)) /
          (2 : ℝ) ^ ((d : ℤ) + rowExp X 0 - rowExp Y 0) < (1 / 2 : ℝ) ^ rowExp X 0 ∧
        (1 / 2 : ℝ) ^ rowExp X 0 ≤ 1 / 2

/-- Claim L8631: the paired first-one division budget. -/
def statement : Prop :=
  partBudget ∧ partNoOne ∧ partEntrance ∧ partHeight ∧ partPower ∧ partSeed

end Collatz.L8631
