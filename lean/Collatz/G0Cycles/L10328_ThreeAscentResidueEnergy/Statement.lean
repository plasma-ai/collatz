/-
Collatz/G0Cycles/L10328_ThreeAscentResidueEnergy/Statement.lean -- the
statement of claim L10328 (three-ascent residue energy).

Wiki claim: wiki/theory/g0_cycles/L10328_three_ascent_residue_energy.
Statement field: For integers a,b>=1 and e,f>=2 set P=3^(a+b+2),
B=2^(b+e+f),
C=3^(b+1)(2^(e-1)-1)+(2^(f-1)-1)2^(b+e).
For c>=0 let v_c be the least positive residue of -C/P modulo M_c=B*2^c
and w_c=(P*v_c+C)/M_c. Put R_c=(3/2)^(b+c-2a)/v_c^2 and J_c=R_c^5*w_c^3.
Then J_(c+1)<=243 J_c/256, strictly at a residue lift.
For c>=1, any positive integer solution P*v+C=M_c*w with v>=B/16
satisfies J=R^5*w^3<1, hence R=(3/2)^(b+c-2a)/v^2<1.
Writing r=v_0, W=w_0, ell=v_2(W), L10318 is equivalent to:
whenever ell>=1 and d=b+ell-2a>0, 3^d<=2^d*r^2.
Any failure of this equivalent assertion produces a failure with
0<r<B/16 and 3 not dividing r.

Rendering notes:

* All of a, b, e, f, c, v, w are natural numbers with the card's
  bounds as hypotheses (`1 ≤ a`, `1 ≤ b`, `2 ≤ e`, `2 ≤ f`); the
  natural subtractions `e - 1`, `f - 1` in `C` are exact for these
  bounds (the powers are at least 1).
* "The least positive residue of -C/P modulo M" is the least positive
  `x` with `M ∣ P * x + C` (`vRes`, via `sInf`); `P` is coprime to `M`,
  so this is the least positive representative of the class of -C/P.
  `w_c` is `(P v_c + C) / M_c` (`wQuot`, exact division).
* `R_c` and `J_c` are rational numbers; the power `(3/2)^(b+c-2a)` is
  an integer power (`ratioR`, `energyJ` take the pair `(v, w)` so that
  they also serve the arbitrary-solution part).
* "Strictly at a residue lift": a lift is `v_(c+1) ≠ v_c` (the other
  case is `v_(c+1) = v_c`); the strict inequality is asserted there.
* "v >= B/16" is `B ≤ 16 * v`; "0 < r < B/16" is `0 < r ∧ 16 * r < B`.
* L10318 is restated verbatim as `l10318Holds a b e f`: for the
  given `(a, b, e, f)`, every positive `c` with `b + c > 2 a` has
  `v_0(c)^2 ≥ (3/2)^(b+c-2a)`, where the L10318 residue `v0` for the
  extension `c` is this card's `v_c`. The equivalence with the tail
  valuation assertion is stated for every parameter tuple
  `(a, b, e, f)` separately, which implies the global equivalence.
* The tail valuation assertion (V) is `tailValuation a b e f` with
  `r = v_0`, `W = w_0`, `ell = padicValNat 2 W`, `d = b + ell - 2a`
  (natural subtraction, guarded by `2a < b + ell`).
* "Any failure of this equivalent assertion produces a failure with
  0<r<B/16 and 3 not dividing r": a parameter tuple at which (V)
  fails yields a first-run length `a' ≥ 1` (same `b, e, f`) at which
  (V) fails with `0 < r' < B/16` and `3 ∤ r'`.
-/
import Mathlib

namespace Collatz.L10328

/-- `P = 3^(a+b+2)`. -/
def srcP (a b : ℕ) : ℕ := 3 ^ (a + b + 2)

/-- `B = 2^(b+e+f)`. -/
def srcB (b e f : ℕ) : ℕ := 2 ^ (b + e + f)

/-- `C = 3^(b+1)(2^(e-1)-1) + (2^(f-1)-1) 2^(b+e)`. -/
def srcC (b e f : ℕ) : ℕ :=
  3 ^ (b + 1) * (2 ^ (e - 1) - 1) + (2 ^ (f - 1) - 1) * 2 ^ (b + e)

/-- `M_c = B * 2^c`. -/
def srcM (b e f c : ℕ) : ℕ := srcB b e f * 2 ^ c

/-- `v_c`: the least positive residue of `-C/P` modulo `M_c`, the least
positive `x` with `M_c ∣ P x + C`. -/
noncomputable def vRes (a b e f c : ℕ) : ℕ :=
  sInf {x : ℕ | 0 < x ∧ srcM b e f c ∣ srcP a b * x + srcC b e f}

/-- `w_c = (P v_c + C) / M_c`. -/
noncomputable def wQuot (a b e f c : ℕ) : ℕ :=
  (srcP a b * vRes a b e f c + srcC b e f) / srcM b e f c

/-- `R = (3/2)^(b+c-2a) / v^2`. -/
noncomputable def ratioR (a b c v : ℕ) : ℚ :=
  (3 / 2 : ℚ) ^ ((b : ℤ) + c - 2 * a) / (v : ℚ) ^ 2

/-- `J = R^5 * w^3`. -/
noncomputable def energyJ (a b c v w : ℕ) : ℚ :=
  ratioR a b c v ^ 5 * (w : ℚ) ^ 3

/-- The claim L10318 for the parameters `(a, b, e, f)`: every positive
extension `c` with `b + c > 2a` has `v_0^2 ≥ (3/2)^(b+c-2a)`. -/
def l10318Holds (a b e f : ℕ) : Prop :=
  ∀ c : ℕ, 1 ≤ c → 2 * a < b + c →
    (3 / 2 : ℚ) ^ (b + c - 2 * a) ≤ (vRes a b e f c : ℚ) ^ 2

/-- The tail valuation assertion (V): with `r = v_0`, `W = w_0`,
`ell = v_2(W)`, whenever `ell ≥ 1` and `d = b + ell - 2a > 0`,
`3^d ≤ 2^d r^2`. -/
def tailValuation (a b e f : ℕ) : Prop :=
  1 ≤ padicValNat 2 (wQuot a b e f 0) →
    2 * a < b + padicValNat 2 (wQuot a b e f 0) →
      3 ^ (b + padicValNat 2 (wQuot a b e f 0) - 2 * a) ≤
        2 ^ (b + padicValNat 2 (wQuot a b e f 0) - 2 * a) *
          vRes a b e f 0 ^ 2

/-- Claim L10328. -/
def statement : Prop :=
  (∀ a b e f c : ℕ, 1 ≤ a → 1 ≤ b → 2 ≤ e → 2 ≤ f →
    energyJ a b (c + 1) (vRes a b e f (c + 1)) (wQuot a b e f (c + 1)) ≤
        243 * energyJ a b c (vRes a b e f c) (wQuot a b e f c) / 256 ∧
      (vRes a b e f (c + 1) ≠ vRes a b e f c →
        energyJ a b (c + 1) (vRes a b e f (c + 1)) (wQuot a b e f (c + 1)) <
          243 * energyJ a b c (vRes a b e f c) (wQuot a b e f c) / 256)) ∧
  (∀ a b e f c v w : ℕ, 1 ≤ a → 1 ≤ b → 2 ≤ e → 2 ≤ f → 1 ≤ c →
    0 < v → 0 < w → srcB b e f ≤ 16 * v →
      srcP a b * v + srcC b e f = srcM b e f c * w →
        energyJ a b c v w < 1 ∧ ratioR a b c v < 1) ∧
  (∀ a b e f : ℕ, 1 ≤ a → 1 ≤ b → 2 ≤ e → 2 ≤ f →
    (l10318Holds a b e f ↔ tailValuation a b e f)) ∧
  (∀ a b e f : ℕ, 1 ≤ a → 1 ≤ b → 2 ≤ e → 2 ≤ f →
    ¬ tailValuation a b e f →
      ∃ a' : ℕ, 1 ≤ a' ∧ ¬ tailValuation a' b e f ∧
        0 < vRes a' b e f 0 ∧ 16 * vRes a' b e f 0 < srcB b e f ∧
          ¬ 3 ∣ vRes a' b e f 0)

end Collatz.L10328
