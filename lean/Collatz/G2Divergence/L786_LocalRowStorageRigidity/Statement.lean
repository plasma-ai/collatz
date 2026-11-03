/-
Collatz/G2Divergence/L786_LocalRowStorageRigidity/Statement.lean -- the
statement of claim L786 (local row storage rigidity).

Wiki claim: wiki/theory/g2_divergence/L786_local_row_storage_rigidity.
Statement field: For the shortcut map T, let E be a two-row
finite-pattern energy as defined in the proof: fixed finite-radius
observations of the bits and addition carries of x and T(x), their two
parities and genuine bottom/top markers, summed with fixed coefficients
a(P)+i*b(P) over columns 0<=i<=h(x)+r+3. Here h(x) is binary length,
the carries in an even row are zero, and no history or globally
computed labels are allowed. Suppose there are constants X>=1, D>=0,
B>=0 and C>=0 such that E(x)>=-D for all integers x>=X, and, for every
M>=1 and positive integer x whose orbit x_j=T^j(x) satisfies x_j>=X
for 0<=j<=M, E(x_M)<=E(x)+B+C*sum_(0<=j<M, x_j odd) 1/x_j. Then E is
uniformly bounded on all positive integers. The radius, coefficients
and constants are fixed independently of x and M. No bound on pd
events, and no statement about divergence-only or history-dependent
energies, is asserted. [map: shortcut T]

Rendering notes:

* `T` is `collatzT`. Bits `b_i(z)` are `bit z i` (`Bool`, false at
  negative indices); `h x = Nat.log 2 x + 1`.
* The carries of an odd `z` are those of `z + 2 z + 1`: `carryNat z`
  is `c_0 = 1`, `c_(i+1) = (b_i + b_(i-1) + c_i) / 2`; for even `z`
  they are all zero, and they are zero at negative indices (`carry`).
  Both rows use their own parity: the second row's carries are those of
  `y = T x`.
* A column pattern `colPattern r x i` is the two parities of `x` and
  `y` together with, for every `j` with `i - r <= j <= i + r` (the
  window offset `k : Fin (2 r + 1)` standing for `j = i + k - r`), the
  four observations `b_j(x), b_j(y), c_j(x), c_j(y)` and the three
  markers `j = 0`, `j = h(x)`, `j = h(y)`. Patterns live in the finite
  type `Pattern r`; the energy coefficients `a` and `b` are arbitrary
  real functions on it.
* `energy r a b x` is the sum of `a(P_i) + i * b(P_i)` over
  `0 <= i <= h(x) + r + 3`, i.e. `Finset.range (h x + r + 4)`.
* The hypothesis is `LowerBounded` (the constants `X >= 1`, `D, B, C
  >= 0` and `E(x) >= -D` for `x >= X`) together with `AlmostDecrease`
  (the reciprocal almost-decrease law along every orbit segment staying
  `>= X`, `M >= 1`, `x` positive; the odd-reciprocal sum runs over
  `j < M` with `x_j` odd and `x_j` is `collatzT^[j] x`). The constants
  are existentially quantified inside the hypothesis, after `r, a, b`.
* "Uniformly bounded on all positive integers" is `exists K, forall
  x > 0, |E x| <= K`.
-/
import Collatz.Core
import Mathlib.Basic.Real.Basic
import Mathlib.Data.Nat.Log
import Mathlib.Data.Fintype.Pi
import Mathlib.Algebra.BigOperators.Group.Finset.Basic

namespace Collatz.L786

/-- The bit `b_j(z)` of `z`, false at negative indices and above the
support. -/
def bit (z : ℕ) (j : ℤ) : Bool :=
  if 0 ≤ j then z.testBit j.toNat else false

/-- The binary length `h(z) = floor(log_2 z) + 1`. -/
def h (z : ℕ) : ℕ :=
  Nat.log 2 z + 1

/-- The carries `c_i(z)` of `z + 2z + 1` for odd `z`:
`c_0 = 1`, `c_(i+1) = floor((b_i + b_(i-1) + c_i) / 2)`. -/
def carryNat (z : ℕ) : ℕ → ℕ
  | 0 => 1
  | i + 1 =>
    ((bit z i).toNat + (bit z ((i : ℤ) - 1)).toNat + carryNat z i) / 2

/-- The carry `c_j(z)` at an integer index, as a bit: zero at negative
indices and for even `z`. -/
def carry (z : ℕ) (j : ℤ) : Bool :=
  if z % 2 = 1 ∧ 0 ≤ j then decide (carryNat z j.toNat = 1) else false

/-- One column observation of the two rows `x`, `y = T x`: the bits and
carries of both rows and the three markers `j = 0`, `j = h x`,
`j = h y`. -/
abbrev Cell : Type :=
  Bool × Bool × Bool × Bool × Bool × Bool × Bool

/-- The finite pattern alphabet of radius `r`: the two parities and the
`2r + 1` cells of the window. -/
abbrev Pattern (r : ℕ) : Type :=
  Bool × Bool × (Fin (2 * r + 1) → Cell)

/-- The cell at column `j` of the rows `x`, `T x`. -/
def cell (x : ℕ) (j : ℤ) : Cell :=
  (bit x j, bit (collatzT x) j, carry x j, carry (collatzT x) j,
    decide (j = 0), decide (j = (h x : ℤ)), decide (j = (h (collatzT x) : ℤ)))

/-- The pattern `P_i(x)` at column `i`: the parities of `x` and `T x`
and the cells at `i - r <= j <= i + r`. -/
def colPattern (r : ℕ) (x : ℕ) (i : ℕ) : Pattern r :=
  (decide (x % 2 = 1), decide (collatzT x % 2 = 1),
    fun k => cell x ((i : ℤ) + k - r))

/-- The two-row finite-pattern energy
`E(x) = sum_(0 <= i <= h(x) + r + 3) (a(P_i(x)) + i * b(P_i(x)))`. -/
noncomputable def energy (r : ℕ) (a b : Pattern r → ℝ) (x : ℕ) : ℝ :=
  ∑ i ∈ Finset.range (h x + r + 4),
    (a (colPattern r x i) + (i : ℝ) * b (colPattern r x i))

/-- The lower bound: constants `X >= 1`, `D >= 0` with `E(x) >= -D` for
all integers `x >= X`. -/
def LowerBounded (r : ℕ) (a b : Pattern r → ℝ) (X : ℕ) (D : ℝ) : Prop :=
  1 ≤ X ∧ 0 ≤ D ∧ ∀ x : ℕ, X ≤ x → -D ≤ energy r a b x

/-- The reciprocal almost-decrease law with constants `B, C >= 0`: for
every `M >= 1` and positive `x` whose orbit `x_j = T^j x` satisfies
`x_j >= X` for `0 <= j <= M`,
`E(x_M) <= E(x) + B + C * sum_(0 <= j < M, x_j odd) 1 / x_j`. -/
def AlmostDecrease (r : ℕ) (a b : Pattern r → ℝ) (X : ℕ) (B C : ℝ) : Prop :=
  0 ≤ B ∧ 0 ≤ C ∧
    ∀ M : ℕ, 1 ≤ M → ∀ x : ℕ, 0 < x →
      (∀ j : ℕ, j ≤ M → X ≤ collatzT^[j] x) →
        energy r a b (collatzT^[M] x) ≤ energy r a b x + B +
          C * ∑ j ∈ (Finset.range M).filter (fun j => collatzT^[j] x % 2 = 1),
            1 / (collatzT^[j] x : ℝ)

/-- The full claim: for every radius `r` and coefficient functions
`a, b` on the finite pattern alphabet, if constants `X, D, B, C` give
the lower bound and the reciprocal almost-decrease law, then `E` is
uniformly bounded on all positive integers. -/
def statement : Prop :=
  ∀ (r : ℕ) (a b : Pattern r → ℝ),
    (∃ (X : ℕ) (D B C : ℝ), LowerBounded r a b X D ∧ AlmostDecrease r a b X B C) →
      ∃ K : ℝ, ∀ x : ℕ, 0 < x → |energy r a b x| ≤ K

end Collatz.L786
