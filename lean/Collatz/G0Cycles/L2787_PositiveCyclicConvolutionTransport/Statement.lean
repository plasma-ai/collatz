/-
Collatz/G0Cycles/L2787_PositiveCyclicConvolutionTransport/Statement.lean --
the statement of claim L2787 (positive cyclic convolution transport).

Wiki claim: wiki/theory/g0_cycles/L2787_positive_cyclic_convolution_transport.
Statement field: Let w=(e_0,...,e_(K-1)) have positive exponents, total A, and
D=2^A-3^K>0. Extend S_0=0 by S_(j+1)-S_j=e_j and S_(j+K)=S_j+A.
Choose rational beta_t>=0, not all zero, with reduced denominators
coprime to D. Suppose periodic integer carries c_j make sigma(j)=j-c_j
a permutation modulo K, and integers H_i with H_(i+K)=H_i+A satisfy
sum_t beta_t*2^S_(j-t)=3^c_j*2^H_(sigma(j)). Suppose f_i=H_(i+1)-H_i>=1.
For C_w=sum_j 3^(K-1-j)*2^S_j and the analogously normalized C_f,
2^H_0*C_f=(sum_t beta_t*3^(-t))*C_w modulo D. The reduced denominator
of the unit-forcing target divides that of the source. An ordinary
source therefore gives an entire positive odd integer target with
literal unit-forcing edges. Retaining c, beta, the relative source
prefixes, r_j=H_(sigma(j))-S_j, and the anchor reconstructs the admitted
source and its literal fixed point. This is a source-conditioned inverse.

Rendering notes:

* The word is `e : ℕ → ℕ` read on `j < K` (positive there); `A` is
  `total K e`, `D` is `conductor K A`, and `D > 0` is a hypothesis.
  `S : ℤ → ℤ` is given by its defining relations: `S 0 = 0`,
  `S (j+1) - S j = e j` for `j : ℕ`, and `S (j+K) = S j + A` for every
  integer `j`; these determine `S` on all of `ℤ`.
* `t` ranges over `0, ..., K-1` in every `sum_t`; the hypotheses on
  `beta` (nonnegative, not all zero, reduced denominator coprime to
  `D`) are on those `t`. Carries `c : ℤ → ℤ` are `K`-periodic and
  `sigma j = j - c j` is a permutation modulo `K`, read as: `sigma j`
  and `sigma j'` congruent modulo `K` force `j, j'` congruent modulo
  `K` (injective on residues, hence bijective). The carry-row identity
  is imposed for every integer `j`; `H : ℤ → ℤ` and
  `f_i >= 1` for every integer `i`.
* `C_w` is `numerator K S`; the analogous normalization of the target
  is `C_f = numerator K (fun j => H j - H 0)`, the prefixes of the
  target measured from the anchor, so `2^H_0 * C_f` is
  `sum_j 3^(K-1-j) 2^H_j`. Exponents are integer powers in `ℚ`.
* "modulo D" is congruence in the localization of `ℚ` at denominators
  coprime to `D` (the proof's convention): `Congruent D x y` says
  `x - y = D * q` with `q` of reduced denominator coprime to `D`. The
  coefficient `sum_t beta_t 3^(-t)` is `convCoeff`.
* "The reduced denominator of the unit-forcing target divides that of
  the source" compares `(C_f / D).den` with `(C_w / D).den`: the
  fixed points of the unit-forcing target word and of the source word
  are `C_f / D` and `C_w / D`.
* "Ordinary source" is the card's ordinary closure `D | C_w`, i.e.
  `(C_w / D).den = 1`. The "entire positive odd integer target with
  literal unit-forcing edges" is an integer sequence `y : ℤ → ℤ`
  (the target phases, `y 0 = C_f / D` its fixed point) with every
  `y i` positive and odd, `K`-periodic, and `3 y_i + 1 = 2^f_i y_(i+1)`
  with `f_i = H_(i+1) - H_i` (the odd `y_(i+1)` makes the valuation of
  `3 y_i + 1` exactly `f_i`).
* The inverse: for the relative prefixes `r_j = H_(sigma j) - S_j`
  the certificate `sum_t beta_t 2^d_(j,t) = 3^c_j 2^r_j` holds with
  `d_(j,t) = S_(j-t) - S_j`; the source prefixes are recovered
  as `S_j = H_(sigma j) - r_j` (anchor `r_0 = H_(sigma 0)`, equivalent to
  `S_0 = 0`), whence the exponents `e_j = S_(j+1) - S_j`, the numerator
  `C_w`, and its fixed point: `C_w / D` is the unique rational fixed point
  of `x -> (3^K x + C_w) / 2^A`.
-/
import Mathlib

namespace Collatz.L2787

/-- The total `A = e_0 + ... + e_(K-1)` of the word. -/
def total (K : ℕ) (e : ℕ → ℕ) : ℕ :=
  ∑ j ∈ Finset.range K, e j

/-- `D = 2^A - 3^K`. -/
def conductor (K A : ℕ) : ℤ :=
  2 ^ A - 3 ^ K

/-- `C = sum_(j<K) 3^(K-1-j) 2^S_j` for a prefix function `S`. -/
noncomputable def numerator (K : ℕ) (S : ℤ → ℤ) : ℚ :=
  ∑ j ∈ Finset.range K, (3 : ℚ) ^ ((K : ℤ) - 1 - (j : ℤ)) * (2 : ℚ) ^ S (j : ℤ)

/-- Congruence modulo `D` in the localization of `ℚ` at denominators
coprime to `D`. -/
def Congruent (D : ℤ) (x y : ℚ) : Prop :=
  ∃ q : ℚ, Nat.Coprime q.den D.natAbs ∧ x - y = (D : ℚ) * q

/-- The convolution coefficient `sum_t beta_t 3^(-t)`. -/
noncomputable def convCoeff (K : ℕ) (β : ℕ → ℚ) : ℚ :=
  ∑ t ∈ Finset.range K, β t * (3 : ℚ) ^ (-(t : ℤ))

/-- The hypotheses of the claim on the source word, its prefixes, the
coefficients `beta`, the carries `c` and the target prefixes `H`. -/
def Admissible (K : ℕ) (e : ℕ → ℕ) (S : ℤ → ℤ) (β : ℕ → ℚ) (c H : ℤ → ℤ) : Prop :=
  (∀ j < K, 1 ≤ e j) ∧
  0 < conductor K (total K e) ∧
  S 0 = 0 ∧
  (∀ j : ℕ, S ((j : ℤ) + 1) - S (j : ℤ) = e j) ∧
  (∀ j : ℤ, S (j + K) = S j + total K e) ∧
  (∀ t < K, 0 ≤ β t) ∧
  (∃ t < K, β t ≠ 0) ∧
  (∀ t < K, Nat.Coprime (β t).den (conductor K (total K e)).natAbs) ∧
  (∀ j : ℤ, c (j + K) = c j) ∧
  (∀ j j' : ℤ, (j - c j) ≡ (j' - c j') [ZMOD K] → j ≡ j' [ZMOD K]) ∧
  (∀ i : ℤ, H (i + K) = H i + total K e) ∧
  (∀ j : ℤ, ∑ t ∈ Finset.range K, β t * (2 : ℚ) ^ S (j - (t : ℤ)) =
    (3 : ℚ) ^ c j * (2 : ℚ) ^ H (j - c j)) ∧
  (∀ i : ℤ, 1 ≤ H (i + 1) - H i)

/-- The conclusions of the claim: the full-conductor congruence, the
denominator comparison, the ordinary-source target, and the
source-conditioned inverse. -/
def Transport (K : ℕ) (e : ℕ → ℕ) (S : ℤ → ℤ) (β : ℕ → ℚ) (c H : ℤ → ℤ) : Prop :=
  Congruent (conductor K (total K e))
    ((2 : ℚ) ^ H 0 * numerator K (fun j => H j - H 0))
    (convCoeff K β * numerator K S) ∧
  (numerator K (fun j => H j - H 0) / (conductor K (total K e) : ℚ)).den ∣
    (numerator K S / (conductor K (total K e) : ℚ)).den ∧
  ((numerator K S / (conductor K (total K e) : ℚ)).den = 1 →
    ∃ y : ℤ → ℤ,
      (y 0 : ℚ) = numerator K (fun j => H j - H 0) / (conductor K (total K e) : ℚ) ∧
      (∀ i : ℤ, y (i + K) = y i) ∧
      (∀ i : ℤ, 0 < y i ∧ Odd (y i)) ∧
      (∀ i : ℤ, 3 * y i + 1 = 2 ^ (H (i + 1) - H i).toNat * y (i + 1))) ∧
  (∀ r : ℤ → ℤ, (∀ j : ℤ, r j = H (j - c j) - S j) →
    (∀ j : ℤ, ∑ t ∈ Finset.range K,
        β t * (2 : ℚ) ^ (S (j - (t : ℤ)) - S j) = (3 : ℚ) ^ c j * (2 : ℚ) ^ r j) ∧
    r 0 = H (0 - c 0) ∧
    (∀ j : ℤ, S j = H (j - c j) - r j) ∧
    (∀ j : ℕ, (e j : ℤ) =
      (H ((j : ℤ) + 1 - c ((j : ℤ) + 1)) - r ((j : ℤ) + 1)) -
        (H ((j : ℤ) - c (j : ℤ)) - r (j : ℤ))) ∧
    numerator K S = numerator K (fun j => H (j - c j) - r j) ∧
    (∀ x : ℚ, ((3 : ℚ) ^ K * x + numerator K S) / (2 : ℚ) ^ total K e = x ↔
      x = numerator K S / (conductor K (total K e) : ℚ)))

/-- The claim: whenever the hypotheses hold, the congruence, the
denominator comparison, the ordinary-source target and the inverse
hold. -/
def statement : Prop :=
  ∀ (K : ℕ) (e : ℕ → ℕ) (S : ℤ → ℤ) (β : ℕ → ℚ) (c H : ℤ → ℤ),
    Admissible K e S β c H → Transport K e S β c H

end Collatz.L2787
