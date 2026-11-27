/-
Collatz/SpinePotential/L12949_ConservedPolynomialRationality/Statement.lean --
the statement of claim L12949 (summable conserved homogeneous polynomials
force rationality).

Wiki claim: wiki/theory/spine_potential/paid_excursion/L12949_conserved_polynomial_rationality.
Statement field: Let an infinite literal four-bit shortcut-3x+1 word have carries b_n,
odd counts O_n, h_n=16^n b_n/3^O_(n+1), infinitely many nonzero h_n,
and Gamma_n=m+sum_(i<n)h_i increasing to a finite Gamma>0. If, for one fixed
d>=1, a symmetric real tensor c has sum_J |c_J| finite and
sum_J c_J product_(l=1)^d Gamma_(n+j_l)=1 for every n>=0, then
G(z)=sum_n 16^(-n)h_n z^n is rational. A free constant term and degrees
increasing with n are excluded. No arithmetic upper supplier is asserted.

Rendering notes:

* The literal word is a bit sequence `w : ℕ → Bool` (`true` = odd step of the
  shortcut map `T`); no integer orbit is attached to it, so `m` is an
  arbitrary real number (the integer start of an orbit is the special case
  that the card's application uses). Block `n` is the list of bits
  `w (4n), …, w (4n+3)` (`blockBits`).
* The carry `b_n` of a block is `blockCarry`, the numerator of the four-step
  composition: applying the bits `x₀, …, x₃` in order to `X` gives
  `(3^(#odd) X + b) / 16`. The front recursion
  `carry (x :: t) = (if x then 3^(#odd in t) else 0) + 2 * carry t` is the
  composition of the first step `X ↦ (3^x X + x) / 2` with the carry of the
  rest. `O_n` is `oddCount w n`, the number of odd bits among the first `4n`
  bits.
* `h_n = 16^n b_n / 3^(O_(n+1))` is `seriesH w n`, a rational; the real
  `h_n` of the sums is its cast. "Infinitely many nonzero `h_n`" is
  `{n | seriesH w n ≠ 0}.Infinite` (equivalently infinitely many `b_n ≠ 0`).
* `Gamma_n = m + sum_(i<n) h_i` is `gammaSeq w m n`. "Increasing to a finite
  `Gamma > 0`" is `Tendsto (gammaSeq w m) atTop (𝓝 Γ)` with `0 < Γ`; the
  monotonicity of `Gamma_n` is automatic since every `h_i ≥ 0`.
* "A symmetric real tensor `c` indexed by `d` nonnegative integers" is
  `c : (Fin d → ℕ) → ℝ` invariant under every permutation of the `d`
  indices; `sum_J |c_J|` finite is `Summable fun J => |c J|`; the product
  `product_(l=1)^d Gamma_(n+j_l)` is `∏ l, gammaSeq w m (n + J l)`, and
  the conservation law is the `tsum` identity for every `n`.
* "`G(z)=sum_n 16^(-n)h_n z^n` is rational" is `IsRationalSeries` of the
  formal power series `seriesG w` over ℚ, that is `Q G = P` for polynomials
  `P, Q` over ℚ with `Q ≠ 0` (the same notion as in claim L11424:
  `G` equals the rational function `P/Q`). The coefficients of `G` are the
  rationals `b_n / 3^(O_(n+1))`.
* The remarks "a free constant term and degrees increasing with `n` are
  excluded" and "no arithmetic upper supplier is asserted" describe the scope
  of the theorem: the polynomial is homogeneous of the one fixed degree
  `d ≥ 1` (a single `d` quantified before `c`), and no hypothesis about an
  integer orbit or an upper bound for the carries is made.
-/
import Mathlib.RingTheory.PowerSeries.Basic
import Mathlib.Algebra.Polynomial.Basic
import Mathlib.Topology.Algebra.InfiniteSum.Real
import Mathlib.Data.List.Count
import Mathlib.Basic.Real.Basic

namespace Collatz.L12949

open Filter Topology

/-- The carry of a list of bits (each `true` an odd step of the shortcut
map, each `false` an even step), applied in order: composing the steps to
`X ↦ (3^(#odd) X + b) / 2^|bits|` gives `b`. By the front recursion
`carry (x :: t) = (if x then 3^(#odd in t) else 0) + 2 carry t`. -/
def carry : List Bool → ℕ
  | [] => 0
  | x :: t => (if x then 3 ^ t.count true else 0) + 2 * carry t

/-- Block `n` of the word `w`: the four bits `w (4n), …, w (4n+3)`. -/
def blockBits (w : ℕ → Bool) (n : ℕ) : List Bool :=
  (List.range 4).map fun i => w (4 * n + i)

/-- The carry `b_n` of block `n`. -/
def blockCarry (w : ℕ → Bool) (n : ℕ) : ℕ :=
  carry (blockBits w n)

/-- The odd count `O_n`: the number of odd steps among the first `4n` bits. -/
def oddCount (w : ℕ → Bool) (n : ℕ) : ℕ :=
  ((List.range (4 * n)).map w).count true

/-- `h_n = 16^n b_n / 3^(O_(n+1))`. -/
def seriesH (w : ℕ → Bool) (n : ℕ) : ℚ :=
  16 ^ n * (blockCarry w n : ℚ) / 3 ^ oddCount w (n + 1)

/-- `G`'s coefficients `16^(-n) h_n` as a formal power series over ℚ. -/
def seriesG (w : ℕ → Bool) : PowerSeries ℚ :=
  PowerSeries.mk fun n => (16 : ℚ)⁻¹ ^ n * seriesH w n

/-- `Gamma_n = m + sum_(i<n) h_i`. -/
noncomputable def gammaSeq (w : ℕ → Bool) (m : ℝ) (n : ℕ) : ℝ :=
  m + ∑ i ∈ Finset.range n, (seriesH w i : ℝ)

/-- A formal power series over ℚ is rational over `Q(z)` when it equals
`P/Q` for polynomials `P, Q` with `Q ≠ 0`. -/
def IsRationalSeries (F : PowerSeries ℚ) : Prop :=
  ∃ P Q : Polynomial ℚ, Q ≠ 0 ∧ (Q : PowerSeries ℚ) * F = (P : PowerSeries ℚ)

/-- The full claim: for every literal word with infinitely many nonzero
`h_n` and `Gamma_n → Gamma > 0`, every fixed degree `d ≥ 1` and every
symmetric absolutely summable real tensor `c` whose degree-`d` homogeneous
polynomial of the shifted `Gamma` values is conserved (equal to `1` at every
shift `n`), the carry series `G` is rational. -/
def statement : Prop :=
  ∀ (w : ℕ → Bool) (m Γ : ℝ), {n | seriesH w n ≠ 0}.Infinite →
    Tendsto (gammaSeq w m) atTop (𝓝 Γ) → 0 < Γ →
    ∀ (d : ℕ), 1 ≤ d → ∀ c : (Fin d → ℕ) → ℝ,
      (∀ (σ : Equiv.Perm (Fin d)) (J : Fin d → ℕ), c (J ∘ σ) = c J) →
      Summable (fun J => |c J|) →
      (∀ n : ℕ, ∑' J : Fin d → ℕ, c J * ∏ l, gammaSeq w m (n + J l) = 1) →
        IsRationalSeries (seriesG w)

end Collatz.L12949
