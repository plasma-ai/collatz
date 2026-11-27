/-
Collatz/G2Divergence/L14_OddChildrenRotation/Statement.lean -- the
statement of claim L14 (odd children rotation).

Wiki claim: wiki/theory/g2_divergence/c1/L14_odd_children_rotation.
Statement field: Let C be the charter map on Z_{>=1} (C(n) = n/2 for even n, 3n+1
for odd n). For odd u in Z_{>=1}, an odd child of u is an odd
v in Z_{>=1} with 3v + 1 = 2^k u for some k >= 1 (the C-orbit of v
reaches u through even numbers only). Then: (0) if 3 | u, u has no
odd children. (1) If u == 1 (mod 3), the odd children of u are
exactly v_t = (2^{2t+2} u - 1)/3 for t = 0, 1, 2, ...; if
u == 2 (mod 3), exactly v_t = (2^{2t+1} u - 1)/3, t = 0, 1, 2, ...
(admissible exponents k are exactly those >= 1 with
2^k u == 1 (mod 3)). (2) Consecutive children satisfy
v_{t+1} = sigma(v_t) with sigma(x) = 4x + 1: the child list is the
sigma-orbit of v_0. (3) For every h >= 1, sigma is a single cycle
of length 3^h on Z/3^h. (4) For every h >= 1 and t >= 0, the 3^h
consecutive children v_t, ..., v_{t+3^h-1} realize every residue
class mod 3^h exactly once -- zero-error equidistribution,
uniformly in u and t. (R) (Depth-D rigidity.) For D >= 1, the
shape of the depth-D backward C-tree of m -- the rooted tree with
edges typed E (x -> 2x) and O (x -> (x-1)/3) -- is determined by
m mod 2*3^{J(D)} with J(D) = 1 + floor((D-1)/2). Sufficiency is
proved; minimality of the modulus in the 2*3^j scale is not
claimed in general and is machine-witnessed for D <= 6. [map: C]

Rendering notes:

* Numbers are `ℕ`; the domain Z_{>=1} is the explicit side condition
  `1 ≤ _` on every u, v, m, m'. The charter map C enters only through
  the card's own defining equation: `IsOddChild u v` is "odd v >= 1
  with 3v + 1 = 2^k u for some k >= 1", the parenthetical "the C-orbit
  of v reaches u through even numbers only" being the card's gloss of
  that equation.
* Every clause quantifies over odd u >= 1. Clause (0) is `3 ∣ u`;
  clause (1) is stated per residue (`u % 3 = 1`, `u % 3 = 2`) with
  `child e u t = (2^(e + 2t) u - 1)/3` (ℕ division, exact on the
  children) and e = 2 resp. 1, and its parenthetical on admissible
  exponents as the equivalence "some odd v >= 1 has 3v + 1 = 2^k u
  iff 2^k u % 3 = 1" for every k >= 1. Clauses (2) and (4) are stated
  for odd u >= 1 with `¬ 3 ∣ u` (the only u with children), with
  `eps u` the starting exponent 2 resp. 1.
* Clause (3) is "for every residue x, the least period of
  `sigmaMod h` at x is exactly 3^h" -- every orbit of the affine map
  `x ↦ 4x + 1` on `ZMod (3^h)` is a cycle of length 3^h, i.e. one
  cycle through all of Z/3^h. Clause (4) is "for every residue r
  there is exactly one index i < 3^h with v_{t+i} == r (mod 3^h)".
* Clause (R): the depth-D backward tree is rendered as its set of
  typed path words (`shape D m`): words over the letters E, O of
  length at most D, read from the root outward, for which the walk
  from m exists, an E-edge being `x ↦ 2x` and an O-edge being
  `x ↦ y` with `y` odd, `y >= 1`, `3y + 1 = x` (so y = (x-1)/3, the
  C-preimage). A rooted tree with typed edges, at most one edge of
  each type below a node, is determined up to isomorphism by this
  set. "Determined by m mod 2*3^{J(D)}" is `Nat.ModEq` of m, m' (both
  >= 1) at that modulus implying equal shapes; only sufficiency is
  stated for the general modulus, as the card claims. The card's
  "machine-witnessed for D <= 6" is rendered as a further conjunct for
  each 1 ≤ D ≤ 6 (the filed review's leg witnesses D = 1 as well as
  D = 2..6): some m, m' ≥ 1 agree modulo the next smaller modulus
  2*3^{J(D)-1} yet have different depth-D shapes. This is the first
  failing step of the 2*3^j scale, which is what the evidence's
  witness loop exhibits.
-/
import Mathlib.Data.ZMod.Basic
import Mathlib.Dynamics.PeriodicPts.Defs

namespace Collatz.L14

/-- An odd child of `u`: an odd `v ≥ 1` with `3 v + 1 = 2 ^ k * u`
for some `k ≥ 1`. -/
def IsOddChild (u v : ℕ) : Prop :=
  1 ≤ v ∧ Odd v ∧ ∃ k : ℕ, 1 ≤ k ∧ 3 * v + 1 = 2 ^ k * u

/-- The `t`-th child of `u` for starting exponent `e`:
`(2 ^ (e + 2 t) * u - 1) / 3`. -/
def child (e u t : ℕ) : ℕ :=
  (2 ^ (e + 2 * t) * u - 1) / 3

/-- The starting exponent `eps(u)`: 2 for `u ≡ 1 (mod 3)`, else 1. -/
def eps (u : ℕ) : ℕ :=
  if u % 3 = 1 then 2 else 1

/-- The rotation `sigma(x) = 4 x + 1` on `Z/3^h`. -/
def sigmaMod (h : ℕ) (x : ZMod (3 ^ h)) : ZMod (3 ^ h) :=
  4 * x + 1

/-- The edge types of the backward tree: `E` (`x ↦ 2 x`) and `O`
(`x ↦ (x - 1) / 3`). -/
inductive Edge : Type
  | E : Edge
  | O : Edge

/-- One backward step of type `e` from `x` to `y`: `E` is `y = 2 x`;
`O` is `y` odd, `y ≥ 1`, `3 y + 1 = x`. -/
def Edge.Step : Edge → ℕ → ℕ → Prop
  | Edge.E, x, y => y = 2 * x
  | Edge.O, x, y => 1 ≤ y ∧ Odd y ∧ 3 * y + 1 = x

/-- The walk from `x` along a path word (read from the root outward)
ends at `y`. -/
def Walk : ℕ → List Edge → ℕ → Prop
  | x, [], y => y = x
  | x, e :: w, y => ∃ z : ℕ, e.Step x z ∧ Walk z w y

/-- The shape of the depth-`D` backward tree of `m`: its set of typed
path words of length at most `D`. -/
def shape (D m : ℕ) : Set (List Edge) :=
  {w | w.length ≤ D ∧ ∃ y : ℕ, Walk m w y}

/-- `J(D) = 1 + floor((D - 1) / 2)`. -/
def J (D : ℕ) : ℕ :=
  1 + (D - 1) / 2

/-- The statement of claim L14. -/
def statement : Prop :=
  -- (0)
  (∀ u : ℕ, 1 ≤ u → Odd u → 3 ∣ u → ∀ v : ℕ, ¬ IsOddChild u v) ∧
  -- (1), u ≡ 1 (mod 3)
  (∀ u : ℕ, 1 ≤ u → Odd u → u % 3 = 1 →
    (∀ v : ℕ, IsOddChild u v ↔ ∃ t : ℕ, v = child 2 u t) ∧
    (∀ k : ℕ, 1 ≤ k →
      ((∃ v : ℕ, 1 ≤ v ∧ Odd v ∧ 3 * v + 1 = 2 ^ k * u) ↔ 2 ^ k * u % 3 = 1))) ∧
  -- (1), u ≡ 2 (mod 3)
  (∀ u : ℕ, 1 ≤ u → Odd u → u % 3 = 2 →
    (∀ v : ℕ, IsOddChild u v ↔ ∃ t : ℕ, v = child 1 u t) ∧
    (∀ k : ℕ, 1 ≤ k →
      ((∃ v : ℕ, 1 ≤ v ∧ Odd v ∧ 3 * v + 1 = 2 ^ k * u) ↔ 2 ^ k * u % 3 = 1))) ∧
  -- (2)
  (∀ u : ℕ, 1 ≤ u → Odd u → ¬ 3 ∣ u → ∀ t : ℕ,
    child (eps u) u (t + 1) = 4 * child (eps u) u t + 1) ∧
  -- (3)
  (∀ h : ℕ, 1 ≤ h → ∀ x : ZMod (3 ^ h),
    Function.minimalPeriod (sigmaMod h) x = 3 ^ h) ∧
  -- (4)
  (∀ h : ℕ, 1 ≤ h → ∀ u : ℕ, 1 ≤ u → Odd u → ¬ 3 ∣ u → ∀ t : ℕ,
    ∀ r : ZMod (3 ^ h), ∃! i : Fin (3 ^ h),
      ((child (eps u) u (t + i) : ℕ) : ZMod (3 ^ h)) = r) ∧
  -- (R)
  (∀ D : ℕ, 1 ≤ D → ∀ m m' : ℕ, 1 ≤ m → 1 ≤ m' →
    m ≡ m' [MOD 2 * 3 ^ J D] → shape D m = shape D m') ∧
  -- (R), machine-witnessed minimality for D ≤ 6
  (∀ D : ℕ, 1 ≤ D → D ≤ 6 → ∃ m m' : ℕ, 1 ≤ m ∧ 1 ≤ m' ∧
    m ≡ m' [MOD 2 * 3 ^ (J D - 1)] ∧ shape D m ≠ shape D m')

end Collatz.L14
