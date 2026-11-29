/-
Collatz/G2Divergence/L4316_TwoFailureForkPrecision/Statement.lean -- the
statement of claim L4316 (two original-source failures of a canonical
balanced fork).

Wiki claim: wiki/theory/g2_divergence/L4316_two_failure_fork_precision.
Statement field: For a canonical bank and the notation of L4315, set L=M+s and
U=2^M(H_(a+d)-H_(b+d)), V=2^M(H_(b+d+1)-H_(c+d+1)).
Then F_0=alpha U-beta V=3^d lambda(1,-z_0), F_1=3alpha U-beta V.
For 1<=j<=r, let b_j be the branch bit at b+d+j and
o_j the number of ones at b+d through b+d+j-1.
Then F_j=3^(o_j-1)F_1 if b_j=0, and F_j=3^o_j F_0 otherwise.
Put t=a+d+r, epsilon=bit_t-bit_(b+d+r), q=bit_(b+d+r+1),
o=sum_(i=0)^r bit_(b+d+i), and W_t=2^(M+r)(2P_t,2R_t-1).
The same original coefficient vector satisfies
F_(r+1)=3^(o-1)F_1+epsilon alpha W_t for q=0,
and F_(r+1)=3^o F_0+epsilon alpha W_t for q=1.
This second row is nonzero, its primitive precision is L-1,
and v2(det(F_1,F_(r+1)))=L-1. The two-adic closure of their
integer span is {(A,B):Az_0+B in 2^(L-1)Z_2}.
Primitive normalizations of unrestricted integer combinations of
the two independent rows include every primitive integer direction.
No useful primitive-height bound follows from these assertions.

Rendering notes:

* The notation is that of L4315 (`Collatz.L4315`, itself built on L4314):
  `orbit`, `prefixForm` (`H_t = (P_t, R_t)`), `IsStart`, `e`, `deltaE`,
  `deltaO`, `gStar`, `kappa`, `tau`, `initialForm` (the initial form
  `2^N sum kappa_i H_(tau_i)`, `N = c + 1`) and `shiftedForm` (`F_j`).
* "A canonical bank" is `CanonicalBank z₀ d a b c r s`: the data the
  selection of L4315 produces, namely `z₀ ≥ 2`, three starts
  `a < b < c` of adjacent pd pairs of depths `(d+1, d)` (`IsStart`), and
  the contacts `r = v2(e_a - e_b) = v2(e_a - e_c) ≥ 2`,
  `s = v2(e_b - e_c) ≥ r + 2`. The cutoff `K` of L4315 only bounds `r`
  from below and is absorbed into `2 ≤ r` (every `K` is allowed). The
  divergence and infinitely-many-pd hypotheses of L4315 only guarantee
  that such banks occur; the statement quantifies over every bank
  meeting the contacts, which is stronger (the card's standing prose
  records that the finite identities hold without the divergence
  assumption).
* `M = c + 1 + d` (`M = N + d`, `N = c + 1`), `L = M + s`.
  `alpha = delta_O / g_*` and `beta = delta_E / g_*` are `alphaStar` and
  `betaStar` (exact integer quotients, the entries of `kappa`).
  `U = 2^M (H_(a+d) - H_(b+d))` and `V = 2^M (H_(b+d+1) - H_(c+d+1))` are
  `alignedU`, `alignedV`, pairs in `ℚ × ℚ`; `F_j` is `shiftedForm`.
* `lambda` is the multiplier of the initial form: the statement asserts
  that `initialForm = (lambda, -lambda z_0)` for an odd nonzero integer
  `lambda` (as in L4315) and `F_0 = 3^d lambda (1, -z_0)`.
* The branch bit `bit_t` is `bit z₀ t`, `1` when `z_t` is even (the
  `3z/2` step, which multiplies the prefix by `3/2` and so contributes a
  factor `3`; "ones" are these steps) and `0` when `z_t` is odd (the
  `(z+1)/2` step). `o_j` is `oCount z₀ d b j`, the sum of the bits at
  `b+d, ..., b+d+j-1`. Exponents `o_j - 1` and `o - 1` are integer
  exponents (`zpow`) of `3 : ℚ`; "if `b_j = 0` ... otherwise" is the pair
  of implications `bit = 0` and `bit ≠ 0`, and "for `q = 0` / `q = 1`"
  the implications `q = 0` and `q = 1`.
* `epsilon = bit_t - bit_(b+d+r)` is an integer, `t = a+d+r`, `q`,
  `o = sum_(i=0)^r bit_(b+d+i)` are as written. `W_t` is `corrW`,
  `2^(M+r) (2 P_t, 2 R_t - 1)` in `ℚ × ℚ`, `(P_t, R_t) = H_t = prefixForm z₀ t`.
  The scalar `epsilon alpha` multiplies `W_t`.
* "This second row is nonzero, its primitive precision is `L - 1`":
  `F_(r+1)` is an integer pair `(A_2, B_2) ≠ (0, 0)` and
  `v2((A_2 z_0 + B_2) / gcd(A_2, B_2)) = L - 1` (the primitive
  precision, read as in L4315 as the valuation of the value of the
  content-free pair at `z_0`). `F_1 = (A_1, B_1)` is an integer pair and
  `det(F_1, F_(r+1)) = A_1 B_2 - A_2 B_1`; `L - 1` is a natural number
  subtraction (`L ≥ 1`).
* "The two-adic closure of their integer span" is the topological
  closure, in `ℤ_[2] × ℤ_[2]`, of the `ℤ`-span of the images of the two
  integer rows; `{(A, B) : A z_0 + B ∈ 2^(L-1) Z_2}` is the set of
  `(A, B) ∈ ℤ_[2] × ℤ_[2]` with `2^(L-1) ∣ A z_0 + B` in `ℤ_[2]`.
* "Primitive normalizations of unrestricted integer combinations ...
  include every primitive integer direction": for every primitive
  integer pair `w` (`gcd = 1`) some integer combination `u F_1 + v F_(r+1)`
  is nonzero with primitive normalization (division by its content) equal
  to `w` or `-w` (a direction is a pair up to sign).
* The last sentence ("No useful primitive-height bound follows") is a
  non-assertion and has no clause.
-/
import Collatz.G2Divergence.L4315_CofinalGenuinePdForks.Statement
import Mathlib.NumberTheory.Padics.PadicIntegers

namespace Collatz.L4316

open Collatz.L4314 Collatz.L4315

/-- A canonical bank: three starts `a < b < c` of adjacent pd pairs of
depths `(d+1, d)` with contacts `r` and `s`. -/
def CanonicalBank (z₀ : ℤ) (d a b c r s : ℕ) : Prop :=
  2 ≤ z₀ ∧ a < b ∧ b < c ∧ IsStart z₀ d a ∧ IsStart z₀ d b ∧ IsStart z₀ d c ∧
    r = padicValInt 2 (e z₀ d a - e z₀ d b) ∧ r = padicValInt 2 (e z₀ d a - e z₀ d c) ∧
    2 ≤ r ∧ s = padicValInt 2 (e z₀ d b - e z₀ d c) ∧ r + 2 ≤ s

/-- The branch bit `bit_t`: `1` for the `3z/2` step, `0` for the
`(z+1)/2` step. -/
def bit (z₀ : ℤ) (t : ℕ) : ℕ :=
  if Even (orbit z₀ t) then 1 else 0

/-- `alpha = delta_O / g_*`. -/
def alphaStar (z₀ : ℤ) (d a b c : ℕ) : ℤ :=
  deltaO z₀ d b c / gStar z₀ d a b c

/-- `beta = delta_E / g_*`. -/
def betaStar (z₀ : ℤ) (d a b c : ℕ) : ℤ :=
  deltaE z₀ d a b / gStar z₀ d a b c

/-- `U = 2^M (H_(a+d) - H_(b+d))`, `M = c + 1 + d`. -/
def alignedU (z₀ : ℤ) (d a b c : ℕ) : ℚ × ℚ :=
  (2 : ℚ) ^ (c + 1 + d) • (prefixForm z₀ (a + d) - prefixForm z₀ (b + d))

/-- `V = 2^M (H_(b+d+1) - H_(c+d+1))`, `M = c + 1 + d`. -/
def alignedV (z₀ : ℤ) (d b c : ℕ) : ℚ × ℚ :=
  (2 : ℚ) ^ (c + 1 + d) • (prefixForm z₀ (b + d + 1) - prefixForm z₀ (c + d + 1))

/-- `o_j`, the number of ones at `b+d` through `b+d+j-1`. -/
def oCount (z₀ : ℤ) (d b j : ℕ) : ℕ :=
  ∑ i ∈ Finset.range j, bit z₀ (b + d + i)

/-- `W_t = 2^(M+r) (2 P_t, 2 R_t - 1)`, `t = a + d + r`, `M = c + 1 + d`. -/
def corrW (z₀ : ℤ) (d a c r : ℕ) : ℚ × ℚ :=
  (2 : ℚ) ^ (c + 1 + d + r) •
    (2 * (prefixForm z₀ (a + d + r)).1, 2 * (prefixForm z₀ (a + d + r)).2 - 1)

/-- The full claim. -/
def statement : Prop :=
  ∀ (z₀ : ℤ) (d a b c r s : ℕ), CanonicalBank z₀ d a b c r s →
    -- the plateau rows `F_0`, `F_1` and the initial multiplier `lambda`
    ((∃ l : ℤ, Odd l ∧ l ≠ 0 ∧ initialForm z₀ d a b c = ((l : ℚ), -(l : ℚ) * z₀) ∧
        shiftedForm z₀ d a b c 0 =
          (alphaStar z₀ d a b c : ℚ) • alignedU z₀ d a b c -
            (betaStar z₀ d a b c : ℚ) • alignedV z₀ d b c ∧
        shiftedForm z₀ d a b c 0 = ((3 : ℚ) ^ d * l, (3 : ℚ) ^ d * (-(l : ℚ) * z₀))) ∧
      shiftedForm z₀ d a b c 1 =
        (3 * (alphaStar z₀ d a b c : ℚ)) • alignedU z₀ d a b c -
          (betaStar z₀ d a b c : ℚ) • alignedV z₀ d b c) ∧
    -- the plateau rows `F_j`, `1 ≤ j ≤ r`
    (∀ j : ℕ, 1 ≤ j → j ≤ r →
      (bit z₀ (b + d + j) = 0 →
        shiftedForm z₀ d a b c j =
          (3 : ℚ) ^ ((oCount z₀ d b j : ℤ) - 1) • shiftedForm z₀ d a b c 1) ∧
      (bit z₀ (b + d + j) ≠ 0 →
        shiftedForm z₀ d a b c j =
          (3 : ℚ) ^ (oCount z₀ d b j) • shiftedForm z₀ d a b c 0)) ∧
    -- the second row `F_(r+1)` with its original-prefix correction
    ((bit z₀ (b + d + r + 1) = 0 →
        shiftedForm z₀ d a b c (r + 1) =
          (3 : ℚ) ^ ((∑ i ∈ Finset.range (r + 1), bit z₀ (b + d + i) : ℕ) - 1 : ℤ) •
              shiftedForm z₀ d a b c 1 +
            (((bit z₀ (a + d + r) : ℤ) - bit z₀ (b + d + r) : ℤ) *
                (alphaStar z₀ d a b c : ℚ)) • corrW z₀ d a c r) ∧
      (bit z₀ (b + d + r + 1) = 1 →
        shiftedForm z₀ d a b c (r + 1) =
          (3 : ℚ) ^ (∑ i ∈ Finset.range (r + 1), bit z₀ (b + d + i)) •
              shiftedForm z₀ d a b c 0 +
            (((bit z₀ (a + d + r) : ℤ) - bit z₀ (b + d + r) : ℤ) *
                (alphaStar z₀ d a b c : ℚ)) • corrW z₀ d a c r)) ∧
    -- nonzero second row, primitive precision, determinant, closure, directions
    ∃ A₁ B₁ A₂ B₂ : ℤ,
      shiftedForm z₀ d a b c 1 = ((A₁ : ℚ), (B₁ : ℚ)) ∧
      shiftedForm z₀ d a b c (r + 1) = ((A₂ : ℚ), (B₂ : ℚ)) ∧
      (A₂, B₂) ≠ (0, 0) ∧
      padicValInt 2 ((A₂ * z₀ + B₂) / (Int.gcd A₂ B₂ : ℤ)) = c + 1 + d + s - 1 ∧
      padicValInt 2 (A₁ * B₂ - A₂ * B₁) = c + 1 + d + s - 1 ∧
      closure (Submodule.span ℤ {((A₁ : ℤ_[2]), (B₁ : ℤ_[2])),
          ((A₂ : ℤ_[2]), (B₂ : ℤ_[2]))} : Set (ℤ_[2] × ℤ_[2])) =
        {x : ℤ_[2] × ℤ_[2] | (2 : ℤ_[2]) ^ (c + 1 + d + s - 1) ∣ x.1 * (z₀ : ℤ_[2]) + x.2} ∧
      ∀ w₁ w₂ : ℤ, Int.gcd w₁ w₂ = 1 →
        ∃ u v : ℤ, (u * A₁ + v * A₂, u * B₁ + v * B₂) ≠ (0, 0) ∧
          (((u * A₁ + v * A₂) / (Int.gcd (u * A₁ + v * A₂) (u * B₁ + v * B₂) : ℤ),
              (u * B₁ + v * B₂) / (Int.gcd (u * A₁ + v * A₂) (u * B₁ + v * B₂) : ℤ)) =
                (w₁, w₂) ∨
            ((u * A₁ + v * A₂) / (Int.gcd (u * A₁ + v * A₂) (u * B₁ + v * B₂) : ℤ),
              (u * B₁ + v * B₂) / (Int.gcd (u * A₁ + v * A₂) (u * B₁ + v * B₂) : ℤ)) =
                (-w₁, -w₂))

end Collatz.L4316
