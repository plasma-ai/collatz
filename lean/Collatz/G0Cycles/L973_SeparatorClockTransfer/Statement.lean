/-
Collatz/G0Cycles/L973_SeparatorClockTransfer/Statement.lean -- the
statement of claim L973 (separator clock transfer).

Wiki claim: wiki/theory/g0_cycles/L973_separator_clock_transfer.
Statement field: Let T(x)=x/2 for even positive integers and T(x)=(3x+1)/2 for odd
positive integers. For a binary word u, F_u denotes the corresponding
affine branch composition in forward order. Fix integers r>=2, b>=1,
0<=t<b and positive integers x,n such that the actual shortcut word
from x is w=1 0^(b-1) 1^(r-1) and F_w(x)=n. Let d be an integer with
n-d>0, set v=1 0^(b-t-1) 1^(r-1) 0^t, B=b+r-1, and define
D=2^(b-t)[2^(r-1+t)d-(2^t-1)(3^(r-1)-2^(r-1))]/3^r.
There is a positive integer y with actual word v and T^B(y)=n-d
if and only if D is an integer. In that case y=x-D>0, and y<x
if and only if D>0. For an accepted transfer with D>0, every state on
the changed block is at most (3/2)^r(x+1)-1. If d=1, a positive integral D occurs
exactly when r=2 and t is congruent to 3 modulo 6; then
D=2^(b-t)(2^t+1)/9 and v3(D)=v3(t)-1. For this r=2 unit case,
if s>=0 further original odd inverse steps with integer reference
boundaries are supplied, copying them gives an integral earlier boundary
exactly when 3^s divides D, equivalently t is an odd multiple of
3^(s+1). All those integer boundaries are positive.
In particular, for every s>=0, set t=3^(s+1), Q=3^(s+2), B=s+t+2,
D=2^(s+1)(2^t+1)/Q, N=2^B-1+3D and M=2^B-1+2D. These are
positive integers, N>M, and the actual words 1^(s+1)0^t1 from N
and 1^(s+2)0^t from M have length B and end at Q+2 and Q+1,
respectively. None of these assertions supplies a periodic origin.

Rendering notes:

* Words are `List Bool` (`true` = letter 1). `followsWord w x` says
  the actual shortcut word of `x` begins with `w`.
* `branchMap u z` is F_u(z) over ℚ, applying the letters of `u` in
  order.
* The "r=2 unit case" with further inverse steps is read as r=2, d=1
  with D integral (equivalently t % 6 = 3). The `s` further original
  odd inverse steps are given by exponents `a j ≥ 1` and integer
  reference boundaries `ref 0 = x`,
  `ref (j+1) = (2^(a j) * ref j - 1)/3` (stated as
  `3 * ref (j+1) + 1 = 2^(a j) * ref j`); copying them from the new
  origin x - D gives the boundaries `copyBoundary a (x - D) j`.
* The closing sentence "None of these assertions supplies a periodic
  origin" is a remark on scope, not a mathematical assertion, and is
  not formalized.
-/
import Collatz.Core
import Mathlib.Data.Rat.Defs

namespace Collatz.L973

/-- `w` is the actual shortcut word of `x`: for each `i < |w|`, the `i`-th shortcut
iterate `T^i(x)` is odd exactly when the `i`-th letter of `w` is `true`. -/
def followsWord (w : List Bool) (x : ℕ) : Prop :=
  ∀ i (h : i < w.length), (collatzT^[i] x % 2 = 1 ↔ w[i] = true)

/-- One affine branch: `(3z+1)/2` for the letter 1, `z/2` for the letter 0. -/
def branchStep (b : Bool) (z : ℚ) : ℚ :=
  if b = true then (3 * z + 1) / 2 else z / 2

/-- `F_u(z)`: the affine branch composition of the word `u`, in forward order. -/
def branchMap : List Bool → ℚ → ℚ
  | [], z => z
  | b :: u, z => branchMap u (branchStep b z)

/-- `w = 1 0^(b-1) 1^(r-1)`. -/
def wordW (r b : ℕ) : List Bool :=
  true :: (List.replicate (b - 1) false ++ List.replicate (r - 1) true)

/-- `v = 1 0^(b-t-1) 1^(r-1) 0^t`. -/
def wordV (r b t : ℕ) : List Bool :=
  true :: (List.replicate (b - t - 1) false ++ List.replicate (r - 1) true ++
    List.replicate t false)

/-- `D = 2^(b-t)[2^(r-1+t)d-(2^t-1)(3^(r-1)-2^(r-1))]/3^r`. -/
def displacement (r b t : ℕ) (d : ℤ) : ℚ :=
  2 ^ (b - t) * (2 ^ (r - 1 + t) * d - (2 ^ t - 1) * (3 ^ (r - 1) - 2 ^ (r - 1))) / 3 ^ r

/-- A rational is an integer. -/
def IsInt (q : ℚ) : Prop :=
  ∃ k : ℤ, q = k

/-- `y` is an accepted transfer origin with terminal value `m` (`= n - d`): a positive
integer with actual word `v` and `T^B(y) = m`, `B = b + r - 1`. -/
def Accepts (r b t : ℕ) (m : ℤ) (y : ℕ) : Prop :=
  0 < y ∧ followsWord (wordV r b t) y ∧ ((collatzT^[b + r - 1] y : ℕ) : ℤ) = m

/-- The earlier boundaries obtained from the origin `y` by copying the inverse odd steps with
exponents `a 0, a 1, …`. -/
def copyBoundary (a : ℕ → ℕ) (y : ℚ) : ℕ → ℚ
  | 0 => y
  | j + 1 => (2 ^ a j * copyBoundary a y j - 1) / 3

def statement : Prop :=
  (∀ (r b t x n : ℕ) (d : ℤ), 2 ≤ r → 1 ≤ b → t < b → 0 < x → 0 < n →
    followsWord (wordW r b) x → branchMap (wordW r b) x = n → 0 < (n : ℤ) - d →
    ((∃ y, Accepts r b t ((n : ℤ) - d) y) ↔ IsInt (displacement r b t d)) ∧
    (∀ y, Accepts r b t ((n : ℤ) - d) y →
      (y : ℚ) = x - displacement r b t d ∧ ((y : ℚ) < x ↔ 0 < displacement r b t d)) ∧
    (∀ y, Accepts r b t ((n : ℤ) - d) y → 0 < displacement r b t d →
      ∀ h ≤ b + r - 1, ((collatzT^[h] y : ℕ) : ℚ) ≤ (3 / 2 : ℚ) ^ r * (x + 1) - 1) ∧
    (d = 1 →
      ((0 < displacement r b t d ∧ IsInt (displacement r b t d)) ↔ (r = 2 ∧ t % 6 = 3)) ∧
      (r = 2 ∧ t % 6 = 3 →
        displacement r b t d = 2 ^ (b - t) * (2 ^ t + 1) / 9 ∧
        padicValRat 3 (displacement r b t d) = (padicValNat 3 t : ℤ) - 1)) ∧
    (d = 1 → r = 2 → ∀ k : ℤ, displacement r b t d = k →
      ∀ (s : ℕ) (a : ℕ → ℕ) (ref : ℕ → ℤ), (∀ j < s, 1 ≤ a j) → ref 0 = x →
        (∀ j < s, 3 * ref (j + 1) + 1 = 2 ^ a j * ref j) →
        (IsInt (copyBoundary a (x - displacement r b t d) s) ↔ ((3 : ℤ) ^ s ∣ k)) ∧
        (((3 : ℤ) ^ s ∣ k) ↔ (Odd t ∧ 3 ^ (s + 1) ∣ t)) ∧
        (IsInt (copyBoundary a (x - displacement r b t d) s) →
          ∀ j ≤ s, ∃ m : ℤ, copyBoundary a (x - displacement r b t d) j = m ∧ 0 < m) ∧
        (∀ j ≤ s, 0 < ref j))) ∧
  (∀ s : ℕ,
    ∃ D N M : ℕ,
      (D : ℚ) = 2 ^ (s + 1) * (2 ^ 3 ^ (s + 1) + 1) / 3 ^ (s + 2) ∧
      (N : ℚ) = 2 ^ (s + 3 ^ (s + 1) + 2) - 1 + 3 * D ∧
      (M : ℚ) = 2 ^ (s + 3 ^ (s + 1) + 2) - 1 + 2 * D ∧
      0 < D ∧ 0 < N ∧ 0 < M ∧ M < N ∧
      (List.replicate (s + 1) true ++ List.replicate (3 ^ (s + 1)) false ++ [true]).length
        = s + 3 ^ (s + 1) + 2 ∧
      followsWord (List.replicate (s + 1) true ++ List.replicate (3 ^ (s + 1)) false ++ [true]) N ∧
      collatzT^[s + 3 ^ (s + 1) + 2] N = 3 ^ (s + 2) + 2 ∧
      (List.replicate (s + 2) true ++ List.replicate (3 ^ (s + 1)) false).length
        = s + 3 ^ (s + 1) + 2 ∧
      followsWord (List.replicate (s + 2) true ++ List.replicate (3 ^ (s + 1)) false) M ∧
      collatzT^[s + 3 ^ (s + 1) + 2] M = 3 ^ (s + 2) + 1)

end Collatz.L973
