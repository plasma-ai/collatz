/-
Collatz/G0Cycles/L8678_LocalizedReturnDescent/Statement.lean -- the
statement of claim L8678 (localized return descent).

Wiki claim: wiki/theory/g0_cycles/L8678_localized_return_descent.
Statement field: Let one positive unit integer cycle have least odd period K.
Suppose a cyclic list of actual integer source values X_j is given,
and put y_j=alpha_j(X_j+1)-s_j with alpha_j>0 and
alpha_j,s_j in Z[1/6]. Assume y_j>1 and for every j a specified
positive-exponent literal unit word w_j sends y_j to y_(j+1),
including the last-to-first boundary. If 0<k=sum |w_j|<K, their
concatenation is a nontrivial positive ordinary integer unit cycle
of least odd period at most k. Thus a nontrivial positive unit
integer cycle of globally least odd period cannot satisfy these
hypotheses. For one common chart alpha(X+1)-s and a source return
(3^l X+C)/2^B, a target word of length l and sum B has the required
affine identity exactly when its numerator is
alpha(C+D)-sD, where D=2^B-3^l.

Rendering notes:

* The unit dynamics is the odd-to-odd Syracuse map `syracuse` of Core
  on odd positive integers. A "positive unit integer cycle with least
  odd period K" is `IsLeastOddPeriod x₀ K`: an odd positive `x₀` whose
  `syracuse`-orbit first returns to `x₀` after `K` steps (K counts the
  odd values of the cycle, one per letter). "Nontrivial" is `x ≠ 1`
  (the fixed point 1 is the cycle {1}).
* "Actual integer source values X_j" are the values `X j` of the
  source cycle: each is a `syracuse`-iterate of `x₀`. The cyclic list
  has `n ≥ 1` entries indexed by `j < n`; the successor of `j` is
  `(j + 1) % n`, which gives the last-to-first boundary.
* `Z[1/6]` is `InZ16`: rationals `a / (2^i 3^l)` with `a : ℤ`.
* A "positive-exponent literal unit word" sending `y` to `z` is a list
  of letters `≥ 1` with `WordChain w y z`: the exact rational steps
  `y -> (3y+1)/2^e` through the letters (no oddness or integrality
  is demanded of the intermediate values).
* `k = sum |w_j|` is `∑ j ∈ range n, (w j).length`; the concatenation
  is `(List.range n).flatMap w`.
* "Concatenation is a nontrivial positive ordinary integer unit
  cycle of least odd period at most k" is rendered as: the anchor
  `y_0` is a natural number `x`, `x ≠ 1`, odd and positive, whose
  `syracuse`-orbit has exact exponent word (`exponentWord`, the 2-adic
  valuations of `3 z + 1` along the orbit) equal to the concatenation,
  `syracuse^[k] x = x`, and `x` has least odd period `P ≤ k`.
* "Globally least odd period" is: `K ≤ P` for every nontrivial
  `z ≠ 1` with least odd period `P`; the exclusion says that then
  no data satisfy the hypotheses (with `x₀ ≠ 1` nontrivial).
* The common-chart part quantifies over arbitrary rational `α, s`, an
  integer `C`, naturals `l, B`, and positive-exponent words `w` of
  length `l` and sum `B`; "has the required affine identity" is that
  `w` sends the chart value `α(X+1)-s` to the chart value of the
  return `(3^l X + C)/2^B` for every rational `X`. `wordNum` is the
  literal unit numerator `∑_{i<l} 3^{l-1-i} 2^{E_i}` with `E_i` the
  prefix sums, and `D = 2^B - 3^l`.
-/
import Mathlib
import Collatz.Core

namespace Collatz.L8678

/-- `Z[1/6]`: rationals with denominator a product of powers of 2 and 3. -/
def InZ16 (q : ℚ) : Prop :=
  ∃ (a : ℤ) (i l : ℕ), q = a / (2 ^ i * 3 ^ l)

/-- `WordChain w y z`: the literal unit word `w` sends `y` to `z`, each
letter `e` the exact rational step `y -> (3y+1)/2^e`. -/
def WordChain : List ℕ → ℚ → ℚ → Prop
  | [], y, z => z = y
  | e :: t, y, z => ∃ y₁ : ℚ, 2 ^ e * y₁ = 3 * y + 1 ∧ WordChain t y₁ z

/-- The literal unit numerator `∑_{i<|w|} 3^{|w|-1-i} 2^{E_i}`, `E_i`
the sum of the first `i` letters. -/
def wordNum (w : List ℕ) : ℤ :=
  ∑ i ∈ Finset.range w.length, 3 ^ (w.length - 1 - i) * 2 ^ (w.take i).sum

/-- `IsLeastOddPeriod x P`: `x` is an odd positive integer whose orbit
under the Syracuse map first returns to `x` after exactly `P` steps. -/
def IsLeastOddPeriod (x P : ℕ) : Prop :=
  0 < x ∧ Odd x ∧ 0 < P ∧ syracuse^[P] x = x ∧
    ∀ m : ℕ, 0 < m → m < P → syracuse^[m] x ≠ x

/-- The first `m` step exponents of the Syracuse orbit of `x`
(2-adic valuations of `3 z + 1` along the orbit). -/
def exponentWord (x : ℕ) : ℕ → List ℕ
  | 0 => []
  | m + 1 => padicValNat 2 (3 * x + 1) :: exponentWord (syracuse x) m

/-- The localized anchor `y_j = α_j (X_j + 1) - s_j`. -/
def anchor (α s : ℕ → ℚ) (X : ℕ → ℕ) (j : ℕ) : ℚ :=
  α j * (X j + 1) - s j

/-- The hypotheses of the descent: a source cycle `x₀` of least odd
period `K`, a cyclic list of `n` source values `X j` of that cycle,
positive `Z[1/6]` coefficients and shifts, anchors above one, words of
positive letters sending each anchor to the next (cyclically), and
`0 < k = ∑ |w_j| < K`. -/
def DescentData (K x₀ n : ℕ) (X : ℕ → ℕ) (α s : ℕ → ℚ)
    (w : ℕ → List ℕ) : Prop :=
  IsLeastOddPeriod x₀ K ∧ 0 < n ∧
    (∀ j < n, ∃ m : ℕ, X j = syracuse^[m] x₀) ∧
    (∀ j < n, 0 < α j ∧ InZ16 (α j) ∧ InZ16 (s j) ∧
      1 < anchor α s X j) ∧
    (∀ j < n, (∀ e ∈ w j, 1 ≤ e) ∧
      WordChain (w j) (anchor α s X j) (anchor α s X ((j + 1) % n))) ∧
    0 < ∑ j ∈ Finset.range n, (w j).length ∧
    ∑ j ∈ Finset.range n, (w j).length < K

/-- First part: under the hypotheses, the concatenation of the words is
a nontrivial positive ordinary integer unit cycle of least odd period
at most `k`. -/
def descent : Prop :=
  ∀ (K x₀ n : ℕ) (X : ℕ → ℕ) (α s : ℕ → ℚ) (w : ℕ → List ℕ),
    DescentData K x₀ n X α s w →
      ∃ x : ℕ, anchor α s X 0 = x ∧ x ≠ 1 ∧ 0 < x ∧ Odd x ∧
        exponentWord x (∑ j ∈ Finset.range n, (w j).length) =
          (List.range n).flatMap w ∧
        syracuse^[∑ j ∈ Finset.range n, (w j).length] x = x ∧
        ∃ P : ℕ, IsLeastOddPeriod x P ∧
          P ≤ ∑ j ∈ Finset.range n, (w j).length

/-- Second part: a nontrivial positive unit integer cycle of globally
least odd period `K` (least among all nontrivial such cycles) admits no
data satisfying the hypotheses. -/
def exclusion : Prop :=
  ∀ (K x₀ n : ℕ) (X : ℕ → ℕ) (α s : ℕ → ℚ) (w : ℕ → List ℕ),
    x₀ ≠ 1 →
    (∀ z P : ℕ, z ≠ 1 → IsLeastOddPeriod z P → K ≤ P) →
      ¬ DescentData K x₀ n X α s w

/-- Third part: for a common chart `α(X+1)-s` and the source return
`(3^l X + C)/2^B`, a positive-exponent target word of length `l` and sum
`B` carries the chart of `X` to the chart of the return for every `X`
exactly when its numerator is `α(C+D) - sD`, `D = 2^B - 3^l`. -/
def commonChart : Prop :=
  ∀ (α s : ℚ) (l B : ℕ) (C : ℤ) (w : List ℕ),
    w.length = l → w.sum = B → (∀ e ∈ w, 1 ≤ e) →
      ((∀ X : ℚ, WordChain w (α * (X + 1) - s)
          (α * ((3 ^ l * X + C) / 2 ^ B + 1) - s)) ↔
        (wordNum w : ℚ) = α * (C + (2 ^ B - 3 ^ l)) - s * (2 ^ B - 3 ^ l))

/-- The full claim of L8678. -/
def statement : Prop :=
  descent ∧ exclusion ∧ commonChart

end Collatz.L8678
