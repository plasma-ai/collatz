/-
Collatz/G2Divergence/L4762_MovingCentreEnvelope/Statement.lean -- the
statement of claim L4762 (exact moving-centre valuation envelope).

Wiki claim: wiki/theory/g2_divergence/L4762_moving_centre_envelope.
Statement field: For f_d(x)=(3^d*x+2^d)/2^(d+1), d in {2,3}, and each finite word w,
let c_w=f_w(-4), T_w=sum(d+1), and H_tau(z)=sup_w(v_3(z-c_w)-tau*T_w),
where the empty word is included and tau>=0. For every ordinary integer z>=4
this supremum is finite and attained. Put A=v_3(z+4), r=v_3(2z-1).
If r<2 then H_tau(z)=A=r. If r=2 and u=4(2z-1)/9, then
H_tau(z)=max(A,2-3tau+H_tau(u)). If r>=3 and u=8(2z-1)/27, then
H_tau(z)=max(2,3-4tau+H_tau(u)). Put D={z>=4:v_2(z) in {2,3}};
an accepted block has z,f_d(z) in D and d=v_2(z). Every such block obeys
H_tau(f_d(z))>=H_tau(z)+d-tau*(d+1). An attaining greedy suffix w from u
to z, of odd count O and time T, obeys H_tau(z)=O+v_3(u+4)-tau*T and
H_tau(z)<=log_3(2z)+(log_3(2)-tau)*T. In particular H_0(z) equals the
complete greedy past odd count plus v_3(2R-1) in {0,1} at its root R.

Rendering notes:

* A letter is a `Bool` (`false` is depth 2, `true` is depth 3, via
  `depth`), so a word is a `List Bool` and the "d in {2,3}" side
  condition is built into the type. `fWord w` applies the letters of
  `w` from the left, so `c_w = fWord w (-4)`; the supremum ranges over
  every word, and the set `{(c_w, T_w)}` does not depend on whether
  the composition is read left to right or right to left. The empty
  word is `[]`, with `c = -4` and `T = 0`. `T_w` is `timeCost w`, and
  the odd count `O` of a word is `oddCount w`, the sum of its depths.
* `H` takes a rational argument (so `H_tau(u)` for `u = 4(2z-1)/9` is
  literal) and is the real `sSup` of the set of values
  `v_3(z - c_w) - tau * T_w`, where `v_3` of a rational is
  `padicValRat 3`. This is the supremum itself only when the set is
  bounded above; part (a) states exactly that for every integer
  `z >= 4` ("finite"), together with attainment, so every later use
  of `H` at such `z` and at the integers `u >= 4` is the genuine
  supremum. `z - c_w` never vanishes for `z >= 4` (all `c_w <= -4`),
  so `padicValRat` never takes its junk value `0` at `0`.
* `tau >= 0` is a real parameter, universally quantified. "Ordinary
  integer z >= 4" is `z : ℤ` with `4 <= z`. `A` and `r` are
  `padicValInt 3 (z + 4)` and `padicValInt 3 (2 * z - 1)`, both of
  positive integers here.
* `H_tau(z)=A=r` is the conjunction `H = A` and `A = r`. In the cases
  `r = 2` and `r >= 3` the point `u` is the rational `4 (2z-1)/9`
  respectively `8 (2z-1)/27`, written as the argument of `H`.
* `D` is `inD`: a rational `q` lies in `D` when it is an integer
  `y >= 4` with `v_2(y) in {2,3}`, `v_2` being `padicValInt 2`. An
  accepted block is `z` with `inD z`, `d = v_2(z)`, and `inD (f d z)`;
  the inequality is stated for every such block.
* "Greedy suffix from u to z" is `IsGreedy w u z`: starting at `u`,
  the letters of `w` are applied in order and each step is the
  greedy step `GStep b v u`, which says that `u` is the integral
  inverse of the letter `b` at `v` selected by the recurrence of
  part (a): the depth-2 inverse `u = 4(2v-1)/9` when `r(v) = 2`, and
  the depth-3 inverse `u = 8(2v-1)/27` when `r(v) >= 3`. "Attaining"
  is `wordValue tau z w = H tau z`, i.e. the centre word `w` realises
  the supremum at `z`. The empty suffix (`u = z`) is allowed. Besides
  the two displayed relations, the statement records that an
  attaining greedy suffix exists for every `z >= 4` (the proof's
  remark that an attaining word may be chosen along the greedy past).
* "The complete greedy past" of `z` at its root `R` is a greedy
  suffix `IsGreedy w R z` whose start `R` has `r(R) < 2`, so that no
  greedy step enters `R`; its odd count is `oddCount w`. The clause
  states that such a past exists, that `v_3(2R-1)` is `0` or `1` at
  its root, and that `H_0(z) = oddCount w + v_3(2R-1)` for every such
  past.
-/
import Mathlib.NumberTheory.Padics.PadicVal.Basic
import Mathlib.Analysis.SpecialFunctions.Log.Base

namespace Collatz.L4762

/-- The depth of a letter: `false` is depth 2, `true` is depth 3. -/
def depth : Bool → ℕ
  | false => 2
  | true => 3

/-- The affine map `f_d(x) = (3^d * x + 2^d) / 2^(d+1)`. -/
def f (d : ℕ) (x : ℚ) : ℚ :=
  (3 ^ d * x + 2 ^ d) / 2 ^ (d + 1)

/-- `f_w` for a word `w`: the letters applied in order from the left. -/
def fWord (w : List Bool) (x : ℚ) : ℚ :=
  w.foldl (fun y b => f (depth b) y) x

/-- The centre `c_w = f_w(-4)`. -/
def centre (w : List Bool) : ℚ :=
  fWord w (-4)

/-- The time `T_w = sum(d + 1)` of a word. -/
def timeCost (w : List Bool) : ℕ :=
  (w.map fun b => depth b + 1).sum

/-- The odd count `O = sum d` of a word. -/
def oddCount (w : List Bool) : ℕ :=
  (w.map depth).sum

/-- The value `v_3(z - c_w) - tau * T_w` of a word at `z`. -/
noncomputable def wordValue (τ : ℝ) (z : ℚ) (w : List Bool) : ℝ :=
  (padicValRat 3 (z - centre w) : ℝ) - τ * (timeCost w : ℝ)

/-- `H_tau(z) = sup_w (v_3(z - c_w) - tau * T_w)` over every word,
the empty word included. -/
noncomputable def H (τ : ℝ) (z : ℚ) : ℝ :=
  sSup (Set.range (wordValue τ z))

/-- The set `D = {z >= 4 : v_2(z) in {2,3}}`, on rationals: `q` is an
integer in `D`. -/
def inD (q : ℚ) : Prop :=
  ∃ y : ℤ, (y : ℚ) = q ∧ 4 ≤ y ∧ (padicValInt 2 y = 2 ∨ padicValInt 2 y = 3)

/-- The greedy step: `u` is the integral inverse of the letter `b` at
`v` that the recurrence selects (depth 2 when `r(v) = 2`, depth 3 when
`r(v) >= 3`). -/
def GStep (b : Bool) (v u : ℤ) : Prop :=
  (b = false ∧ padicValInt 3 (2 * v - 1) = 2 ∧ (u : ℚ) = 4 * (2 * (v : ℚ) - 1) / 9) ∨
    (b = true ∧ 3 ≤ padicValInt 3 (2 * v - 1) ∧
      (u : ℚ) = 8 * (2 * (v : ℚ) - 1) / 27)

/-- `IsGreedy w u z`: `w` is a greedy suffix from `u` to `z`, each
letter of `w` in order being the letter of a greedy step into the next
point. -/
def IsGreedy : List Bool → ℤ → ℤ → Prop
  | [], u, z => u = z
  | b :: w, u, z => ∃ v : ℤ, GStep b v u ∧ IsGreedy w v z

/-- Part (a): for every integer `z >= 4` the supremum is finite and
attained. -/
def finiteAttained (τ : ℝ) : Prop :=
  ∀ z : ℤ, 4 ≤ z →
    BddAbove (Set.range (wordValue τ (z : ℚ))) ∧ ∃ w, wordValue τ (z : ℚ) w = H τ (z : ℚ)

/-- Part (b): the three-case recurrence in `A = v_3(z+4)` and
`r = v_3(2z-1)`. -/
def recurrence (τ : ℝ) : Prop :=
  ∀ z : ℤ, 4 ≤ z →
    (padicValInt 3 (2 * z - 1) < 2 →
      H τ (z : ℚ) = (padicValInt 3 (z + 4) : ℝ) ∧
        padicValInt 3 (z + 4) = padicValInt 3 (2 * z - 1)) ∧
    (padicValInt 3 (2 * z - 1) = 2 →
      H τ (z : ℚ) = max (padicValInt 3 (z + 4) : ℝ)
        (2 - 3 * τ + H τ (4 * (2 * (z : ℚ) - 1) / 9))) ∧
    (3 ≤ padicValInt 3 (2 * z - 1) →
      H τ (z : ℚ) = max 2 (3 - 4 * τ + H τ (8 * (2 * (z : ℚ) - 1) / 27)))

/-- Part (c): every accepted block obeys
`H(f_d(z)) >= H(z) + d - tau (d+1)`. -/
def blockInequality (τ : ℝ) : Prop :=
  ∀ (z : ℤ) (d : ℕ), inD (z : ℚ) → d = padicValInt 2 z → inD (f d (z : ℚ)) →
    H τ (f d (z : ℚ)) ≥ H τ (z : ℚ) + (d : ℝ) - τ * ((d : ℝ) + 1)

/-- Part (d): an attaining greedy suffix exists for every `z >= 4`, and
every one from `u` to `z`, of odd count `O` and time `T`, obeys
`H(z) = O + v_3(u+4) - tau T` and
`H(z) <= log_3(2z) + (log_3(2) - tau) T`. -/
def greedySuffix (τ : ℝ) : Prop :=
  (∀ z : ℤ, 4 ≤ z → ∃ (u : ℤ) (w : List Bool),
    IsGreedy w u z ∧ wordValue τ (z : ℚ) w = H τ (z : ℚ)) ∧
  ∀ (z u : ℤ) (w : List Bool), 4 ≤ z → IsGreedy w u z →
    wordValue τ (z : ℚ) w = H τ (z : ℚ) →
      H τ (z : ℚ) =
          (oddCount w : ℝ) + (padicValInt 3 (u + 4) : ℝ) - τ * (timeCost w : ℝ) ∧
        H τ (z : ℚ) ≤ Real.logb 3 (2 * (z : ℝ)) +
          (Real.logb 3 2 - τ) * (timeCost w : ℝ)

/-- Part (e): `H_0(z)` is the odd count of the complete greedy past
plus `v_3(2R-1) in {0,1}` at its root `R`. -/
def completePast : Prop :=
  ∀ z : ℤ, 4 ≤ z →
    (∃ (R : ℤ) (w : List Bool), IsGreedy w R z ∧ padicValInt 3 (2 * R - 1) < 2) ∧
    ∀ (R : ℤ) (w : List Bool), IsGreedy w R z → padicValInt 3 (2 * R - 1) < 2 →
      (padicValInt 3 (2 * R - 1) = 0 ∨ padicValInt 3 (2 * R - 1) = 1) ∧
        H 0 (z : ℚ) = (oddCount w : ℝ) + (padicValInt 3 (2 * R - 1) : ℝ)

/-- The full claim: for every `tau >= 0`, parts (a)-(d), and the
complete-past identity at `tau = 0`. -/
def statement : Prop :=
  (∀ τ : ℝ, 0 ≤ τ →
    finiteAttained τ ∧ recurrence τ ∧ blockInequality τ ∧ greedySuffix τ) ∧
  completePast

end Collatz.L4762
