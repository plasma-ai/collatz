/-
Collatz/SpinePotential/L11402_FilteredBinaryKernelBarrier/Statement.lean -- the
statement of claim L11402 (binary Hankel heights beyond every fixed
exponential).

Wiki claim: wiki/theory/spine_potential/paid_excursion/L11402_filtered_binary_kernel_barrier.
Statement field: For every integer Q>=2 there is a sequence M_k tending to infinity
 and binary words e^(k) of length 3M_k-1 such that, for
 A_k=(e^(k)_(i+j))_(i<M_k,j<2M_k), the matrix
 H_(M_k+1)=(e^(k)_(i+j))_(i,j<=M_k) is nonsingular and every
 nonzero c in ker_Z A_k satisfies sum_j|c_j|>=2Q-1.
 If h_k is the infimum, over all finite integer rational-spanning
 sets B of ker_Q A_k, of max_(c in B)||c||_infinity,
 then log(h_k)/M_k tends to positive infinity.

Rendering notes:

* `Q` is an integer with `2 ≤ Q`; the sequence is indexed by `k : ℕ`,
  `M : ℕ → ℕ`, and "tending to infinity" is
  `Filter.Tendsto M atTop atTop`.
* A binary word of length `3M-1` is `w : Fin (3 * M - 1) → Fin 2`;
  `letter w n` reads `e_n` as a natural number. It returns `0` for
  `n ≥ 3M-1`, an index the statement never reads once `M ≥ 2` (the
  window reads up to `3M-2`, the Hankel matrix up to `2M`).
* Indices add in ℕ: `e_(i+j)` is `letter w ((i : ℕ) + j)`.
* `A_k` is the `M × 2M` matrix `(e_(i+j))`; it appears through its
  integer kernel (`IsIntRelation`: every row annihilates `c`) and its
  rational kernel `kerQ`, the kernel of the rational matrix
  `windowQ`. `H_(M+1)` is `hankelQ`, indexed by `Fin (M + 1)`, and
  "nonsingular" is a nonzero rational determinant.
* `sum_j |c_j| ≥ 2Q-1` is stated over ℤ for every nonzero integer
  vector `c : Fin (2M) → ℤ` in the integer kernel.
* A finite integer rational-spanning set is a `Finset` of integer
  vectors whose rational span (after casting) equals `ker_Q A`; its
  height `max_(c∈B) ||c||_∞` is the largest `natAbs` of an entry
  (`Finset.sup`). `h_k` is `spanningHeight`, the infimum (`sInf` in
  ℕ) of the heights of all such sets; the infimum is over a set of
  natural numbers, so it is the least height attained.
* `log(h_k)/M_k` is `Real.log (h_k) / M_k` in ℝ, and "tends to
  positive infinity" is `Filter.Tendsto … atTop atTop`.
-/
import Mathlib

namespace Collatz.L11402

/-- The letter `e_n` of a binary word of length `L`, as a natural number;
`0` outside the word. -/
def letter {L : ℕ} (w : Fin L → Fin 2) (n : ℕ) : ℕ :=
  if h : n < L then (w ⟨n, h⟩ : ℕ) else 0

/-- The window `A = (e_(i+j))_(i<M, j<2M)` as a rational matrix. -/
def windowQ (M : ℕ) (w : Fin (3 * M - 1) → Fin 2) : Matrix (Fin M) (Fin (2 * M)) ℚ :=
  fun i j => (letter w ((i : ℕ) + j) : ℚ)

/-- The Hankel matrix `H_(M+1) = (e_(i+j))_(i,j<=M)` as a rational matrix. -/
def hankelQ (M : ℕ) (w : Fin (3 * M - 1) → Fin 2) : Matrix (Fin (M + 1)) (Fin (M + 1)) ℚ :=
  fun i j => (letter w ((i : ℕ) + j) : ℚ)

/-- `c ∈ ker_Z A`: every row of the window annihilates the integer vector `c`. -/
def IsIntRelation (M : ℕ) (w : Fin (3 * M - 1) → Fin 2) (c : Fin (2 * M) → ℤ) : Prop :=
  ∀ i : Fin M, ∑ j : Fin (2 * M), (letter w ((i : ℕ) + j) : ℤ) * c j = 0

/-- `ker_Q A`. -/
def kerQ (M : ℕ) (w : Fin (3 * M - 1) → Fin 2) : Submodule ℚ (Fin (2 * M) → ℚ) :=
  LinearMap.ker (windowQ M w).mulVecLin

/-- The heights `max_(c∈B) ||c||_∞` of the finite integer sets `B` whose rational
span is `ker_Q A`. -/
def spanningHeights (M : ℕ) (w : Fin (3 * M - 1) → Fin 2) : Set ℕ :=
  {x | ∃ B : Finset (Fin (2 * M) → ℤ),
    Submodule.span ℚ ((fun c : Fin (2 * M) → ℤ => fun j => (c j : ℚ)) '' (B : Set _)) =
        kerQ M w ∧
      x = B.sup (fun c => Finset.univ.sup (fun j => (c j).natAbs))}

/-- `h`: the infimum of the spanning heights. -/
noncomputable def spanningHeight (M : ℕ) (w : Fin (3 * M - 1) → Fin 2) : ℕ :=
  sInf (spanningHeights M w)

/-- The full claim: for every integer `Q ≥ 2`, a sequence `M_k → ∞` and binary words
of length `3M_k - 1` whose Hankel matrix `H_(M_k+1)` is nonsingular, whose integer
window relations all have `l1` norm at least `2Q - 1`, and whose spanning heights
satisfy `log(h_k)/M_k → +∞`. -/
def statement : Prop :=
  ∀ Q : ℤ, 2 ≤ Q →
    ∃ (M : ℕ → ℕ) (w : (k : ℕ) → Fin (3 * M k - 1) → Fin 2),
      Filter.Tendsto M Filter.atTop Filter.atTop ∧
      (∀ k, (hankelQ (M k) (w k)).det ≠ 0) ∧
      (∀ k, ∀ c : Fin (2 * M k) → ℤ, IsIntRelation (M k) (w k) c → c ≠ 0 →
        2 * Q - 1 ≤ ∑ j, |c j|) ∧
      Filter.Tendsto (fun k => Real.log (spanningHeight (M k) (w k) : ℝ) / (M k : ℝ))
        Filter.atTop Filter.atTop

end Collatz.L11402
