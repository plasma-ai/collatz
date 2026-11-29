/-
Collatz/G1Tower/L3743_PdReturnLocalCost/Statement.lean -- the statement
of claim L3743 (pd return local cost).

Wiki claim: wiki/theory/g1_tower/L3743_pd_return_local_cost.
Statement field: For the positive shortcut ternary map, put d_t=v2(x_t+1) and
sigma_t=3d_t-2t. A time t is present-dominated when sigma_t>=sigma_j
for all j>=t. For (D,n) equal to (16,9785245695) or
(64,28421783759099645432693444557934690303), the run starts
0 and D+1 are successive present-dominated odd-run starts of the
same source n, both of depth D. Their intervening even gap is one
and clearance 3D-2 is respectively 46 or 190. For
M_N=integral log(1+|sum_(t<N)s^t u^x_t|^2), their complete return
from cut 1 to cut D+2 satisfies
M_(D+2)-M_1>=log((15+sqrt(221))/20)>1/3.
These actual sources reach 1 at times 268 and 1193, respectively.
Thus the stated finite pd and clearance conditions do not imply
nonpositive local mass increments. No divergent H1 orbit, arbitrary-D
pd family, or failure of cumulative source-dependent payment is asserted.

Rendering notes:

* The shortcut ternary map is `collatzT` (`n/2` for even `n`,
  `(3n+1)/2` for odd `n`) and the source `n` is a positive natural
  number; `x n t = collatzT^[t] n` is `x_t`, `depth n t` is
  `d_t = v2(x_t+1)` (`padicValNat 2`), and `sigma n t = 3 d_t - 2 t`
  is read in `ℤ`. Present-dominated (`IsPd`) is `sigma_j <= sigma_t`
  for all `j >= t`.
* An odd-run start (`IsOddRunStart`) is a time `t` with `x_t` odd and
  either `t = 0` or `x_(t-1)` even; its depth is `d_t`. "Both of depth
  D" is `depth n 0 = D` and `depth n (D+1) = D`; the run of depth `D`
  at 0 is also stated explicitly (`x_j` odd for `j < D`).
* "Successive present-dominated odd-run starts": both `0` and `D+1` are
  present-dominated odd-run starts and no present-dominated odd-run
  start lies strictly between them.
* "Intervening even gap is one": the times from the end of the first
  run, `0 + D`, up to the second start `D+1` are all even states and
  there are `(D+1) - (0+D) = 1` of them (`evenGap`). The clearance is
  `3 * depth - 2 * gap` (`3D-2` for gap one), read in `ℤ`, and is stated
  to equal the displayed value 46 or 190.
* `s` and `u` are points of the unit circle written `e(theta)` and
  `e(phi)` with `theta, phi` in `[0,1]` (`e r = exp(2 pi i r)`), so
  `s^t u^(x_t) = e(t theta + x_t phi)`. `M_N` (`mass n N`) is the
  integral of `log (1 + |sum_(t<N) s^t u^(x_t)|^2)` against the Haar
  probability measure of the 2-torus, written as the iterated interval
  integral over `[0,1]^2` (the integrand is continuous).
* The return runs from cut 1 to cut `D+2`: `mass n (D+2) - mass n 1`.
  The two bounds are `log ((15+sqrt 221)/20) <= ...` and
  `1/3 < log ((15+sqrt 221)/20)`.
* "Reach 1 at times 268 and 1193" is read as the first visit: `x_T = 1`
  and `x_j != 1` for `j < T` (the orbit of `1` is the cycle `1, 2`).
* The sentence "thus the stated conditions do not imply nonpositive
  local mass increments" is the consequence of the strictly positive
  increment bound for these two sources; the negative remarks (no
  divergent H1 orbit, no arbitrary-D family, no failure of cumulative
  payment is asserted) are not formal assertions.
-/
import Mathlib
import Collatz.Core

namespace Collatz.L3743

open Complex

/-- The state `x_t` of the positive shortcut ternary orbit of `n`. -/
def x (n t : ℕ) : ℕ := collatzT^[t] n

/-- The depth `d_t = v2(x_t + 1)`. -/
def depth (n t : ℕ) : ℕ := padicValNat 2 (x n t + 1)

/-- `sigma_t = 3 d_t - 2 t`. -/
def sigma (n t : ℕ) : ℤ := 3 * (depth n t : ℤ) - 2 * (t : ℤ)

/-- Time `t` is present-dominated: `sigma_t >= sigma_j` for all `j >= t`. -/
def IsPd (n t : ℕ) : Prop := ∀ j, t ≤ j → sigma n j ≤ sigma n t

/-- Time `t` starts an odd run: `x_t` is odd and `x_(t-1)` is even (or
`t = 0`). -/
def IsOddRunStart (n t : ℕ) : Prop :=
  x n t % 2 = 1 ∧ (t = 0 ∨ x n (t - 1) % 2 = 0)

/-- All states at times `a <= j < b` are even. -/
def IsEvenBetween (n a b : ℕ) : Prop := ∀ j, a ≤ j → j < b → x n j % 2 = 0

/-- The number of even states between the end of the odd run of depth `depth n a`
starting at `a` and the next start `b`. -/
def evenGap (n a b : ℕ) : ℕ := b - (a + depth n a)

/-- The clearance `3 * depth - 2 * gap`. -/
def clearance (D gap : ℕ) : ℤ := 3 * (D : ℤ) - 2 * (gap : ℤ)

/-- The Fourier character `e(r) = exp(2 pi i r)`. -/
noncomputable def e (r : ℝ) : ℂ := Complex.exp (2 * Real.pi * I * r)

/-- The integrand `log (1 + |sum_(t<N) s^t u^(x_t)|^2)` at `s = e(theta)`,
`u = e(phi)`. -/
noncomputable def massIntegrand (n N : ℕ) (θ φ : ℝ) : ℝ :=
  Real.log (1 + ‖∑ t ∈ Finset.range N, e (t * θ + x n t * φ)‖ ^ 2)

/-- `M_N`, the Haar integral of the integrand over the 2-torus. -/
noncomputable def mass (n N : ℕ) : ℝ :=
  ∫ φ in (0 : ℝ)..1, ∫ θ in (0 : ℝ)..1, massIntegrand n N θ φ

/-- Everything asserted for one pair `(D, n)`, with the displayed clearance and
first visit time to `1`. -/
def PairData (D n clr T : ℕ) : Prop :=
  0 < n ∧
  IsOddRunStart n 0 ∧ IsPd n 0 ∧ IsOddRunStart n (D + 1) ∧ IsPd n (D + 1) ∧
  (∀ t, 0 < t → t < D + 1 → ¬ (IsOddRunStart n t ∧ IsPd n t)) ∧
  depth n 0 = D ∧ depth n (D + 1) = D ∧
  (∀ j, j < D → x n j % 2 = 1) ∧
  IsEvenBetween n (0 + D) (D + 1) ∧ evenGap n 0 (D + 1) = 1 ∧
  clearance D (evenGap n 0 (D + 1)) = clr ∧
  Real.log ((15 + √221) / 20) ≤ mass n (D + 2) - mass n 1 ∧
  1 / 3 < Real.log ((15 + √221) / 20) ∧
  x n T = 1 ∧ (∀ j, j < T → x n j ≠ 1)

/-- Claim L3743: the two displayed sources `(16, 9785245695)` and
`(64, 28421783759099645432693444557934690303)`, with clearances 46 and 190
and first visits to `1` at times 268 and 1193. -/
def statement : Prop :=
  PairData 16 9785245695 46 268 ∧
  PairData 64 28421783759099645432693444557934690303 190 1193

end Collatz.L3743
