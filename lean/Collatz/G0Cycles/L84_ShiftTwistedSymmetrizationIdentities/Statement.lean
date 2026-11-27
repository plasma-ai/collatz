/-
Collatz/G0Cycles/L84_ShiftTwistedSymmetrizationIdentities/Statement.lean -- the
statement of claim L84 (shift-twisted symmetrization identities).

Wiki claim: wiki/theory/g0_cycles/L84_shift_twisted_symmetrization_identities.
Statement field: In the group ring Z[Z/p] (p an odd prime, p != 3; basis [c],
product [x][y] = [x+y]), with window sums
P_L(c; s) = sum_{q=s}^{s+L-1} [c 2^q], P(c) = P_n(c; 0), and the
ordered k-slot sum E_k(a_1..a_k) = sum_{0 <= q_1 < ... < q_k <=
n-1} [sum_i a_i 2^{q_i}] for arbitrary weights a_i (staircase
a_i = t 3^{k-i} in the cycle-equation application): (i) gap
decomposition -- E_k = sum over gap vectors g (|g| <= n-1) of
P_{n-|g|}(c(g)), with anchored staircase coefficient
c(g) = sum_j a_j 2^{G_j}; (ii) partition-lattice symmetrization
at k = 2, 3 -- E_2(a,b) + E_2(b,a) + P(a+b) = P(a) P(b), and the
S_3 sum of E_3 equals P(a)P(b)P(c) - P(a+b)P(c) - P(a+c)P(b) -
P(b+c)P(a) + 2 P(a+b+c); every collision term stays inside the
closed family {P_L(c)}; (iii) mirror form at k = 2 -- E_2(a,b)
and E_2(b,a) are the two directions of the single two-sided
coefficient ray c_g = a + 2^g b (g in Z), so the ordered defect
is exactly the ray's two-direction asymmetry; (iv) spike
corollary -- N_0^{unpinned} = sum_{g : c(g) = 0} (n - |g|)
exactly, with the k = 2 staircase closed form N_0 =
sum_{1 <= g <= n-1, 2^g = -3 (mod p)} (n - g), and the two-sided
avoider criterion: p avoids the k = 2 window of length n iff -3
is not in <2> mod p (order obstruction) or ind_2(-3) has no
representative in [1, n-1] (range obstruction); both branches
are inhabited (p = 17 order; p = 13 range, first hit sharp at
n = 11). Sign-indifferent, map-free; excludes nothing by itself.
[map: cycle-equation side (map-free); no orbit dynamics enter]

Rendering notes:

* The group ring `Z[Z/p]` is `AddMonoidAlgebra ℤ (ZMod p)`; the basis
  element `[c]` is `basisElt p c = single c 1`, and Mathlib's product
  `single x 1 * single y 1 = single (x + y) 1` is the prose's
  `[x][y] = [x+y]`. The prime hypotheses (`p.Prime`, `p ≠ 2` for "odd",
  `p ≠ 3`) are bound on the general parts; the identities (i)-(iii) do
  not need them, the spike corollary and the criterion use primality and
  oddness.
* `P_L(c; s)` is `windowSum p L c s`, the sum over `q ∈ [s, s + L)`;
  `P(c)` is `orbitSum p n c = windowSum p n c 0`. The window length `n`
  ranges over every natural number (the proof's `n ≥ 2` is not
  imposed; the degenerate windows satisfy the identities too).
* `E_k` is `orderedSum p n a` for `a : Fin k → ZMod p`, summed over the
  position vectors `q : Fin k → ℕ` with Core's `AdmissiblePositions n k`
  (strictly increasing, all `< n`), drawn from the finite box
  `[0, n)^k`, which `AdmissiblePositions` already forces; `q ⟨i-1⟩` is
  the prose's `q_i`. `E_2(a,b)` is `orderedSum p n ![a, b]`.
* (i) is stated for `m + 1` slots (`k = m + 1 ≥ 1`, the prose's `k ≥ 2`
  included). Gap vectors are `g : Fin m → ℕ` with every `g_j ≥ 1` and
  `|g| = ∑ g_j ≤ n - 1` (`gapVectors m n`; the box `[0, n)^m` it is drawn
  from never cuts, since `|g| ≤ n - 1` bounds each entry). The anchored
  positions `G_1 = 0`, `G_{j+1} = g_1 + ... + g_j` are
  `anchoredPos g j = ∑_{i < j} g i` (0-indexed), and
  `c(g) = anchoredCoeff a g = ∑_j a_j 2^{G_j}`.
* "The S_3 sum of E_3" is `∑ σ : Equiv.Perm (Fin 3)` of
  `orderedSum p n (![a, b, c] ∘ σ)`, the six permuted weight tuples.
* "Every collision term stays inside the closed family {P_L(c)}" is
  `collisionClosure`: merging two slots adds coefficients,
  `∑_q [x 2^q][y 2^q] = P(x + y)`, and the distinct-pair sum with
  (merged) weights `x, y` is `P(x)P(y) - P(x+y)`. These are the two
  shapes every collision term of the k = 2, 3 identities takes
  (`S_{ij|l}` is a distinct-pair sum with weights `a_i + a_j, a_l`).
* (iii): `2^g` for `g ∈ ℤ` is `twoZPow p g` (`2^g` for `g ≥ 0`, powers of
  ZMod's `2⁻¹` for `g < 0`, the true inverse as `p` is odd), and
  `c_g = rayCoeff a b g = a + 2^g b`. The two directions are the
  proof's displays: `E_2(a,b) = ∑_{g=1}^{n-1} P_{n-g}(c_g; 0)` and
  `E_2(b,a) = ∑_{g=1}^{n-1} P_{n-g}(c_{-g}; g)`; "the ordered defect is
  exactly the ray's two-direction asymmetry" is the third conjunct,
  `E_2(a,b) - E_2(b,a)` as the sum of the direction differences.
* (iv): `N_0^{unpinned}` is `zeroCount p n a`, the number of admissible
  position vectors with `∑ a_i 2^{q_i} = 0` in `Z/p`; the spike
  corollary also records that it is the `[0]`-coefficient of `E_k`
  (`(orderedSum p n a).coeff 0`). The count formula is stated for every
  `m + 1` slots and arbitrary weights.
* The staircase is `staircase k t`, `a_i = t 3^{k-i}` (0-indexed
  `t * 3^(k-1-i)`, as Core's `cycleRho`); the k = 2 closed form and the
  avoider criterion are stated for every `t ≠ 0`. "p avoids the k = 2
  window of length n" is `zeroCount p n (staircase 2 t) = 0`.
* `<2>` is the set of powers `2^m`, `m : ℕ`, in `ZMod p`; the order
  obstruction is `¬ ∃ m, 2^m = -3`. `ind_2(-3)` is the class modulo
  `orderOf (2 : ZMod p)` of any `m` with `2^m = -3` (all such `m` are
  congruent), so the range obstruction is: some `m` has `2^m = -3` and
  no `g ∈ [1, n-1]` is `≡ m [MOD orderOf 2]`.
* "Both branches are inhabited": at `p = 17` the order obstruction holds
  and every window length is avoided; at `p = 13` the order obstruction
  fails, the range obstruction holds and the window is avoided for every
  `n ≤ 10`, and `n = 11` is hit ("first hit sharp at n = 11"), all for
  every `t ≠ 0`.
* "Sign-indifferent, map-free; excludes nothing by itself" and the map
  tag are scope remarks, not assertions.
-/
import Collatz.Core
import Mathlib.Algebra.MonoidAlgebra.Defs
import Mathlib.Data.ZMod.Basic
import Mathlib.GroupTheory.OrderOfElement
import Mathlib.GroupTheory.Perm.Basic
import Mathlib.Data.Fintype.Perm
import Mathlib.Data.Fintype.Pi

namespace Collatz.L84

open Finset

/-- The basis element `[c]` of the group ring `Z[Z/p]`. -/
noncomputable def basisElt (p : ℕ) (c : ZMod p) : AddMonoidAlgebra ℤ (ZMod p) :=
  AddMonoidAlgebra.single c 1

/-- The window sum `P_L(c; s) = sum_{q=s}^{s+L-1} [c 2^q]`. -/
noncomputable def windowSum (p L : ℕ) (c : ZMod p) (s : ℕ) : AddMonoidAlgebra ℤ (ZMod p) :=
  ∑ q ∈ Ico s (s + L), basisElt p (c * 2 ^ q)

/-- `P(c) = P_n(c; 0)`. -/
noncomputable def orbitSum (p n : ℕ) (c : ZMod p) : AddMonoidAlgebra ℤ (ZMod p) :=
  windowSum p n c 0

open Classical in
/-- The ordered k-slot sum
`E_k(a_1..a_k) = sum_{0 <= q_1 < ... < q_k <= n-1} [sum_i a_i 2^{q_i}]`. -/
noncomputable def orderedSum (p n : ℕ) {k : ℕ} (a : Fin k → ZMod p) :
    AddMonoidAlgebra ℤ (ZMod p) :=
  ∑ q ∈ (Fintype.piFinset fun _ : Fin k => range n).filter (AdmissiblePositions n k),
    basisElt p (∑ i, a i * 2 ^ q i)

open Classical in
/-- Gap vectors `g ∈ Z_{≥1}^m` with `|g| ≤ n - 1`. -/
noncomputable def gapVectors (m n : ℕ) : Finset (Fin m → ℕ) :=
  (Fintype.piFinset fun _ : Fin m => range n).filter
    fun g => (∀ j, 1 ≤ g j) ∧ ∑ j, g j ≤ n - 1

/-- The anchored cumulative positions `G_1 = 0`,
`G_{j+1} = g_1 + ... + g_j` (0-indexed: `G j = ∑_{i < j} g i`). -/
def anchoredPos {m : ℕ} (g : Fin m → ℕ) (j : Fin (m + 1)) : ℕ :=
  ∑ i ∈ univ.filter (fun i : Fin m => i.val < j.val), g i

/-- The anchored staircase coefficient `c(g) = sum_j a_j 2^{G_j}`. -/
def anchoredCoeff {p m : ℕ} (a : Fin (m + 1) → ZMod p) (g : Fin m → ℕ) : ZMod p :=
  ∑ j, a j * 2 ^ anchoredPos g j

/-- `2^g mod p` for `g ∈ ℤ`: `2^g` for `g ≥ 0`, `(2⁻¹)^(-g)` for `g < 0`. -/
def twoZPow (p : ℕ) : ℤ → ZMod p
  | .ofNat m => 2 ^ m
  | .negSucc m => 2⁻¹ ^ (m + 1)

/-- The two-sided coefficient ray `c_g = a + 2^g b`, `g ∈ ℤ`. -/
def rayCoeff {p : ℕ} (a b : ZMod p) (g : ℤ) : ZMod p :=
  a + twoZPow p g * b

open Classical in
/-- `N_0^{unpinned}`: the admissible position vectors with
`sum_i a_i 2^{q_i} = 0` in `Z/p`. -/
noncomputable def zeroCount (p n : ℕ) {k : ℕ} (a : Fin k → ZMod p) : ℕ :=
  ((Fintype.piFinset fun _ : Fin k => range n).filter
    fun q => AdmissiblePositions n k q ∧ ∑ i, a i * 2 ^ q i = 0).card

/-- The staircase weights `a_i = t 3^{k-i}` (0-indexed `t * 3^(k-1-i)`). -/
def staircase {p : ℕ} (k : ℕ) (t : ZMod p) : Fin k → ZMod p :=
  fun i => t * 3 ^ (k - 1 - i.val)

/-- The order obstruction: `-3` is not in `<2>` mod `p`. -/
def orderObstruction (p : ℕ) : Prop :=
  ¬ ∃ m : ℕ, (2 : ZMod p) ^ m = -3

/-- The range obstruction: `ind_2(-3)` exists and has no representative
in `[1, n-1]`. -/
def rangeObstruction (p n : ℕ) : Prop :=
  ∃ m : ℕ, (2 : ZMod p) ^ m = -3 ∧
    ∀ g : ℕ, 1 ≤ g → g ≤ n - 1 → ¬ g ≡ m [MOD orderOf (2 : ZMod p)]

/-- (i) "gap decomposition -- E_k = sum over gap vectors g (|g| <= n-1)
of P_{n-|g|}(c(g))", at `k = m + 1` slots. -/
def gapDecomposition (p : ℕ) : Prop :=
  ∀ m n : ℕ, ∀ a : Fin (m + 1) → ZMod p,
    orderedSum p n a =
      ∑ g ∈ gapVectors m n, windowSum p (n - ∑ j, g j) (anchoredCoeff a g) 0

/-- (ii) "partition-lattice symmetrization at k = 2, 3". -/
def symmetrization (p : ℕ) : Prop :=
  ∀ n : ℕ, ∀ a b c : ZMod p,
    orderedSum p n ![a, b] + orderedSum p n ![b, a] + orbitSum p n (a + b) =
        orbitSum p n a * orbitSum p n b ∧
      ∑ σ : Equiv.Perm (Fin 3), orderedSum p n (![a, b, c] ∘ σ) =
        orbitSum p n a * orbitSum p n b * orbitSum p n c
          - orbitSum p n (a + b) * orbitSum p n c
          - orbitSum p n (a + c) * orbitSum p n b
          - orbitSum p n (b + c) * orbitSum p n a
          + 2 * orbitSum p n (a + b + c)

/-- (ii) "every collision term stays inside the closed family {P_L(c)}":
merged slots add coefficients, and the distinct-pair sum is a product
minus a merged orbit sum. -/
def collisionClosure (p : ℕ) : Prop :=
  ∀ n : ℕ, ∀ x y : ZMod p,
    ∑ q ∈ range n, basisElt p (x * 2 ^ q) * basisElt p (y * 2 ^ q) = orbitSum p n (x + y) ∧
      ∑ q ∈ range n, ∑ r ∈ range n,
          (if q ≠ r then basisElt p (x * 2 ^ q + y * 2 ^ r) else 0) =
        orbitSum p n x * orbitSum p n y - orbitSum p n (x + y)

/-- (iii) "mirror form at k = 2": the two directions of the ray
`c_g = a + 2^g b` and the ordered defect as their asymmetry. -/
def mirrorForm (p : ℕ) : Prop :=
  ∀ n : ℕ, ∀ a b : ZMod p,
    orderedSum p n ![a, b] =
        ∑ g ∈ Icc 1 (n - 1), windowSum p (n - g) (rayCoeff a b g) 0 ∧
      orderedSum p n ![b, a] =
        ∑ g ∈ Icc 1 (n - 1), windowSum p (n - g) (rayCoeff a b (-(g : ℤ))) g ∧
      orderedSum p n ![a, b] - orderedSum p n ![b, a] =
        ∑ g ∈ Icc 1 (n - 1),
          (windowSum p (n - g) (rayCoeff a b g) 0 -
            windowSum p (n - g) (rayCoeff a b (-(g : ℤ))) g)

/-- (iv) "spike corollary -- N_0^{unpinned} = sum_{g : c(g) = 0} (n - |g|)
exactly", with `N_0^{unpinned}` the `[0]`-coefficient of `E_k`. -/
def spikeCorollary (p : ℕ) : Prop :=
  ∀ m n : ℕ, ∀ a : Fin (m + 1) → ZMod p,
    (orderedSum p n a).coeff 0 = (zeroCount p n a : ℤ) ∧
      zeroCount p n a =
        ∑ g ∈ (gapVectors m n).filter (fun g => anchoredCoeff a g = 0), (n - ∑ j, g j)

/-- (iv) "the k = 2 staircase closed form
N_0 = sum_{1 <= g <= n-1, 2^g = -3 (mod p)} (n - g)". -/
def stairClosedForm (p : ℕ) : Prop :=
  ∀ n : ℕ, ∀ t : ZMod p, t ≠ 0 →
    zeroCount p n (staircase 2 t) =
      ∑ g ∈ (Icc 1 (n - 1)).filter (fun g => (2 : ZMod p) ^ g = -3), (n - g)

/-- (iv) "the two-sided avoider criterion: p avoids the k = 2 window of
length n iff -3 is not in <2> mod p (order obstruction) or ind_2(-3) has
no representative in [1, n-1] (range obstruction)". -/
def avoiderCriterion (p : ℕ) : Prop :=
  ∀ n : ℕ, ∀ t : ZMod p, t ≠ 0 →
    (zeroCount p n (staircase 2 t) = 0 ↔ orderObstruction p ∨ rangeObstruction p n)

/-- (iv) "both branches are inhabited (p = 17 order; p = 13 range, first
hit sharp at n = 11)". -/
def branchesInhabited : Prop :=
  (orderObstruction 17 ∧
      ∀ n : ℕ, ∀ t : ZMod 17, t ≠ 0 → zeroCount 17 n (staircase 2 t) = 0) ∧
    (¬ orderObstruction 13 ∧
      (∀ n : ℕ, n ≤ 10 → rangeObstruction 13 n ∧
        ∀ t : ZMod 13, t ≠ 0 → zeroCount 13 n (staircase 2 t) = 0) ∧
      ∀ t : ZMod 13, t ≠ 0 → zeroCount 13 11 (staircase 2 t) ≠ 0)

/-- The full claim: for every odd prime `p ≠ 3`, parts (i)-(iv), and the
two inhabited branches of the avoider criterion. -/
def statement : Prop :=
  (∀ p : ℕ, p.Prime → p ≠ 2 → p ≠ 3 →
    gapDecomposition p ∧ symmetrization p ∧ collisionClosure p ∧ mirrorForm p ∧
      spikeCorollary p ∧ stairClosedForm p ∧ avoiderCriterion p) ∧
    branchesInhabited

end Collatz.L84
