/-
Collatz/G2Divergence/L800_ImageQuotientResidueCover/Statement.lean -- the
statement of claim L800 (image quotient residue cover).

Wiki claim: wiki/theory/g2_divergence/L800_image_quotient_residue_cover.
Statement field: Let A be a full-row-rank integer r by n matrix, n>r. Put
L=A Z^n, let g be the gcd of all maximal minors, and let D be
their largest absolute value. Choose an invertible column minor
B=A_I with determinant Delta, and write J for the free columns.
Suppose psi:L/B Z^r -> Z/dZ is surjective, d>=1, with a free
column j_0 having unit image. Let gamma be a positive divisor
of g and put kappa=|Delta|/(gamma d), an integer.
For J_0 contained in J, containing j_0 and of size m, let
b_1,...,b_m be independent integer vectors in
K_0={x in Z^J_0: sum_j psi(A_j)x_j=0 modulo d}.
Put T=max_i ||b_i||_infinity, R=(1/2)sum_i ||b_i||_infinity,
U=max(T,1,R), and S=max(mT,1+mR).
Then ker_Q A is spanned by n-r integer vectors, of heights
at most max(kappa U,S D/(gamma d)). They are obtained by
adjoining to the anchor basis one vector e_j-y_j for each
j in J\J_0, where y_j is an integral anchor representative
of psi(A_j) with ||y_j||_infinity<=R, and lifting a free
vector x by free part kappa x and pivot part
-kappa B^(-1) sum_j x_j A_j. Neither a basis of L nor
generation of K_0 over Z is required.
In particular, for n=2r+1, r>=2, if
T,R<=2^(r/2) and max(kappa,D/(gamma d))<=2^(3r), the
entire family has height at most 2^((9/2)r).

Rendering notes:

* `A : Matrix (Fin r) (Fin n) ℤ`; "full row rank" is rank `r` over ℚ
  and `n > r` is `r < n`. The column minor is given by
  `I : Fin r → Fin n` (column `i` of `B` is column `I i` of `A`),
  `B = pivot A I`, and "invertible" is `Delta A I ≠ 0`, which forces `I`
  injective. The free columns `J` are `freeCols I`, the columns not of
  the form `I i`.
* `L = A Z^n` is the subgroup `colImage A` of `Z^r`, `B Z^r` is
  `pivotImage A I`, and `L/B Z^r` is the literal quotient group
  `ImageQuot A I` of `L` by `B Z^r ∩ L` (`B Z^r ≤ L`, so this is
  `B Z^r`). `psi` is an additive homomorphism `ImageQuot A I →+ ZMod d`,
  `psi(A_j)` is `psi` of the class `colClass A I j` of the column `A_j`,
  and "unit image" is `IsUnit` in `ZMod d`.
* The gcd `g` of all maximal minors is `minorGcd A` (`Finset.gcd`,
  nonnegative) and `D` is `maxMinor A`, both taken over
  `A.submatrix id f` for all `f : Fin r → Fin n`: repeated columns give
  zero and reorderings change only the sign, so these are the gcd and
  the largest absolute value of the r by r minors. "`gamma` a positive
  divisor of `g`" is `0 < gamma` with `(gamma : ℤ) ∣ minorGcd A`.
* "`kappa = |Delta|/(gamma d)`, an integer" is stated as the
  divisibility `gamma d ∣ Delta` (part `kappaIntegral`), and `kappa` is
  the exact natural quotient `kappa A I γ d`.
* `Z^J_0` is `J₀ → ℤ` for a finset `J₀ ⊆ freeCols I` with `j₀ ∈ J₀` and
  `J₀.card = m`; the family is `b : Fin m → J₀ → ℤ`, "independent" is
  linear independence over ℚ (equivalently over ℤ) of the rational
  images, and membership in `K_0` is `residue psi J₀ (b i) = 0`, the
  residue of `x` being `sum_(j in J₀) psi(A_j) x_j` in `ZMod d`.
* `||·||_infinity` is `supNorm` (largest absolute coordinate). `T`,
  `R`, `U`, `S` are `heightT b : ℕ`, `radiusR b`, `boundU b`,
  `boundS m b : ℝ`; the height bound `max(kappa U, S D/(gamma d))` is
  read in ℝ.
* "An integral anchor representative of `psi(A_j)` with
  `||y_j||_infinity <= R`" is `y j : J₀ → ℤ` with
  `residue psi J₀ (y j) = psi(A_j)` and `supNorm (y j) ≤ R`; the choice
  for all `j ∈ J \ J_0` is `y : (freeCols I \ J₀) → J₀ → ℤ` with
  `RepsOK`. The claim is read as: such representatives exist, and for
  every such choice the family has all the stated properties.
* The free family is `freeFamily I J₀ b y`, indexed by
  `Fin m ⊕ (freeCols I \ J₀)`: the anchor basis embedded in `Z^J` by
  zero outside `J₀` (`anchorEmbed`), and `e_j - y_j` for each
  `j ∈ J \ J_0`. The lift of a free vector `x` is `familyLift A I kappa x`,
  a rational vector built by `Function.extend I`: pivot coordinate `I i`
  carries coordinate `i` of `-kappa B^(-1) sum_j x_j A_j` (`B^(-1)` the
  rational inverse), every free coordinate `j` carries `kappa x_j`.
* "`ker_Q A` is spanned by n-r integer vectors" is: the index type has
  `n - r` elements, every lifted vector is integral (`IsIntegralVec`)
  and lies in `kerQ A`, and the ℚ-span of the lifted vectors is
  `kerQ A`. Heights are the largest absolute coordinate, stated for
  every coordinate. "Neither a basis of L nor generation of K_0 over Z
  is required" records that no such hypothesis is imposed.
* The numerical case: `n = 2 r + 1`, `2 ≤ r`, `T ≤ 2^(r/2)`,
  `R ≤ 2^(r/2)` and `max(kappa, D/(gamma d)) ≤ 2^(3r)` in ℝ (`2^(r/2)`
  a real power) give height at most `2^((9/2) r)` for every coordinate
  of every lifted vector, for every choice of representatives as above.
-/
import Mathlib

namespace Collatz.L800

open Matrix

/-- Column `j` of `A`. -/
def col {r n : ℕ} (A : Matrix (Fin r) (Fin n) ℤ) (j : Fin n) : Fin r → ℤ :=
  fun i => A i j

/-- The column minor `B = A_I`: column `i` of `B` is column `I i` of `A`. -/
def pivot {r n : ℕ} (A : Matrix (Fin r) (Fin n) ℤ) (I : Fin r → Fin n) :
    Matrix (Fin r) (Fin r) ℤ :=
  A.submatrix id I

/-- `Delta = det B`. -/
def Delta {r n : ℕ} (A : Matrix (Fin r) (Fin n) ℤ) (I : Fin r → Fin n) : ℤ :=
  (pivot A I).det

/-- The free columns `J`: those not in `I`. -/
def freeCols {r n : ℕ} (I : Fin r → Fin n) : Finset (Fin n) :=
  Finset.univ.filter fun k => ∀ i, I i ≠ k

/-- The column image `L = A Z^n`. -/
def colImage {r n : ℕ} (A : Matrix (Fin r) (Fin n) ℤ) : AddSubgroup (Fin r → ℤ) :=
  (LinearMap.range A.mulVecLin).toAddSubgroup

/-- The pivot image `B Z^r`. -/
def pivotImage {r n : ℕ} (A : Matrix (Fin r) (Fin n) ℤ) (I : Fin r → Fin n) :
    AddSubgroup (Fin r → ℤ) :=
  (LinearMap.range (pivot A I).mulVecLin).toAddSubgroup

/-- The quotient group `L / B Z^r`. -/
abbrev ImageQuot {r n : ℕ} (A : Matrix (Fin r) (Fin n) ℤ) (I : Fin r → Fin n) : Type :=
  ↥(colImage A) ⧸ (pivotImage A I).addSubgroupOf (colImage A)

/-- The class of the column `A_j` in `L / B Z^r`. -/
def colClass {r n : ℕ} (A : Matrix (Fin r) (Fin n) ℤ) (I : Fin r → Fin n) (j : Fin n) :
    ImageQuot A I :=
  QuotientAddGroup.mk ⟨col A j, ⟨Pi.single j 1, by
    funext i
    simp [col, mulVec_single]⟩⟩

/-- `D`: the largest absolute r-column minor of `A`. -/
def maxMinor {r n : ℕ} (A : Matrix (Fin r) (Fin n) ℤ) : ℕ :=
  Finset.univ.sup fun f : Fin r → Fin n => (A.submatrix id f).det.natAbs

/-- `g`: the gcd of all maximal minors of `A`. -/
def minorGcd {r n : ℕ} (A : Matrix (Fin r) (Fin n) ℤ) : ℤ :=
  Finset.univ.gcd fun f : Fin r → Fin n => (A.submatrix id f).det

/-- `kappa = |Delta| / (gamma d)`. -/
def kappa {r n : ℕ} (A : Matrix (Fin r) (Fin n) ℤ) (I : Fin r → Fin n) (γ d : ℕ) : ℕ :=
  (Delta A I).natAbs / (γ * d)

/-- The infinity norm `||x||_infinity`. -/
def supNorm {ι : Type} [Fintype ι] (x : ι → ℤ) : ℕ :=
  Finset.univ.sup fun j => (x j).natAbs

/-- The residue `sum_(j in J₀) psi(A_j) x_j` in `ZMod d` of `x ∈ Z^J_0`. -/
def residue {r n d : ℕ} {A : Matrix (Fin r) (Fin n) ℤ} {I : Fin r → Fin n}
    (psi : ImageQuot A I →+ ZMod d) (J₀ : Finset (Fin n)) (x : J₀ → ℤ) : ZMod d :=
  ∑ j : J₀, psi (colClass A I j) * (x j : ZMod d)

/-- `T = max_i ||b_i||_infinity`. -/
def heightT {m n : ℕ} {J₀ : Finset (Fin n)} (b : Fin m → J₀ → ℤ) : ℕ :=
  Finset.univ.sup fun i => supNorm (b i)

/-- `R = (1/2) sum_i ||b_i||_infinity`. -/
noncomputable def radiusR {m n : ℕ} {J₀ : Finset (Fin n)} (b : Fin m → J₀ → ℤ) : ℝ :=
  (1 / 2) * ∑ i, (supNorm (b i) : ℝ)

/-- `U = max(T, 1, R)`. -/
noncomputable def boundU {m n : ℕ} {J₀ : Finset (Fin n)} (b : Fin m → J₀ → ℤ) : ℝ :=
  max (heightT b : ℝ) (max 1 (radiusR b))

/-- `S = max(m T, 1 + m R)`. -/
noncomputable def boundS {n : ℕ} {J₀ : Finset (Fin n)} (m : ℕ) (b : Fin m → J₀ → ℤ) : ℝ :=
  max ((m : ℝ) * heightT b) (1 + (m : ℝ) * radiusR b)

/-- `B^(-1) c` over ℚ. -/
noncomputable def pivotSolve {r n : ℕ} (A : Matrix (Fin r) (Fin n) ℤ) (I : Fin r → Fin n)
    (c : Fin r → ℚ) : Fin r → ℚ :=
  ((pivot A I).map (Int.cast : ℤ → ℚ))⁻¹ *ᵥ c

/-- The lift of a free vector `x ∈ Z^J`: free part `h x`, pivot part
`-h B^(-1) sum_j x_j A_j`. -/
noncomputable def familyLift {r n : ℕ} (A : Matrix (Fin r) (Fin n) ℤ) (I : Fin r → Fin n)
    (h : ℤ) (x : freeCols I → ℤ) : Fin n → ℚ :=
  Function.extend I
    (fun i => -(h : ℚ) * pivotSolve A I (fun i' => ∑ j, (x j : ℚ) * A i' j) i)
    (fun k => if hk : k ∈ freeCols I then (h : ℚ) * x ⟨k, hk⟩ else 0)

/-- `Z^J_0` embedded in `Z^J` by zero outside `J₀`. -/
def anchorEmbed {r n : ℕ} (I : Fin r → Fin n) (J₀ : Finset (Fin n)) (x : J₀ → ℤ) :
    freeCols I → ℤ :=
  fun j => if hj : (j : Fin n) ∈ J₀ then x ⟨j, hj⟩ else 0

/-- The free family: the embedded anchor basis and `e_j - y_j` for each
`j ∈ J \ J_0`. -/
def freeFamily {r n m : ℕ} (I : Fin r → Fin n) (J₀ : Finset (Fin n)) (b : Fin m → J₀ → ℤ)
    (y : ↥(freeCols I \ J₀) → J₀ → ℤ) : Fin m ⊕ ↥(freeCols I \ J₀) → freeCols I → ℤ
  | Sum.inl i => anchorEmbed I J₀ (b i)
  | Sum.inr j => fun j' => (if (j' : Fin n) = j then 1 else 0) - anchorEmbed I J₀ (y j) j'

/-- The rational kernel `ker_Q A`. -/
def kerQ {r n : ℕ} (A : Matrix (Fin r) (Fin n) ℤ) : Submodule ℚ (Fin n → ℚ) :=
  LinearMap.ker (A.map (Int.cast : ℤ → ℚ)).mulVecLin

/-- A rational vector is integral: every coordinate is an integer. -/
def IsIntegralVec {n : ℕ} (w : Fin n → ℚ) : Prop :=
  ∃ z : Fin n → ℤ, ∀ k, (z k : ℚ) = w k

/-- The matrix hypotheses: full row rank, `n > r`, `B` invertible, `d ≥ 1`,
`psi` surjective, `j₀` a free column of unit image, and `gamma` a
positive divisor of `g`. -/
def Hyp {r n d : ℕ} (A : Matrix (Fin r) (Fin n) ℤ) (I : Fin r → Fin n)
    (psi : ImageQuot A I →+ ZMod d) (j₀ : Fin n) (γ : ℕ) : Prop :=
  (A.map (Int.cast : ℤ → ℚ)).rank = r ∧ r < n ∧ Delta A I ≠ 0 ∧ 1 ≤ d ∧
    Function.Surjective psi ∧ j₀ ∈ freeCols I ∧ IsUnit (psi (colClass A I j₀)) ∧
    0 < γ ∧ (γ : ℤ) ∣ minorGcd A

/-- The anchor hypotheses: `J₀ ⊆ J` contains `j₀` and has size `m`, and
`b_1, …, b_m` are independent vectors of `K_0`. -/
def AnchorHyp {r n d m : ℕ} {A : Matrix (Fin r) (Fin n) ℤ} {I : Fin r → Fin n}
    (psi : ImageQuot A I →+ ZMod d) (j₀ : Fin n) (J₀ : Finset (Fin n))
    (b : Fin m → J₀ → ℤ) : Prop :=
  J₀ ⊆ freeCols I ∧ j₀ ∈ J₀ ∧ J₀.card = m ∧
    LinearIndependent ℚ (fun i j => (b i j : ℚ)) ∧ ∀ i, residue psi J₀ (b i) = 0

/-- `y_j` is an integral anchor representative of `psi(A_j)` with
`||y_j||_infinity <= R`, for every `j ∈ J \ J_0`. -/
def RepsOK {r n d m : ℕ} {A : Matrix (Fin r) (Fin n) ℤ} {I : Fin r → Fin n}
    (psi : ImageQuot A I →+ ZMod d) (J₀ : Finset (Fin n)) (b : Fin m → J₀ → ℤ)
    (y : ↥(freeCols I \ J₀) → J₀ → ℤ) : Prop :=
  ∀ j, residue psi J₀ (y j) = psi (colClass A I j) ∧ (supNorm (y j) : ℝ) ≤ radiusR b

/-- "`kappa = |Delta|/(gamma d)`, an integer". -/
def kappaIntegral : Prop :=
  ∀ (r n d : ℕ) (A : Matrix (Fin r) (Fin n) ℤ) (I : Fin r → Fin n)
    (psi : ImageQuot A I →+ ZMod d) (j₀ : Fin n) (γ : ℕ),
    Hyp A I psi j₀ γ → ((γ * d : ℕ) : ℤ) ∣ Delta A I

/-- The spanning family: representatives exist, and for every choice the
`n - r` lifted vectors are integral, lie in `ker_Q A`, span it, and have
heights at most `max(kappa U, S D/(gamma d))`. -/
def residueCover : Prop :=
  ∀ (r n d : ℕ) (A : Matrix (Fin r) (Fin n) ℤ) (I : Fin r → Fin n)
    (psi : ImageQuot A I →+ ZMod d) (j₀ : Fin n) (γ : ℕ),
    Hyp A I psi j₀ γ →
    ∀ (m : ℕ) (J₀ : Finset (Fin n)) (b : Fin m → J₀ → ℤ), AnchorHyp psi j₀ J₀ b →
      (∃ y : ↥(freeCols I \ J₀) → J₀ → ℤ, RepsOK psi J₀ b y) ∧
      ∀ y : ↥(freeCols I \ J₀) → J₀ → ℤ, RepsOK psi J₀ b y →
        Fintype.card (Fin m ⊕ ↥(freeCols I \ J₀)) = n - r ∧
        (∀ a, IsIntegralVec (familyLift A I (kappa A I γ d) (freeFamily I J₀ b y a)) ∧
          familyLift A I (kappa A I γ d) (freeFamily I J₀ b y a) ∈ kerQ A ∧
          ∀ k, |((familyLift A I (kappa A I γ d) (freeFamily I J₀ b y a) k : ℚ) : ℝ)| ≤
            max ((kappa A I γ d : ℝ) * boundU b)
              (boundS m b * maxMinor A / ((γ : ℝ) * d))) ∧
        Submodule.span ℚ
            (Set.range fun a => familyLift A I (kappa A I γ d) (freeFamily I J₀ b y a)) =
          kerQ A

/-- The numerical case `n = 2r + 1`, `r ≥ 2`: with `T, R ≤ 2^(r/2)` and
`max(kappa, D/(gamma d)) ≤ 2^(3r)`, the entire family has height at most
`2^((9/2) r)`. -/
def numericCase : Prop :=
  ∀ (r n d : ℕ) (A : Matrix (Fin r) (Fin n) ℤ) (I : Fin r → Fin n)
    (psi : ImageQuot A I →+ ZMod d) (j₀ : Fin n) (γ : ℕ),
    Hyp A I psi j₀ γ →
    ∀ (m : ℕ) (J₀ : Finset (Fin n)) (b : Fin m → J₀ → ℤ), AnchorHyp psi j₀ J₀ b →
      n = 2 * r + 1 → 2 ≤ r →
      (heightT b : ℝ) ≤ (2 : ℝ) ^ ((r : ℝ) / 2) → radiusR b ≤ (2 : ℝ) ^ ((r : ℝ) / 2) →
      max (kappa A I γ d : ℝ) ((maxMinor A : ℝ) / ((γ : ℝ) * d)) ≤ (2 : ℝ) ^ (3 * r) →
      ∀ y : ↥(freeCols I \ J₀) → J₀ → ℤ, RepsOK psi J₀ b y →
        ∀ a k, |((familyLift A I (kappa A I γ d) (freeFamily I J₀ b y a) k : ℚ) : ℝ)| ≤
          (2 : ℝ) ^ ((9 / 2 : ℝ) * r)

/-- The full claim: `kappa` is an integer, the residue cover spans
`ker_Q A` with the stated heights, and the numerical case. -/
def statement : Prop :=
  kappaIntegral ∧ residueCover ∧ numericCase

end Collatz.L800
