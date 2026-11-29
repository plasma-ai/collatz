/-
Collatz/G1Tower/L3515_ExactCorrectionImages/Statement.lean -- the statement
of claim L3515 (exact images of high-degree correction sources).

Wiki claim: wiki/theory/g1_tower/L3515_exact_correction_images.
Statement field: Let p>=3 be odd, q=2/p, and f an integer-coefficient formal
power series with f_0=1. Fix D>=1 and 1<=J<L. Suppose
h=gcd(f_1,...,f_(L-J)) is positive and odd. Let I be the
Z-module of images p^L P(q,z), where
P=sum_(k=1..D) A_k(x)z^k-[sum A_k(x)f(x)^k]_(<=L),
A_k lies in x^J Z[x], and deg A_k<=L. For an integer r
congruent to f(q) modulo 2^(L+1), I is exactly the set of
integer polynomials R of degree at most D satisfying:
every coefficient of R is divisible by 2^J;
R(r)=0 modulo 2^(L+1); and R(1)=0 modulo h.
The constant polynomials in I are exactly 2^(L+1)h Z.
No small-height assertion follows from this module identity alone.

Rendering notes:

* `p`, `L`, `J`, `D` are natural numbers with `3 ≤ p`, `Odd p`, `1 ≤ D`,
  `1 ≤ J`, `J < L`; `f` is `PowerSeries ℤ` with `coeff 0 f = 1`.
* `h` is `(Finset.Icc 1 (L - J)).gcd (fun i => coeff i f)` in `ℤ`
  (the normalized gcd, so nonnegative), with `0 < h` and `Odd h`.
* A source is a family `A : ℕ → ℤ[X]` read on `k = 1, …, D`
  (`IsSource`): `X ^ J ∣ A k` is `A_k ∈ x^J ℤ[x]` and `natDegree ≤ L`
  is `deg A_k ≤ L`.
* `[·]_(≤L)` is `PowerSeries.trunc (L + 1)` of the power series
  `∑ A_k f^k` (`correctionConst`); `P(q, z)` is read in `ℚ[z]` with `z`
  the polynomial variable `X`, so `sourceImage` is
  `p^L (∑ A_k(q) z^k - [∑ A_k f^k]_(≤L)(q))` with `q = 2 / p` in `ℚ`.
* `I` is the set of images of sources (`{S | ∃ A, IsSource … ∧ S =
  sourceImage …}`); the images are closed under sums, so this is the
  `ℤ`-module they generate. "Integer polynomials `R`" are `R : ℤ[X]`
  compared through `Polynomial.map (Int.castRingHom ℚ)`; `R(r)` and `R(1)`
  are `R.eval r` and `R.eval 1` in `ℤ`.
* "`r` congruent to `f(q)` modulo `2^(L+1)`" is read in `ZMod (2^(L+1))`,
  where `p` is invertible: `(r : ZMod _) = ∑_(i ≤ L) f_i (2 p⁻¹)^i`.
  The terms `i > L` of `f(q)` are divisible by `2^(L+1)` and are dropped.
* "The constant polynomials in `I`" is `∀ c : ℚ, C c ∈ I ↔ ∃ m : ℤ,
  c = 2^(L+1) * h * m`.
* The closing sentence "No small-height assertion follows from this module
  identity alone" is a remark about what is not claimed; it adds no
  assertion to `statement`.
-/
import Mathlib

namespace Collatz.L3515

open Polynomial

/-- `[∑_(k=1..D) A_k f^k]_(≤L)`, the truncation to degree `≤ L`. -/
noncomputable def correctionConst (f : PowerSeries ℤ) (L D : ℕ) (A : ℕ → ℤ[X]) : ℤ[X] :=
  PowerSeries.trunc (L + 1) (∑ k ∈ Finset.Icc 1 D, ((A k : ℤ[X]) : PowerSeries ℤ) * f ^ k)

/-- A source: each `A_k` (`1 ≤ k ≤ D`) lies in `x^J ℤ[x]` and has degree `≤ L`. -/
def IsSource (J L D : ℕ) (A : ℕ → ℤ[X]) : Prop :=
  ∀ k ∈ Finset.Icc 1 D, X ^ J ∣ A k ∧ (A k).natDegree ≤ L

/-- The image `p^L P(q, z)` of a source, with `q = 2 / p` and `z = X`. -/
noncomputable def sourceImage (p L D : ℕ) (f : PowerSeries ℤ) (A : ℕ → ℤ[X]) : ℚ[X] :=
  C ((p : ℚ) ^ L) *
    (∑ k ∈ Finset.Icc 1 D, C (((A k).map (Int.castRingHom ℚ)).eval (2 / (p : ℚ))) * X ^ k -
      C (((correctionConst f L D A).map (Int.castRingHom ℚ)).eval (2 / (p : ℚ))))

/-- The set `I` of images of sources. -/
def imageModule (p L J D : ℕ) (f : PowerSeries ℤ) : Set ℚ[X] :=
  {S | ∃ A : ℕ → ℤ[X], IsSource J L D A ∧ S = sourceImage p L D f A}

/-- The full claim: the exact description of `I` and of its constant
polynomials. -/
def statement : Prop :=
  ∀ (p L J D : ℕ) (f : PowerSeries ℤ), 3 ≤ p → Odd p → PowerSeries.coeff 0 f = 1 →
    1 ≤ D → 1 ≤ J → J < L →
    ∀ h : ℤ, h = (Finset.Icc 1 (L - J)).gcd (fun i => PowerSeries.coeff i f) →
      0 < h → Odd h →
      ∀ r : ℤ,
        (r : ZMod (2 ^ (L + 1))) =
          ∑ i ∈ Finset.range (L + 1), ((PowerSeries.coeff i f : ℤ) : ZMod (2 ^ (L + 1))) *
            (2 * (p : ZMod (2 ^ (L + 1)))⁻¹) ^ i →
        (imageModule p L J D f =
          {S | ∃ R : ℤ[X], S = R.map (Int.castRingHom ℚ) ∧ R.natDegree ≤ D ∧
            (∀ k, (2 : ℤ) ^ J ∣ R.coeff k) ∧ (2 : ℤ) ^ (L + 1) ∣ R.eval r ∧ h ∣ R.eval 1}) ∧
        (∀ c : ℚ, C c ∈ imageModule p L J D f ↔ ∃ m : ℤ, c = 2 ^ (L + 1) * h * m)

end Collatz.L3515
