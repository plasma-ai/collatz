/-
Collatz/G2Divergence/L963_SparseZeroSlopeRankObstruction/Proof.lean -- proof of claim L963.

Wiki claim: wiki/theory/g2_divergence/L963_sparse_zero_slope_rank_obstruction (see
Statement.lean for the statement transcription; the card's _proof.md page
carries the prose proof this module renders).

Proof route:

* Runs of bits: the memory and row after a list of bits (`memRun`,
  `rowRun`) compose over `++`, and `evalFrom` finishes the final row
  with the terminal column (`evalFrom_eq`, `evalFrom_append`).
* Max-plus order: every row step is monotone and commutes with adding a
  constant (`rowStep_le_add`, `rowRun_le_add`), and a uniform bound `M`
  on all finite entries (`exists_bounded`) bounds each step from above
  and, through the finite diagonal, from below (`rowRun_le_of_le`,
  `rowRun_ge_diag`, `evalFrom_le_of_le`, `evalFrom_ge`).
* Paths through distinguished states: the persistent state zero gains
  one per bit (`rowRun_zero_ge`), which gives `R(n) >= bitlength(n)`
  (`length_le_rankR`); zero-bit runs and steady one-bit runs at the
  all-ones memory with diagonals at most one grow by at most their
  length plus `d M` (`rowRun_zeros_le`, `rowRun_ones_le`); a steady
  one-run gains its diagonal per bit (`rowRun_ones_ge`).
* Memory: after at least `K` bits the memory forgets its start
  (`memRun_indep`), and `K` ones reach the all-ones memory `Q`
  (`memRun_ones`), which further ones fix (`memRun_topMem_ones`).
* Words: the canonical word of `a + 2^p b` is the padded block of `a`
  followed by the word of `b` (`digits_add_two_pow_mul`), so repeated
  blocks `rep` read as repeated padded words (`digits_rep`), and nine
  times a repetition of a block `w` with `9w < 2^L` is the repetition
  of the block `9w` (`nine_mul_rep`).
* The guarded `110` segment: `8B + 3 -> 12B + 5 -> 18B + 8 -> 9B + 4` has input
  depths two, one and zero, so weak decrease gives
  `R(9B + 4) <= R(8B + 3)` (`guarded_step`) and its iterates
  `R(9^j B - 5) <= R(8^j B - 5)` (`guarded_pow`).
* Rates of periodic blocks on actual segments: the segments
  `59 + 2^10 rep_w` and `67 + 2^7 rep_(9w)` carry `t + 1` copies of `w`
  and `9w` after a fixed context, so the largest entries of the
  `t`-fold block products satisfy `E_t(9w) <= E_t(w) + c` with `c`
  independent of `t` (`value_upper`, `value_lower`,
  `segment_compare`). This replaces the cycle-mean equalities (1)
  and (4) of the prose by the one direction the proof consumes.
* A one slope above one: if every diagonal of `A_(Q,1)` were at most
  one, `R(8^(m+1) - 5) <= 3m + O(1)` while
  `R(9^(m+1) - 5) >= bitlength(9^(m+1) - 5)`, which the bound
  `8^m (8 + m) <= 8 * 9^m` contradicts (`exists_steep`).
* Powers of nine: `9^(2^j) = 1 + 2^(j+3) mod 2^(j+4)`
  (`nine_pow_two_pow`), so the powers of nine hit every residue
  `1 mod 8` modulo `2^(j+3)` (`nine_pow_hits`), in particular
  `2^(K+N+4) - 7`, whose low bits are one, two zeroes and `K + N + 1`
  ones (`blockDigits_pattern`).
* The contradiction: the block `1` gains at most `L + (d+1) M` per copy
  (`block_one_le`, the prose's (8)); the block `9^a` gains at least
  `L + N (gamma - 1) - (K+2)(M+1)` along the path that enters the steep
  state before the prescribed one-run and leaves it after
  (`block_steep_ge`, the prose's (9)); chaining `segment_compare`
  along `1, 9, ..., 9^a` (no carry, `9^a < 2^L`) bounds the second
  rate by the first plus a constant, which fails for large `t`
  (`no_rank`). `claim` assembles the bitlength bound and the
  obstruction at every cap `c >= 2`.
-/
import Collatz.G2Divergence.L963_SparseZeroSlopeRankObstruction.Statement
import Mathlib

namespace Collatz.L963

variable {K d : ℕ}

/-! ## Runs of bits -/

/-- The memory after reading a list of bits from `q`. -/
def memRun (K : ℕ) : Fin (2 ^ K) → List ℕ → Fin (2 ^ K)
  | q, [] => q
  | q, e :: t => memRun K (memStep K q e) t

/-- The row after reading a list of bits from memory `q` and row `v`. -/
def rowRun (C : Coeffs K d) : Fin (2 ^ K) → List ℕ → (Fin d → ℝ) → Fin d → ℝ
  | _, [], v => v
  | q, e :: t, v => rowRun C (memStep K q e) t (rowStep C q e v)

/-- Finishing a row with the column `h_q`. -/
def finish (C : Coeffs K d) [NeZero d] (q : Fin (2 ^ K)) (v : Fin d → ℝ) : ℝ :=
  Finset.univ.sup' Finset.univ_nonempty (fun j => v j + C.h q j)

section runs

variable (C : Coeffs K d)

theorem memRun_append (q : Fin (2 ^ K)) (bs cs : List ℕ) :
    memRun K q (bs ++ cs) = memRun K (memRun K q bs) cs := by
  induction bs generalizing q with
  | nil => rfl
  | cons e t ih => exact ih _

theorem rowRun_append (q : Fin (2 ^ K)) (bs cs : List ℕ) (v : Fin d → ℝ) :
    rowRun C q (bs ++ cs) v = rowRun C (memRun K q bs) cs (rowRun C q bs v) := by
  induction bs generalizing q v with
  | nil => rfl
  | cons e t ih => exact ih _ _

theorem evalFrom_eq [NeZero d] (q : Fin (2 ^ K)) (v : Fin d → ℝ) (bs : List ℕ) :
    evalFrom C q v bs = finish C (memRun K q bs) (rowRun C q bs v) := by
  induction bs generalizing q v with
  | nil => rfl
  | cons e t ih => exact ih _ _

theorem evalFrom_append [NeZero d] (q : Fin (2 ^ K)) (v : Fin d → ℝ) (bs cs : List ℕ) :
    evalFrom C q v (bs ++ cs) = evalFrom C (memRun K q bs) (rowRun C q bs v) cs := by
  rw [evalFrom_eq, evalFrom_eq, memRun_append, rowRun_append]

end runs

/-! ## Monotonicity and translation -/

section order

variable (C : Coeffs K d)

theorem rowStep_le_add {q : Fin (2 ^ K)} {e : ℕ} {v w : Fin d → ℝ} {c : ℝ}
    (h : ∀ i, v i ≤ w i + c) (j : Fin d) : rowStep C q e v j ≤ rowStep C q e w j + c := by
  unfold rowStep
  split_ifs with he
  · refine Finset.sup'_le _ _ fun i hi => ?_
    have := Finset.le_sup' (fun i => w i + C.A₀ q i j) hi
    linarith [h i]
  · refine Finset.sup'_le _ _ fun i hi => ?_
    have := Finset.le_sup' (fun i => w i + C.A₁ q i j) hi
    linarith [h i]

theorem rowRun_le_add (bs : List ℕ) {q : Fin (2 ^ K)} {v w : Fin d → ℝ} {c : ℝ}
    (h : ∀ i, v i ≤ w i + c) (j : Fin d) : rowRun C q bs v j ≤ rowRun C q bs w j + c := by
  induction bs generalizing q v w with
  | nil => exact h j
  | cons e t ih => exact ih (rowStep_le_add C h)

theorem finish_le_add [NeZero d] {q : Fin (2 ^ K)} {v w : Fin d → ℝ} {c : ℝ}
    (h : ∀ i, v i ≤ w i + c) : finish C q v ≤ finish C q w + c := by
  unfold finish
  refine Finset.sup'_le _ _ fun i hi => ?_
  have := Finset.le_sup' (fun i => w i + C.h q i) hi
  linarith [h i]

theorem le_rowStep_zero (q : Fin (2 ^ K)) (v : Fin d → ℝ) {i j : Fin d} (hij : i ≤ j) :
    v i + C.A₀ q i j ≤ rowStep C q 0 v j := by
  unfold rowStep
  simp only [↓reduceIte]
  exact Finset.le_sup' (fun i => v i + C.A₀ q i j) (Finset.mem_Iic.mpr hij)

theorem le_rowStep_one (q : Fin (2 ^ K)) {e : ℕ} (he : e ≠ 0) (v : Fin d → ℝ) {i j : Fin d}
    (hji : j ≤ i) : v i + C.A₁ q i j ≤ rowStep C q e v j := by
  unfold rowStep
  simp only [he, ↓reduceIte]
  exact Finset.le_sup' (fun i => v i + C.A₁ q i j) (Finset.mem_Ici.mpr hji)

theorem le_finish [NeZero d] (q : Fin (2 ^ K)) (v : Fin d → ℝ) (j : Fin d) :
    v j + C.h q j ≤ finish C q v :=
  Finset.le_sup' (fun j => v j + C.h q j) (Finset.mem_univ j)

end order

/-! ## Uniform entry bounds -/

/-- `M ≥ 0` bounds the absolute values of all digit entries and
terminal entries. -/
def Bounded (C : Coeffs K d) (M : ℝ) : Prop :=
  0 ≤ M ∧ (∀ q i j, |C.A₀ q i j| ≤ M) ∧ (∀ q i j, |C.A₁ q i j| ≤ M) ∧
    ∀ q j, |C.h q j| ≤ M

theorem exists_bounded (C : Coeffs K d) : ∃ M, Bounded C M := by
  obtain ⟨M₀, hM₀⟩ := (Set.finite_range
    (fun p : Fin (2 ^ K) × Fin d × Fin d => |C.A₀ p.1 p.2.1 p.2.2|)).bddAbove
  obtain ⟨M₁, hM₁⟩ := (Set.finite_range
    (fun p : Fin (2 ^ K) × Fin d × Fin d => |C.A₁ p.1 p.2.1 p.2.2|)).bddAbove
  obtain ⟨M₂, hM₂⟩ := (Set.finite_range
    (fun p : Fin (2 ^ K) × Fin d => |C.h p.1 p.2|)).bddAbove
  refine ⟨max (max M₀ M₁) (max M₂ 0), le_max_of_le_right (le_max_right _ _),
    fun q i j => ?_, fun q i j => ?_, fun q j => ?_⟩
  · exact (hM₀ ⟨(q, i, j), rfl⟩).trans (le_max_of_le_left (le_max_left _ _))
  · exact (hM₁ ⟨(q, i, j), rfl⟩).trans (le_max_of_le_left (le_max_right _ _))
  · exact (hM₂ ⟨(q, j), rfl⟩).trans (le_max_of_le_right (le_max_left _ _))

section bounds

variable {C : Coeffs K d} {M : ℝ}

theorem rowStep_ge_diag (hM : Bounded C M) (q : Fin (2 ^ K)) (e : ℕ) (v : Fin d → ℝ)
    (j : Fin d) : v j - M ≤ rowStep C q e v j := by
  by_cases he : e = 0
  · subst he
    have h1 := le_rowStep_zero C q v (le_refl j)
    have h2 := (abs_le.mp (hM.2.1 q j j)).1
    linarith
  · have h1 := le_rowStep_one C q he v (le_refl j)
    have h2 := (abs_le.mp (hM.2.2.1 q j j)).1
    linarith

theorem rowRun_ge_diag (hM : Bounded C M) (bs : List ℕ) (q : Fin (2 ^ K)) (v : Fin d → ℝ)
    (j : Fin d) : v j - bs.length * M ≤ rowRun C q bs v j := by
  induction bs generalizing q v with
  | nil => simp [rowRun]
  | cons e t ih =>
    have h1 := ih (memStep K q e) (rowStep C q e v)
    have h2 := rowStep_ge_diag hM q e v j
    simp only [List.length_cons, Nat.cast_add, Nat.cast_one] at h1 ⊢
    show v j - (t.length + 1) * M ≤ rowRun C (memStep K q e) t (rowStep C q e v) j
    linarith

theorem rowStep_le_of_le (hM : Bounded C M) (q : Fin (2 ^ K)) (e : ℕ) {v : Fin d → ℝ}
    {c : ℝ} (hv : ∀ i, v i ≤ c) (j : Fin d) : rowStep C q e v j ≤ c + M := by
  unfold rowStep
  split_ifs with he
  · refine Finset.sup'_le _ _ fun i _ => ?_
    have := (abs_le.mp (hM.2.1 q i j)).2
    linarith [hv i]
  · refine Finset.sup'_le _ _ fun i _ => ?_
    have := (abs_le.mp (hM.2.2.1 q i j)).2
    linarith [hv i]

theorem rowRun_le_of_le (hM : Bounded C M) (bs : List ℕ) (q : Fin (2 ^ K)) {v : Fin d → ℝ}
    {c : ℝ} (hv : ∀ i, v i ≤ c) (j : Fin d) : rowRun C q bs v j ≤ c + bs.length * M := by
  induction bs generalizing q v c with
  | nil => simp [rowRun, hv j]
  | cons e t ih =>
    have h1 := ih (memStep K q e) (rowStep_le_of_le hM q e hv) (c := c + M)
    simp only [List.length_cons, Nat.cast_add, Nat.cast_one]
    show rowRun C (memStep K q e) t (rowStep C q e v) j ≤ c + (t.length + 1) * M
    linarith

theorem finish_le_of_le [NeZero d] (hM : Bounded C M) (q : Fin (2 ^ K)) {v : Fin d → ℝ}
    {c : ℝ} (hv : ∀ i, v i ≤ c) : finish C q v ≤ c + M := by
  unfold finish
  refine Finset.sup'_le _ _ fun i _ => ?_
  have := (abs_le.mp (hM.2.2.2 q i)).2
  linarith [hv i]

theorem finish_ge [NeZero d] (hM : Bounded C M) (q : Fin (2 ^ K)) (v : Fin d → ℝ)
    (j : Fin d) : v j - M ≤ finish C q v := by
  have h1 := le_finish C q v j
  have h2 := (abs_le.mp (hM.2.2.2 q j)).1
  linarith

theorem evalFrom_le_of_le [NeZero d] (hM : Bounded C M) (q : Fin (2 ^ K)) (bs : List ℕ)
    {v : Fin d → ℝ} {c : ℝ} (hv : ∀ i, v i ≤ c) :
    evalFrom C q v bs ≤ c + (bs.length + 1) * M := by
  rw [evalFrom_eq]
  have := finish_le_of_le hM (memRun K q bs) (rowRun_le_of_le hM bs q hv)
  linarith

theorem evalFrom_ge [NeZero d] (hM : Bounded C M) (q : Fin (2 ^ K)) (bs : List ℕ)
    (v : Fin d → ℝ) (j : Fin d) : v j - (bs.length + 1) * M ≤ evalFrom C q v bs := by
  rw [evalFrom_eq]
  have h1 := finish_ge hM (memRun K q bs) (rowRun C q bs v) j
  have h2 := rowRun_ge_diag hM bs q v j
  linarith

end bounds

/-! ## Paths through distinguished states -/

section paths

variable {C : Coeffs K d} {M : ℝ}

theorem rowStep_zero_ge [NeZero d] (hA₀ : ∀ q, C.A₀ q 0 0 = 1) (hA₁ : ∀ q, C.A₁ q 0 0 = 1)
    (q : Fin (2 ^ K)) (e : ℕ) (v : Fin d → ℝ) : v 0 + 1 ≤ rowStep C q e v 0 := by
  by_cases he : e = 0
  · subst he
    have := le_rowStep_zero C q v (le_refl (0 : Fin d))
    rwa [hA₀] at this
  · have := le_rowStep_one C q he v (le_refl (0 : Fin d))
    rwa [hA₁] at this

/-- The persistent state zero gains exactly one per bit. -/
theorem rowRun_zero_ge [NeZero d] (hA₀ : ∀ q, C.A₀ q 0 0 = 1) (hA₁ : ∀ q, C.A₁ q 0 0 = 1)
    (bs : List ℕ) (q : Fin (2 ^ K)) (v : Fin d → ℝ) :
    v 0 + bs.length ≤ rowRun C q bs v 0 := by
  induction bs generalizing q v with
  | nil => simp [rowRun]
  | cons e t ih =>
    have h1 := ih (memStep K q e) (rowStep C q e v)
    have h2 := rowStep_zero_ge hA₀ hA₁ q e v
    simp only [List.length_cons, Nat.cast_add, Nat.cast_one]
    show v 0 + (t.length + 1) ≤ rowRun C (memStep K q e) t (rowStep C q e v) 0
    linarith

/-- On a zero bit, with zero-digit diagonals at most one, the potential
`c + i M` grows by at most one. -/
theorem rowStep_zero_le (hM : Bounded C M) (hdiag : ∀ q i, C.A₀ q i i ≤ 1)
    (q : Fin (2 ^ K)) {v : Fin d → ℝ} {c : ℝ} (hv : ∀ i : Fin d, v i ≤ c + (i : ℕ) * M)
    (j : Fin d) : rowStep C q 0 v j ≤ c + 1 + (j : ℕ) * M := by
  unfold rowStep
  simp only [↓reduceIte]
  refine Finset.sup'_le _ _ fun i hi => ?_
  rcases eq_or_lt_of_le (Finset.mem_Iic.mp hi) with h | h
  · subst h
    linarith [hv i, hdiag q i]
  · have hij : ((i : ℕ) : ℝ) + 1 ≤ (j : ℕ) := by
      have : (i : ℕ) + 1 ≤ j := h
      exact_mod_cast this
    have h1 := (abs_le.mp (hM.2.1 q i j)).2
    have h2 : ((i : ℕ) + 1 : ℝ) * M ≤ (j : ℕ) * M := mul_le_mul_of_nonneg_right hij hM.1
    linarith [hv i]

theorem rowRun_zeros_le (hM : Bounded C M) (hdiag : ∀ q i, C.A₀ q i i ≤ 1) (N : ℕ)
    (q : Fin (2 ^ K)) {v : Fin d → ℝ} {c : ℝ} (hv : ∀ i : Fin d, v i ≤ c + (i : ℕ) * M)
    (j : Fin d) : rowRun C q (List.replicate N 0) v j ≤ c + N + (j : ℕ) * M := by
  induction N generalizing q v c with
  | zero => simpa [rowRun] using hv j
  | succ N ih =>
    have h1 := ih (memStep K q 0) (rowStep_zero_le hM hdiag q hv) (c := c + 1)
    simp only [List.replicate_succ, Nat.cast_add, Nat.cast_one]
    show rowRun C (memStep K q 0) (List.replicate N 0) (rowStep C q 0 v) j ≤ _
    linarith

/-- On a one bit at a memory whose one-digit diagonal is at most one,
the potential `c + (d - i) M` grows by at most one. -/
theorem rowStep_one_le (hM : Bounded C M) {q : Fin (2 ^ K)} (hdiag : ∀ i, C.A₁ q i i ≤ 1)
    {e : ℕ} (he : e ≠ 0) {v : Fin d → ℝ} {c : ℝ}
    (hv : ∀ i : Fin d, v i ≤ c + (d - (i : ℕ) : ℝ) * M) (j : Fin d) :
    rowStep C q e v j ≤ c + 1 + (d - (j : ℕ) : ℝ) * M := by
  unfold rowStep
  simp only [he, ↓reduceIte]
  refine Finset.sup'_le _ _ fun i hi => ?_
  rcases eq_or_lt_of_le (Finset.mem_Ici.mp hi) with h | h
  · subst h
    linarith [hv j, hdiag j]
  · have hij : ((j : ℕ) : ℝ) + 1 ≤ (i : ℕ) := by
      have : (j : ℕ) + 1 ≤ i := h
      exact_mod_cast this
    have h1 := (abs_le.mp (hM.2.2.1 q i j)).2
    have h2 : (d - (i : ℕ) + 1 : ℝ) * M ≤ (d - (j : ℕ)) * M :=
      mul_le_mul_of_nonneg_right (by linarith) hM.1
    linarith [hv i]

/-- The all-ones memory `Q = 2^K - 1`. -/
def topMem (K : ℕ) : Fin (2 ^ K) :=
  ⟨2 ^ K - 1, by have := Nat.two_pow_pos K; omega⟩

theorem memStep_topMem_one : memStep K (topMem K) 1 = topMem K := by
  apply Fin.ext
  show (2 * (2 ^ K - 1) + 1) % 2 ^ K = 2 ^ K - 1
  have h := Nat.two_pow_pos K
  have : 2 * (2 ^ K - 1) + 1 = (2 ^ K - 1) + 2 ^ K * 1 := by omega
  rw [this, Nat.add_mul_mod_self_left, Nat.mod_eq_of_lt (by omega)]

theorem memRun_topMem_ones (N : ℕ) : memRun K (topMem K) (List.replicate N 1) = topMem K := by
  induction N with
  | zero => rfl
  | succ N ih =>
    show memRun K (memStep K (topMem K) 1) (List.replicate N 1) = topMem K
    rw [memStep_topMem_one, ih]

theorem rowRun_ones_le (hM : Bounded C M) (hdiag : ∀ i, C.A₁ (topMem K) i i ≤ 1) (N : ℕ)
    {v : Fin d → ℝ} {c : ℝ} (hv : ∀ i : Fin d, v i ≤ c + (d - (i : ℕ) : ℝ) * M) (j : Fin d) :
    rowRun C (topMem K) (List.replicate N 1) v j ≤ c + N + (d - (j : ℕ) : ℝ) * M := by
  induction N generalizing v c with
  | zero => simpa [rowRun] using hv j
  | succ N ih =>
    have h1 := ih (rowStep_one_le hM hdiag one_ne_zero hv) (c := c + 1)
    simp only [List.replicate_succ, Nat.cast_add, Nat.cast_one]
    show rowRun C (memStep K (topMem K) 1) (List.replicate N 1) (rowStep C (topMem K) 1 v) j ≤ _
    rw [memStep_topMem_one]
    linarith

theorem rowRun_ones_ge (N : ℕ) (v : Fin d → ℝ) (i : Fin d) :
    v i + N * C.A₁ (topMem K) i i ≤ rowRun C (topMem K) (List.replicate N 1) v i := by
  induction N generalizing v with
  | zero => simp [rowRun]
  | succ N ih =>
    have h1 := ih (rowStep C (topMem K) 1 v)
    have h2 := le_rowStep_one C (topMem K) one_ne_zero v (le_refl i)
    simp only [List.replicate_succ, Nat.cast_add, Nat.cast_one]
    show _ ≤ rowRun C (memStep K (topMem K) 1) (List.replicate N 1) (rowStep C (topMem K) 1 v) i
    rw [memStep_topMem_one]
    linarith

end paths

/-! ## Memory after a long word -/

/-- The big-endian value of a list of bits, first bit highest. -/
def numOf : List ℕ → ℕ
  | [] => 0
  | e :: t => e * 2 ^ t.length + numOf t

theorem memRun_val (q : Fin (2 ^ K)) (bs : List ℕ) :
    (memRun K q bs : ℕ) = ((q : ℕ) * 2 ^ bs.length + numOf bs) % 2 ^ K := by
  induction bs generalizing q with
  | nil => simp [memRun, numOf, Nat.mod_eq_of_lt q.2]
  | cons e t ih =>
    show (memRun K (memStep K q e) t : ℕ) = _
    rw [ih]
    show ((2 * (q : ℕ) + e) % 2 ^ K * 2 ^ t.length + numOf t) % 2 ^ K = _
    have h : (2 * (q : ℕ) + e) % 2 ^ K * 2 ^ t.length + numOf t ≡
        (2 * (q : ℕ) + e) * 2 ^ t.length + numOf t [MOD 2 ^ K] :=
      ((Nat.mod_modEq _ _).mul_right _).add_right _
    rw [h]
    congr 1
    simp only [List.length_cons, numOf, pow_succ]
    ring

theorem memRun_indep {bs : List ℕ} (hbs : K ≤ bs.length) (q q' : Fin (2 ^ K)) :
    memRun K q bs = memRun K q' bs := by
  apply Fin.ext
  rw [memRun_val, memRun_val]
  obtain ⟨r, hr⟩ := Nat.exists_eq_add_of_le hbs
  rw [hr, pow_add]
  have e1 : (q : ℕ) * (2 ^ K * 2 ^ r) + numOf bs = numOf bs + 2 ^ K * ((q : ℕ) * 2 ^ r) := by
    ring
  have e2 : (q' : ℕ) * (2 ^ K * 2 ^ r) + numOf bs = numOf bs + 2 ^ K * ((q' : ℕ) * 2 ^ r) := by
    ring
  rw [e1, e2, Nat.add_mul_mod_self_left, Nat.add_mul_mod_self_left]

theorem numOf_ones (n : ℕ) : numOf (List.replicate n 1) = 2 ^ n - 1 := by
  induction n with
  | zero => rfl
  | succ n ih =>
    simp only [List.replicate_succ, numOf, List.length_replicate, ih, pow_succ]
    have := Nat.two_pow_pos n
    omega

theorem memRun_ones (q : Fin (2 ^ K)) : memRun K q (List.replicate K 1) = topMem K := by
  apply Fin.ext
  rw [memRun_val, numOf_ones, List.length_replicate]
  show _ = 2 ^ K - 1
  have h := Nat.two_pow_pos K
  rw [add_comm, Nat.add_mul_mod_self_right, Nat.mod_eq_of_lt (by omega)]

/-! ## Binary words of block-structured integers -/

/-- The `p` low-first binary digits of `a`, padding zeroes included. -/
def blockDigits : ℕ → ℕ → List ℕ
  | 0, _ => []
  | p + 1, a => a % 2 :: blockDigits p (a / 2)

theorem length_blockDigits (p a : ℕ) : (blockDigits p a).length = p := by
  induction p generalizing a with
  | zero => rfl
  | succ p ih => simp [blockDigits, ih]

theorem blockDigits_add (p q a b : ℕ) (ha : a < 2 ^ p) :
    blockDigits (p + q) (a + 2 ^ p * b) = blockDigits p a ++ blockDigits q b := by
  induction p generalizing a with
  | zero =>
    have : a = 0 := by simpa using ha
    subst this
    simp [blockDigits]
  | succ p ih =>
    rw [Nat.succ_add]
    have hp : 2 ^ (p + 1) = 2 * 2 ^ p := by ring
    rw [hp] at ha
    have h1 : (a + 2 ^ (p + 1) * b) % 2 = a % 2 := by rw [hp, mul_assoc]; omega
    have h2 : (a + 2 ^ (p + 1) * b) / 2 = a / 2 + 2 ^ p * b := by rw [hp, mul_assoc]; omega
    have h3 : a / 2 < 2 ^ p := by omega
    show (a + 2 ^ (p + 1) * b) % 2 :: blockDigits (p + q) ((a + 2 ^ (p + 1) * b) / 2) =
      a % 2 :: blockDigits p (a / 2) ++ blockDigits q b
    rw [h1, h2, ih (a / 2) h3]
    rfl


theorem blockDigits_mod (p a : ℕ) : blockDigits p (a % 2 ^ p) = blockDigits p a := by
  have h := blockDigits_add p 0 (a % 2 ^ p) (a / 2 ^ p) (Nat.mod_lt _ (Nat.two_pow_pos p))
  rw [Nat.mod_add_div] at h
  simpa [blockDigits] using h.symm

theorem blockDigits_split (p q a : ℕ) :
    blockDigits (p + q) a = blockDigits p a ++ blockDigits q (a / 2 ^ p) := by
  have h := blockDigits_add p q (a % 2 ^ p) (a / 2 ^ p) (Nat.mod_lt _ (Nat.two_pow_pos p))
  rwa [Nat.mod_add_div, blockDigits_mod] at h

theorem blockDigits_zero (p : ℕ) : blockDigits p 0 = List.replicate p 0 := by
  induction p with
  | zero => rfl
  | succ p ih => simp [blockDigits, ih, List.replicate_succ]

theorem blockDigits_ones (p : ℕ) : blockDigits p (2 ^ p - 1) = List.replicate p 1 := by
  induction p with
  | zero => rfl
  | succ p ih =>
    have h := Nat.two_pow_pos p
    have hp : 2 ^ (p + 1) = 2 * 2 ^ p := by ring
    show (2 ^ (p + 1) - 1) % 2 :: blockDigits p ((2 ^ (p + 1) - 1) / 2) = 1 :: List.replicate p 1
    rw [hp]
    have h1 : (2 * 2 ^ p - 1) % 2 = 1 := by omega
    have h2 : (2 * 2 ^ p - 1) / 2 = 2 ^ p - 1 := by omega
    rw [h1, h2, ih]

/-- The canonical word of `a + 2^p b` (`a < 2^p`, `b ≥ 1`) is the padded
block of `a` followed by the word of `b`. -/
theorem digits_add_two_pow_mul (p a b : ℕ) (ha : a < 2 ^ p) (hb : 0 < b) :
    Nat.digits 2 (a + 2 ^ p * b) = blockDigits p a ++ Nat.digits 2 b := by
  induction p generalizing a with
  | zero =>
    have : a = 0 := by simpa using ha
    subst this
    simp [blockDigits]
  | succ p ih =>
    have hp : 2 ^ (p + 1) = 2 * 2 ^ p := by ring
    rw [hp] at ha
    have hn : 0 < a + 2 ^ (p + 1) * b := by positivity
    rw [Nat.digits_def' (by norm_num) hn]
    have h1 : (a + 2 ^ (p + 1) * b) % 2 = a % 2 := by rw [hp, mul_assoc]; omega
    have h2 : (a + 2 ^ (p + 1) * b) / 2 = a / 2 + 2 ^ p * b := by rw [hp, mul_assoc]; omega
    have h3 : a / 2 < 2 ^ p := by omega
    rw [h1, h2, ih (a / 2) h3]
    rfl

theorem digits_two_pow_sub_one (N : ℕ) : Nat.digits 2 (2 ^ N - 1) = List.replicate N 1 := by
  induction N with
  | zero => simp
  | succ N ih =>
    have h := Nat.two_pow_pos N
    have hp : 2 ^ (N + 1) = 2 * 2 ^ N := by ring
    rw [hp, Nat.digits_def' (by norm_num) (by omega)]
    have h1 : (2 * 2 ^ N - 1) % 2 = 1 := by omega
    have h2 : (2 * 2 ^ N - 1) / 2 = 2 ^ N - 1 := by omega
    rw [h1, h2, ih]
    rfl

/-- `t` copies of the `L`-bit block `w` below the integer `Y`. -/
def rep (L w : ℕ) : ℕ → ℕ → ℕ
  | 0, Y => Y
  | t + 1, Y => w + 2 ^ L * rep L w t Y

theorem rep_pos {L w Y : ℕ} (hY : 0 < Y) (t : ℕ) : 0 < rep L w t Y := by
  induction t with
  | zero => exact hY
  | succ t ih =>
    show 0 < w + 2 ^ L * rep L w t Y
    positivity

theorem digits_rep {L w Y : ℕ} (hw : w < 2 ^ L) (hY : 0 < Y) (t : ℕ) :
    Nat.digits 2 (rep L w t Y) =
      (List.replicate t (blockDigits L w)).flatten ++ Nat.digits 2 Y := by
  induction t with
  | zero => simp [rep]
  | succ t ih =>
    show Nat.digits 2 (w + 2 ^ L * rep L w t Y) = _
    rw [digits_add_two_pow_mul L w _ hw (rep_pos hY t), ih, List.replicate_succ,
      List.flatten_cons, List.append_assoc]

theorem nine_mul_rep (L w t Y : ℕ) : 9 * rep L w t Y = rep L (9 * w) t (9 * Y) := by
  induction t with
  | zero => rfl
  | succ t ih =>
    show 9 * (w + 2 ^ L * rep L w t Y) = 9 * w + 2 ^ L * rep L (9 * w) t (9 * Y)
    rw [← ih]
    ring

/-! ## The guarded `110` segment -/

theorem padicValNat_two_le {x k : ℕ} (hx : x ≠ 0) (h : ¬ 2 ^ (k + 1) ∣ x) :
    padicValNat 2 x ≤ k := by
  by_contra hc
  exact h ((padicValNat_dvd_iff_le hx).mpr (Nat.lt_of_not_le hc))

theorem guarded_step [NeZero d] (C : Coeffs K d) {c : ℕ} (hc : 2 ≤ c)
    (H : ∀ n : ℕ, 2 ≤ n → padicValNat 2 (n + 1) ≤ c →
      rankR C (Collatz.collatzT n) ≤ rankR C n) (B : ℕ) :
    rankR C (9 * B + 4) ≤ rankR C (8 * B + 3) := by
  have t1 : Collatz.collatzT (8 * B + 3) = 12 * B + 5 := by
    rw [Collatz.collatzT_of_odd (by omega)]; omega
  have t2 : Collatz.collatzT (12 * B + 5) = 18 * B + 8 := by
    rw [Collatz.collatzT_of_odd (by omega)]; omega
  have t3 : Collatz.collatzT (18 * B + 8) = 9 * B + 4 := by
    rw [Collatz.collatzT_of_even (by omega)]; omega
  have v1 : padicValNat 2 (8 * B + 3 + 1) ≤ c :=
    le_trans (padicValNat_two_le (k := 2) (by omega) (by norm_num; omega)) hc
  have v2 : padicValNat 2 (12 * B + 5 + 1) ≤ c :=
    le_trans (padicValNat_two_le (k := 1) (by omega) (by norm_num; omega)) (by omega)
  have v3 : padicValNat 2 (18 * B + 8 + 1) ≤ c :=
    le_trans (padicValNat_two_le (k := 0) (by omega) (by norm_num; omega)) (by omega)
  have h1 := H _ (by omega) v1
  have h2 := H _ (by omega) v2
  have h3 := H _ (by omega) v3
  rw [t1] at h1
  rw [t2] at h2
  rw [t3] at h3
  linarith

/-- Iterated segments: `R(9^j B - 5) ≤ R(8^j B - 5)` for `B ≥ 1`. -/
theorem guarded_pow [NeZero d] (C : Coeffs K d)
    (H9 : ∀ B : ℕ, rankR C (9 * B + 4) ≤ rankR C (8 * B + 3)) (j : ℕ) :
    ∀ B : ℕ, 1 ≤ B → rankR C (9 ^ j * B - 5) ≤ rankR C (8 ^ j * B - 5) := by
  induction j with
  | zero => intro B _; simp
  | succ j ih =>
    intro B hB
    have hX : 1 ≤ 9 ^ j * B := Nat.one_le_iff_ne_zero.mpr (by positivity)
    have e1 : 9 ^ (j + 1) * B - 5 = 9 * (9 ^ j * B - 1) + 4 := by
      have : 9 ^ (j + 1) * B = 9 * (9 ^ j * B) := by ring
      rw [this]; omega
    have e2 : 8 * (9 ^ j * B - 1) + 3 = 9 ^ j * (8 * B) - 5 := by
      have : 9 ^ j * (8 * B) = 8 * (9 ^ j * B) := by ring
      rw [this]; omega
    have e3 : 8 ^ (j + 1) * B = 8 ^ j * (8 * B) := by ring
    rw [e1, e3]
    have := H9 (9 ^ j * B - 1)
    rw [e2] at this
    exact this.trans (ih (8 * B) (by omega))

/-! ## The word value is at least the binary length -/

theorem rankR_cons [NeZero d] (C : Coeffs K d) {n b : ℕ} {t : List ℕ}
    (h : Nat.digits 2 n = b :: t) :
    rankR C n = evalFrom C ⟨b % 2 ^ K, Nat.mod_lt _ (Nat.two_pow_pos K)⟩
      (if b = 0 then C.u₀ else C.u₁) t := by
  unfold rankR
  rw [h]

theorem length_le_rankR [NeZero d] (C : Coeffs K d) (hu₀ : 1 ≤ C.u₀ 0) (hu₁ : 1 ≤ C.u₁ 0)
    (hh : ∀ q, 0 ≤ C.h q 0) (hA₀ : ∀ q, C.A₀ q 0 0 = 1) (hA₁ : ∀ q, C.A₁ q 0 0 = 1)
    {n : ℕ} (hn : 1 ≤ n) : ((Nat.digits 2 n).length : ℝ) ≤ rankR C n := by
  have hd := Nat.digits_def' (b := 2) (by norm_num) hn
  rw [rankR_cons C hd, evalFrom_eq, hd]
  set q : Fin (2 ^ K) := ⟨n % 2 % 2 ^ K, Nat.mod_lt _ (Nat.two_pow_pos K)⟩
  set u := if n % 2 = 0 then C.u₀ else C.u₁ with hu
  have hu0 : 1 ≤ u 0 := by rw [hu]; split_ifs <;> assumption
  have h1 := le_finish C (memRun K q (Nat.digits 2 (n / 2)))
    (rowRun C q (Nat.digits 2 (n / 2)) u) 0
  have h2 := rowRun_zero_ge hA₀ hA₁ (Nat.digits 2 (n / 2)) q u
  have h3 := hh (memRun K q (Nat.digits 2 (n / 2)))
  simp only [List.length_cons, Nat.cast_add, Nat.cast_one]
  linarith

/-! ## Periodic blocks -/

/-- The memory `0`. -/
def zeroMem (K : ℕ) : Fin (2 ^ K) := ⟨0, Nat.two_pow_pos K⟩

/-- The periodic memory of the `L`-bit block `w`: the memory after
reading it (independent of the start once `L ≥ K`). -/
def blockMem (K L w : ℕ) : Fin (2 ^ K) := memRun K (zeroMem K) (blockDigits L w)

/-- One copy of the block `w` read from its periodic memory. -/
def blockMap (C : Coeffs K d) (L w : ℕ) (v : Fin d → ℝ) : Fin d → ℝ :=
  rowRun C (blockMem K L w) (blockDigits L w) v

/-- The largest entry of a row. -/
def topVal [NeZero d] (v : Fin d → ℝ) : ℝ := Finset.univ.sup' Finset.univ_nonempty v

theorem le_topVal [NeZero d] (v : Fin d → ℝ) (j : Fin d) : v j ≤ topVal v :=
  Finset.le_sup' v (Finset.mem_univ j)

theorem topVal_le [NeZero d] {v : Fin d → ℝ} {c : ℝ} (h : ∀ j, v j ≤ c) : topVal v ≤ c :=
  Finset.sup'_le _ _ fun j _ => h j

theorem memRun_block {L : ℕ} (hKL : K ≤ L) (w : ℕ) (q : Fin (2 ^ K)) :
    memRun K q (blockDigits L w) = blockMem K L w :=
  memRun_indep (by rw [length_blockDigits]; exact hKL) q _

theorem memRun_blocks {L : ℕ} (hKL : K ≤ L) (w t : ℕ) :
    memRun K (blockMem K L w) (List.replicate t (blockDigits L w)).flatten = blockMem K L w := by
  induction t with
  | zero => rfl
  | succ t ih =>
    rw [List.replicate_succ, List.flatten_cons, memRun_append, memRun_block hKL, ih]

theorem rowRun_blocks (C : Coeffs K d) {L : ℕ} (hKL : K ≤ L) (w t : ℕ) (v : Fin d → ℝ) :
    rowRun C (blockMem K L w) (List.replicate t (blockDigits L w)).flatten v =
      (blockMap C L w)^[t] v := by
  induction t generalizing v with
  | zero => rfl
  | succ t ih =>
    rw [List.replicate_succ, List.flatten_cons, rowRun_append, memRun_block hKL, ih,
      Function.iterate_succ_apply]
    rfl

theorem iterate_le_add (C : Coeffs K d) (L w : ℕ) {v v' : Fin d → ℝ} {c : ℝ}
    (h : ∀ i, v i ≤ v' i + c) (t : ℕ) (j : Fin d) :
    (blockMap C L w)^[t] v j ≤ (blockMap C L w)^[t] v' j + c := by
  induction t generalizing v v' with
  | zero => exact h j
  | succ t ih =>
    rw [Function.iterate_succ_apply, Function.iterate_succ_apply]
    exact ih (fun i => rowRun_le_add C _ h i)


/-! ## Rates of periodic blocks on actual segments -/

section segments

variable {C : Coeffs K d} {M : ℝ}

theorem exists_lower [NeZero d] (v : Fin d → ℝ) : ∃ lo : ℝ, ∀ i, lo ≤ v i :=
  ⟨Finset.univ.inf' Finset.univ_nonempty v, fun i => Finset.inf'_le v (Finset.mem_univ i)⟩

theorem value_upper [NeZero d] (hM : Bounded C M) {L : ℕ} (hKL : K ≤ L) (w t : ℕ)
    (q : Fin (2 ^ K)) (u : Fin d → ℝ) (pre suf : List ℕ) :
    evalFrom C q u ((pre ++ blockDigits L w) ++
        ((List.replicate t (blockDigits L w)).flatten ++ suf)) ≤
      topVal ((blockMap C L w)^[t] 0) + topVal (rowRun C q (pre ++ blockDigits L w) u) +
        (suf.length + 1) * M := by
  rw [evalFrom_append, evalFrom_append, memRun_append q pre, memRun_block hKL,
    memRun_blocks hKL, rowRun_blocks C hKL]
  apply evalFrom_le_of_le hM
  intro i
  have h := iterate_le_add C L w (v := rowRun C q (pre ++ blockDigits L w) u) (v' := 0)
    (c := topVal (rowRun C q (pre ++ blockDigits L w) u))
    (fun i => by simpa using le_topVal _ i) t i
  linarith [le_topVal ((blockMap C L w)^[t] 0) i]

theorem value_lower [NeZero d] (hM : Bounded C M) {L : ℕ} (hKL : K ≤ L) (w t : ℕ)
    (q : Fin (2 ^ K)) (u : Fin d → ℝ) (pre suf : List ℕ) {lo : ℝ}
    (hlo : ∀ i, lo ≤ rowRun C q (pre ++ blockDigits L w) u i) :
    topVal ((blockMap C L w)^[t] 0) + lo - (suf.length + 1) * M ≤
      evalFrom C q u ((pre ++ blockDigits L w) ++
        ((List.replicate t (blockDigits L w)).flatten ++ suf)) := by
  rw [evalFrom_append, evalFrom_append, memRun_append q pre, memRun_block hKL,
    memRun_blocks hKL, rowRun_blocks C hKL]
  obtain ⟨j, -, hj⟩ :=
    Finset.exists_mem_eq_sup' Finset.univ_nonempty ((blockMap C L w)^[t] 0)
  have h1 := evalFrom_ge hM (blockMem K L w) suf
    ((blockMap C L w)^[t] (rowRun C q (pre ++ blockDigits L w) u)) j
  have h2 := iterate_le_add C L w (v := 0) (v' := rowRun C q (pre ++ blockDigits L w) u)
    (c := -lo) (fun i => by simp only [Pi.zero_apply]; linarith [hlo i]) t j
  have h3 : topVal ((blockMap C L w)^[t] 0) = (blockMap C L w)^[t] 0 j := hj
  linarith

/-- Weak decrease on the actual guarded segments carrying `t + 1`
copies of a block `w` (input) and of `9w` (output) compares their
block rates up to a constant independent of `t`. -/
theorem segment_compare [NeZero d] (hM : Bounded C M)
    (H9 : ∀ B : ℕ, rankR C (9 * B + 4) ≤ rankR C (8 * B + 3)) {L w : ℕ} (hKL : K ≤ L)
    (hw : 9 * w < 2 ^ L) :
    ∃ c : ℝ, ∀ t : ℕ, topVal ((blockMap C L (9 * w))^[t] 0) ≤
      topVal ((blockMap C L w)^[t] 0) + c := by
  have hw' : w < 2 ^ L := by omega
  obtain ⟨lo, hlo⟩ := exists_lower (rowRun C ⟨1 % 2 ^ K, Nat.mod_lt _ (Nat.two_pow_pos K)⟩
    (blockDigits 6 33 ++ blockDigits L (9 * w)) (if (1 : ℕ) = 0 then C.u₀ else C.u₁))
  refine ⟨topVal (rowRun C ⟨1 % 2 ^ K, Nat.mod_lt _ (Nat.two_pow_pos K)⟩
    (blockDigits 9 29 ++ blockDigits L w) (if (1 : ℕ) = 0 then C.u₀ else C.u₁)) +
      2 * M + 5 * M - lo, fun t => ?_⟩
  have hn : Nat.digits 2 (8 * (7 + 2 ^ 7 * rep L w (t + 1) 1) + 3) =
      1 :: ((blockDigits 9 29 ++ blockDigits L w) ++
        ((List.replicate t (blockDigits L w)).flatten ++ [1])) := by
    have e : 8 * (7 + 2 ^ 7 * rep L w (t + 1) 1) + 3 = 59 + 2 ^ 10 * rep L w (t + 1) 1 := by
      ring
    have d1 : Nat.digits 2 1 = [1] := by norm_num
    rw [e, digits_add_two_pow_mul 10 59 _ (by norm_num) (rep_pos one_pos _),
      digits_rep hw' one_pos, List.replicate_succ, List.flatten_cons, d1,
      show blockDigits 10 59 = 1 :: blockDigits 9 29 from rfl]
    simp only [List.cons_append, List.append_assoc]
  have hm : Nat.digits 2 (9 * (7 + 2 ^ 7 * rep L w (t + 1) 1) + 4) =
      1 :: ((blockDigits 6 33 ++ blockDigits L (9 * w)) ++
        ((List.replicate t (blockDigits L (9 * w))).flatten ++ [1, 0, 0, 1])) := by
    have h9 := nine_mul_rep L w (t + 1) 1
    have e : 9 * (7 + 2 ^ 7 * rep L w (t + 1) 1) + 4 =
        67 + 2 ^ 7 * rep L (9 * w) (t + 1) (9 * 1) := by
      rw [← h9]; ring
    have d9 : Nat.digits 2 (9 * 1) = [1, 0, 0, 1] := by norm_num
    rw [e, digits_add_two_pow_mul 7 67 _ (by norm_num) (rep_pos (by norm_num) _),
      digits_rep hw (by norm_num), List.replicate_succ, List.flatten_cons, d9,
      show blockDigits 7 67 = 1 :: blockDigits 6 33 from rfl]
    simp only [List.cons_append, List.append_assoc]
  have hup := value_upper hM hKL w t ⟨1 % 2 ^ K, Nat.mod_lt _ (Nat.two_pow_pos K)⟩
    (if (1 : ℕ) = 0 then C.u₀ else C.u₁) (blockDigits 9 29) [1]
  have hlow := value_lower hM hKL (9 * w) t ⟨1 % 2 ^ K, Nat.mod_lt _ (Nat.two_pow_pos K)⟩
    (if (1 : ℕ) = 0 then C.u₀ else C.u₁) (blockDigits 6 33) [1, 0, 0, 1] hlo
  rw [← rankR_cons C hn] at hup
  rw [← rankR_cons C hm] at hlow
  have h := H9 (7 + 2 ^ 7 * rep L w (t + 1) 1)
  have l1 : ((([1] : List ℕ).length : ℕ) + 1 : ℝ) = 2 := by norm_num
  have l4 : ((([1, 0, 0, 1] : List ℕ).length : ℕ) + 1 : ℝ) = 5 := by norm_num
  rw [l1] at hup
  rw [l4] at hlow
  linarith

end segments

/-! ## A long actual maximal-depth run needs a one slope above one -/

theorem eight_nine (m : ℕ) : 8 ^ m * (8 + m) ≤ 8 * 9 ^ m := by
  induction m with
  | zero => norm_num
  | succ m ih =>
    have e1 : 8 ^ (m + 1) * (8 + (m + 1)) = 8 * (8 ^ m * (8 + m)) + 8 * 8 ^ m := by ring
    have e2 : 8 * 9 ^ (m + 1) = 9 * (8 * 9 ^ m) := by ring
    have h8 : 8 ^ m * 8 ≤ 8 ^ m * (8 + m) := Nat.mul_le_mul_left _ (by omega)
    rw [e1, e2]
    generalize 8 ^ m * (8 + m) = A at ih h8 ⊢
    generalize 8 * 9 ^ m = B at ih ⊢
    generalize 8 ^ m = X at h8 ⊢
    omega

theorem exists_steep [NeZero d] (C : Coeffs K d) (hu₀ : 1 ≤ C.u₀ 0) (hu₁ : 1 ≤ C.u₁ 0)
    (hh : ∀ q, 0 ≤ C.h q 0) (hA₀ : ∀ q, C.A₀ q 0 0 = 1) (hA₁ : ∀ q, C.A₁ q 0 0 = 1)
    (H9 : ∀ B : ℕ, rankR C (9 * B + 4) ≤ rankR C (8 * B + 3)) :
    ∃ i, 1 < C.A₁ (topMem K) i i := by
  by_contra hcon
  have hdiag : ∀ i, C.A₁ (topMem K) i i ≤ 1 := fun i => not_lt.mp fun h => hcon ⟨i, h⟩
  obtain ⟨M, hM⟩ := exists_bounded C
  obtain ⟨U, hU⟩ : ∃ U : ℝ, ∀ i, (if (1 : ℕ) = 0 then C.u₀ else C.u₁) i ≤ U :=
    ⟨_, le_topVal _⟩
  obtain ⟨N₀, hN₀⟩ := exists_nat_ge (U + (K + 3) * M + d * M)
  obtain ⟨m, hm⟩ : ∃ m : ℕ, m = K + 8 * 2 ^ N₀ + 8 := ⟨_, rfl⟩
  have hK3 : K ≤ 3 * m := by omega
  have hdig : Nat.digits 2 (8 ^ (m + 1) - 5) =
      1 :: (([1, 0] ++ List.replicate K 1) ++ List.replicate (3 * m - K) 1) := by
    have hX : 2 ≤ 2 ^ (3 * m) := by
      calc 2 = 2 ^ 1 := by norm_num
        _ ≤ 2 ^ (3 * m) := Nat.pow_le_pow_right (by norm_num) (by omega)
    have e : 8 ^ (m + 1) - 5 = 3 + 2 ^ 3 * (2 ^ (3 * m) - 1) := by
      have : 8 ^ (m + 1) = 8 * 2 ^ (3 * m) := by rw [pow_succ, pow_mul]; norm_num; ring
      rw [this]; omega
    rw [e, digits_add_two_pow_mul 3 3 _ (by norm_num) (by omega), digits_two_pow_sub_one,
      List.append_assoc, ← List.replicate_add, Nat.add_sub_cancel' hK3]
    rfl
  have hup : rankR C (8 ^ (m + 1) - 5) ≤ U + (K + 2) * M + (3 * m - K : ℕ) + d * M + M := by
    rw [rankR_cons C hdig, evalFrom_eq, memRun_append, rowRun_append, memRun_append _ [1, 0],
      memRun_ones, memRun_topMem_ones]
    set x := rowRun C ⟨1 % 2 ^ K, Nat.mod_lt _ (Nat.two_pow_pos K)⟩
      ([1, 0] ++ List.replicate K 1) (if (1 : ℕ) = 0 then C.u₀ else C.u₁) with hx
    have hl : ((([1, 0] : List ℕ) ++ List.replicate K 1).length : ℝ) = K + 2 := by
      simp only [List.length_append, List.length_cons, List.length_nil,
        List.length_replicate]
      push_cast
      ring
    have h1 : ∀ i, x i ≤ U + (K + 2) * M := by
      intro i
      have := rowRun_le_of_le hM ([1, 0] ++ List.replicate K 1)
        ⟨1 % 2 ^ K, Nat.mod_lt _ (Nat.two_pow_pos K)⟩ hU i
      rw [hl] at this
      exact this
    apply finish_le_of_le hM
    intro j
    have h2 := rowRun_ones_le hM hdiag (3 * m - K) (v := x) (c := U + (K + 2) * M)
      (fun i => by
        have hi : ((i : ℕ) : ℝ) ≤ d := by exact_mod_cast i.2.le
        have : 0 ≤ (d - (i : ℕ) : ℝ) * M := mul_nonneg (by linarith) hM.1
        linarith [h1 i]) j
    have h3 : 0 ≤ ((j : ℕ) : ℝ) * M := mul_nonneg (Nat.cast_nonneg _) hM.1
    have h4 : (d - (j : ℕ) : ℝ) * M = d * M - (j : ℕ) * M := by ring
    linarith
  have hlow := length_le_rankR C hu₀ hu₁ hh hA₀ hA₁ (n := 9 ^ (m + 1) - 5)
    (by have : 81 ≤ 9 ^ (m + 1) := by
          calc 81 = 9 ^ 2 := by norm_num
            _ ≤ 9 ^ (m + 1) := Nat.pow_le_pow_right (by norm_num) (by omega)
        omega)
  have hmac := guarded_pow C H9 (m + 1) 1 le_rfl
  simp only [mul_one] at hmac
  have hlen : (Nat.digits 2 (9 ^ (m + 1) - 5)).length ≤ N₀ + 3 * m := by
    have : ((Nat.digits 2 (9 ^ (m + 1) - 5)).length : ℝ) ≤ ((N₀ + (3 * m - K) : ℕ) : ℝ) := by
      push_cast
      linarith
    have := Nat.cast_le.mp this
    omega
  have hlt := Nat.lt_base_pow_length_digits (b := 2) (m := 9 ^ (m + 1) - 5) (by norm_num)
  have hpow : 2 ^ (Nat.digits 2 (9 ^ (m + 1) - 5)).length ≤ 2 ^ N₀ * 8 ^ m := by
    calc 2 ^ (Nat.digits 2 (9 ^ (m + 1) - 5)).length ≤ 2 ^ (N₀ + 3 * m) :=
          Nat.pow_le_pow_right (by norm_num) hlen
      _ = 2 ^ N₀ * 8 ^ m := by rw [pow_add, pow_mul]; norm_num
  have hb := eight_nine m
  have h9 : 9 ^ (m + 1) = 9 * 9 ^ m := by ring
  rw [h9] at hlt hpow
  have hX : 1 ≤ 8 ^ m := Nat.one_le_pow _ _ (by norm_num)
  have hmul : 8 ^ m * (8 * 2 ^ N₀ + 8) ≤ 8 ^ m * m := Nat.mul_le_mul_left _ (by omega)
  have hlt' : 9 * 9 ^ m < 2 ^ N₀ * 8 ^ m + 5 := by omega
  nlinarith [hb, hmul, hlt', hX]


/-! ## Powers of nine provide arbitrarily long profitable one-runs -/

theorem nine_pow_two_pow (j : ℕ) :
    ∃ u : ℤ, (9 : ℤ) ^ 2 ^ j = 1 + 2 ^ (j + 3) + 2 ^ (j + 4) * u := by
  induction j with
  | zero => exact ⟨0, by norm_num⟩
  | succ j ih =>
    obtain ⟨u, hu⟩ := ih
    refine ⟨u + 2 ^ (j + 1) * (1 + 2 * u) ^ 2, ?_⟩
    rw [pow_succ, pow_mul, hu]
    ring

/-- The powers of nine fill the residues `≡ 1 (mod 8)` modulo `2^(j+3)`. -/
theorem nine_pow_hits (j : ℕ) (r : ℤ) (hr : r % 8 = 1) :
    ∃ a : ℕ, (2 : ℤ) ^ (j + 3) ∣ r - 9 ^ a := by
  induction j with
  | zero => exact ⟨0, by norm_num; omega⟩
  | succ j ih =>
    obtain ⟨a, s, hs⟩ := ih
    rcases Int.even_or_odd s with ⟨t, ht⟩ | ⟨t, ht⟩
    · exact ⟨a, t, by rw [hs, ht]; ring⟩
    · obtain ⟨u, hu⟩ := nine_pow_two_pow j
      obtain ⟨y, hy⟩ : Odd ((9 : ℤ) ^ a) := Odd.pow ⟨4, by norm_num⟩
      refine ⟨a + 2 ^ j, t - u - y - 2 * y * u, ?_⟩
      rw [pow_add]
      linear_combination hs + 2 ^ (j + 3) * ht - 2 ^ (j + 3) * (1 + 2 * u) * hy - 9 ^ a * hu

/-- The low `K + N + 4` bits of `2^(K+N+4) - 7`: one, two zeroes, then
`K + N + 1` ones. -/
theorem blockDigits_pattern (K N : ℕ) :
    blockDigits (K + N + 4) (2 ^ (K + N + 4) - 7) =
      [1, 0, 0] ++ List.replicate K 1 ++ List.replicate N 1 ++ [1] := by
  have hX := Nat.two_pow_pos (K + N + 1)
  have e1 : 2 ^ (K + N + 4) - 7 = 1 + 2 ^ 1 * (0 + 2 ^ 2 * (2 ^ (K + N + 1) - 1)) := by
    have : 2 ^ (K + N + 4) = 8 * 2 ^ (K + N + 1) := by ring
    rw [this]
    norm_num
    omega
  have e2 : K + N + 4 = 1 + (2 + (K + N + 1)) := by omega
  rw [e1, e2, blockDigits_add 1 _ 1 _ (by norm_num), blockDigits_add 2 _ 0 _ (by norm_num),
    blockDigits_ones, List.replicate_add, List.replicate_add]
  simp [blockDigits]

/-! ## The per-block bounds -/

section blocks

variable {C : Coeffs K d} {M : ℝ}

theorem rowRun_singleton (C : Coeffs K d) (q : Fin (2 ^ K)) (e : ℕ) (v : Fin d → ℝ) :
    rowRun C q [e] v = rowStep C q e v := rfl

/-- (8): every entry of the cyclic product of the block `1` is at most
`L + (d + 1) M` above the incoming row. -/
theorem block_one_le [NeZero d] (hM : Bounded C M) (hdiag : ∀ q i, C.A₀ q i i ≤ 1) {L : ℕ}
    (hL : 1 ≤ L) {v : Fin d → ℝ} {c : ℝ} (hv : ∀ i, v i ≤ c) (j : Fin d) :
    blockMap C L 1 v j ≤ c + L + (d + 1) * M := by
  obtain ⟨L', rfl⟩ : ∃ L', L = L' + 1 := ⟨L - 1, by omega⟩
  have hb : blockDigits (L' + 1) 1 = [1] ++ List.replicate L' 0 := by
    show 1 % 2 :: blockDigits L' (1 / 2) = _
    rw [show (1 : ℕ) / 2 = 0 from rfl, blockDigits_zero]
    rfl
  unfold blockMap
  rw [hb, rowRun_append, rowRun_singleton]
  have h1 := rowStep_le_of_le hM (blockMem K (L' + 1) 1) 1 hv
  have h2 := rowRun_zeros_le hM hdiag L' (memRun K (blockMem K (L' + 1) 1) [1])
    (v := rowStep C (blockMem K (L' + 1) 1) 1 v) (c := c + M)
    (fun i => by
      have := mul_nonneg (Nat.cast_nonneg (i : ℕ)) hM.1
      linarith [h1 i]) j
  have hj : ((j : ℕ) : ℝ) ≤ d := by exact_mod_cast j.2.le
  have h3 : ((j : ℕ) : ℝ) * M ≤ d * M := mul_le_mul_of_nonneg_right hj hM.1
  push_cast
  linarith

theorem rowRun_steep_ge [NeZero d] (hM : Bounded C M) (hA₀ : ∀ q, C.A₀ q 0 0 = 1)
    (hA₁ : ∀ q, C.A₁ q 0 0 = 1) (q : Fin (2 ^ K)) (i : Fin d) (N : ℕ) (rest : List ℕ)
    (v : Fin d → ℝ) :
    v 0 + ((K + N + 4 + rest.length : ℕ) : ℝ) + N * (C.A₁ (topMem K) i i - 1) -
        (K + 2) * (M + 1) ≤
      rowRun C q ([1, 0, 0] ++ List.replicate K 1 ++ List.replicate N 1 ++ [1] ++ rest) v 0 := by
  have e : [1, 0, 0] ++ List.replicate K 1 ++ List.replicate N 1 ++ [1] ++ rest =
      [1, 0] ++ ([0] ++ (List.replicate K 1 ++ (List.replicate N 1 ++ ([1] ++ rest)))) := by
    simp only [List.append_assoc, List.cons_append, List.nil_append]
  rw [e, rowRun_append, rowRun_append, rowRun_append, rowRun_append, rowRun_append,
    memRun_ones, memRun_topMem_ones, rowRun_singleton, rowRun_singleton]
  have h0i : (0 : Fin d) ≤ i := by rw [Fin.le_def]; simp
  set s1 := rowRun C q [1, 0] v with hs1
  set s2 := rowStep C (memRun K q [1, 0]) 0 s1 with hs2
  set s3 := rowRun C (memRun K (memRun K q [1, 0]) [0]) (List.replicate K 1) s2 with hs3
  set s4 := rowRun C (topMem K) (List.replicate N 1) s3 with hs4
  set s5 := rowStep C (topMem K) 1 s4 with hs5
  have h1 := rowRun_zero_ge hA₀ hA₁ [1, 0] q v
  have h2 := le_rowStep_zero C (memRun K q [1, 0]) s1 h0i
  have h3 := rowRun_ge_diag hM (List.replicate K 1) (memRun K (memRun K q [1, 0]) [0]) s2 i
  have h4 := rowRun_ones_ge (C := C) N s3 i
  have h5 := le_rowStep_one C (topMem K) one_ne_zero s4 h0i
  have h6 := rowRun_zero_ge hA₀ hA₁ rest (memRun K (topMem K) [1]) s5
  have b2 := (abs_le.mp (hM.2.1 (memRun K q [1, 0]) 0 i)).1
  have b5 := (abs_le.mp (hM.2.2.1 (topMem K) i 0)).1
  simp only [List.length_cons, List.length_nil, List.length_replicate] at h1 h3
  push_cast at h1 h3 ⊢
  nlinarith [hM.1]

theorem block_steep_ge [NeZero d] (hM : Bounded C M) (hA₀ : ∀ q, C.A₀ q 0 0 = 1)
    (hA₁ : ∀ q, C.A₁ q 0 0 = 1) {N a : ℕ} (i : Fin d)
    (hmod : 9 ^ a % 2 ^ (K + N + 4) = 2 ^ (K + N + 4) - 7) (v : Fin d → ℝ) :
    v 0 + ((K + N + 4 + 9 ^ a : ℕ) : ℝ) + N * (C.A₁ (topMem K) i i - 1) - (K + 2) * (M + 1) ≤
      blockMap C (K + N + 4 + 9 ^ a) (9 ^ a) v 0 := by
  unfold blockMap
  rw [blockDigits_split (K + N + 4) (9 ^ a) (9 ^ a), ← blockDigits_mod (K + N + 4) (9 ^ a),
    hmod, blockDigits_pattern]
  have := rowRun_steep_ge hM hA₀ hA₁ (blockMem K (K + N + 4 + 9 ^ a) (9 ^ a)) i N
    (blockDigits (9 ^ a) (9 ^ a / 2 ^ (K + N + 4))) v
  rwa [length_blockDigits] at this

end blocks

/-! ## The contradiction -/

theorem no_rank [NeZero d] (C : Coeffs K d) (hu₀ : 1 ≤ C.u₀ 0) (hu₁ : 1 ≤ C.u₁ 0)
    (hh : ∀ q, 0 ≤ C.h q 0) (hA₀ : ∀ q, C.A₀ q 0 0 = 1) (hA₁ : ∀ q, C.A₁ q 0 0 = 1)
    (hdiag : ∀ q i, C.A₀ q i i ≤ 1)
    (H9 : ∀ B : ℕ, rankR C (9 * B + 4) ≤ rankR C (8 * B + 3)) : False := by
  obtain ⟨i, hi⟩ := exists_steep C hu₀ hu₁ hh hA₀ hA₁ H9
  obtain ⟨M, hM⟩ := exists_bounded C
  have hγ : 0 < C.A₁ (topMem K) i i - 1 := by linarith
  obtain ⟨N, hN⟩ :=
    exists_nat_gt (((d + 1) * M + (K + 2) * (M + 1)) / (C.A₁ (topMem K) i i - 1))
  have hNγ : (d + 1) * M + (K + 2) * (M + 1) < N * (C.A₁ (topMem K) i i - 1) := by
    rwa [div_lt_iff₀ hγ] at hN
  have h8 : 2 ^ (K + N + 4) = 8 * 2 ^ (K + N + 1) := by ring
  have hX := Nat.two_pow_pos (K + N + 1)
  have hr : ((2 ^ (K + N + 4) - 7 : ℕ) : ℤ) % 8 = 1 := by
    have : (2 ^ (K + N + 4) - 7) % 8 = 1 := by rw [h8]; omega
    exact_mod_cast this
  obtain ⟨a, ha⟩ := nine_pow_hits (K + N + 1) _ hr
  have hmod : 9 ^ a % 2 ^ (K + N + 4) = 2 ^ (K + N + 4) - 7 := by
    have hme : 9 ^ a ≡ 2 ^ (K + N + 4) - 7 [MOD 2 ^ (K + N + 4)] := by
      rw [Nat.modEq_iff_dvd]
      have e : K + N + 1 + 3 = K + N + 4 := by ring
      rw [e] at ha
      exact_mod_cast ha
    unfold Nat.ModEq at hme
    rw [hme, Nat.mod_eq_of_lt (by omega)]
  obtain ⟨L, hL⟩ : ∃ L : ℕ, L = K + N + 4 + 9 ^ a := ⟨_, rfl⟩
  have h9a := Nat.zero_le (9 ^ a)
  have hKL : K ≤ L := by omega
  have hpow : 9 ^ a < 2 ^ L :=
    lt_of_lt_of_le (Nat.lt_two_pow_self (n := 9 ^ a)) (Nat.pow_le_pow_right (by norm_num) (by omega))
  have chain : ∀ j, j ≤ a → ∃ c : ℝ, ∀ t : ℕ,
      topVal ((blockMap C L (9 ^ j))^[t] 0) ≤ topVal ((blockMap C L 1)^[t] 0) + c := by
    intro j
    induction j with
    | zero => intro _; exact ⟨0, fun t => by simp⟩
    | succ j ih =>
      intro hj
      obtain ⟨c₁, hc₁⟩ := ih (by omega)
      have hw : 9 * 9 ^ j < 2 ^ L := by
        have : 9 * 9 ^ j ≤ 9 ^ a := by
          rw [← pow_succ']
          exact Nat.pow_le_pow_right (by norm_num) hj
        omega
      obtain ⟨c₂, hc₂⟩ := segment_compare hM H9 hKL hw
      refine ⟨c₂ + c₁, fun t => ?_⟩
      rw [pow_succ']
      linarith [hc₁ t, hc₂ t]
  obtain ⟨c, hc⟩ := chain a le_rfl
  have hup : ∀ t : ℕ, ∀ j, (blockMap C L 1)^[t] 0 j ≤ t * (L + (d + 1) * M) := by
    intro t
    induction t with
    | zero => intro j; simp
    | succ t ih =>
      intro j
      rw [Function.iterate_succ_apply']
      have := block_one_le hM hdiag (L := L) (by omega) ih j
      push_cast
      linarith
  have hlow : ∀ t : ℕ, t * (L + N * (C.A₁ (topMem K) i i - 1) - (K + 2) * (M + 1)) ≤
      (blockMap C L (9 ^ a))^[t] 0 0 := by
    intro t
    induction t with
    | zero => simp
    | succ t ih =>
      rw [Function.iterate_succ_apply']
      have := block_steep_ge hM hA₀ hA₁ i hmod ((blockMap C L (9 ^ a))^[t] 0)
      rw [← hL] at this
      push_cast
      linarith
  have hδ : 0 < N * (C.A₁ (topMem K) i i - 1) - (K + 2) * (M + 1) - (d + 1) * M := by
    linarith
  obtain ⟨t, ht⟩ :=
    exists_nat_gt (c / (N * (C.A₁ (topMem K) i i - 1) - (K + 2) * (M + 1) - (d + 1) * M))
  have ht' : c < t * (N * (C.A₁ (topMem K) i i - 1) - (K + 2) * (M + 1) - (d + 1) * M) := by
    rw [div_lt_iff₀ hδ] at ht
    linarith
  have h1 := hlow t
  have h2 := hc t
  have h3 := topVal_le (hup t)
  have h4 := le_topVal ((blockMap C L (9 ^ a))^[t] 0) 0
  nlinarith

theorem claim : statement := by
  intro K d _ _hK C hu₀ hu₁ hh hA₀ hA₁ hdiag
  exact ⟨fun n hn => length_le_rankR C hu₀ hu₁ hh hA₀ hA₁ hn,
    fun c hc H => no_rank C hu₀ hu₁ hh hA₀ hA₁ hdiag (guarded_step C hc H)⟩

end Collatz.L963
