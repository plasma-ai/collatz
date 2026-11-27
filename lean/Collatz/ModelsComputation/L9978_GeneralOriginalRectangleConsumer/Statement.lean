/-
Collatz/ModelsComputation/L9978_GeneralOriginalRectangleConsumer/Statement.lean
-- the statement of claim L9978 (the original integer consumer for a general
rectangle).

Wiki claim: wiki/theory/models_computation/burst_compression/L9978_general_original_rectangle_consumer.
Statement field: Fix any infinite binary word, q=8/9, z=128/243, and
F(X)=sum_{j>=0}q^(binom(j,2)+C_j)X^j. Let n>=1 and M>=d>=n+2. The n equations
[X^(M+i)]QF=0, with Q(X)=sum_{k=0}^d r_k q^(Mk)X^k, have rational kernel
dimension d+1-n and independent restrictions P(z),Q(z), where P=[QF]_{<=M}. For
integral r in this kernel, A=3^E P(z), B=3^E Q(z) are integers,
max(|A|,|B|)<=5||r||_infinity 3^E and v2(BF_2(z)-A)>=V, where E=M^2+d^2+6M-d
and V=(3M^2+6Mn+17M+14n+14)/2. Thus a cofinal full point-spanning family with
actual integer-pair surplus tending to infinity excludes a fixed rational value
of F_2(z).

Rendering notes:

* The word, `C_j`, `q`, `z`, `a_j` and `F` are the objects of claim L4471
  (`prefixCount`, `qBase`, `zPoint`, `coeffA`, `seriesF`, imported from its
  statement module): the word is `ε : ℕ → Bool`, `binom(j,2)` is `j*(j-1)/2`
  in ℕ (exact), and `F` is a formal power series over ℚ.
* `Q` is `polyQ M d r` for a rational vector `r : Fin (d+1) → ℚ` with
  `r_k = r k`, and `P = [QF]_{<=M}` is `polyP`, the truncation
  `PowerSeries.trunc (M+1)` of the product `Q*F` of formal power series.
* "The n equations [X^(M+i)]QF=0" are read for `i = 1, …, n`; `K` is the set
  `kernelSet ε n M d` of rational vectors satisfying all of them.
  "Rational kernel dimension d+1-n" is read as: `K` is the carrier of a
  ℚ-subspace of `ℚ^(d+1)` of finrank `d+1-n`. "Independent restrictions
  P(z),Q(z)" is read as: the two ℚ-linear functionals `r ↦ P(z)` and
  `r ↦ Q(z)` are linearly independent on `K`, i.e. the ℚ-span of the image of
  `K` under `r ↦ (P(z),Q(z))` has finrank 2 (`evalRank`).
* "Integral r in this kernel" is a vector `r : Fin (d+1) → ℤ` whose image
  `intRow r` in `ℚ^(d+1)` lies in `K`. `‖r‖_∞` is `supNorm r`, the maximum of
  `|r_k|` as a natural number. `A`, `B` are the rationals `origA`, `origB`
  and are asserted to be integers (`∃ a : ℤ, (a : ℚ) = A`). The inequality
  `max(|A|,|B|) <= 5‖r‖_∞ 3^E` is in ℚ.
* `E = M^2+d^2+6M-d` is `exponentE M d` (ℕ subtraction, exact since
  `d <= M^2`), and `V = (3M^2+6Mn+17M+14n+14)/2` is `precisionV n M` (ℕ
  division, exact since the numerator is even).
* `F_2(z)` is `twoAdicF ε`, the sum `∑' j, a_j z^j` in `ℚ_[2]`, a convergent
  series. `v2(x) >= V` is read as `‖x‖ <= 2^(-V)` for the 2-adic norm, which
  also admits `x = 0` (infinite valuation); `A, B` are cast from ℚ to `ℚ_[2]`.
* The final sentence is `rationalExclusion`. A family is a sequence of
  orders `(n_i, M_i, d_i)` satisfying the standing constraints and cofinal
  (`M_i → ∞`), each carrying a finite set `rows i` of integral rows of its
  kernel ("full": rows of the full kernel `K`). "Point-spanning" is read as:
  at every order the pairs `(A_r, B_r)` of the supplied rows span `ℚ × ℚ`.
  "Actual integer-pair surplus" is `V_i - log2 H` for the actual height
  `H = max(|A_r|,|B_r|)` of each supplied pair and the precision
  `V_i = precisionV n_i M_i`; "tending to infinity" is read as: for every
  `s : ℕ`, for all large `i`, every supplied row has `H * 2^s <= 2^(V_i)`
  (this form also covers `H = 0`). The conclusion "excludes a fixed rational
  value" is `F_2(z) ≠ x` for every `x : ℚ`.
-/
import Collatz.ModelsComputation.L4471_RectangularEvaluationRank.Statement

namespace Collatz.L9978

open Polynomial
open Collatz.L4471 (qBase zPoint prefixCount coeffA seriesF)

/-- `Q = ∑_{k=0}^{d} r_k q^(Mk) X^k`. -/
noncomputable def polyQ (M d : ℕ) (r : Fin (d + 1) → ℚ) : ℚ[X] :=
  ∑ k : Fin (d + 1), C (r k * qBase ^ ((k : ℕ) * M)) * X ^ (k : ℕ)

/-- `P = [QF]_(degree ≤ M)`, the truncation keeping degrees `≤ M`. -/
noncomputable def polyP (ε : ℕ → Bool) (M d : ℕ) (r : Fin (d + 1) → ℚ) : ℚ[X] :=
  PowerSeries.trunc (M + 1) ((polyQ M d r : PowerSeries ℚ) * seriesF ε)

/-- `K`: the rational vectors `r` with `[X^(M+i)]QF = 0` for `i = 1, …, n`. -/
def kernelSet (ε : ℕ → Bool) (n M d : ℕ) : Set (Fin (d + 1) → ℚ) :=
  {r | ∀ i : ℕ, 1 ≤ i → i ≤ n →
    PowerSeries.coeff (M + i) ((polyQ M d r : PowerSeries ℚ) * seriesF ε) = 0}

/-- `E = M^2 + d^2 + 6M - d`. -/
def exponentE (M d : ℕ) : ℕ := M ^ 2 + d ^ 2 + 6 * M - d

/-- `V = (3M^2 + 6Mn + 17M + 14n + 14)/2`. -/
def precisionV (n M : ℕ) : ℕ := (3 * M ^ 2 + 6 * M * n + 17 * M + 14 * n + 14) / 2

/-- `F_2(z) = ∑ a_j z^j`, the two-adic value of `F` at `z`. -/
noncomputable def twoAdicF (ε : ℕ → Bool) : ℚ_[2] :=
  ∑' j : ℕ, ((coeffA ε j * zPoint ^ j : ℚ) : ℚ_[2])

/-- An integral row, viewed as a rational vector. -/
def intRow {d : ℕ} (r : Fin (d + 1) → ℤ) : Fin (d + 1) → ℚ := fun k => (r k : ℚ)

/-- `‖r‖_∞ = max_k |r_k|`. -/
def supNorm {d : ℕ} (r : Fin (d + 1) → ℤ) : ℕ :=
  Finset.univ.sup fun k => (r k).natAbs

/-- `A = 3^E P(z)` for the integral row `r`. -/
noncomputable def origA (ε : ℕ → Bool) (M d : ℕ) (r : Fin (d + 1) → ℤ) : ℚ :=
  (3 : ℚ) ^ exponentE M d * (polyP ε M d (intRow r)).eval zPoint

/-- `B = 3^E Q(z)` for the integral row `r`. -/
noncomputable def origB (M d : ℕ) (r : Fin (d + 1) → ℤ) : ℚ :=
  (3 : ℚ) ^ exponentE M d * (polyQ M d (intRow r)).eval zPoint

/-- "Rational kernel dimension d+1-n". -/
def kernelDim (ε : ℕ → Bool) : Prop :=
  ∀ n M d : ℕ, 1 ≤ n → n + 2 ≤ d → d ≤ M →
    ∃ K : Submodule ℚ (Fin (d + 1) → ℚ),
      (K : Set (Fin (d + 1) → ℚ)) = kernelSet ε n M d ∧ Module.finrank ℚ K = d + 1 - n

/-- "Independent restrictions P(z), Q(z)": the map `r ↦ (P(z), Q(z))` from `K`
to `ℚ^2` has rank two. -/
def evalRank (ε : ℕ → Bool) : Prop :=
  ∀ n M d : ℕ, 1 ≤ n → n + 2 ≤ d → d ≤ M →
    Module.finrank ℚ (Submodule.span ℚ
      ((fun r => ((polyP ε M d r).eval zPoint, (polyQ M d r).eval zPoint)) ''
        kernelSet ε n M d)) = 2

/-- The integrality, height and two-adic precision of the original pair of an
integral row of the kernel. -/
def originalPair (ε : ℕ → Bool) : Prop :=
  ∀ n M d : ℕ, 1 ≤ n → n + 2 ≤ d → d ≤ M →
    ∀ r : Fin (d + 1) → ℤ, intRow r ∈ kernelSet ε n M d →
      (∃ a : ℤ, (a : ℚ) = origA ε M d r) ∧ (∃ b : ℤ, (b : ℚ) = origB M d r) ∧
      max |origA ε M d r| |origB M d r| ≤ 5 * (supNorm r : ℚ) * (3 : ℚ) ^ exponentE M d ∧
      ‖((origB M d r : ℚ) : ℚ_[2]) * twoAdicF ε - ((origA ε M d r : ℚ) : ℚ_[2])‖ ≤
        ((2 : ℝ) ^ precisionV n M)⁻¹

/-- A cofinal family of orders with integral kernel rows whose original pairs
span `ℚ^2` and whose actual-height surplus tends to infinity excludes every
rational value of `F_2(z)`. -/
def rationalExclusion (ε : ℕ → Bool) : Prop :=
  ∀ (nn Mo dd : ℕ → ℕ), (∀ i, 1 ≤ nn i ∧ nn i + 2 ≤ dd i ∧ dd i ≤ Mo i) →
    Filter.Tendsto Mo Filter.atTop Filter.atTop →
    ∀ rows : (i : ℕ) → Finset (Fin (dd i + 1) → ℤ),
      (∀ i, ∀ r ∈ rows i, intRow r ∈ kernelSet ε (nn i) (Mo i) (dd i)) →
      (∀ i, Submodule.span ℚ
        ((fun r => (origA ε (Mo i) (dd i) r, origB (Mo i) (dd i) r)) ''
          ((rows i : Finset _) : Set (Fin (dd i + 1) → ℤ))) = ⊤) →
      (∀ s : ℕ, ∀ᶠ i in Filter.atTop, ∀ r ∈ rows i,
        max |origA ε (Mo i) (dd i) r| |origB (Mo i) (dd i) r| * (2 : ℚ) ^ s ≤
          (2 : ℚ) ^ precisionV (nn i) (Mo i)) →
      ∀ x : ℚ, twoAdicF ε ≠ (x : ℚ_[2])

/-- The full claim: for every infinite binary word, the kernel dimension,
the independent restrictions, the original pair's integrality, height and
precision, and the exclusion of a fixed rational value of `F_2(z)`. -/
def statement : Prop :=
  ∀ ε : ℕ → Bool,
    kernelDim ε ∧ evalRank ε ∧ originalPair ε ∧ rationalExclusion ε

end Collatz.L9978
