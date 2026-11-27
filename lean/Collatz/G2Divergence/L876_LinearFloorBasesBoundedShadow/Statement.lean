/-
Collatz/G2Divergence/L876_LinearFloorBasesBoundedShadow/Statement.lean -- the
statement of claim L876 (linear-floor bases and the bounded shadow).

Wiki claim: wiki/theory/g2_divergence/L876_linear_floor_bases_bounded_shadow.
Statement field: Let T(x)=(3x+1)/2 for odd positive integers x and T(x)=x/2
for even positive integers x. For a positive integer n put z_t=T^t(n) and
suppose z_t tends to infinity. Write W(t)=log_2 z_t and
g=liminf_(t->infinity) W(t)/t; then 0<=g<=log_2(3/2). For real c>0
let U_c be the set of times u>=0 with z_(u+s)>=2^(cs) z_u for every
s>=0.
(a) If c>g then U_c is empty. If 0<c<g then z_u is odd at every u
in U_c, and liminf_(T->infinity) T^(-1) #(U_c intersect [0,T)) is at
least (g-c)/(log_2(3/2)-c), which is positive.
(b) Let c>0 and u in U_c. Then the sum of 1/z_(u+s) over s>=0 is at
most 2^c/((2^c-1)z_u). For every t>=u the product P_t of
1+1/(3z_s) over the times s>=t with z_s odd converges; put
r_t=z_t(P_t-1). Then 0<r_u<=K_c exp(K_c/z_u), where
K_c=2^c/(3(2^c-1)), and for every N>=0
z_(u+N)+r_(u+N)=(z_u+r_u)3^(O_u(N))/2^N, where O_u(N) counts the
odd z_(u+s) with 0<=s<N. Moreover r_u is the sum of the convergent
real series of 2^(e_j)/3^(j+1) over j>=0, where e_0<e_1<... are the
offsets s>=0 at which z_(u+s) is odd.
(c) If moreover some integer B>=2 satisfies v_2(z_t+1)<=B at every
odd z_t, then g<=(B/(B+1))log_2 3-1. Thus a positive divergent orbit
with bounded odd-point depth either has g=0, and then U_c is empty
for every c>0, or has g>0, and then for every c with 0<c<g the
bounds of (b) hold at every time of U_c, a set of positive lower
density. No orbit is excluded.
[map: shortcut T; positive divergent orbit; time counts every step]

Rendering notes:

* `T` is the Core shortcut map `collatzT`; `z_t` is `orbit n t`, the
  natural number `collatzT^[t] n`, with `0 < n`. "`z_t` tends to
  infinity" is `Filter.Tendsto (orbit n) atTop atTop` on ℕ.
* `W(t)` is `Real.logb 2 (z_t)` and `g` is `growthRate n`, the
  `Filter.liminf` in ℝ of `W(t) / t` along `atTop` (the `t = 0` term
  is Lean's `x / 0 = 0`, which no liminf sees).
* `U_c` is `linearFloorSet n c`, defined for every real `c` with the
  real power `2 ^ (c * s)`. Part (a)'s emptiness is stated for every
  real `c > g`; since `g ≥ 0` this covers exactly the card's `c > 0`
  case and drops no condition.
* `#(U_c ∩ [0,T))` is `floorCount n c T`, `Nat.count` of membership
  below `T`; the lower density is `lowerDensity n c`, the `liminf` of
  `floorCount n c T / T` (again `T = 0` gives `0`).
* `P_t` is `shadowProduct n t`, the `tprod` over all offsets `s ≥ 0`
  of `shadowFactor n (t + s)`, which is `1 + 1 / (3 z_(t+s))` at an odd
  value and `1` at an even one: the product over the odd times `s ≥ t`
  with the even times contributing the factor `1`. "Converges" is
  `Multipliable` of that factor sequence (its value is at least `1`, so
  it is a nonzero limit).
* `r_t` is `shadowError n t`, `K_c` is `shadowConst c`, `O_u(N)` is
  `oddCount n u N` (`Nat.count` of the odd offsets below `N`), and
  `e_j` is `oddOffset n u j`, the `j`-th odd offset `Nat.nth`. The
  series is `HasSum` of `j ↦ 2 ^ e_j / 3 ^ (j + 1)` with value `r_u`:
  convergence together with its sum.
* "The sum of `1/z_(u+s)` is at most" is stated as summability together
  with the `tsum` bound.
* (b) is stated at every real `c > 0` and every `u ∈ U_c`
  (`shadowBounds`). (c) quantifies over every natural `B ≥ 2`, and
  `v_2` is `padicValNat 2`. Its "Thus" dichotomy is stated under the
  same ceiling: either `g = 0` and every `U_c` with `c > 0` is empty,
  or `g > 0` and for every `0 < c < g` the bounds `shadowBounds` hold
  at every member of `U_c` and the lower density of `U_c` is positive.
* "No orbit is excluded" asserts nothing mathematical: it records that
  the claim derives no contradiction, so it has no Lean counterpart.
-/
import Mathlib
import Collatz.Core

namespace Collatz.L876

open Filter

/-- `z_t = T^t(n)`: the shortcut orbit of `n` at time `t`. -/
def orbit (n t : ℕ) : ℕ :=
  collatzT^[t] n

/-- `W(t) = log_2 z_t`. -/
noncomputable def logOrbit (n t : ℕ) : ℝ :=
  Real.logb 2 (orbit n t)

/-- `g = liminf_(t->infinity) W(t)/t`. -/
noncomputable def growthRate (n : ℕ) : ℝ :=
  liminf (fun t : ℕ => logOrbit n t / t) atTop

/-- `U_c`: the times `u` with `z_(u+s) ≥ 2^(cs) z_u` for every `s ≥ 0`. -/
def linearFloorSet (n : ℕ) (c : ℝ) : Set ℕ :=
  {u | ∀ s : ℕ, (2 : ℝ) ^ (c * s) * orbit n u ≤ orbit n (u + s)}

/-- `#(U_c ∩ [0,T))`. -/
noncomputable def floorCount (n : ℕ) (c : ℝ) (T : ℕ) : ℕ := by
  classical
  exact Nat.count (fun u => u ∈ linearFloorSet n c) T

/-- `liminf_(T->infinity) T^(-1) #(U_c ∩ [0,T))`. -/
noncomputable def lowerDensity (n : ℕ) (c : ℝ) : ℝ :=
  liminf (fun T : ℕ => (floorCount n c T : ℝ) / T) atTop

/-- The factor of `P_t` at time `s`: `1 + 1/(3 z_s)` if `z_s` is odd,
and `1` otherwise. -/
noncomputable def shadowFactor (n s : ℕ) : ℝ :=
  if Odd (orbit n s) then 1 + 1 / (3 * (orbit n s : ℝ)) else 1

/-- `P_t`: the product of `1 + 1/(3 z_s)` over the odd times `s ≥ t`. -/
noncomputable def shadowProduct (n t : ℕ) : ℝ :=
  ∏' s : ℕ, shadowFactor n (t + s)

/-- `r_t = z_t (P_t - 1)`. -/
noncomputable def shadowError (n t : ℕ) : ℝ :=
  orbit n t * (shadowProduct n t - 1)

/-- `K_c = 2^c / (3 (2^c - 1))`. -/
noncomputable def shadowConst (c : ℝ) : ℝ :=
  (2 : ℝ) ^ c / (3 * ((2 : ℝ) ^ c - 1))

/-- `O_u(N)`: the number of odd `z_(u+s)` with `0 ≤ s < N`. -/
def oddCount (n u N : ℕ) : ℕ :=
  Nat.count (fun s => Odd (orbit n (u + s))) N

/-- `e_j`: the `j`-th offset `s ≥ 0` (from `0`) at which `z_(u+s)` is
odd. -/
noncomputable def oddOffset (n u j : ℕ) : ℕ :=
  Nat.nth (fun s => Odd (orbit n (u + s))) j

/-- "`0 ≤ g ≤ log_2(3/2)`". -/
def growthRange (n : ℕ) : Prop :=
  0 ≤ growthRate n ∧ growthRate n ≤ Real.logb 2 (3 / 2)

/-- (a), first part: "If `c > g` then `U_c` is empty". -/
def floorEmpty (n : ℕ) : Prop :=
  ∀ c : ℝ, growthRate n < c → linearFloorSet n c = ∅

/-- (a), second part: "If `0 < c < g` then `z_u` is odd at every `u` in
`U_c`, and [the lower density of `U_c`] is at least
`(g-c)/(log_2(3/2)-c)`, which is positive". -/
def floorDense (n : ℕ) : Prop :=
  ∀ c : ℝ, 0 < c → c < growthRate n →
    (∀ u ∈ linearFloorSet n c, Odd (orbit n u)) ∧
    (growthRate n - c) / (Real.logb 2 (3 / 2) - c) ≤ lowerDensity n c ∧
    0 < (growthRate n - c) / (Real.logb 2 (3 / 2) - c)

/-- The bounds of (b) at a time `u` and slope `c`: the reciprocal sum, the
convergence of every `P_t` with `t ≥ u`, the bound on `r_u`, the shadow
cocycle, and the series for `r_u`. -/
def shadowBounds (n : ℕ) (c : ℝ) (u : ℕ) : Prop :=
  (Summable (fun s : ℕ => 1 / (orbit n (u + s) : ℝ)) ∧
    ∑' s : ℕ, 1 / (orbit n (u + s) : ℝ) ≤
      (2 : ℝ) ^ c / (((2 : ℝ) ^ c - 1) * orbit n u)) ∧
  (∀ t : ℕ, u ≤ t → Multipliable (fun s : ℕ => shadowFactor n (t + s))) ∧
  (0 < shadowError n u ∧
    shadowError n u ≤ shadowConst c * Real.exp (shadowConst c / orbit n u)) ∧
  (∀ N : ℕ, (orbit n (u + N) : ℝ) + shadowError n (u + N) =
    ((orbit n u : ℝ) + shadowError n u) * 3 ^ oddCount n u N / 2 ^ N) ∧
  HasSum (fun j : ℕ => (2 : ℝ) ^ oddOffset n u j / 3 ^ (j + 1)) (shadowError n u)

/-- (b): "Let `c > 0` and `u` in `U_c`. Then ..." -/
def floorShadow (n : ℕ) : Prop :=
  ∀ c : ℝ, 0 < c → ∀ u ∈ linearFloorSet n c, shadowBounds n c u

/-- (c): "If moreover some integer `B ≥ 2` satisfies `v_2(z_t+1) ≤ B` at
every odd `z_t`, then `g ≤ (B/(B+1)) log_2 3 - 1`", with its "Thus"
dichotomy. -/
def depthCeiling (n : ℕ) : Prop :=
  ∀ B : ℕ, 2 ≤ B →
    (∀ t : ℕ, Odd (orbit n t) → padicValNat 2 (orbit n t + 1) ≤ B) →
    growthRate n ≤ (B / (B + 1) : ℝ) * Real.logb 2 3 - 1 ∧
    ((growthRate n = 0 ∧ ∀ c : ℝ, 0 < c → linearFloorSet n c = ∅) ∨
      (0 < growthRate n ∧ ∀ c : ℝ, 0 < c → c < growthRate n →
        (∀ u ∈ linearFloorSet n c, shadowBounds n c u) ∧ 0 < lowerDensity n c))

/-- The full claim: on every positive divergent shortcut orbit, the range
of `g`, parts (a), (b) and (c). -/
def statement : Prop :=
  ∀ n : ℕ, 0 < n → Tendsto (orbit n) atTop atTop →
    growthRange n ∧ floorEmpty n ∧ floorDense n ∧ floorShadow n ∧ depthCeiling n

end Collatz.L876
