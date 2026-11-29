/-
Collatz/G1Tower/L3498_GradedSourceCeiling/Statement.lean -- the
statement of claim L3498 (graded full-source norms and bank exclusions).

Wiki claim: wiki/theory/g1_tower/L3498_graded_source_ceiling.
Statement field: For odd p>=3 and b>=0 define W_(L,b)(C)=sum_(i,k)|c_(i,k)|2^i p^(L-i)b^k
on integer polynomials C(q,Z) of q-degree at most L. This weighted
coefficient norm (a seminorm when b=0) is submultiplicative with
additive q-degrees, and |p^L C(2/p,b)|<=W_(L,b)(C).
If f has nonnegative integer coefficients, e is 1 or -1,
C=sum_(k=1)^D (-e)^k A_k(q)Z^k-B(q), deg A_k<=L,
and B=[sum A_k f^k]_(0..L), put a_k=sum_i |A_(k,i)|2^i p^(L-i)
and F_L=sum_(i<=L)f_i(2/p)^i. Then U_b=W_(L,b)(C) satisfies
U_b<=sum_k a_k(b^k+F_L^k)<=V_b=sum_k a_k(b+F_L)^k.
For a nonzero R=p^L C(2/p,Z), g=content(R)>0, z=R/g and a certified
order kappa at alpha=-e f(2/p), if alpha=N is one positive integer and
z(N) is nonzero, then 2^kappa g<=U_N. Thus U_b<2^kappa g excludes
all such banks N<=b. For N>=1, U_N<=N^D U_1 and
(2^kappa g/V_1)^(1/D)<=(N+F_L)/(1+F_L).

Rendering notes:

* An integer polynomial `C(q,Z)` is `C : ℤ[X][X]`, the outer variable
  `Z`, so `c_(i,k)` is `(C.coeff k).coeff i`; "q-degree at most L" is
  `QDegLE L C`. `p` is a natural number with `Odd p` and `3 ≤ p`; the
  bank `b` is a real number with `0 ≤ b` (the integer banks `N` are
  natural numbers cast to ℝ). `W_(L,b)` is `W p L b`, with the inner
  q-weighted sum `wq p L` over the support, the convention `0 ^ 0 = 1`
  (so at `b = 0` only the `Z`-degree-0 part survives).
* "Seminorm for every `b ≥ 0`, norm for `b > 0`" is: `W` is
  nonnegative, subadditive, and absolutely homogeneous under integer
  scalars on polynomials of q-degree at most `L`, and for `b > 0` it
  vanishes only at `0`. "Submultiplicative with additive q-degrees" is
  `QDegLE (L₁ + L₂) (C₁ * C₂)` together with
  `W (L₁ + L₂) (C₁ * C₂) ≤ W L₁ C₁ * W L₂ C₂`.
* `C(2/p, b)` is `evalC p b C`, the `eval₂` of `C` at `Z = b` over the
  evaluation `q = 2/p` into ℝ.
* The nonnegative integer coefficients of `f` are `f : ℕ → ℕ`, read as
  the power series `fSeries f` (so `f` may be an infinite series; only
  `f_0, …, f_L` enter). `e` is an integer with `e = 1 ∨ e = -1`. The
  `A_k` are `A : ℕ → ℤ[X]`, with the degree hypothesis only for
  `1 ≤ k ≤ D`. `B` is `truncB`, the truncation of
  `∑ A_k f^k` to degrees `0..L` (`PowerSeries.trunc (L + 1)`), and
  `C` is `sourceC`. `a_k` is `wq p L (A k)`, `F_L` is `FL`, `U_b` is
  `W p L b (sourceC …)`, and `V_b` is `Vb`. The two inequalities are
  stated for every real `b ≥ 0`.
* `R = p^L C(2/p, Z)` is the integer polynomial `Rpoly p L C` (for
  q-degree at most `L` its coefficients are the integers
  `∑_i c_(i,k) 2^i p^(L-i)`), `g` is `R.content` and `z = R/g` is
  `R.primPart`.
* "A certified order `κ` at `α = -e f(2/p)`" is read, as the proof's
  "z(N) is divisible by 2^κ" requires, as a 2-adic statement:
  `α` is `alpha2 e p f`, the 2-adic value (in ℚ_[2], `2/p` having
  2-adic norm `1/2`) of `-e f(2/p)`, and `CertifiedOrder z α κ` says
  that `z(α)` has 2-adic norm at most `2^(-κ)`, `κ : ℕ`. The
  hypothesis "`α = N` is one positive integer" is
  `alpha2 e p f = (N : ℚ_[2])` with `N : ℕ`, `1 ≤ N`, and "z(N)
  nonzero" is `z.eval (N : ℤ) ≠ 0`.
* "Thus `U_b < 2^κ g` excludes all such banks `N ≤ b`": for every
  such `N` with `(N : ℝ) ≤ b`, the conjunction `α = N` and
  `z(N) ≠ 0` is false. The last assertion `(2^κ g/V_1)^(1/D) ≤
  (N+F_L)/(1+F_L)` is stated under the integer-ceiling hypotheses on
  `N` (`α = N`, `z(N) ≠ 0`) and with `1 ≤ D`, as the `1/D` power and
  the proof's `V_1 > 0` require; the real power is `Real.rpow`.
  `U_N ≤ N^D U_1` holds for every natural `N ≥ 1`.
-/
import Mathlib
import Collatz.Core

namespace Collatz.L3498

open Polynomial

/-- `C` has q-degree at most `L`: every `Z`-coefficient has degree at
most `L` in `q`. -/
def QDegLE (L : ℕ) (C : ℤ[X][X]) : Prop :=
  ∀ k, (C.coeff k).natDegree ≤ L

/-- The inner weighted sum `∑_i |c_i| 2^i p^(L-i)` of a `q`-polynomial. -/
noncomputable def wq (p L : ℕ) (q : ℤ[X]) : ℝ :=
  ∑ i ∈ q.support, |(q.coeff i : ℝ)| * 2 ^ i * (p : ℝ) ^ (L - i)

/-- `W_(L,b)(C) = ∑_(i,k) |c_(i,k)| 2^i p^(L-i) b^k`. -/
noncomputable def W (p L : ℕ) (b : ℝ) (C : ℤ[X][X]) : ℝ :=
  ∑ k ∈ C.support, wq p L (C.coeff k) * b ^ k

/-- `C(2/p, b)`: evaluate `q = 2/p`, then `Z = b`, in ℝ. -/
noncomputable def evalC (p : ℕ) (b : ℝ) (C : ℤ[X][X]) : ℝ :=
  C.eval₂ (eval₂RingHom (Int.castRingHom ℝ) (2 / (p : ℝ))) b

/-- The power series with the coefficients of `f`. -/
def fSeries (f : ℕ → ℕ) : PowerSeries ℤ :=
  PowerSeries.mk fun i => (f i : ℤ)

/-- `B = [∑_(k=1)^D A_k f^k]_(0..L)`: the truncation to degrees `0..L`. -/
noncomputable def truncB (L D : ℕ) (f : ℕ → ℕ) (A : ℕ → ℤ[X]) : ℤ[X] :=
  PowerSeries.trunc (L + 1)
    (∑ k ∈ Finset.Icc 1 D, (A k : PowerSeries ℤ) * fSeries f ^ k)

/-- `C = ∑_(k=1)^D (-e)^k A_k(q) Z^k - B(q)`. -/
noncomputable def sourceC (L D : ℕ) (e : ℤ) (f : ℕ → ℕ) (A : ℕ → ℤ[X]) :
    ℤ[X][X] :=
  ∑ k ∈ Finset.Icc 1 D, monomial k ((-e) ^ k • A k) -
    Polynomial.C (truncB L D f A)

/-- `F_L = ∑_(i≤L) f_i (2/p)^i`. -/
noncomputable def FL (p L : ℕ) (f : ℕ → ℕ) : ℝ :=
  ∑ i ∈ Finset.range (L + 1), (f i : ℝ) * (2 / (p : ℝ)) ^ i

/-- `V_b = ∑_k a_k (b + F_L)^k`, with `a_k = wq p L (A k)`. -/
noncomputable def Vb (p L D : ℕ) (f : ℕ → ℕ) (A : ℕ → ℤ[X]) (b : ℝ) : ℝ :=
  ∑ k ∈ Finset.Icc 1 D, wq p L (A k) * (b + FL p L f) ^ k

/-- `R = p^L C(2/p, Z)` as an integer polynomial in `Z`. -/
noncomputable def Rpoly (p L : ℕ) (C : ℤ[X][X]) : ℤ[X] :=
  ∑ k ∈ C.support, monomial k
    (∑ i ∈ (C.coeff k).support,
      (C.coeff k).coeff i * 2 ^ i * (p : ℤ) ^ (L - i))

/-- The 2-adic value `α = -e f(2/p)`. -/
noncomputable def alpha2 (e : ℤ) (p : ℕ) (f : ℕ → ℕ) : ℚ_[2] :=
  -(e : ℚ_[2]) * ∑' i, ((f i : ℕ) : ℚ_[2]) * (2 / (p : ℚ_[2])) ^ i

/-- `z` has certified order `κ` at `α`: `z(α)` has 2-adic norm at most
`2^(-κ)`. -/
def CertifiedOrder (z : ℤ[X]) (α : ℚ_[2]) (κ : ℕ) : Prop :=
  ‖(z.map (Int.castRingHom ℚ_[2])).eval α‖ ≤ ((2 : ℝ) ^ κ)⁻¹

/-- The norm properties: seminorm (norm for `b > 0`), submultiplicative
with additive q-degrees, and the evaluation bound. -/
def normStatement : Prop :=
  ∀ p : ℕ, Odd p → 3 ≤ p → ∀ b : ℝ, 0 ≤ b →
    (∀ L : ℕ, ∀ C : ℤ[X][X], QDegLE L C → 0 ≤ W p L b C) ∧
    (∀ L : ℕ, ∀ C₁ C₂ : ℤ[X][X], QDegLE L C₁ → QDegLE L C₂ →
      W p L b (C₁ + C₂) ≤ W p L b C₁ + W p L b C₂) ∧
    (∀ L : ℕ, ∀ (m : ℤ) (C : ℤ[X][X]), QDegLE L C →
      W p L b (m • C) = |(m : ℝ)| * W p L b C) ∧
    (0 < b → ∀ L : ℕ, ∀ C : ℤ[X][X], QDegLE L C → W p L b C = 0 → C = 0) ∧
    (∀ L₁ L₂ : ℕ, ∀ C₁ C₂ : ℤ[X][X], QDegLE L₁ C₁ → QDegLE L₂ C₂ →
      QDegLE (L₁ + L₂) (C₁ * C₂) ∧
      W p (L₁ + L₂) b (C₁ * C₂) ≤ W p L₁ b C₁ * W p L₂ b C₂) ∧
    (∀ L : ℕ, ∀ C : ℤ[X][X], QDegLE L C →
      |(p : ℝ) ^ L * evalC p b C| ≤ W p L b C)

/-- The source bounds `U_b ≤ ∑ a_k (b^k + F_L^k) ≤ V_b` and
`U_N ≤ N^D U_1`. -/
def boundStatement : Prop :=
  ∀ p : ℕ, Odd p → 3 ≤ p → ∀ L D : ℕ, ∀ e : ℤ, (e = 1 ∨ e = -1) →
    ∀ f : ℕ → ℕ, ∀ A : ℕ → ℤ[X], (∀ k ∈ Finset.Icc 1 D, (A k).natDegree ≤ L) →
    (∀ b : ℝ, 0 ≤ b →
      W p L b (sourceC L D e f A) ≤
          ∑ k ∈ Finset.Icc 1 D, wq p L (A k) * (b ^ k + FL p L f ^ k) ∧
        ∑ k ∈ Finset.Icc 1 D, wq p L (A k) * (b ^ k + FL p L f ^ k) ≤
          Vb p L D f A b) ∧
    (∀ N : ℕ, 1 ≤ N →
      W p L (N : ℝ) (sourceC L D e f A) ≤
        (N : ℝ) ^ D * W p L 1 (sourceC L D e f A))

/-- The integer ceiling, the exclusion of banks, and the bank-size
comparison for a nonzero numerator `R`. -/
def ceilingStatement : Prop :=
  ∀ p : ℕ, Odd p → 3 ≤ p → ∀ L D : ℕ, ∀ e : ℤ, (e = 1 ∨ e = -1) →
    ∀ f : ℕ → ℕ, ∀ A : ℕ → ℤ[X], (∀ k ∈ Finset.Icc 1 D, (A k).natDegree ≤ L) →
    Rpoly p L (sourceC L D e f A) ≠ 0 →
    ∀ κ : ℕ,
      CertifiedOrder (Rpoly p L (sourceC L D e f A)).primPart (alpha2 e p f) κ →
      (∀ N : ℕ, 1 ≤ N → alpha2 e p f = (N : ℚ_[2]) →
        (Rpoly p L (sourceC L D e f A)).primPart.eval (N : ℤ) ≠ 0 →
        (2 : ℝ) ^ κ * ((Rpoly p L (sourceC L D e f A)).content : ℝ) ≤
          W p L (N : ℝ) (sourceC L D e f A)) ∧
      (∀ b : ℝ, 0 ≤ b →
        W p L b (sourceC L D e f A) <
          (2 : ℝ) ^ κ * ((Rpoly p L (sourceC L D e f A)).content : ℝ) →
        ∀ N : ℕ, 1 ≤ N → (N : ℝ) ≤ b →
          ¬(alpha2 e p f = (N : ℚ_[2]) ∧
            (Rpoly p L (sourceC L D e f A)).primPart.eval (N : ℤ) ≠ 0)) ∧
      (1 ≤ D → ∀ N : ℕ, 1 ≤ N → alpha2 e p f = (N : ℚ_[2]) →
        (Rpoly p L (sourceC L D e f A)).primPart.eval (N : ℤ) ≠ 0 →
        (((2 : ℝ) ^ κ * ((Rpoly p L (sourceC L D e f A)).content : ℝ)) /
            Vb p L D f A 1) ^ ((1 : ℝ) / D) ≤
          ((N : ℝ) + FL p L f) / (1 + FL p L f))

/-- The statement of claim L3498. -/
def statement : Prop :=
  normStatement ∧ boundStatement ∧ ceilingStatement

end Collatz.L3498
