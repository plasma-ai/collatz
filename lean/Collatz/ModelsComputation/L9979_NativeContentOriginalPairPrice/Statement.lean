/-
Collatz/ModelsComputation/L9979_NativeContentOriginalPairPrice/Statement.lean --
the statement of claim L9979 (exact native content and coordinate-sensitive
original-pair pricing).

Wiki claim: wiki/theory/models_computation/burst_compression/L9979_native_content_original_pair_price.
Statement field: For a nonzero integral row r in the kernel of the general
rectangle of L9978, put e_j=j(j-1)+2C_j+5j,
E_r=max_{r_k!=0}((2M+5)k+e_(M-k)-v3(r_k)),
W_r=min_{r_k!=0}(v2(r_k)+3Mk+3 binom(M+n+1-k,2)+3C_(M+n+1-k)+7(M+n+1)). Then
3^E_r(P_r(z),Q_r(z)) is an integer pair with error valuation at least W_r. If
r=9^D R(8/9), H is the largest coordinate coefficient-l1 norm and
m=min_{R_k!=0}(ord R_k+Mk), its height is at most 5H 3^(E_r+2D)(8/9)^m. This
is exact native-content division of the full original integers, with the
polynomial row and every module equation unchanged.

Rendering notes:

* The word, `C_j`, `q`, `z` and `F_2(z)` are those of claims L4471 and L9978
  (`prefixCount`, `qBase`, `zPoint`, `twoAdicF`), the rectangle `(n, M, d)`
  with `n >= 1`, `n + 2 <= d <= M` and the kernel `K` of `n` equations are
  `kernelSet ε n M d`, and "integral row in the kernel" is `r : Fin (d+1) → ℤ`
  with `intRow r ∈ kernelSet ε n M d`, all imported from the statement module
  of L9978. "Nonzero" is `r ≠ 0`.
* `e_j` is `eFun ε j` in ℕ, `j(j-1)` being ℕ-subtraction (exact). `v3(r_k)`
  and `v2(r_k)` are `padicValInt 3 (r k)` and `padicValInt 2 (r k)` (valued in
  ℕ, for `r k ≠ 0`). `binom(·,2)` is `Nat.choose · 2`; all subtractions
  `M-k`, `M+n+1-k` have `k <= d <= M` and are exact.
* `E_r` is `exponentEr ε M d r`, valued in ℤ (it can be negative when `v3`
  is large): the supremum `sSup` of the finite set of the values at the `k`
  with `r k ≠ 0`, which is their maximum because the set is finite and, for
  `r ≠ 0`, nonempty. `W_r` is `precisionW ε n M d r`, the infimum `sInf` of
  the analogous set in ℕ, their minimum.
* `P_r(z)` and `Q_r(z)` are the actual original polynomials of `r` evaluated
  at `z`: `P_r(z) = (polyP ε M d (intRow r)).eval zPoint`, `Q_r(z) =
  (polyQ M d (intRow r)).eval zPoint` (this equals the card's
  `∑ r_k t^k S_(M-k)`, `∑ r_k t^k` with `t = q^M z`). `3^E_r` is `(3:ℚ)^E_r`
  with an integer exponent. The pair is `pairA`, `pairB`.
* "Is an integer pair" is `∃ a b : ℤ`, `(a:ℚ) = pairA` and `(b:ℚ) = pairB`.
  "Error valuation at least `W_r`" is read as in L9978: `‖B F_2(z) - A‖ <=
  2^(-W_r)` for the 2-adic norm (which also admits the value 0), with
  `A = pairA`, `B = pairB` cast from ℚ to `ℚ_[2]`.
* "This is exact native-content division of the full original integers" is
  read as the identity relating the pair to the full original integers of
  L9978 (`origA`, `origB`, at the coarse exponent `E = exponentE M d`):
  `origA = 3^(E - E_r) * a` and `origB = 3^(E - E_r) * b` for the integers
  `a`, `b` of the pair (an integer division by `3^(E-E_r)` when `E_r <= E`, a
  multiplication otherwise); "the polynomial row and every module equation
  unchanged" is that the row `r` and the kernel `kernelSet ε n M d` are the
  same ones, which the statement enforces by quantifying over `r` in the
  kernel of the unchanged rectangle.
* The polynomial row is `R : Fin (d+1) → ℤ[X]` (integer coefficients; the
  variable is `Y`), `R(8/9)` is `eval₂ (Int.castRingHom ℚ) qBase`, and `r =
  9^D R(8/9)` is `(r k : ℚ) = 9^D * (R k)(8/9)` for every `k`, with `D = deg R
  = rowDeg R`, the largest `natDegree` of a coordinate. `H` is `maxL1 R`, the
  largest over the coordinates of the coefficient `ℓ¹` norm `normL1`
  (`∑ |coeff|`). `ord R_k` is `natTrailingDegree` and `m` is `orderM M d R`,
  the `sInf` over the `k` with `R k ≠ 0` of `ord R_k + M k`. The height is
  `max(|A|, |B|)` for the pair, and the bound is `5 H 3^(E_r + 2D) (8/9)^m`
  in ℚ with `(3:ℚ)` raised to an integer power.
-/
import Collatz.ModelsComputation.L9978_GeneralOriginalRectangleConsumer.Statement

namespace Collatz.L9979

open Polynomial
open Collatz.L4471 (qBase zPoint prefixCount)
open Collatz.L9978 (polyQ polyP kernelSet exponentE twoAdicF intRow origA origB)

/-- `e_j = j(j-1) + 2C_j + 5j`. -/
def eFun (ε : ℕ → Bool) (j : ℕ) : ℕ := j * (j - 1) + 2 * prefixCount ε j + 5 * j

/-- `E_r = max_{r_k ≠ 0} ((2M+5)k + e_(M-k) - v3(r_k))`. -/
noncomputable def exponentEr (ε : ℕ → Bool) (M d : ℕ) (r : Fin (d + 1) → ℤ) : ℤ :=
  sSup ((fun k : Fin (d + 1) =>
    (((2 * M + 5) * (k : ℕ) + eFun ε (M - k) : ℕ) : ℤ) - (padicValInt 3 (r k) : ℤ)) ''
      {k | r k ≠ 0})

/-- `W_r = min_{r_k ≠ 0} (v2(r_k) + 3Mk + 3 binom(M+n+1-k, 2) + 3C_(M+n+1-k) + 7(M+n+1))`. -/
noncomputable def precisionW (ε : ℕ → Bool) (n M d : ℕ) (r : Fin (d + 1) → ℤ) : ℕ :=
  sInf ((fun k : Fin (d + 1) =>
    padicValInt 2 (r k) + 3 * M * (k : ℕ) + 3 * Nat.choose (M + n + 1 - k) 2 +
      3 * prefixCount ε (M + n + 1 - k) + 7 * (M + n + 1)) '' {k | r k ≠ 0})

/-- `A_r = 3^E_r P_r(z)`. -/
noncomputable def pairA (ε : ℕ → Bool) (M d : ℕ) (r : Fin (d + 1) → ℤ) : ℚ :=
  (3 : ℚ) ^ exponentEr ε M d r * (polyP ε M d (intRow r)).eval zPoint

/-- `B_r = 3^E_r Q_r(z)`. -/
noncomputable def pairB (ε : ℕ → Bool) (M d : ℕ) (r : Fin (d + 1) → ℤ) : ℚ :=
  (3 : ℚ) ^ exponentEr ε M d r * (polyQ M d (intRow r)).eval zPoint

/-- The coefficient `ℓ¹` norm `∑ |c_i|` of an integer polynomial. -/
def normL1 (p : ℤ[X]) : ℕ := ∑ i ∈ p.support, (p.coeff i).natAbs

/-- `D = deg R`, the largest degree of a coordinate. -/
def rowDeg {d : ℕ} (R : Fin (d + 1) → ℤ[X]) : ℕ := Finset.univ.sup fun k => (R k).natDegree

/-- `H`, the largest coordinate coefficient-`ℓ¹` norm. -/
def maxL1 {d : ℕ} (R : Fin (d + 1) → ℤ[X]) : ℕ := Finset.univ.sup fun k => normL1 (R k)

/-- `m = min_{R_k ≠ 0} (ord R_k + M k)`. -/
noncomputable def orderM (M d : ℕ) (R : Fin (d + 1) → ℤ[X]) : ℕ :=
  sInf ((fun k : Fin (d + 1) => (R k).natTrailingDegree + M * (k : ℕ)) '' {k | R k ≠ 0})

/-- The full claim: for a nonzero integral row of the kernel of the rectangle
`(n, M, d)`, the pair `3^E_r (P_r(z), Q_r(z))` is an integer pair, the exact
division of the full original integers, with error valuation at least `W_r`,
and when `r = 9^D R(8/9)` its height is at most `5 H 3^(E_r+2D) (8/9)^m`. -/
def statement : Prop :=
  ∀ (ε : ℕ → Bool) (n M d : ℕ), 1 ≤ n → n + 2 ≤ d → d ≤ M →
    ∀ r : Fin (d + 1) → ℤ, r ≠ 0 → intRow r ∈ kernelSet ε n M d →
      (∃ a b : ℤ, (a : ℚ) = pairA ε M d r ∧ (b : ℚ) = pairB ε M d r ∧
        origA ε M d r = (3 : ℚ) ^ ((exponentE M d : ℤ) - exponentEr ε M d r) * a ∧
        origB M d r = (3 : ℚ) ^ ((exponentE M d : ℤ) - exponentEr ε M d r) * b) ∧
      ‖((pairB ε M d r : ℚ) : ℚ_[2]) * twoAdicF ε - ((pairA ε M d r : ℚ) : ℚ_[2])‖ ≤
        ((2 : ℝ) ^ precisionW ε n M d r)⁻¹ ∧
      ∀ R : Fin (d + 1) → ℤ[X],
        (∀ k, (r k : ℚ) = 9 ^ rowDeg R * (R k).eval₂ (Int.castRingHom ℚ) qBase) →
          max |pairA ε M d r| |pairB ε M d r| ≤
            5 * (maxL1 R : ℚ) * (3 : ℚ) ^ (exponentEr ε M d r + 2 * (rowDeg R : ℤ)) *
              qBase ^ orderM M d R

end Collatz.L9979
