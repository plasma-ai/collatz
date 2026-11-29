/-
Collatz/G1Tower/L3981_TwoPrimeCompletePrice/Statement.lean -- the statement of
claim L3981 (two prime complete price).

Wiki claim: wiki/theory/g1_tower/L3981_two_prime_complete_price.
Statement field: For the complete Thue-Morse source xi after prefix 1110, let
D=det(lambda^binom(a+i+j,2) A_(a+i+j)(X)), lambda=2^p3^ell,
p<0, ell integer, a>=1,N>=2. Set m=a+N-1, Delta=N(N^2-1)/6,
S=sum_i binom(a+2i,2), k_j=min_coeff v_j(D),
P=2^-k2 3^-k3 D/C6 fully primitive and H=v2(P(xi)), when nonzero.
Then k2=pS, eta2=H-N(20m^2+67m+11)-min(-p,40)Delta>=0 and
eta3=k3-ell N binom(m,2)+N(16m^2+37m)-min(ell-32,0)Delta>=0.
For ell>0, writing l=log2(3), H-log2||P||_1 is at most
eta2+eta3*l+log2 C6-(64l-80)N^3/3+(67-21l)N^2+(13-41l)N/3,
uniformly even when p,ell,a depend on N. The exact two-prime
coefficient F(x,y)=min(x,40)-max(x,y)+min(y-32l,0) has maximum
40-32l precisely on 40<=x<=y<=32l, where x=-p,y=ell*l.
At p=-40,ell=32, put W_(a,n)=(3-epsilon_(a+i+j)). If
v2(det W_(a,N))<28+10a, H=40S+87Nm+11N+v2(det W_(a,N)).
If v3(det W_(a-1,N-2))<10, the constant coefficient attains k3,
and k3=-53Nm+16N^2+(16a-54)N+57-26a+v3(det W_(a-1,N-2)).
No upper bound on the excess valuations or C6 is asserted.

Rendering notes:

* The "complete Thue-Morse source xi after prefix 1110" is the source `ξ` of
  claim L3969 for the Thue-Morse defect sequence `tm n = popcount(n) mod 2`
  (`L3969.ξ tm`, in `ℚ_[2]`), with `C = 16 r^7`, `α_k = 35 + C ∑_(n<2k) f_n`
  (`f` of L3969) and `A_k(X) = 27 X + α_k`.  The first conjunct of `statement`
  is L3969's `SourceOrbit tm`: the shortcut orbit of `ξ` is integral and
  follows the parities `1110` followed by the displayed blocks.
* `D` is the determinant over `ℚ[X]` of the `N × N` matrix with entries
  `λ^binom(a+i+j,2) A_(a+i+j)(X)`, `0 ≤ i,j < N`, and `λ = 2^p 3^ell` is a
  rational (integer powers).  `S = ∑_(i<N) binom(a+2i,2)`.
* "`k_j = min_coeff v_j(D)`" is `IsMinVal j D k_j`: some coefficient of `D`
  is nonzero with `j`-adic valuation `k_j` and every nonzero coefficient has
  valuation at least `k_j`.  (This presupposes `D ≠ 0`.)
* "`P = 2^-k2 3^-k3 D/C6` fully primitive" is `PrimPoly`: `C6` is a positive
  natural number coprime to `6`, `P ∈ ℤ[X]` is primitive (content `1`) and
  `P` equals `2^-k2 3^-k3 D / C6` in `ℚ[X]`.
* `H = v2(P(ξ))` is `Padic.valuation` of `P(ξ) ∈ ℚ_[2]`; the clauses that
  involve `H` assume `P(ξ) ≠ 0` ("when nonzero"), except the critical
  face (D), where nonvanishing is part of the conclusion.
* `||P||_1` is the sum of the absolute values of the coefficients; `l = log2 3`;
  `Δ` is the rational `N(N^2-1)/6`, `m = a+N-1`; `eta2` and `eta3` are the
  displayed rational expressions (`eta2`, `eta3`).
* "uniformly even when `p, ell, a` depend on `N`" is the universal
  quantification over `a, N, p, ell` of the displayed inequality.
* The two-prime coefficient `F(x,y)` is stated for `x = -p`, `y = ell * log2 3`
  with `p < 0` and `ell` any integer; "has maximum `40-32l`" is that `F` never
  exceeds `40 - 32 l`, that the value is attained, and that it is attained
  exactly when `40 ≤ x ≤ y ≤ 32 l`.
* `W_(a,n)` is the integer matrix `3 - ε_(a+i+j)` of size `n`
  (`Wmat a n`, `ε = tm`); the determinant of the empty matrix is `1`.
  `v2(det W) < 28+10a` and `v3(det W) < 10` are read as: `det W ≠ 0`
  (a singular `W` has infinite valuation) and the integer valuation
  `padicValInt` is below the bound.
* At `(p, ell) = (-40, 32)`: the conclusion `H = 40S+87Nm+11N+v2(det W_(a,N))`
  also asserts `P(ξ) ≠ 0`; the ternary clause asserts that the constant
  coefficient of `D` is nonzero with `3`-adic valuation `k3` (so the minimum is
  attained there) and that `k3` equals the displayed value.
-/
import Collatz.G1Tower.L3969_BoundedDefectCoefficientLift.Statement
import Mathlib

namespace Collatz.L3981

open Polynomial

/-- The Thue-Morse sequence `ε_n = popcount(n) mod 2`. -/
def tm (n : ℕ) : ℕ := (Nat.digits 2 n).sum % 2

/-- The complete Thue-Morse source `ξ` of claim L3969. -/
noncomputable def ξ : ℚ_[2] := L3969.ξ tm

/-- `C = 16 r^7`. -/
def Csrc : ℚ := 16 * L3969.r ^ 7

/-- `α_k = 35 + C ∑_(n<2k) f_n`. -/
def alpha (k : ℕ) : ℚ := 35 + Csrc * ∑ n ∈ Finset.range (2 * k), L3969.f tm n

/-- `A_k(X) = 27 X + α_k`. -/
noncomputable def A (k : ℕ) : ℚ[X] := C 27 * X + C (alpha k)

/-- `λ = 2^p 3^ell`. -/
def lam (p ell : ℤ) : ℚ := 2 ^ p * 3 ^ ell

/-- The matrix `(λ^binom(a+i+j,2) A_(a+i+j)(X))_(0≤i,j<N)`. -/
noncomputable def Dmat (a N : ℕ) (p ell : ℤ) : Matrix (Fin N) (Fin N) ℚ[X] :=
  Matrix.of fun i j => C (lam p ell ^ (a + i + j).choose 2) * A (a + i + j)

/-- `D = det(λ^binom(a+i+j,2) A_(a+i+j)(X))`. -/
noncomputable def Dpoly (a N : ℕ) (p ell : ℤ) : ℚ[X] := (Dmat a N p ell).det

/-- `k` is the minimum `q`-adic valuation of a coefficient of `D`. -/
def IsMinVal (q : ℕ) (D : ℚ[X]) (k : ℤ) : Prop :=
  (∃ n, D.coeff n ≠ 0 ∧ padicValRat q (D.coeff n) = k) ∧
    ∀ n, D.coeff n ≠ 0 → k ≤ padicValRat q (D.coeff n)

/-- `S = ∑_(i<N) binom(a+2i,2)`. -/
def Ssum (a N : ℕ) : ℕ := ∑ i ∈ Finset.range N, (a + 2 * i).choose 2

/-- `Δ = N(N^2-1)/6`. -/
def Delta (N : ℕ) : ℚ := N * ((N : ℚ) ^ 2 - 1) / 6

/-- `P = 2^-k2 3^-k3 D / C6` is a primitive integer polynomial, `C6` a
positive integer coprime to six. -/
def PrimPoly (D : ℚ[X]) (k2 k3 : ℤ) (C6 : ℕ) (P : ℤ[X]) : Prop :=
  0 < C6 ∧ Nat.Coprime C6 6 ∧ P.IsPrimitive ∧
    P.map (Int.castRingHom ℚ) = C ((2 : ℚ) ^ (-k2) * 3 ^ (-k3) / C6) * D

/-- `H = v2(P(ξ))`. -/
noncomputable def Hval (P : ℤ[X]) : ℤ := Padic.valuation (aeval ξ P)

/-- `||P||_1`, the sum of the absolute values of the coefficients. -/
noncomputable def norm1 (P : ℤ[X]) : ℝ := ∑ n ∈ P.support, |(P.coeff n : ℝ)|

/-- `eta2 = H - N(20m^2+67m+11) - min(-p,40)Δ`, `m = a+N-1`. -/
def eta2 (a N : ℕ) (p H : ℤ) : ℚ :=
  H - N * (20 * ((a + N - 1 : ℕ) : ℚ) ^ 2 + 67 * ((a + N - 1 : ℕ) : ℚ) + 11) -
    min (-p : ℚ) 40 * Delta N

/-- `eta3 = k3 - ell N binom(m,2) + N(16m^2+37m) - min(ell-32,0)Δ`. -/
def eta3 (a N : ℕ) (ell k3 : ℤ) : ℚ :=
  k3 - ell * N * ((a + N - 1).choose 2 : ℚ) +
    N * (16 * ((a + N - 1 : ℕ) : ℚ) ^ 2 + 37 * ((a + N - 1 : ℕ) : ℚ)) -
    min ((ell : ℚ) - 32) 0 * Delta N

/-- `F(x,y) = min(x,40) - max(x,y) + min(y-32l,0)`, `l = log2 3`. -/
noncomputable def Fcoef (x y : ℝ) : ℝ :=
  min x 40 - max x y + min (y - 32 * Real.logb 2 3) 0

/-- `W_(a,n) = (3 - ε_(a+i+j))`. -/
def Wmat (a n : ℕ) : Matrix (Fin n) (Fin n) ℤ :=
  Matrix.of fun i j => 3 - (tm (a + i + j) : ℤ)

/-- The full claim. -/
def statement : Prop :=
  L3969.SourceOrbit tm ∧
  -- the faces and the uniform price
  (∀ (a N : ℕ) (p ell k2 k3 : ℤ) (C6 : ℕ) (P : ℤ[X]), 1 ≤ a → 2 ≤ N → p < 0 →
    IsMinVal 2 (Dpoly a N p ell) k2 → IsMinVal 3 (Dpoly a N p ell) k3 →
    PrimPoly (Dpoly a N p ell) k2 k3 C6 P →
    k2 = p * Ssum a N ∧ 0 ≤ eta3 a N ell k3 ∧
    (aeval ξ P ≠ 0 →
      0 ≤ eta2 a N p (Hval P) ∧
      (0 < ell →
        (Hval P : ℝ) - Real.logb 2 (norm1 P) ≤
          (eta2 a N p (Hval P) : ℝ) + (eta3 a N ell k3 : ℝ) * Real.logb 2 3 +
            Real.logb 2 C6 - (64 * Real.logb 2 3 - 80) * (N : ℝ) ^ 3 / 3 +
            (67 - 21 * Real.logb 2 3) * (N : ℝ) ^ 2 +
            (13 - 41 * Real.logb 2 3) * N / 3))) ∧
  -- the exact two-prime coefficient
  ((∀ p ell : ℤ, p < 0 →
      Fcoef (-p : ℤ) (ell * Real.logb 2 3) ≤ 40 - 32 * Real.logb 2 3 ∧
      (Fcoef (-p : ℤ) (ell * Real.logb 2 3) = 40 - 32 * Real.logb 2 3 ↔
        (40 : ℝ) ≤ (-p : ℤ) ∧ ((-p : ℤ) : ℝ) ≤ ell * Real.logb 2 3 ∧
          ell * Real.logb 2 3 ≤ 32 * Real.logb 2 3)) ∧
    ∃ p ell : ℤ, p < 0 ∧
      Fcoef (-p : ℤ) (ell * Real.logb 2 3) = 40 - 32 * Real.logb 2 3) ∧
  -- the critical faces at (p, ell) = (-40, 32)
  (∀ (a N : ℕ) (k2 k3 : ℤ) (C6 : ℕ) (P : ℤ[X]), 1 ≤ a → 2 ≤ N →
    IsMinVal 2 (Dpoly a N (-40) 32) k2 → IsMinVal 3 (Dpoly a N (-40) 32) k3 →
    PrimPoly (Dpoly a N (-40) 32) k2 k3 C6 P →
    ((Wmat a N).det ≠ 0 → padicValInt 2 (Wmat a N).det < 28 + 10 * (a : ℤ) →
      aeval ξ P ≠ 0 ∧
      Hval P = 40 * Ssum a N + 87 * N * (a + N - 1 : ℕ) + 11 * N +
        padicValInt 2 (Wmat a N).det) ∧
    ((Wmat (a - 1) (N - 2)).det ≠ 0 → padicValInt 3 (Wmat (a - 1) (N - 2)).det < 10 →
      (Dpoly a N (-40) 32).coeff 0 ≠ 0 ∧
      padicValRat 3 ((Dpoly a N (-40) 32).coeff 0) = k3 ∧
      k3 = -53 * N * (a + N - 1 : ℕ) + 16 * (N : ℤ) ^ 2 + (16 * (a : ℤ) - 54) * N + 57 -
        26 * a + padicValInt 3 (Wmat (a - 1) (N - 2)).det))

end Collatz.L3981
