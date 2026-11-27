/-
Collatz/G1Tower/L3662_ResidueEscapeHeight/Statement.lean -- the
statement of claim L3662 (odd-prime residue escape and integer height).

Wiki claim: wiki/theory/g1_tower/L3662_residue_escape_height.
Statement field: Let rho be in Z_2, p an odd prime, n>=0 an integer, K an integer, and r in F_p. If integer
polynomials P_i of degree
at most n have v2(P_i(rho))>=K, every integer combination Q with Q(r)!=0
mod p is nonzero at every integer M congruent to r mod p. If M=rho, then
2^K<=max(1,abs(M))^n ||Q||_1. If a finite collection has no common zero
on F_p and each norm is at most B, some combination is nonzero on all F_p
and has norm at most p(p-1)B/2. Complete primitive division preserves
residue escape and reduces K by the dyadic order of the content.

Rendering notes:

* `rho` is `ρ : ℤ_[2]`; `p` is a natural number with `p.Prime` and
  `p ≠ 2`; `n : ℕ`; `K : ℤ`; `r : ZMod p`. `Q(r) != 0 mod p` is
  `evalModP p Q r ≠ 0`, the value at `r` of the reduction of `Q` modulo
  `p`.
* `v2(x) >= K` for `x ∈ ℤ_[2]` is `v2Ge K x`: `2 ^ K.toNat ∣ x`, which
  is vacuous for `K ≤ 0` and for `x = 0` (`v2(0) = +∞`). `v2(P_i(rho))`
  is read with `P_i(rho)` the value `aeval ρ (P i)` in `ℤ_[2]`.
* The polynomials `P_i` are a family `P : ι → ℤ[X]` over an arbitrary
  index type `ι : Type`; "integer combination" is a member of the `ℤ`-span
  of the family (a finite integer combination), so the first part holds
  for finite and infinite families alike. Each `P_i` has `natDegree ≤ n`.
* "nonzero at every integer M congruent to r mod p" is
  `Q.eval M ≠ 0` for every `M : ℤ` with `(M : ZMod p) = r`. "If M = rho"
  is `(M : ℤ_[2]) = ρ`; the displayed bound is read in ℝ with `2 ^ K` the
  integer power of the real 2, `||Q||_1` the sum of the absolute values
  of the coefficients (`norm1`), and `max(1, |M|) ^ n` as written. The
  bound is asserted for the same `M ≡ r (mod p)` and `Q` with
  `Q(r) != 0 mod p`.
* The finite-collection part takes `ι` a `Fintype` and the family
  `P : ι → ℤ[X]`; "no common zero on F_p" is that every `x : ZMod p` has
  some `i` with `evalModP p (P i) x ≠ 0`; "each norm is at most B" is
  `(norm1 (P i) : ℝ) ≤ B` for a real `B`. The combination is
  `∑ i, c i • P i` for integer coefficients `c`; "nonzero on all F_p" is
  `evalModP p Q x ≠ 0` for every `x : ZMod p`; the norm bound is read
  in ℝ as `norm1 Q ≤ p (p - 1) B / 2`.
* "Complete primitive division" is `Q ↦ Q.primPart`, with content
  `Q.content` and `v2(content)` the 2-adic valuation `padicValInt 2`
  of the content. "Preserves residue escape" is that for every `Q` and
  `r` with `evalModP p Q r ≠ 0`, also `evalModP p Q.primPart r ≠ 0`;
  "reduces K by the dyadic order of the content" is that for every
  such `Q`, `ρ`, `K` with `v2Ge K (aeval ρ Q)`, one has
  `v2Ge (K - v2(content)) (aeval ρ Q.primPart)`. The residue-escape
  hypothesis forces `Q ≠ 0`, so the content is positive.
-/
import Mathlib

namespace Collatz.L3662

open Polynomial

/-- The value at `x : ZMod p` of the reduction modulo `p` of an
integer polynomial. -/
noncomputable def evalModP (p : ℕ) (Q : ℤ[X]) (x : ZMod p) : ZMod p :=
  (Q.map (Int.castRingHom (ZMod p))).eval x

/-- The coefficient norm `||Q||_1`, the sum of the absolute values of the
coefficients. -/
noncomputable def norm1 (Q : ℤ[X]) : ℤ :=
  ∑ j ∈ Q.support, |Q.coeff j|

/-- `v2(x) >= K` for `x` in the 2-adic integers: `2 ^ K ∣ x`, vacuous for
`K ≤ 0`. -/
def v2Ge (K : ℤ) (x : ℤ_[2]) : Prop :=
  (2 : ℤ_[2]) ^ K.toNat ∣ x

/-- The first part: for integer polynomials `P_i` of degree at most `n`
with `v2(P_i(rho)) >= K`, every integer combination `Q` with `Q(r) != 0`
mod `p` is nonzero at every integer `M ≡ r` (mod `p`), and `2^K <=
max(1,|M|)^n ||Q||_1` when `M = rho`. -/
def residueEscapeBound : Prop :=
  ∀ (ρ : ℤ_[2]) (p : ℕ), p.Prime → p ≠ 2 → ∀ (n : ℕ) (K : ℤ) (r : ZMod p)
    (ι : Type) (P : ι → ℤ[X]), (∀ i, (P i).natDegree ≤ n) →
    (∀ i, v2Ge K (aeval ρ (P i))) →
    ∀ Q ∈ Submodule.span ℤ (Set.range P), evalModP p Q r ≠ 0 →
      (∀ M : ℤ, (M : ZMod p) = r → Q.eval M ≠ 0) ∧
      (∀ M : ℤ, (M : ZMod p) = r → (M : ℤ_[2]) = ρ →
        (2 : ℝ) ^ K ≤ (max 1 |(M : ℝ)|) ^ n * (norm1 Q : ℝ))

/-- The second part: a finite collection with no common zero on `F_p`
and norms at most `B` has a combination nonzero on all `F_p` of norm at
most `p (p - 1) B / 2`. -/
def escapingCombination : Prop :=
  ∀ (p : ℕ), p.Prime → p ≠ 2 → ∀ (ι : Type) [Fintype ι] (P : ι → ℤ[X]) (B : ℝ),
    (∀ x : ZMod p, ∃ i, evalModP p (P i) x ≠ 0) →
    (∀ i, (norm1 (P i) : ℝ) ≤ B) →
    ∃ c : ι → ℤ, (∀ x : ZMod p, evalModP p (∑ i, c i • P i) x ≠ 0) ∧
      (norm1 (∑ i, c i • P i) : ℝ) ≤ (p : ℝ) * ((p : ℝ) - 1) * B / 2

/-- The third part: complete primitive division preserves residue escape
and reduces `K` by the dyadic order of the content. -/
def primitiveDivision : Prop :=
  ∀ (p : ℕ), p.Prime → p ≠ 2 → ∀ (Q : ℤ[X]) (r : ZMod p), evalModP p Q r ≠ 0 →
    evalModP p Q.primPart r ≠ 0 ∧
    ∀ (ρ : ℤ_[2]) (K : ℤ), v2Ge K (aeval ρ Q) →
      v2Ge (K - (padicValInt 2 Q.content : ℤ)) (aeval ρ Q.primPart)

/-- The full claim: the conditional integer-height bound, the escaping
combination of bounded norm, and primitive division. -/
def statement : Prop :=
  residueEscapeBound ∧ escapingCombination ∧ primitiveDivision

end Collatz.L3662
