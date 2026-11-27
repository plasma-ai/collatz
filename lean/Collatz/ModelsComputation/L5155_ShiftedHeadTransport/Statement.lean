/-
Collatz/ModelsComputation/L5155_ShiftedHeadTransport/Statement.lean -- the
statement of claim L5155 (a shifted sparse head with every valuation
tail).

Wiki claim: wiki/theory/models_computation/sparse_transport/L5155_shifted_head_transport.
Statement field: Use X,Q,L,D and pi from L5150 and put H(j,v)=2^j v-1.
Set A=2^22, M=3^14, K=339257 and c=M+16K. On
E_W={(r,v) in D:2^(r+22)v=c mod M}, let s=v3(2^(r+18)v-K)-14 and
P(r,v)=(4+s,(2^(r+18)v-K)/3^(14+s)). Then s>=0, P maps E_W injectively
into D, H(Px)+1<(A/M)(H(x)+1), and Q^5(P(r,v))=(r+1,v). There are
explicit finite signed vectors k_x with delta_x-delta_Px=(I-L)k_x and
||k_x||_1<=8. Thus every nonnegative g in ell1 supported on E_W
satisfies g-P_*g=(I-L)K_g, ||K_g||_1<=8||g||_1 and
sup_N ||w_N(g)-w_N(P_*g)||_2<=16||g||_1, where w_N(g)=sum_(t<N)L^t g. A
target (h,u) has a preimage exactly when h>=4 and Z=K+3^(h+10)u gives
r=v2(Z)-18>=2 and (r,Z/2^(r+18)) in D; this is its unique preimage.

Rendering notes:

* `X`, `Q`, `L`, `D`, `pi`, `w_N`, `||.||_1` and `||.||_2` are the
  L5150 vocabulary: the subtype `State`, `burstSucc`, `pushL`, `setD`,
  `burstAddr`, `occupation`, `l1norm` and `l2norm`. A pair `(r, v)` of
  `D` is a `State` `x` in `setD`, with `r = x.1.1` and `v = x.1.2`.
* `H(j, v) = 2^j v - 1` is `shiftH` on pairs of naturals (never
  truncated, since `2^j v >= 1` on states). `A`, `M`, `K` and `c` are
  `constA`, `constM`, `constK` and `constC`. `E_W` is `domEW`; the
  congruence `2^(r+22) v = c mod M` is `2^(r+22) v % M = c % M`.
* `v3(.)` and `v2(.)` are `padicValNat 3` and `padicValNat 2`.
  Subtraction is truncated in `ℕ`, which is harmless: `Z x = 2^(r+18) v
  - K` is positive on `E_W` (`r >= 2`), `s = v3(Z x) - 14` is stated
  as `tailS`, and the part "`s >= 0`" is the inequality
  `14 <= v3(Z x)`, so no truncation occurs on `E_W`. `P` is `headP`
  (a pair of naturals) and `Z x` is `shiftedZ`.
* "`P` maps `E_W` injectively into `D`" is the two parts "`headP x`
  is the underlying pair of some state of `setD`" and `headP` injective
  on `E_W`. The inequality `H(Px)+1 < (A/M)(H(x)+1)` is read in `ℝ`.
  `Q^5` is the fifth iterate of `burstSucc` on pairs.
* `delta_x` is `delta p` for the pair `p = x.1` and `P_*g` is
  `headPush g`: `(P_* g)(y)` is the `tsum` of `g x` over `x` in `E_W`
  with `P x = y`, written with the indicator of `E_W`. "Finite signed
  vectors `k_x`" is `k : State → ℝ` with finite support, and
  `(I - L) k` is the pointwise `k y - pushL k y`.
* "Every nonnegative `g` in ell1 supported on `E_W`" is `Summable g`,
  `0 <= g` and `g x = 0` off `domEW`; "`g - P_* g = (I - L) K_g`" is the
  pointwise identity with `K_g` summable; the `sup_N` bound is stated
  for every natural `N` (including `N = 0`).
* The preimage clause is `targetPreimage`: for every target state
  `(h, u)`, a preimage in `E_W` exists iff `h >= 4`, `r = v2(Z) - 18`
  with `Z = K + 3^(h+10) u` satisfies `r >= 2`, and `(r, Z / 2^(r+18))`
  is a state of `D`; and when these hold every preimage in `E_W` is
  `(r, Z / 2^(r+18))` (so it is the unique preimage, and it exists).
* The theorem is asserted for every target state `(h, u)` of `X`; no
  restriction to the image of `P` or to `D` is imposed on targets.
-/
import Collatz.Core
import Mathlib
import Collatz.ModelsComputation.L5150_PositiveCoreReduction.Statement

namespace Collatz.L5155

open Collatz.L5150

/-- `A = 2^22`. -/
def constA : ℕ :=
  2 ^ 22

/-- `M = 3^14`. -/
def constM : ℕ :=
  3 ^ 14

/-- `K = 339257`. -/
def constK : ℕ :=
  339257

/-- `c = M + 16 K`. -/
def constC : ℕ :=
  constM + 16 * constK

/-- `H(j, v) = 2^j v - 1`. -/
def shiftH (j v : ℕ) : ℕ :=
  2 ^ j * v - 1

/-- `E_W = {(r, v) ∈ D : 2^(r+22) v ≡ c mod M}`. -/
def domEW : Set State :=
  {x | x ∈ setD ∧ 2 ^ (x.1.1 + 22) * x.1.2 % constM = constC % constM}

/-- `Z(r, v) = 2^(r+18) v - K`. -/
def shiftedZ (x : State) : ℕ :=
  2 ^ (x.1.1 + 18) * x.1.2 - constK

/-- `s = v3(2^(r+18) v - K) - 14`. -/
def tailS (x : State) : ℕ :=
  padicValNat 3 (shiftedZ x) - 14

/-- `P(r, v) = (4 + s, (2^(r+18) v - K) / 3^(14+s))`. -/
def headP (x : State) : ℕ × ℕ :=
  (4 + tailS x, shiftedZ x / 3 ^ (14 + tailS x))

/-- The unit mass `delta_p` at the pair `p` (zero if `p` is not a state). -/
noncomputable def delta (p : ℕ × ℕ) (y : State) : ℝ :=
  if y.1 = p then 1 else 0

/-- The pushforward `(P_* g)(y) = ∑_{x ∈ E_W, P x = y} g x`. -/
noncomputable def headPush (g : State → ℝ) (y : State) : ℝ :=
  ∑' x : State, if headP x = y.1 then domEW.indicator g x else 0

/-- "`s >= 0`, `P` maps `E_W` into `D`, `H(Px)+1 < (A/M)(H(x)+1)` and
`Q^5(P(r, v)) = (r+1, v)`". -/
def headProperties : Prop :=
  ∀ x ∈ domEW,
    14 ≤ padicValNat 3 (shiftedZ x) ∧
    (∃ y ∈ setD, y.1 = headP x) ∧
    ((shiftH (headP x).1 (headP x).2 + 1 : ℕ) : ℝ) <
      ((constA : ℝ) / constM) * ((shiftH x.1.1 x.1.2 + 1 : ℕ) : ℝ) ∧
    burstSucc^[5] (headP x) = (x.1.1 + 1, x.1.2)

/-- "`P` maps `E_W` injectively". -/
def headInjective : Prop :=
  ∀ x ∈ domEW, ∀ x' ∈ domEW, headP x = headP x' → x = x'

/-- "There are explicit finite signed vectors `k_x` with
`delta_x - delta_Px = (I - L) k_x` and `||k_x||_1 <= 8`". -/
def correctionVectors : Prop :=
  ∀ x ∈ domEW, ∃ k : State → ℝ, (Function.support k).Finite ∧
    (∀ y, delta x.1 y - delta (headP x) y = k y - pushL k y) ∧ l1norm k ≤ 8

/-- "Every nonnegative `g` in ell1 supported on `E_W` satisfies
`g - P_* g = (I - L) K_g`, `||K_g||_1 <= 8 ||g||_1` and
`sup_N ||w_N(g) - w_N(P_* g)||_2 <= 16 ||g||_1`". -/
def transport : Prop :=
  ∀ g : State → ℝ, Summable g → 0 ≤ g → (∀ x, x ∉ domEW → g x = 0) →
    ∃ Kg : State → ℝ, Summable Kg ∧ (∀ y, g y - headPush g y = Kg y - pushL Kg y) ∧
      l1norm Kg ≤ 8 * l1norm g ∧
      ∀ N : ℕ, l2norm (occupation N g - occupation N (headPush g)) ≤ 16 * l1norm g

/-- `Z = K + 3^(h+10) u` for the target `(h, u)`. -/
def targetZ (t : State) : ℕ :=
  constK + 3 ^ (t.1.1 + 10) * t.1.2

/-- `r = v2(Z) - 18`. -/
def targetR (t : State) : ℕ :=
  padicValNat 2 (targetZ t) - 18

/-- The candidate preimage `(r, Z / 2^(r+18))`. -/
def targetX (t : State) : ℕ × ℕ :=
  (targetR t, targetZ t / 2 ^ (targetR t + 18))

/-- "A target `(h, u)` has a preimage exactly when `h >= 4` and
`Z = K + 3^(h+10) u` gives `r = v2(Z) - 18 >= 2` and
`(r, Z / 2^(r+18))` in `D`; this is its unique preimage." -/
def targetPreimage : Prop :=
  ∀ t : State,
    ((∃ x ∈ domEW, headP x = t.1) ↔
      (4 ≤ t.1.1 ∧ 2 ≤ targetR t ∧ ∃ y ∈ setD, y.1 = targetX t)) ∧
    ((4 ≤ t.1.1 ∧ 2 ≤ targetR t ∧ ∃ y ∈ setD, y.1 = targetX t) →
      ∀ x ∈ domEW, headP x = t.1 → x.1 = targetX t)

/-- The full claim: the head `P` on `E_W` with its properties, injectivity,
the finite correction vectors, the positive transport and the exact
preimage description. -/
def statement : Prop :=
  headProperties ∧ headInjective ∧ correctionVectors ∧ transport ∧ targetPreimage

end Collatz.L5155
