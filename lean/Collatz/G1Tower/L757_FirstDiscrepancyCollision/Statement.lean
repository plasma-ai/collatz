/-
Collatz/G1Tower/L757_FirstDiscrepancyCollision/Statement.lean -- the
statement of claim L757 (first discrepancy collision).

Wiki claim: wiki/theory/g1_tower/L757_first_discrepancy_collision.
Statement field: Let a>=1, let D>2^a be odd, and put x=2^a and q=x/D.
Let H(z) in Z[z], and let G=A/B in Q(z), where A,B are
integer polynomials and B(0) is odd. Write
H-G=sum_(n>=0) delta_n z^n as a formal series over Z_(2).
Suppose j<M, delta_n=0 for n<j, v_2(delta_j)=tau,
and v_2(delta_n)>=gamma for every n>j, where
0<=gamma<=tau<gamma+a. Zero coefficients have valuation infinity.
If P,Q in Z[z] have degrees at most ell, coefficient height at
most C>=1, QH-P is divisible by z^M, Q(q) is nonzero, and
P(q)/Q(q)=G(q), then
v_2(Q(q))>=a(M-j)-tau and
2^(a(M-j)-tau)<=(C D^ell)/(1-q).
Here v_2 is normalized by v_2(2)=1.

Rendering notes:

* `a`, `D`, `j`, `M` and `ell` are natural numbers (`D > 2^a` makes
  `D` positive); `x = 2^a` is inlined, and `q = 2^a / D` is the
  rational `qPoint a D`.
* `G = A/B` is carried by the pair of integer polynomials `(A, B)`
  with `B(0)` odd; its value at `q` is `A(q)/B(q)` (`gEval`). Since
  `B(0)` is odd and `v_2(q) = a >= 1`, `B(q)` is nonzero, and the value
  and the series below depend on `G` only.
* The formal expansion of `H - G` is taken in `Q[[z]]`, where `B` is
  invertible because `B(0) != 0`: `delta H A B n` is the coefficient
  of `z^n` in `H - A * B⁻¹`. `Z_(2)[[z]]` sits inside `Q[[z]]` and the
  expansion is unique, so these are the card's `delta_n`, and `v_2` on
  `Z_(2)` is the restriction of the 2-adic valuation of `Q`.
* `v_2` is `v2 : ℚ → WithTop ℤ`, the Mathlib `padicValRat 2` on
  nonzero rationals (so `v_2(2) = 1`) and `⊤` at zero ("zero
  coefficients have valuation infinity"). `v_2(delta_j) = tau` is
  `v2 (delta H A B j) = tau`, which forces `delta_j != 0`.
* `gamma` and `tau` are integers; the valuations are integer-valued,
  so an integer `gamma` loses no generality.
* "Degrees at most ell" is `natDegree ≤ ell`; "coefficient height at
  most C" bounds the absolute value of every coefficient of `P` and of
  `Q` by the real number `C >= 1`. "QH-P is divisible by z^M" is
  divisibility by `X^M` in `Z[z]`.
* Polynomials are evaluated at `q` through their images in `Q[z]`
  (`toQ`). The exponent `a(M-j)-tau` is an integer (possibly
  negative), read as an integer power of 2 in `ℝ`, and the height
  inequality is stated over `ℝ`.
-/
import Mathlib

namespace Collatz.L757

open Polynomial

/-- The image of an integer polynomial in `Q[z]`. -/
noncomputable def toQ (p : ℤ[X]) : ℚ[X] :=
  p.map (Int.castRingHom ℚ)

/-- `q = x / D` with `x = 2^a`. -/
def qPoint (a D : ℕ) : ℚ :=
  2 ^ a / D

/-- `v_2`, normalized by `v_2(2) = 1`, with zero at valuation infinity. -/
def v2 (r : ℚ) : WithTop ℤ :=
  if r = 0 then ⊤ else ((padicValRat 2 r : ℤ) : WithTop ℤ)

/-- `delta_n`: the coefficient of `z^n` in the formal expansion of
`H - A/B` in `Q[[z]]`. -/
noncomputable def delta (H A B : ℤ[X]) (n : ℕ) : ℚ :=
  PowerSeries.coeff n ((toQ H : PowerSeries ℚ) -
    (toQ A : PowerSeries ℚ) * ((toQ B : PowerSeries ℚ))⁻¹)

/-- `G(q) = A(q)/B(q)` for `G = A/B`. -/
noncomputable def gEval (A B : ℤ[X]) (r : ℚ) : ℚ :=
  (toQ A).eval r / (toQ B).eval r

/-- The full claim: a separated first discrepancy of `H - G` at index
`j < M` forces `v_2(Q(q)) >= a(M-j) - tau` and the height inequality
`2^(a(M-j)-tau) <= C D^ell / (1-q)` for every colliding row `(P, Q)`
with order-`M` contact. -/
def statement : Prop :=
  ∀ (a D : ℕ), 1 ≤ a → Odd D → 2 ^ a < D →
  ∀ (H A B : ℤ[X]), Odd (B.coeff 0) →
  ∀ (j M : ℕ) (γ τ : ℤ), j < M →
    (∀ n, n < j → delta H A B n = 0) →
    v2 (delta H A B j) = (τ : WithTop ℤ) →
    (∀ n, j < n → (γ : WithTop ℤ) ≤ v2 (delta H A B n)) →
    0 ≤ γ → γ ≤ τ → τ < γ + a →
  ∀ (P Q : ℤ[X]) (ℓ : ℕ) (C : ℝ),
    P.natDegree ≤ ℓ → Q.natDegree ≤ ℓ → 1 ≤ C →
    (∀ i, |(P.coeff i : ℝ)| ≤ C) → (∀ i, |(Q.coeff i : ℝ)| ≤ C) →
    (X : ℤ[X]) ^ M ∣ Q * H - P →
    (toQ Q).eval (qPoint a D) ≠ 0 →
    (toQ P).eval (qPoint a D) / (toQ Q).eval (qPoint a D) =
      gEval A B (qPoint a D) →
    (((a : ℤ) * ((M : ℤ) - j) - τ : ℤ) : WithTop ℤ) ≤
        v2 ((toQ Q).eval (qPoint a D)) ∧
      (2 : ℝ) ^ ((a : ℤ) * ((M : ℤ) - j) - τ) ≤
        C * (D : ℝ) ^ ℓ / (1 - (qPoint a D : ℝ))

end Collatz.L757
