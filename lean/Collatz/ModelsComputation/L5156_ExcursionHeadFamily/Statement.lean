/-
Collatz/ModelsComputation/L5156_ExcursionHeadFamily/Statement.lean -- the
statement of claim L5156 (unbounded excursion heads with coupled
valuations).

Wiki claim: wiki/theory/models_computation/sparse_transport/L5156_excursion_head_family.
Statement field: Use the burst quotient of L5150 and H(j,v)=2^j v-1. For
x=(j,v) in D, put t=2^j v, d=v3(t-2), u=(t-2)/3^d and s=v3(2+4^d u). If
s>=d>=1, then P(x)=(s+1,(1+2^(2d-1)u)/3^s) lies in D, Q^d P(x)=x, and
H(Px)+1<(8/9)^d t. The vector k_x=-sum_(i<d)L^i delta_Px satisfies
delta_x-delta_Px=(I-L)k_x and ||k_x||_1=d. This domain at depth d is
exactly t=2-2*3^d*4^(-d) mod 3^(2d). P is injective: for p=(h,w) in D,
form N=3^(h-1)w-1 and e=v2(N); a preimage exists exactly when e=2d is
positive even, d<=h-1, and u=N/2^(2d-1), t=2+3^d u recover a core state
x=(v2(t),t/2^v2(t)); this x is the preimage. For every d>=1 and s>=d there
are infinitely many odd r with x=(r,1) in this domain and those exact
valuations d,s.

Rendering notes:

* "The burst quotient of L5150" is the corpus `Collatz.L5150` vocabulary:
  `State` (X minus o), `burstSucc` (Q, a map on pairs), `pushL` (L),
  `setD` (D), `l1norm`. Quantities of a pair `x = (j, v)` are functions of
  `ℕ × ℕ`: `headVal` is `H`, `tVal` is `t`, `depth` is `d`, `uVal` is `u`,
  `sVal` is `s`, `headMap` is `P`. All divisions are exact natural
  divisions (the exactness `3^s ∣ 1 + 2^(2d-1) u` is stated as a part of
  `headFamily`); `v3`, `v2` are `padicValNat 3`, `padicValNat 2`.
* "This domain" is `inDom x`: `x` is a state of `D` with `s >= d >= 1`
  (the hypothesis of the first sentence), the domain of `P`.
* `Q^d P(x)` is `burstSucc^[d] (headMap x)`. "`P(x)` lies in D" is
  rendered as: `headMap x` is the underlying pair of a state of `D`.
  `H(Px) + 1 < (8/9)^d t` is read in `ℝ`.
* `L` acts on real functions on `State` as `pushL`. `delta y` is the
  indicator of the pair `y` (as a function on `State`, so `delta` of a
  pair that is not a state is zero); `kVec x` is `k_x` with
  `L^i = pushL^[i]`; `δ_x - δ_Px = (I - L) k_x` is the pointwise
  identity `δ_x z - δ_Px z = k_x z - (L k_x) z`; `||.||_1` is the corpus
  `l1norm`.
* "This domain at depth d is exactly t = 2 - 2 3^d 4^(-d) mod 3^(2d)" is
  the part `depthDomain`: for `d >= 1` and a state `x` of `D`, the
  conditions `v3(t-2) = d` and `d <= s` hold exactly when the residue of
  `t` in `ZMod (3^(2d))` equals `2 - 2 3^d (4^d)⁻¹` (`4` is a unit
  there, `⁻¹` is the `ZMod` inverse).
* "P is injective" is `injective`, on `inDom`. For the reconstruction,
  `preN p = 3^(h-1) w - 1` and `e = v2(N)` (`preE`); with `d = e/2` the
  recovered pair is `recover p = (v2(t), t/2^v2(t))`, `u = N/2^(2d-1)`,
  `t = 2 + 3^d u` (`preU`, `preT`). "A preimage exists exactly when e =
  2d is positive even, d <= h-1 and the recovered pair is a core state"
  is the iff `preimage`, where "core state" is a state of `D` (the
  recovered pair is the underlying pair of a state of `D`); "this x is
  the preimage" is `preimageIs`: whenever the conditions hold, every
  state recovered this way lies in `inDom` and `P` sends it to `p`.
* "Infinitely many odd r with x = (r,1) in this domain and those exact
  valuations d, s" is `sparse`: the set of odd `r` such that `(r, 1)` is
  a state of `D` with `depth = d` and `sVal = s` is infinite (the domain
  condition `s >= d >= 1` is then the hypothesis).
-/
import Collatz.ModelsComputation.L5150_PositiveCoreReduction.Statement
import Mathlib

namespace Collatz.L5156

/-- `H(j, v) = 2^j v - 1`. -/
def headVal (x : ℕ × ℕ) : ℕ :=
  2 ^ x.1 * x.2 - 1

/-- `t = 2^j v`. -/
def tVal (x : ℕ × ℕ) : ℕ :=
  2 ^ x.1 * x.2

/-- `d = v3(t - 2)`. -/
def depth (x : ℕ × ℕ) : ℕ :=
  padicValNat 3 (tVal x - 2)

/-- `u = (t - 2) / 3^d`. -/
def uVal (x : ℕ × ℕ) : ℕ :=
  (tVal x - 2) / 3 ^ depth x

/-- `s = v3(2 + 4^d u)`. -/
def sVal (x : ℕ × ℕ) : ℕ :=
  padicValNat 3 (2 + 4 ^ depth x * uVal x)

/-- `P(x) = (s + 1, (1 + 2^(2d-1) u) / 3^s)`. -/
def headMap (x : ℕ × ℕ) : ℕ × ℕ :=
  (sVal x + 1, (1 + 2 ^ (2 * depth x - 1) * uVal x) / 3 ^ sVal x)

/-- The domain of `P`: states of `D` with `s >= d >= 1`. -/
def inDom (x : L5150.State) : Prop :=
  x ∈ L5150.setD ∧ 1 ≤ depth x.1 ∧ depth x.1 ≤ sVal x.1

/-- The indicator `delta_y` of a pair `y`, as a function on `State`. -/
noncomputable def delta (y : ℕ × ℕ) (z : L5150.State) : ℝ :=
  if z.1 = y then 1 else 0

/-- `k_x = -sum_{i<d} L^i delta_{P x}`. -/
noncomputable def kVec (x : ℕ × ℕ) : L5150.State → ℝ :=
  -∑ i ∈ Finset.range (depth x), L5150.pushL^[i] (delta (headMap x))

/-- `N = 3^(h-1) w - 1` for `p = (h, w)`. -/
def preN (p : ℕ × ℕ) : ℕ :=
  3 ^ (p.1 - 1) * p.2 - 1

/-- `e = v2(N)`. -/
def preE (p : ℕ × ℕ) : ℕ :=
  padicValNat 2 (preN p)

/-- `u = N / 2^(2d-1)` with `d = e / 2`. -/
def preU (p : ℕ × ℕ) : ℕ :=
  preN p / 2 ^ (2 * (preE p / 2) - 1)

/-- `t = 2 + 3^d u` with `d = e / 2`. -/
def preT (p : ℕ × ℕ) : ℕ :=
  2 + 3 ^ (preE p / 2) * preU p

/-- The recovered pair `(v2(t), t / 2^v2(t))`. -/
def recover (p : ℕ × ℕ) : ℕ × ℕ :=
  (padicValNat 2 (preT p), preT p / 2 ^ padicValNat 2 (preT p))

/-- The head family: for `x` in the domain, `P(x)` lies in `D`,
`Q^d P(x) = x`, the height contracts, and `k_x` is the signed vector. -/
def headFamily : Prop :=
  ∀ x : L5150.State, inDom x →
    (∃ y : L5150.State, y.1 = headMap x.1 ∧ y ∈ L5150.setD) ∧
    3 ^ sVal x.1 ∣ 1 + 2 ^ (2 * depth x.1 - 1) * uVal x.1 ∧
    L5150.burstSucc^[depth x.1] (headMap x.1) = x.1 ∧
    (headVal (headMap x.1) : ℝ) + 1 < (8 / 9 : ℝ) ^ depth x.1 * (tVal x.1 : ℝ) ∧
    (∀ z : L5150.State, delta x.1 z - delta (headMap x.1) z =
      kVec x.1 z - L5150.pushL (kVec x.1) z) ∧
    L5150.l1norm (kVec x.1) = (depth x.1 : ℝ)

/-- The domain at depth `d` is exactly `t = 2 - 2 3^d 4^(-d) mod 3^(2d)`. -/
def depthDomain : Prop :=
  ∀ d : ℕ, 1 ≤ d → ∀ x : L5150.State, x ∈ L5150.setD →
    ((depth x.1 = d ∧ d ≤ sVal x.1) ↔
      ((tVal x.1 : ℕ) : ZMod (3 ^ (2 * d))) =
        2 - 2 * 3 ^ d * ((4 : ZMod (3 ^ (2 * d))) ^ d)⁻¹)

/-- `P` is injective on its domain. -/
def injective : Prop :=
  ∀ x y : L5150.State, inDom x → inDom y → headMap x.1 = headMap y.1 → x = y

/-- A preimage of `p` in `D` exists exactly when `e = v2(N)` is positive
even, `e / 2 <= h - 1`, and the recovered pair is a core state. -/
def preimage : Prop :=
  ∀ p : L5150.State, p ∈ L5150.setD →
    ((∃ x : L5150.State, inDom x ∧ headMap x.1 = p.1) ↔
      (Even (preE p.1) ∧ 0 < preE p.1 ∧ preE p.1 / 2 ≤ p.1.1 - 1 ∧
        ∃ x : L5150.State, x.1 = recover p.1 ∧ x ∈ L5150.setD))

/-- The recovered core state is the preimage. -/
def preimageIs : Prop :=
  ∀ p : L5150.State, p ∈ L5150.setD →
    Even (preE p.1) → 0 < preE p.1 → preE p.1 / 2 ≤ p.1.1 - 1 →
      ∀ x : L5150.State, x.1 = recover p.1 → x ∈ L5150.setD →
        inDom x ∧ headMap x.1 = p.1

/-- For every `d >= 1` and `s >= d` there are infinitely many odd `r` with
`(r, 1)` in the domain with exact valuations `d`, `s`. -/
def sparse : Prop :=
  ∀ d s : ℕ, 1 ≤ d → d ≤ s →
    {r : ℕ | Odd r ∧ ∃ x : L5150.State, x.1 = (r, 1) ∧ x ∈ L5150.setD ∧
      depth x.1 = d ∧ sVal x.1 = s}.Infinite

/-- The full claim. -/
def statement : Prop :=
  headFamily ∧ depthDomain ∧ injective ∧ preimage ∧ preimageIs ∧ sparse

end Collatz.L5156
