/-
Collatz/G2Divergence/L784_CyclicCongruenceKernelSpan/Statement.lean -- the
statement of claim L784 (cyclic congruence kernel span).

Wiki claim: wiki/theory/g2_divergence/L784_cyclic_congruence_kernel_span.
Statement field: Let A be an integer r by n matrix, n>=r+2, and let B=A_I be
a nonsingular r-column minor with Delta=det B. Let h be a positive
divisor of |Delta| and put delta=Delta/h. Suppose an integer row v
and a free column b_0=A_{j_0}, j_0 not in I, satisfy
vB=delta e_l^t for some pivot coordinate l and gcd(delta,vb_0)=1.
Put d=|delta| and t_j=(vA_j)(vb_0)^(-1) modulo d for every other
free column j; when d=1 the only residue is zero. For each j
choose two independent integer pairs (x,y) satisfying
x+t_j y=0 modulo d. Place hx and hy in free coordinates j_0 and j,
put the other free coordinates zero, and put
-h B^(-1)(x b_0+y A_j) in the pivot coordinates. All these vectors
are integral and belong to ker A, and together they span
ker_Q A. If T is the maximum absolute pair coordinate, S the
maximum pair 1-norm, and D the largest absolute r-column minor
of A, their heights are at most max(hT,S D/d). Moreover the gcd
of all maximal minors of A divides h, and D divided by this gcd
is at least d. For a sign matrix M, apply this to the integer matrix
A with row 0 equal to row 0 of M and row i equal to
(row i of M-row 0 of M)/2 for i>=1. Then ker A=ker M,
d=|det M_I|/(2^(r-1)h), and the height bound is at most
max(hT,S r^(r/2)/(2^(r-1)d)).
More generally, any integer family spanning Q^(n-r) in the
congruence sum_(j not in I)(vA_j)x_j=0 modulo d lifts by the
same formula, with free part hx and pivot part
-h B^(-1) sum_j x_j A_j. The bound remains max(hT,S D/d),
with T and S the maximum infinity norm and 1-norm of that family.

Rendering notes:

* `A : Matrix (Fin r) (Fin n) ℤ`; the r-column minor is given by
  `I : Fin r → Fin n` (column `i` of `B` is column `I i` of `A`), and
  `B = pivot A I = A.submatrix id I`. Nonsingularity is
  `Delta A I ≠ 0`, which forces `I` injective, so no separate
  distinctness hypothesis is stated. The pivot coordinates are the
  positions `I i`, the free columns are `freeCols I` (the columns not
  of the form `I i`).
* "h a positive divisor of |Delta|" is `0 < h ∧ h ∣ |Delta A I|` in ℤ;
  `delta = Delta / h` is exact ℤ division (`delta`), `d = |delta|` is
  `dd A I h : ℕ`.
* `vB = delta e_l^t` is `vecMul v B = Pi.single l delta` for some
  `l : Fin r`; `b_0 = col A j₀` and `gcd(delta, v b_0) = 1` is
  `Int.gcd`. These hypotheses together are `Hyp A I h v j₀ l`.
* `t_j` is the residue `tRes` in `ZMod d`, with `(v b_0)^(-1)` the
  `ZMod` inverse (a true inverse, `v b_0` being a unit mod d); for
  `d = 1`, `ZMod 1` has the single residue zero. The congruence
  `x + t_j y = 0 modulo d` is the equation in `ZMod d`.
* The choice of two pairs per other free column `j` is a function
  `p : Fin n → Fin 2 → ℤ × ℤ` (`p j k = (x, y)`), read only at free
  `j ≠ j₀`; "independent" is the nonvanishing 2 by 2 determinant
  (linear independence over ℚ).
* The placed vector (`pairLift`) and the general lift
  (`familyLift`) are rational vectors built by `Function.extend I`:
  pivot coordinate `I i` carries coordinate `i` of
  `-h B^(-1)(…)` (`B^(-1)` the rational inverse of `B`), every other
  coordinate the free part. "Integral" is `IsIntegralVec` (every
  coordinate an integer); `ker A` and `ker_Q A` are the rational
  kernel `kerQ A`; "span" is `Submodule.span ℚ` of the set of all the
  constructed vectors.
* Heights are the largest absolute coordinate, stated for every
  coordinate. `T`, `S` are read as any rational upper bounds of the
  absolute pair coordinates and of the pair 1-norms; the literal maxima
  are such bounds, and the bound `max (h T) (S D / d)` is monotone in
  both, so this is the stated bound at the maxima and no weaker.
* `D` is `maxMinor A`, the largest `|det|` of `A.submatrix id f` over
  all `f : Fin r → Fin n` (repeated columns give zero, reorderings the
  same absolute value), and the gcd of all maximal minors is
  `minorGcd A` (`Finset.gcd`, nonnegative). "D divided by this gcd is
  at least d" is read in ℚ.
* Sign matrix: entries in {1, -1}. The normalized matrix is
  `signNormalize M`; its rows `i ≥ 1` use ℤ division by 2, exact
  because the entries of a row difference are in {-2, 0, 2}. "Apply
  this" means every hypothesis above is imposed on `signNormalize M`.
  "ker A = ker M" is stated over ℚ (`kerQ`) and over ℤ.
  `d = |det M_I|/(2^(r-1) h)` and the height bound are stated in ℚ and
  in ℝ (`r^(r/2)` a real power); "the height bound is at most …" is
  stated both as the inequality between the two bounds and as the
  resulting height bound on every constructed vector.
* The general form: `x ∈ Z^J` is `x : freeCols I → ℤ`, the family is
  `X : ι → freeCols I → ℤ` over any index type, "spanning Q^(n-r)" is
  `Submodule.span ℚ` of its rational image equal to `⊤` in
  `freeCols I → ℚ` (`J` has `n - r` elements), and the congruence is
  `(d : ℤ) ∣ ∑_j (v A_j) x_j`. "Lifts by the same formula" is read as
  the full conclusion: integral, in the kernel, spanning `ker_Q A`,
  with heights at most `max (h T) (S D / d)` for any upper bounds `T`,
  `S` of the infinity norms and 1-norms of the family.
-/
import Mathlib

namespace Collatz.L784

open Matrix

/-- Column `j` of `A`. -/
def col {r n : ℕ} (A : Matrix (Fin r) (Fin n) ℤ) (j : Fin n) : Fin r → ℤ :=
  fun i => A i j

/-- The r-column minor `B = A_I`: column `i` of `B` is column `I i` of `A`. -/
def pivot {r n : ℕ} (A : Matrix (Fin r) (Fin n) ℤ) (I : Fin r → Fin n) :
    Matrix (Fin r) (Fin r) ℤ :=
  A.submatrix id I

/-- `Delta = det B`. -/
def Delta {r n : ℕ} (A : Matrix (Fin r) (Fin n) ℤ) (I : Fin r → Fin n) : ℤ :=
  (pivot A I).det

/-- `delta = Delta / h`. -/
def delta {r n : ℕ} (A : Matrix (Fin r) (Fin n) ℤ) (I : Fin r → Fin n) (h : ℤ) : ℤ :=
  Delta A I / h

/-- `d = |delta|`. -/
def dd {r n : ℕ} (A : Matrix (Fin r) (Fin n) ℤ) (I : Fin r → Fin n) (h : ℤ) : ℕ :=
  (delta A I h).natAbs

/-- The free columns: those not in `I`. -/
def freeCols {r n : ℕ} (I : Fin r → Fin n) : Finset (Fin n) :=
  Finset.univ.filter fun k => ∀ i, I i ≠ k

/-- The hypotheses: `B = A_I` nonsingular, `h` a positive divisor of
`|Delta|`, `j₀` a free column, `vB = delta e_l^t` and
`gcd(delta, v b_0) = 1`. -/
def Hyp {r n : ℕ} (A : Matrix (Fin r) (Fin n) ℤ) (I : Fin r → Fin n) (h : ℤ)
    (v : Fin r → ℤ) (j₀ : Fin n) (l : Fin r) : Prop :=
  Delta A I ≠ 0 ∧ 0 < h ∧ h ∣ |Delta A I| ∧ j₀ ∈ freeCols I ∧
    vecMul v (pivot A I) = Pi.single l (delta A I h) ∧
    Int.gcd (delta A I h) (v ⬝ᵥ col A j₀) = 1

/-- `t_j = (v A_j)(v b_0)^(-1)` modulo `d`. -/
def tRes {r n : ℕ} (A : Matrix (Fin r) (Fin n) ℤ) (I : Fin r → Fin n) (h : ℤ)
    (v : Fin r → ℤ) (j₀ j : Fin n) : ZMod (dd A I h) :=
  ((v ⬝ᵥ col A j : ℤ) : ZMod (dd A I h)) * ((v ⬝ᵥ col A j₀ : ℤ) : ZMod (dd A I h))⁻¹

/-- `B^(-1) c` over ℚ. -/
noncomputable def pivotSolve {r n : ℕ} (A : Matrix (Fin r) (Fin n) ℤ) (I : Fin r → Fin n)
    (c : Fin r → ℚ) : Fin r → ℚ :=
  ((pivot A I).map (Int.cast : ℤ → ℚ))⁻¹ *ᵥ c

/-- The placed vector of the pair `(x, y)` at the free column `j`: `hx` at
`j₀`, `hy` at `j`, zero at the other free coordinates, and
`-h B^(-1)(x b_0 + y A_j)` in the pivot coordinates. -/
noncomputable def pairLift {r n : ℕ} (A : Matrix (Fin r) (Fin n) ℤ) (I : Fin r → Fin n)
    (h : ℤ) (j₀ j : Fin n) (x y : ℤ) : Fin n → ℚ :=
  Function.extend I
    (fun i => -(h : ℚ) * pivotSolve A I (fun i' => (x : ℚ) * A i' j₀ + (y : ℚ) * A i' j) i)
    (fun k => if k = j₀ then (h : ℚ) * x else if k = j then (h : ℚ) * y else 0)

/-- The general lift of `x ∈ Z^J`: free part `hx`, pivot part
`-h B^(-1) sum_j x_j A_j`. -/
noncomputable def familyLift {r n : ℕ} (A : Matrix (Fin r) (Fin n) ℤ) (I : Fin r → Fin n)
    (h : ℤ) (x : freeCols I → ℤ) : Fin n → ℚ :=
  Function.extend I
    (fun i => -(h : ℚ) * pivotSolve A I (fun i' => ∑ j, (x j : ℚ) * A i' j) i)
    (fun k => if hk : k ∈ freeCols I then (h : ℚ) * x ⟨k, hk⟩ else 0)

/-- `D`: the largest absolute r-column minor of `A`. -/
def maxMinor {r n : ℕ} (A : Matrix (Fin r) (Fin n) ℤ) : ℕ :=
  Finset.univ.sup fun f : Fin r → Fin n => (A.submatrix id f).det.natAbs

/-- The gcd of all maximal minors of `A`. -/
def minorGcd {r n : ℕ} (A : Matrix (Fin r) (Fin n) ℤ) : ℤ :=
  Finset.univ.gcd fun f : Fin r → Fin n => (A.submatrix id f).det

/-- The rational kernel `ker_Q A`. -/
def kerQ {r n : ℕ} (A : Matrix (Fin r) (Fin n) ℤ) : Submodule ℚ (Fin n → ℚ) :=
  LinearMap.ker (A.map (Int.cast : ℤ → ℚ)).mulVecLin

/-- A rational vector is integral: every coordinate is an integer. -/
def IsIntegralVec {n : ℕ} (w : Fin n → ℚ) : Prop :=
  ∃ z : Fin n → ℤ, ∀ k, (z k : ℚ) = w k

/-- The pair choices: at every free `j ≠ j₀`, two independent pairs
`(x, y)` with `x + t_j y = 0` modulo `d`. -/
def PairsOK {r n : ℕ} (A : Matrix (Fin r) (Fin n) ℤ) (I : Fin r → Fin n) (h : ℤ)
    (v : Fin r → ℤ) (j₀ : Fin n) (p : Fin n → Fin 2 → ℤ × ℤ) : Prop :=
  ∀ j ∈ freeCols I, j ≠ j₀ →
    (p j 0).1 * (p j 1).2 - (p j 1).1 * (p j 0).2 ≠ 0 ∧
    ∀ k, ((p j k).1 : ZMod (dd A I h)) + tRes A I h v j₀ j * ((p j k).2 : ZMod (dd A I h)) = 0

/-- `T` and `S` bound the absolute pair coordinates and the pair 1-norms. -/
def PairBounds {r n : ℕ} (I : Fin r → Fin n) (j₀ : Fin n) (p : Fin n → Fin 2 → ℤ × ℤ)
    (T S : ℚ) : Prop :=
  ∀ j ∈ freeCols I, j ≠ j₀ → ∀ k,
    |((p j k).1 : ℚ)| ≤ T ∧ |((p j k).2 : ℚ)| ≤ T ∧ |((p j k).1 : ℚ)| + |((p j k).2 : ℚ)| ≤ S

/-- The lifting of the two-variable congruences: the placed vectors are
integral and in `ker A`, together span `ker_Q A`, and have heights at most
`max(hT, S D/d)`. -/
def pairLifting : Prop :=
  ∀ (r n : ℕ) (A : Matrix (Fin r) (Fin n) ℤ), r + 2 ≤ n →
    ∀ (I : Fin r → Fin n) (h : ℤ) (v : Fin r → ℤ) (j₀ : Fin n) (l : Fin r),
      Hyp A I h v j₀ l →
      ∀ p : Fin n → Fin 2 → ℤ × ℤ, PairsOK A I h v j₀ p →
        (∀ j ∈ freeCols I, j ≠ j₀ → ∀ k,
          IsIntegralVec (pairLift A I h j₀ j (p j k).1 (p j k).2) ∧
            pairLift A I h j₀ j (p j k).1 (p j k).2 ∈ kerQ A) ∧
        Submodule.span ℚ {w | ∃ j ∈ freeCols I, j ≠ j₀ ∧ ∃ k,
          w = pairLift A I h j₀ j (p j k).1 (p j k).2} = kerQ A ∧
        ∀ T S : ℚ, PairBounds I j₀ p T S →
          ∀ j ∈ freeCols I, j ≠ j₀ → ∀ k i,
            |pairLift A I h j₀ j (p j k).1 (p j k).2 i| ≤
              max ((h : ℚ) * T) (S * maxMinor A / dd A I h)

/-- The minor content: the gcd of the maximal minors divides `h`, and `D`
divided by it is at least `d`. -/
def minorContent : Prop :=
  ∀ (r n : ℕ) (A : Matrix (Fin r) (Fin n) ℤ), r + 2 ≤ n →
    ∀ (I : Fin r → Fin n) (h : ℤ) (v : Fin r → ℤ) (j₀ : Fin n) (l : Fin r),
      Hyp A I h v j₀ l →
      minorGcd A ∣ h ∧ (dd A I h : ℚ) ≤ (maxMinor A : ℚ) / (minorGcd A : ℚ)

/-- A sign matrix: every entry is `1` or `-1`. -/
def IsSignMatrix {r n : ℕ} (M : Matrix (Fin r) (Fin n) ℤ) : Prop :=
  ∀ i k, M i k = 1 ∨ M i k = -1

/-- Row 0 of `M`, and `(row i of M - row 0 of M)/2` for `i ≥ 1`. -/
def signNormalize {r n : ℕ} (M : Matrix (Fin r) (Fin n) ℤ) : Matrix (Fin r) (Fin n) ℤ :=
  fun i k => if (i : ℕ) = 0 then M i k else (M i k - M ⟨0, i.pos⟩ k) / 2

/-- The sign specialization: `ker A = ker M`, `d = |det M_I|/(2^(r-1)h)`,
and the height bound is at most `max(hT, S r^(r/2)/(2^(r-1)d))`. -/
def signSpecialization : Prop :=
  ∀ (r n : ℕ) (M : Matrix (Fin r) (Fin n) ℤ), IsSignMatrix M → r + 2 ≤ n →
    kerQ (signNormalize M) = kerQ M ∧
    (∀ w : Fin n → ℤ, signNormalize M *ᵥ w = 0 ↔ M *ᵥ w = 0) ∧
    ∀ (I : Fin r → Fin n) (h : ℤ) (v : Fin r → ℤ) (j₀ : Fin n) (l : Fin r),
      Hyp (signNormalize M) I h v j₀ l →
      (dd (signNormalize M) I h : ℚ) = |((pivot M I).det : ℚ)| / (2 ^ (r - 1) * (h : ℚ)) ∧
      ∀ p : Fin n → Fin 2 → ℤ × ℤ, PairsOK (signNormalize M) I h v j₀ p →
        ∀ T S : ℚ, PairBounds I j₀ p T S →
          max ((h : ℝ) * T) ((S : ℝ) * maxMinor (signNormalize M) / dd (signNormalize M) I h) ≤
            max ((h : ℝ) * T) ((S : ℝ) * (r : ℝ) ^ ((r : ℝ) / 2) /
              (2 ^ (r - 1) * dd (signNormalize M) I h)) ∧
          ∀ j ∈ freeCols I, j ≠ j₀ → ∀ k i,
            (|pairLift (signNormalize M) I h j₀ j (p j k).1 (p j k).2 i| : ℝ) ≤
              max ((h : ℝ) * T) ((S : ℝ) * (r : ℝ) ^ ((r : ℝ) / 2) /
                (2 ^ (r - 1) * dd (signNormalize M) I h))

/-- The general form: any integer family spanning `Q^J` in the congruence
`sum_j (v A_j) x_j = 0` modulo `d` lifts integrally into `ker A`, spans
`ker_Q A`, with heights at most `max(hT, S D/d)`. -/
def familyLifting : Prop :=
  ∀ (r n : ℕ) (A : Matrix (Fin r) (Fin n) ℤ), r + 2 ≤ n →
    ∀ (I : Fin r → Fin n) (h : ℤ) (v : Fin r → ℤ) (j₀ : Fin n) (l : Fin r),
      Hyp A I h v j₀ l →
      ∀ (ι : Type) (X : ι → freeCols I → ℤ),
        (∀ a, ((dd A I h : ℕ) : ℤ) ∣ ∑ j : freeCols I, (v ⬝ᵥ col A j) * X a j) →
        Submodule.span ℚ (Set.range fun a => fun j => (X a j : ℚ)) = ⊤ →
        (∀ a, IsIntegralVec (familyLift A I h (X a)) ∧ familyLift A I h (X a) ∈ kerQ A) ∧
        Submodule.span ℚ (Set.range fun a => familyLift A I h (X a)) = kerQ A ∧
        ∀ T S : ℚ, (∀ a j, |(X a j : ℚ)| ≤ T) → (∀ a, ∑ j, |(X a j : ℚ)| ≤ S) →
          ∀ a k, |familyLift A I h (X a) k| ≤ max ((h : ℚ) * T) (S * maxMinor A / dd A I h)

/-- The full claim: the pair lifting, the minor content, the sign
specialization and the general family lifting. -/
def statement : Prop :=
  pairLifting ∧ minorContent ∧ signSpecialization ∧ familyLifting

end Collatz.L784
