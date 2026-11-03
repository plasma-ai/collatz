/-
Collatz/G2Divergence/L790_UnitSkipWallIdentity/Statement.lean -- the
statement of claim L790 (unit skip wall identity).

Wiki claim: wiki/theory/g2_divergence/L790_unit_skip_wall_identity.
Statement field: For a bi-infinite sequence over any commutative ring, put
S_(m,n)=det(theta_(n+j-i))_(0<=i,j<=m) for m>=0,
S_(-1,n)=1 and S_(m,n)=0 for m<-1. Fix m>=2 and n. Write
d=S_(m,n), c=S_(m-1,n), b_j=S_(m-2,n+j),
a_j=S_(m-3,n+j), and t=S_(m-4,n). Then the polynomial identity
a_(-1) a_1 d = -t c^2 - b_0^3 + 2 a_0 b_0 c
  + b_(-1)^2 b_2 + b_(-2) b_1^2 - b_0 b_(-2) b_2
holds, including at zero or nonunit b_0. In Z/(2^q), q>=1,
whenever a_(-1) and a_1 are odd it uniquely determines d from
the displayed earlier-row residues using only unit inversions.
The ordinary Desnanot-Jacobi branch determines d when b_0 is odd.
Together these are radius-four rules independent of m,n and every
conductor/order, for precisely their stated unit conditions. They
determine d mod 2^q and min(v_2(d),q), with the latter capped at q
when d=0, but do not distinguish exact integer zero from a nonzero
multiple of 2^q. No completeness claim for all nonunit pivots is made.

Rendering notes:

* "A bi-infinite sequence over any commutative ring" is
  `θ : ℤ → R` for every `R : Type u` with `[CommRing R]`. The claim
  surface instantiates `wallIdentity` at `Type` (universe 0), since the
  axiom audit requires a universe-monomorphic `statement`; the proof of
  `wallIdentity` is universe-polymorphic. `S_(m,n)` is `wallS θ m n` with `m n : ℤ`: the
  determinant of the `(m+1) × (m+1)` matrix `θ (n + j - i)` (row `i`,
  column `j`, `0 ≤ i, j ≤ m`) for `m ≥ 0`, `1` at `m = -1` and `0`
  below.
* The identity (`wallIdentity`) is stated with no hypothesis on `b_0`,
  for every `m ≥ 2` and every `n : ℤ`; `d, c, b_j, a_j, t` are local
  `let`s transcribing the card's names, and its right side is
  `skipRHS t c a_0 b_(-2) b_(-1) b_0 b_1 b_2`.
* "The displayed earlier-row residues" are the `4 × 5` window
  `frame θ m n k l = S_(m-1-k, n-2+l)` (`k < 4`, `l < 5`): rows
  `m-1, ..., m-4` and columns `n-2, ..., n+2`, every entry within
  Chebyshev distance four of `(m, n)`. In it `c = w 0 2`,
  `c_(-1) = w 0 1`, `c_1 = w 0 3` (with `c_j = S_(m-1,n+j)` as in the
  proof), `b_j = w 1 (j+2)`, `a_j = w 2 (j+2)`, `t = w 3 2`.
* The skip rule `skipRule q w = (a_(-1) a_1)⁻¹ * skipNum w` and the
  ordinary Desnanot-Jacobi rule
  `ordinaryRule q w = b_0⁻¹ * (c^2 - c_(-1) c_1)` read only the window
  `w`; they take no `m`, `n`, conductor or order parameter, which is
  the "independent of m,n and every conductor/order" reading, and the
  window is the radius-four reading. `⁻¹` is `ZMod`'s inverse, which is
  the unit inverse on units (`ZMod.inv_mul_of_unit`); each branch part
  also asserts that the inverted denominator is a unit.
* "Odd" for a residue `x : ZMod (2^q)` is `Odd x.val`. "Uniquely
  determines d ... using only unit inversions" (`skipBranch`) is: the
  denominator `a_(-1) a_1` is a unit, the skip rule returns `d`, and
  every `x` with `a_(-1) a_1 x = skipNum` equals `d`. The ordinary
  branch (`ordinaryBranch`) is the same with `b_0` and
  `c^2 - c_(-1) c_1` (Desnanot-Jacobi: `b_0 d = c^2 - c_(-1) c_1`).
* "For precisely their stated unit conditions" (`unitConditions`): in
  `ZMod (2^q)`, `q ≥ 1`, `x` is a unit iff `x` is odd, and `x y` is a
  unit iff both are odd; so each rule inverts a unit exactly when its
  stated condition holds. The combined local rule `frameRule q`
  (ordinary branch first) returns a value exactly when `b_0` is odd
  or `a_(-1), a_1` are both odd, and that value is `d`
  (`localRule`).
* "They determine d mod 2^q and min(v_2(d),q)" (`integerDecoding`):
  for an integer sequence, the local rule applied to the window of
  residues `S_(·,·) mod 2^q` returns the residue of `d`, and the
  capped valuation `capVal q d` (`q` at `d = 0`, else
  `min(v_2(d), q)`) equals `resVal q` of that returned residue.
  "Do not distinguish exact integer zero from a nonzero multiple of
  2^q" (`zeroUndetermined`): no function of the residue mod `2^q`
  returns the exact-zero flag `[d = 0]` for every integer `d`.
* "No completeness claim for all nonunit pivots is made" asserts
  nothing and is not rendered.
-/
import Mathlib

namespace Collatz.L790

universe u

/-- `S_(m,n)`: `det(theta_(n+j-i))_(0 ≤ i,j ≤ m)` for `m ≥ 0`,
`S_(-1,n) = 1` and `S_(m,n) = 0` for `m < -1`. -/
def wallS {R : Type u} [CommRing R] (θ : ℤ → R) (m n : ℤ) : R :=
  if 0 ≤ m then Matrix.det (fun i j : Fin (m.toNat + 1) => θ (n + j - i))
  else if m = -1 then 1 else 0

/-- The right side
`-t c^2 - b_0^3 + 2 a_0 b_0 c + b_(-1)^2 b_2 + b_(-2) b_1^2 - b_0 b_(-2) b_2`. -/
def skipRHS {R : Type u} [CommRing R] (t c a₀ bm₂ bm₁ b₀ b₁ b₂ : R) : R :=
  -t * c ^ 2 - b₀ ^ 3 + 2 * a₀ * b₀ * c + bm₁ ^ 2 * b₂ + bm₂ * b₁ ^ 2 -
    b₀ * bm₂ * b₂

/-- The displayed earlier-row window `S_(m-1-k, n-2+l)`, `k < 4`,
`l < 5`: rows `m-1, ..., m-4`, columns `n-2, ..., n+2`. -/
def frame {R : Type u} [CommRing R] (θ : ℤ → R) (m n : ℤ) : Fin 4 → Fin 5 → R :=
  fun k l => wallS θ (m - 1 - k) (n - 2 + l)

/-- The skip numerator `skipRHS t c a_0 b_(-2) b_(-1) b_0 b_1 b_2`
read from the window. -/
def skipNum {R : Type u} [CommRing R] (w : Fin 4 → Fin 5 → R) : R :=
  skipRHS (w 3 2) (w 0 2) (w 2 2) (w 1 0) (w 1 1) (w 1 2) (w 1 3) (w 1 4)

/-- The skip denominator `a_(-1) a_1` read from the window. -/
def skipDen {R : Type u} [CommRing R] (w : Fin 4 → Fin 5 → R) : R :=
  w 2 1 * w 2 3

/-- The Desnanot-Jacobi numerator `c^2 - c_(-1) c_1` read from the
window. -/
def ordinaryNum {R : Type u} [CommRing R] (w : Fin 4 → Fin 5 → R) : R :=
  w 0 2 ^ 2 - w 0 1 * w 0 3

/-- The skip rule `(a_(-1) a_1)⁻¹ * skipNum` in `Z/(2^q)`. -/
def skipRule (q : ℕ) (w : Fin 4 → Fin 5 → ZMod (2 ^ q)) : ZMod (2 ^ q) :=
  (skipDen w)⁻¹ * skipNum w

/-- The ordinary Desnanot-Jacobi rule `b_0⁻¹ * (c^2 - c_(-1) c_1)` in
`Z/(2^q)`. -/
def ordinaryRule (q : ℕ) (w : Fin 4 → Fin 5 → ZMod (2 ^ q)) : ZMod (2 ^ q) :=
  (w 1 2)⁻¹ * ordinaryNum w

/-- The combined radius-four local rule: the ordinary branch when `b_0`
is odd, else the skip branch when `a_(-1)` and `a_1` are odd, else no
value. -/
def frameRule (q : ℕ) (w : Fin 4 → Fin 5 → ZMod (2 ^ q)) : Option (ZMod (2 ^ q)) :=
  if Odd (w 1 2).val then some (ordinaryRule q w)
  else if Odd (w 2 1).val ∧ Odd (w 2 3).val then some (skipRule q w)
  else none

/-- The capped valuation `min(v_2(d), q)`, capped at `q` when `d = 0`. -/
def capVal (q : ℕ) (d : ℤ) : ℕ :=
  if d = 0 then q else min (padicValInt 2 d) q

/-- The capped valuation read from a residue mod `2^q`. -/
def resVal (q : ℕ) (x : ZMod (2 ^ q)) : ℕ :=
  if x = 0 then q else min (padicValNat 2 x.val) q

/-- "Fix m>=2 and n ... Then the polynomial identity
a_(-1) a_1 d = -t c^2 - b_0^3 + 2 a_0 b_0 c + b_(-1)^2 b_2 + b_(-2) b_1^2
- b_0 b_(-2) b_2 holds, including at zero or nonunit b_0", over any
commutative ring. -/
def wallIdentity : Prop :=
  ∀ (R : Type u) [CommRing R] (θ : ℤ → R) (m n : ℤ), 2 ≤ m →
    let d := wallS θ m n
    let c := wallS θ (m - 1) n
    let b : ℤ → R := fun j => wallS θ (m - 2) (n + j)
    let a : ℤ → R := fun j => wallS θ (m - 3) (n + j)
    let t := wallS θ (m - 4) n
    a (-1) * a 1 * d = skipRHS t c (a 0) (b (-2)) (b (-1)) (b 0) (b 1) (b 2)

/-- "In Z/(2^q), q>=1, whenever a_(-1) and a_1 are odd it uniquely
determines d from the displayed earlier-row residues using only unit
inversions." -/
def skipBranch : Prop :=
  ∀ q : ℕ, 1 ≤ q → ∀ (θ : ℤ → ZMod (2 ^ q)) (m n : ℤ), 2 ≤ m →
    Odd (wallS θ (m - 3) (n - 1)).val → Odd (wallS θ (m - 3) (n + 1)).val →
      IsUnit (skipDen (frame θ m n)) ∧ skipRule q (frame θ m n) = wallS θ m n ∧
        ∀ x : ZMod (2 ^ q), skipDen (frame θ m n) * x = skipNum (frame θ m n) →
          x = wallS θ m n

/-- "The ordinary Desnanot-Jacobi branch determines d when b_0 is
odd." -/
def ordinaryBranch : Prop :=
  ∀ q : ℕ, 1 ≤ q → ∀ (θ : ℤ → ZMod (2 ^ q)) (m n : ℤ), 2 ≤ m →
    Odd (wallS θ (m - 2) n).val →
      IsUnit (frame θ m n 1 2) ∧ ordinaryRule q (frame θ m n) = wallS θ m n ∧
        ∀ x : ZMod (2 ^ q), frame θ m n 1 2 * x = ordinaryNum (frame θ m n) →
          x = wallS θ m n

/-- "For precisely their stated unit conditions": in `Z/(2^q)`,
`q ≥ 1`, a residue is a unit iff it is odd, and a product of two
residues is a unit iff both are odd. -/
def unitConditions : Prop :=
  ∀ q : ℕ, 1 ≤ q → ∀ x y : ZMod (2 ^ q),
    (IsUnit x ↔ Odd x.val) ∧ (IsUnit (x * y) ↔ Odd x.val ∧ Odd y.val)

/-- "Together these are radius-four rules independent of m,n and every
conductor/order, for precisely their stated unit conditions": the
window rule `frameRule q` returns a value exactly when `b_0` is odd or
`a_(-1), a_1` are odd, and the value is `d`. -/
def localRule : Prop :=
  ∀ q : ℕ, 1 ≤ q → ∀ (θ : ℤ → ZMod (2 ^ q)) (m n : ℤ), 2 ≤ m →
    ((frameRule q (frame θ m n)).isSome ↔
      Odd (wallS θ (m - 2) n).val ∨
        (Odd (wallS θ (m - 3) (n - 1)).val ∧ Odd (wallS θ (m - 3) (n + 1)).val)) ∧
    ∀ x : ZMod (2 ^ q), frameRule q (frame θ m n) = some x → x = wallS θ m n

/-- "They determine d mod 2^q and min(v_2(d),q), with the latter capped
at q when d=0": on an integer sequence, the local rule applied to the
residues of the window returns `d mod 2^q`, and the capped valuation of
`d` is read from it. -/
def integerDecoding : Prop :=
  ∀ q : ℕ, 1 ≤ q → ∀ (θ : ℤ → ℤ) (m n : ℤ), 2 ≤ m → ∀ x : ZMod (2 ^ q),
    frameRule q (fun k l => ((frame θ m n k l : ℤ) : ZMod (2 ^ q))) = some x →
      ((wallS θ m n : ℤ) : ZMod (2 ^ q)) = x ∧ capVal q (wallS θ m n) = resVal q x

/-- "... but do not distinguish exact integer zero from a nonzero
multiple of 2^q": no function of the residue mod `2^q` is the exact-zero
flag. -/
def zeroUndetermined : Prop :=
  ∀ q : ℕ, 1 ≤ q →
    ¬ ∃ f : ZMod (2 ^ q) → Bool, ∀ d : ℤ, f (d : ZMod (2 ^ q)) = decide (d = 0)

/-- The full claim: the universal four-row identity, the skip and
ordinary branches in `Z/(2^q)`, their unit conditions, the combined
radius-four rule, the integer residue and capped-valuation decoding, and
the undetermined exact-zero flag. -/
def statement : Prop :=
  wallIdentity.{0} ∧ skipBranch ∧ ordinaryBranch ∧ unitConditions ∧ localRule ∧
    integerDecoding ∧ zeroUndetermined

end Collatz.L790
