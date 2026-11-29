/-
Collatz/G0Cycles/L2602_InitialMixedResidualArea/Statement.lean -- the
statement of claim L2602 (initial mixed residual area).

Wiki claim: wiki/theory/g0_cycles/L2602_initial_mixed_residual_area.
Statement field: Let K>=2 distinct positive rational values y_i>1 form one
connected cycle 2^e_i*y_(i+1)=3*y_i+1, with e_i>=1 and cyclic indices. Each
value has odd reduced numerator and denominator, and their common reduced
denominator q is prime to six. Let sigma give their increasing order, put
h0_sigma(j)=3+2j, a0=(y_sigma(0)-3)/2 and aj=(y_sigma(j)-y_sigma(j-1))/2-1
for j>=1, and define (Pv)_sigma(j)=sum_(k<=j)v_k,
(Av)_i=2^e_i*v_(i+1)-3*v_i and B=AP. For d prime to q let rho_d be the
least nonnegative integer residue of a rational modulo d, applied
coordinatewise. If a>=rho_6(a) coordinatewise, then F2=B*(a-rho_2(a))/2 and
F3=B*(a-rho_3(a))/3 are linearly independent over the reals. Consequently
their Gram determinant J=||F2||^2*||F3||^2-<F2,F3>^2 is a strictly positive
integer.

Rendering notes:

* The values are `y : Fin K → ℚ` with `e : Fin K → ℕ`; the cyclic
  index `i + 1` is `finRotate K i`, and "distinct" is `Function.Injective y`.
  Since the recurrence runs over the whole cyclic index set, the values
  form exactly one cycle, so "one connected cycle" adds nothing further.
  "Positive ... y_i > 1" is `1 < y i`, "e_i >= 1" is `1 ≤ e i`.
* "Odd reduced numerator and denominator" is `Odd (y i).num` together with
  the common reduced denominator `(y i).den = q` for a `q` with
  `Nat.Coprime q 6`; oddness of the denominators is then implied by `q`
  being prime to six, so it is not stated separately.
* `sigma` is a permutation `σ : Equiv.Perm (Fin K)` with
  `StrictMono (fun j => y (σ j))` (increasing order of the actual values).
  The rank vector is `gapVec y σ`: its coordinate `j` (a `Fin K`, index
  `j.val`) is `(y σ(0) - 3)/2` at `j = 0` and
  `(y σ(j) - y σ(j-1))/2 - 1` otherwise.
* `rankSum σ v` is `P v`, as a vector indexed by cycle positions `i`: at
  `i = σ j` it is `∑_{k ≤ j} v k`, written with `j = σ.symm i`.
  `cycMap e v` is `A v`, `(A v)_i = 2^e_i v_(i+1) - 3 v_i`, and
  `Bmap e σ = A ∘ P`. These maps are written over an arbitrary commutative
  ring `R : Type` (the integer matrices acting on any coefficients); the
  claim uses them at `R = ℚ`.
* `rho d x` is the least natural number `r` with `(x - r)/d` having
  denominator prime to `d`, i.e. the least nonnegative integer residue of
  the rational `x` modulo `d` (rational congruence with denominators prime
  to the modulus); it is applied coordinatewise through `resVec` and
  `quotVec d a = (a - rho_d(a))/d` (so `quotVec 2 a` is `(a-rho_2(a))/2`
  and `quotVec 3 a` is `(a-rho_3(a))/3`). The hypothesis `a >= rho_6(a)` is
  `(rho 6 (gapVec y σ j) : ℚ) ≤ gapVec y σ j` for all `j`.
* `F2 = Bmap e σ (quotVec 2 a)` and `F3 = Bmap e σ (quotVec 3 a)` are taken
  in `ℚ`; "linearly independent over the reals" is `LinearIndependent ℝ`
  of their real casts. The Gram determinant `gram F2 F3` is the rational
  `||F2||^2 ||F3||^2 - <F2,F3>^2`, and "strictly positive integer" is
  `∃ n : ℤ, 0 < n ∧ gram F2 F3 = n`.
-/
import Mathlib

namespace Collatz.L2602

/-- The least nonnegative integer residue of the rational `x` modulo `d`:
the least natural `r` with `(x - r)/d` having denominator prime to `d`. -/
noncomputable def rho (d : ℕ) (x : ℚ) : ℕ :=
  sInf {r : ℕ | ((x - r) / d).den.Coprime d}

/-- The rank vector `a` of the sorted values: `a_0 = (y_σ(0) - 3)/2` and
`a_j = (y_σ(j) - y_σ(j-1))/2 - 1` for `j ≥ 1`. -/
def gapVec {K : ℕ} (y : Fin K → ℚ) (σ : Equiv.Perm (Fin K)) (j : Fin K) : ℚ :=
  if (j : ℕ) = 0 then (y (σ j) - 3) / 2
  else (y (σ j) - y (σ ⟨(j : ℕ) - 1, lt_of_le_of_lt (Nat.sub_le _ _) j.isLt⟩)) / 2 - 1

/-- `P v`: at the cycle position `i = σ j` the partial sum `∑_{k ≤ j} v k`. -/
def rankSum {R : Type} [CommRing R] {K : ℕ} (σ : Equiv.Perm (Fin K))
    (v : Fin K → R) (i : Fin K) : R :=
  ∑ k ∈ Finset.univ.filter (fun k => k ≤ σ.symm i), v k

/-- `A v`: `(A v)_i = 2^e_i v_(i+1) - 3 v_i` with cyclic successor. -/
def cycMap {R : Type} [CommRing R] {K : ℕ} (e : Fin K → ℕ)
    (v : Fin K → R) (i : Fin K) : R :=
  2 ^ e i * v (finRotate K i) - 3 * v i

/-- `B = A P`. -/
def Bmap {R : Type} [CommRing R] {K : ℕ} (e : Fin K → ℕ)
    (σ : Equiv.Perm (Fin K)) (v : Fin K → R) : Fin K → R :=
  cycMap e (rankSum σ v)

/-- `rho_d(a)` applied coordinatewise (as rationals). -/
noncomputable def resVec {K : ℕ} (d : ℕ) (a : Fin K → ℚ) (j : Fin K) : ℚ :=
  (rho d (a j) : ℚ)

/-- `(a - rho_d(a))/d`, coordinatewise. -/
noncomputable def quotVec {K : ℕ} (d : ℕ) (a : Fin K → ℚ) (j : Fin K) : ℚ :=
  (a j - resVec d a j) / d

/-- The Gram determinant `||u||^2 ||v||^2 - <u,v>^2`. -/
def gram {K : ℕ} (u v : Fin K → ℚ) : ℚ :=
  (∑ i, u i ^ 2) * (∑ i, v i ^ 2) - (∑ i, u i * v i) ^ 2

/-- The statement of claim L2602. -/
def statement : Prop :=
  ∀ (K q : ℕ) (y : Fin K → ℚ) (e : Fin K → ℕ) (σ : Equiv.Perm (Fin K)),
    2 ≤ K → Function.Injective y → (∀ i, 1 < y i) → (∀ i, 1 ≤ e i) →
    (∀ i, 2 ^ e i * y (finRotate K i) = 3 * y i + 1) →
    (∀ i, Odd (y i).num) → Nat.Coprime q 6 → (∀ i, (y i).den = q) →
    StrictMono (fun j => y (σ j)) →
    (∀ j, resVec 6 (gapVec y σ) j ≤ gapVec y σ j) →
    LinearIndependent ℝ
        ![fun i => ((Bmap e σ (quotVec 2 (gapVec y σ)) i : ℚ) : ℝ),
          fun i => ((Bmap e σ (quotVec 3 (gapVec y σ)) i : ℚ) : ℝ)] ∧
      ∃ n : ℤ, 0 < n ∧
        gram (Bmap e σ (quotVec 2 (gapVec y σ)))
          (Bmap e σ (quotVec 3 (gapVec y σ))) = n

end Collatz.L2602
