/-
Collatz/ModelsComputation/L12738_CompleteEvaluatedProfileLattice/Statement.lean
-- the statement of claim L12738 (complete integral lifts for the evaluated
profile lattice).

Wiki claim: wiki/theory/models_computation/burst_compression/L12738_complete_evaluated_profile_lattice.
Statement field: Fix n>=2, b in {3,5}, h=b^2, q=8/h, z=128/b^5, an infinite binary word and t>=0. With the stated lower and upper profiles, the lattice of integral profile polynomials satisfying all n equations only at q specializes exactly to R_k(q)=8^o_k Z_k/h^(s_k+t), where Z lies in the saturated integer kernel of A_(i,k)=8^(o_k+Phi(i-k)-m_i) h^(g_i-s_k-Phi(i-k)), with m_i=min_k(o_k+Phi(i-k)) and g_i=max_k(s_k+Phi(i-k)). This kernel has rank n+1 and is independent of t. Every such Z has an explicit integral polynomial lift with H<=h^(-t) max_k|Z_k|/h^(s_k-o_k)+(h+7)max_k(s_k-o_k+t)/2. Its complete uniform originals are integral, have error valuation at least W0=V+3n(n-1)/2, and satisfy max|Omega_t(R)|<=5F(Z)b^E q^(n^2), where F(Z)=max_k|Z_k|/h^(s_k-o_k). For fixed Z the uniform originals are independent of t.

Rendering notes:

* The binary word is `ε : ℕ → Bool` and `C_j = prefixCount ε j`. The
  fixed objects of the card's conventions page are written out for
  `M = 8n`, `d = 2n`: `Phi(v) = binom(v,2) + C_(M+v) - C_M` is `Phi`
  (an integer, `binom(v,2) = v(v-1)/2` in ℤ, exact for every integer
  `v`, negative ones included; the index `M+v` is read through
  `Int.toNat`, which is exact for the `v` used), `o_k = n^2 -
  floor(k^2/4)` is `profO`, `s_k = floor(n^2+nk-3k^2/4)` is `profS` as
  `(4n^2+4nk-3k^2)/4` and `w_k = s_k - o_k` is `profW`, `E = 68n^2+46n`,
  `V = 120n^2+75n+7` and `W0 = V + 3n(n-1)/2` are `capE`, `capV`, `capW0`.
  Every ℕ subtraction and ℕ division of these definitions is exact for the
  indices `0 <= k <= 2n` used (there `floor(k^2/4) <= n^2`,
  `3k^2 <= 4n^2+4nk`, `o_k <= s_k`, and `n(n-1)` is even).
* Vectors `Z`, rows `R` and columns of `A` are indexed by `k : Fin (2n+1)`,
  i.e. `k = 0, …, 2n`; the equations and rows of `A` are indexed by
  `i = 1, …, n`, written `i+1` for `i : Fin n`. `m_i` and `g_i` are
  `minExp` and `maxExp` (a finite `inf'`/`sup'` over `k = 0, …, 2n`).
  `A_(i,k)` is `matA`, a rational with integer exponents (`zpow`); that its
  entries are integers is not needed to state the claim. "The saturated
  integer kernel of A" is `kerSet`, the
  set of integer vectors `Z` with `A Z = 0`; a kernel intersected with `ℤ^(2n+1)` is
  saturated. "Rank n+1" is read as `Module.finrank ℤ` of its ℤ-span
  (the span is the kernel itself). Since `A` does not involve `t`, the
  kernel is independent of `t` by construction.
* A profile polynomial row is `R : Fin (2n+1) → ℤ[X]`. The coefficient
  windows "ord R_k >= o_k, deg R_k <= s_k+t" are `inWindow` (coefficients
  below `o_k` vanish, `natDegree <= s_k + t`). "Satisfying all n equations
  only at q" is `evalEqs`, the evaluated equations
  `sum_k q^Phi(i-k) R_k(q) = 0` for `i = 1, …, n` of the card's
  conventions page, stated for the evaluated row `evalRow b R`,
  `k ↦ R_k(q)` (`q = qBase b`, evaluation by `aeval`).
  "Specializes exactly to `R_k(q) = 8^o_k Z_k/h^(s_k+t)`" is the equality of
  the set of evaluated rows of the window-and-equation rows with the set of
  `rowVec n b t Z` for `Z` in `kerSet`.
* "Every such Z has an explicit integral polynomial lift with H <= …" is
  existence of a row `R` in the window satisfying the equations with
  `evalRow b R = rowVec n b t Z` whose every coordinate has `‖R_k‖_1 =
  l1norm (R k)` (the sum of the absolute values of the coefficients) at most the
  stated bound; `H = max_k ‖R_k‖_1` is bounded by that bound exactly when
  every `‖R_k‖_1` is. The bound is `h^(-t) F(Z) + (h+7) max_k(w_k+t)/2`,
  with `F(Z)` the maximum `profHeight`; explicitness is not a
  formalized property.
* `P_r` and `Q_r` are the card's `P_r(X) = ∑_k r_k (q^M X)^k S_(M-k)(X)`,
  `Q_r(X) = ∑_k r_k (q^M X)^k`, `S_j(X) = ∑_(a<=j) q^(binom(a,2)+C_a) X^a`,
  evaluated at `X = z` (`Pval`, `Qval`, with `binom(a,2) = a(a-1)/2`).
  The uniform original `Omega_t` is `omega`, the pair
  `b^(E+2t) (P_r(z), Q_r(z))` for the evaluated row `r = R(q)`; for
  `R(q) = rowVec n b t Z` it is `omega ε n b t (rowVec n b t Z)`, which
  depends only on `R(q)`. "Integral" is: both components are integers.
  `max|Omega_t(R)|` is the maximum of the absolute values of the two
  components (in ℚ), `F(Z)` is `profHeight`.
* `F_2(z)` is `twoAdicF`, the sum `∑_j a_j z^j` in `ℚ_[2]` with
  `a_j = q^(binom(j,2)+C_j)`, a convergent series. "Error valuation at
  least W0" for the pair `(A, B) = Omega_t(R)` is the 2-adic norm bound
  `‖B F_2(z) - A‖ <= 2^(-W0)`, which also admits error `0`.
* "For fixed Z the uniform originals are independent of t" is the
  equality `omega ε n b t (rowVec n b t Z) = omega ε n b t' (rowVec n b t' Z)`
  for every `t'`.
-/
import Mathlib

namespace Collatz.L12738

open Polynomial

/-- `C_j = ∑_{i<j} ε_i`. -/
def prefixCount (ε : ℕ → Bool) (j : ℕ) : ℕ :=
  ∑ i ∈ Finset.range j, (ε i).toNat

/-- `q = 8/h = 8/b^2`. -/
def qBase (b : ℕ) : ℚ := 8 / ((b : ℚ) ^ 2)

/-- `z = 128/b^5`. -/
def zPoint (b : ℕ) : ℚ := 128 / ((b : ℚ) ^ 5)

/-- `Phi(v) = binom(v,2) + C_(M+v) - C_M` for `M = 8n`. -/
def Phi (ε : ℕ → Bool) (n : ℕ) (v : ℤ) : ℤ :=
  v * (v - 1) / 2 + (prefixCount ε (((8 * n : ℕ) : ℤ) + v).toNat : ℤ) -
    (prefixCount ε (8 * n) : ℤ)

/-- `o_k = n^2 - floor(k^2/4)`. -/
def profO (n k : ℕ) : ℕ := n ^ 2 - k ^ 2 / 4

/-- `s_k = floor(n^2 + nk - 3k^2/4)`. -/
def profS (n k : ℕ) : ℕ := (4 * n ^ 2 + 4 * n * k - 3 * k ^ 2) / 4

/-- `w_k = s_k - o_k`. -/
def profW (n k : ℕ) : ℕ := profS n k - profO n k

/-- `E = 68n^2 + 46n`. -/
def capE (n : ℕ) : ℕ := 68 * n ^ 2 + 46 * n

/-- `V = 120n^2 + 75n + 7`. -/
def capV (n : ℕ) : ℕ := 120 * n ^ 2 + 75 * n + 7

/-- `W0 = V + 3n(n-1)/2`. -/
def capW0 (n : ℕ) : ℕ := capV n + 3 * n * (n - 1) / 2

/-- `m_i = min_k (o_k + Phi(i-k))`. -/
def minExp (ε : ℕ → Bool) (n i : ℕ) : ℤ :=
  (Finset.range (2 * n + 1)).inf' ⟨0, by simp⟩ fun k =>
    (profO n k : ℤ) + Phi ε n ((i : ℤ) - k)

/-- `g_i = max_k (s_k + Phi(i-k))`. -/
def maxExp (ε : ℕ → Bool) (n i : ℕ) : ℤ :=
  (Finset.range (2 * n + 1)).sup' ⟨0, by simp⟩ fun k =>
    (profS n k : ℤ) + Phi ε n ((i : ℤ) - k)

/-- `A_(i,k) = 8^(o_k + Phi(i-k) - m_i) h^(g_i - s_k - Phi(i-k))`. -/
def matA (ε : ℕ → Bool) (n b i k : ℕ) : ℚ :=
  (8 : ℚ) ^ ((profO n k : ℤ) + Phi ε n ((i : ℤ) - k) - minExp ε n i) *
    ((b : ℚ) ^ 2) ^ (maxExp ε n i - (profS n k : ℤ) - Phi ε n ((i : ℤ) - k))

/-- The integer vectors `Z` with `A Z = 0`, the saturated integer kernel. -/
def kerSet (ε : ℕ → Bool) (n b : ℕ) : Set (Fin (2 * n + 1) → ℤ) :=
  {Z | ∀ i : Fin n, ∑ k : Fin (2 * n + 1), matA ε n b ((i : ℕ) + 1) k * (Z k : ℚ) = 0}

/-- `R_k(q) = 8^o_k Z_k / h^(s_k+t)`. -/
def rowVec (n b t : ℕ) (Z : Fin (2 * n + 1) → ℤ) : Fin (2 * n + 1) → ℚ :=
  fun k => (8 : ℚ) ^ profO n k * (Z k : ℚ) / ((b : ℚ) ^ 2) ^ (profS n k + t)

/-- The coefficient windows `ord R_k >= o_k`, `deg R_k <= s_k + t`. -/
def inWindow (n t : ℕ) (R : Fin (2 * n + 1) → ℤ[X]) : Prop :=
  ∀ k : Fin (2 * n + 1), (∀ j < profO n k, (R k).coeff j = 0) ∧ (R k).natDegree ≤ profS n k + t

/-- The evaluated row `k ↦ R_k(q)`. -/
noncomputable def evalRow (b n : ℕ) (R : Fin (2 * n + 1) → ℤ[X]) : Fin (2 * n + 1) → ℚ :=
  fun k => Polynomial.aeval (qBase b) (R k)

/-- The `n` evaluated equations `∑_k q^Phi(i-k) r_k = 0`, `i = 1, …, n`. -/
def evalEqs (ε : ℕ → Bool) (n b : ℕ) (r : Fin (2 * n + 1) → ℚ) : Prop :=
  ∀ i : Fin n, ∑ k : Fin (2 * n + 1),
    qBase b ^ Phi ε n (((i : ℕ) : ℤ) + 1 - ((k : ℕ) : ℤ)) * r k = 0

/-- `‖p‖_1`, the sum of the absolute values of the coefficients. -/
def l1norm (p : ℤ[X]) : ℕ := ∑ j ∈ p.support, (p.coeff j).natAbs

/-- `F(Z) = max_k |Z_k| / h^(s_k - o_k)`. -/
noncomputable def profHeight (n b : ℕ) (Z : Fin (2 * n + 1) → ℤ) : ℚ :=
  Finset.univ.sup' Finset.univ_nonempty fun k : Fin (2 * n + 1) =>
    |(Z k : ℚ)| / ((b : ℚ) ^ 2) ^ profW n k

/-- `Q_r(z) = ∑_k r_k (q^M z)^k`, `M = 8n`. -/
def Qval (n b : ℕ) (r : Fin (2 * n + 1) → ℚ) : ℚ :=
  ∑ k : Fin (2 * n + 1), r k * (qBase b ^ (8 * n) * zPoint b) ^ (k : ℕ)

/-- `P_r(z) = ∑_k r_k (q^M z)^k S_(M-k)(z)`. -/
def Pval (ε : ℕ → Bool) (n b : ℕ) (r : Fin (2 * n + 1) → ℚ) : ℚ :=
  ∑ k : Fin (2 * n + 1), r k * (qBase b ^ (8 * n) * zPoint b) ^ (k : ℕ) *
    ∑ a ∈ Finset.range (8 * n - (k : ℕ) + 1),
      qBase b ^ (a * (a - 1) / 2 + prefixCount ε a) * zPoint b ^ a

/-- `Omega_t(r) = b^(E+2t) (P_r(z), Q_r(z))`. -/
def omega (ε : ℕ → Bool) (n b t : ℕ) (r : Fin (2 * n + 1) → ℚ) : ℚ × ℚ :=
  ((b : ℚ) ^ (capE n + 2 * t) * Pval ε n b r, (b : ℚ) ^ (capE n + 2 * t) * Qval n b r)

/-- `F_2(z) = ∑ a_j z^j`, the two-adic value of `F` at `z`. -/
noncomputable def twoAdicF (ε : ℕ → Bool) (b : ℕ) : ℚ_[2] :=
  ∑' j : ℕ, ((qBase b ^ (j * (j - 1) / 2 + prefixCount ε j) * zPoint b ^ j : ℚ) : ℚ_[2])

/-- The full claim. -/
def statement : Prop :=
  ∀ n : ℕ, 2 ≤ n → ∀ b : ℕ, (b = 3 ∨ b = 5) → ∀ (ε : ℕ → Bool) (t : ℕ),
    {r : Fin (2 * n + 1) → ℚ | ∃ R : Fin (2 * n + 1) → ℤ[X],
        inWindow n t R ∧ evalRow b n R = r ∧ evalEqs ε n b r} =
      {r | ∃ Z ∈ kerSet ε n b, r = rowVec n b t Z} ∧
    Module.finrank ℤ (Submodule.span ℤ (kerSet ε n b)) = n + 1 ∧
    ∀ Z ∈ kerSet ε n b,
      (∃ R : Fin (2 * n + 1) → ℤ[X], inWindow n t R ∧ evalRow b n R = rowVec n b t Z ∧
        evalEqs ε n b (evalRow b n R) ∧ ∀ k, (l1norm (R k) : ℚ) ≤
          (((b : ℚ) ^ 2) ^ t)⁻¹ * profHeight n b Z +
            ((b : ℚ) ^ 2 + 7) *
              ((Finset.univ.sup fun k : Fin (2 * n + 1) => profW n k + t : ℕ) : ℚ) / 2) ∧
      (∃ x y : ℤ, omega ε n b t (rowVec n b t Z) = ((x : ℚ), (y : ℚ))) ∧
      ‖(((omega ε n b t (rowVec n b t Z)).2 : ℚ) : ℚ_[2]) * twoAdicF ε b -
          (((omega ε n b t (rowVec n b t Z)).1 : ℚ) : ℚ_[2])‖ ≤ ((2 : ℝ) ^ capW0 n)⁻¹ ∧
      max |(omega ε n b t (rowVec n b t Z)).1| |(omega ε n b t (rowVec n b t Z)).2| ≤
        5 * profHeight n b Z * (b : ℚ) ^ capE n * qBase b ^ (n ^ 2) ∧
      ∀ t' : ℕ, omega ε n b t (rowVec n b t Z) = omega ε n b t' (rowVec n b t' Z)

end Collatz.L12738
