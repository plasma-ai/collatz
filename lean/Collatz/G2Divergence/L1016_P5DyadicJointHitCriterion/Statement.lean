/-
Collatz/G2Divergence/L1016_P5DyadicJointHitCriterion/Statement.lean -- the
statement of claim L1016 (a dyadic joint-hit criterion for P5).

Wiki claim: wiki/theory/g2_divergence/L1016_p5_dyadic_joint_hit_criterion.
Statement field: At a P5 anchor let z=x+1>=4, d=v_2(z) in {2,3}, and
z_next=(3^d z+2^d)/2^(d+1). For b>=3 put X=2^b,
L_b=b+1 and K_b=min{K>=0: 3^K>2X}. Let N_b count ordinary
integers z in [X,2X) whose forward P5 blocks reach total shortcut
time at least L_b with a P5 endpoint, and which admit a positive
backward P5 chain with total odd count at least K_b. A backward
block of depth d is permitted exactly when 3^d divides 2z-1 and
z_prev=2^d(2z-1)/3^d is at least four. If an infinite positive P5
orbit exists, then N_b>=1 for every sufficiently large b.
Consequently infinitely many b with N_b=0 exclude such an orbit,
as does sum_(b=3)^B N_b=o(B). Neither count estimate is asserted.

Rendering notes:

* A P5 anchor is a natural number `z = x + 1` with `4 ≤ z` and
  `v_2(z) ∈ {2, 3}` (`IsAnchor`, `v_2` is `padicValNat 2`); `depth`
  is `v_2`, and `next z = (3^d z + 2^d) / 2^(d+1)` is natural-number
  division, exact on anchors. The orbit is stated on the anchors `z`
  (the ordinary integers `x = z - 1` carry the same orbit).
* "An infinite positive P5 orbit" is `IsP5Orbit a`: a sequence of
  anchors with `a (j + 1) = next (a j)` for every `j`.
* "Forward P5 blocks reach total shortcut time at least L_b with a P5
  endpoint" is `FwdReach z t e`, chaining anchors by `next` with total
  shortcut time `t = ∑ (d + 1)` and ending at the anchor `e`, together
  with `L_b ≤ t`; every block start is an anchor.
* "A positive backward P5 chain with total odd count at least K_b" is
  `BackReach z k`, chaining permitted backward blocks (`BackBlock`:
  depth `d ∈ {2, 3}`, `3^d ∣ 2z - 1`, `z_prev = 2^d (2z - 1) / 3^d`,
  `4 ≤ z_prev`), the odd count `k` being the sum of the depths, with
  `K_b ≤ k`. The empty chain is allowed (it matters only if `K_b = 0`,
  which never happens).
* `Kb b` is `sInf {K | 2 ^ (b + 1) < 3 ^ K}`, the minimum of a
  nonempty set of naturals; `Lb b = b + 1`.
* `N b` is the `Set.ncard` of the set of `z` in `[2^b, 2^(b+1))`
  satisfying both windows (finite, being inside the interval). It is
  defined for every `b`, used for `b ≥ 3`.
* "For every sufficiently large b" is `∃ b₀, ∀ b ≥ b₀`; "infinitely
  many b with N_b = 0" is `Set.Infinite {b | 3 ≤ b ∧ N b = 0}`;
  `∑_(b=3)^B N_b = o(B)` is that `(∑ b ∈ Icc 3 B, N b) / B` tends to
  `0` (in ℝ) as `B → ∞`. "Exclude such an orbit" is `¬ ∃ a, IsP5Orbit
  a`. The closing remark that no count estimate is asserted adds no
  Lean content.
-/
import Mathlib

namespace Collatz.L1016

/-- The 2-adic valuation `d = v_2(z)` of an anchor. -/
def depth (z : ℕ) : ℕ := padicValNat 2 z

/-- A P5 anchor: `z = x + 1 ≥ 4` with `v_2(z) ∈ {2, 3}`. -/
def IsAnchor (z : ℕ) : Prop :=
  4 ≤ z ∧ (depth z = 2 ∨ depth z = 3)

/-- The next anchor value `z_next = (3^d z + 2^d) / 2^(d+1)` of the
forward P5 block at `z`, with `d = v_2(z)`. -/
def next (z : ℕ) : ℕ :=
  (3 ^ depth z * z + 2 ^ depth z) / 2 ^ (depth z + 1)

/-- An infinite positive P5 orbit: a sequence of anchors, each the
`next` of the previous. -/
def IsP5Orbit (a : ℕ → ℕ) : Prop :=
  ∀ j, IsAnchor (a j) ∧ a (j + 1) = next (a j)

/-- Forward P5 blocks from `z` reach the anchor `e` with total shortcut
time `t = ∑ (d + 1)`. -/
inductive FwdReach : ℕ → ℕ → ℕ → Prop
  | refl {z : ℕ} : IsAnchor z → FwdReach z 0 z
  | step {z t e : ℕ} :
      IsAnchor z → FwdReach (next z) t e →
        FwdReach z (t + depth z + 1) e

/-- A backward block of depth `d` from `z` to `z_prev` is permitted
exactly when `3^d ∣ 2z - 1` and `z_prev = 2^d (2z - 1) / 3^d ≥ 4`. -/
def BackBlock (d z zp : ℕ) : Prop :=
  (d = 2 ∨ d = 3) ∧ 3 ^ d ∣ 2 * z - 1 ∧
    zp = 2 ^ d * ((2 * z - 1) / 3 ^ d) ∧ 4 ≤ zp

/-- A positive backward P5 chain from `z` with total odd count `k`, the
sum of the block depths. -/
inductive BackReach : ℕ → ℕ → Prop
  | refl (z : ℕ) : BackReach z 0
  | step {z zp k : ℕ} (d : ℕ) :
      BackBlock d z zp → BackReach zp k → BackReach z (k + d)

/-- `L_b = b + 1`. -/
def Lb (b : ℕ) : ℕ := b + 1

/-- `K_b = min {K ≥ 0 : 3^K > 2X}` with `X = 2^b`. -/
noncomputable def Kb (b : ℕ) : ℕ := sInf {K : ℕ | 2 * 2 ^ b < 3 ^ K}

/-- The integers `z ∈ [X, 2X)` whose forward P5 blocks reach total
shortcut time at least `L_b` with a P5 endpoint and which admit a
positive backward P5 chain with total odd count at least `K_b`. -/
def hitSet (b : ℕ) : Set ℕ :=
  {z | 2 ^ b ≤ z ∧ z < 2 * 2 ^ b ∧
    (∃ t e, Lb b ≤ t ∧ FwdReach z t e) ∧
    ∃ k, Kb b ≤ k ∧ BackReach z k}

/-- `N_b`, the count of the joint finite-window hits in the band `b`. -/
noncomputable def N (b : ℕ) : ℕ := (hitSet b).ncard

/-- The claim: an infinite positive P5 orbit forces `N_b ≥ 1` for all
large `b`, so cofinally many empty bands, or a sublinear sum of the
counts, exclude such an orbit. -/
def statement : Prop :=
  ((∃ a, IsP5Orbit a) → ∃ b₀, ∀ b, b₀ ≤ b → 1 ≤ N b) ∧
  (Set.Infinite {b : ℕ | 3 ≤ b ∧ N b = 0} → ¬ ∃ a, IsP5Orbit a) ∧
  (Filter.Tendsto
      (fun B : ℕ => (∑ b ∈ Finset.Icc 3 B, (N b : ℝ)) / B)
      Filter.atTop (nhds 0) → ¬ ∃ a, IsP5Orbit a)

end Collatz.L1016
