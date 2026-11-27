/-
Collatz/G0Cycles/L337_NecklaceGcdPackage/Statement.lean -- the statement
of claim L337 ((2,3)-continuant necklace-gcd package).

Wiki claim: wiki/theory/g0_cycles/L337_necklace_gcd_package.
Statement field: Words, rho(w), and D(w) = 2^{E(w)} - 3^{|w|} as on L375
(letters = 2-adic exponents of the exact dynamics x -> (3x+1)/2^e). On the
standard-word ladder of log2 3 = [1; 1, 1, 2, 2, 3, 1, 5, ...] —
s_0 = (1), s_1 = (2), s_j = s_{j-1}^{a_j} s_{j-2}, so |s_j| = q_j
and E(s_j) = p_j at the convergents p_j/q_j, with rho_j = rho(s_j),
D_j = D(s_j), and q_43 the corner cell integer:
(N1, mediant covariance) D(uv) = 3^{|v|} D(u) + 2^{E_u} D(v) for
all words — the identical bilinear concatenation law as rho(uv) =
3^{|v|} rho(u) + 2^{E_u} rho(v) — and hence both satisfy the same
three-term (2,3)-deformed continuant recursion G_j = c_j G_{j-1} +
d_j G_{j-2} with c_j = sum_{t<a_j} 3^{(a_j-1-t) q_{j-1} + q_{j-2}}
2^{t p_{j-1}}, d_j = 2^{a_j p_{j-1}}.
(N2, ladder Wronskian closed form) rho_j D_{j-1} - rho_{j-1} D_j =
(-1)^j 2^{p_j + p_{j-1} - 2} for every j >= 1 — convention-bound to
the standard words: lower Christoffel words at the same slopes give
a different (still 2-3-smooth, by L375's tree rigidity) Wronskian.
(N5, residue closed form) consecutive ladder determinants are
exactly coprime and rho_j == (-1)^j 2^{p_j + p_{j-1} - 2} ·
D_{j-1}^{-1} (mod D_j).
(N5-general, self-similar renormalization) for 1 <= i < j, s_i is a
prefix of s_j with tail t_{i,j} obeying t_{i,j} = t_{i,j-1}
s_{j-1}^{a_j - 1} s_{j-2}, and rho_j == 3^{q_j - q_i} rho_i +
3^{q_i} rho(t_{i,j}) (mod D_i) — rho at any deeper level, reduced
at a shallow conductor, is exactly linear in rho_i with a pure
3-power coefficient.
(N6, cross-level divisor law — general form proved on L375,
appendix) gcd(D_i, D_j) | gcd(2^d - 1, 3^d - 1) at the slope
determinant d = |p_i q_j - p_j q_i|; consecutive levels exactly
coprime; first nontrivial ladder instance gcd(D_4, D_11) = 23.
The coprimality law C1 itself — gcd(rho, D) = 1 at every rotation
of every Christoffel word, so every balanced necklace's reduced
conductor is maximal — is L375 (i), cited, not restated. [map:
exact (3x+1)/2^e steps]

Rendering notes:

* Words, `rho` and `D` are L375's `wordRho` and `wordDenom` (`Statement.lean`
  of L375), imported; `E(w)` is `w.sum` and `|w|` is `w.length`.
* The continued fraction of log2 3 is the Gauss-map orbit `cfStream`
  (`x_0 = Real.logb 2 3`, `x_{n+1} = (Int.fract x_n)⁻¹`), the partial
  quotients are `cfA n = ⌊x_n⌋₊`, and the convergents are the recursions
  `convNum` (`p_j`) and `convDen` (`q_j`); the displayed values
  `[1; 1, 1, 2, 2, 3, 1, 5, ...]` are not part of the statement.
* The standard words are `stdWord` (`s_0 = [1]`, `s_1 = [2]`,
  `s_j = s_{j-1}^{a_j} s_{j-2}` with powers as
  `(List.replicate a w).flatten`); `rhoL j` and `denomL j` are `rho(s_j)`
  and `D(s_j)`; `contC` and `contD` are `c_j` and `d_j`; `tailWord i j` is
  the tail `t_{i,j}` with `s_j = s_i t_{i,j}`, rendered as
  `(stdWord j).drop (stdWord i).length`.
* The statement is the conjunction of seven parts: `ladderSizes` (the
  prose's `|s_j| = q_j` and `E(s_j) = p_j`), `mediantCovariance` (N1,
  the bilinear laws for all words), `continuantRecursion` (N1, the
  recursion for `j ≥ 2`, where `c_j` and `d_j` read `p`, `q` at `j - 1`
  and `j - 2`), `ladderWronskian` (N2, for `j ≥ 1`), `residueClosedForm`
  (N5), `selfSimilarRenormalization` (N5-general) and
  `crossLevelDivisor` (N6).
* N2's rider, that lower Christoffel words at the same slopes give a
  different Wronskian, still 2-3-smooth by L375's tree rigidity, is an
  assertion this statement does not render: `ladderWronskian` covers only
  the standard words `stdWord`, and the rider rests on the card's proof
  and L375.
* N5 states the congruence for every integer inverse `y` of `D_{j-1}`
  modulo `D_j`, with the coprimality as `Int.gcd (denomL j)
  (denomL (j - 1)) = 1`; the prose's `D_{j-1}^{-1}` is that `y`.
* N5-general is stated for `1 ≤ i < j`: the prefix relation is `<+:`,
  the tail recursion is split into the cases `j = i + 1` (tail
  `s_i^{a_{i+1} - 1} s_{i-1}`) and `i + 1 < j` (the card's
  `t_{i,j} = t_{i,j-1} s_{j-1}^{a_j - 1} s_{j-2}`), and the congruence
  is `Int.ModEq` modulo `denomL i`.
* N6 is stated for all `i j`, with the slope determinant
  `d = |p_i q_j - p_j q_i|` computed in ℤ by `Int.natAbs`, as a
  divisibility of `Int.gcd (denomL i) (denomL j)` into
  `Int.gcd (2 ^ d - 1) (3 ^ d - 1)`; consecutive coprimality is
  `Int.gcd (denomL j) (denomL (j + 1)) = 1` and the instance is
  `Int.gcd (denomL 4) (denomL 11) = 23`; only that value is stated, not
  that it is the first nontrivial ladder instance. The card's remark that
  `q_43` is the corner cell integer is a context remark, not stated.
-/
import Mathlib.Analysis.SpecialFunctions.Log.Base
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Data.Int.GCD
import Mathlib.Data.Int.ModEq
import Collatz.G0Cycles.L375_C1Kernel.Statement

namespace Collatz.L337

open Collatz

/-- The Gauss-map orbit of `log2 3`: `x_0 = log2 3`, `x_{n+1} = 1 / frac(x_n)`. -/
noncomputable def cfStream : ℕ → ℝ
  | 0 => Real.logb 2 3
  | n + 1 => (Int.fract (cfStream n))⁻¹

/-- The partial quotients `a_n = floor(x_n)` of `log2 3 = [1; 1, 1, 2, 2, 3, ...]`. -/
noncomputable def cfA (n : ℕ) : ℕ := ⌊cfStream n⌋₊

/-- The convergent numerators `p_j`: `p_0 = a_0`, `p_1 = a_0 a_1 + 1`,
`p_j = a_j p_{j-1} + p_{j-2}`. -/
noncomputable def convNum : ℕ → ℕ
  | 0 => cfA 0
  | 1 => cfA 0 * cfA 1 + 1
  | j + 2 => cfA (j + 2) * convNum (j + 1) + convNum j

/-- The convergent denominators `q_j`: `q_0 = 1`, `q_1 = a_1`,
`q_j = a_j q_{j-1} + q_{j-2}`. -/
noncomputable def convDen : ℕ → ℕ
  | 0 => 1
  | 1 => cfA 1
  | j + 2 => cfA (j + 2) * convDen (j + 1) + convDen j

/-- The standard words: `s_0 = (1)`, `s_1 = (2)`, `s_j = s_{j-1}^{a_j} s_{j-2}`. -/
noncomputable def stdWord : ℕ → List ℕ
  | 0 => [1]
  | 1 => [2]
  | j + 2 => (List.replicate (cfA (j + 2)) (stdWord (j + 1))).flatten ++ stdWord j

/-- `rho_j = rho(s_j)`. -/
noncomputable def rhoL (j : ℕ) : ℤ := wordRho (stdWord j)

/-- `D_j = D(s_j)`. -/
noncomputable def denomL (j : ℕ) : ℤ := wordDenom (stdWord j)

/-- The continuant coefficient `c_j = sum_{t<a_j} 3^{(a_j-1-t) q_{j-1} + q_{j-2}} 2^{t p_{j-1}}`. -/
noncomputable def contC (j : ℕ) : ℤ :=
  ∑ t ∈ Finset.range (cfA j),
    (3 : ℤ) ^ ((cfA j - 1 - t) * convDen (j - 1) + convDen (j - 2)) *
      2 ^ (t * convNum (j - 1))

/-- The continuant coefficient `d_j = 2^{a_j p_{j-1}}`. -/
noncomputable def contD (j : ℕ) : ℤ := (2 : ℤ) ^ (cfA j * convNum (j - 1))

/-- The tail `t_{i,j}` of `s_j` after its prefix `s_i`: `s_j = s_i t_{i,j}`. -/
noncomputable def tailWord (i j : ℕ) : List ℕ := (stdWord j).drop (stdWord i).length

/-- `|s_j| = q_j` and `E(s_j) = p_j`. -/
def ladderSizes : Prop :=
  ∀ j : ℕ, (stdWord j).length = convDen j ∧ (stdWord j).sum = convNum j

/-- (N1) mediant covariance: the common bilinear concatenation law. -/
def mediantCovariance : Prop :=
  ∀ u v : List ℕ,
    wordDenom (u ++ v) = 3 ^ v.length * wordDenom u + 2 ^ u.sum * wordDenom v ∧
    wordRho (u ++ v) = 3 ^ v.length * wordRho u + 2 ^ u.sum * wordRho v

/-- (N1) both `rho_j` and `D_j` satisfy the three-term (2,3)-deformed continuant recursion. -/
def continuantRecursion : Prop :=
  ∀ j : ℕ, 2 ≤ j →
    rhoL j = contC j * rhoL (j - 1) + contD j * rhoL (j - 2) ∧
    denomL j = contC j * denomL (j - 1) + contD j * denomL (j - 2)

/-- (N2) the ladder Wronskian closed form. -/
def ladderWronskian : Prop :=
  ∀ j : ℕ, 1 ≤ j →
    rhoL j * denomL (j - 1) - rhoL (j - 1) * denomL j =
      (-1) ^ j * 2 ^ (convNum j + convNum (j - 1) - 2)

/-- (N5) consecutive ladder determinants are coprime and the residue closed form. -/
def residueClosedForm : Prop :=
  ∀ j : ℕ, 1 ≤ j →
    Int.gcd (denomL j) (denomL (j - 1)) = 1 ∧
    ∀ y : ℤ, denomL (j - 1) * y ≡ 1 [ZMOD denomL j] →
      rhoL j ≡ (-1) ^ j * 2 ^ (convNum j + convNum (j - 1) - 2) * y [ZMOD denomL j]

/-- (N5-general) self-similar renormalization: prefix, tail recursion, and the congruence. -/
def selfSimilarRenormalization : Prop :=
  ∀ i j : ℕ, 1 ≤ i → i < j →
    stdWord i <+: stdWord j ∧
    (j = i + 1 →
      tailWord i j = (List.replicate (cfA (i + 1) - 1) (stdWord i)).flatten ++ stdWord (i - 1)) ∧
    (i + 1 < j →
      tailWord i j = tailWord i (j - 1) ++
        (List.replicate (cfA j - 1) (stdWord (j - 1))).flatten ++ stdWord (j - 2)) ∧
    rhoL j ≡ 3 ^ (convDen j - convDen i) * rhoL i + 3 ^ convDen i * wordRho (tailWord i j)
      [ZMOD denomL i]

/-- (N6) the cross-level divisor law, consecutive coprimality, and the instance
`gcd(D_4, D_11) = 23`. -/
def crossLevelDivisor : Prop :=
  (∀ i j : ℕ,
    Int.gcd (denomL i) (denomL j) ∣
      Int.gcd (2 ^ (Int.natAbs ((convNum i : ℤ) * convDen j - convNum j * convDen i)) - 1)
        (3 ^ (Int.natAbs ((convNum i : ℤ) * convDen j - convNum j * convDen i)) - 1)) ∧
  (∀ j : ℕ, Int.gcd (denomL j) (denomL (j + 1)) = 1) ∧
  Int.gcd (denomL 4) (denomL 11) = 23

/-- The full claim L337. -/
def statement : Prop :=
  ladderSizes ∧ mediantCovariance ∧ continuantRecursion ∧ ladderWronskian ∧
    residueClosedForm ∧ selfSimilarRenormalization ∧ crossLevelDivisor

end Collatz.L337
