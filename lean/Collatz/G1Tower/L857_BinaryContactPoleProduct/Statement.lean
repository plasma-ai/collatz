/-
Collatz/G1Tower/L857_BinaryContactPoleProduct/Statement.lean -- the
statement of claim L857 (binary contact pole product).

Wiki claim: wiki/theory/g1_tower/L857_binary_contact_pole_product.
Statement field: Let P,Q in Z[z] be coprime, Q(0)!=0, h=deg Q>=1,
p=deg P, t=max(0,p-h+1), and K>=t+2h an integer.
Suppose c_0=1, c_(i+1)/c_i in {1,2} for 0<=i<K-1,
and Q(z) sum_(i=0)^(K-1)c_i z^i-P(z)=0 modulo z^K.
Put m=K-t-2h+1 and eta=(h-1+log_2 h)/(2m).
If zeta_1,...,zeta_h are the zeros of Q, counted with
multiplicity, then
2^(-1-eta)<=(product_(j=1)^h |zeta_j|)^(1/h)<=2^eta.
In particular, if all these zeros have the same modulus,
delta=max(p,h)>=2^24 and K>=(delta/8)log_2 delta,
then each zero has modulus greater than 1/4+delta^(-1/4).

Rendering notes:

* `P Q : ℤ[X]`; "coprime" is read as coprime over ℚ,
  `IsCoprime (P.map (Int.castRingHom ℚ)) (Q.map (Int.castRingHom ℚ))`
  (no common nonconstant factor). This is the weakest of the usual
  readings: Bezout coprimality in `ℤ[X]` and a unit gcd in `ℤ[X]` both
  imply it, so the statement covers them.
* `h = Q.natDegree`, `p = P.natDegree` (`P = 0` gives `p = 0`, which
  leaves `t` and `delta` unchanged, since `h ≥ 1`), and
  `t = max(0, p-h+1)` is the truncated ℕ subtraction `p + 1 - h`
  (`tIndex`). `K` is a natural number (it is at least `2h ≥ 2`), and
  `m = K - t - 2h + 1` is a natural number since `K ≥ t + 2h`
  (`mIndex`).
* The sequence `c` is real-valued, `c : ℕ → ℝ`, which is the most
  general reading; `c_(i+1)/c_i in {1,2}` is the literal real ratio for
  every `i` with `i + 1 < K` (that is, `0 <= i < K-1`); only `c_0`, …,
  `c_(K-1)` enter. The congruence "modulo z^K" is divisibility by
  `X ^ K` in `ℝ[X]`, with `P` and `Q` mapped to `ℝ[X]`.
* `Q(0) ≠ 0` is `Q.eval 0 ≠ 0`. `log_2` is `Real.logb 2`, and
  `eta = (h - 1 + log_2 h) / (2m)` is real (`eta`).
* "The zeros of Q, counted with multiplicity" is the multiset
  `(Q.map (Int.castRingHom ℂ)).roots` of complex roots; the product of
  their moduli is `rootModProd`, and the `1/h`-th power is the real
  power `rpow`.
* The consequence is stated under its three hypotheses: all zeros have
  one modulus, `delta = max p h ≥ 2^24` (in ℕ), and
  `K ≥ (delta/8) log_2 delta` (over ℝ); then every zero `ζ` has
  `1/4 + delta^(-1/4) < ‖ζ‖` (real power).
-/
import Mathlib

namespace Collatz.L857

open Polynomial

/-- `t = max(0, p-h+1)` with `p = deg P` and `h = deg Q`, as the
truncated ℕ subtraction `p + 1 - h`. -/
def tIndex (P Q : ℤ[X]) : ℕ :=
  P.natDegree + 1 - Q.natDegree

/-- `m = K - t - 2h + 1`. -/
def mIndex (P Q : ℤ[X]) (K : ℕ) : ℕ :=
  K - tIndex P Q - 2 * Q.natDegree + 1

/-- `eta = (h - 1 + log_2 h) / (2m)`. -/
noncomputable def eta (P Q : ℤ[X]) (K : ℕ) : ℝ :=
  ((Q.natDegree : ℝ) - 1 + Real.logb 2 Q.natDegree) / (2 * (mIndex P Q K : ℝ))

/-- The zeros of `Q` in `ℂ`, counted with multiplicity. -/
noncomputable def zeros (Q : ℤ[X]) : Multiset ℂ :=
  (Q.map (Int.castRingHom ℂ)).roots

/-- `product_(j=1)^h |zeta_j|` over the zeros of `Q`. -/
noncomputable def rootModProd (Q : ℤ[X]) : ℝ :=
  ((zeros Q).map fun z => ‖z‖).prod

/-- The hypotheses of the claim: coprimality, `Q(0) ≠ 0`, `h ≥ 1`,
`K ≥ t + 2h`, the binary prefix `c` and the contact congruence. -/
def Contact (P Q : ℤ[X]) (K : ℕ) (c : ℕ → ℝ) : Prop :=
  IsCoprime (P.map (Int.castRingHom ℚ)) (Q.map (Int.castRingHom ℚ)) ∧
    Q.eval 0 ≠ 0 ∧ 1 ≤ Q.natDegree ∧ tIndex P Q + 2 * Q.natDegree ≤ K ∧
    c 0 = 1 ∧ (∀ i : ℕ, i + 1 < K → c (i + 1) / c i = 1 ∨ c (i + 1) / c i = 2) ∧
    (X : ℝ[X]) ^ K ∣
      Q.map (Int.castRingHom ℝ) * (∑ i ∈ Finset.range K, C (c i) * X ^ i) -
        P.map (Int.castRingHom ℝ)

/-- The pole-product bound
`2^(-1-eta) <= (product_j |zeta_j|)^(1/h) <= 2^eta`. -/
def poleProductBound (P Q : ℤ[X]) (K : ℕ) : Prop :=
  (2 : ℝ) ^ (-1 - eta P Q K) ≤ rootModProd Q ^ ((1 : ℝ) / Q.natDegree) ∧
    rootModProd Q ^ ((1 : ℝ) / Q.natDegree) ≤ (2 : ℝ) ^ eta P Q K

/-- The same-modulus consequence: if all zeros have one modulus,
`delta = max(p,h) >= 2^24` and `K >= (delta/8) log_2 delta`, then each
zero has modulus greater than `1/4 + delta^(-1/4)`. -/
def sameModulusBound (P Q : ℤ[X]) (K : ℕ) : Prop :=
  (∀ z ∈ zeros Q, ∀ w ∈ zeros Q, ‖z‖ = ‖w‖) →
    2 ^ 24 ≤ max P.natDegree Q.natDegree →
    ((max P.natDegree Q.natDegree : ℕ) : ℝ) / 8 *
        Real.logb 2 (max P.natDegree Q.natDegree : ℕ) ≤ K →
    ∀ z ∈ zeros Q,
      1 / 4 + ((max P.natDegree Q.natDegree : ℕ) : ℝ) ^ (-(1 / 4 : ℝ)) < ‖z‖

/-- The full claim: under binary-ratio contact, the pole-product bound
and its same-modulus consequence. -/
def statement : Prop :=
  ∀ (P Q : ℤ[X]) (K : ℕ) (c : ℕ → ℝ), Contact P Q K c →
    poleProductBound P Q K ∧ sameModulusBound P Q K

end Collatz.L857
