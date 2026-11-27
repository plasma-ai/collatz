/-
Collatz/ModelsComputation/L5356_PositiveDiagonalTriangularRealObstruction/Proof.lean -- proof of claim L5356.

Wiki claim: wiki/theory/models_computation/non_well_founded_loop_exclusion/L5356_positive_diagonal_triangular_real_obstruction
(see Statement.lean for the statement transcription; the card's
_proof.md page carries the prose proof this module renders).

Proof route:

* Basics: `state_two_mul_add`, the low-digit product `lowMat`
  (`state_pow_mul_add`), positivity of the transient coordinates
  (`state_nonneg_pos`), `potential_const_of_rows` and
  `rows_of_potential` (constant potential iff vanishing first rows).
* Section 2 (`caseA`): an observable diagonal above one contradicts
  weak descent along `2^m Q - 1 ↦ 3^m Q - 1` with a prescribed image
  suffix (`Obs`, `row_bound`, `collatzT_iter_allOdd`).
* Section 3 (`caseContracting`): with contracting observable diagonals
  the potential converges uniformly to a constant (`osc_bound`,
  `exists_two_zpow_div_three_pow`, `potential_le_cross`), and the
  defect rows and prescribed-suffix segments (`suffix_segment`) force
  the first rows to vanish. `statement_of_criticalExcluded` reduces the
  claim to the critical case, an observable transient diagonal equal
  to one (`CriticalExcluded`).
* Section 5, deterministic part: strictly increasing chains and their
  critical counts (`Ch`, `kap`, `pow_entry_bound`), the first row of
  `A^N` for `A = (M₀ + M₁)/2` grows like `(N+1)^q` with limits `λ_j`
  (`row_asymp`, `row_common`), word products (`wprod`, `Ex_wprod`),
  bridges and first-order cells (`Hyp.bridge_tail`,
  `Hyp.first_order_cell`), and the assembly (`Hyp.assembly`): a word
  whose cells have good window statistics has potential
  `e_0 A^N wprod(x) v` up to a small multiple of `(N+1)^q`.
* Trimming: the unobservable coordinates are removed without changing
  the first row (`trim`, `wprod_trim_row`, `hyp_trim`), and
  `criticalExcluded_of_core` reduces the critical case to `CoreContra`.
* The leading functional `φ(u) = Σ λ_j u_j` is `A`-invariant
  (`lam_invariant`, `Ex_phiL`); its infimum `H_*` over the states of
  numerals is positive (`exists_Hstar`), and some extension of a nearly
  minimal prefix keeps `φ` (`exists_ext_le`). This replaces the prose's
  rotation argument: every image prefix has `φ ≥ H_*`.
* Good cells: Chebyshev for window sums of uniform cells
  (`Ex_bad_pair`, `Hyp.bad_frac`), and a cell with few bad chunks is
  good (`dev_chunks`, `Hyp.good_of_chunks`).
* Section 4 through claim L5354: the residue of `15/16`-biased parity
  words has nearly uniform chunks (`chunk_mean'`, from L5342's
  `chunk_mean`), so by Markov its cells are good, and by Chebyshev it
  has at least `7m/8` odd steps (`odd_tail`, `Hyp.exists_good_sigma`).
  The image's low block is an exact affine permutation
  (`sum_affine_ind`) and its middle block is uniform up to a factor six
  (`fiber_card_le`, `sum_div_mod_ind`), so some uniform block makes
  every cell good (`exists_good_U`).
* The pair (`coreContra`): the source `R + 2^m (P₀ 2^K + U)` maps to
  `c + 3^o (P₀ 2^K + U)` (L5342's `resid_spec`); the assembly gives
  potentials at most `(H_* + 9δ/16)(N+1)^q` and at least
  `(H_* - 5δ/16)(N'+1)^q` with `16 (N'+1) ≥ 17 (N+1)`, contradicting
  weak descent (`final_ineq`).
-/
import Mathlib
import Collatz.ModelsComputation.L5356_PositiveDiagonalTriangularRealObstruction.Statement
import Collatz.ModelsComputation.L5354_BiasedParityBlockMixing.Proof
import Collatz.ModelsComputation.L5342_SparseRealMinPlusObstruction.Proof

namespace Collatz.L5356

open Matrix Finset

variable {d : ℕ} {M₀ M₁ : Matrix (Fin (d + 1)) (Fin (d + 1)) ℝ} {a : Fin (d + 1) → ℝ}

/-- The digit matrix of the parity of `b`. -/
def dig (M₀ M₁ : Matrix (Fin (d + 1)) (Fin (d + 1)) ℝ) (b : ℕ) :
    Matrix (Fin (d + 1)) (Fin (d + 1)) ℝ :=
  if b % 2 = 1 then M₁ else M₀

theorem state_one : state M₀ M₁ a 1 = a := by
  rw [state]

theorem state_two_mul_add (k b : ℕ) (hk : 1 ≤ k) :
    state M₀ M₁ a (2 * k + b % 2) = dig M₀ M₁ b *ᵥ state M₀ M₁ a k := by
  obtain ⟨n, hn⟩ : ∃ n, 2 * k + b % 2 = n + 2 := ⟨2 * k + b % 2 - 2, by omega⟩
  rw [hn, state]
  have h1 : (n + 2) / 2 = k := by omega
  have h2 : (n + 2) % 2 = b % 2 := by omega
  rw [h1, h2, dig]

/-- The product of the digit matrices of the low `m` binary digits of
`R`, least significant digit leftmost. -/
def lowMat (M₀ M₁ : Matrix (Fin (d + 1)) (Fin (d + 1)) ℝ) : ℕ → ℕ →
    Matrix (Fin (d + 1)) (Fin (d + 1)) ℝ
  | 0, _ => 1
  | m + 1, R => lowMat M₀ M₁ m R * dig M₀ M₁ (R / 2 ^ m)

theorem lowMat_mod (m R : ℕ) : lowMat M₀ M₁ m (R % 2 ^ m) = lowMat M₀ M₁ m R := by
  induction m generalizing R with
  | zero => rfl
  | succ m ih =>
    simp only [lowMat]
    have h1 : R % 2 ^ (m + 1) % 2 ^ m = R % 2 ^ m := by
      rw [pow_succ, Nat.mod_mul_right_mod]
    have h2 : R % 2 ^ (m + 1) / 2 ^ m % 2 = R / 2 ^ m % 2 := by
      rw [pow_succ, Nat.mod_mul_right_div_self]; exact Nat.mod_mod _ _
    rw [← ih (R % 2 ^ (m + 1)), h1, ih R]
    simp only [dig, h2]

theorem state_pow_mul_add (m Q R : ℕ) (hQ : 1 ≤ Q) (hR : R < 2 ^ m) :
    state M₀ M₁ a (2 ^ m * Q + R) = lowMat M₀ M₁ m R *ᵥ state M₀ M₁ a Q := by
  induction m generalizing Q R with
  | zero =>
    have : R = 0 := by simpa using hR
    subst this; simp [lowMat]
  | succ m ih =>
    have hb : R / 2 ^ m < 2 := by
      rw [Nat.div_lt_iff_lt_mul (by positivity)]; rw [pow_succ] at hR; linarith
    have e : 2 ^ (m + 1) * Q + R = 2 ^ m * (2 * Q + (R / 2 ^ m) % 2) + R % 2 ^ m := by
      rw [Nat.mod_eq_of_lt hb]
      have := Nat.div_add_mod R (2 ^ m)
      rw [pow_succ]; nlinarith
    rw [e, ih _ _ (by omega) (Nat.mod_lt _ (by positivity)), lowMat_mod,
      state_two_mul_add _ _ hQ, mulVec_mulVec]
    rfl

section Family

variable (hF : IsFamily M₀ M₁ a)
include hF

theorem dig_nonneg (b : ℕ) (i j : Fin (d + 1)) : 0 ≤ dig M₀ M₁ b i j := by
  unfold dig; split_ifs
  · exact hF.2.1 i j
  · exact hF.1 i j

theorem dig_lower (b : ℕ) (i j : Fin (d + 1)) (h : j < i) : dig M₀ M₁ b i j = 0 := by
  unfold dig; split_ifs
  · exact hF.2.2.2.1 i j h
  · exact hF.2.2.1 i j h

theorem dig_diag (b : ℕ) (i : Fin (d + 1)) : dig M₀ M₁ b i i = M₀ i i := by
  unfold dig; split_ifs
  · exact (hF.2.2.2.2.1 i).symm
  · rfl

theorem diag_pos (j : Fin (d + 1)) : 0 < M₀ j j := by
  by_cases hj : j = 0
  · subst hj; rw [hF.2.2.2.2.2.1]; norm_num
  · exact hF.2.2.2.2.2.2.1 j hj

theorem a_nonneg (i : Fin (d + 1)) : 0 ≤ a i := by
  by_cases hi : i = 0
  · subst hi; exact hF.2.2.2.2.2.2.2.1
  · exact (hF.2.2.2.2.2.2.2.2 i hi).le

/-- A nonnegative-matrix step keeps nonnegativity, and the diagonal
term is a lower bound for each coordinate. -/
theorem dig_mulVec_ge (b : ℕ) (v : Fin (d + 1) → ℝ) (hv : ∀ i, 0 ≤ v i)
    (j : Fin (d + 1)) : M₀ j j * v j ≤ (dig M₀ M₁ b *ᵥ v) j := by
  rw [mulVec, dotProduct, ← dig_diag hF b j]
  exact Finset.single_le_sum (f := fun i => dig M₀ M₁ b j i * v i)
    (fun i _ => mul_nonneg (dig_nonneg hF b j i) (hv i)) (Finset.mem_univ j)

theorem state_nonneg_pos (n : ℕ) :
    (∀ i, 0 ≤ state M₀ M₁ a n i) ∧ (∀ j, j ≠ 0 → 0 < state M₀ M₁ a n j) := by
  induction n using Nat.strong_induction_on with
  | _ n ih =>
    rcases n with _ | _ | n
    · rw [state]; exact ⟨a_nonneg hF, hF.2.2.2.2.2.2.2.2⟩
    · rw [state]; exact ⟨a_nonneg hF, hF.2.2.2.2.2.2.2.2⟩
    · have hk : 1 ≤ (n + 2) / 2 := by omega
      have e : n + 2 = 2 * ((n + 2) / 2) + (n + 2) % 2 % 2 := by omega
      rw [e, state_two_mul_add _ _ hk]
      obtain ⟨h1, h2⟩ := ih ((n + 2) / 2) (by omega)
      refine ⟨fun i => le_trans (mul_nonneg (diag_pos hF i).le (h1 i))
        (dig_mulVec_ge hF _ _ h1 i), fun j hj => lt_of_lt_of_le
        (mul_pos (diag_pos hF j) (h2 j hj)) (dig_mulVec_ge hF _ _ h1 j)⟩

end Family

/-- Iterated weak descent along a segment staying at least 2. -/
theorem descent_iter
    (hD : ∀ n, 2 ≤ n → potential M₀ M₁ a (collatzT n) ≤ potential M₀ M₁ a n)
    (x m : ℕ) (hx : ∀ i, i < m → 2 ≤ collatzT^[i] x) :
    potential M₀ M₁ a (collatzT^[m] x) ≤ potential M₀ M₁ a x := by
  induction m with
  | zero => simp
  | succ m ih =>
    rw [Function.iterate_succ_apply']
    exact le_trans (hD _ (hx m (by omega))) (ih fun i hi => hx i (by omega))

/-- The all-odd segment `2^m Q - 1 ↦ 3^m Q - 1`. -/
theorem collatzT_iter_allOdd (m Q : ℕ) (hQ : 1 ≤ Q) (i : ℕ) (hi : i ≤ m) :
    collatzT^[i] (2 ^ m * Q - 1) = 3 ^ i * 2 ^ (m - i) * Q - 1 := by
  induction i with
  | zero => simp
  | succ i ih =>
    rw [Function.iterate_succ_apply', ih (by omega)]
    obtain ⟨k, hk⟩ : ∃ k, m - i = k + 1 := ⟨m - i - 1, by omega⟩
    have hpos : 1 ≤ 3 ^ i * 2 ^ k * Q := by
      have := Nat.one_le_two_pow (n := k); have := Nat.one_le_pow i 3 (by norm_num)
      exact Nat.one_le_iff_ne_zero.mpr (by positivity)
    have e1 : 3 ^ i * 2 ^ (m - i) * Q - 1 = 2 * (3 ^ i * 2 ^ k * Q) - 1 := by
      rw [hk, pow_succ]; ring_nf
    have e2 : 3 ^ (i + 1) * 2 ^ (m - (i + 1)) * Q - 1 = 3 * (3 ^ i * 2 ^ k * Q) - 1 := by
      rw [show m - (i + 1) = k by omega, pow_succ]; ring_nf
    rw [e1, e2, collatzT_of_odd (by omega)]
    omega

/-- With vanishing first rows the potential is constant. -/
theorem potential_const_of_rows (hF : IsFamily M₀ M₁ a)
    (hrow : ∀ j, j ≠ 0 → M₀ 0 j = 0 ∧ M₁ 0 j = 0) (n : ℕ) (hn : 1 ≤ n) :
    potential M₀ M₁ a n = potential M₀ M₁ a 1 := by
  induction n using Nat.strong_induction_on with
  | _ n ih =>
    rcases n with _ | _ | n
    · omega
    · rfl
    · have hk : 1 ≤ (n + 2) / 2 := by omega
      have e : n + 2 = 2 * ((n + 2) / 2) + (n + 2) % 2 % 2 := by omega
      rw [← ih ((n + 2) / 2) (by omega) hk, e]
      unfold potential
      rw [state_two_mul_add _ _ hk, mulVec, dotProduct, Fin.sum_univ_succ]
      have hz : ∀ i : Fin d, dig M₀ M₁ ((n + 2) % 2) 0 i.succ = 0 := by
        intro i; unfold dig; split_ifs
        · exact (hrow _ (Fin.succ_ne_zero i)).2
        · exact (hrow _ (Fin.succ_ne_zero i)).1
      simp only [hz, zero_mul, Finset.sum_const_zero, add_zero]
      rw [dig_diag hF, hF.2.2.2.2.2.1, one_mul,
        show (2 * ((n + 2) / 2) + (n + 2) % 2 % 2) / 2 = (n + 2) / 2 by omega]

/-- Constant potential at `1, 2, 3` forces vanishing first rows. -/
theorem rows_of_potential (hF : IsFamily M₀ M₁ a)
    (h2 : potential M₀ M₁ a 2 = potential M₀ M₁ a 1)
    (h3 : potential M₀ M₁ a 3 = potential M₀ M₁ a 1) :
    ∀ j, j ≠ 0 → M₀ 0 j = 0 ∧ M₁ 0 j = 0 := by
  have key : ∀ b : ℕ, potential M₀ M₁ a (2 * 1 + b % 2) = potential M₀ M₁ a 1 →
      ∀ j, j ≠ 0 → dig M₀ M₁ b 0 j = 0 := by
    intro b hb j hj
    unfold potential at hb
    rw [state_two_mul_add _ _ le_rfl, state_one, mulVec, dotProduct,
      ← Finset.add_sum_erase _ _ (Finset.mem_univ 0), dig_diag hF,
      hF.2.2.2.2.2.1, one_mul, add_eq_left] at hb
    have hnn : ∀ i ∈ Finset.univ.erase (0 : Fin (d + 1)), 0 ≤ dig M₀ M₁ b 0 i * a i :=
      fun i _ => mul_nonneg (dig_nonneg hF b 0 i) (a_nonneg hF i)
    have := (Finset.sum_eq_zero_iff_of_nonneg hnn).1 hb j (by simp [hj])
    rcases mul_eq_zero.1 this with h | h
    · exact h
    · exact absurd h (hF.2.2.2.2.2.2.2.2 j hj).ne'
  intro j hj
  refine ⟨?_, ?_⟩
  · have := key 0 (by simpa using h2) j hj; simpa [dig] using this
  · have := key 1 (by simpa using h3) j hj; simpa [dig] using this

/-! ## Observable coordinates and growth bounds -/

/-- A coordinate is observable when some low-digit product has a
positive entry from the first coordinate to it. -/
def Obs (M₀ M₁ : Matrix (Fin (d + 1)) (Fin (d + 1)) ℝ) (j : Fin (d + 1)) : Prop :=
  ∃ m R, 0 < lowMat M₀ M₁ m R 0 j

theorem log_decomp (n : ℕ) (hn : 1 ≤ n) :
    n = 2 ^ Nat.log 2 n * 1 + (n - 2 ^ Nat.log 2 n) ∧ n - 2 ^ Nat.log 2 n < 2 ^ Nat.log 2 n := by
  have h1 := Nat.pow_log_le_self 2 (by omega : n ≠ 0)
  have h2 := Nat.lt_pow_succ_log_self (b := 2) (by norm_num) n
  rw [pow_succ] at h2
  omega

section Growth

variable (hF : IsFamily M₀ M₁ a)
include hF

theorem lowMat_nonneg (m R : ℕ) (i j : Fin (d + 1)) : 0 ≤ lowMat M₀ M₁ m R i j := by
  induction m generalizing i j with
  | zero =>
    simp only [lowMat, Matrix.one_apply]; split_ifs <;> norm_num
  | succ m ih =>
    simp only [lowMat, Matrix.mul_apply]
    exact Finset.sum_nonneg fun k _ => mul_nonneg (ih _ _) (dig_nonneg hF _ _ _)

theorem lowMat_lower (m R : ℕ) (i j : Fin (d + 1)) (h : j < i) :
    lowMat M₀ M₁ m R i j = 0 := by
  induction m generalizing i j with
  | zero => simp only [lowMat]; exact Matrix.one_apply_ne (ne_of_gt h)
  | succ m ih =>
    simp only [lowMat, Matrix.mul_apply]
    refine Finset.sum_eq_zero fun k _ => ?_
    rcases lt_or_ge k i with hk | hk
    · rw [ih i k hk, zero_mul]
    · rw [dig_lower hF _ k j (lt_of_lt_of_le h hk), mul_zero]

theorem lowMat_diag (m R : ℕ) (j : Fin (d + 1)) :
    lowMat M₀ M₁ m R j j = M₀ j j ^ m := by
  induction m with
  | zero => simp [lowMat]
  | succ m ih =>
    simp only [lowMat, Matrix.mul_apply]
    rw [Finset.sum_eq_single j, ih, dig_diag hF, pow_succ]
    · intro k _ hk
      rcases lt_or_gt_of_ne hk with hk | hk
      · rw [lowMat_lower hF m R j k hk, zero_mul]
      · rw [dig_lower hF _ k j hk, mul_zero]
    · simp

/-- Row growth: if every observable diagonal is at most `ρ ≥ 1`, the
first row of a product of `m` digit matrices grows at most like
`(m+1)^j ρ^m` at coordinate `j`. -/
theorem lowMat_row_bound (ρ : ℝ) (hρ : 1 ≤ ρ)
    (hobs : ∀ j, Obs M₀ M₁ j → M₀ j j ≤ ρ) (j : Fin (d + 1)) :
    ∃ C, 0 ≤ C ∧ ∀ m R, lowMat M₀ M₁ m R 0 j ≤ C * ((m : ℝ) + 1) ^ (j : ℕ) * ρ ^ m := by
  suffices h : ∀ k, ∀ j : Fin (d + 1), (j : ℕ) = k →
      ∃ C, 0 ≤ C ∧ ∀ m R, lowMat M₀ M₁ m R 0 j ≤ C * ((m : ℝ) + 1) ^ (j : ℕ) * ρ ^ m from
    h _ j rfl
  intro k
  induction k using Nat.strong_induction_on with
  | _ k ih =>
  intro j hj
  have hρ0 : 0 < ρ := by linarith
  by_cases hj0 : j = 0
  · subst hj0
    refine ⟨1, zero_le_one, fun m R => ?_⟩
    rw [lowMat_diag hF, hF.2.2.2.2.2.1, one_pow]
    simpa using one_le_pow₀ hρ
  by_cases hob : Obs M₀ M₁ j
  swap
  · refine ⟨0, le_rfl, fun m R => ?_⟩
    simp only [zero_mul]
    exact not_lt.1 fun h => hob ⟨m, R, h⟩
  have hk1 : 1 ≤ k := by
    rw [← hj]; exact Nat.one_le_iff_ne_zero.2 (fun h => hj0 (Fin.ext h))
  have hex : ∀ i : Fin (d + 1), ∃ C, 0 ≤ C ∧ ((i : ℕ) < k →
      ∀ m R, lowMat M₀ M₁ m R 0 i ≤ C * ((m : ℝ) + 1) ^ (i : ℕ) * ρ ^ m) := by
    intro i
    by_cases hi : (i : ℕ) < k
    · obtain ⟨C, hC0, hC⟩ := ih i hi i rfl
      exact ⟨C, hC0, fun _ => hC⟩
    · exact ⟨0, le_rfl, fun h => absurd h hi⟩
  choose C hC0 hC using hex
  set Bm : ℝ := ∑ i, ∑ l, (M₀ i l + M₁ i l) with hBm_def
  have hBm : ∀ b i l, dig M₀ M₁ b i l ≤ Bm := by
    intro b i l
    have h1 : dig M₀ M₁ b i l ≤ M₀ i l + M₁ i l := by
      unfold dig; split_ifs
      · linarith [hF.1 i l]
      · linarith [hF.2.1 i l]
    refine h1.trans ?_
    calc M₀ i l + M₁ i l ≤ ∑ l', (M₀ i l' + M₁ i l') :=
          Finset.single_le_sum (f := fun l' => M₀ i l' + M₁ i l')
            (fun l' _ => add_nonneg (hF.1 i l') (hF.2.1 i l')) (Finset.mem_univ l)
      _ ≤ Bm := Finset.single_le_sum (f := fun i' => ∑ l', (M₀ i' l' + M₁ i' l'))
            (fun i' _ => Finset.sum_nonneg fun l' _ => add_nonneg (hF.1 i' l') (hF.2.1 i' l'))
            (Finset.mem_univ i)
  have hBm0 : 0 ≤ Bm := le_trans (dig_nonneg hF 0 0 0) (hBm 0 0 0)
  set E : ℝ := (∑ i, C i) * Bm with hE_def
  have hE0 : 0 ≤ E := mul_nonneg (Finset.sum_nonneg fun i _ => hC0 i) hBm0
  have main : ∀ m R, lowMat M₀ M₁ m R 0 j ≤
      E / ρ * m * ((m : ℝ) + 1) ^ (k - 1) * ρ ^ m := by
    intro m R
    induction m with
    | zero =>
      simp only [lowMat]; rw [Matrix.one_apply_ne (Ne.symm hj0)]
      simp
    | succ m ihm =>
      simp only [lowMat, Matrix.mul_apply]
      rw [← Finset.add_sum_erase _ _ (Finset.mem_univ j)]
      have hterm : ∀ i ∈ Finset.univ.erase j,
          lowMat M₀ M₁ m R 0 i * dig M₀ M₁ (R / 2 ^ m) i j ≤
            C i * ((m : ℝ) + 1) ^ (k - 1) * ρ ^ m * Bm := by
        intro i hi
        have hij : i ≠ j := Finset.ne_of_mem_erase hi
        rcases lt_or_gt_of_ne hij with hlt | hgt
        · have hik : (i : ℕ) < k := by rw [← hj]; exact hlt
          have h1 := hC i hik m R
          have h2 : ((m : ℝ) + 1) ^ (i : ℕ) ≤ ((m : ℝ) + 1) ^ (k - 1) :=
            pow_le_pow_right₀ (by linarith [(Nat.cast_nonneg m : (0:ℝ) ≤ m)]) (by omega)
          have h3 : lowMat M₀ M₁ m R 0 i ≤ C i * ((m : ℝ) + 1) ^ (k - 1) * ρ ^ m := by
            refine h1.trans ?_
            gcongr
            exact hC0 i
          exact mul_le_mul h3 (hBm _ _ _) (dig_nonneg hF _ _ _)
            (by have := hC0 i; positivity)
        · rw [dig_lower hF _ i j hgt, mul_zero]
          have := hC0 i; positivity
      have hsum := Finset.sum_le_sum hterm
      have hsum2 : ∑ i ∈ Finset.univ.erase j, C i * ((m : ℝ) + 1) ^ (k - 1) * ρ ^ m * Bm ≤
          E * ((m : ℝ) + 1) ^ (k - 1) * ρ ^ m := by
        rw [hE_def, ← Finset.sum_mul, ← Finset.sum_mul, ← Finset.sum_mul]
        have : ∑ i ∈ Finset.univ.erase j, C i ≤ ∑ i, C i :=
          Finset.sum_le_sum_of_subset_of_nonneg (Finset.erase_subset _ _)
            (fun i _ _ => hC0 i)
        have hq : 0 ≤ ((m : ℝ) + 1) ^ (k - 1) * ρ ^ m * Bm := by positivity
        calc (∑ i ∈ Finset.univ.erase j, C i) * ((m : ℝ) + 1) ^ (k - 1) * ρ ^ m * Bm
            = (∑ i ∈ Finset.univ.erase j, C i) * (((m : ℝ) + 1) ^ (k - 1) * ρ ^ m * Bm) := by
              ring
          _ ≤ (∑ i, C i) * (((m : ℝ) + 1) ^ (k - 1) * ρ ^ m * Bm) :=
              mul_le_mul_of_nonneg_right this hq
          _ = (∑ i, C i) * Bm * ((m : ℝ) + 1) ^ (k - 1) * ρ ^ m := by ring
      have hdiag : lowMat M₀ M₁ m R 0 j * dig M₀ M₁ (R / 2 ^ m) j j ≤
          ρ * (E / ρ * m * ((m : ℝ) + 1) ^ (k - 1) * ρ ^ m) := by
        rw [dig_diag hF, mul_comm]
        exact mul_le_mul (hobs j hob) ihm (lowMat_nonneg hF _ _ _ _) hρ0.le
      have hgoal : ρ * (E / ρ * m * ((m : ℝ) + 1) ^ (k - 1) * ρ ^ m) +
          E * ((m : ℝ) + 1) ^ (k - 1) * ρ ^ m ≤
          E / ρ * ((m + 1 : ℕ) : ℝ) * (((m + 1 : ℕ) : ℝ) + 1) ^ (k - 1) * ρ ^ (m + 1) := by
        push_cast
        have hmono : ((m : ℝ) + 1) ^ (k - 1) ≤ ((m : ℝ) + 1 + 1) ^ (k - 1) :=
          pow_le_pow_left₀ (by positivity) (by linarith) _
        have e1 : ρ * (E / ρ * m * ((m : ℝ) + 1) ^ (k - 1) * ρ ^ m) +
            E * ((m : ℝ) + 1) ^ (k - 1) * ρ ^ m =
            E / ρ * ((m : ℝ) + 1) * ((m : ℝ) + 1) ^ (k - 1) * ρ ^ (m + 1) := by
          field_simp; ring
        rw [e1]
        have hp : 0 ≤ E / ρ * ((m : ℝ) + 1) := by positivity
        have hq : 0 ≤ ρ ^ (m + 1) := by positivity
        calc E / ρ * ((m : ℝ) + 1) * ((m : ℝ) + 1) ^ (k - 1) * ρ ^ (m + 1)
            = (E / ρ * ((m : ℝ) + 1)) * ((m : ℝ) + 1) ^ (k - 1) * ρ ^ (m + 1) := by ring
          _ ≤ (E / ρ * ((m : ℝ) + 1)) * ((m : ℝ) + 1 + 1) ^ (k - 1) * ρ ^ (m + 1) := by
            gcongr
      linarith
  refine ⟨E / ρ, by positivity, fun m R => (main m R).trans ?_⟩
  rw [hj]
  have hm0 : (0 : ℝ) ≤ m := Nat.cast_nonneg m
  have : (m : ℝ) * ((m : ℝ) + 1) ^ (k - 1) ≤ ((m : ℝ) + 1) ^ k := by
    calc (m : ℝ) * ((m : ℝ) + 1) ^ (k - 1) ≤ ((m : ℝ) + 1) * ((m : ℝ) + 1) ^ (k - 1) := by
          gcongr; linarith
      _ = ((m : ℝ) + 1) ^ k := by
          rw [← pow_succ']; congr 1; omega
  have hp : 0 ≤ E / ρ := by positivity
  calc E / ρ * m * ((m : ℝ) + 1) ^ (k - 1) * ρ ^ m
      = E / ρ * ((m : ℝ) * ((m : ℝ) + 1) ^ (k - 1)) * ρ ^ m := by ring
    _ ≤ E / ρ * ((m : ℝ) + 1) ^ k * ρ ^ m := by gcongr

theorem state_ge_diag (Y : ℕ) (hY : 1 ≤ Y) (j : Fin (d + 1)) :
    M₀ j j ^ Nat.log 2 Y * a j ≤ state M₀ M₁ a Y j := by
  obtain ⟨e, hr⟩ := log_decomp Y hY
  conv_rhs => rw [e]
  rw [state_pow_mul_add _ _ _ le_rfl hr, state_one, mulVec, dotProduct,
    ← lowMat_diag hF _ (Y - 2 ^ Nat.log 2 Y)]
  exact Finset.single_le_sum (f := fun i => lowMat M₀ M₁ _ _ j i * a i)
    (fun i _ => mul_nonneg (lowMat_nonneg hF _ _ _ _) (a_nonneg hF i)) (Finset.mem_univ j)

theorem potential_ge_entry (s R Y : ℕ) (hY : 1 ≤ Y) (hR : R < 2 ^ s) (j : Fin (d + 1)) :
    lowMat M₀ M₁ s R 0 j * state M₀ M₁ a Y j ≤ potential M₀ M₁ a (2 ^ s * Y + R) := by
  unfold potential
  rw [state_pow_mul_add _ _ _ hY hR, mulVec, dotProduct]
  exact Finset.single_le_sum (f := fun i => lowMat M₀ M₁ s R 0 i * state M₀ M₁ a Y i)
    (fun i _ => mul_nonneg (lowMat_nonneg hF _ _ _ _) ((state_nonneg_pos hF Y).1 i))
    (Finset.mem_univ j)

theorem potential_upper (ρ : ℝ) (hρ : 1 ≤ ρ) (hobs : ∀ j, Obs M₀ M₁ j → M₀ j j ≤ ρ) :
    ∃ K, 0 ≤ K ∧ ∀ n, 1 ≤ n →
      potential M₀ M₁ a n ≤ K * ((Nat.log 2 n : ℝ) + 1) ^ d * ρ ^ Nat.log 2 n := by
  have hex := fun j => lowMat_row_bound hF ρ hρ hobs j
  choose C hC0 hC using hex
  refine ⟨∑ i, C i * a i, Finset.sum_nonneg fun i _ => mul_nonneg (hC0 i) (a_nonneg hF i),
    fun n hn => ?_⟩
  obtain ⟨e, hr⟩ := log_decomp n hn
  unfold potential
  conv_lhs => rw [e]
  rw [state_pow_mul_add _ _ _ le_rfl hr, state_one, mulVec, dotProduct, Finset.sum_mul,
    Finset.sum_mul]
  refine Finset.sum_le_sum fun i _ => ?_
  set L := Nat.log 2 n
  have h1 := hC i L (n - 2 ^ L)
  have h2 : ((L : ℝ) + 1) ^ (i : ℕ) ≤ ((L : ℝ) + 1) ^ d :=
    pow_le_pow_right₀ (by linarith [(Nat.cast_nonneg L : (0:ℝ) ≤ L)]) (by omega)
  have ha := a_nonneg hF i
  have hc := hC0 i
  calc lowMat M₀ M₁ L (n - 2 ^ L) 0 i * a i ≤ (C i * ((L : ℝ) + 1) ^ (i : ℕ) * ρ ^ L) * a i :=
        mul_le_mul_of_nonneg_right h1 ha
    _ ≤ (C i * ((L : ℝ) + 1) ^ d * ρ ^ L) * a i := by gcongr
    _ = C i * a i * ((L : ℝ) + 1) ^ d * ρ ^ L := by ring

/-- Coordinates reachable from a row `h` through low-digit products. -/
def Reach (M₀ M₁ : Matrix (Fin (d + 1)) (Fin (d + 1)) ℝ) (h : Fin (d + 1) → ℝ)
    (k : Fin (d + 1)) : Prop :=
  ∃ m R, 0 < (h ᵥ* lowMat M₀ M₁ m R) k

theorem rowAt_nonneg (h : Fin (d + 1) → ℝ) (hh : ∀ i, 0 ≤ h i) (m R : ℕ) (k : Fin (d + 1)) :
    0 ≤ (h ᵥ* lowMat M₀ M₁ m R) k := by
  rw [vecMul, dotProduct]
  exact Finset.sum_nonneg fun i _ => mul_nonneg (hh i) (lowMat_nonneg hF _ _ _ _)

theorem rowAt_succ (h : Fin (d + 1) → ℝ) (m R : ℕ) (k : Fin (d + 1)) :
    (h ᵥ* lowMat M₀ M₁ (m + 1) R) k =
      ∑ i, (h ᵥ* lowMat M₀ M₁ m R) i * dig M₀ M₁ (R / 2 ^ m) i k := by
  simp only [lowMat, ← vecMul_vecMul]
  rfl

theorem digBound : ∃ Bm : ℝ, 0 ≤ Bm ∧ ∀ b i l, dig M₀ M₁ b i l ≤ Bm := by
  refine ⟨∑ i, ∑ l, (M₀ i l + M₁ i l), ?_, ?_⟩
  · exact Finset.sum_nonneg fun i _ => Finset.sum_nonneg fun l _ =>
      add_nonneg (hF.1 i l) (hF.2.1 i l)
  intro b i l
  have h1 : dig M₀ M₁ b i l ≤ M₀ i l + M₁ i l := by
    unfold dig; split_ifs
    · linarith [hF.1 i l]
    · linarith [hF.2.1 i l]
  refine h1.trans ?_
  calc M₀ i l + M₁ i l ≤ ∑ l', (M₀ i l' + M₁ i l') :=
        Finset.single_le_sum (f := fun l' => M₀ i l' + M₁ i l')
          (fun l' _ => add_nonneg (hF.1 i l') (hF.2.1 i l')) (Finset.mem_univ l)
    _ ≤ ∑ i, ∑ l, (M₀ i l + M₁ i l) :=
        Finset.single_le_sum (f := fun i' => ∑ l', (M₀ i' l' + M₁ i' l'))
          (fun i' _ => Finset.sum_nonneg fun l' _ => add_nonneg (hF.1 i' l') (hF.2.1 i' l'))
          (Finset.mem_univ i)

/-- Row growth from a nonnegative start row `h`: if every coordinate
reachable from `h` has diagonal at most `ρ > 0`, the row grows at most
like `(m+1)^k ρ^m` at coordinate `k`. -/
theorem row_bound (h : Fin (d + 1) → ℝ) (hh : ∀ i, 0 ≤ h i) (ρ : ℝ) (hρ0 : 0 < ρ)
    (hreach : ∀ k, Reach M₀ M₁ h k → M₀ k k ≤ ρ) (k : Fin (d + 1)) :
    ∃ C, 0 ≤ C ∧ ∀ m R, (h ᵥ* lowMat M₀ M₁ m R) k ≤ C * ((m : ℝ) + 1) ^ (k : ℕ) * ρ ^ m := by
  suffices hs : ∀ n, ∀ k : Fin (d + 1), (k : ℕ) = n →
      ∃ C, 0 ≤ C ∧ ∀ m R, (h ᵥ* lowMat M₀ M₁ m R) k ≤ C * ((m : ℝ) + 1) ^ (k : ℕ) * ρ ^ m from
    hs _ k rfl
  intro n
  induction n using Nat.strong_induction_on with
  | _ n ih =>
  intro k hk
  by_cases hob : Reach M₀ M₁ h k
  swap
  · refine ⟨0, le_rfl, fun m R => ?_⟩
    simp only [zero_mul]
    exact not_lt.1 fun hp => hob ⟨m, R, hp⟩
  have hex : ∀ i : Fin (d + 1), ∃ C, 0 ≤ C ∧ ((i : ℕ) < n →
      ∀ m R, (h ᵥ* lowMat M₀ M₁ m R) i ≤ C * ((m : ℝ) + 1) ^ (i : ℕ) * ρ ^ m) := by
    intro i
    by_cases hi : (i : ℕ) < n
    · obtain ⟨C, hC0, hC⟩ := ih i hi i rfl
      exact ⟨C, hC0, fun _ => hC⟩
    · exact ⟨0, le_rfl, fun hh => absurd hh hi⟩
  choose C₀ hC₀0 hC₀ using hex
  set C : Fin (d + 1) → ℝ := fun i => if (i : ℕ) < n then C₀ i else 0 with hC_def
  have hC0 : ∀ i, 0 ≤ C i := fun i => by
    simp only [hC_def]; split_ifs
    · exact hC₀0 i
    · exact le_rfl
  have hC : ∀ i : Fin (d + 1), (i : ℕ) < n →
      ∀ m R, (h ᵥ* lowMat M₀ M₁ m R) i ≤ C i * ((m : ℝ) + 1) ^ (i : ℕ) * ρ ^ m := by
    intro i hi m R
    simp only [hC_def, if_pos hi]
    exact hC₀ i hi m R
  obtain ⟨Bm, hBm0, hBm⟩ := digBound hF
  set E : ℝ := (∑ i, C i) * Bm with hE_def
  have hE0 : 0 ≤ E := mul_nonneg (Finset.sum_nonneg fun i _ => hC0 i) hBm0
  have hk0 := hh k
  have main : ∀ m R, (h ᵥ* lowMat M₀ M₁ m R) k ≤
      (h k + E / ρ * m) * ((m : ℝ) + 1) ^ (n - 1) * ρ ^ m := by
    intro m R
    induction m with
    | zero => simp [lowMat]
    | succ m ihm =>
      rw [rowAt_succ hF, ← Finset.add_sum_erase _ _ (Finset.mem_univ k)]
      have hterm : ∀ i ∈ Finset.univ.erase k,
          (h ᵥ* lowMat M₀ M₁ m R) i * dig M₀ M₁ (R / 2 ^ m) i k ≤
            C i * ((m : ℝ) + 1) ^ (n - 1) * ρ ^ m * Bm := by
        intro i hi
        have hik : i ≠ k := Finset.ne_of_mem_erase hi
        rcases lt_or_gt_of_ne hik with hlt | hgt
        · have hin : (i : ℕ) < n := by rw [← hk]; exact hlt
          have h1 := hC i hin m R
          have h2 : ((m : ℝ) + 1) ^ (i : ℕ) ≤ ((m : ℝ) + 1) ^ (n - 1) :=
            pow_le_pow_right₀ (by linarith [(Nat.cast_nonneg m : (0:ℝ) ≤ m)]) (by omega)
          have h3 : (h ᵥ* lowMat M₀ M₁ m R) i ≤ C i * ((m : ℝ) + 1) ^ (n - 1) * ρ ^ m := by
            refine h1.trans ?_
            gcongr
            exact hC0 i
          exact mul_le_mul h3 (hBm _ _ _) (dig_nonneg hF _ _ _)
            (by have := hC0 i; positivity)
        · rw [dig_lower hF _ i k hgt, mul_zero]
          have := hC0 i; positivity
      have hsum := Finset.sum_le_sum hterm
      have hsum2 : ∑ i ∈ Finset.univ.erase k, C i * ((m : ℝ) + 1) ^ (n - 1) * ρ ^ m * Bm ≤
          E * ((m : ℝ) + 1) ^ (n - 1) * ρ ^ m := by
        rw [hE_def, ← Finset.sum_mul, ← Finset.sum_mul, ← Finset.sum_mul]
        have : ∑ i ∈ Finset.univ.erase k, C i ≤ ∑ i, C i :=
          Finset.sum_le_sum_of_subset_of_nonneg (Finset.erase_subset _ _)
            (fun i _ _ => hC0 i)
        have hq : 0 ≤ ((m : ℝ) + 1) ^ (n - 1) * ρ ^ m * Bm := by positivity
        calc (∑ i ∈ Finset.univ.erase k, C i) * ((m : ℝ) + 1) ^ (n - 1) * ρ ^ m * Bm
            = (∑ i ∈ Finset.univ.erase k, C i) * (((m : ℝ) + 1) ^ (n - 1) * ρ ^ m * Bm) := by
              ring
          _ ≤ (∑ i, C i) * (((m : ℝ) + 1) ^ (n - 1) * ρ ^ m * Bm) :=
              mul_le_mul_of_nonneg_right this hq
          _ = (∑ i, C i) * Bm * ((m : ℝ) + 1) ^ (n - 1) * ρ ^ m := by ring
      have hdiag : (h ᵥ* lowMat M₀ M₁ m R) k * dig M₀ M₁ (R / 2 ^ m) k k ≤
          ρ * ((h k + E / ρ * m) * ((m : ℝ) + 1) ^ (n - 1) * ρ ^ m) := by
        rw [dig_diag hF, mul_comm]
        exact mul_le_mul (hreach k hob) ihm (rowAt_nonneg hF h hh _ _ _) hρ0.le
      have hgoal : ρ * ((h k + E / ρ * m) * ((m : ℝ) + 1) ^ (n - 1) * ρ ^ m) +
          E * ((m : ℝ) + 1) ^ (n - 1) * ρ ^ m ≤
          (h k + E / ρ * ((m + 1 : ℕ) : ℝ)) * (((m + 1 : ℕ) : ℝ) + 1) ^ (n - 1) *
            ρ ^ (m + 1) := by
        push_cast
        have e1 : ρ * ((h k + E / ρ * m) * ((m : ℝ) + 1) ^ (n - 1) * ρ ^ m) +
            E * ((m : ℝ) + 1) ^ (n - 1) * ρ ^ m =
            (h k + E / ρ * ((m : ℝ) + 1)) * ((m : ℝ) + 1) ^ (n - 1) * ρ ^ (m + 1) := by
          field_simp; ring
        rw [e1]
        have hp : 0 ≤ h k + E / ρ * ((m : ℝ) + 1) := by positivity
        gcongr
        linarith
      linarith
  refine ⟨h k + E / ρ, by positivity, fun m R => (main m R).trans ?_⟩
  rw [hk]
  have hm0 : (0 : ℝ) ≤ m := Nat.cast_nonneg m
  rcases Nat.eq_zero_or_pos n with h0 | h0
  · have hE : E = 0 := by
      rw [hE_def]
      have : ∑ i, C i = 0 := Finset.sum_eq_zero fun i _ => by
        simp only [hC_def]; rw [if_neg (by omega)]
      rw [this, zero_mul]
    subst h0
    simp [hE]
  have h1 : h k + E / ρ * m ≤ (h k + E / ρ) * ((m : ℝ) + 1) := by
    have : 0 ≤ E / ρ := by positivity
    nlinarith
  have h2 : ((m : ℝ) + 1) * ((m : ℝ) + 1) ^ (n - 1) = ((m : ℝ) + 1) ^ n := by
    rw [← pow_succ']; congr 1; omega
  have hp : 0 ≤ ((m : ℝ) + 1) ^ (n - 1) := by positivity
  calc (h k + E / ρ * m) * ((m : ℝ) + 1) ^ (n - 1) * ρ ^ m
      ≤ ((h k + E / ρ) * ((m : ℝ) + 1)) * ((m : ℝ) + 1) ^ (n - 1) * ρ ^ m := by gcongr
    _ = (h k + E / ρ) * ((m : ℝ) + 1) ^ n * ρ ^ m := by rw [← h2]; ring

end Growth

/-! ## Case A: an observable diagonal above one -/

theorem caseA (hF : IsFamily M₀ M₁ a)
    (hD : ∀ n, 2 ≤ n → potential M₀ M₁ a (collatzT n) ≤ potential M₀ M₁ a n)
    (hA : ∃ j, Obs M₀ M₁ j ∧ 1 < M₀ j j) : False := by
  classical
  obtain ⟨j₁, hj₁o, hj₁⟩ := hA
  obtain ⟨js, hjsS, hjsmax⟩ := Finset.exists_max_image
    (Finset.univ.filter fun j => Obs M₀ M₁ j) (fun j => M₀ j j) ⟨j₁, by simp [hj₁o]⟩
  have hjso : Obs M₀ M₁ js := (Finset.mem_filter.1 hjsS).2
  set ρ := M₀ js js with hρ_def
  have hρ1 : 1 < ρ := lt_of_lt_of_le hj₁ (hjsmax j₁ (by simp [hj₁o]))
  have hobs : ∀ j, Obs M₀ M₁ j → M₀ j j ≤ ρ := fun j hj => hjsmax j (by simp [hj])
  obtain ⟨K, hK0, hK⟩ := potential_upper hF ρ hρ1.le hobs
  obtain ⟨s, R', hR'⟩ := hjso
  set R0 := R' % 2 ^ s
  have hR0 : R0 < 2 ^ s := Nat.mod_lt _ (by positivity)
  have hc : 0 < lowMat M₀ M₁ s R0 0 js := by rw [lowMat_mod]; exact hR'
  set c := lowMat M₀ M₁ s R0 0 js
  have hjs0 : js ≠ 0 := by
    intro h; rw [hρ_def, h, hF.2.2.2.2.2.1] at hρ1; exact lt_irrefl _ hρ1
  have has : 0 < a js := hF.2.2.2.2.2.2.2.2 js hjs0
  -- the inequality along the all-odd segments
  have key : ∀ k : ℕ, 1 ≤ k →
      c * a js * ρ ^ (3 * k) ≤ K * ((2 * k + s : ℕ) + 1 : ℝ) ^ d * ρ ^ (2 * k + s) := by
    intro k hk
    obtain ⟨u, hu_lt, hu⟩ := Nat.exists_mul_mod_eq_of_coprime (R0 + 1)
      (Nat.Coprime.pow (2 * k) s (by norm_num : Nat.Coprime 3 2)) (by positivity : 2 ^ s ≠ 0)
    set Q := 2 ^ s + u
    have hQ1 : 1 ≤ Q := by have := Nat.one_le_two_pow (n := s); omega
    have hQmod : 3 ^ (2 * k) * Q ≡ R0 + 1 [MOD 2 ^ s] := by
      show 3 ^ (2 * k) * Q % 2 ^ s = (R0 + 1) % 2 ^ s
      rw [← hu, mul_add, Nat.add_mod, Nat.mul_mod_left, zero_add, Nat.mod_mod]
    have h9 : 2 ^ (3 * k) + 1 ≤ 3 ^ (2 * k) := by
      rw [pow_mul, pow_mul]; norm_num
      have : 8 ^ k < 9 ^ k := Nat.pow_lt_pow_left (by norm_num) (by omega)
      omega
    have hQs : 2 ^ s ≤ Q := Nat.le_add_right _ _
    have hle : R0 + 1 ≤ 3 ^ (2 * k) * Q := by
      have : 2 ^ s ≤ 3 ^ (2 * k) * Q := le_trans hQs (Nat.le_mul_of_pos_left _ (by positivity))
      omega
    obtain ⟨Y, hY⟩ := (Nat.modEq_iff_dvd' hle).1 hQmod.symm
    have hN : 3 ^ (2 * k) * Q - 1 = 2 ^ s * Y + R0 := by omega
    have hYge : 2 ^ (3 * k) ≤ Y := by
      have h1 : 2 ^ s * (3 ^ (2 * k) - 1) ≤ 2 ^ s * Y := by
        have : 2 ^ s * 3 ^ (2 * k) ≤ 3 ^ (2 * k) * Q := by
          rw [mul_comm]; exact Nat.mul_le_mul_left _ hQs
        rw [Nat.mul_sub, mul_one]; omega
      have := Nat.le_of_mul_le_mul_left h1 (by positivity)
      omega
    have hY1 : 1 ≤ Y := le_trans Nat.one_le_two_pow hYge
    -- descent along the segment
    have hseg := descent_iter hD (2 ^ (2 * k) * Q - 1) (2 * k) (fun i hi => by
      rw [collatzT_iter_allOdd _ _ hQ1 i hi.le]
      obtain ⟨t, ht⟩ : ∃ t, 2 * k - i = t + 1 := ⟨2 * k - i - 1, by omega⟩
      rw [ht, pow_succ]
      have hC2 : 2 ≤ 3 ^ i * 2 ^ t := by
        rcases Nat.eq_zero_or_pos i with h0 | h0
        · subst h0
          have : 1 ≤ t := by omega
          simp only [pow_zero, one_mul]
          calc 2 = 2 ^ 1 := by norm_num
            _ ≤ 2 ^ t := Nat.pow_le_pow_right (by norm_num) this
        · calc 2 ≤ 3 ^ 1 := by norm_num
            _ ≤ 3 ^ i := Nat.pow_le_pow_right (by norm_num) h0
            _ ≤ 3 ^ i * 2 ^ t := Nat.le_mul_of_pos_right _ (by positivity)
      have : 4 ≤ 3 ^ i * (2 ^ t * 2) * Q := by
        calc 4 = 2 * 2 * 1 := by norm_num
          _ ≤ (3 ^ i * 2 ^ t) * 2 * Q := Nat.mul_le_mul (Nat.mul_le_mul hC2 le_rfl) hQ1
          _ = 3 ^ i * (2 ^ t * 2) * Q := by ring
      omega)
    rw [collatzT_iter_allOdd _ _ hQ1 _ le_rfl, Nat.sub_self, pow_zero, mul_one, hN] at hseg
    -- lower bound at the image
    have hlow := potential_ge_entry hF s R0 Y hY1 hR0 js
    have hst := state_ge_diag hF Y hY1 js
    have hlogY : 3 * k ≤ Nat.log 2 Y := Nat.le_log_of_pow_le (by norm_num) hYge
    have hρpow : ρ ^ (3 * k) ≤ ρ ^ Nat.log 2 Y := pow_le_pow_right₀ hρ1.le hlogY
    -- upper bound at the source
    have hn1 : 1 ≤ 2 ^ (2 * k) * Q - 1 := by
      have : 2 ≤ 2 ^ (2 * k) * Q := by
        calc 2 ≤ 2 ^ (2 * k) := by
              calc 2 = 2 ^ 1 := by norm_num
                _ ≤ 2 ^ (2 * k) := Nat.pow_le_pow_right (by norm_num) (by omega)
          _ ≤ 2 ^ (2 * k) * Q := Nat.le_mul_of_pos_right _ hQ1
      omega
    have hup := hK _ hn1
    have hlogn : Nat.log 2 (2 ^ (2 * k) * Q - 1) ≤ 2 * k + s := by
      have hu' : u < 2 ^ s := hu_lt
      have : 2 ^ (2 * k) * Q - 1 < 2 ^ (2 * k + s + 1) := by
        have : Q < 2 ^ (s + 1) := by rw [pow_succ]; omega
        have : 2 ^ (2 * k) * Q < 2 ^ (2 * k) * 2 ^ (s + 1) :=
          Nat.mul_lt_mul_of_pos_left this (by positivity)
        rw [← pow_add] at this
        rw [show 2 * k + s + 1 = 2 * k + (s + 1) by ring]
        omega
      exact Nat.lt_succ_iff.1 (Nat.log_lt_of_lt_pow (by omega) this)
    set L := Nat.log 2 (2 ^ (2 * k) * Q - 1)
    have hLc : ((L : ℝ) + 1) ^ d ≤ ((2 * k + s : ℕ) + 1 : ℝ) ^ d := by
      gcongr
    have hρL : ρ ^ L ≤ ρ ^ (2 * k + s) := pow_le_pow_right₀ hρ1.le hlogn
    calc c * a js * ρ ^ (3 * k) ≤ c * (ρ ^ Nat.log 2 Y * a js) := by
          rw [mul_assoc, mul_comm (a js)]
          gcongr
      _ ≤ c * state M₀ M₁ a Y js := by gcongr
      _ ≤ potential M₀ M₁ a (2 ^ s * Y + R0) := hlow
      _ ≤ potential M₀ M₁ a (2 ^ (2 * k) * Q - 1) := hseg
      _ ≤ K * ((L : ℝ) + 1) ^ d * ρ ^ L := hup
      _ ≤ K * ((2 * k + s : ℕ) + 1 : ℝ) ^ d * ρ ^ (2 * k + s) := by gcongr
  -- exponential growth beats the polynomial bound
  set B := K * ρ ^ s * ((s : ℝ) + 3) ^ d / (c * a js) with hB_def
  have hca : 0 < c * a js := mul_pos hc has
  have hB0 : 0 ≤ B := by positivity
  have hpoly : ∀ k : ℕ, 1 ≤ k → ρ ^ k ≤ B * (k : ℝ) ^ d := by
    intro k hk
    have h1 := key k hk
    have hk' : (1 : ℝ) ≤ k := by exact_mod_cast hk
    have h2 : ((2 * k + s : ℕ) + 1 : ℝ) ≤ ((s : ℝ) + 3) * k := by
      push_cast; nlinarith
    have h3 : ((2 * k + s : ℕ) + 1 : ℝ) ^ d ≤ (((s : ℝ) + 3) * k) ^ d :=
      pow_le_pow_left₀ (by positivity) h2 _
    have h4 : c * a js * ρ ^ (3 * k) ≤ K * (((s : ℝ) + 3) * k) ^ d * ρ ^ (2 * k + s) := by
      refine h1.trans ?_; gcongr
    have e1 : ρ ^ (3 * k) = ρ ^ k * ρ ^ (2 * k) := by rw [← pow_add]; ring_nf
    have e2 : ρ ^ (2 * k + s) = ρ ^ (2 * k) * ρ ^ s := pow_add _ _ _
    rw [e1, e2, mul_pow] at h4
    have hp2 : 0 < ρ ^ (2 * k) := by positivity
    rw [hB_def, div_mul_eq_mul_div, le_div_iff₀ hca]
    nlinarith
  have ht := tendsto_pow_const_div_const_pow_of_one_lt d hρ1
  obtain ⟨N0, hN0⟩ := Filter.eventually_atTop.1
    ((tendsto_order.1 ht).2 (1 / (B + 1)) (by positivity))
  have hk := hN0 (N0 + 1) (by omega)
  have hp := hpoly (N0 + 1) (by omega)
  have hρk : 0 < ρ ^ (N0 + 1) := by positivity
  rw [div_lt_div_iff₀ hρk (by positivity), one_mul] at hk
  have : ρ ^ (N0 + 1) ≤ B * ((N0 + 1 : ℕ) : ℝ) ^ d := hp
  nlinarith [pow_nonneg (Nat.cast_nonneg (N0 + 1) : (0:ℝ) ≤ ((N0 + 1 : ℕ) : ℝ)) d]

/-! ## The contracting case -/

theorem lowMat_add (m m' R : ℕ) :
    lowMat M₀ M₁ (m + m') R = lowMat M₀ M₁ m R * lowMat M₀ M₁ m' (R / 2 ^ m) := by
  induction m' with
  | zero => simp [lowMat]
  | succ m' ih =>
    show lowMat M₀ M₁ ((m + m') + 1) R = _
    simp only [lowMat]
    rw [ih, Matrix.mul_assoc, Nat.div_div_eq_div_mul, ← pow_add]

theorem single_vecMul_apply (L : Matrix (Fin (d + 1)) (Fin (d + 1)) ℝ) (j k : Fin (d + 1)) :
    (Pi.single j (1 : ℝ) ᵥ* L) k = L j k := by
  simp

section Contracting

variable (hF : IsFamily M₀ M₁ a)
include hF

theorem lowMat_entry_ge (m m' R : ℕ) (i j k : Fin (d + 1)) :
    lowMat M₀ M₁ m R i j * lowMat M₀ M₁ m' (R / 2 ^ m) j k ≤ lowMat M₀ M₁ (m + m') R i k := by
  rw [lowMat_add, Matrix.mul_apply]
  exact Finset.single_le_sum (f := fun l => lowMat M₀ M₁ m R i l * lowMat M₀ M₁ m' (R / 2 ^ m) l k)
    (fun l _ => mul_nonneg (lowMat_nonneg hF _ _ _ _) (lowMat_nonneg hF _ _ _ _))
    (Finset.mem_univ j)

theorem obs_trans {j k : Fin (d + 1)} (hj : Obs M₀ M₁ j) {m R : ℕ}
    (hjk : 0 < lowMat M₀ M₁ m R j k) : Obs M₀ M₁ k := by
  obtain ⟨m0, R0, h0⟩ := hj
  set R'' := R0 % 2 ^ m0 + 2 ^ m0 * R
  have e1 : R'' % 2 ^ m0 = R0 % 2 ^ m0 := by
    simp [R'', Nat.add_mul_mod_self_left, Nat.mod_mod]
  have e2 : R'' / 2 ^ m0 = R := by
    simp only [R'']
    rw [Nat.add_mul_div_left _ _ (by positivity), Nat.div_eq_of_lt (Nat.mod_lt _ (by positivity)),
      zero_add]
  have h0' : 0 < lowMat M₀ M₁ m0 R'' 0 j := by
    rw [← lowMat_mod, e1, lowMat_mod]; exact h0
  refine ⟨m0 + m, R'', lt_of_lt_of_le ?_ (lowMat_entry_ge hF m0 m R'' 0 j k)⟩
  rw [e2]; exact mul_pos h0' hjk

theorem row0_bounded (ρ : ℝ) (hρ0 : 0 ≤ ρ) (hρ1 : ρ < 1)
    (hcon : ∀ j, j ≠ 0 → Obs M₀ M₁ j → M₀ j j ≤ ρ) (j : Fin (d + 1)) :
    ∃ B, 0 ≤ B ∧ ∀ m R, lowMat M₀ M₁ m R 0 j ≤ B := by
  suffices hs : ∀ n, ∀ j : Fin (d + 1), (j : ℕ) = n →
      ∃ B, 0 ≤ B ∧ ∀ m R, lowMat M₀ M₁ m R 0 j ≤ B from hs _ j rfl
  intro n
  induction n using Nat.strong_induction_on with
  | _ n ih =>
  intro j hj
  by_cases hj0 : j = 0
  · subst hj0
    refine ⟨1, zero_le_one, fun m R => ?_⟩
    rw [lowMat_diag hF, hF.2.2.2.2.2.1, one_pow]
  by_cases hob : Obs M₀ M₁ j
  swap
  · refine ⟨0, le_rfl, fun m R => not_lt.1 fun hp => hob ⟨m, R, hp⟩⟩
  have hex : ∀ i : Fin (d + 1), ∃ B, 0 ≤ B ∧ ((i : ℕ) < n → ∀ m R, lowMat M₀ M₁ m R 0 i ≤ B) := by
    intro i
    by_cases hi : (i : ℕ) < n
    · obtain ⟨B, hB0, hB⟩ := ih i hi i rfl
      exact ⟨B, hB0, fun _ => hB⟩
    · exact ⟨0, le_rfl, fun hh => absurd hh hi⟩
  choose B₀ hB₀0 hB₀ using hex
  set B : Fin (d + 1) → ℝ := fun i => if (i : ℕ) < n then B₀ i else 0 with hB_def
  have hB0 : ∀ i, 0 ≤ B i := fun i => by
    simp only [hB_def]; split_ifs
    · exact hB₀0 i
    · exact le_rfl
  obtain ⟨Bm, hBm0, hBm⟩ := digBound hF
  set E : ℝ := (∑ i, B i) * Bm with hE_def
  have hE0 : 0 ≤ E := mul_nonneg (Finset.sum_nonneg fun i _ => hB0 i) hBm0
  have h1ρ : 0 < 1 - ρ := by linarith
  refine ⟨E / (1 - ρ), by positivity, fun m R => ?_⟩
  induction m with
  | zero =>
    simp only [lowMat]; rw [Matrix.one_apply_ne (Ne.symm hj0)]; positivity
  | succ m ihm =>
    simp only [lowMat, Matrix.mul_apply]
    rw [← Finset.add_sum_erase _ _ (Finset.mem_univ j)]
    have hterm : ∀ i ∈ Finset.univ.erase j,
        lowMat M₀ M₁ m R 0 i * dig M₀ M₁ (R / 2 ^ m) i j ≤ B i * Bm := by
      intro i hi
      have hij : i ≠ j := Finset.ne_of_mem_erase hi
      rcases lt_or_gt_of_ne hij with hlt | hgt
      · have hin : (i : ℕ) < n := by rw [← hj]; exact hlt
        have h1 : lowMat M₀ M₁ m R 0 i ≤ B i := by
          simp only [hB_def, if_pos hin]; exact hB₀ i hin m R
        exact mul_le_mul h1 (hBm _ _ _) (dig_nonneg hF _ _ _) (hB0 i)
      · rw [dig_lower hF _ i j hgt, mul_zero]
        exact mul_nonneg (hB0 i) hBm0
    have hsum := Finset.sum_le_sum hterm
    have hsum2 : ∑ i ∈ Finset.univ.erase j, B i * Bm ≤ E := by
      rw [hE_def, ← Finset.sum_mul]
      exact mul_le_mul_of_nonneg_right (Finset.sum_le_sum_of_subset_of_nonneg
        (Finset.erase_subset _ _) (fun i _ _ => hB0 i)) hBm0
    have hdiag : lowMat M₀ M₁ m R 0 j * dig M₀ M₁ (R / 2 ^ m) j j ≤ ρ * (E / (1 - ρ)) := by
      rw [dig_diag hF, mul_comm]
      exact mul_le_mul (hcon j hj0 hob) ihm (lowMat_nonneg hF _ _ _ _) hρ0
    have : ρ * (E / (1 - ρ)) + E = E / (1 - ρ) := by field_simp; ring
    linarith

theorem col_decay (ρ : ℝ) (hρ0 : 0 < ρ)
    (hcon : ∀ j, j ≠ 0 → Obs M₀ M₁ j → M₀ j j ≤ ρ) (j : Fin (d + 1)) (hj0 : j ≠ 0)
    (hob : Obs M₀ M₁ j) :
    ∃ C, 0 ≤ C ∧ ∀ Y, 1 ≤ Y →
      state M₀ M₁ a Y j ≤ C * ((Nat.log 2 Y : ℝ) + 1) ^ d * ρ ^ Nat.log 2 Y := by
  have hreach : ∀ k, Reach M₀ M₁ (Pi.single j 1) k → M₀ k k ≤ ρ := by
    rintro k ⟨m, R, hp⟩
    have hp' : 0 < lowMat M₀ M₁ m R j k := by rwa [single_vecMul_apply] at hp
    have hkj : j ≤ k := by
      by_contra hlt; push_neg at hlt
      rw [lowMat_lower hF _ _ _ _ hlt] at hp'; exact lt_irrefl _ hp'
    have hk0 : k ≠ 0 := by
      intro h; subst h; exact hj0 (le_antisymm hkj (Fin.zero_le _))
    exact hcon k hk0 (obs_trans hF hob hp')
  have hex := fun k => row_bound hF (Pi.single j 1)
    (fun i => by by_cases h : i = j <;> simp [h]) ρ hρ0 hreach k
  choose C hC0 hC using hex
  refine ⟨∑ k, C k * a k, Finset.sum_nonneg fun k _ => mul_nonneg (hC0 k) (a_nonneg hF k),
    fun Y hY => ?_⟩
  obtain ⟨e, hr⟩ := log_decomp Y hY
  conv_lhs => rw [e]
  rw [state_pow_mul_add _ _ _ le_rfl hr, state_one, mulVec, dotProduct, Finset.sum_mul,
    Finset.sum_mul]
  refine Finset.sum_le_sum fun k _ => ?_
  set L := Nat.log 2 Y
  have h1 := hC k L (Y - 2 ^ L)
  rw [single_vecMul_apply] at h1
  have h2 : ((L : ℝ) + 1) ^ (k : ℕ) ≤ ((L : ℝ) + 1) ^ d :=
    pow_le_pow_right₀ (by linarith [(Nat.cast_nonneg L : (0:ℝ) ≤ L)]) (by omega)
  have ha := a_nonneg hF k
  have hc := hC0 k
  calc lowMat M₀ M₁ L (Y - 2 ^ L) j k * a k ≤ (C k * ((L : ℝ) + 1) ^ (k : ℕ) * ρ ^ L) * a k :=
        mul_le_mul_of_nonneg_right h1 ha
    _ ≤ (C k * ((L : ℝ) + 1) ^ d * ρ ^ L) * a k := by gcongr
    _ = C k * a k * ((L : ℝ) + 1) ^ d * ρ ^ L := by ring

theorem potential_ext (m Q R : ℕ) (hQ : 1 ≤ Q) (hR : R < 2 ^ m) :
    potential M₀ M₁ a (2 ^ m * Q + R) =
      potential M₀ M₁ a Q + ∑ j ∈ Finset.univ.erase 0, lowMat M₀ M₁ m R 0 j * state M₀ M₁ a Q j := by
  unfold potential
  rw [state_pow_mul_add _ _ _ hQ hR, mulVec, dotProduct,
    ← Finset.add_sum_erase _ _ (Finset.mem_univ 0), lowMat_diag hF, hF.2.2.2.2.2.1, one_pow,
    one_mul]

theorem potential_le_ext (m Q R : ℕ) (hQ : 1 ≤ Q) (hR : R < 2 ^ m) :
    potential M₀ M₁ a Q ≤ potential M₀ M₁ a (2 ^ m * Q + R) := by
  rw [potential_ext hF _ _ _ hQ hR]
  have : 0 ≤ ∑ j ∈ Finset.univ.erase 0, lowMat M₀ M₁ m R 0 j * state M₀ M₁ a Q j :=
    Finset.sum_nonneg fun j _ => mul_nonneg (lowMat_nonneg hF _ _ _ _)
      ((state_nonneg_pos hF Q).1 j)
  linarith

theorem osc_bound (ρ : ℝ) (hρ0 : 0 < ρ) (hρ1 : ρ < 1)
    (hcon : ∀ j, j ≠ 0 → Obs M₀ M₁ j → M₀ j j ≤ ρ) :
    ∃ K, 0 ≤ K ∧ ∀ m Q R, 1 ≤ Q → R < 2 ^ m →
      potential M₀ M₁ a (2 ^ m * Q + R) ≤
        potential M₀ M₁ a Q + K * ((Nat.log 2 Q : ℝ) + 1) ^ d * ρ ^ Nat.log 2 Q := by
  classical
  have hB := fun j => row0_bounded hF ρ hρ0.le hρ1 hcon j
  choose B hB0 hB using hB
  have hex : ∀ j : Fin (d + 1), ∃ C, 0 ≤ C ∧ (j ≠ 0 → Obs M₀ M₁ j → ∀ Y, 1 ≤ Y →
      state M₀ M₁ a Y j ≤ C * ((Nat.log 2 Y : ℝ) + 1) ^ d * ρ ^ Nat.log 2 Y) := by
    intro j
    by_cases h : j ≠ 0 ∧ Obs M₀ M₁ j
    · obtain ⟨C, hC0, hC⟩ := col_decay hF ρ hρ0 hcon j h.1 h.2
      exact ⟨C, hC0, fun _ _ => hC⟩
    · exact ⟨0, le_rfl, fun h1 h2 => absurd ⟨h1, h2⟩ h⟩
  choose C hC0 hC using hex
  refine ⟨∑ j, B j * C j, Finset.sum_nonneg fun j _ => mul_nonneg (hB0 j) (hC0 j),
    fun m Q R hQ hR => ?_⟩
  rw [potential_ext hF _ _ _ hQ hR]
  set L := Nat.log 2 Q
  have hP : 0 ≤ ((L : ℝ) + 1) ^ d * ρ ^ L := by positivity
  have hterm : ∀ j ∈ Finset.univ.erase (0 : Fin (d + 1)),
      lowMat M₀ M₁ m R 0 j * state M₀ M₁ a Q j ≤ B j * C j * (((L : ℝ) + 1) ^ d * ρ ^ L) := by
    intro j hj
    have hj0 : j ≠ 0 := Finset.ne_of_mem_erase hj
    by_cases hob : Obs M₀ M₁ j
    · have h1 := hB j m R
      have h2 := hC j hj0 hob Q hQ
      have h3 := lowMat_nonneg hF m R 0 j
      have h4 := (state_nonneg_pos hF Q).1 j
      calc lowMat M₀ M₁ m R 0 j * state M₀ M₁ a Q j
          ≤ B j * (C j * ((L : ℝ) + 1) ^ d * ρ ^ L) := mul_le_mul h1 h2 h4 (hB0 j)
        _ = B j * C j * (((L : ℝ) + 1) ^ d * ρ ^ L) := by ring
    · have h0 : lowMat M₀ M₁ m R 0 j = 0 :=
        le_antisymm (not_lt.1 fun hp => hob ⟨m, R, hp⟩) (lowMat_nonneg hF _ _ _ _)
      rw [h0, zero_mul]
      exact mul_nonneg (mul_nonneg (hB0 j) (hC0 j)) hP
  have hs := Finset.sum_le_sum hterm
  have hs2 : ∑ j ∈ Finset.univ.erase (0 : Fin (d + 1)), B j * C j * (((L : ℝ) + 1) ^ d * ρ ^ L) ≤
      (∑ j, B j * C j) * (((L : ℝ) + 1) ^ d * ρ ^ L) := by
    rw [← Finset.sum_mul]
    exact mul_le_mul_of_nonneg_right (Finset.sum_le_sum_of_subset_of_nonneg
      (Finset.erase_subset _ _) (fun j _ _ => mul_nonneg (hB0 j) (hC0 j))) hP
  have : (∑ j, B j * C j) * (((L : ℝ) + 1) ^ d * ρ ^ L) =
      (∑ j, B j * C j) * ((L : ℝ) + 1) ^ d * ρ ^ L := by ring
  linarith

end Contracting

/-! ## Density of the ratios `2^z / 3^k` -/

theorem log_ratio_ne (k : ℤ) (j : ℤ) (hk : 0 < k) :
    (k : ℝ) * (Real.log 3 / Real.log 2) - j ≠ 0 := by
  intro h
  have hl2 : 0 < Real.log 2 := Real.log_pos (by norm_num)
  have e : (k : ℝ) * Real.log 3 = (j : ℝ) * Real.log 2 := by
    field_simp at h; linarith
  obtain ⟨kn, rfl⟩ : ∃ kn : ℕ, k = kn := ⟨k.toNat, by omega⟩
  have hkn : 1 ≤ kn := by exact_mod_cast hk
  have e2 : Real.log ((3 : ℝ) ^ kn) = Real.log ((2 : ℝ) ^ j) := by
    rw [Real.log_pow, Real.log_zpow]; exact_mod_cast e
  have e3 : (3 : ℝ) ^ kn = (2 : ℝ) ^ j :=
    Real.log_injOn_pos (by simp) (by simp; positivity) e2
  rcases le_or_gt j 0 with hj | hj
  · have h1 : (2 : ℝ) ^ j ≤ 1 := zpow_le_one_of_nonpos₀ (by norm_num) hj
    have h2 : (3 : ℝ) ≤ 3 ^ kn := by
      calc (3 : ℝ) = 3 ^ 1 := by norm_num
        _ ≤ 3 ^ kn := pow_le_pow_right₀ (by norm_num) hkn
    linarith
  · obtain ⟨jn, rfl⟩ : ∃ jn : ℕ, j = jn := ⟨j.toNat, by omega⟩
    have hjn : 1 ≤ jn := by exact_mod_cast hj
    rw [zpow_natCast] at e3
    have e4 : (3 : ℕ) ^ kn = 2 ^ jn := by exact_mod_cast e3
    have h3 : (3 ^ kn) % 2 = 1 := by
      rw [Nat.pow_mod]; norm_num
    have h4 : (2 ^ jn) % 2 = 0 := by
      obtain ⟨t, rfl⟩ : ∃ t, jn = t + 1 := ⟨jn - 1, by omega⟩
      rw [pow_succ, Nat.mul_mod_left]
    rw [e4] at h3; omega

/-- Every open interval of positive reals contains a ratio `2^z / 3^k`. -/
theorem exists_two_zpow_div_three_pow (α β : ℝ) (hα : 0 < α) (hαβ : α < β) :
    ∃ k : ℕ, ∃ z : ℤ, α < (2 : ℝ) ^ z / 3 ^ k ∧ (2 : ℝ) ^ z / 3 ^ k < β := by
  have hl2 : 0 < Real.log 2 := Real.log_pos (by norm_num)
  set θ := Real.log 3 / Real.log 2
  set A := Real.log α / Real.log 2
  set B := Real.log β / Real.log 2
  have hAB : A < B := by
    apply div_lt_div_of_pos_right _ hl2
    exact Real.log_lt_log hα hαβ
  -- reduce to the exponent `z - k θ`
  have key : ∀ (k : ℕ) (z : ℤ), A < (z : ℝ) - k * θ → (z : ℝ) - k * θ < B →
      α < (2 : ℝ) ^ z / 3 ^ k ∧ (2 : ℝ) ^ z / 3 ^ k < β := by
    intro k z h1 h2
    have h2z : (2 : ℝ) ^ z = Real.exp (z * Real.log 2) := by
      rw [← Real.log_zpow, Real.exp_log (by positivity)]
    have h3k : (3 : ℝ) ^ k = Real.exp (k * Real.log 3) := by
      rw [← Real.log_pow, Real.exp_log (by positivity)]
    have e : (2 : ℝ) ^ z / 3 ^ k = Real.exp (Real.log 2 * ((z : ℝ) - k * θ)) := by
      rw [h2z, h3k, ← Real.exp_sub]; congr 1; simp only [θ]; field_simp
    rw [e]
    constructor
    · rw [← Real.exp_log hα]
      apply Real.exp_lt_exp.2
      have : Real.log α = Real.log 2 * A := by simp only [A]; field_simp
      rw [this]; exact mul_lt_mul_of_pos_left h1 hl2
    · rw [← Real.exp_log (hα.trans hαβ)]
      apply Real.exp_lt_exp.2
      have : Real.log β = Real.log 2 * B := by simp only [B]; field_simp
      rw [this]; exact mul_lt_mul_of_pos_left h2 hl2
  -- Dirichlet approximation
  obtain ⟨n, hn⟩ : ∃ n : ℕ, 1 / ((n : ℝ) + 1) < B - A := by
    obtain ⟨n, hn⟩ := exists_nat_gt (1 / (B - A))
    refine ⟨n, ?_⟩
    rw [div_lt_iff₀ (by positivity)]
    rw [div_lt_iff₀ (by linarith)] at hn
    nlinarith
  obtain ⟨j, k0, hk0, -, hjk⟩ := Real.exists_int_int_abs_mul_sub_le θ (n := n + 1) (by omega)
  set g : ℝ := (j : ℝ) - k0 * θ with hg_def
  have hg0 : g ≠ 0 := by
    intro h; apply log_ratio_ne k0 j hk0; linarith
  have hgB : |g| < B - A := by
    have : |g| = |(k0 : ℝ) * θ - j| := by rw [hg_def, abs_sub_comm]
    rw [this]
    refine lt_of_le_of_lt hjk ?_
    refine lt_of_le_of_lt ?_ hn
    apply one_div_le_one_div_of_le (by positivity); push_cast; linarith
  obtain ⟨k0n, rfl⟩ : ∃ k0n : ℕ, k0 = k0n := ⟨k0.toNat, by omega⟩
  have e : ∀ (M : ℕ) (w : ℤ),
      ((M * j + w : ℤ) : ℝ) - ((M * k0n : ℕ) : ℝ) * θ = M * g + w := by
    intro M w; rw [hg_def]; push_cast; ring
  rcases lt_or_gt_of_ne hg0 with hneg | hpos
  · -- negative step
    have hng : 0 < -g := by linarith
    have habs : -g < B - A := by rw [abs_of_neg hneg] at hgB; exact hgB
    set w : ℤ := ⌈B⌉
    have hwB : 0 ≤ (w : ℝ) - B := by simp only [w]; linarith [Int.le_ceil B]
    set M : ℕ := ⌊((w : ℝ) - B) / (-g)⌋₊ + 1
    have hM1 : ((w : ℝ) - B) / (-g) < M := by
      simp only [M]; push_cast; exact Nat.lt_floor_add_one _
    have hM2 : (M : ℝ) - 1 ≤ ((w : ℝ) - B) / (-g) := by
      simp only [M]; push_cast
      have := Nat.floor_le (a := ((w : ℝ) - B) / (-g)) (div_nonneg hwB hng.le)
      linarith
    have h1 := (div_lt_iff₀ hng).1 hM1
    have h2 := (le_div_iff₀ hng).1 hM2
    refine ⟨M * k0n, M * j + w, key _ _ ?_ ?_⟩
    · rw [e]; nlinarith
    · rw [e]; nlinarith
  · -- positive step
    have habs : g < B - A := by rw [abs_of_pos hpos] at hgB; exact hgB
    set w : ℤ := ⌊A⌋
    have hwA : 0 ≤ A - w := by simp only [w]; linarith [Int.floor_le A]
    set M : ℕ := ⌊(A - w) / g⌋₊ + 1
    have hM1 : (A - w) / g < M := by
      simp only [M]; push_cast; exact Nat.lt_floor_add_one _
    have hM2 : (M : ℝ) - 1 ≤ (A - w) / g := by
      simp only [M]; push_cast
      have := Nat.floor_le (a := (A - w) / g) (div_nonneg hwA hpos.le)
      linarith
    have h1 := (div_lt_iff₀ hpos).1 hM1
    have h2 := (le_div_iff₀ hpos).1 hM2
    refine ⟨M * k0n, M * j + w, key _ _ ?_ ?_⟩
    · rw [e]; nlinarith
    · rw [e]; nlinarith

/-! ## Uniform convergence of a contracting potential -/

theorem allOdd_ge_two (k Q : ℕ) (hQ : 2 ≤ Q) (i : ℕ) (hi : i < k) :
    2 ≤ collatzT^[i] (2 ^ k * Q - 1) := by
  rw [collatzT_iter_allOdd _ _ (by omega) i hi.le]
  have h1 : 1 ≤ 3 ^ i := Nat.one_le_pow _ _ (by norm_num)
  have h2 : 1 ≤ 2 ^ (k - i) := Nat.one_le_two_pow
  have : 2 ≤ 3 ^ i * 2 ^ (k - i) * Q := by
    calc 2 ≤ 1 * 1 * Q := by omega
      _ ≤ 3 ^ i * 2 ^ (k - i) * Q := Nat.mul_le_mul (Nat.mul_le_mul h1 h2) le_rfl
  have : 4 ≤ 3 ^ i * 2 ^ (k - i) * Q := by
    have h3 : 2 ≤ 3 ^ i * 2 ^ (k - i) := by
      obtain ⟨t, ht⟩ : ∃ t, k - i = t + 1 := ⟨k - i - 1, by omega⟩
      rw [ht, pow_succ]
      have : 1 ≤ 3 ^ i * 2 ^ t := Nat.one_le_iff_ne_zero.2 (by positivity)
      nlinarith
    calc 4 = 2 * 2 := by norm_num
      _ ≤ 3 ^ i * 2 ^ (k - i) * Q := Nat.mul_le_mul h3 hQ
  omega

/-- Comparison through an all-odd segment: any prefix `V` is dominated
by any prefix `U`, up to the oscillation `f U` of extensions of `U`. -/
theorem potential_le_cross (hF : IsFamily M₀ M₁ a)
    (hD : ∀ n, 2 ≤ n → potential M₀ M₁ a (collatzT n) ≤ potential M₀ M₁ a n)
    (f : ℕ → ℝ)
    (hosc : ∀ m Q R, 1 ≤ Q → R < 2 ^ m →
      potential M₀ M₁ a (2 ^ m * Q + R) ≤ potential M₀ M₁ a Q + f Q)
    (U V : ℕ) (hU : 1 ≤ U) (hV : 1 ≤ V) :
    potential M₀ M₁ a V ≤ potential M₀ M₁ a U + f U := by
  set V' := 2 ^ (2 * U + 2) * V with hV'_def
  have hV'ge : 2 * U + 2 ≤ V' := by
    have := Nat.lt_two_pow_self (n := 2 * U + 2)
    calc 2 * U + 2 ≤ 2 ^ (2 * U + 2) := this.le
      _ ≤ V' := Nat.le_mul_of_pos_right _ hV
  have hV'1 : 1 ≤ V' := by omega
  have hVV' : potential M₀ M₁ a V ≤ potential M₀ M₁ a V' := by
    have := potential_le_ext hF (2 * U + 2) V 0 hV (by positivity)
    simpa [hV'_def] using this
  have hUr : (1 : ℝ) ≤ U := by exact_mod_cast hU
  have hVr : (2 * (U : ℝ) + 2) ≤ V' := by exact_mod_cast hV'ge
  set α : ℝ := ((U : ℝ) + 1 / 4) / V'
  set β : ℝ := ((U : ℝ) + 3 / 4) / ((V' : ℝ) + 1)
  have hV'pos : (0 : ℝ) < V' := by linarith
  have hα : 0 < α := by positivity
  have hαβ : α < β := by
    rw [div_lt_div_iff₀ hV'pos (by linarith)]
    nlinarith
  obtain ⟨k, z, h1, h2⟩ := exists_two_zpow_div_three_pow α β hα hαβ
  set t : ℕ := 2 * V' + 2 + z.natAbs with ht_def
  have hzt : 0 ≤ z + t := by
    simp only [ht_def]; push_cast
    have := neg_abs_le z; linarith
  set e : ℕ := (z + t).toNat with he_def
  have he : (2 : ℝ) ^ e = 2 ^ z * 2 ^ t := by
    rw [← zpow_natCast, he_def, Int.toNat_of_nonneg hzt, zpow_add₀ (by norm_num),
      zpow_natCast]
  have h3k : (0 : ℝ) < 3 ^ k := by positivity
  have h2t4 : (4 : ℝ) ≤ 2 ^ t := by
    have : 2 ≤ t := by simp only [ht_def]; omega
    calc (4 : ℝ) = 2 ^ 2 := by norm_num
      _ ≤ 2 ^ t := pow_le_pow_right₀ (by norm_num) this
  have h2tV : 2 * (V' : ℝ) ≤ 2 ^ t := by
    have : 2 * V' < 2 ^ t := by
      calc 2 * V' < t := by simp only [ht_def]; omega
        _ < 2 ^ t := Nat.lt_two_pow_self
    exact_mod_cast this.le
  -- the three real inequalities
  have hzlow : ((U : ℝ) + 1 / 4) * 3 ^ k < 2 ^ z * V' := by
    have := (div_lt_div_iff₀ hV'pos h3k).1 h1; linarith
  have hzhigh : 2 ^ z * ((V' : ℝ) + 1) < ((U : ℝ) + 3 / 4) * 3 ^ k := by
    have := (div_lt_div_iff₀ h3k (by linarith)).1 h2; linarith
  have h2tpos : (0 : ℝ) < 2 ^ t := by positivity
  have hb : (3 : ℝ) ^ k * 2 ^ t * U + 3 ^ k < 2 ^ e * V' := by
    rw [he]
    have := mul_lt_mul_of_pos_right hzlow h2tpos
    nlinarith
  have hc : (2 : ℝ) ^ e * V' + 2 ^ e < 3 ^ k * 2 ^ t * (U + 1) - 3 ^ k := by
    rw [he]
    have := mul_lt_mul_of_pos_right hzhigh h2tpos
    nlinarith
  have ha : (3 : ℝ) ^ k + 1 ≤ 2 ^ e := by
    rw [he]
    have h4 : (2 : ℝ) ^ z * V' * 2 ^ t > ((U : ℝ) + 1 / 4) * 3 ^ k * 2 ^ t :=
      mul_lt_mul_of_pos_right hzlow h2tpos
    have h5 : ((U : ℝ) + 1 / 4) * 3 ^ k * 2 ^ t ≥ 3 ^ k * (2 * V') := by
      have : (1 : ℝ) * (2 * V') ≤ ((U : ℝ) + 1 / 4) * 2 ^ t := by nlinarith
      nlinarith
    have h6 : (1 : ℝ) ≤ 3 ^ k := one_le_pow₀ (by norm_num)
    have h7 : (2 : ℝ) ^ z * 2 ^ t * V' > 3 ^ k * 2 * V' := by nlinarith
    have h8 : (2 : ℝ) ^ z * 2 ^ t > 3 ^ k * 2 := by
      by_contra hh; push_neg at hh; nlinarith
    linarith
  -- convert to ℕ
  have hbN : 3 ^ k * 2 ^ t * U + 3 ^ k < 2 ^ e * V' := by exact_mod_cast hb
  have hcN : 2 ^ e * V' + 2 ^ e < 3 ^ k * 2 ^ t * (U + 1) - 3 ^ k := by
    have h0 : 3 ^ k ≤ 3 ^ k * 2 ^ t * (U + 1) := by
      calc 3 ^ k = 3 ^ k * 1 * 1 := by ring
        _ ≤ 3 ^ k * 2 ^ t * (U + 1) :=
          Nat.mul_le_mul (Nat.mul_le_mul le_rfl Nat.one_le_two_pow) (by omega)
    have : ((2 ^ e * V' + 2 ^ e : ℕ) : ℝ) < ((3 ^ k * 2 ^ t * (U + 1) - 3 ^ k : ℕ) : ℝ) := by
      rw [Nat.cast_sub h0]; push_cast; linarith
    exact_mod_cast this
  have haN : 3 ^ k + 1 ≤ 2 ^ e := by exact_mod_cast ha
  -- the multiple of 3^k in the target window
  set Q := (2 ^ e * V' + 3 ^ k) / 3 ^ k with hQ_def
  have h3kN : 0 < 3 ^ k := by positivity
  have hy1 : 2 ^ e * V' + 1 ≤ 3 ^ k * Q := by
    have := Nat.div_add_mod (2 ^ e * V' + 3 ^ k) (3 ^ k)
    have := Nat.mod_lt (2 ^ e * V' + 3 ^ k) h3kN
    rw [← hQ_def] at *; omega
  have hy2 : 3 ^ k * Q ≤ 2 ^ e * V' + 3 ^ k := by
    have := Nat.div_mul_le_self (2 ^ e * V' + 3 ^ k) (3 ^ k)
    rw [← hQ_def] at this; linarith
  have hQ1 : 2 ^ t * U + 1 ≤ Q := by
    by_contra hh; push_neg at hh
    have : 3 ^ k * Q ≤ 3 ^ k * (2 ^ t * U) := Nat.mul_le_mul_left _ (by omega)
    nlinarith
  have hQ2 : Q + 1 ≤ 2 ^ t * (U + 1) := by
    by_contra hh; push_neg at hh
    have : 3 ^ k * (2 ^ t * (U + 1)) ≤ 3 ^ k * Q := Nat.mul_le_mul_left _ (by omega)
    have : 3 ^ k * 2 ^ t * (U + 1) - 3 ^ k ≤ 3 ^ k * 2 ^ t * (U + 1) := Nat.sub_le _ _
    nlinarith
  have hQ2' : 2 ≤ Q := by
    have : 1 ≤ 2 ^ t * U := Nat.one_le_iff_ne_zero.2 (by positivity)
    omega
  -- source side: prefix U
  clear_value Q
  obtain ⟨X, hX⟩ : ∃ X, Q = 2 ^ t * U + 1 + X := ⟨Q - (2 ^ t * U + 1), by omega⟩
  have h2k : 1 ≤ 2 ^ k := Nat.one_le_two_pow
  have hsrc : 2 ^ k * Q - 1 = 2 ^ (k + t) * U + (2 ^ k * X + 2 ^ k - 1) := by
    have eq1 : 2 ^ k * (2 ^ t * U + 1 + X) = 2 ^ k * 2 ^ t * U + 2 ^ k * X + 2 ^ k := by ring
    rw [hX, pow_add 2 k t, eq1, Nat.add_assoc, Nat.add_sub_assoc (by omega)]
  have hRlt : 2 ^ k * X + 2 ^ k - 1 < 2 ^ (k + t) := by
    have hX1 : X + 1 ≤ 2 ^ t := by
      have : 2 ^ t * (U + 1) = 2 ^ t * U + 2 ^ t := by ring
      omega
    have : 2 ^ k * (X + 1) ≤ 2 ^ k * 2 ^ t := Nat.mul_le_mul_left _ hX1
    rw [pow_add 2 k t]
    have e3 : 2 ^ k * (X + 1) = 2 ^ k * X + 2 ^ k := by ring
    omega
  have hn := hosc (k + t) U _ hU hRlt
  rw [← hsrc] at hn
  -- image side: prefix V'
  have hseg := descent_iter hD (2 ^ k * Q - 1) k (allOdd_ge_two k Q hQ2')
  rw [collatzT_iter_allOdd _ _ (by omega) _ le_rfl, Nat.sub_self, pow_zero, mul_one] at hseg
  have himg : 3 ^ k * Q - 1 = 2 ^ e * V' + (3 ^ k * Q - 1 - 2 ^ e * V') := by omega
  have hR'lt : 3 ^ k * Q - 1 - 2 ^ e * V' < 2 ^ e := by omega
  have hV'img := potential_le_ext hF e V' _ hV'1 hR'lt
  rw [← himg] at hV'img
  linarith

/-! ## Prescribed-suffix expanding segments -/

/-- Parity coding: the first `s` steps of `2^s Y + r` follow those of `r`. -/
theorem collatzT_iter_pow_mul_add (s Y r i : ℕ) (hi : i ≤ s) :
    collatzT^[i] (2 ^ s * Y + r) = 3 ^ oddSteps r i * 2 ^ (s - i) * Y + collatzT^[i] r := by
  induction i with
  | zero => simp [oddSteps]
  | succ i ih =>
    rw [Function.iterate_succ_apply', Function.iterate_succ_apply', ih (by omega)]
    obtain ⟨t, ht⟩ : ∃ t, s - i = t + 1 := ⟨s - i - 1, by omega⟩
    have hst : s - (i + 1) = t := by omega
    have hodd : oddSteps r (i + 1) = oddSteps r i + collatzT^[i] r % 2 := by
      simp [oddSteps, Finset.sum_range_succ, parityVec]
    have key : ∀ (o x t : ℕ), collatzT (3 ^ o * 2 ^ (t + 1) * Y + x) =
        3 ^ (o + x % 2) * 2 ^ t * Y + collatzT x := by
      intro o x t
      have e1 : 3 ^ o * 2 ^ (t + 1) * Y + x = 2 * (3 ^ o * 2 ^ t * Y) + x := by ring
      rw [e1]
      rcases Nat.mod_two_eq_zero_or_one x with hx | hx
      · rw [collatzT_of_even (by omega), collatzT_of_even hx, hx, add_zero]; omega
      · rw [collatzT_of_odd (by omega), collatzT_of_odd hx, hx]
        have e2 : 3 ^ (o + 1) * 2 ^ t * Y = 3 * (3 ^ o * 2 ^ t * Y) := by ring
        rw [e2]; omega
    rw [hodd, hst, ht, key]

/-- A segment whose source ends with the binary digits `R0` (`s0` of
them), continued by `m` odd steps: the source `2^s0 Y + R0` has
`2^m ≤ Y < 2^(m+1)`, the segment stays at least 2, and its image is
at least `2 * 3^m - 1`. -/
theorem suffix_segment (s0 R0 m : ℕ) (hm : 1 ≤ m) :
    ∃ Y N L, 2 ^ m ≤ Y ∧ Y < 2 ^ (m + 1) ∧ 2 * 3 ^ m - 1 ≤ N ∧
      collatzT^[L] (2 ^ s0 * Y + R0) = N ∧
      ∀ i, i < L → 2 ≤ collatzT^[i] (2 ^ s0 * Y + R0) := by
  set o := oddSteps R0 s0
  set c := collatzT^[s0] R0
  obtain ⟨u, hu_lt, hu⟩ := Nat.exists_mul_mod_eq_of_coprime ((2 ^ m - (c + 1) % 2 ^ m) % 2 ^ m)
    (Nat.Coprime.pow o m (by norm_num : Nat.Coprime 3 2)) (by positivity : 2 ^ m ≠ 0)
  set Y := 2 ^ m + u
  have hY1 : 2 ^ m ≤ Y := Nat.le_add_right _ _
  have hY2 : Y < 2 ^ (m + 1) := by rw [pow_succ]; omega
  have hX : collatzT^[s0] (2 ^ s0 * Y + R0) = 3 ^ o * Y + c := by
    rw [collatzT_iter_pow_mul_add _ _ _ _ le_rfl, Nat.sub_self, pow_zero, mul_one]
  have hdvd : 2 ^ m ∣ 3 ^ o * Y + c + 1 := by
    have hc := Nat.div_add_mod (c + 1) (2 ^ m)
    have hu' := Nat.div_add_mod (3 ^ o * u) (2 ^ m)
    rw [Nat.mod_mod] at hu
    rw [hu] at hu'
    set q := (c + 1) % 2 ^ m
    set A := 3 ^ o * u / 2 ^ m
    set B := (c + 1) / 2 ^ m
    have hq : q < 2 ^ m := Nat.mod_lt _ (by positivity)
    have hYe : 3 ^ o * Y = 2 ^ m * 3 ^ o + 3 ^ o * u := by simp only [Y]; ring
    rcases Nat.eq_zero_or_pos q with h0 | h0
    · rw [h0, Nat.sub_zero, Nat.mod_self] at hu'
      simp only [add_zero] at hu'
      refine ⟨3 ^ o + A + B, ?_⟩
      have e : 2 ^ m * (3 ^ o + A + B) = 2 ^ m * 3 ^ o + 2 ^ m * A + 2 ^ m * B := by ring
      rw [e, hYe]; omega
    · rw [Nat.mod_eq_of_lt (by omega : 2 ^ m - q < 2 ^ m)] at hu'
      refine ⟨3 ^ o + A + B + 1, ?_⟩
      have e : 2 ^ m * (3 ^ o + A + B + 1) =
          2 ^ m * 3 ^ o + 2 ^ m * A + 2 ^ m * B + 2 ^ m := by ring
      rw [e, hYe]; omega
  obtain ⟨W, hW⟩ := hdvd
  have h3o : 1 ≤ 3 ^ o := Nat.one_le_pow _ _ (by norm_num)
  have hW2 : 2 ≤ W := by
    have : 2 ^ m ≤ 3 ^ o * Y := le_trans hY1 (Nat.le_mul_of_pos_left _ h3o)
    by_contra hh; push_neg at hh
    have : 2 ^ m * W ≤ 2 ^ m * 1 := Nat.mul_le_mul_left _ (by omega)
    omega
  have hXW : 3 ^ o * Y + c = 2 ^ m * W - 1 := by omega
  refine ⟨Y, 3 ^ m * W - 1, s0 + m, hY1, hY2, ?_, ?_, ?_⟩
  · have : 3 ^ m * 2 ≤ 3 ^ m * W := Nat.mul_le_mul_left _ hW2
    omega
  · rw [add_comm s0 m, Function.iterate_add_apply, hX, hXW,
      collatzT_iter_allOdd _ _ (by omega) _ le_rfl, Nat.sub_self, pow_zero, mul_one]
  · intro i hi
    rcases lt_or_ge i s0 with his | his
    · rw [collatzT_iter_pow_mul_add _ _ _ _ his.le]
      have : 2 ^ m ≤ 3 ^ oddSteps R0 i * 2 ^ (s0 - i) * Y := by
        calc 2 ^ m ≤ Y := hY1
          _ ≤ 3 ^ oddSteps R0 i * 2 ^ (s0 - i) * Y := Nat.le_mul_of_pos_left _ (by positivity)
      have : 2 ≤ 2 ^ m := by
        calc 2 = 2 ^ 1 := by norm_num
          _ ≤ 2 ^ m := Nat.pow_le_pow_right (by norm_num) hm
      omega
    · obtain ⟨i', rfl⟩ : ∃ i', i = s0 + i' := ⟨i - s0, by omega⟩
      rw [add_comm s0 i', Function.iterate_add_apply, hX, hXW]
      exact allOdd_ge_two m W hW2 i' (by omega)

/-- Absorbing a polynomial factor into a slightly larger ratio. -/
theorem poly_absorb (d : ℕ) (ρ ρ₁ : ℝ) (hρ : 0 < ρ) (hρρ₁ : ρ < ρ₁) :
    ∃ C, ∀ ℓ : ℕ, ((ℓ : ℝ) + 1) ^ d * ρ ^ ℓ ≤ C * ρ₁ ^ ℓ := by
  have hρ₁ : 0 < ρ₁ := hρ.trans hρρ₁
  set r := ρ / ρ₁
  have hr : |r| < 1 := by
    rw [abs_of_pos (by positivity)]; exact (div_lt_one hρ₁).2 hρρ₁
  have ht := (tendsto_pow_const_mul_const_pow_of_abs_lt_one d hr).comp
    (Filter.tendsto_add_atTop_nat 1)
  obtain ⟨C, hC⟩ := ht.bddAbove_range
  refine ⟨C / r, fun ℓ => ?_⟩
  have h1 := hC ⟨ℓ, rfl⟩
  simp only [Function.comp, Nat.cast_add, Nat.cast_one] at h1
  have hr0 : 0 < r := by positivity
  have e0 : r ^ ℓ * ρ₁ ^ ℓ = ρ ^ ℓ := by
    rw [← mul_pow, div_mul_cancel₀ _ hρ₁.ne']
  have e : ((ℓ : ℝ) + 1) ^ d * ρ ^ ℓ = (((ℓ : ℝ) + 1) ^ d * r ^ (ℓ + 1)) / r * ρ₁ ^ ℓ := by
    rw [← e0, pow_succ]; field_simp
  rw [e]
  gcongr

/-! ## The contracting case concluded -/

theorem reach_mono (hF : IsFamily M₀ M₁ a) (h h' : Fin (d + 1) → ℝ) (hh : ∀ i, 0 ≤ h i)
    (hh' : ∀ i, 0 ≤ h' i) (hsupp : ∀ j, 0 < h j → 0 < h' j) (k : Fin (d + 1)) :
    Reach M₀ M₁ h k → Reach M₀ M₁ h' k := by
  rintro ⟨m, R, hp⟩
  refine ⟨m, R, ?_⟩
  rw [vecMul, dotProduct] at hp ⊢
  obtain ⟨j, -, hj⟩ := Finset.exists_lt_of_sum_lt (by simpa using hp :
    ∑ j, (0 : ℝ) < ∑ j, h j * lowMat M₀ M₁ m R j k)
  have hL : 0 < lowMat M₀ M₁ m R j k := by
    rcases (lowMat_nonneg hF m R j k).lt_or_eq with h1 | h1
    · exact h1
    · rw [← h1, mul_zero] at hj; exact absurd hj (lt_irrefl _)
  have hhj : 0 < h j := by
    rcases (hh j).lt_or_eq with h1 | h1
    · exact h1
    · rw [← h1, zero_mul] at hj; exact absurd hj (lt_irrefl _)
  exact lt_of_lt_of_le (mul_pos (hsupp j hhj) hL)
    (Finset.single_le_sum (f := fun i => h' i * lowMat M₀ M₁ m R i k)
      (fun i _ => mul_nonneg (hh' i) (lowMat_nonneg hF _ _ _ _)) (Finset.mem_univ j))

theorem reach_extract (hF : IsFamily M₀ M₁ a) (h : Fin (d + 1) → ℝ) (hh : ∀ i, 0 ≤ h i)
    (k : Fin (d + 1)) (hk : Reach M₀ M₁ h k) :
    ∃ j m R, 0 < h j ∧ 0 < lowMat M₀ M₁ m R j k := by
  obtain ⟨m, R, hp⟩ := hk
  rw [vecMul, dotProduct] at hp
  obtain ⟨j, -, hj⟩ := Finset.exists_lt_of_sum_lt (by simpa using hp :
    ∑ j, (0 : ℝ) < ∑ j, h j * lowMat M₀ M₁ m R j k)
  refine ⟨j, m, R, ?_, ?_⟩
  · rcases (hh j).lt_or_eq with h1 | h1
    · exact h1
    · rw [← h1, zero_mul] at hj; exact absurd hj (lt_irrefl _)
  · rcases (lowMat_nonneg hF m R j k).lt_or_eq with h1 | h1
    · exact h1
    · rw [← h1, mul_zero] at hj; exact absurd hj (lt_irrefl _)

theorem caseContracting (hF : IsFamily M₀ M₁ a)
    (hD : ∀ n, 2 ≤ n → potential M₀ M₁ a (collatzT n) ≤ potential M₀ M₁ a n)
    (hcon : ∀ j, j ≠ 0 → Obs M₀ M₁ j → M₀ j j < 1) :
    ∀ j, j ≠ 0 → M₀ 0 j = 0 ∧ M₁ 0 j = 0 := by
  classical
  obtain ⟨ρ, hρ0, hρ1, hρ⟩ : ∃ ρ : ℝ, 0 < ρ ∧ ρ < 1 ∧
      ∀ j, j ≠ 0 → Obs M₀ M₁ j → M₀ j j ≤ ρ := by
    by_cases hS : (Finset.univ.filter fun j : Fin (d + 1) => j ≠ 0 ∧ Obs M₀ M₁ j).Nonempty
    · obtain ⟨j0, hj0S, hmax⟩ := Finset.exists_max_image _ (fun j => M₀ j j) hS
      have hj0 := (Finset.mem_filter.1 hj0S).2
      refine ⟨max (M₀ j0 j0) (1 / 2), by positivity,
        max_lt (hcon j0 hj0.1 hj0.2) (by norm_num), fun j hj ho => ?_⟩
      exact le_max_of_le_left (hmax j (by simp [hj, ho]))
    · refine ⟨1 / 2, by norm_num, by norm_num, fun j hj ho => absurd ⟨j, by simp [hj, ho]⟩ hS⟩
  obtain ⟨K, hK0, hosc⟩ := osc_bound hF ρ hρ0 hρ1 hρ
  set f : ℕ → ℝ := fun Q => K * ((Nat.log 2 Q : ℝ) + 1) ^ d * ρ ^ Nat.log 2 Q with hf_def
  have hcross := potential_le_cross hF hD f (fun m Q R hQ hR => hosc m Q R hQ hR)
  -- the oscillation tends to zero
  have hf0 : ∀ δ > 0, ∃ L0 : ℕ, ∀ Q, L0 ≤ Nat.log 2 Q → f Q ≤ δ := by
    intro δ hδ
    obtain ⟨C1, hC1⟩ := poly_absorb d ρ ((ρ + 1) / 2) hρ0 (by linarith)
    have hρ' : (ρ + 1) / 2 < 1 := by linarith
    have hC1' : 0 ≤ C1 := by
      have := hC1 0; simp at this; linarith
    obtain ⟨L0, hL0⟩ := exists_pow_lt_of_lt_one (show 0 < δ / (K * C1 + 1) by positivity) hρ'
    refine ⟨L0, fun Q hQ => ?_⟩
    simp only [hf_def]
    have h1 := hC1 (Nat.log 2 Q)
    have h2 : ((ρ + 1) / 2) ^ Nat.log 2 Q ≤ ((ρ + 1) / 2) ^ L0 :=
      pow_le_pow_of_le_one (by positivity) hρ'.le hQ
    have h3 : K * C1 * ((ρ + 1) / 2) ^ L0 ≤ (K * C1 + 1) * (δ / (K * C1 + 1)) := by
      have : 0 ≤ ((ρ + 1) / 2) ^ L0 := by positivity
      nlinarith [mul_nonneg hK0 hC1']
    rw [mul_div_cancel₀ _ (by positivity)] at h3
    calc K * ((Nat.log 2 Q : ℝ) + 1) ^ d * ρ ^ Nat.log 2 Q
        = K * (((Nat.log 2 Q : ℝ) + 1) ^ d * ρ ^ Nat.log 2 Q) := by ring
      _ ≤ K * (C1 * ((ρ + 1) / 2) ^ Nat.log 2 Q) := mul_le_mul_of_nonneg_left h1 hK0
      _ ≤ K * (C1 * ((ρ + 1) / 2) ^ L0) := by gcongr
      _ = K * C1 * ((ρ + 1) / 2) ^ L0 := by ring
      _ ≤ δ := h3
  -- the limit value `c`
  set c := sSup (Set.range fun n : ℕ => potential M₀ M₁ a (n + 1)) with hc_def
  have hbdd : BddAbove (Set.range fun n : ℕ => potential M₀ M₁ a (n + 1)) :=
    ⟨potential M₀ M₁ a 1 + f 1, by
      rintro _ ⟨n, rfl⟩; exact hcross 1 (n + 1) le_rfl (by omega)⟩
  have hle_c : ∀ n, 1 ≤ n → potential M₀ M₁ a n ≤ c := by
    intro n hn
    obtain ⟨n', rfl⟩ : ∃ n', n = n' + 1 := ⟨n - 1, by omega⟩
    exact le_csSup hbdd ⟨n', rfl⟩
  have hc_le : ∀ U, 1 ≤ U → c ≤ potential M₀ M₁ a U + f U := by
    intro U hU
    exact csSup_le ⟨_, ⟨0, rfl⟩⟩ (by rintro _ ⟨n, rfl⟩; exact hcross U (n + 1) hU (by omega))
  -- first-row bounds and the support set
  have hBex := fun j => row0_bounded hF ρ hρ0.le hρ1 hρ j
  choose B hB0 hB using hBex
  have hmono : ∀ m k j, lowMat M₀ M₁ m 0 0 j ≤ lowMat M₀ M₁ (k + m) 0 0 j := by
    intro m k j
    have := lowMat_entry_ge hF k m 0 0 0 j
    rw [Nat.zero_div, lowMat_diag hF, hF.2.2.2.2.2.1, one_pow, one_mul] at this
    exact this
  set S := Finset.univ.filter fun j : Fin (d + 1) => j ≠ 0 ∧ ∃ m, 0 < lowMat M₀ M₁ m 0 0 j
  have hwit : ∀ j, ∃ m, j ∈ S → 0 < lowMat M₀ M₁ m 0 0 j := by
    intro j
    by_cases hj : j ∈ S
    · obtain ⟨m, hm⟩ := (Finset.mem_filter.1 hj).2.2
      exact ⟨m, fun _ => hm⟩
    · exact ⟨0, fun h => absurd h hj⟩
  choose mw hmw using hwit
  set m0 := ∑ j, mw j
  have hm0 : ∀ j ∈ S, 0 < lowMat M₀ M₁ m0 0 0 j := by
    intro j hj
    have hle : mw j ≤ m0 := Finset.single_le_sum (f := mw) (fun _ _ => Nat.zero_le _)
      (Finset.mem_univ j)
    have := hmono (mw j) (m0 - mw j) j
    rw [Nat.sub_add_cancel hle] at this
    exact lt_of_lt_of_le (hmw j hj) this
  set hlow : Fin (d + 1) → ℝ := fun j => if j = 0 then 0 else lowMat M₀ M₁ m0 0 0 j
    with hlow_def
  set hup : Fin (d + 1) → ℝ := fun j => if j ∈ S then B j else 0 with hup_def
  have hlow0 : ∀ j, 0 ≤ hlow j := fun j => by
    simp only [hlow_def]; split_ifs
    · exact le_rfl
    · exact lowMat_nonneg hF _ _ _ _
  have hup0 : ∀ j, 0 ≤ hup j := fun j => by
    simp only [hup_def]; split_ifs
    · exact hB0 j
    · exact le_rfl
  -- lower bound of the defect
  have hDlow : ∀ n, 1 ≤ n → hlow ⬝ᵥ state M₀ M₁ a n ≤ c - potential M₀ M₁ a n := by
    intro n hn
    have h1 := hle_c (2 ^ m0 * n + 0) (by have := Nat.one_le_two_pow (n := m0); nlinarith)
    rw [potential_ext hF m0 n 0 hn (by positivity)] at h1
    have h2 : hlow ⬝ᵥ state M₀ M₁ a n =
        ∑ j ∈ Finset.univ.erase 0, lowMat M₀ M₁ m0 0 0 j * state M₀ M₁ a n j := by
      rw [dotProduct, ← Finset.add_sum_erase _ _ (Finset.mem_univ 0)]
      simp only [hlow_def, if_pos rfl, zero_mul, zero_add]
      refine Finset.sum_congr rfl fun j hj => ?_
      rw [if_neg (Finset.ne_of_mem_erase hj)]
    linarith
  -- upper bound of the defect
  have hDup : ∀ n, 1 ≤ n → c - potential M₀ M₁ a n ≤ hup ⬝ᵥ state M₀ M₁ a n := by
    intro n hn
    refine le_of_forall_pos_le_add fun δ hδ => ?_
    obtain ⟨L0, hL0⟩ := hf0 δ hδ
    have hn' : 1 ≤ 2 ^ L0 * n + 0 := by have := Nat.one_le_two_pow (n := L0); nlinarith
    have h1 := hc_le _ hn'
    have hlog : L0 ≤ Nat.log 2 (2 ^ L0 * n + 0) := by
      apply Nat.le_log_of_pow_le (by norm_num); nlinarith
    have h2 := hL0 _ hlog
    rw [potential_ext hF L0 n 0 hn (by positivity)] at h1
    have h3 : ∑ j ∈ Finset.univ.erase 0, lowMat M₀ M₁ L0 0 0 j * state M₀ M₁ a n j ≤
        hup ⬝ᵥ state M₀ M₁ a n := by
      rw [dotProduct]
      refine le_trans ?_ (Finset.sum_le_sum_of_subset_of_nonneg (Finset.erase_subset 0 _)
        (fun j _ _ => mul_nonneg (hup0 j) ((state_nonneg_pos hF n).1 j)))
      refine Finset.sum_le_sum fun j hj => ?_
      have hj0 := Finset.ne_of_mem_erase hj
      have hs := (state_nonneg_pos hF n).1 j
      by_cases hjS : j ∈ S
      · simp only [hup_def, if_pos hjS]
        exact mul_le_mul_of_nonneg_right (hB j L0 0) hs
      · simp only [hup_def, if_neg hjS, zero_mul]
        have : lowMat M₀ M₁ L0 0 0 j ≤ 0 := not_lt.1 fun hp =>
          hjS (Finset.mem_filter.2 ⟨Finset.mem_univ _, hj0, L0, hp⟩)
        nlinarith
    linarith
  -- the empty case: the potential is constant
  by_cases hSe : S = ∅
  · have hup_zero : ∀ j, hup j = 0 := fun j => by simp [hup_def, hSe]
    have hconst : ∀ n, 1 ≤ n → potential M₀ M₁ a n = c := fun n hn => by
      have h1 := hDup n hn
      have h2 : hup ⬝ᵥ state M₀ M₁ a n = 0 := by simp [dotProduct, hup_zero]
      linarith [hle_c n hn]
    exact rows_of_potential hF (by rw [hconst 2 (by norm_num), hconst 1 le_rfl])
      (by rw [hconst 3 (by norm_num), hconst 1 le_rfl])
  exfalso
  have hsupp : ∀ j, 0 < hup j → 0 < hlow j := by
    intro j hj
    simp only [hup_def] at hj
    split_ifs at hj with hjS
    · simp only [hlow_def, if_neg (Finset.mem_filter.1 hjS).2.1]; exact hm0 j hjS
    · exact absurd hj (lt_irrefl _)
  -- the reachable set of the defect row
  have hJprop : ∀ k, Reach M₀ M₁ hlow k → k ≠ 0 ∧ Obs M₀ M₁ k := by
    intro k hk
    obtain ⟨j, m, R, hj, hjk⟩ := reach_extract hF hlow hlow0 k hk
    have hj0 : j ≠ 0 := by
      intro h; simp [hlow_def, h] at hj
    have hjo : Obs M₀ M₁ j := by
      refine ⟨m0, 0, ?_⟩
      simpa [hlow_def, hj0] using hj
    refine ⟨?_, obs_trans hF hjo hjk⟩
    intro hk0
    have : k < j := by rw [hk0]; exact lt_of_le_of_ne (Fin.zero_le _) (Ne.symm hj0)
    rw [lowMat_lower hF _ _ _ _ this] at hjk; exact lt_irrefl _ hjk
  obtain ⟨j1, hj1⟩ := Finset.nonempty_iff_ne_empty.2 hSe
  have hJne : (Finset.univ.filter fun k => Reach M₀ M₁ hlow k).Nonempty := by
    refine ⟨j1, Finset.mem_filter.2 ⟨Finset.mem_univ _, 0, 0, ?_⟩⟩
    simp only [lowMat, vecMul_one]
    have := (Finset.mem_filter.1 hj1).2.1
    simp only [hlow_def, if_neg this]; exact hm0 j1 hj1
  obtain ⟨ks, hksJ, hksmax⟩ := Finset.exists_max_image _ (fun k => M₀ k k) hJne
  have hks : Reach M₀ M₁ hlow ks := (Finset.mem_filter.1 hksJ).2
  set ρh := M₀ ks ks with hρh_def
  have hρh0 : 0 < ρh := diag_pos hF ks
  have hρh1 : ρh < 1 := lt_of_le_of_lt (hρ ks (hJprop ks hks).1 (hJprop ks hks).2) hρ1
  -- upper bound along the reachable set
  have hupreach : ∀ k, Reach M₀ M₁ hup k → M₀ k k ≤ ρh := fun k hk =>
    hksmax k (Finset.mem_filter.2 ⟨Finset.mem_univ _,
      reach_mono hF hup hlow hup0 hlow0 hsupp k hk⟩)
  have hCex := fun k => row_bound hF hup hup0 ρh hρh0 hupreach k
  choose Cu hCu0 hCu using hCex
  set Kup := ∑ k, Cu k * a k
  have hKup0 : 0 ≤ Kup := Finset.sum_nonneg fun k _ => mul_nonneg (hCu0 k) (a_nonneg hF k)
  have hupper : ∀ N, 1 ≤ N → hup ⬝ᵥ state M₀ M₁ a N ≤
      Kup * ((Nat.log 2 N : ℝ) + 1) ^ d * ρh ^ Nat.log 2 N := by
    intro N hN
    obtain ⟨e, hr⟩ := log_decomp N hN
    conv_lhs => rw [e]
    rw [state_pow_mul_add _ _ _ le_rfl hr, state_one, dotProduct_mulVec, dotProduct,
      Finset.sum_mul, Finset.sum_mul]
    refine Finset.sum_le_sum fun k _ => ?_
    set L := Nat.log 2 N
    have h1 := hCu k L (N - 2 ^ L)
    have h2 : ((L : ℝ) + 1) ^ (k : ℕ) ≤ ((L : ℝ) + 1) ^ d :=
      pow_le_pow_right₀ (by linarith [(Nat.cast_nonneg L : (0:ℝ) ≤ L)]) (by omega)
    have ha := a_nonneg hF k
    have hc := hCu0 k
    calc (hup ᵥ* lowMat M₀ M₁ L (N - 2 ^ L)) k * a k
        ≤ (Cu k * ((L : ℝ) + 1) ^ (k : ℕ) * ρh ^ L) * a k := mul_le_mul_of_nonneg_right h1 ha
      _ ≤ (Cu k * ((L : ℝ) + 1) ^ d * ρh ^ L) * a k := by gcongr
      _ = Cu k * a k * ((L : ℝ) + 1) ^ d * ρh ^ L := by ring
  -- lower bound through a suffix reaching the extremal coordinate
  obtain ⟨s0, R0', hR0'⟩ := hks
  set R0 := R0' % 2 ^ s0
  have hR0 : R0 < 2 ^ s0 := Nat.mod_lt _ (by positivity)
  set c0 := (hlow ᵥ* lowMat M₀ M₁ s0 R0) ks
  have hc0 : 0 < c0 := by simp only [c0, R0]; rw [lowMat_mod]; exact hR0'
  have hks0 : ks ≠ 0 := (hJprop ks ⟨s0, R0', hR0'⟩).1
  have haks : 0 < a ks := hF.2.2.2.2.2.2.2.2 ks hks0
  have hlower : ∀ Y, 1 ≤ Y → c0 * (ρh ^ Nat.log 2 Y * a ks) ≤
      hlow ⬝ᵥ state M₀ M₁ a (2 ^ s0 * Y + R0) := by
    intro Y hY
    rw [state_pow_mul_add _ _ _ hY hR0, dotProduct_mulVec, dotProduct]
    have h1 := state_ge_diag hF Y hY ks
    calc c0 * (ρh ^ Nat.log 2 Y * a ks) ≤ c0 * state M₀ M₁ a Y ks :=
          mul_le_mul_of_nonneg_left h1 hc0.le
      _ ≤ ∑ i, (hlow ᵥ* lowMat M₀ M₁ s0 R0) i * state M₀ M₁ a Y i :=
          Finset.single_le_sum (f := fun i => (hlow ᵥ* lowMat M₀ M₁ s0 R0) i * state M₀ M₁ a Y i)
            (fun i _ => mul_nonneg (rowAt_nonneg hF hlow hlow0 _ _ _)
              ((state_nonneg_pos hF Y).1 i)) (Finset.mem_univ ks)
  -- a ratio between `ρh` and one
  set ε := (ρh ^ 2 - ρh ^ 3) / 8 with hε_def
  have hε0 : 0 < ε := by
    have : ρh ^ 3 < ρh ^ 2 := pow_lt_pow_right_of_lt_one₀ hρh0 hρh1 (by norm_num)
    simp only [hε_def]; linarith
  set ρ₁ := ρh + ε
  have hε1 : ε ≤ (1 - ρh) / 8 := by
    simp only [hε_def]
    have : ρh ^ 2 - ρh ^ 3 = ρh ^ 2 * (1 - ρh) := by ring
    rw [this]
    have : ρh ^ 2 ≤ 1 := pow_le_one₀ hρh0.le hρh1.le
    have : 0 ≤ 1 - ρh := by linarith
    nlinarith
  have hρ₁1 : ρ₁ < 1 := by simp only [ρ₁]; linarith
  have hρ₁0 : 0 < ρ₁ := by simp only [ρ₁]; linarith
  have hρ₁3 : ρ₁ ^ 3 < ρh ^ 2 := by
    simp only [ρ₁]
    have hε1' : ε ≤ 1 := by linarith
    have e : (ρh + ε) ^ 3 = ρh ^ 3 + ε * (3 * ρh ^ 2 + 3 * ρh * ε + ε ^ 2) := by ring
    have h1 : ρh ^ 2 ≤ 1 := pow_le_one₀ hρh0.le hρh1.le
    have h2 : ρh * ε ≤ 1 := by nlinarith
    have h3 : ε ^ 2 ≤ 1 := pow_le_one₀ hε0.le hε1'
    have h4 : ε * (3 * ρh ^ 2 + 3 * ρh * ε + ε ^ 2) ≤ ε * 7 :=
      mul_le_mul_of_nonneg_left (by nlinarith) hε0.le
    linarith
  obtain ⟨C1, hC1⟩ := poly_absorb d ρh ρ₁ hρh0 (by simp only [ρ₁]; linarith)
  -- the main inequality along the segments
  have hmain : ∀ k : ℕ, 1 ≤ k → c0 * a ks * (ρh ^ 2) ^ k ≤ Kup * C1 * (ρ₁ ^ 3) ^ k := by
    intro k hk
    obtain ⟨Y, N, L, hY1, hY2, hN, hTL, hseg⟩ := suffix_segment s0 R0 (2 * k) (by omega)
    have hY : 1 ≤ Y := le_trans Nat.one_le_two_pow hY1
    have hn1 : 1 ≤ 2 ^ s0 * Y + R0 := by
      have := Nat.one_le_two_pow (n := s0); nlinarith
    have h3 : 2 ^ (3 * k) ≤ N := by
      have : 8 ^ k ≤ 9 ^ k := Nat.pow_le_pow_left (by norm_num) k
      have e1 : 2 ^ (3 * k) = 8 ^ k := by rw [pow_mul]; norm_num
      have e2 : 3 ^ (2 * k) = 9 ^ k := by rw [pow_mul]; norm_num
      rw [e2] at hN; omega
    have hN1 : 1 ≤ N := le_trans Nat.one_le_two_pow h3
    have hdesc := descent_iter hD _ L hseg
    rw [hTL] at hdesc
    have hlogN : 3 * k ≤ Nat.log 2 N := Nat.le_log_of_pow_le (by norm_num) h3
    have hlogY : Nat.log 2 Y ≤ 2 * k := by
      have := Nat.log_lt_of_lt_pow (b := 2) (by omega) hY2
      omega
    have hA := hlower Y hY
    have hB' := hDlow _ hn1
    have hC := hDup N hN1
    have hE := hupper N hN1
    have hF1 := hC1 (Nat.log 2 N)
    have hp1 : ρh ^ (2 * k) ≤ ρh ^ Nat.log 2 Y := pow_le_pow_of_le_one hρh0.le hρh1.le hlogY
    have hp2 : ρ₁ ^ Nat.log 2 N ≤ ρ₁ ^ (3 * k) := pow_le_pow_of_le_one hρ₁0.le hρ₁1.le hlogN
    rw [← pow_mul, ← pow_mul]
    calc c0 * a ks * ρh ^ (2 * k) ≤ c0 * (ρh ^ Nat.log 2 Y * a ks) := by
          rw [mul_assoc, mul_comm (a ks)]
          gcongr
      _ ≤ c - potential M₀ M₁ a (2 ^ s0 * Y + R0) := hA.trans hB'
      _ ≤ c - potential M₀ M₁ a N := by linarith
      _ ≤ Kup * (((Nat.log 2 N : ℝ) + 1) ^ d * ρh ^ Nat.log 2 N) := by linarith
      _ ≤ Kup * (C1 * ρ₁ ^ Nat.log 2 N) := mul_le_mul_of_nonneg_left hF1 hKup0
      _ ≤ Kup * (C1 * ρ₁ ^ (3 * k)) := by
          have hC10 : 0 ≤ C1 := by
            have := hC1 0; simp at this; linarith
          gcongr
      _ = Kup * C1 * ρ₁ ^ (3 * k) := by ring
  -- exponential separation
  set q := ρh ^ 2 / ρ₁ ^ 3
  have hq : 1 < q := by rw [one_lt_div (by positivity)]; exact hρ₁3
  obtain ⟨k, hk⟩ := pow_unbounded_of_one_lt (Kup * C1 / (c0 * a ks)) hq
  have h1 := hmain (k + 1) (by omega)
  have hq' : q ^ k ≤ q ^ (k + 1) := pow_le_pow_right₀ hq.le (by omega)
  have hpos : 0 < c0 * a ks := mul_pos hc0 haks
  have h2 : q ^ (k + 1) = (ρh ^ 2) ^ (k + 1) / (ρ₁ ^ 3) ^ (k + 1) := div_pow _ _ _
  have h3 : (ρh ^ 2) ^ (k + 1) / (ρ₁ ^ 3) ^ (k + 1) ≤ Kup * C1 / (c0 * a ks) := by
    rw [div_le_div_iff₀ (by positivity) hpos]
    nlinarith
  linarith

/-! ## Reduction to the critical case -/

/-- Weak descent with no observable transient coordinate of diagonal
exactly one forces vanishing first rows: an observable diagonal above
one is excluded by `caseA`, and the remaining contracting case is
`caseContracting`. -/
theorem rows_zero_of_not_critical (hF : IsFamily M₀ M₁ a)
    (hD : ∀ n, 2 ≤ n → potential M₀ M₁ a (collatzT n) ≤ potential M₀ M₁ a n)
    (hnc : ¬ ∃ j, j ≠ 0 ∧ Obs M₀ M₁ j ∧ M₀ j j = 1) :
    ∀ j, j ≠ 0 → M₀ 0 j = 0 ∧ M₁ 0 j = 0 := by
  by_cases hA : ∃ j, Obs M₀ M₁ j ∧ 1 < M₀ j j
  · exact (caseA hF hD hA).elim
  push_neg at hA
  refine caseContracting hF hD fun j hj ho => ?_
  rcases (hA j ho).lt_or_eq with h | h
  · exact h
  · exact absurd ⟨j, hj, ho, h⟩ hnc

/-- The remaining critical case: weak descent is impossible when some
observable transient coordinate has diagonal exactly one. -/
def CriticalExcluded : Prop :=
  ∀ (d : ℕ) (M₀ M₁ : Matrix (Fin (d + 1)) (Fin (d + 1)) ℝ)
    (a : Fin (d + 1) → ℝ), IsFamily M₀ M₁ a →
    (∀ n, 2 ≤ n → potential M₀ M₁ a (collatzT n) ≤ potential M₀ M₁ a n) →
    ¬ ∃ j, j ≠ 0 ∧ Obs M₀ M₁ j ∧ M₀ j j = 1

/-- The claim follows from the critical case. -/
theorem statement_of_criticalExcluded (hcrit : CriticalExcluded) : statement := by
  have rigid : weakDescentRigid := by
    intro d M₀ M₁ a hF hD
    have hrow := rows_zero_of_not_critical hF hD (hcrit d M₀ M₁ a hF hD)
    exact ⟨potential_const_of_rows hF hrow, hrow⟩
  refine ⟨rigid, ?_⟩
  intro d M₀ M₁ a hF hS
  obtain ⟨hconst, -⟩ := rigid d M₀ M₁ a hF fun n hn => (hS n hn).le
  have h2 := hS 2 le_rfl
  rw [show collatzT 2 = 1 by decide, hconst 2 (by norm_num)] at h2
  exact lt_irrefl _ h2

end Collatz.L5356

namespace Collatz.L5356

open Finset Filter Topology

/-! ## Power sums and Cesàro limits with polynomial weights -/

theorem pow_succ_sub_le (e : ℕ) {x y : ℝ} (hy : 0 ≤ y) (hxy : y ≤ x) :
    x ^ (e + 1) - y ^ (e + 1) ≤ (e + 1) * x ^ e * (x - y) := by
  rw [← geom_sum₂_mul]
  have hx : 0 ≤ x := hy.trans hxy
  have h : ∑ i ∈ range (e + 1), x ^ i * y ^ (e + 1 - 1 - i) ≤ ∑ _i ∈ range (e + 1), x ^ e := by
    refine sum_le_sum fun i hi => ?_
    have hi' : i ≤ e := by simp at hi; omega
    calc x ^ i * y ^ (e + 1 - 1 - i) ≤ x ^ i * x ^ (e + 1 - 1 - i) := by
          gcongr
      _ = x ^ e := by rw [← pow_add]; congr 1; omega
  rw [sum_const, card_range, nsmul_eq_mul] at h
  have h2 : 0 ≤ x - y := by linarith
  push_cast at h
  simp only [Nat.add_sub_cancel] at h ⊢
  exact mul_le_mul_of_nonneg_right h h2

theorem le_pow_succ_sub (e : ℕ) {x y : ℝ} (hy : 0 ≤ y) (hxy : y ≤ x) :
    (e + 1) * y ^ e * (x - y) ≤ x ^ (e + 1) - y ^ (e + 1) := by
  rw [← geom_sum₂_mul]
  have h : ∑ _i ∈ range (e + 1), y ^ e ≤ ∑ i ∈ range (e + 1), x ^ i * y ^ (e + 1 - 1 - i) := by
    refine sum_le_sum fun i hi => ?_
    have hi' : i ≤ e := by simp at hi; omega
    calc y ^ e = y ^ i * y ^ (e + 1 - 1 - i) := by rw [← pow_add]; congr 1; omega
      _ ≤ x ^ i * y ^ (e + 1 - 1 - i) := by gcongr
  rw [sum_const, card_range, nsmul_eq_mul] at h
  have h2 : 0 ≤ x - y := by linarith
  push_cast at h
  simp only [Nat.add_sub_cancel] at h ⊢
  exact mul_le_mul_of_nonneg_right h h2

/-- `N^(e+1) ≤ (e+1) ∑_(t<N) (t+1)^e ≤ (N+1)^(e+1)`. -/
theorem sum_pow_bounds (e N : ℕ) :
    (N : ℝ) ^ (e + 1) ≤ (e + 1) * ∑ t ∈ range N, ((t : ℝ) + 1) ^ e ∧
    (e + 1) * ∑ t ∈ range N, ((t : ℝ) + 1) ^ e ≤ ((N : ℝ) + 1) ^ (e + 1) := by
  constructor
  · have h := sum_range_sub (fun t : ℕ => (t : ℝ) ^ (e + 1)) N
    simp only [Nat.cast_zero, zero_pow (Nat.succ_ne_zero e), sub_zero] at h
    rw [← h, mul_sum]
    refine sum_le_sum fun t _ => ?_
    have := pow_succ_sub_le e (x := (t : ℝ) + 1) (y := t) (by positivity) (by linarith)
    push_cast; nlinarith
  · have h := sum_range_sub (fun t : ℕ => ((t : ℝ) + 1) ^ (e + 1)) N
    have h1 : (e + 1 : ℝ) * ∑ t ∈ range N, ((t : ℝ) + 1) ^ e ≤
        ((N : ℝ) + 1) ^ (e + 1) - ((0 : ℕ) + 1 : ℝ) ^ (e + 1) := by
      rw [← h, mul_sum]
      refine sum_le_sum fun t _ => ?_
      have := le_pow_succ_sub e (x := (t : ℝ) + 1 + 1) (y := (t : ℝ) + 1) (by positivity)
        (by linarith)
      push_cast; nlinarith
    simp at h1; linarith

/-- `(1/N) ∑_(t<N) (t+1)^e / N^e → 1/(e+1)`. -/
theorem tendsto_sum_pow_div (e : ℕ) :
    Tendsto (fun N : ℕ => (∑ t ∈ range N, ((t : ℝ) + 1) ^ e) / (N : ℝ) ^ (e + 1)) atTop
      (𝓝 (1 / (e + 1))) := by
  have hup : Tendsto (fun N : ℕ => (1 + 1 / (N : ℝ)) ^ (e + 1) / (e + 1)) atTop
      (𝓝 (1 / (e + 1))) := by
    have h1 : Tendsto (fun N : ℕ => 1 + 1 / (N : ℝ)) atTop (𝓝 1) := by
      have h0 := (tendsto_const_nhds (x := (1 : ℝ)) (f := (atTop : Filter ℕ))).add
        tendsto_one_div_atTop_nhds_zero_nat
      simpa using h0
    have := (h1.pow (e + 1)).div_const ((e : ℝ) + 1)
    simpa using this
  refine tendsto_of_tendsto_of_tendsto_of_le_of_le' tendsto_const_nhds hup ?_ ?_
  · filter_upwards [eventually_ge_atTop 1] with N hN
    have hN' : (0 : ℝ) < N := by exact_mod_cast hN
    rw [div_le_div_iff₀ (by positivity) (by positivity)]
    have := (sum_pow_bounds e N).1
    linarith
  · filter_upwards [eventually_ge_atTop 1] with N hN
    have hN' : (0 : ℝ) < N := by exact_mod_cast hN
    have e1 : (1 + 1 / (N : ℝ)) ^ (e + 1) = ((N : ℝ) + 1) ^ (e + 1) / (N : ℝ) ^ (e + 1) := by
      rw [← div_pow]; congr 1; field_simp
    rw [e1, div_div, div_le_div_iff₀ (by positivity) (by positivity)]
    have := (sum_pow_bounds e N).2
    nlinarith [pow_pos hN' (e + 1)]

/-- A Cesàro limit with polynomial weights: if `s_t / (t+1)^e → c`, then
`(∑_(t<N) s_t) / N^(e+1) → c / (e+1)`. -/
theorem tendsto_sum_div_pow (e : ℕ) (s : ℕ → ℝ) (c : ℝ)
    (h : Tendsto (fun t : ℕ => s t / ((t : ℝ) + 1) ^ e) atTop (𝓝 c)) :
    Tendsto (fun N : ℕ => (∑ t ∈ range N, s t) / (N : ℝ) ^ (e + 1)) atTop (𝓝 (c / (e + 1))) := by
  set δ : ℕ → ℝ := fun t => s t / ((t : ℝ) + 1) ^ e - c with hδ
  have hδ0 : Tendsto (fun t => |δ t|) atTop (𝓝 0) := by
    have := (h.sub_const c).abs
    simpa [hδ] using this
  have hs : ∀ t, s t = c * ((t : ℝ) + 1) ^ e + ((t : ℝ) + 1) ^ e * δ t := by
    intro t; simp only [hδ]; field_simp; ring
  have hsplit : ∀ N : ℕ, (∑ t ∈ range N, s t) / (N : ℝ) ^ (e + 1) =
      c * ((∑ t ∈ range N, ((t : ℝ) + 1) ^ e) / (N : ℝ) ^ (e + 1)) +
      (∑ t ∈ range N, ((t : ℝ) + 1) ^ e * δ t) / (N : ℝ) ^ (e + 1) := by
    intro N
    simp_rw [hs, sum_add_distrib, ← mul_sum]; ring
  simp_rw [hsplit]
  have h1 := (tendsto_sum_pow_div e).const_mul c
  have h2 : Tendsto (fun N : ℕ => (∑ t ∈ range N, ((t : ℝ) + 1) ^ e * δ t) / (N : ℝ) ^ (e + 1))
      atTop (𝓝 0) := by
    have hc := hδ0.cesaro
    rw [tendsto_zero_iff_abs_tendsto_zero]
    refine squeeze_zero' (Eventually.of_forall fun N => abs_nonneg _) ?_ hc
    filter_upwards [eventually_ge_atTop 1] with N hN
    have hN' : (0 : ℝ) < N := by exact_mod_cast hN
    simp only [Function.comp]
    rw [abs_div, abs_of_pos (by positivity : (0 : ℝ) < (N : ℝ) ^ (e + 1))]
    rw [div_le_iff₀ (by positivity)]
    calc |∑ t ∈ range N, ((t : ℝ) + 1) ^ e * δ t| ≤ ∑ t ∈ range N, (N : ℝ) ^ e * |δ t| := by
          refine (abs_sum_le_sum_abs _ _).trans (sum_le_sum fun t ht => ?_)
          rw [abs_mul, abs_of_nonneg (by positivity)]
          have : (t : ℝ) + 1 ≤ N := by
            have := mem_range.1 ht; exact_mod_cast this
          gcongr
      _ = (N : ℝ)⁻¹ * (∑ t ∈ range N, |δ t|) * (N : ℝ) ^ (e + 1) := by
          rw [← mul_sum, pow_succ]; field_simp
  have := h1.add h2
  rw [add_zero, mul_one_div] at this
  exact this

/-- A contracting linear recursion `u (N+1) = a_N u_N + x_N` with
`a_N → α ∈ [0, 1)` and `x_N → c` has `u_N → c / (1 - α)`. -/
theorem tendsto_of_contract (u x a : ℕ → ℝ) (α c : ℝ) (hα0 : 0 ≤ α) (hα1 : α < 1)
    (ha : Tendsto a atTop (𝓝 α)) (hx : Tendsto x atTop (𝓝 c))
    (hrec : ∀ N, u (N + 1) = a N * u N + x N) : Tendsto u atTop (𝓝 (c / (1 - α))) := by
  set L := c / (1 - α) with hL
  have h1α : 0 < 1 - α := by linarith
  set ρ := (1 + α) / 2 with hρ
  have hρ1 : ρ < 1 := by rw [hρ]; linarith
  have hρ0 : 0 ≤ ρ := by rw [hρ]; linarith
  -- the error terms `e_N = (a_N - α) L + (x_N - c)` tend to zero
  set e : ℕ → ℝ := fun N => (a N - α) * L + (x N - c) with he
  have he0 : Tendsto e atTop (𝓝 0) := by
    have := ((ha.sub_const α).mul_const L).add (hx.sub_const c)
    simpa [he] using this
  have hw : ∀ N, u (N + 1) - L = a N * (u N - L) + e N := by
    intro N; rw [hrec N]; simp only [he, hL]; field_simp; ring
  rw [Metric.tendsto_atTop]
  intro ε hε
  have hρε : 0 < ε * (1 - ρ) / 2 := by have : 0 < 1 - ρ := by linarith
                                       positivity
  obtain ⟨N1, hN1⟩ := Metric.tendsto_atTop.1 ha ((1 - α) / 2) (by linarith)
  obtain ⟨N2, hN2⟩ := Metric.tendsto_atTop.1 he0 _ hρε
  set N0 := max N1 N2
  -- `|u_N - L| ≤ ρ^(N - N0) |u_N0 - L| + ε/2` for `N ≥ N0`
  have hind : ∀ k, |u (N0 + k) - L| ≤ ρ ^ k * |u N0 - L| + ε / 2 := by
    intro k
    induction k with
    | zero => simp; linarith
    | succ k ih =>
      have hak : |a (N0 + k)| ≤ ρ := by
        have := hN1 (N0 + k) (by omega)
        rw [Real.dist_eq] at this
        rw [abs_lt] at this
        rw [abs_le]
        constructor <;> (rw [hρ]; linarith [this.1, this.2])
      have hek : |e (N0 + k)| < ε * (1 - ρ) / 2 := by
        have := hN2 (N0 + k) (by omega)
        rwa [Real.dist_eq, sub_zero] at this
      rw [show N0 + (k + 1) = N0 + k + 1 by omega, hw, pow_succ]
      calc |a (N0 + k) * (u (N0 + k) - L) + e (N0 + k)|
          ≤ |a (N0 + k)| * |u (N0 + k) - L| + |e (N0 + k)| := by
            rw [← abs_mul]; exact abs_add_le _ _
        _ ≤ ρ * (ρ ^ k * |u N0 - L| + ε / 2) + ε * (1 - ρ) / 2 := by
            gcongr
        _ = ρ ^ k * ρ * |u N0 - L| + ε / 2 := by ring
  obtain ⟨k0, hk0⟩ := exists_pow_lt_of_lt_one
    (show 0 < ε / 2 / (|u N0 - L| + 1) by positivity) hρ1
  refine ⟨N0 + k0, fun N hN => ?_⟩
  obtain ⟨k, rfl⟩ : ∃ k, N = N0 + k := ⟨N - N0, by omega⟩
  rw [Real.dist_eq]
  have h2 : ρ ^ k ≤ ρ ^ k0 := pow_le_pow_of_le_one hρ0 hρ1.le (by omega)
  have h3 : ρ ^ k * |u N0 - L| < ε / 2 := by
    have h4 : ρ ^ k * (|u N0 - L| + 1) < ε / 2 := by
      calc ρ ^ k * (|u N0 - L| + 1) ≤ ρ ^ k0 * (|u N0 - L| + 1) := by gcongr
        _ < ε / 2 / (|u N0 - L| + 1) * (|u N0 - L| + 1) := by gcongr
        _ = ε / 2 := by field_simp
    nlinarith [pow_nonneg hρ0 k]
  linarith [hind k]

theorem tendsto_ratio_pow (e : ℕ) :
    Tendsto (fun N : ℕ => (((N : ℝ) + 1) / ((N : ℝ) + 2)) ^ e) atTop (𝓝 1) := by
  have h : Tendsto (fun N : ℕ => ((N : ℝ) + 1) / ((N : ℝ) + 2)) atTop (𝓝 1) := by
    have h0 : Tendsto (fun N : ℕ => 1 / ((N : ℝ) + 1)) atTop (𝓝 0) :=
      tendsto_one_div_add_atTop_nhds_zero_nat
    have h1 : Tendsto (fun N : ℕ => 1 - 1 / ((N : ℝ) + 1 + 1)) atTop (𝓝 1) := by
      have h2 := (tendsto_const_nhds (x := (1 : ℝ)) (f := (atTop : Filter ℕ))).sub
        (h0.comp (tendsto_add_atTop_nat 1))
      simpa using h2
    refine h1.congr fun N => ?_
    have : (0 : ℝ) < N + 2 := by positivity
    field_simp; ring
  simpa using h.pow e

/-- Normalizations by `N^k` and `(N+1)^k` give the same limit. -/
theorem tendsto_succ_norm (k : ℕ) (f : ℕ → ℝ) (c : ℝ)
    (h : Tendsto (fun N : ℕ => f N / (N : ℝ) ^ k) atTop (𝓝 c)) :
    Tendsto (fun N : ℕ => f N / ((N : ℝ) + 1) ^ k) atTop (𝓝 c) := by
  have hr : Tendsto (fun N : ℕ => ((N : ℝ) / ((N : ℝ) + 1)) ^ k) atTop (𝓝 1) := by
    have h1 : Tendsto (fun N : ℕ => (N : ℝ) / ((N : ℝ) + 1)) atTop (𝓝 1) :=
      tendsto_natCast_div_add_atTop 1
    simpa using h1.pow k
  have := h.mul hr
  rw [mul_one] at this
  refine this.congr' ?_
  filter_upwards [eventually_ge_atTop 1] with N hN
  have hN' : (0 : ℝ) < N := by exact_mod_cast hN
  rw [div_pow]; field_simp

/-! ## Chains and their critical counts -/

section Chains

variable {n : ℕ} (A : Matrix (Fin (n + 1)) (Fin (n + 1)) ℝ)

/-- `1` at a critical coordinate (diagonal entry one), `0` elsewhere. -/
noncomputable def crit (y : Fin (n + 1)) : ℕ := if A y y = 1 then 1 else 0

/-- `Ch A x y c`: a strictly increasing chain `x = k_0 < ⋯ < k_r = y`
with positive entries `A k_s k_(s+1)`, carrying `c` critical
coordinates. -/
inductive Ch : Fin (n + 1) → Fin (n + 1) → ℕ → Prop
  | refl (x : Fin (n + 1)) : Ch x x (crit A x)
  | step {x k y : Fin (n + 1)} {c : ℕ} : Ch x k c → k < y → 0 < A k y → Ch x y (c + crit A y)

theorem crit_le_one (y : Fin (n + 1)) : crit A y ≤ 1 := by
  unfold crit; split_ifs <;> omega

theorem Ch.le {x y : Fin (n + 1)} {c : ℕ} (h : Ch A x y c) : x ≤ y := by
  induction h with
  | refl => exact le_rfl
  | step _ hky _ ih => exact ih.trans hky.le

theorem Ch.count_le {x y : Fin (n + 1)} {c : ℕ} (h : Ch A x y c) : c ≤ y.val - x.val + 1 := by
  induction h with
  | refl => have := crit_le_one A x; omega
  | @step k y c hc hky _ ih =>
    have := crit_le_one A y
    have h1 := Ch.le A hc
    have h2 : k.val < y.val := hky
    have h3 : x.val ≤ k.val := h1
    omega

theorem Ch.crit_le {x y : Fin (n + 1)} {c : ℕ} (h : Ch A x y c) : crit A y ≤ c := by
  induction h with
  | refl => exact le_rfl
  | step _ _ _ _ => omega

/-- Concatenation of chains at a shared coordinate `k`. -/
theorem Ch.trans {x k y : Fin (n + 1)} {c₁ c₂ : ℕ} (h₁ : Ch A x k c₁) (h₂ : Ch A k y c₂) :
    Ch A x y (c₁ + c₂ - crit A k) := by
  induction h₂ with
  | refl =>
    rw [show c₁ + crit A k - crit A k = c₁ by omega]; exact h₁
  | @step k' y' c hc hky hA ih =>
    have := Ch.crit_le A h₁
    rw [show c₁ + (c + crit A y') - crit A k = c₁ + c - crit A k + crit A y' by omega]
    exact Ch.step ih hky hA

theorem pow_succ_col (hut : ∀ i j, j < i → A i j = 0) (N : ℕ) (x y : Fin (n + 1)) :
    (A ^ (N + 1)) x y = (A ^ N) x y * A y y +
      ∑ k ∈ univ.filter (fun k => k < y), (A ^ N) x k * A k y := by
  rw [pow_succ, Matrix.mul_apply]
  rw [← sum_filter_add_sum_filter_not univ (fun k => k < y)]
  rw [add_comm]
  congr 1
  rw [sum_eq_single_of_mem y (by simp)]
  · intro k hk hky
    simp only [mem_filter, mem_univ, true_and, not_lt] at hk
    rw [hut k y (lt_of_le_of_ne hk (Ne.symm hky)), mul_zero]

theorem pow_nonneg' (hnn : ∀ i j, 0 ≤ A i j) (N : ℕ) (x y : Fin (n + 1)) : 0 ≤ (A ^ N) x y := by
  induction N generalizing y with
  | zero => rw [pow_zero, Matrix.one_apply]; split_ifs <;> norm_num
  | succ N ih =>
    rw [pow_succ, Matrix.mul_apply]
    exact sum_nonneg fun k _ => mul_nonneg (ih k) (hnn k y)

theorem pow_lower (hut : ∀ i j, j < i → A i j = 0) (N : ℕ) (i j : Fin (n + 1)) (h : j < i) :
    (A ^ N) i j = 0 := by
  induction N generalizing j with
  | zero => simp [Matrix.one_apply, (ne_of_lt h).symm]
  | succ N ih =>
    rw [pow_succ, Matrix.mul_apply]
    refine sum_eq_zero fun k _ => ?_
    rcases lt_or_ge k i with hk | hk
    · rw [ih k hk, zero_mul]
    · rw [hut k j (lt_of_lt_of_le h hk), mul_zero]

theorem pow_diag (hut : ∀ i j, j < i → A i j = 0) (N : ℕ) (j : Fin (n + 1)) :
    (A ^ N) j j = A j j ^ N := by
  induction N with
  | zero => simp
  | succ N ih =>
    rw [pow_succ, Matrix.mul_apply, sum_eq_single j, ih, pow_succ]
    · intro k _ hkj
      rcases lt_or_gt_of_ne hkj with h | h
      · rw [pow_lower A hut N j k h, zero_mul]
      · rw [hut k j h, mul_zero]
    · simp

/-- A nonzero entry of `A^N` has a chain. -/
theorem Ch.of_ne (hnn : ∀ i j, 0 ≤ A i j) (hut : ∀ i j, j < i → A i j = 0) (N : ℕ)
    (x y : Fin (n + 1)) (h : (A ^ N) x y ≠ 0) : ∃ c, Ch A x y c := by
  induction N generalizing y with
  | zero =>
    rw [pow_zero, Matrix.one_apply] at h
    split_ifs at h with hxy
    · subst hxy; exact ⟨_, Ch.refl x⟩
    · exact absurd rfl h
  | succ N ih =>
    rw [pow_succ, Matrix.mul_apply] at h
    obtain ⟨k, -, hk⟩ := exists_ne_zero_of_sum_ne_zero h
    have hk1 : (A ^ N) x k ≠ 0 := left_ne_zero_of_mul hk
    have hk2 : A k y ≠ 0 := right_ne_zero_of_mul hk
    obtain ⟨c, hc⟩ := ih k hk1
    rcases lt_trichotomy k y with hlt | heq | hgt
    · exact ⟨_, Ch.step hc hlt (lt_of_le_of_ne (hnn k y) (Ne.symm hk2))⟩
    · exact ⟨c, heq ▸ hc⟩
    · exact absurd (hut k y hgt) hk2

/-- The growth scale of a chain count `K`: `ρ₁^N` for `K = 0` and
`(N+1)^(K-1)` for `K ≥ 1`. -/
noncomputable def wt (ρ₁ : ℝ) : ℕ → ℕ → ℝ
  | 0, N => ρ₁ ^ N
  | K + 1, N => ((N : ℝ) + 1) ^ K

theorem wt_nonneg {ρ₁ : ℝ} (h : 0 ≤ ρ₁) (K N : ℕ) : 0 ≤ wt ρ₁ K N := by
  cases K <;> simp only [wt] <;> positivity

/-- Entry bound by chain counts: if every chain from `x` to `y` carries at
most `K` critical coordinates, then `(A^N) x y ≤ C · wt ρ₁ K N`. -/
theorem pow_entry_bound (hnn : ∀ i j, 0 ≤ A i j) (hut : ∀ i j, j < i → A i j = 0)
    {ρ ρ₁ : ℝ} (hρ0 : 0 ≤ ρ) (hρρ₁ : ρ < ρ₁) (hρ₁ : ρ₁ < 1)
    (hρ : ∀ j, A j j ≠ 1 → A j j ≤ ρ) (x y : Fin (n + 1)) (K : ℕ)
    (hK : ∀ c, Ch A x y c → c ≤ K) : ∃ C, 0 ≤ C ∧ ∀ N, (A ^ N) x y ≤ C * wt ρ₁ K N := by
  classical
  induction' hk : y.val using Nat.strong_induction_on with k ih generalizing y K
  have hρ₁0 : 0 < ρ₁ := lt_of_le_of_lt hρ0 hρρ₁
  set T := univ.filter (fun k => k < y) with hT
  -- the incoming terms
  by_cases hcrit : A y y = 1
  · have hcy : crit A y = 1 := by simp [crit, hcrit]
    rcases K with _ | K'
    · -- no chain reaches `y`
      have hxy : x ≠ y := by
        rintro rfl; have := hK _ (Ch.refl x); omega
      have hz : ∀ N, (A ^ N) x y = 0 := by
        intro N
        induction N with
        | zero => simp [Matrix.one_apply, hxy]
        | succ N ihN =>
          rw [pow_succ_col A hut, ihN, zero_mul, zero_add]
          refine sum_eq_zero fun j hj => ?_
          simp only [hT, mem_filter, mem_univ, true_and] at hj
          rcases (hnn j y).lt_or_eq with hpos | hzero
          · by_contra hne
            obtain ⟨c, hc⟩ := Ch.of_ne A hnn hut N x j (left_ne_zero_of_mul hne)
            have := hK _ (Ch.step hc hj hpos); omega
          · rw [← hzero, mul_zero]
      exact ⟨0, le_rfl, fun N => by rw [hz]; simp⟩
    · -- each incoming entry grows at scale `K'`
      have hin : ∀ j ∈ T, ∃ C, 0 ≤ C ∧ ∀ N, (A ^ N) x j * A j y ≤ C * wt ρ₁ K' N := by
        intro j hj
        simp only [hT, mem_filter, mem_univ, true_and] at hj
        rcases (hnn j y).lt_or_eq with hpos | hzero
        · obtain ⟨C, hC0, hC⟩ := ih j.val (by rw [← hk]; exact hj) j K'
            (fun c hc => by have := hK _ (Ch.step hc hj hpos); omega) rfl
          refine ⟨C * A j y, mul_nonneg hC0 (hnn j y), fun N => ?_⟩
          calc (A ^ N) x j * A j y ≤ C * wt ρ₁ K' N * A j y :=
                mul_le_mul_of_nonneg_right (hC N) (hnn j y)
            _ = C * A j y * wt ρ₁ K' N := by ring
        · exact ⟨0, le_rfl, fun N => by rw [← hzero, mul_zero, zero_mul]⟩
      choose! Cj hCj0 hCj using hin
      set S := ∑ j ∈ T, Cj j with hS
      have hS0 : 0 ≤ S := sum_nonneg hCj0
      have hstep : ∀ N, (A ^ (N + 1)) x y ≤ (A ^ N) x y + S * wt ρ₁ K' N := by
        intro N
        rw [pow_succ_col A hut, hcrit, mul_one, hS, sum_mul]
        have := sum_le_sum fun j hj => hCj j hj N
        linarith
      have h0 : (A ^ 0) x y ≤ 1 := by
        rw [pow_zero, Matrix.one_apply]; split_ifs <;> norm_num
      rcases K' with _ | K''
      · have h1ρ : 0 < 1 - ρ₁ := by linarith
        refine ⟨1 + S / (1 - ρ₁), by positivity, fun N => ?_⟩
        have hb : ∀ N, (A ^ N) x y ≤ 1 + S * (1 - ρ₁ ^ N) / (1 - ρ₁) := by
          intro N
          induction N with
          | zero => simpa using h0
          | succ N ihN =>
            have h1 := hstep N
            simp only [wt] at h1
            have h2 : 0 < 1 - ρ₁ := by linarith
            calc (A ^ (N + 1)) x y ≤ 1 + S * (1 - ρ₁ ^ N) / (1 - ρ₁) + S * ρ₁ ^ N := by linarith
              _ = 1 + S * (1 - ρ₁ ^ (N + 1)) / (1 - ρ₁) := by field_simp; ring
        simp only [wt]
        have h2 : 0 < 1 - ρ₁ := by linarith
        have h3 : S * (1 - ρ₁ ^ N) / (1 - ρ₁) ≤ S / (1 - ρ₁) := by
          gcongr
          have := pow_nonneg hρ₁0.le N
          nlinarith
        simp only [pow_zero, mul_one]
        linarith [hb N]
      · refine ⟨1 + S, by linarith, fun N => ?_⟩
        have hb : ∀ N : ℕ, (A ^ N) x y ≤ 1 + S * N * ((N : ℝ) + 1) ^ K'' := by
          intro N
          induction N with
          | zero => simpa using h0
          | succ N ihN =>
            have h1 := hstep N
            simp only [wt] at h1
            have h2 : ((N : ℝ) + 1) ^ K'' ≤ ((N : ℝ) + 1 + 1) ^ K'' := by gcongr; linarith
            push_cast
            have h3 : S * N * ((N : ℝ) + 1) ^ K'' ≤ S * N * ((N : ℝ) + 1 + 1) ^ K'' := by gcongr
            nlinarith
        simp only [wt]
        have h1 : (1 : ℝ) ≤ ((N : ℝ) + 1) ^ (K'' + 1) := one_le_pow₀ (by linarith)
        have h2 : S * N * ((N : ℝ) + 1) ^ K'' ≤ S * ((N : ℝ) + 1) ^ (K'' + 1) := by
          rw [pow_succ]; have : (N : ℝ) ≤ N + 1 := by linarith
          have := pow_nonneg (show (0 : ℝ) ≤ N + 1 by positivity) K''
          nlinarith
        nlinarith [hb N]
  · have hcy : crit A y = 0 := by simp [crit, hcrit]
    have hα := hρ y hcrit
    have hin : ∀ j ∈ T, ∃ C, 0 ≤ C ∧ ∀ N, (A ^ N) x j * A j y ≤ C * wt ρ₁ K N := by
      intro j hj
      simp only [hT, mem_filter, mem_univ, true_and] at hj
      rcases (hnn j y).lt_or_eq with hpos | hzero
      · obtain ⟨C, hC0, hC⟩ := ih j.val (by rw [← hk]; exact hj) j K
          (fun c hc => by have := hK _ (Ch.step hc hj hpos); omega) rfl
        refine ⟨C * A j y, mul_nonneg hC0 (hnn j y), fun N => ?_⟩
        calc (A ^ N) x j * A j y ≤ C * wt ρ₁ K N * A j y :=
              mul_le_mul_of_nonneg_right (hC N) (hnn j y)
          _ = C * A j y * wt ρ₁ K N := by ring
      · exact ⟨0, le_rfl, fun N => by rw [← hzero, mul_zero, zero_mul]⟩
    choose! Cj hCj0 hCj using hin
    set S := ∑ j ∈ T, Cj j with hS
    have hS0 : 0 ≤ S := sum_nonneg hCj0
    have hstep : ∀ N, (A ^ (N + 1)) x y ≤ ρ * (A ^ N) x y + S * wt ρ₁ K N := by
      intro N
      rw [pow_succ_col A hut, hS, sum_mul]
      have h1 := sum_le_sum fun j hj => hCj j hj N
      have h2 : (A ^ N) x y * A y y ≤ ρ * (A ^ N) x y := by
        rw [mul_comm]; exact mul_le_mul_of_nonneg_right hα (pow_nonneg' A hnn N x y)
      linarith
    have h0 : (A ^ 0) x y ≤ 1 := by
      rw [pow_zero, Matrix.one_apply]; split_ifs <;> norm_num
    rcases K with _ | K'
    · have hd : 0 < ρ₁ - ρ := by linarith
      refine ⟨max 1 (S / (ρ₁ - ρ)), le_trans zero_le_one (le_max_left _ _), fun N => ?_⟩
      induction N with
      | zero => simp only [wt, pow_zero, mul_one]; exact h0.trans (le_max_left _ _)
      | succ N ihN =>
        have h1 := hstep N
        simp only [wt] at h1 ihN ⊢
        set M := max 1 (S / (ρ₁ - ρ))
        have hM : S ≤ M * (ρ₁ - ρ) := by
          have := le_max_right 1 (S / (ρ₁ - ρ)); rwa [div_le_iff₀ hd] at this
        have hp := pow_nonneg hρ₁0.le N
        calc (A ^ (N + 1)) x y ≤ ρ * (M * ρ₁ ^ N) + S * ρ₁ ^ N := by nlinarith
          _ ≤ ρ * (M * ρ₁ ^ N) + M * (ρ₁ - ρ) * ρ₁ ^ N := by nlinarith
          _ = M * ρ₁ ^ (N + 1) := by ring
    · have hd : 0 < 1 - ρ := by linarith
      refine ⟨max 1 (S / (1 - ρ)), le_trans zero_le_one (le_max_left _ _), fun N => ?_⟩
      induction N with
      | zero => simp only [wt]; simpa using h0.trans (le_max_left _ _)
      | succ N ihN =>
        have h1 := hstep N
        simp only [wt] at h1 ihN ⊢
        set M := max 1 (S / (1 - ρ))
        have hM : S ≤ M * (1 - ρ) := by
          have := le_max_right 1 (S / (1 - ρ)); rwa [div_le_iff₀ hd] at this
        have hp : ((N : ℝ) + 1) ^ K' ≤ ((((N + 1 : ℕ) : ℝ)) + 1) ^ K' := by
          gcongr; push_cast; linarith
        have hp0 : 0 ≤ ((N : ℝ) + 1) ^ K' := by positivity
        have hM0 : 0 ≤ M := le_trans zero_le_one (le_max_left _ _)
        calc (A ^ (N + 1)) x y ≤ ρ * (M * ((N : ℝ) + 1) ^ K') + S * ((N : ℝ) + 1) ^ K' := by
              nlinarith
          _ ≤ M * ((N : ℝ) + 1) ^ K' := by nlinarith
          _ ≤ M * ((((N + 1 : ℕ) : ℝ)) + 1) ^ K' := by gcongr

theorem Ch.crit_start {x y : Fin (n + 1)} {c : ℕ} (h : Ch A x y c) : crit A x ≤ c := by
  induction h with
  | refl => exact le_rfl
  | step _ _ _ ih => omega

theorem Ch.count_ge2 {x y : Fin (n + 1)} {c : ℕ} (h : Ch A x y c) (hxy : x < y) :
    crit A x + crit A y ≤ c := by
  cases h with
  | refl => exact absurd hxy (lt_irrefl _)
  | step hc _ _ => have := Ch.crit_start A hc; omega

/-- The largest critical count of a chain from `x` to `y` (`0` when
there is none). -/
noncomputable def kap (x y : Fin (n + 1)) : ℕ := by
  classical
  exact ((range (n + 2)).filter (fun c => Ch A x y c)).sup id

theorem Ch.le_kap {x y : Fin (n + 1)} {c : ℕ} (h : Ch A x y c) : c ≤ kap A x y := by
  classical
  unfold kap
  have hc : c < n + 2 := by
    have := Ch.count_le A h
    have : y.val < n + 1 := y.isLt
    omega
  exact Finset.le_sup (f := id) (by simp [hc, h])

theorem exists_Ch_kap {x y : Fin (n + 1)} {c : ℕ} (h : Ch A x y c) : Ch A x y (kap A x y) := by
  classical
  unfold kap
  have hne : ((range (n + 2)).filter (fun c => Ch A x y c)).Nonempty := by
    refine ⟨c, ?_⟩
    have := Ch.count_le A h
    have : y.val < n + 1 := y.isLt
    simp only [mem_filter, mem_range]; exact ⟨by omega, h⟩
  obtain ⟨c', hc', hc'eq⟩ := Finset.exists_mem_eq_sup _ hne id
  rw [hc'eq]
  exact (Finset.mem_filter.1 hc').2

/-- A chain has a positive entry in some power. -/
theorem Ch.pos (hnn : ∀ i j, 0 ≤ A i j) {x y : Fin (n + 1)} {c : ℕ} (h : Ch A x y c) :
    ∃ N, 0 < (A ^ N) x y := by
  induction h with
  | refl => exact ⟨0, by simp⟩
  | @step k y c hc hky hA ih =>
    obtain ⟨N, hN⟩ := ih
    refine ⟨N + 1, ?_⟩
    rw [pow_succ, Matrix.mul_apply]
    calc 0 < (A ^ N) x k * A k y := mul_pos hN hA
      _ ≤ ∑ j, (A ^ N) x j * A j y :=
        single_le_sum (f := fun j => (A ^ N) x j * A j y)
          (fun j _ => mul_nonneg (pow_nonneg' A hnn N x j) (hnn j y)) (mem_univ k)

end Chains

/-! ## Sums over cells -/

section CellSums

variable (K N L0 : ℕ) (L b : ℕ → ℕ) (T : ℕ → ℝ)

theorem cell_sum_geom {ρ₁ c : ℝ} (h0 : 0 ≤ ρ₁) (h1 : ρ₁ < 1) (hb : ∀ k < K, k ≤ b k)
    (hT : ∀ k < K, T k ≤ c * ρ₁ ^ b k) (hc : 0 ≤ c) :
    ∑ k ∈ range K, T k ≤ c / (1 - ρ₁) := by
  calc ∑ k ∈ range K, T k ≤ ∑ k ∈ range K, c * ρ₁ ^ k := by
        refine sum_le_sum fun k hk => (hT k (mem_range.1 hk)).trans ?_
        exact mul_le_mul_of_nonneg_left (pow_le_pow_of_le_one h0 h1.le (hb k (mem_range.1 hk))) hc
    _ = c * ∑ k ∈ range K, ρ₁ ^ k := by rw [mul_sum]
    _ ≤ c * (ρ₁ ^ 0 / (1 - ρ₁)) := by
        gcongr
        rw [range_eq_Ico]
        exact geom_sum_Ico_le_of_lt_one h0 h1
    _ = c / (1 - ρ₁) := by ring

theorem cell_count (hL0 : ∀ k < K, L0 ≤ L k) (hsum : ∑ k ∈ range K, L k = N) :
    (K : ℝ) * L0 ≤ N := by
  have : ∑ k ∈ range K, L0 ≤ ∑ k ∈ range K, L k := sum_le_sum fun k hk => hL0 k (mem_range.1 hk)
  rw [sum_const, card_range, smul_eq_mul, hsum] at this
  exact_mod_cast this

theorem cell_sum_const {c : ℝ} (hL0 : ∀ k < K, L0 ≤ L k) (hsum : ∑ k ∈ range K, L k = N)
    (hL0' : 1 ≤ L0) (hT : ∀ k < K, T k ≤ c) (hc : 0 ≤ c) :
    ∑ k ∈ range K, T k ≤ c * N / L0 := by
  have hK := cell_count K N L0 L hL0 hsum
  have hL : (0 : ℝ) < L0 := by exact_mod_cast hL0'
  calc ∑ k ∈ range K, T k ≤ ∑ _k ∈ range K, c := sum_le_sum fun k hk => hT k (mem_range.1 hk)
    _ = K * c := by simp
    _ ≤ c * N / L0 := by rw [le_div_iff₀ hL]; nlinarith

theorem cell_sum_sq {c θ : ℝ} (hL1 : ∀ k < K, 1 ≤ L k) (hθ : ∀ k < K, (L k : ℝ) ≤ θ * N)
    (hsum : ∑ k ∈ range K, L k = N) (hT : ∀ k < K, T k ≤ c * ((L k : ℝ) + 1) ^ 2) (hc : 0 ≤ c) :
    ∑ k ∈ range K, T k ≤ 4 * c * θ * (N : ℝ) ^ 2 := by
  calc ∑ k ∈ range K, T k ≤ ∑ k ∈ range K, 4 * c * θ * N * (L k : ℝ) := by
        refine sum_le_sum fun k hk => (hT k (mem_range.1 hk)).trans ?_
        have h1 : (1 : ℝ) ≤ L k := by exact_mod_cast hL1 k (mem_range.1 hk)
        have h2 := hθ k (mem_range.1 hk)
        have : ((L k : ℝ) + 1) ^ 2 ≤ 4 * (L k) * (θ * N) := by nlinarith
        nlinarith
    _ = 4 * c * θ * N * ∑ k ∈ range K, (L k : ℝ) := by rw [mul_sum]
    _ = 4 * c * θ * (N : ℝ) ^ 2 := by
        rw [show ∑ k ∈ range K, (L k : ℝ) = N by exact_mod_cast hsum]; ring

theorem cell_sum_fo {c η c' c'' : ℝ} (hL0 : ∀ k < K, L0 ≤ L k) (hsum : ∑ k ∈ range K, L k = N)
    (hL0' : 1 ≤ L0) (hT : ∀ k < K, T k ≤ c * (η * L k + c' * L k + c''))
    (hc : 0 ≤ c) (hc'' : 0 ≤ c'') :
    ∑ k ∈ range K, T k ≤ c * (η * N + c' * N + c'' * N / L0) := by
  have hK := cell_count K N L0 L hL0 hsum
  have hL : (0 : ℝ) < L0 := by exact_mod_cast hL0'
  have hs : ∑ k ∈ range K, (L k : ℝ) = N := by exact_mod_cast hsum
  calc ∑ k ∈ range K, T k ≤ ∑ k ∈ range K, c * (η * L k + c' * L k + c'') :=
        sum_le_sum fun k hk => hT k (mem_range.1 hk)
    _ = c * (η * ∑ k ∈ range K, (L k : ℝ) + c' * ∑ k ∈ range K, (L k : ℝ) + K * c'') := by
        rw [← mul_sum]
        congr 1
        simp only [sum_add_distrib, sum_const, card_range, nsmul_eq_mul, ← mul_sum]
    _ ≤ c * (η * N + c' * N + c'' * N / L0) := by
        rw [hs]
        gcongr
        rw [le_div_iff₀ hL]; nlinarith

theorem mul_pow_pred_le (N q : ℕ) (hq : 1 ≤ q) :
    (N : ℝ) * ((N : ℝ) + 1) ^ (q - 1) ≤ ((N : ℝ) + 1) ^ q := by
  obtain ⟨r, rfl⟩ : ∃ r, q = r + 1 := ⟨q - 1, by omega⟩
  rw [Nat.add_sub_cancel, pow_succ]
  have : 0 ≤ ((N : ℝ) + 1) ^ r := by positivity
  nlinarith

theorem sq_mul_pow_le (N q : ℕ) (hq : 2 ≤ q) :
    (N : ℝ) ^ 2 * ((N : ℝ) + 1) ^ (q - 2) ≤ ((N : ℝ) + 1) ^ q := by
  obtain ⟨r, rfl⟩ : ∃ r, q = r + 2 := ⟨q - 2, by omega⟩
  rw [Nat.add_sub_cancel, pow_add]
  have : 0 ≤ ((N : ℝ) + 1) ^ r := by positivity
  have : (N : ℝ) ^ 2 ≤ ((N : ℝ) + 1) ^ 2 := by
    have : (0 : ℝ) ≤ N := by positivity
    gcongr; linarith
  nlinarith

end CellSums

/-! ## Asymptotics of the first row of `A^N` -/

section RowAsymp

variable {n : ℕ} (A : Matrix (Fin (n + 1)) (Fin (n + 1)) ℝ)

/-- A first-row entry of `A^N` with polynomial growth of exact order `e`. -/
def RowGrowth (j : Fin (n + 1)) (e : ℕ) (l : ℝ) : Prop :=
  0 < l ∧ Tendsto (fun N : ℕ => (A ^ N) 0 j / ((N : ℝ) + 1) ^ e) atTop (𝓝 l)

theorem pow_succ_row (hut : ∀ i j, j < i → A i j = 0) (N : ℕ) (j : Fin (n + 1)) :
    (A ^ (N + 1)) 0 j = (A ^ N) 0 j * A j j +
      ∑ i ∈ univ.filter (fun i => i < j), (A ^ N) 0 i * A i j := by
  rw [pow_succ, Matrix.mul_apply]
  rw [← sum_filter_add_sum_filter_not univ (fun i => i < j)]
  rw [add_comm]
  congr 1
  rw [sum_eq_single_of_mem j (by simp)]
  · intro i hi hij
    simp only [mem_filter, mem_univ, true_and, not_lt] at hi
    rw [hut i j (lt_of_le_of_ne hi (Ne.symm hij)), mul_zero]

/-- The growth alternative for one first-row entry, together with a
critical transient witness at every positive exponent. -/
def RowAlt (j : Fin (n + 1)) : Prop :=
  (∀ N, (A ^ N) 0 j = 0) ∨ ∃ e l, RowGrowth A j e l ∧ (∀ c, Ch A 0 j c → c ≤ e + 1) ∧
    (A j j = 1 → j ≠ 0 → 1 ≤ e) ∧
    (1 ≤ e → ∃ i l', i ≠ 0 ∧ A i i = 1 ∧ RowGrowth A i e l')

theorem tendsto_inv_pow (m : ℕ) (hm : 1 ≤ m) :
    Tendsto (fun N : ℕ => (1 / ((N : ℝ) + 1)) ^ m) atTop (𝓝 0) := by
  have h0 : Tendsto (fun N : ℕ => 1 / ((N : ℝ) + 1)) atTop (𝓝 0) :=
    tendsto_one_div_add_atTop_nhds_zero_nat
  have := h0.pow m
  rwa [zero_pow (by omega)] at this

theorem row_asymp (hnn : ∀ i j, 0 ≤ A i j) (hut : ∀ i j, j < i → A i j = 0) (h00 : A 0 0 = 1)
    (hd1 : ∀ j, A j j ≤ 1) (j : Fin (n + 1)) : RowAlt A j := by
  classical
  induction' hk : j.val using Nat.strong_induction_on with k ih generalizing j
  have IH : ∀ i < j, RowAlt A i := fun i hi => ih i.val (by rw [← hk]; exact hi) i rfl
  set S := univ.filter (fun i => i < j ∧ 0 < A i j ∧ ¬ ∀ N, (A ^ N) 0 i = 0) with hSdef
  have hrest : ∀ N, ∑ i ∈ univ.filter (fun i => i < j), (A ^ N) 0 i * A i j =
      ∑ i ∈ S, (A ^ N) 0 i * A i j := by
    intro N
    symm
    refine sum_subset (fun i hi => ?_) (fun i hi hiS => ?_)
    · simp only [hSdef, mem_filter, mem_univ, true_and] at hi ⊢; exact hi.1
    · simp only [hSdef, mem_filter, mem_univ, true_and, not_and, not_not] at hi hiS
      rcases (hnn i j).lt_or_eq with h | h
      · rw [hiS hi h N, zero_mul]
      · rw [← h, mul_zero]
  have hrec : ∀ N, (A ^ (N + 1)) 0 j = (A ^ N) 0 j * A j j + ∑ i ∈ S, (A ^ N) 0 i * A i j := by
    intro N; rw [pow_succ_row A hut, hrest]
  rcases S.eq_empty_or_nonempty with hS | hS
  · simp only [hS, sum_empty, add_zero] at hrec
    by_cases hj : j = 0
    · subst hj
      have h1 : ∀ N, (A ^ N) 0 0 = 1 := by
        intro N; induction N with
        | zero => simp
        | succ N ihN => rw [hrec, ihN, h00, mul_one]
      right
      refine ⟨0, 1, ⟨one_pos, ?_⟩, fun c hc => ?_, fun _ h => absurd rfl h,
        fun h => absurd h (by omega)⟩
      · simp [h1]
      · cases hc with
        | refl => exact crit_le_one A 0
        | step _ hk0 _ => exact absurd hk0 (Fin.not_lt_zero _)
    · left
      intro N; induction N with
      | zero => simp [Ne.symm hj]
      | succ N ihN => rw [hrec, ihN, zero_mul]
  · have hG : ∀ i ∈ S, ∃ e l, RowGrowth A i e l ∧ (∀ c, Ch A 0 i c → c ≤ e + 1) ∧
        (A i i = 1 → i ≠ 0 → 1 ≤ e) ∧
        (1 ≤ e → ∃ i' l', i' ≠ 0 ∧ A i' i' = 1 ∧ RowGrowth A i' e l') := by
      intro i hi
      simp only [hSdef, mem_filter, mem_univ, true_and] at hi
      rcases IH i hi.1 with h | h
      · exact absurd h hi.2.2
      · exact h
    choose! E L hEL using hG
    have hj0 : j ≠ 0 := by
      obtain ⟨i, hi⟩ := hS
      simp only [hSdef, mem_filter, mem_univ, true_and] at hi
      intro h; rw [h] at hi; exact absurd hi.1 (Fin.not_lt_zero _)
    obtain ⟨i0, hi0S, hi0max⟩ := S.exists_max_image E hS
    set e' := E i0 with he'
    set c := ∑ i ∈ S, if E i = e' then L i * A i j else 0 with hc
    have hc0 : 0 < c := by
      have hi0' := hi0S
      simp only [hSdef, mem_filter, mem_univ, true_and] at hi0'
      have hpos : 0 < L i0 * A i0 j := mul_pos (hEL i0 hi0S).1.1 hi0'.2.1
      calc 0 < (if E i0 = e' then L i0 * A i0 j else 0) := by rw [if_pos rfl]; exact hpos
        _ ≤ c := by
          refine single_le_sum (f := fun i => if E i = e' then L i * A i j else 0)
            (fun i hi => ?_) hi0S
          have := hi; simp only [hSdef, mem_filter, mem_univ, true_and] at this
          split_ifs
          · exact (mul_pos (hEL i hi).1.1 this.2.1).le
          · exact le_refl 0
    -- the incoming sum, normalized by `(N+1)^e'`
    have hx : Tendsto (fun N : ℕ => (∑ i ∈ S, (A ^ N) 0 i * A i j) / ((N : ℝ) + 1) ^ e')
        atTop (𝓝 c) := by
      have hterm : ∀ i ∈ S, Tendsto (fun N : ℕ => (A ^ N) 0 i * A i j / ((N : ℝ) + 1) ^ e')
          atTop (𝓝 (if E i = e' then L i * A i j else 0)) := by
        intro i hi
        have hle : E i ≤ e' := hi0max i hi
        have h1 := (hEL i hi).1.2
        have heq : ∀ N : ℕ, (A ^ N) 0 i * A i j / ((N : ℝ) + 1) ^ e' =
            (A ^ N) 0 i / ((N : ℝ) + 1) ^ E i * (A i j * (1 / ((N : ℝ) + 1)) ^ (e' - E i)) := by
          intro N
          have hp : ((N : ℝ) + 1) ^ e' = ((N : ℝ) + 1) ^ E i * ((N : ℝ) + 1) ^ (e' - E i) := by
            rw [← pow_add]; congr 1; omega
          rw [hp, one_div_pow]; field_simp
        simp_rw [heq]
        by_cases hE : E i = e'
        · rw [if_pos hE]
          have h2 : e' - E i = 0 := by omega
          simp only [h2, pow_zero, mul_one]
          exact h1.mul_const _
        · rw [if_neg hE]
          have h2 := (tendsto_inv_pow (e' - E i) (by omega)).const_mul (A i j)
          rw [mul_zero] at h2
          have := h1.mul h2
          rwa [mul_zero] at this
      have := tendsto_finsetSum S hterm
      refine this.congr fun N => ?_
      rw [sum_div]
    -- chains into `j` arrive from `S`
    have hchain : ∀ c, Ch A 0 j c → c ≤ e' + 1 + crit A j := by
      intro c hc
      cases hc with
      | refl => exact absurd rfl hj0
      | step hc' hkj hA =>
        rename_i k c''
        have hkS : k ∈ S := by
          simp only [hSdef, mem_filter, mem_univ, true_and]
          refine ⟨hkj, hA, fun hz => ?_⟩
          obtain ⟨N, hN⟩ := Ch.pos A hnn hc'
          rw [hz N] at hN; exact lt_irrefl _ hN
        have := (hEL k hkS).2.1 c'' hc'
        have := hi0max k hkS
        omega
    by_cases hcrit : A j j = 1
    · -- critical: a Cesàro sum
      have hsum : ∀ N, (A ^ N) 0 j = ∑ t ∈ range N, ∑ i ∈ S, (A ^ t) 0 i * A i j := by
        intro N; induction N with
        | zero => simp [hj0.symm]
        | succ N ihN => rw [hrec, ihN, hcrit, mul_one, sum_range_succ]
      have hlim := tendsto_succ_norm (e' + 1) _ _
        (tendsto_sum_div_pow e' (fun t => ∑ i ∈ S, (A ^ t) 0 i * A i j) c hx)
      right
      have hcj : crit A j = 1 := by simp [crit, hcrit]
      refine ⟨e' + 1, c / (e' + 1), ⟨by positivity, ?_⟩, fun c hc => ?_, fun _ _ => by omega,
        fun _ => ?_⟩
      · simp_rw [hsum]; exact hlim
      · have := hchain c hc; omega
      · exact ⟨j, c / (e' + 1), hj0, hcrit, by positivity, by simp_rw [hsum]; exact hlim⟩
    · -- contracting: a geometric recursion
      have hα1 : A j j < 1 := lt_of_le_of_ne (hd1 j) hcrit
      have hα0 : 0 ≤ A j j := hnn j j
      set u : ℕ → ℝ := fun N => (A ^ N) 0 j / ((N : ℝ) + 1) ^ e' with hu
      set a : ℕ → ℝ := fun N => A j j * (((N : ℝ) + 1) / ((N : ℝ) + 2)) ^ e' with ha
      set x : ℕ → ℝ := fun N => (∑ i ∈ S, (A ^ N) 0 i * A i j) / ((N : ℝ) + 1) ^ e' *
        (((N : ℝ) + 1) / ((N : ℝ) + 2)) ^ e' with hxdef
      have hurec : ∀ N, u (N + 1) = a N * u N + x N := by
        intro N
        simp only [hu, ha, hxdef]
        rw [hrec]
        push_cast
        have h1 : (0 : ℝ) < N + 1 := by positivity
        have h2 : (0 : ℝ) < N + 2 := by positivity
        rw [div_pow, show (N : ℝ) + 1 + 1 = N + 2 by ring]
        have h3 : (0 : ℝ) < ((N : ℝ) + 1) ^ e' := by positivity
        have h4 : (0 : ℝ) < ((N : ℝ) + 2) ^ e' := by positivity
        field_simp
      have haT : Tendsto a atTop (𝓝 (A j j)) := by
        have := (tendsto_ratio_pow e').const_mul (A j j)
        rwa [mul_one] at this
      have hxT : Tendsto x atTop (𝓝 c) := by
        have := hx.mul (tendsto_ratio_pow e')
        rwa [mul_one] at this
      have hlim := tendsto_of_contract u x a (A j j) c hα0 hα1 haT hxT hurec
      have hc1 : 0 < c / (1 - A j j) := div_pos hc0 (by linarith)
      right
      have hcj : crit A j = 0 := by simp [crit, hcrit]
      refine ⟨e', c / (1 - A j j), ⟨hc1, hlim⟩, fun c hc => ?_, fun h => absurd h hcrit,
        fun he => ?_⟩
      · have := hchain c hc; omega
      · exact (hEL i0 hi0S).2.2.2 he

/-- A common normalization `(N+1)^q` for the whole first row: every
entry converges to a nonnegative limit `λ_j`; a positive exponent has a
critical transient coordinate with positive limit, and an observable
critical transient coordinate forces a positive exponent. -/
theorem row_common (hnn : ∀ i j, 0 ≤ A i j) (hut : ∀ i j, j < i → A i j = 0) (h00 : A 0 0 = 1)
    (hd1 : ∀ j, A j j ≤ 1) :
    ∃ q : ℕ, ∃ lam : Fin (n + 1) → ℝ, (∀ j, 0 ≤ lam j) ∧
      (∀ j, Tendsto (fun N : ℕ => (A ^ N) 0 j / ((N : ℝ) + 1) ^ q) atTop (𝓝 (lam j))) ∧
      (1 ≤ q → ∃ i, i ≠ 0 ∧ A i i = 1 ∧ 0 < lam i) ∧
      ((∃ j, j ≠ 0 ∧ A j j = 1 ∧ ¬ ∀ N, (A ^ N) 0 j = 0) → 1 ≤ q) ∧
      (∀ j c, Ch A 0 j c → c ≤ q + 1) := by
  classical
  have hc : ∀ j, ∃ e : ℕ, ∃ l : ℝ, ((∀ N, (A ^ N) 0 j = 0) ∧ e = 0 ∧ l = 0) ∨
      (RowGrowth A j e l ∧ (∀ c, Ch A 0 j c → c ≤ e + 1) ∧ (A j j = 1 → j ≠ 0 → 1 ≤ e) ∧
        (1 ≤ e → ∃ i l', i ≠ 0 ∧ A i i = 1 ∧ RowGrowth A i e l')) := by
    intro j
    rcases row_asymp A hnn hut h00 hd1 j with h | ⟨e, l, h⟩
    · exact ⟨0, 0, Or.inl ⟨h, rfl, rfl⟩⟩
    · exact ⟨e, l, Or.inr h⟩
  choose E L hEL using hc
  obtain ⟨j0, -, hj0max⟩ := (univ : Finset (Fin (n + 1))).exists_max_image E univ_nonempty
  set q := E j0 with hq
  have hmax : ∀ j, E j ≤ q := fun j => hj0max j (mem_univ j)
  -- each entry, normalized by `(N+1)^q`
  have hlim : ∀ j, Tendsto (fun N : ℕ => (A ^ N) 0 j / ((N : ℝ) + 1) ^ q) atTop
      (𝓝 (if E j = q then L j else 0)) := by
    intro j
    rcases hEL j with ⟨hz, he, hl⟩ | ⟨hg, -, -, -⟩
    · simp only [hz, zero_div]
      split_ifs <;> simp [hl]
    · have heq : ∀ N : ℕ, (A ^ N) 0 j / ((N : ℝ) + 1) ^ q =
          (A ^ N) 0 j / ((N : ℝ) + 1) ^ E j * (1 / ((N : ℝ) + 1)) ^ (q - E j) := by
        intro N
        have hp : ((N : ℝ) + 1) ^ q = ((N : ℝ) + 1) ^ E j * ((N : ℝ) + 1) ^ (q - E j) := by
          rw [← pow_add]; congr 1; have := hmax j; omega
        rw [hp, one_div_pow]; field_simp
      simp_rw [heq]
      by_cases hE : E j = q
      · rw [if_pos hE, show q - E j = 0 by omega]
        simpa using hg.2
      · rw [if_neg hE]
        have := hg.2.mul (tendsto_inv_pow (q - E j) (by have := hmax j; omega))
        rwa [mul_zero] at this
  refine ⟨q, fun j => if E j = q then L j else 0, fun j => ?_, hlim, fun hq1 => ?_, ?_,
    fun j c hc => ?_⟩
  · show 0 ≤ (if E j = q then L j else 0)
    split_ifs
    · rcases hEL j with ⟨-, -, hl⟩ | ⟨hg, -, -, -⟩
      · rw [hl]
      · exact hg.1.le
    · exact le_refl 0
  · rcases hEL j0 with ⟨-, he, -⟩ | ⟨-, -, -, hw⟩
    · rw [← hq] at he; omega
    obtain ⟨i, l', hi0, hicrit, hig⟩ := hw hq1
    refine ⟨i, hi0, hicrit, ?_⟩
    -- the exponent of `i` is `q`
    have hEi : E i = q := by
      by_contra hne
      have h1 := hlim i
      rw [if_neg hne] at h1
      exact absurd (tendsto_nhds_unique h1 hig.2) (ne_of_lt hig.1)
    simp only [hEi, if_pos]
    rcases hEL i with ⟨hz, -, -⟩ | ⟨hg, -, -, -⟩
    · exfalso
      have : Tendsto (fun N : ℕ => (A ^ N) 0 i / ((N : ℝ) + 1) ^ q) atTop (𝓝 0) := by
        simp [hz]
      exact absurd (tendsto_nhds_unique this hig.2) (ne_of_lt hig.1)
    · exact hg.1
  · rintro ⟨j, hj0, hjc, hjz⟩
    rcases hEL j with ⟨hz, -, -⟩ | ⟨-, -, hc1, -⟩
    · exact absurd hz hjz
    · exact (hc1 hjc hj0).trans (hmax j)
  · rcases hEL j with ⟨hz, -, -⟩ | ⟨-, hcb, -, -⟩
    · obtain ⟨N, hN⟩ := Ch.pos A hnn hc
      rw [hz N] at hN; exact absurd hN (lt_irrefl _)
    · have := hcb c hc; have := hmax j; omega

end RowAsymp

/-! ## Lists of cells -/

theorem take_flatten_length (cs : List (List Bool)) (k : ℕ) :
    (cs.take k).flatten.length = ∑ j ∈ range k, (cs.getD j []).length := by
  induction cs generalizing k with
  | nil => simp
  | cons c cs ih =>
    rcases k with _ | k
    · simp
    · rw [List.take_succ_cons, List.flatten_cons, List.length_append, ih, sum_range_succ']
      simp [add_comm]

theorem sum_cell_lengths (cs : List (List Bool)) :
    ∑ k ∈ range cs.length, (cs.getD k []).length = cs.flatten.length := by
  rw [← take_flatten_length, List.take_length]

theorem take_drop_flatten (cs : List (List Bool)) (k : ℕ) :
    (cs.take k).flatten.length + (cs.drop k).flatten.length = cs.flatten.length := by
  have h := congrArg (fun l : List (List Bool) => l.flatten.length) (List.take_append_drop k cs)
  simp only [List.flatten_append, List.length_append] at h
  exact h

theorem take_flatten_le (cs : List (List Bool)) (k : ℕ) :
    (cs.take k).flatten.length ≤ cs.flatten.length := by
  have := take_drop_flatten cs k; omega

theorem take_succ_flatten (cs : List (List Bool)) (k : ℕ) :
    (cs.take (k + 1)).flatten.length = (cs.take k).flatten.length + (cs.getD k []).length := by
  rw [take_flatten_length, take_flatten_length, sum_range_succ]

theorem drop_flatten_le (cs : List (List Bool)) (k : ℕ) :
    (cs.drop k).flatten.length ≤ cs.flatten.length := by
  have := take_drop_flatten cs k; omega

theorem getD_mem (cs : List (List Bool)) (k : ℕ) (hk : k < cs.length) : cs.getD k [] ∈ cs := by
  rw [List.getD_eq_getElem _ _ hk]; exact List.getElem_mem hk

/-! ## Word products -/

section Words

variable {n : ℕ} (M₀ M₁ : Matrix (Fin (n + 1)) (Fin (n + 1)) ℝ)

/-- The letter matrix. -/
def lmat (b : Bool) : Matrix (Fin (n + 1)) (Fin (n + 1)) ℝ := if b then M₁ else M₀

/-- The product of a word read in order, its first letter applied first:
`wprod [b₁, …, b_L] = M_(b_L) ⋯ M_(b₁)`. -/
def wprod : List Bool → Matrix (Fin (n + 1)) (Fin (n + 1)) ℝ
  | [] => 1
  | b :: w => wprod w * lmat M₀ M₁ b

/-- The average letter matrix `A = (M₀ + M₁)/2`. -/
noncomputable def avgM : Matrix (Fin (n + 1)) (Fin (n + 1)) ℝ := (1 / 2 : ℝ) • (M₀ + M₁)

theorem wprod_append (u v : List Bool) : wprod M₀ M₁ (u ++ v) = wprod M₀ M₁ v * wprod M₀ M₁ u := by
  induction u with
  | nil => simp [wprod]
  | cons b u ih => simp [wprod, ih, Matrix.mul_assoc]

theorem wprod_concat (u : List Bool) (b : Bool) :
    wprod M₀ M₁ (u ++ [b]) = lmat M₀ M₁ b * wprod M₀ M₁ u := by
  rw [wprod_append]; simp [wprod]

/-- The average of `wprod` over uniform words of length `L` is `A^L`. -/
theorem Ex_wprod (L : ℕ) (i j : Fin (n + 1)) :
    Collatz.L5354.Ex Collatz.L5354.unif L (fun w => wprod M₀ M₁ w i j) = (avgM M₀ M₁ ^ L) i j := by
  induction L generalizing j with
  | zero => simp [Collatz.L5354.Ex_zero, wprod]
  | succ L ih =>
    rw [Collatz.L5354.Ex_succ]
    simp only [wprod, Matrix.mul_apply]
    simp_rw [Collatz.L5354.Ex_sum, Collatz.L5354.Ex_mul_const, ih]
    rw [pow_succ, Matrix.mul_apply]
    simp only [Fintype.univ_bool, Finset.mem_singleton, Bool.true_eq_false, not_false_eq_true,
      Finset.sum_insert, Finset.sum_singleton, Collatz.L5354.unif, lmat, avgM, Matrix.smul_apply,
      Matrix.add_apply, smul_eq_mul, if_true, Bool.false_eq_true, if_false]
    rw [Finset.mul_sum, Finset.mul_sum, ← Finset.sum_add_distrib]
    exact Finset.sum_congr rfl fun k _ => by ring

/-- The telescoping identity over a list of cells. -/
theorem wprod_tele (cs : List (List Bool)) :
    wprod M₀ M₁ cs.flatten - avgM M₀ M₁ ^ cs.flatten.length =
      ∑ k ∈ Finset.range cs.length, wprod M₀ M₁ (cs.drop (k + 1)).flatten *
        (wprod M₀ M₁ (cs.getD k []) - avgM M₀ M₁ ^ (cs.getD k []).length) *
          avgM M₀ M₁ ^ (cs.take k).flatten.length := by
  induction cs using List.reverseRecOn with
  | nil => simp [wprod]
  | append_singleton cs c ih =>
    rw [List.flatten_append, List.flatten_singleton, List.length_append, wprod_append,
      List.length_append, List.length_singleton, Finset.sum_range_succ]
    have e1 : ∀ k ∈ Finset.range cs.length,
        wprod M₀ M₁ ((cs ++ [c]).drop (k + 1)).flatten *
          (wprod M₀ M₁ ((cs ++ [c]).getD k []) - avgM M₀ M₁ ^ ((cs ++ [c]).getD k []).length) *
            avgM M₀ M₁ ^ ((cs ++ [c]).take k).flatten.length =
        wprod M₀ M₁ c * (wprod M₀ M₁ (cs.drop (k + 1)).flatten *
          (wprod M₀ M₁ (cs.getD k []) - avgM M₀ M₁ ^ (cs.getD k []).length) *
            avgM M₀ M₁ ^ (cs.take k).flatten.length) := by
      intro k hk
      have hk' : k < cs.length := Finset.mem_range.1 hk
      rw [List.drop_append_of_le_length (by omega), List.flatten_append, List.flatten_singleton,
        wprod_append, List.getD_append _ _ _ _ hk', List.take_append_of_le_length hk'.le]
      simp only [Matrix.mul_assoc]
    rw [Finset.sum_congr rfl e1, ← Finset.mul_sum, ← ih]
    have e2 : (cs ++ [c]).drop (cs.length + 1) = [] := by simp
    have e3 : (cs ++ [c]).getD cs.length [] = c := by simp
    have e4 : (cs ++ [c]).take cs.length = cs := by simp
    rw [e2, e3, e4, add_comm cs.flatten.length c.length, pow_add]
    simp only [List.flatten_nil, wprod, Matrix.one_mul]
    rw [Matrix.mul_sub, Matrix.sub_mul]
    noncomm_ring

section Fam

variable {M₀ M₁}

theorem lmat_nonneg (h0 : ∀ i j, 0 ≤ M₀ i j) (h1 : ∀ i j, 0 ≤ M₁ i j) (b : Bool) (i j : Fin (n + 1)) : 0 ≤ lmat M₀ M₁ b i j := by
  cases b <;> simp [lmat, h0, h1]

theorem avgM_nonneg (h0 : ∀ i j, 0 ≤ M₀ i j) (h1 : ∀ i j, 0 ≤ M₁ i j) (i j : Fin (n + 1)) : 0 ≤ avgM M₀ M₁ i j := by
  simp only [avgM, Matrix.smul_apply, Matrix.add_apply, smul_eq_mul]
  have := h0 i j; have := h1 i j; positivity

theorem lmat_le_two_avg (h0 : ∀ i j, 0 ≤ M₀ i j) (h1 : ∀ i j, 0 ≤ M₁ i j) (b : Bool) (i j : Fin (n + 1)) : lmat M₀ M₁ b i j ≤ 2 * avgM M₀ M₁ i j := by
  simp only [avgM, Matrix.smul_apply, Matrix.add_apply, smul_eq_mul]
  cases b <;> simp [lmat] <;> linarith [h0 i j, h1 i j]

theorem wprod_nonneg (h0 : ∀ i j, 0 ≤ M₀ i j) (h1 : ∀ i j, 0 ≤ M₁ i j) (w : List Bool) (i j : Fin (n + 1)) : 0 ≤ wprod M₀ M₁ w i j := by
  induction w generalizing j with
  | nil => simp only [wprod, Matrix.one_apply]; split_ifs <;> norm_num
  | cons b w ih =>
    simp only [wprod, Matrix.mul_apply]
    exact Finset.sum_nonneg fun k _ => mul_nonneg (ih k) (lmat_nonneg h0 h1 b k j)

theorem lmat_diag (hdg : ∀ i, M₀ i i = M₁ i i) (b : Bool) (i : Fin (n + 1)) : lmat M₀ M₁ b i i = avgM M₀ M₁ i i := by
  simp only [avgM, Matrix.smul_apply, Matrix.add_apply, smul_eq_mul]
  cases b <;> simp [lmat, hdg] <;> ring

theorem lmat_lower (u0 : ∀ i j, j < i → M₀ i j = 0) (u1 : ∀ i j, j < i → M₁ i j = 0) (b : Bool) (i j : Fin (n + 1)) (h : j < i) : lmat M₀ M₁ b i j = 0 := by
  cases b <;> simp [lmat, u0, u1, h]

theorem avgM_lower (u0 : ∀ i j, j < i → M₀ i j = 0) (u1 : ∀ i j, j < i → M₁ i j = 0) (i j : Fin (n + 1)) (h : j < i) : avgM M₀ M₁ i j = 0 := by
  simp [avgM, u0 i j h, u1 i j h]

theorem wprod_lower (u0 : ∀ i j, j < i → M₀ i j = 0) (u1 : ∀ i j, j < i → M₁ i j = 0) (w : List Bool) (i j : Fin (n + 1)) (h : j < i) : wprod M₀ M₁ w i j = 0 := by
  induction w generalizing j with
  | nil => simp [wprod, Matrix.one_apply, (ne_of_lt h).symm]
  | cons b w ih =>
    simp only [wprod, Matrix.mul_apply]
    refine Finset.sum_eq_zero fun k _ => ?_
    rcases lt_or_ge k i with hk | hk
    · rw [ih k hk, zero_mul]
    · rw [lmat_lower u0 u1 b k j (lt_of_lt_of_le h hk), mul_zero]

/-- Domination of word products by powers of the average matrix. -/
theorem wprod_le_avg (h0 : ∀ i j, 0 ≤ M₀ i j) (h1 : ∀ i j, 0 ≤ M₁ i j) (u0 : ∀ i j, j < i → M₀ i j = 0) (u1 : ∀ i j, j < i → M₁ i j = 0)
    (hdg : ∀ i, M₀ i i = M₁ i i) (w : List Bool) (i j : Fin (n + 1)) :
    wprod M₀ M₁ w i j ≤ 2 ^ (j.val - i.val) * (avgM M₀ M₁ ^ w.length) i j := by
  induction w generalizing j with
  | nil =>
    simp only [wprod, List.length_nil, pow_zero, Matrix.one_apply]
    split_ifs
    · simpa using one_le_pow₀ (by norm_num : (1 : ℝ) ≤ 2)
    · simp
  | cons b w ih =>
    simp only [wprod, List.length_cons, pow_succ, Matrix.mul_apply, Finset.mul_sum]
    refine Finset.sum_le_sum fun k _ => ?_
    have hA := pow_nonneg' (avgM M₀ M₁) (avgM_nonneg h0 h1) w.length i k
    have hR : 0 ≤ 2 ^ (j.val - i.val) * ((avgM M₀ M₁ ^ w.length) i k * avgM M₀ M₁ k j) :=
      mul_nonneg (by positivity) (mul_nonneg hA (avgM_nonneg h0 h1 k j))
    by_cases hki : k < i
    · rw [wprod_lower u0 u1 w i k hki, zero_mul]; exact hR
    by_cases hjk : j < k
    · rw [lmat_lower u0 u1 b k j hjk, mul_zero]; exact hR
    push Not at hki hjk
    have hW := wprod_nonneg h0 h1 w i k
    rcases hjk.lt_or_eq with hkj | hkj
    · have hik : k.val - i.val + 1 ≤ j.val - i.val := by
        have : k.val < j.val := hkj; have : i.val ≤ k.val := hki; omega
      have h2 : (2 : ℝ) ^ (k.val - i.val) * 2 ≤ 2 ^ (j.val - i.val) := by
        rw [← pow_succ]; exact pow_le_pow_right₀ (by norm_num) hik
      calc wprod M₀ M₁ w i k * lmat M₀ M₁ b k j
          ≤ (2 ^ (k.val - i.val) * (avgM M₀ M₁ ^ w.length) i k) * (2 * avgM M₀ M₁ k j) :=
            mul_le_mul (ih k) (lmat_le_two_avg h0 h1 b k j) (lmat_nonneg h0 h1 b k j)
              (by positivity)
        _ = (2 ^ (k.val - i.val) * 2) * ((avgM M₀ M₁ ^ w.length) i k * avgM M₀ M₁ k j) := by ring
        _ ≤ _ := mul_le_mul_of_nonneg_right h2 (mul_nonneg hA (avgM_nonneg h0 h1 k j))
    · subst hkj
      rw [lmat_diag hdg]
      calc wprod M₀ M₁ w i k * avgM M₀ M₁ k k
          ≤ (2 ^ (k.val - i.val) * (avgM M₀ M₁ ^ w.length) i k) * avgM M₀ M₁ k k :=
            mul_le_mul_of_nonneg_right (ih k) (avgM_nonneg h0 h1 k k)
        _ = _ := by ring

theorem wprod_diag (u0 : ∀ i j, j < i → M₀ i j = 0) (u1 : ∀ i j, j < i → M₁ i j = 0)
    (hdg : ∀ i, M₀ i i = M₁ i i) (w : List Bool) (j : Fin (n + 1)) :
    wprod M₀ M₁ w j j = avgM M₀ M₁ j j ^ w.length := by
  induction w with
  | nil => simp [wprod]
  | cons b w ih =>
    simp only [wprod, Matrix.mul_apply, List.length_cons, pow_succ]
    rw [Finset.sum_eq_single j]
    · rw [ih, lmat_diag hdg]
    · intro k _ hkj
      rcases lt_or_gt_of_ne hkj with h | h
      · rw [wprod_lower u0 u1 w j k h, zero_mul]
      · rw [lmat_lower u0 u1 b k j h, mul_zero]
    · simp

/-- The bridge increment into a critical row `l`: the entry `(l, m)` gains
`∑_(k>l) M_b(l,k) X(k,m)` when the letter `b` is read after `X`. -/
noncomputable def bridge (M₀ M₁ : Matrix (Fin (n + 1)) (Fin (n + 1)) ℝ) (l m : Fin (n + 1)) (x : List Bool) (b : Bool) : ℝ :=
  ∑ k ∈ Finset.univ.filter (fun k => l < k), lmat M₀ M₁ b l k * wprod M₀ M₁ x k m

theorem wprod_concat_crit (u0 : ∀ i j, j < i → M₀ i j = 0) (u1 : ∀ i j, j < i → M₁ i j = 0)
    (hdg : ∀ i, M₀ i i = M₁ i i) (l m : Fin (n + 1)) (hl : avgM M₀ M₁ l l = 1)
    (x : List Bool) (b : Bool) :
    wprod M₀ M₁ (x ++ [b]) l m = wprod M₀ M₁ x l m + bridge M₀ M₁ l m x b := by
  rw [wprod_concat, Matrix.mul_apply, bridge]
  rw [← Finset.sum_filter_add_sum_filter_not Finset.univ (fun k => l < k), add_comm]
  congr 1
  rw [Finset.sum_eq_single l]
  · rw [lmat_diag hdg, hl, one_mul]
  · intro k hk hkl
    simp only [Finset.mem_filter, Finset.mem_univ, true_and, not_lt] at hk
    rw [lmat_lower u0 u1 b l k (lt_of_le_of_ne hk hkl), zero_mul]
  · simp

/-- In a first-order pair `l < m` (critical, every chain at most two
critical coordinates), a chain `l → k → k' → m` with `k' ≠ m` runs
through noncritical coordinates from `k` to `k'`, and `k' → m` carries
at most one critical coordinate. -/
theorem first_order_chain (A : Matrix (Fin (n + 1)) (Fin (n + 1)) ℝ) {l m k k' : Fin (n + 1)}
    (hl : A l l = 1) (hm : A m m = 1) (hfo : ∀ c, Ch A l m c → c ≤ 2) (hlk : l < k)
    (hA : 0 < A l k) (hk'm : k' < m) {c₂ c₃ : ℕ} (h₂ : Ch A k k' c₂) (h₃ : Ch A k' m c₃) :
    c₂ = 0 ∧ c₃ ≤ 1 := by
  have hcl : crit A l = 1 := by simp [crit, hl]
  have hcm : crit A m = 1 := by simp [crit, hm]
  have e1 : Ch A l k (crit A l + crit A k) := Ch.step (Ch.refl l) hlk hA
  have e2 := Ch.trans A (Ch.trans A e1 h₂) h₃
  have b1 := hfo _ e2
  have b2 := Ch.count_ge2 A h₃ hk'm
  have b3 := Ch.crit_le A h₂
  have b4 := Ch.crit_start A h₂
  omega

end Fam

/-- The standing hypotheses of the critical analysis: a nonnegative upper
triangular pair with common diagonal, diagonal at most one, and the
noncritical diagonal entries at most `ρ < ρ₁ < 1`. -/
structure Hyp (M₀ M₁ : Matrix (Fin (n + 1)) (Fin (n + 1)) ℝ) (ρ ρ₁ : ℝ) : Prop where
  h0 : ∀ i j, 0 ≤ M₀ i j
  h1 : ∀ i j, 0 ≤ M₁ i j
  u0 : ∀ i j, j < i → M₀ i j = 0
  u1 : ∀ i j, j < i → M₁ i j = 0
  hdg : ∀ i, M₀ i i = M₁ i i
  hρ0 : 0 ≤ ρ
  hρρ₁ : ρ < ρ₁
  hρ₁ : ρ₁ < 1
  hρ : ∀ j, avgM M₀ M₁ j j ≠ 1 → avgM M₀ M₁ j j ≤ ρ

section HypSec

variable {M₀ M₁} {ρ ρ₁ : ℝ} (H : Hyp M₀ M₁ ρ ρ₁)
include H

theorem Hyp.Ann : ∀ i j, 0 ≤ avgM M₀ M₁ i j := avgM_nonneg H.h0 H.h1
theorem Hyp.Aut : ∀ i j, j < i → avgM M₀ M₁ i j = 0 := avgM_lower H.u0 H.u1

/-- The entry bound of `pow_entry_bound` for `A`, transferred to words. -/
theorem Hyp.wprod_bound (x y : Fin (n + 1)) (K : ℕ) (hK : ∀ c, Ch (avgM M₀ M₁) x y c → c ≤ K) :
    ∃ C, 0 ≤ C ∧ ∀ w : List Bool, wprod M₀ M₁ w x y ≤ C * wt ρ₁ K w.length := by
  obtain ⟨C, hC0, hC⟩ := pow_entry_bound (avgM M₀ M₁) H.Ann H.Aut H.hρ0 H.hρρ₁ H.hρ₁ H.hρ x y K hK
  refine ⟨2 ^ (y.val - x.val) * C, by positivity, fun w => ?_⟩
  calc wprod M₀ M₁ w x y ≤ 2 ^ (y.val - x.val) * (avgM M₀ M₁ ^ w.length) x y :=
        wprod_le_avg H.h0 H.h1 H.u0 H.u1 H.hdg w x y
    _ ≤ 2 ^ (y.val - x.val) * (C * wt ρ₁ K w.length) := by gcongr; exact hC _
    _ = _ := by ring

/-- No chain: the word entries vanish. -/
theorem Hyp.wprod_zero (x y : Fin (n + 1)) (h : ∀ c, ¬ Ch (avgM M₀ M₁) x y c) (w : List Bool) :
    wprod M₀ M₁ w x y = 0 := by
  have h1 := wprod_le_avg H.h0 H.h1 H.u0 H.u1 H.hdg w x y
  have h2 : (avgM M₀ M₁ ^ w.length) x y = 0 := by
    by_contra hne
    obtain ⟨c, hc⟩ := Ch.of_ne (avgM M₀ M₁) H.Ann H.Aut _ x y hne
    exact h c hc
  rw [h2, mul_zero] at h1
  exact le_antisymm h1 (wprod_nonneg H.h0 H.h1 w x y)

theorem Hyp.pair_bound {l m k k' : Fin (n + 1)} (hl : avgM M₀ M₁ l l = 1)
    (hm : avgM M₀ M₁ m m = 1) (hfo : ∀ c, Ch (avgM M₀ M₁) l m c → c ≤ 2) (hlk : l < k)
    (hA : 0 < avgM M₀ M₁ l k) (hk'm : k' < m) :
    ∃ C, 0 ≤ C ∧ ∀ x y : List Bool,
      wprod M₀ M₁ x k k' * wprod M₀ M₁ y k' m ≤ C * ρ₁ ^ x.length := by
  by_cases h2 : ∃ c, Ch (avgM M₀ M₁) k k' c
  · by_cases h3 : ∃ c, Ch (avgM M₀ M₁) k' m c
    · obtain ⟨c2, hc2⟩ := h2
      obtain ⟨c3, hc3⟩ := h3
      obtain ⟨C1, hC10, hC1⟩ := H.wprod_bound k k' 0 fun c hc =>
        (first_order_chain _ hl hm hfo hlk hA hk'm hc hc3).1.le
      obtain ⟨C2, hC20, hC2⟩ := H.wprod_bound k' m 1 fun c hc =>
        (first_order_chain _ hl hm hfo hlk hA hk'm hc2 hc).2
      refine ⟨C1 * C2, mul_nonneg hC10 hC20, fun x y => ?_⟩
      have e1 := hC1 x
      have e2 := hC2 y
      simp only [wt, pow_zero, mul_one] at e1 e2
      calc wprod M₀ M₁ x k k' * wprod M₀ M₁ y k' m ≤ (C1 * ρ₁ ^ x.length) * C2 :=
            mul_le_mul e1 e2 (wprod_nonneg H.h0 H.h1 _ _ _) (by
              have := pow_nonneg (H.hρ0.trans H.hρρ₁.le) x.length; positivity)
        _ = C1 * C2 * ρ₁ ^ x.length := by ring
    · push Not at h3
      exact ⟨0, le_rfl, fun x y => by rw [H.wprod_zero k' m h3 y]; simp⟩
  · push Not at h2
    exact ⟨0, le_rfl, fun x y => by rw [H.wprod_zero k k' h2 x]; simp⟩

theorem Hyp.lmat_le (b : Bool) (i j : Fin (n + 1)) : lmat M₀ M₁ b i j ≤ 2 * avgM M₀ M₁ i j :=
  lmat_le_two_avg H.h0 H.h1 b i j

/-- The bridge into a first-order pair forgets the distant past
geometrically. -/
theorem Hyp.bridge_tail {l m : Fin (n + 1)} (hl : avgM M₀ M₁ l l = 1)
    (hm : avgM M₀ M₁ m m = 1) (hfo : ∀ c, Ch (avgM M₀ M₁) l m c → c ≤ 2) :
    ∃ C, 0 ≤ C ∧ ∀ (x y : List Bool) (b : Bool),
      |bridge M₀ M₁ l m (y ++ x) b - bridge M₀ M₁ l m x b| ≤ C * ρ₁ ^ x.length := by
  classical
  have hP : ∀ k k', l < k → 0 < avgM M₀ M₁ l k → k' < m → ∃ C, 0 ≤ C ∧ ∀ x y : List Bool,
      wprod M₀ M₁ x k k' * wprod M₀ M₁ y k' m ≤ C * ρ₁ ^ x.length :=
    fun k k' hlk hA hk'm => H.pair_bound hl hm hfo hlk hA hk'm
  choose! Cp hCp0 hCp using hP
  set Tk := Finset.univ.filter (fun k => l < k)
  set Tk' := Finset.univ.filter (fun k' => k' < m)
  -- the difference of the bridges
  have hdiff : ∀ (x y : List Bool) (b : Bool), bridge M₀ M₁ l m (y ++ x) b -
      bridge M₀ M₁ l m x b = ∑ k ∈ Tk, lmat M₀ M₁ b l k *
        ∑ k' ∈ Tk', wprod M₀ M₁ x k k' * wprod M₀ M₁ y k' m := by
    intro x y b
    simp only [bridge, ← Finset.sum_sub_distrib, ← mul_sub]
    refine Finset.sum_congr rfl fun k _ => ?_
    have hsplit : ∑ k' ∈ Finset.univ.filter (fun k' => ¬ k' < m),
        wprod M₀ M₁ x k k' * wprod M₀ M₁ y k' m = wprod M₀ M₁ x k m := by
      rw [Finset.sum_eq_single_of_mem m (by simp)]
      · rw [wprod_diag H.u0 H.u1 H.hdg, hm, one_pow, mul_one]
      · intro k' hk' hne
        simp only [Finset.mem_filter, Finset.mem_univ, true_and, not_lt] at hk'
        rw [wprod_lower H.u0 H.u1 y k' m (lt_of_le_of_ne hk' (Ne.symm hne)), mul_zero]
    rw [wprod_append, Matrix.mul_apply,
      ← Finset.sum_filter_add_sum_filter_not Finset.univ (fun k' => k' < m), hsplit]
    ring
  set C := ∑ k ∈ Tk, ∑ k' ∈ Tk', 2 * avgM M₀ M₁ l k * Cp k k'
  refine ⟨C, ?_, fun x y b => ?_⟩
  · refine Finset.sum_nonneg fun k hk => Finset.sum_nonneg fun k' hk' => ?_
    rcases (H.Ann l k).lt_or_eq with hA | hA
    · simp only [Tk, Tk', Finset.mem_filter, Finset.mem_univ, true_and] at hk hk'
      exact mul_nonneg (by linarith) (hCp0 k k' hk hA hk')
    · rw [← hA]; simp
  rw [hdiff, abs_of_nonneg (Finset.sum_nonneg fun k _ => mul_nonneg (lmat_nonneg H.h0 H.h1 _ _ _)
    (Finset.sum_nonneg fun k' _ => mul_nonneg (wprod_nonneg H.h0 H.h1 _ _ _)
      (wprod_nonneg H.h0 H.h1 _ _ _)))]
  simp only [C, Finset.sum_mul, Finset.mul_sum]
  refine Finset.sum_le_sum fun k hk => Finset.sum_le_sum fun k' hk' => ?_
  simp only [Tk, Tk', Finset.mem_filter, Finset.mem_univ, true_and] at hk hk'
  have hW := mul_nonneg (wprod_nonneg H.h0 H.h1 x k k') (wprod_nonneg H.h0 H.h1 y k' m)
  rcases (H.Ann l k).lt_or_eq with hA | hA
  · calc lmat M₀ M₁ b l k * (wprod M₀ M₁ x k k' * wprod M₀ M₁ y k' m)
        ≤ (2 * avgM M₀ M₁ l k) * (Cp k k' * ρ₁ ^ x.length) :=
          mul_le_mul (H.lmat_le b l k) (hCp k k' hk hA hk' x y) hW (by linarith)
      _ = _ := by ring
  · have hle := H.lmat_le b l k
    rw [← hA, mul_zero] at hle
    have h0 : lmat M₀ M₁ b l k = 0 := le_antisymm hle (lmat_nonneg H.h0 H.h1 _ _ _)
    rw [h0, ← hA]; simp

/-- The bridge expansion of a first-order entry of a word product. -/
theorem Hyp.wprod_bridge_sum {l m : Fin (n + 1)} (hl : avgM M₀ M₁ l l = 1) (hlm : l < m)
    (c : List Bool) : wprod M₀ M₁ c l m =
      ∑ t ∈ Finset.range c.length, bridge M₀ M₁ l m (c.take t) (c.getD t false) := by
  induction c using List.reverseRecOn with
  | nil => simp [wprod, Matrix.one_apply, hlm.ne]
  | append_singleton c b ih =>
    rw [wprod_concat_crit H.u0 H.u1 H.hdg l m hl, ih, List.length_append, List.length_singleton,
      Finset.sum_range_succ]
    congr 1
    · refine Finset.sum_congr rfl fun t ht => ?_
      have ht' : t < c.length := Finset.mem_range.1 ht
      rw [List.take_append_of_le_length ht'.le, List.getD_append _ _ _ _ ht']
    · rw [List.take_left' rfl, List.getD_append_right _ _ _ _ le_rfl]
      simp

/-- The same expansion for the powers of `A`. -/
theorem Hyp.pow_bridge_sum {l m : Fin (n + 1)} (hl : avgM M₀ M₁ l l = 1) (hlm : l < m)
    (L : ℕ) : (avgM M₀ M₁ ^ L) l m = ∑ t ∈ Finset.range L,
      ∑ k ∈ Finset.univ.filter (fun k => l < k), avgM M₀ M₁ l k * (avgM M₀ M₁ ^ t) k m := by
  induction L with
  | zero => simp [Matrix.one_apply, hlm.ne]
  | succ L ih =>
    rw [Finset.sum_range_succ, ← ih, pow_succ', Matrix.mul_apply]
    rw [← Finset.sum_filter_add_sum_filter_not Finset.univ (fun k => l < k), add_comm]
    congr 1
    rw [Finset.sum_eq_single_of_mem l (by simp)]
    · rw [hl, one_mul]
    · intro k hk hkl
      simp only [Finset.mem_filter, Finset.mem_univ, true_and, not_lt] at hk
      rw [H.Aut l k (lt_of_le_of_ne hk hkl), zero_mul]

theorem Hyp.Ant (N : ℕ) (i j : Fin (n + 1)) : 0 ≤ (avgM M₀ M₁ ^ N) i j :=
  pow_nonneg' _ H.Ann N i j

theorem Hyp.pair_bound_pow {l m k k' : Fin (n + 1)} (hl : avgM M₀ M₁ l l = 1)
    (hm : avgM M₀ M₁ m m = 1) (hfo : ∀ c, Ch (avgM M₀ M₁) l m c → c ≤ 2) (hlk : l < k)
    (hA : 0 < avgM M₀ M₁ l k) (hk'm : k' < m) :
    ∃ C, 0 ≤ C ∧ ∀ a b : ℕ,
      (avgM M₀ M₁ ^ a) k k' * (avgM M₀ M₁ ^ b) k' m ≤ C * ρ₁ ^ a := by
  have hn := H.Ann; have hu := H.Aut
  by_cases h2 : ∃ c, Ch (avgM M₀ M₁) k k' c
  · by_cases h3 : ∃ c, Ch (avgM M₀ M₁) k' m c
    · obtain ⟨c2, hc2⟩ := h2
      obtain ⟨c3, hc3⟩ := h3
      obtain ⟨C1, hC10, hC1⟩ := pow_entry_bound _ hn hu H.hρ0 H.hρρ₁ H.hρ₁ H.hρ k k' 0
        fun c hc => (first_order_chain _ hl hm hfo hlk hA hk'm hc hc3).1.le
      obtain ⟨C2, hC20, hC2⟩ := pow_entry_bound _ hn hu H.hρ0 H.hρρ₁ H.hρ₁ H.hρ k' m 1
        fun c hc => (first_order_chain _ hl hm hfo hlk hA hk'm hc2 hc).2
      refine ⟨C1 * C2, mul_nonneg hC10 hC20, fun a b => ?_⟩
      have e1 := hC1 a
      have e2 := hC2 b
      simp only [wt, pow_zero, mul_one] at e1 e2
      calc (avgM M₀ M₁ ^ a) k k' * (avgM M₀ M₁ ^ b) k' m ≤ (C1 * ρ₁ ^ a) * C2 :=
            mul_le_mul e1 e2 (H.Ant _ _ _) (by
              have := pow_nonneg (H.hρ0.trans H.hρρ₁.le) a; positivity)
        _ = C1 * C2 * ρ₁ ^ a := by ring
    · push Not at h3
      refine ⟨0, le_rfl, fun a b => ?_⟩
      have : (avgM M₀ M₁ ^ b) k' m = 0 := by
        by_contra hne; obtain ⟨c, hc⟩ := Ch.of_ne _ hn hu b k' m hne; exact h3 c hc
      rw [this]; simp
  · push Not at h2
    refine ⟨0, le_rfl, fun a b => ?_⟩
    have : (avgM M₀ M₁ ^ a) k k' = 0 := by
      by_contra hne; obtain ⟨c, hc⟩ := Ch.of_ne _ hn hu a k k' hne; exact h2 c hc
    rw [this]; simp

/-- The bridge weights of `A` settle geometrically:
`β_t = ∑_(k>l) A(l,k) (A^t)(k,m)` is within `C ρ₁^W` of `β_W` for `t ≥ W`. -/
theorem Hyp.beta_tail {l m : Fin (n + 1)} (hl : avgM M₀ M₁ l l = 1)
    (hm : avgM M₀ M₁ m m = 1) (hfo : ∀ c, Ch (avgM M₀ M₁) l m c → c ≤ 2) :
    ∃ C, 0 ≤ C ∧ ∀ W a : ℕ,
      |∑ k ∈ Finset.univ.filter (fun k => l < k), avgM M₀ M₁ l k * (avgM M₀ M₁ ^ (a + W)) k m -
        ∑ k ∈ Finset.univ.filter (fun k => l < k), avgM M₀ M₁ l k * (avgM M₀ M₁ ^ W) k m| ≤
        C * ρ₁ ^ W := by
  classical
  have hP : ∀ k k', l < k → 0 < avgM M₀ M₁ l k → k' < m → ∃ C, 0 ≤ C ∧ ∀ a b : ℕ,
      (avgM M₀ M₁ ^ a) k k' * (avgM M₀ M₁ ^ b) k' m ≤ C * ρ₁ ^ a :=
    fun k k' hlk hA hk'm => H.pair_bound_pow hl hm hfo hlk hA hk'm
  choose! Cp hCp0 hCp using hP
  set Tk := Finset.univ.filter (fun k => l < k)
  set Tk' := Finset.univ.filter (fun k' => k' < m)
  have hdiff : ∀ W a : ℕ, ∑ k ∈ Tk, avgM M₀ M₁ l k * (avgM M₀ M₁ ^ (a + W)) k m -
      ∑ k ∈ Tk, avgM M₀ M₁ l k * (avgM M₀ M₁ ^ W) k m = ∑ k ∈ Tk, avgM M₀ M₁ l k *
        ∑ k' ∈ Tk', (avgM M₀ M₁ ^ W) k k' * (avgM M₀ M₁ ^ a) k' m := by
    intro W a
    rw [← Finset.sum_sub_distrib]
    refine Finset.sum_congr rfl fun k _ => ?_
    rw [← mul_sub]
    congr 1
    have hsplit : ∑ k' ∈ Finset.univ.filter (fun k' => ¬ k' < m),
        (avgM M₀ M₁ ^ W) k k' * (avgM M₀ M₁ ^ a) k' m = (avgM M₀ M₁ ^ W) k m := by
      rw [Finset.sum_eq_single_of_mem m (by simp)]
      · rw [pow_diag _ H.Aut, hm, one_pow, mul_one]
      · intro k' hk' hne
        simp only [Finset.mem_filter, Finset.mem_univ, true_and, not_lt] at hk'
        rw [pow_lower _ H.Aut a k' m (lt_of_le_of_ne hk' (Ne.symm hne)), mul_zero]
    rw [add_comm a W, pow_add, Matrix.mul_apply,
      ← Finset.sum_filter_add_sum_filter_not Finset.univ (fun k' => k' < m), hsplit]
    ring
  set C := ∑ k ∈ Tk, ∑ k' ∈ Tk', avgM M₀ M₁ l k * Cp k k'
  refine ⟨C, ?_, fun W a => ?_⟩
  · refine Finset.sum_nonneg fun k hk => Finset.sum_nonneg fun k' hk' => ?_
    rcases (H.Ann l k).lt_or_eq with hA | hA
    · simp only [Tk, Tk', Finset.mem_filter, Finset.mem_univ, true_and] at hk hk'
      exact mul_nonneg hA.le (hCp0 k k' hk hA hk')
    · rw [← hA]; simp
  rw [hdiff, abs_of_nonneg (Finset.sum_nonneg fun k _ => mul_nonneg (H.Ann _ _)
    (Finset.sum_nonneg fun k' _ => mul_nonneg (H.Ant _ _ _) (H.Ant _ _ _)))]
  simp only [C, Finset.sum_mul, Finset.mul_sum]
  refine Finset.sum_le_sum fun k hk => Finset.sum_le_sum fun k' hk' => ?_
  simp only [Tk, Tk', Finset.mem_filter, Finset.mem_univ, true_and] at hk hk'
  rcases (H.Ann l k).lt_or_eq with hA | hA
  · calc avgM M₀ M₁ l k * ((avgM M₀ M₁ ^ W) k k' * (avgM M₀ M₁ ^ a) k' m)
        ≤ avgM M₀ M₁ l k * (Cp k k' * ρ₁ ^ W) :=
          mul_le_mul_of_nonneg_left (hCp k k' hk hA hk' W a) hA.le
      _ = _ := by ring
  · rw [← hA]; simp

theorem Hyp.bridge_nonneg (l m : Fin (n + 1)) (x : List Bool) (b : Bool) :
    0 ≤ bridge M₀ M₁ l m x b :=
  Finset.sum_nonneg fun k _ => mul_nonneg (lmat_nonneg H.h0 H.h1 _ _ _) (wprod_nonneg H.h0 H.h1 _ _ _)

/-- Bridges and their `A`-averages are bounded. -/
theorem Hyp.bridge_bound {l m : Fin (n + 1)} (hl : avgM M₀ M₁ l l = 1)
    (hfo : ∀ c, Ch (avgM M₀ M₁) l m c → c ≤ 2) :
    ∃ B, 0 ≤ B ∧ (∀ x b, bridge M₀ M₁ l m x b ≤ B) ∧
      ∀ t, ∑ k ∈ Finset.univ.filter (fun k => l < k), avgM M₀ M₁ l k * (avgM M₀ M₁ ^ t) k m ≤ B := by
  classical
  have hcl : crit (avgM M₀ M₁) l = 1 := by simp [crit, hl]
  have hK : ∀ k, l < k → 0 < avgM M₀ M₁ l k → ∀ c, Ch (avgM M₀ M₁) k m c → c ≤ 1 := by
    intro k hlk hA c hc
    have := hfo _ (Ch.trans _ (Ch.step (Ch.refl l) hlk hA) hc)
    omega
  have hW : ∀ k, l < k → 0 < avgM M₀ M₁ l k → ∃ C, 0 ≤ C ∧
      (∀ w : List Bool, wprod M₀ M₁ w k m ≤ C) ∧ ∀ t, (avgM M₀ M₁ ^ t) k m ≤ C := by
    intro k hlk hA
    obtain ⟨C1, hC10, hC1⟩ := H.wprod_bound k m 1 (hK k hlk hA)
    obtain ⟨C2, hC20, hC2⟩ := pow_entry_bound _ H.Ann H.Aut H.hρ0 H.hρρ₁ H.hρ₁ H.hρ k m 1
      (hK k hlk hA)
    refine ⟨max C1 C2, le_max_of_le_left hC10, fun w => ?_, fun t => ?_⟩
    · have := hC1 w; simp only [wt, pow_zero, mul_one] at this
      exact this.trans (le_max_left _ _)
    · have := hC2 t; simp only [wt, pow_zero, mul_one] at this
      exact this.trans (le_max_right _ _)
  choose! Ck hCk0 hCkw hCkt using hW
  set Tk := Finset.univ.filter (fun k => l < k)
  refine ⟨∑ k ∈ Tk, 2 * avgM M₀ M₁ l k * Ck k, ?_, fun x b => ?_, fun t => ?_⟩
  · refine Finset.sum_nonneg fun k hk => ?_
    rcases (H.Ann l k).lt_or_eq with hA | hA
    · simp only [Tk, Finset.mem_filter, Finset.mem_univ, true_and] at hk
      exact mul_nonneg (by linarith) (hCk0 k hk hA)
    · rw [← hA]; simp
  · refine Finset.sum_le_sum fun k hk => ?_
    simp only [Tk, Finset.mem_filter, Finset.mem_univ, true_and] at hk
    rcases (H.Ann l k).lt_or_eq with hA | hA
    · exact mul_le_mul (H.lmat_le b l k) (hCkw k hk hA x) (wprod_nonneg H.h0 H.h1 _ _ _)
        (by linarith)
    · have hle := H.lmat_le b l k
      rw [← hA, mul_zero] at hle
      have h0 : lmat M₀ M₁ b l k = 0 := le_antisymm hle (lmat_nonneg H.h0 H.h1 _ _ _)
      rw [h0, ← hA]; simp
  · refine Finset.sum_le_sum fun k hk => ?_
    simp only [Tk, Finset.mem_filter, Finset.mem_univ, true_and] at hk
    rcases (H.Ann l k).lt_or_eq with hA | hA
    · calc avgM M₀ M₁ l k * (avgM M₀ M₁ ^ t) k m ≤ avgM M₀ M₁ l k * Ck k :=
            mul_le_mul_of_nonneg_left (hCkt k hk hA t) hA.le
        _ ≤ 2 * avgM M₀ M₁ l k * Ck k := by
            have := hCk0 k hk hA; nlinarith
    · rw [← hA]; simp

/-- The window of the last `W` letters. -/
def lastW (W : ℕ) (x : List Bool) : List Bool := x.drop (x.length - W)

omit H in
theorem lastW_length (W : ℕ) (x : List Bool) (h : W ≤ x.length) : (lastW W x).length = W := by
  simp [lastW]; omega

/-- The windowed bridge sum of a cell. -/
noncomputable def winSum (M₀ M₁ : Matrix (Fin (n + 1)) (Fin (n + 1)) ℝ) (l m : Fin (n + 1))
    (W : ℕ) (c : List Bool) : ℝ :=
  ∑ t ∈ Finset.Ico W c.length, bridge M₀ M₁ l m (lastW W (c.take t)) (c.getD t false)

/-- The uniform average of a windowed bridge. -/
noncomputable def winMean (M₀ M₁ : Matrix (Fin (n + 1)) (Fin (n + 1)) ℝ) (l m : Fin (n + 1))
    (W : ℕ) : ℝ :=
  ∑ k ∈ Finset.univ.filter (fun k => l < k), avgM M₀ M₁ l k * (avgM M₀ M₁ ^ W) k m

/-- First-order cells: a cell product's first-order entry is within the
windowed deviation, a geometric tail and a boundary term of the same
entry of `A^L`. -/
theorem Hyp.first_order_cell {l m : Fin (n + 1)} (hl : avgM M₀ M₁ l l = 1)
    (hm : avgM M₀ M₁ m m = 1) (hlm : l < m) (hfo : ∀ c, Ch (avgM M₀ M₁) l m c → c ≤ 2) :
    ∃ C B, 0 ≤ C ∧ 0 ≤ B ∧ ∀ (W : ℕ) (c : List Bool), W ≤ c.length →
      |wprod M₀ M₁ c l m - (avgM M₀ M₁ ^ c.length) l m| ≤
        |winSum M₀ M₁ l m W c - (c.length - W) * winMean M₀ M₁ l m W| +
          c.length * C * ρ₁ ^ W + 2 * W * B := by
  obtain ⟨Cb, hCb0, hCb⟩ := H.bridge_tail hl hm hfo
  obtain ⟨Cβ, hCβ0, hCβ⟩ := H.beta_tail hl hm hfo
  obtain ⟨B, hB0, hBx, hBt⟩ := H.bridge_bound hl hfo
  refine ⟨Cb + Cβ, B, by linarith, hB0, fun W c hW => ?_⟩
  set L := c.length
  rw [H.wprod_bridge_sum hl hlm, H.pow_bridge_sum hl hlm,
    ← Finset.sum_range_add_sum_Ico _ hW, ← Finset.sum_range_add_sum_Ico _ hW]
  set f := fun t => bridge M₀ M₁ l m (c.take t) (c.getD t false)
  set β := fun t => ∑ k ∈ Finset.univ.filter (fun k => l < k),
    avgM M₀ M₁ l k * (avgM M₀ M₁ ^ t) k m
  -- the first `W` terms
  have h1 : |∑ t ∈ Finset.range W, f t| ≤ W * B := by
    rw [abs_of_nonneg (Finset.sum_nonneg fun t _ => H.bridge_nonneg _ _ _ _)]
    calc ∑ t ∈ Finset.range W, f t ≤ ∑ _t ∈ Finset.range W, B :=
          Finset.sum_le_sum fun t _ => hBx _ _
      _ = W * B := by simp
  have h2 : |∑ t ∈ Finset.range W, β t| ≤ W * B := by
    rw [abs_of_nonneg (Finset.sum_nonneg fun t _ => Finset.sum_nonneg fun k _ =>
      mul_nonneg (H.Ann _ _) (H.Ant _ _ _))]
    calc ∑ t ∈ Finset.range W, β t ≤ ∑ _t ∈ Finset.range W, B :=
          Finset.sum_le_sum fun t _ => hBt t
      _ = W * B := by simp
  -- the windowed terms
  have h3 : |∑ t ∈ Finset.Ico W L, f t - winSum M₀ M₁ l m W c| ≤ (L - W) * (Cb * ρ₁ ^ W) := by
    rw [winSum, ← Finset.sum_sub_distrib]
    refine (Finset.abs_sum_le_sum_abs _ _).trans ?_
    calc ∑ t ∈ Finset.Ico W L, |f t - bridge M₀ M₁ l m (lastW W (c.take t)) (c.getD t false)|
        ≤ ∑ _t ∈ Finset.Ico W L, Cb * ρ₁ ^ W := by
          refine Finset.sum_le_sum fun t ht => ?_
          have ht' := Finset.mem_Ico.1 ht
          have hlen : (c.take t).length = t := by simp; omega
          have hsplit : c.take t = (c.take t).take (t - W) ++ lastW W (c.take t) := by
            rw [lastW, hlen, List.take_append_drop]
          have := hCb (lastW W (c.take t)) ((c.take t).take (t - W)) (c.getD t false)
          rw [← hsplit, lastW_length W _ (by omega)] at this
          exact this
      _ = (L - W) * (Cb * ρ₁ ^ W) := by
          rw [Finset.sum_const, Nat.card_Ico, nsmul_eq_mul, Nat.cast_sub hW]
  have h4 : |∑ t ∈ Finset.Ico W L, β t - (L - W) * winMean M₀ M₁ l m W| ≤
      (L - W) * (Cβ * ρ₁ ^ W) := by
    have e : (L - W : ℝ) * winMean M₀ M₁ l m W =
        ∑ _t ∈ Finset.Ico W L, winMean M₀ M₁ l m W := by
      rw [Finset.sum_const, Nat.card_Ico, nsmul_eq_mul, Nat.cast_sub hW]
    rw [e, ← Finset.sum_sub_distrib]
    refine (Finset.abs_sum_le_sum_abs _ _).trans ?_
    calc ∑ t ∈ Finset.Ico W L, |β t - winMean M₀ M₁ l m W|
        ≤ ∑ _t ∈ Finset.Ico W L, Cβ * ρ₁ ^ W := by
          refine Finset.sum_le_sum fun t ht => ?_
          have ht' := Finset.mem_Ico.1 ht
          have := hCβ W (t - W)
          rw [show t - W + W = t by omega] at this
          exact this
      _ = (L - W) * (Cβ * ρ₁ ^ W) := by
          rw [Finset.sum_const, Nat.card_Ico, nsmul_eq_mul, Nat.cast_sub hW]
  have hLW : (0 : ℝ) ≤ L - W := by
    have : (W : ℝ) ≤ L := by exact_mod_cast hW
    linarith
  have hp : 0 ≤ ρ₁ ^ W := pow_nonneg (H.hρ0.trans H.hρρ₁.le) W
  have h5 : (L - W : ℝ) * ((Cb + Cβ) * ρ₁ ^ W) ≤ L * (Cb + Cβ) * ρ₁ ^ W := by
    have : (L - W : ℝ) ≤ L := by have : (0 : ℝ) ≤ W := by positivity
                                 linarith
    have : 0 ≤ (Cb + Cβ) * ρ₁ ^ W := by positivity
    nlinarith
  have a1 := abs_sub_le (∑ t ∈ Finset.Ico W L, f t) (winSum M₀ M₁ l m W c)
    ((L - W) * winMean M₀ M₁ l m W)
  have a2 := abs_add_le (∑ t ∈ Finset.range W, f t - ∑ t ∈ Finset.range W, β t)
    (∑ t ∈ Finset.Ico W L, f t - ∑ t ∈ Finset.Ico W L, β t)
  have a3 := abs_sub (∑ t ∈ Finset.range W, f t) (∑ t ∈ Finset.range W, β t)
  have a4 := abs_sub_le (∑ t ∈ Finset.Ico W L, f t) ((L - W) * winMean M₀ M₁ l m W)
    (∑ t ∈ Finset.Ico W L, β t)
  rw [abs_sub_comm ((L - W : ℝ) * winMean M₀ M₁ l m W)] at a4
  have e2 : (∑ t ∈ Finset.range W, f t + ∑ t ∈ Finset.Ico W L, f t) -
      (∑ t ∈ Finset.range W, β t + ∑ t ∈ Finset.Ico W L, β t) =
      (∑ t ∈ Finset.range W, f t - ∑ t ∈ Finset.range W, β t) +
      (∑ t ∈ Finset.Ico W L, f t - ∑ t ∈ Finset.Ico W L, β t) := by ring
  rw [e2]
  have : (L - W : ℝ) * (Cb * ρ₁ ^ W) + (L - W) * (Cβ * ρ₁ ^ W) =
      (L - W) * ((Cb + Cβ) * ρ₁ ^ W) := by ring
  linarith

omit H in
theorem wt_le_pow {ρ₁ : ℝ} (h0 : 0 ≤ ρ₁) (h1 : ρ₁ ≤ 1) (K a N : ℕ) (haN : a ≤ N) :
    wt ρ₁ K a ≤ ((N : ℝ) + 1) ^ (K - 1) := by
  rcases K with _ | K
  · simp only [wt, Nat.zero_sub, pow_zero]; exact pow_le_one₀ h0 h1
  · simp only [wt, Nat.add_sub_cancel]
    gcongr

/-- (B1) Rows of word products. -/
theorem Hyp.row_bound' : ∃ C, 0 ≤ C ∧ ∀ (l : Fin (n + 1)) (x : List Bool) (N : ℕ),
    x.length ≤ N → wprod M₀ M₁ x 0 l ≤ C * ((N : ℝ) + 1) ^ (kap (avgM M₀ M₁) 0 l - 1) := by
  have h : ∀ l : Fin (n + 1), ∃ C, 0 ≤ C ∧ ∀ (x : List Bool) (N : ℕ),
      x.length ≤ N → wprod M₀ M₁ x 0 l ≤ C * ((N : ℝ) + 1) ^ (kap (avgM M₀ M₁) 0 l - 1) := by
    intro l
    obtain ⟨C, hC0, hC⟩ := H.wprod_bound 0 l (kap (avgM M₀ M₁) 0 l) fun c hc => Ch.le_kap _ hc
    refine ⟨C, hC0, fun x N hx => (hC x).trans ?_⟩
    gcongr
    exact wt_le_pow (H.hρ0.trans H.hρρ₁.le) H.hρ₁.le _ _ _ hx
  choose C hC0 hC using h
  refine ⟨∑ l, C l, Finset.sum_nonneg fun l _ => hC0 l, fun l x N hx => (hC l x N hx).trans ?_⟩
  gcongr
  exact Finset.single_le_sum (fun l _ => hC0 l) (Finset.mem_univ l)

/-- (B2) Entries of cell differences. -/
theorem Hyp.diff_bound : ∃ C, 0 ≤ C ∧ ∀ (l m : Fin (n + 1)) (c : List Bool),
    |wprod M₀ M₁ c l m - (avgM M₀ M₁ ^ c.length) l m| ≤ C * wt ρ₁ (kap (avgM M₀ M₁) l m) c.length := by
  have h : ∀ l m : Fin (n + 1), ∃ C, 0 ≤ C ∧ ∀ c : List Bool,
      |wprod M₀ M₁ c l m - (avgM M₀ M₁ ^ c.length) l m| ≤
        C * wt ρ₁ (kap (avgM M₀ M₁) l m) c.length := by
    intro l m
    obtain ⟨C1, hC10, hC1⟩ := H.wprod_bound l m (kap (avgM M₀ M₁) l m) fun c hc => Ch.le_kap _ hc
    obtain ⟨C2, hC20, hC2⟩ := pow_entry_bound _ H.Ann H.Aut H.hρ0 H.hρρ₁ H.hρ₁ H.hρ l m
      (kap (avgM M₀ M₁) l m) fun c hc => Ch.le_kap _ hc
    refine ⟨C1 + C2, by linarith, fun c => ?_⟩
    have a1 := hC1 c
    have a2 := hC2 c.length
    have a3 := wprod_nonneg H.h0 H.h1 c l m
    have a4 := H.Ant c.length l m
    rw [abs_le]; constructor <;> nlinarith
  choose C hC0 hC using h
  refine ⟨∑ l, ∑ m, C l m, Finset.sum_nonneg fun l _ => Finset.sum_nonneg fun m _ => hC0 l m,
    fun l m c => (hC l m c).trans ?_⟩
  have hw := wt_nonneg (H.hρ0.trans H.hρρ₁.le) (kap (avgM M₀ M₁) l m) c.length
  gcongr
  calc C l m ≤ ∑ m', C l m' := Finset.single_le_sum (fun m' _ => hC0 l m') (Finset.mem_univ m)
    _ ≤ ∑ l', ∑ m', C l' m' := Finset.single_le_sum (f := fun l' => ∑ m', C l' m')
        (fun l' _ => Finset.sum_nonneg fun m' _ => hC0 l' m') (Finset.mem_univ l)

/-- The largest critical count of a chain leaving `m`. -/
noncomputable def kap3 (A : Matrix (Fin (n + 1)) (Fin (n + 1)) ℝ) (m : Fin (n + 1)) : ℕ :=
  Finset.univ.sup fun y => kap A m y

/-- (B3) Columns after an initial window. -/
theorem Hyp.col_bound : ∃ C, 0 ≤ C ∧ ∀ (m : Fin (n + 1)) (b : ℕ) (x : List Bool)
    (v : Fin (n + 1) → ℝ), (∀ i, 0 ≤ v i) →
    Matrix.mulVec (avgM M₀ M₁ ^ b * wprod M₀ M₁ x) v m ≤
      C * (∑ i, v i) * wt ρ₁ (kap3 (avgM M₀ M₁) m) (b + x.length) := by
  have hρ₁0 : 0 ≤ ρ₁ := H.hρ0.trans H.hρρ₁.le
  have h : ∀ m y : Fin (n + 1), ∃ C, 0 ≤ C ∧ ∀ N, (avgM M₀ M₁ ^ N) m y ≤
      C * wt ρ₁ (kap3 (avgM M₀ M₁) m) N := by
    intro m y
    obtain ⟨C, hC0, hC⟩ := pow_entry_bound _ H.Ann H.Aut H.hρ0 H.hρρ₁ H.hρ₁ H.hρ m y
      (kap3 (avgM M₀ M₁) m) fun c hc => (Ch.le_kap _ hc).trans
        (Finset.le_sup (f := fun y => kap (avgM M₀ M₁) m y) (Finset.mem_univ y))
    exact ⟨C, hC0, hC⟩
  choose C hC0 hC using h
  set C' := (2 : ℝ) ^ n * ∑ m, ∑ y, C m y
  have hC'0 : 0 ≤ C' := by
    have := Finset.sum_nonneg fun m (_ : m ∈ Finset.univ) =>
      Finset.sum_nonneg fun y (_ : y ∈ Finset.univ) => hC0 m y
    positivity
  refine ⟨C', hC'0, fun m b x v hv => ?_⟩
  -- domination of the composite
  have hdom : ∀ y, (avgM M₀ M₁ ^ b * wprod M₀ M₁ x) m y ≤
      2 ^ n * (avgM M₀ M₁ ^ (b + x.length)) m y := by
    intro y
    rw [Matrix.mul_apply, pow_add, Matrix.mul_apply, Finset.mul_sum]
    refine Finset.sum_le_sum fun j _ => ?_
    have h1 := wprod_le_avg H.h0 H.h1 H.u0 H.u1 H.hdg x j y
    have h2 : (2 : ℝ) ^ (y.val - j.val) ≤ 2 ^ n :=
      pow_le_pow_right₀ (by norm_num) (by have := y.isLt; omega)
    have h3 := H.Ant x.length j y
    have h4 := H.Ant b m j
    calc (avgM M₀ M₁ ^ b) m j * wprod M₀ M₁ x j y
        ≤ (avgM M₀ M₁ ^ b) m j * (2 ^ n * (avgM M₀ M₁ ^ x.length) j y) := by
          gcongr; exact h1.trans (mul_le_mul_of_nonneg_right h2 h3)
      _ = _ := by ring
  have hw := wt_nonneg hρ₁0 (kap3 (avgM M₀ M₁) m) (b + x.length)
  simp only [Matrix.mulVec, dotProduct]
  calc ∑ y, (avgM M₀ M₁ ^ b * wprod M₀ M₁ x) m y * v y
      ≤ ∑ y, (2 ^ n * (C m y * wt ρ₁ (kap3 (avgM M₀ M₁) m) (b + x.length))) * v y := by
        refine Finset.sum_le_sum fun y _ => mul_le_mul_of_nonneg_right ?_ (hv y)
        exact (hdom y).trans (mul_le_mul_of_nonneg_left (hC m y _) (by positivity))
    _ ≤ ∑ y, (C' * wt ρ₁ (kap3 (avgM M₀ M₁) m) (b + x.length)) * v y := by
        refine Finset.sum_le_sum fun y _ => mul_le_mul_of_nonneg_right ?_ (hv y)
        have : C m y ≤ ∑ m, ∑ y, C m y :=
          (Finset.single_le_sum (fun y _ => hC0 m y) (Finset.mem_univ y)).trans
            (Finset.single_le_sum (f := fun m => ∑ y, C m y)
              (fun m _ => Finset.sum_nonneg fun y _ => hC0 m y) (Finset.mem_univ m))
        simp only [C']
        have h2 := pow_nonneg (show (0 : ℝ) ≤ 2 by norm_num) n
        have := mul_le_mul_of_nonneg_right this hw
        have := mul_le_mul_of_nonneg_left this h2
        linarith
    _ = C' * (∑ i, v i) * wt ρ₁ (kap3 (avgM M₀ M₁) m) (b + x.length) := by
        rw [← Finset.mul_sum]; ring

theorem Hyp.exists_Ch_kap3 (m : Fin (n + 1)) :
    ∃ y, Ch (avgM M₀ M₁) m y (kap3 (avgM M₀ M₁) m) := by
  classical
  obtain ⟨y, -, hy⟩ := Finset.exists_mem_eq_sup Finset.univ Finset.univ_nonempty
    (fun y => kap (avgM M₀ M₁) m y)
  by_cases hc : ∃ c, Ch (avgM M₀ M₁) m y c
  · obtain ⟨c, hc⟩ := hc
    refine ⟨y, ?_⟩
    rw [kap3, hy]; exact exists_Ch_kap _ hc
  · push Not at hc
    have h0 : kap (avgM M₀ M₁) m y = 0 := by
      classical
      unfold kap
      have : (Finset.range (n + 2)).filter (fun c => Ch (avgM M₀ M₁) m y c) = ∅ := by
        ext c; simp [hc c]
      convert Finset.sup_empty (f := (id : ℕ → ℕ))
    have h1 : kap3 (avgM M₀ M₁) m = 0 := by rw [kap3, hy, h0]
    have h2 : crit (avgM M₀ M₁) m ≤ kap3 (avgM M₀ M₁) m :=
      (Ch.le_kap _ (Ch.refl m)).trans (Finset.le_sup (f := fun y => kap (avgM M₀ M₁) m y)
        (Finset.mem_univ m))
    refine ⟨m, ?_⟩
    have : crit (avgM M₀ M₁) m = kap3 (avgM M₀ M₁) m := by omega
    rw [← this]; exact Ch.refl m

/-- The exponent constraint along a composite chain `0 → l → m → y`. -/
theorem Hyp.kap_sum (q : ℕ) (hq : ∀ j c, Ch (avgM M₀ M₁) 0 j c → c ≤ q + 1)
    {l m : Fin (n + 1)} (h1 : ∃ c, Ch (avgM M₀ M₁) 0 l c) (h2 : ∃ c, Ch (avgM M₀ M₁) l m c) :
    kap (avgM M₀ M₁) 0 l + kap (avgM M₀ M₁) l m + kap3 (avgM M₀ M₁) m ≤
      q + 1 + crit (avgM M₀ M₁) l + crit (avgM M₀ M₁) m := by
  obtain ⟨c1, hc1⟩ := h1
  obtain ⟨c2, hc2⟩ := h2
  have e1 := exists_Ch_kap _ hc1
  have e2 := exists_Ch_kap _ hc2
  obtain ⟨y, e3⟩ := H.exists_Ch_kap3 m
  have t := Ch.trans _ (Ch.trans _ e1 e2) e3
  have := hq y _ t
  have := Ch.crit_le _ e1
  have := Ch.crit_le _ e2
  omega

/-- The first-order condition on a pair. -/
def FO (A : Matrix (Fin (n + 1)) (Fin (n + 1)) ℝ) (l m : Fin (n + 1)) : Prop :=
  A l l = 1 ∧ A m m = 1 ∧ l < m ∧ ∀ c, Ch A l m c → c ≤ 2

omit H in
theorem pow_mul3_le {N : ℕ} {e1 e2 e3 e : ℕ} (h : e1 + e2 + e3 ≤ e) :
    ((N : ℝ) + 1) ^ e1 * ((N : ℝ) + 1) ^ e2 * ((N : ℝ) + 1) ^ e3 ≤ ((N : ℝ) + 1) ^ e := by
  rw [← pow_add, ← pow_add]
  exact pow_le_pow_right₀ (by linarith [(Nat.cast_nonneg N : (0 : ℝ) ≤ N)]) h

set_option maxHeartbeats 1000000 in
/-- The per-pair cell sum: the contribution of one entry `(l, m)` of the
cell differences, summed over the cells. -/
theorem Hyp.pair_sum (q : ℕ) (hq : ∀ j c, Ch (avgM M₀ M₁) 0 j c → c ≤ q + 1)
    (h00 : avgM M₀ M₁ 0 0 = 1) (l m : Fin (n + 1))
    (C1 C2 C3 Cf Bf : ℝ) (hC1 : 0 ≤ C1) (hC2 : 0 ≤ C2) (hC3 : 0 ≤ C3) (hCf : 0 ≤ Cf)
    (hBf : 0 ≤ Bf) (K N L0 W : ℕ) (η θ V : ℝ) (hη : 0 ≤ η) (hθ0 : 0 ≤ θ) (hV : 0 ≤ V)
    (hL0 : 1 ≤ L0)
    (L b : ℕ → ℕ) (X D S : ℕ → ℝ) (hXn : ∀ k, 0 ≤ X k) (hDn : ∀ k, 0 ≤ D k) (hSn : ∀ k, 0 ≤ S k)
    (hsum : ∑ k ∈ Finset.range K, L k = N) (hLL0 : ∀ k < K, L0 ≤ L k)
    (hθ : ∀ k < K, (L k : ℝ) ≤ θ * N) (hb : ∀ k < K, k ≤ b k) (hbW : ∀ k < K, b k + W ≤ N)
    (hLN : ∀ k < K, L k ≤ N)
    (hX0 : (¬ ∃ c, Ch (avgM M₀ M₁) 0 l c) → ∀ k < K, X k = 0)
    (hX : ∀ k < K, X k ≤ C1 * ((N : ℝ) + 1) ^ (kap (avgM M₀ M₁) 0 l - 1))
    (hD0 : (¬ (l < m ∧ ∃ c, Ch (avgM M₀ M₁) l m c)) → ∀ k < K, D k = 0)
    (hD : ∀ k < K, D k ≤ C2 * wt ρ₁ (kap (avgM M₀ M₁) l m) (L k))
    (hDf : FO (avgM M₀ M₁) l m → ∀ k < K, D k ≤ η * L k + L k * Cf * ρ₁ ^ W + 2 * W * Bf)
    (hS : ∀ k < K, S k ≤ C3 * V * wt ρ₁ (kap3 (avgM M₀ M₁) m) (b k + W)) :
    ∑ k ∈ Finset.range K, X k * D k * S k ≤
      C1 * C3 * (C2 / (1 - ρ₁) + C2 + 4 * C2 + 1 + Cf + 2 * Bf) *
        (ρ₁ ^ W + 1 / L0 + W / L0 + θ + η) * V * ((N : ℝ) + 1) ^ q := by
  have hρ₁0 : 0 ≤ ρ₁ := H.hρ0.trans H.hρρ₁.le
  have hρ₁1 : ρ₁ < 1 := H.hρ₁
  have h1ρ : 0 < 1 - ρ₁ := by linarith
  have hN1 : (1 : ℝ) ≤ (N : ℝ) + 1 := by linarith [(Nat.cast_nonneg N : (0 : ℝ) ≤ N)]
  have hL0r : (1 : ℝ) ≤ L0 := by exact_mod_cast hL0
  set E := ρ₁ ^ W + 1 / (L0 : ℝ) + W / L0 + θ + η with hE
  have hWL : (0 : ℝ) ≤ W / L0 := by positivity
  have hE0 : 0 ≤ E := by
    have := pow_nonneg hρ₁0 W
    have : (0 : ℝ) ≤ 1 / L0 := by positivity
    rw [hE]; linarith
  set Cst := C1 * C3 * (C2 / (1 - ρ₁) + C2 + 4 * C2 + 1 + Cf + 2 * Bf) with hCst
  have hP : 0 ≤ ((N : ℝ) + 1) ^ q := by positivity
  have hRHS : 0 ≤ Cst * E * V * ((N : ℝ) + 1) ^ q := by
    have : 0 ≤ Cst := by
      have : 0 ≤ C2 / (1 - ρ₁) := div_nonneg hC2 h1ρ.le
      positivity
    positivity
  have hsum0 : ∀ k, 0 ≤ X k * D k * S k := fun k => mul_nonneg (mul_nonneg (hXn k) (hDn k)) (hSn k)
  -- trivial cases
  by_cases h1 : ∃ c, Ch (avgM M₀ M₁) 0 l c
  swap
  · rw [Finset.sum_eq_zero fun k hk => by rw [hX0 h1 k (Finset.mem_range.1 hk)]; ring]
    exact hRHS
  by_cases h2 : l < m ∧ ∃ c, Ch (avgM M₀ M₁) l m c
  swap
  · rw [Finset.sum_eq_zero fun k hk => by rw [hD0 h2 k (Finset.mem_range.1 hk)]; ring]
    exact hRHS
  obtain ⟨hlm, c2, hc2⟩ := h2
  obtain ⟨c1, hc1⟩ := h1
  set κ1 := kap (avgM M₀ M₁) 0 l with hκ1
  set κ2 := kap (avgM M₀ M₁) l m with hκ2
  set κ3 := kap3 (avgM M₀ M₁) m with hκ3
  have hks := H.kap_sum q hq ⟨c1, hc1⟩ ⟨c2, hc2⟩
  have hc0 : crit (avgM M₀ M₁) 0 = 1 := by simp [crit, h00]
  have hk1 : 1 ≤ κ1 := by
    have := Ch.crit_start _ hc1; have := Ch.le_kap _ hc1; omega
  have hm3 : crit (avgM M₀ M₁) m ≤ κ3 :=
    (Ch.le_kap _ (Ch.refl m)).trans (Finset.le_sup (f := fun y => kap (avgM M₀ M₁) m y)
      (Finset.mem_univ m))
  have hl2 : crit (avgM M₀ M₁) l ≤ κ2 := (Ch.crit_start _ hc2).trans (Ch.le_kap _ hc2)
  have hm2 : crit (avgM M₀ M₁) m ≤ κ2 := (Ch.crit_le _ hc2).trans (Ch.le_kap _ hc2)
  have hcl1 := crit_le_one (avgM M₀ M₁) l
  have hcm1 := crit_le_one (avgM M₀ M₁) m
  have hXk : ∀ k < K, X k ≤ C1 * ((N : ℝ) + 1) ^ (κ1 - 1) := hX
  have hDk : ∀ k < K, D k ≤ C2 * ((N : ℝ) + 1) ^ (κ2 - 1) := fun k hk =>
    (hD k hk).trans (mul_le_mul_of_nonneg_left (wt_le_pow hρ₁0 hρ₁1.le _ _ _ (hLN k hk)) hC2)
  have hCst1 : C1 * C2 * C3 / (1 - ρ₁) ≤ Cst := by
    have : 0 ≤ C2 / (1 - ρ₁) := div_nonneg hC2 h1ρ.le
    rw [hCst, mul_div_assoc, show C1 * C2 * (C3 / (1 - ρ₁)) = C1 * C3 * (C2 / (1 - ρ₁)) by ring]
    have : C2 / (1 - ρ₁) ≤ C2 / (1 - ρ₁) + C2 + 4 * C2 + 1 + Cf + 2 * Bf := by linarith
    have := mul_le_mul_of_nonneg_left this (mul_nonneg hC1 hC3)
    linarith
  have hCst2 : C1 * C2 * C3 ≤ Cst := by
    have : 0 ≤ C2 / (1 - ρ₁) := div_nonneg hC2 h1ρ.le
    have : C2 ≤ C2 / (1 - ρ₁) + C2 + 4 * C2 + 1 + Cf + 2 * Bf := by linarith
    have := mul_le_mul_of_nonneg_left this (mul_nonneg hC1 hC3)
    rw [hCst]; linarith
  have hCst3 : 4 * (C1 * C2 * C3) ≤ Cst := by
    have : 0 ≤ C2 / (1 - ρ₁) := div_nonneg hC2 h1ρ.le
    have : 4 * C2 ≤ C2 / (1 - ρ₁) + C2 + 4 * C2 + 1 + Cf + 2 * Bf := by linarith
    have := mul_le_mul_of_nonneg_left this (mul_nonneg hC1 hC3)
    rw [hCst]; linarith
  have hCst4 : C1 * C3 * (1 + Cf + 2 * Bf) ≤ Cst := by
    have : 0 ≤ C2 / (1 - ρ₁) := div_nonneg hC2 h1ρ.le
    have : 1 + Cf + 2 * Bf ≤ C2 / (1 - ρ₁) + C2 + 4 * C2 + 1 + Cf + 2 * Bf := by linarith
    have := mul_le_mul_of_nonneg_left this (mul_nonneg hC1 hC3)
    rw [hCst]; linarith
  have hpowW : 0 ≤ ρ₁ ^ W := pow_nonneg hρ₁0 W
  have hEW : ρ₁ ^ W ≤ E := by
    have : (0 : ℝ) ≤ 1 / L0 := by positivity
    rw [hE]; linarith
  have hEL : 1 / (L0 : ℝ) ≤ E := by rw [hE]; linarith
  have hEθ : θ ≤ E := by
    have : (0 : ℝ) ≤ 1 / L0 := by positivity
    rw [hE]; linarith
  have hVP : 0 ≤ V * ((N : ℝ) + 1) ^ q := mul_nonneg hV hP
  rcases Nat.eq_zero_or_pos κ3 with h30 | h31
  · -- Case A: the column decays geometrically
    have hcm : crit (avgM M₀ M₁) m = 0 := by omega
    have hexp : (κ1 - 1) + (κ2 - 1) + 0 ≤ q := by omega
    have hT : ∀ k < K, X k * D k * S k ≤
        (C1 * C2 * C3 * ρ₁ ^ W * V * ((N : ℝ) + 1) ^ q) * ρ₁ ^ b k := by
      intro k hk
      have hSk : S k ≤ C3 * V * (ρ₁ ^ W * ρ₁ ^ b k) := by
        have := hS k hk
        rw [h30] at this
        simp only [wt] at this
        rw [pow_add] at this; linarith
      have hpm := pow_mul3_le (N := N) hexp
      have e1 := mul_le_mul (hXk k hk) (hDk k hk) (hDn k) (by positivity)
      have e2 := mul_le_mul e1 hSk (hSn k) (by positivity)
      calc X k * D k * S k ≤ C1 * ((N : ℝ) + 1) ^ (κ1 - 1) * (C2 * ((N : ℝ) + 1) ^ (κ2 - 1)) *
            (C3 * V * (ρ₁ ^ W * ρ₁ ^ b k)) := e2
        _ = C1 * C2 * C3 * ρ₁ ^ W * V * ρ₁ ^ b k * (((N : ℝ) + 1) ^ (κ1 - 1) *
            ((N : ℝ) + 1) ^ (κ2 - 1) * ((N : ℝ) + 1) ^ 0) := by ring
        _ ≤ C1 * C2 * C3 * ρ₁ ^ W * V * ρ₁ ^ b k * ((N : ℝ) + 1) ^ q := by
            gcongr
        _ = _ := by ring
    have := cell_sum_geom K b (fun k => X k * D k * S k) hρ₁0 hρ₁1 hb hT (by positivity)
    calc _ ≤ C1 * C2 * C3 * ρ₁ ^ W * V * ((N : ℝ) + 1) ^ q / (1 - ρ₁) := this
      _ = (C1 * C2 * C3 / (1 - ρ₁)) * ρ₁ ^ W * (V * ((N : ℝ) + 1) ^ q) := by ring
      _ ≤ Cst * E * (V * ((N : ℝ) + 1) ^ q) := by gcongr
      _ = _ := by ring
  -- the column grows polynomially
  have hSk : ∀ k < K, S k ≤ C3 * V * ((N : ℝ) + 1) ^ (κ3 - 1) := fun k hk =>
    (hS k hk).trans (mul_le_mul_of_nonneg_left (wt_le_pow hρ₁0 hρ₁1.le _ _ _ (hbW k hk))
      (mul_nonneg hC3 hV))
  by_cases hcc : crit (avgM M₀ M₁) l = 1 ∧ crit (avgM M₀ M₁) m = 1
  swap
  · -- Case B: one exponent is lost
    have hexp : (κ1 - 1) + (κ2 - 1) + (κ3 - 1) + 1 ≤ q := by omega
    have hq1 : 1 ≤ q := by omega
    have hT : ∀ k < K, X k * D k * S k ≤ C1 * C2 * C3 * V * ((N : ℝ) + 1) ^ (q - 1) := by
      intro k hk
      have hpm := pow_mul3_le (N := N) (show (κ1 - 1) + (κ2 - 1) + (κ3 - 1) ≤ q - 1 by omega)
      have e1 := mul_le_mul (hXk k hk) (hDk k hk) (hDn k) (by positivity)
      have e2 := mul_le_mul e1 (hSk k hk) (hSn k) (by positivity)
      calc X k * D k * S k ≤ C1 * ((N : ℝ) + 1) ^ (κ1 - 1) * (C2 * ((N : ℝ) + 1) ^ (κ2 - 1)) *
            (C3 * V * ((N : ℝ) + 1) ^ (κ3 - 1)) := e2
        _ = C1 * C2 * C3 * V * (((N : ℝ) + 1) ^ (κ1 - 1) * ((N : ℝ) + 1) ^ (κ2 - 1) *
            ((N : ℝ) + 1) ^ (κ3 - 1)) := by ring
        _ ≤ _ := by gcongr
    have := cell_sum_const K N L0 L (fun k => X k * D k * S k) hLL0 hsum hL0 hT (by positivity)
    have hNq := mul_pow_pred_le N q (by omega)
    have hL0p : (0 : ℝ) < L0 := by linarith
    calc _ ≤ C1 * C2 * C3 * V * ((N : ℝ) + 1) ^ (q - 1) * N / L0 := this
      _ = C1 * C2 * C3 * V * (N * ((N : ℝ) + 1) ^ (q - 1)) * (1 / L0) := by ring
      _ ≤ C1 * C2 * C3 * V * ((N : ℝ) + 1) ^ q * (1 / L0) := by gcongr
      _ = (C1 * C2 * C3) * (1 / L0) * (V * ((N : ℝ) + 1) ^ q) := by ring
      _ ≤ Cst * E * (V * ((N : ℝ) + 1) ^ q) := by gcongr
      _ = _ := by ring
  obtain ⟨hcl, hcm⟩ := hcc
  have hk2 : 2 ≤ κ2 := by
    have := Ch.count_ge2 _ (exists_Ch_kap _ hc2) hlm; omega
  have hL1 : ∀ k < K, 1 ≤ L k := fun k hk => hL0.trans (hLL0 k hk)
  by_cases h3 : 3 ≤ κ2
  · -- Case C: two bridges in one cell
    have hexp : (κ1 - 1) + (κ2 - 3) + (κ3 - 1) + 2 ≤ q := by omega
    have hT : ∀ k < K, X k * D k * S k ≤
        (C1 * C2 * C3 * V * ((N : ℝ) + 1) ^ (q - 2)) * ((L k : ℝ) + 1) ^ 2 := by
      intro k hk
      have hDk' : D k ≤ C2 * (((L k : ℝ) + 1) ^ 2 * ((N : ℝ) + 1) ^ (κ2 - 3)) := by
        refine (hD k hk).trans (mul_le_mul_of_nonneg_left ?_ hC2)
        obtain ⟨j, hj⟩ : ∃ j, κ2 = j + 2 + 1 := ⟨κ2 - 3, by omega⟩
        rw [hj, show j + 2 + 1 - 3 = j by omega]
        show ((L k : ℝ) + 1) ^ (j + 2) ≤ ((L k : ℝ) + 1) ^ 2 * ((N : ℝ) + 1) ^ j
        rw [pow_add, mul_comm]
        have hLj : ((L k : ℝ) + 1) ^ j ≤ ((N : ℝ) + 1) ^ j := by
          gcongr; exact_mod_cast hLN k hk
        exact mul_le_mul_of_nonneg_left hLj (by positivity)
      have hpm := pow_mul3_le (N := N) (show (κ1 - 1) + (κ2 - 3) + (κ3 - 1) ≤ q - 2 by omega)
      have e1 := mul_le_mul (hXk k hk) hDk' (hDn k) (by positivity)
      have e2 := mul_le_mul e1 (hSk k hk) (hSn k) (by positivity)
      calc X k * D k * S k ≤ C1 * ((N : ℝ) + 1) ^ (κ1 - 1) *
            (C2 * (((L k : ℝ) + 1) ^ 2 * ((N : ℝ) + 1) ^ (κ2 - 3))) *
            (C3 * V * ((N : ℝ) + 1) ^ (κ3 - 1)) := e2
        _ = C1 * C2 * C3 * V * ((L k : ℝ) + 1) ^ 2 * (((N : ℝ) + 1) ^ (κ1 - 1) *
            ((N : ℝ) + 1) ^ (κ2 - 3) * ((N : ℝ) + 1) ^ (κ3 - 1)) := by ring
        _ ≤ C1 * C2 * C3 * V * ((L k : ℝ) + 1) ^ 2 * ((N : ℝ) + 1) ^ (q - 2) := by gcongr
        _ = _ := by ring
    have := cell_sum_sq K N L (fun k => X k * D k * S k) hL1 hθ hsum hT (by positivity)
    have hNq := sq_mul_pow_le N q (by omega)
    calc _ ≤ 4 * (C1 * C2 * C3 * V * ((N : ℝ) + 1) ^ (q - 2)) * θ * (N : ℝ) ^ 2 := this
      _ = 4 * (C1 * C2 * C3) * θ * V * ((N : ℝ) ^ 2 * ((N : ℝ) + 1) ^ (q - 2)) := by ring
      _ ≤ 4 * (C1 * C2 * C3) * θ * V * ((N : ℝ) + 1) ^ q := by gcongr
      _ = (4 * (C1 * C2 * C3)) * θ * (V * ((N : ℝ) + 1) ^ q) := by ring
      _ ≤ Cst * E * (V * ((N : ℝ) + 1) ^ q) := by gcongr
      _ = _ := by ring
  · -- Case D: a first-order pair
    have hfo : FO (avgM M₀ M₁) l m := by
      refine ⟨?_, ?_, hlm, fun c hc => ?_⟩
      · by_contra h; simp [crit, h] at hcl
      · by_contra h; simp [crit, h] at hcm
      · have := Ch.le_kap _ hc; omega
    have hexp : (κ1 - 1) + 0 + (κ3 - 1) + 1 ≤ q := by omega
    have hT : ∀ k < K, X k * D k * S k ≤
        (C1 * C3 * V * ((N : ℝ) + 1) ^ (q - 1)) * (η * L k + (Cf * ρ₁ ^ W) * L k + 2 * W * Bf) := by
      intro k hk
      have hpm := pow_mul3_le (N := N) (show (κ1 - 1) + 0 + (κ3 - 1) ≤ q - 1 by omega)
      have hDf' := hDf hfo k hk
      have e1 := mul_le_mul (hXk k hk) hDf' (hDn k) (by positivity)
      have e2 := mul_le_mul e1 (hSk k hk) (hSn k) (by positivity)
      calc X k * D k * S k ≤ C1 * ((N : ℝ) + 1) ^ (κ1 - 1) *
            (η * L k + L k * Cf * ρ₁ ^ W + 2 * W * Bf) *
            (C3 * V * ((N : ℝ) + 1) ^ (κ3 - 1)) := e2
        _ = C1 * C3 * V * (η * L k + (Cf * ρ₁ ^ W) * L k + 2 * W * Bf) *
            (((N : ℝ) + 1) ^ (κ1 - 1) * ((N : ℝ) + 1) ^ 0 * ((N : ℝ) + 1) ^ (κ3 - 1)) := by ring
        _ ≤ C1 * C3 * V * (η * L k + (Cf * ρ₁ ^ W) * L k + 2 * W * Bf) *
            ((N : ℝ) + 1) ^ (q - 1) := by gcongr
        _ = _ := by ring
    have := cell_sum_fo K N L0 L (fun k => X k * D k * S k) hLL0 hsum hL0 hT (by positivity)
      (by positivity)
    have hNq := mul_pow_pred_le N q (by omega)
    have hL0p : (0 : ℝ) < L0 := by linarith
    have hEta : η + Cf * ρ₁ ^ W + 2 * Bf * (W / L0) ≤ (1 + Cf + 2 * Bf) * E := by
      have hWE : W / (L0 : ℝ) ≤ E := by
        have : (0 : ℝ) ≤ 1 / L0 := by positivity
        rw [hE]; linarith
      have hηE : η ≤ E := by
        have : (0 : ℝ) ≤ 1 / L0 := by positivity
        rw [hE]; linarith
      have a1 := mul_le_mul_of_nonneg_left hEW hCf
      have a2 := mul_le_mul_of_nonneg_left hWE (show (0 : ℝ) ≤ 2 * Bf by linarith)
      linarith
    calc _ ≤ C1 * C3 * V * ((N : ℝ) + 1) ^ (q - 1) *
          (η * N + (Cf * ρ₁ ^ W) * N + 2 * W * Bf * N / L0) := this
      _ = C1 * C3 * V * (N * ((N : ℝ) + 1) ^ (q - 1)) *
          (η + Cf * ρ₁ ^ W + 2 * Bf * (W / L0)) := by ring
      _ ≤ C1 * C3 * V * ((N : ℝ) + 1) ^ q * ((1 + Cf + 2 * Bf) * E) := by
          gcongr
      _ = (C1 * C3 * (1 + Cf + 2 * Bf)) * E * (V * ((N : ℝ) + 1) ^ q) := by ring
      _ ≤ Cst * E * (V * ((N : ℝ) + 1) ^ q) := by gcongr
      _ = _ := by ring

/-- The cell-difference expansion of the potential difference. -/
theorem Hyp.diff_expand (x : List Bool) (cs : List (List Bool)) (v : Fin (n + 1) → ℝ) :
    Matrix.mulVec (wprod M₀ M₁ (x ++ cs.flatten)) v 0 -
      Matrix.mulVec (avgM M₀ M₁ ^ cs.flatten.length * wprod M₀ M₁ x) v 0 =
    ∑ k ∈ Finset.range cs.length, ∑ l, wprod M₀ M₁ (cs.drop (k + 1)).flatten 0 l *
      ∑ m, (wprod M₀ M₁ (cs.getD k []) - avgM M₀ M₁ ^ (cs.getD k []).length) l m *
        Matrix.mulVec (avgM M₀ M₁ ^ (cs.take k).flatten.length * wprod M₀ M₁ x) v m := by
  rw [wprod_append, ← Pi.sub_apply, ← Matrix.sub_mulVec, ← Matrix.sub_mul, wprod_tele,
    Finset.sum_mul, Matrix.sum_mulVec, Finset.sum_apply]
  refine Finset.sum_congr rfl fun k _ => ?_
  rw [Matrix.mul_assoc, Matrix.mul_assoc, ← Matrix.mulVec_mulVec, ← Matrix.mulVec_mulVec]
  simp only [Matrix.mulVec, dotProduct]

theorem Hyp.mulVec_nonneg (Y : Matrix (Fin (n + 1)) (Fin (n + 1)) ℝ) (hY : ∀ i j, 0 ≤ Y i j)
    (v : Fin (n + 1) → ℝ) (hv : ∀ i, 0 ≤ v i) (m : Fin (n + 1)) : 0 ≤ Matrix.mulVec Y v m := by
  simp only [Matrix.mulVec, dotProduct]
  exact Finset.sum_nonneg fun j _ => mul_nonneg (hY m j) (hv j)

theorem Hyp.comp_nonneg (b : ℕ) (x : List Bool) (i j : Fin (n + 1)) :
    0 ≤ (avgM M₀ M₁ ^ b * wprod M₀ M₁ x) i j := by
  rw [Matrix.mul_apply]
  exact Finset.sum_nonneg fun k _ => mul_nonneg (H.Ant b i k) (wprod_nonneg H.h0 H.h1 x k j)

/-- Partition-normal words: the potential of `x ++ cells` is within
`C E V (N+1)^q` of the average comparison `A^N wprod(x)`. -/
theorem Hyp.assembly (h00 : avgM M₀ M₁ 0 0 = 1) (q : ℕ)
    (hq : ∀ j c, Ch (avgM M₀ M₁) 0 j c → c ≤ q + 1) :
    ∃ C, 0 ≤ C ∧ ∀ (W L0 : ℕ) (η θ : ℝ) (x : List Bool) (cs : List (List Bool))
      (v : Fin (n + 1) → ℝ), x.length = W → 1 ≤ L0 → 0 ≤ η → 0 ≤ θ →
      (∀ c ∈ cs, L0 ≤ c.length ∧ W ≤ c.length ∧ (c.length : ℝ) ≤ θ * cs.flatten.length) →
      (∀ c ∈ cs, ∀ l m, FO (avgM M₀ M₁) l m →
        |winSum M₀ M₁ l m W c - (c.length - W) * winMean M₀ M₁ l m W| ≤ η * c.length) →
      (∀ i, 0 ≤ v i) →
      |Matrix.mulVec (wprod M₀ M₁ (x ++ cs.flatten)) v 0 -
          Matrix.mulVec (avgM M₀ M₁ ^ cs.flatten.length * wprod M₀ M₁ x) v 0| ≤
        C * (ρ₁ ^ W + 1 / L0 + W / L0 + θ + η) * (∑ i, v i) *
          ((cs.flatten.length : ℝ) + 1) ^ q := by
  classical
  obtain ⟨C1, hC10, hC1⟩ := H.row_bound'
  obtain ⟨C2, hC20, hC2⟩ := H.diff_bound
  obtain ⟨C3, hC30, hC3⟩ := H.col_bound
  have hF : ∀ l m : Fin (n + 1), ∃ Cf Bf : ℝ, 0 ≤ Cf ∧ 0 ≤ Bf ∧ (FO (avgM M₀ M₁) l m →
      ∀ (W : ℕ) (c : List Bool), W ≤ c.length →
        |wprod M₀ M₁ c l m - (avgM M₀ M₁ ^ c.length) l m| ≤
          |winSum M₀ M₁ l m W c - (c.length - W) * winMean M₀ M₁ l m W| +
            c.length * Cf * ρ₁ ^ W + 2 * W * Bf) := by
    intro l m
    by_cases hfo : FO (avgM M₀ M₁) l m
    · obtain ⟨hl, hm, hlm, hc⟩ := hfo
      obtain ⟨Cf, Bf, hCf, hBf, h⟩ := H.first_order_cell hl hm hlm hc
      exact ⟨Cf, Bf, hCf, hBf, fun _ => h⟩
    · exact ⟨0, 0, le_rfl, le_rfl, fun h => absurd h hfo⟩
  choose Cf Bf hCf hBf hFb using hF
  have hρ₁1 := H.hρ₁
  have h1ρ : 0 < 1 - ρ₁ := by linarith
  set Cst : Fin (n + 1) → Fin (n + 1) → ℝ := fun l m =>
    C1 * C3 * (C2 / (1 - ρ₁) + C2 + 4 * C2 + 1 + Cf l m + 2 * Bf l m)
  have hCst0 : ∀ l m, 0 ≤ Cst l m := by
    intro l m
    have : 0 ≤ C2 / (1 - ρ₁) := div_nonneg hC20 h1ρ.le
    have := hCf l m; have := hBf l m
    simp only [Cst]; positivity
  refine ⟨∑ l, ∑ m, Cst l m, Finset.sum_nonneg fun l _ => Finset.sum_nonneg fun m _ => hCst0 l m,
    fun W L0 η θ x cs v hxW hL0 hη hθ hcell hnorm hv => ?_⟩
  set N := cs.flatten.length with hN
  set K := cs.length with hK
  set Lf : ℕ → ℕ := fun k => (cs.getD k []).length with hLf
  set bf : ℕ → ℕ := fun k => (cs.take k).flatten.length with hbf
  set V := ∑ i, v i with hV
  have hV0 : 0 ≤ V := Finset.sum_nonneg fun i _ => hv i
  set P : ℕ → Fin (n + 1) → ℝ := fun k l => wprod M₀ M₁ (cs.drop (k + 1)).flatten 0 l with hP
  set Δ : ℕ → Fin (n + 1) → Fin (n + 1) → ℝ := fun k l m =>
    (wprod M₀ M₁ (cs.getD k []) - avgM M₀ M₁ ^ (cs.getD k []).length) l m with hΔ
  set σ : ℕ → Fin (n + 1) → ℝ := fun k m =>
    Matrix.mulVec (avgM M₀ M₁ ^ (cs.take k).flatten.length * wprod M₀ M₁ x) v m with hσ
  have hPn : ∀ k l, 0 ≤ P k l := fun k l => wprod_nonneg H.h0 H.h1 _ _ _
  have hσn : ∀ k m, 0 ≤ σ k m := fun k m =>
    H.mulVec_nonneg _ (fun i j => H.comp_nonneg _ _ i j) v hv m
  rw [H.diff_expand]
  -- the triangle inequality and the exchange of sums
  have hstep : |∑ k ∈ Finset.range K, ∑ l, P k l * ∑ m, Δ k l m * σ k m| ≤
      ∑ l, ∑ m, ∑ k ∈ Finset.range K, P k l * |Δ k l m| * σ k m := by
    have h1 : ∀ k l, |P k l * ∑ m, Δ k l m * σ k m| ≤ ∑ m, P k l * |Δ k l m| * σ k m := by
      intro k l
      rw [abs_mul, abs_of_nonneg (hPn k l)]
      refine (mul_le_mul_of_nonneg_left (Finset.abs_sum_le_sum_abs _ _) (hPn k l)).trans ?_
      rw [Finset.mul_sum]
      refine Finset.sum_le_sum fun m _ => ?_
      rw [abs_mul, abs_of_nonneg (hσn k m)]; ring_nf; exact le_rfl
    calc |∑ k ∈ Finset.range K, ∑ l, P k l * ∑ m, Δ k l m * σ k m|
        ≤ ∑ k ∈ Finset.range K, ∑ l, ∑ m, P k l * |Δ k l m| * σ k m := by
          refine (Finset.abs_sum_le_sum_abs _ _).trans (Finset.sum_le_sum fun k _ => ?_)
          exact (Finset.abs_sum_le_sum_abs _ _).trans (Finset.sum_le_sum fun l _ => h1 k l)
      _ = ∑ l, ∑ m, ∑ k ∈ Finset.range K, P k l * |Δ k l m| * σ k m := by
          rw [Finset.sum_comm]
          refine Finset.sum_congr rfl fun l _ => ?_
          rw [Finset.sum_comm]
  -- list facts
  have hcellk : ∀ k < K, L0 ≤ Lf k ∧ W ≤ Lf k ∧ (Lf k : ℝ) ≤ θ * N := fun k hk =>
    hcell _ (getD_mem cs k hk)
  have hsum : ∑ k ∈ Finset.range K, Lf k = N := sum_cell_lengths cs
  have hbsucc : ∀ k, bf k + Lf k ≤ N := fun k => by
    have := take_succ_flatten cs k; have := take_flatten_le cs (k + 1)
    simp only [hbf, hLf]; omega
  have hb : ∀ k < K, k ≤ bf k := by
    intro k hk
    simp only [hbf]
    rw [take_flatten_length]
    calc k = ∑ _j ∈ Finset.range k, 1 := by simp
      _ ≤ ∑ j ∈ Finset.range k, (cs.getD j []).length := Finset.sum_le_sum fun j hj =>
          hL0.trans (hcellk j (by have := Finset.mem_range.1 hj; omega)).1
  -- the per-pair bound
  have hpair : ∀ l m, ∑ k ∈ Finset.range K, P k l * |Δ k l m| * σ k m ≤
      Cst l m * (ρ₁ ^ W + 1 / L0 + W / L0 + θ + η) * V * ((N : ℝ) + 1) ^ q := by
    intro l m
    refine H.pair_sum q hq h00 l m C1 C2 C3 (Cf l m) (Bf l m) hC10 hC20 hC30 (hCf l m) (hBf l m)
      K N L0 W η θ V hη hθ hV0 hL0 Lf bf (fun k => P k l) (fun k => |Δ k l m|) (fun k => σ k m)
      (fun k => hPn k l) (fun k => abs_nonneg _) (fun k => hσn k m) hsum
      (fun k hk => (hcellk k hk).1) (fun k hk => (hcellk k hk).2.2) hb
      (fun k hk => (hbsucc k).trans' (by have := (hcellk k hk).2.1; omega))
      (fun k hk => (hbsucc k).trans' (by omega)) ?_ ?_ ?_ ?_ ?_ ?_
    · intro hno k _
      exact H.wprod_zero 0 l (fun c hc => hno ⟨c, hc⟩) _
    · intro k _
      exact hC1 l _ N (drop_flatten_le cs (k + 1))
    · intro hno k _
      simp only [hΔ, Matrix.sub_apply, abs_eq_zero, sub_eq_zero]
      rcases lt_trichotomy l m with hlm | hlm | hlm
      · have hno' : ∀ c, ¬ Ch (avgM M₀ M₁) l m c := fun c hc => hno ⟨hlm, c, hc⟩
        rw [H.wprod_zero l m hno']
        by_contra hne
        obtain ⟨c, hc⟩ := Ch.of_ne _ H.Ann H.Aut _ l m (Ne.symm hne)
        exact hno' c hc
      · subst hlm
        rw [wprod_diag H.u0 H.u1 H.hdg, pow_diag _ H.Aut]
      · rw [wprod_lower H.u0 H.u1 _ l m hlm, pow_lower _ H.Aut _ l m hlm]
    · intro k _
      exact hC2 l m _
    · intro hfo k hk
      have h1 := hFb l m hfo W (cs.getD k []) (hcellk k hk).2.1
      have h2 := hnorm _ (getD_mem cs k hk) l m hfo
      simp only [hΔ, Matrix.sub_apply]
      have : (Lf k : ℝ) * Cf l m * ρ₁ ^ W = Lf k * Cf l m * ρ₁ ^ W := rfl
      linarith
    · intro k _
      have := hC3 m (bf k) x v hv
      rw [hxW] at this
      exact this
  refine hstep.trans ?_
  calc _ ≤ ∑ l, ∑ m, Cst l m * (ρ₁ ^ W + 1 / L0 + W / L0 + θ + η) * V * ((N : ℝ) + 1) ^ q :=
        Finset.sum_le_sum fun l _ => Finset.sum_le_sum fun m _ => hpair l m
    _ = _ := by simp only [Finset.sum_mul]

/-- The limit functional `φ(u) = lim e₀ A^N u / (N+1)^q`, uniformly on
nonnegative vectors. -/
theorem Hyp.phi_unif (q : ℕ) (lam : Fin (n + 1) → ℝ)
    (hlam : ∀ j, Tendsto (fun N : ℕ => (avgM M₀ M₁ ^ N) 0 j / ((N : ℝ) + 1) ^ q) atTop
      (𝓝 (lam j))) (ε : ℝ) (hε : 0 < ε) :
    ∃ N1 : ℕ, ∀ N ≥ N1, ∀ u : Fin (n + 1) → ℝ, (∀ i, 0 ≤ u i) →
      |Matrix.mulVec (avgM M₀ M₁ ^ N) u 0 - (∑ j, lam j * u j) * ((N : ℝ) + 1) ^ q| ≤
        ε * (∑ i, u i) * ((N : ℝ) + 1) ^ q := by
  have h : ∀ j, ∃ N1 : ℕ, ∀ N ≥ N1,
      |(avgM M₀ M₁ ^ N) 0 j / ((N : ℝ) + 1) ^ q - lam j| ≤ ε := by
    intro j
    obtain ⟨N1, hN1⟩ := Metric.tendsto_atTop.1 (hlam j) ε hε
    exact ⟨N1, fun N hN => (hN1 N hN).le⟩
  choose N1 hN1 using h
  refine ⟨Finset.univ.sup N1, fun N hN u hu => ?_⟩
  have hP : (0 : ℝ) < ((N : ℝ) + 1) ^ q := by positivity
  simp only [Matrix.mulVec, dotProduct]
  rw [Finset.sum_mul, ← Finset.sum_sub_distrib,
    show (ε * ∑ i, u i) * ((N : ℝ) + 1) ^ q = ∑ i, ε * u i * ((N : ℝ) + 1) ^ q by
      rw [Finset.mul_sum, Finset.sum_mul]]
  refine (Finset.abs_sum_le_sum_abs _ _).trans (Finset.sum_le_sum fun j _ => ?_)
  have hj := hN1 j N ((Finset.le_sup (Finset.mem_univ j)).trans hN)
  have e : (avgM M₀ M₁ ^ N) 0 j * u j - lam j * u j * ((N : ℝ) + 1) ^ q =
      ((avgM M₀ M₁ ^ N) 0 j / ((N : ℝ) + 1) ^ q - lam j) * (u j * ((N : ℝ) + 1) ^ q) := by
    field_simp
  rw [e, abs_mul, abs_of_nonneg (mul_nonneg (hu j) hP.le)]
  calc _ ≤ ε * (u j * ((N : ℝ) + 1) ^ q) :=
        mul_le_mul_of_nonneg_right hj (mul_nonneg (hu j) hP.le)
    _ = _ := by ring

end HypSec

end Words

section Windows

open Collatz.L5354 (Ex unif Ex_append Ex_congr Ex_const unif_sum unif_nonneg Ex_mono Ex_sum Ex_sub Ex_nonneg)

/-! ## Window expectations under uniform letters -/

/-- Two disjoint windows are independent. -/
theorem Ex_two_windows (a1 b1 g b2 r : ℕ) (G1 G2 : List Bool → ℝ) :
    Ex unif (a1 + b1 + g + b2 + r)
      (fun c => G1 ((c.drop a1).take b1) * G2 ((c.drop (a1 + b1 + g)).take b2)) =
      Ex unif b1 G1 * Ex unif b2 G2 := by
  rw [Ex_append, Ex_append, Ex_append, Ex_append]
  rw [Ex_congr unif a1 _ (fun _ => Ex unif b1 G1 * Ex unif b2 G2)]
  · exact Ex_const unif_sum a1 _
  intro u hu
  rw [← Collatz.L5354.Ex_mul_const]
  refine Ex_congr unif b1 _ _ fun v hv => ?_
  rw [Ex_congr unif g _ (fun _ => G1 v * Ex unif b2 G2)]
  · exact Ex_const unif_sum g _
  intro w hw
  rw [← Collatz.L5354.Ex_const_mul]
  refine Ex_congr unif b2 _ _ fun z hz => ?_
  rw [Ex_congr unif r _ (fun _ => G1 v * G2 z)]
  · exact Ex_const unif_sum r _
  intro t _
  have e1 : (u ++ v ++ w ++ z ++ t).drop a1 = v ++ (w ++ z ++ t) := by
    rw [List.append_assoc, List.append_assoc, List.append_assoc, List.drop_left' hu,
      List.append_assoc]
  have e2 : (u ++ v ++ w ++ z ++ t).drop (a1 + b1 + g) = z ++ t := by
    rw [show u ++ v ++ w ++ z ++ t = (u ++ v ++ w) ++ (z ++ t) by simp]
    exact List.drop_left' (by simp [hu, hv, hw]; omega)
  rw [e1, e2, List.take_left' hv, List.take_left' hz]

/-- The window sum of `G` over the `(W+1)`-letter windows of `c`. -/
noncomputable def wsum (W : ℕ) (G : List Bool → ℝ) (c : List Bool) : ℝ :=
  ∑ t ∈ range (c.length - W), G ((c.drop t).take (W + 1))

/-- The pair covariance of two windows vanishes when they are disjoint. -/
theorem Ex_window_pair (W L t s : ℕ) (hts : t + W + 1 ≤ s) (hs : s < L - W)
    (G : List Bool → ℝ) (μ : ℝ) (hμ : Ex unif (W + 1) G = μ) :
    Ex unif L (fun c => (G ((c.drop t).take (W + 1)) - μ) * (G ((c.drop s).take (W + 1)) - μ)) =
      0 := by
  have := Ex_two_windows t (W + 1) (s - t - (W + 1)) (W + 1) (L - s - (W + 1))
    (fun z => G z - μ) (fun z => G z - μ)
  rw [show t + (W + 1) + (s - t - (W + 1)) + (W + 1) + (L - s - (W + 1)) = L by omega,
    show t + (W + 1) + (s - t - (W + 1)) = s by omega] at this
  rw [this, Ex_sub, hμ, Ex_const unif_sum, sub_self, zero_mul]

/-- Chebyshev for window sums of uniform words. -/
theorem Ex_wsum_dev (W L : ℕ) (hWL : W ≤ L) (G : List Bool → ℝ) (B : ℝ) (hG0 : ∀ z, 0 ≤ G z)
    (hGB : ∀ z, G z ≤ B) :
    Ex unif L (fun c => (wsum W G c - (L - W) * Ex unif (W + 1) G) ^ 2) ≤
      (L - W) * (2 * W + 1) * B ^ 2 := by
  set μ := Ex unif (W + 1) G with hμ
  set n0 := L - W with hn0
  have hμ0 : 0 ≤ μ := Ex_nonneg unif_nonneg _ _ fun z _ => hG0 z
  have hμB : μ ≤ B := by
    have := Ex_mono unif_nonneg (W + 1) G (fun _ => B) fun z _ => hGB z
    rwa [Ex_const unif_sum] at this
  -- expand the square
  have hexp : ∀ c : List Bool, c.length = L → (wsum W G c - (L - W : ℕ) * μ) ^ 2 =
      ∑ t ∈ range n0, ∑ s ∈ range n0,
        (G ((c.drop t).take (W + 1)) - μ) * (G ((c.drop s).take (W + 1)) - μ) := by
    intro c hc
    rw [wsum, hc, sq, ← Finset.sum_mul_sum]
    congr 1 <;> rw [Finset.sum_sub_distrib, Finset.sum_const, card_range, nsmul_eq_mul]
  have hcast : ((L : ℝ) - W) = ((L - W : ℕ) : ℝ) := by push_cast [Nat.cast_sub hWL]; ring
  rw [hcast, Ex_congr unif L _ _ hexp, Ex_sum]
  simp_rw [Ex_sum]
  have hterm : ∀ t s, Ex unif L (fun c =>
      (G ((c.drop t).take (W + 1)) - μ) * (G ((c.drop s).take (W + 1)) - μ)) ≤ B ^ 2 := by
    intro t s
    have := Ex_mono unif_nonneg L _ (fun _ => B ^ 2) fun c _ => by
      have h1 := hG0 ((c.drop t).take (W + 1)); have h2 := hGB ((c.drop t).take (W + 1))
      have h3 := hG0 ((c.drop s).take (W + 1)); have h4 := hGB ((c.drop s).take (W + 1))
      have a1 : |G ((c.drop t).take (W + 1)) - μ| ≤ B := by rw [abs_le]; constructor <;> linarith
      have a2 : |G ((c.drop s).take (W + 1)) - μ| ≤ B := by rw [abs_le]; constructor <;> linarith
      calc _ ≤ |(G ((c.drop t).take (W + 1)) - μ) * (G ((c.drop s).take (W + 1)) - μ)| :=
            le_abs_self _
        _ = |G ((c.drop t).take (W + 1)) - μ| * |G ((c.drop s).take (W + 1)) - μ| := abs_mul _ _
        _ ≤ B * B := mul_le_mul a1 a2 (abs_nonneg _) (by linarith)
        _ = B ^ 2 := by ring
    rwa [Ex_const unif_sum] at this
  have hfar : ∀ t s, t < n0 → s < n0 → (t + W + 1 ≤ s ∨ s + W + 1 ≤ t) →
      Ex unif L (fun c =>
        (G ((c.drop t).take (W + 1)) - μ) * (G ((c.drop s).take (W + 1)) - μ)) = 0 := by
    intro t s ht hs h
    rcases h with h | h
    · exact Ex_window_pair W L t s h hs G μ rfl
    · rw [Ex_congr unif L _ (fun c => (G ((c.drop s).take (W + 1)) - μ) *
          (G ((c.drop t).take (W + 1)) - μ)) fun c _ => mul_comm _ _]
      exact Ex_window_pair W L s t h ht G μ rfl
  have hrow : ∀ t ∈ range n0, ∑ s ∈ range n0, Ex unif L (fun c =>
      (G ((c.drop t).take (W + 1)) - μ) * (G ((c.drop s).take (W + 1)) - μ)) ≤
        (2 * W + 1) * B ^ 2 := by
    intro t ht
    have ht' := mem_range.1 ht
    calc _ ≤ ∑ s ∈ (range n0).filter (fun s => ¬ (t + W + 1 ≤ s ∨ s + W + 1 ≤ t)), B ^ 2 := by
          rw [Finset.sum_filter]
          refine Finset.sum_le_sum fun s hs => ?_
          by_cases h : t + W + 1 ≤ s ∨ s + W + 1 ≤ t
          · rw [if_neg (not_not.2 h), hfar t s ht' (mem_range.1 hs) h]
          · rw [if_pos h]; exact hterm t s
      _ ≤ ∑ _s ∈ Finset.Ico (t - W) (t + W + 1), B ^ 2 := by
          refine Finset.sum_le_sum_of_subset_of_nonneg (fun s hs => ?_) fun _ _ _ => sq_nonneg B
          simp only [mem_filter, mem_range, not_or, not_le] at hs
          simp only [Finset.mem_Ico]; omega
      _ ≤ (2 * W + 1) * B ^ 2 := by
          rw [Finset.sum_const, Nat.card_Ico, nsmul_eq_mul]
          gcongr
          have : t + W + 1 - (t - W) ≤ 2 * W + 1 := by omega
          exact_mod_cast this
  calc _ ≤ ∑ _t ∈ range n0, (2 * W + 1 : ℝ) * B ^ 2 := Finset.sum_le_sum hrow
    _ = _ := by rw [Finset.sum_const, card_range, nsmul_eq_mul]; ring

/-- The windowed bridge as a function of a `(W+1)`-letter window. -/
noncomputable def bwin {n : ℕ} (M₀ M₁ : Matrix (Fin (n + 1)) (Fin (n + 1)) ℝ) (l m : Fin (n + 1))
    (W : ℕ) (z : List Bool) : ℝ :=
  bridge M₀ M₁ l m (z.take W) (z.getD W false)

theorem winSum_eq_wsum {n : ℕ} (M₀ M₁ : Matrix (Fin (n + 1)) (Fin (n + 1)) ℝ) (l m : Fin (n + 1))
    (W : ℕ) (c : List Bool) (hW : W ≤ c.length) :
    winSum M₀ M₁ l m W c = wsum W (bwin M₀ M₁ l m W) c := by
  rw [winSum, wsum, Finset.sum_Ico_eq_sum_range]
  refine Finset.sum_congr rfl fun s hs => ?_
  have hs' := mem_range.1 hs
  simp only [bwin]
  congr 1
  · rw [lastW, List.length_take, min_eq_left (by omega), show W + s - W = s by omega,
      List.drop_take, List.take_take, min_eq_left (by omega), show W + s - s = W by omega]
  · rw [List.getD_eq_getElem?_getD, List.getD_eq_getElem?_getD, List.getElem?_take,
      if_pos (by omega), List.getElem?_drop, show s + W = W + s by omega]

theorem Ex_bwin {n : ℕ} (M₀ M₁ : Matrix (Fin (n + 1)) (Fin (n + 1)) ℝ) (l m : Fin (n + 1))
    (W : ℕ) : Ex unif (W + 1) (bwin M₀ M₁ l m W) = winMean M₀ M₁ l m W := by
  rw [Ex_append]
  rw [Ex_congr unif W _ (fun v => ∑ k ∈ Finset.univ.filter (fun k => l < k),
      avgM M₀ M₁ l k * wprod M₀ M₁ v k m)]
  · rw [Ex_sum]
    unfold winMean
    refine Finset.sum_congr rfl fun k _ => ?_
    rw [Collatz.L5354.Ex_const_mul, Ex_wprod]
  intro v hv
  rw [Collatz.L5354.Ex_succ]
  simp only [Collatz.L5354.Ex_zero, bwin]
  have e1 : ∀ a : Bool, (v ++ [a]).take W = v := fun a => List.take_left' hv
  have e2 : ∀ a : Bool, (v ++ [a]).getD W false = a := fun a => by
    rw [List.getD_append_right _ _ _ _ (by omega), hv, Nat.sub_self]; rfl
  simp only [e1, e2, bridge, Finset.mul_sum, Fintype.univ_bool, Finset.mem_singleton,
    Bool.true_eq_false, not_false_eq_true, Finset.sum_insert, Finset.sum_singleton,
    ← Finset.sum_add_distrib]
  refine Finset.sum_congr rfl fun k _ => ?_
  simp only [unif, lmat, avgM, Matrix.smul_apply, Matrix.add_apply, smul_eq_mul, if_true,
    Bool.false_eq_true, if_false]
  ring

/-- Chebyshev for one first-order pair. -/
theorem Ex_bad_pair {n : ℕ} (M₀ M₁ : Matrix (Fin (n + 1)) (Fin (n + 1)) ℝ) (l m : Fin (n + 1))
    (W L : ℕ) (hWL : W ≤ L) (hL : 1 ≤ L) (η : ℝ) (hη : 0 < η) (B : ℝ)
    (hB0 : ∀ z, 0 ≤ bwin M₀ M₁ l m W z) (hB : ∀ z, bwin M₀ M₁ l m W z ≤ B) :
    Ex unif L (fun c => if η * L < |winSum M₀ M₁ l m W c - (L - W) * winMean M₀ M₁ l m W|
      then (1 : ℝ) else 0) ≤ (2 * W + 1) * B ^ 2 / (η ^ 2 * L) := by
  classical
  have hLr : (0 : ℝ) < L := by exact_mod_cast hL
  have hpt : ∀ c : List Bool, c.length = L →
      (if η * L < |winSum M₀ M₁ l m W c - (L - W) * winMean M₀ M₁ l m W| then (1 : ℝ) else 0) ≤
        1 / (η * L) ^ 2 * (wsum W (bwin M₀ M₁ l m W) c -
          (L - W) * Ex unif (W + 1) (bwin M₀ M₁ l m W)) ^ 2 := by
    intro c hc
    rw [Ex_bwin, ← winSum_eq_wsum M₀ M₁ l m W c (by omega)]
    split_ifs with h
    · have h0 : 0 ≤ η * L := by positivity
      have hd : (η * L) ^ 2 ≤ (winSum M₀ M₁ l m W c - (L - W) * winMean M₀ M₁ l m W) ^ 2 := by
        rw [← sq_abs (winSum M₀ M₁ l m W c - (L - W) * winMean M₀ M₁ l m W)]
        exact pow_le_pow_left₀ h0 h.le 2
      rw [div_mul_eq_mul_div, one_mul, le_div_iff₀ (by positivity), one_mul]
      exact hd
    · positivity
  have h1 := Ex_mono unif_nonneg L _ _ hpt
  rw [Collatz.L5354.Ex_const_mul] at h1
  have h2 := Ex_wsum_dev W L hWL (bwin M₀ M₁ l m W) B hB0 hB
  refine h1.trans ?_
  have hW0 : (0 : ℝ) ≤ W := by positivity
  have hWL' : (W : ℝ) ≤ L := by exact_mod_cast hWL
  have h3 : ((L : ℝ) - W) ≤ L := by linarith
  have h4 : 0 ≤ ((L : ℝ) - W) := by linarith
  calc 1 / (η * L) ^ 2 * Ex unif L _ ≤ 1 / (η * L) ^ 2 * ((L - W) * (2 * W + 1) * B ^ 2) := by
        gcongr
    _ ≤ 1 / (η * L) ^ 2 * (L * (2 * W + 1) * B ^ 2) := by
        gcongr
    _ = (2 * W + 1) * B ^ 2 / (η ^ 2 * L) := by field_simp

end Windows

end Collatz.L5356

namespace Collatz.L5356

open Finset Filter Topology

section Cells

open Collatz.L5354 (Ex unif Ex_append Ex_congr Ex_const unif_sum unif_nonneg Ex_mono Ex_sum Ex_sub Ex_nonneg)

/-! ## Uniform expectations as averages over words -/

theorem Ex_unif_eq_wavg (L : ℕ) (F : List Bool → ℝ) : Ex unif L F = L5342.wavg F L := by
  induction L generalizing F with
  | zero => simp [L5342.wavg, Collatz.L5354.Ex_zero, L5342.wordsLen]
  | succ L ih =>
    rw [Collatz.L5354.Ex_succ, L5342.wavg, show L + 1 = 1 + L by ring, L5342.sum_wordsLen_add,
      L5342.wordsLen_one, Finset.sum_pair (by decide)]
    simp only [Fintype.univ_bool, Finset.mem_singleton, Bool.true_eq_false, not_false_eq_true,
      Finset.sum_insert, Finset.sum_singleton, unif, ih, L5342.wavg, List.singleton_append]
    rw [pow_add]; ring

/-- Some word is at most the uniform average. -/
theorem exists_le_Ex (L : ℕ) (F : List Bool → ℝ) :
    ∃ x : List Bool, x.length = L ∧ F x ≤ Ex unif L F := by
  induction L generalizing F with
  | zero => exact ⟨[], rfl, le_rfl⟩
  | succ L ih =>
    rw [Collatz.L5354.Ex_succ]
    simp only [Fintype.univ_bool, Finset.mem_singleton, Bool.true_eq_false, not_false_eq_true,
      Finset.sum_insert, Finset.sum_singleton, unif]
    obtain ⟨x0, hx0, h0⟩ := ih (fun t => F (false :: t))
    obtain ⟨x1, hx1, h1⟩ := ih (fun t => F (true :: t))
    by_cases h : Ex unif L (fun t => F (false :: t)) ≤ Ex unif L (fun t => F (true :: t))
    · exact ⟨false :: x0, by simp [hx0], by linarith⟩
    · push Not at h
      exact ⟨true :: x1, by simp [hx1], by linarith⟩

/-! ## Window sums of concatenations -/

theorem wsum_append (W : ℕ) (G : List Bool → ℝ) (u v : List Bool) (hu : W ≤ u.length)
    (hv : W ≤ v.length) :
    wsum W G (u ++ v) = wsum W G u +
      ∑ t ∈ range W, G (((u ++ v).drop (u.length - W + t)).take (W + 1)) + wsum W G v := by
  unfold wsum
  rw [List.length_append, show u.length + v.length - W = (u.length - W) + (W + (v.length - W)) by
    omega, Finset.sum_range_add, Finset.sum_range_add, add_assoc]
  congr 1
  · refine Finset.sum_congr rfl fun t ht => ?_
    have ht' := mem_range.1 ht
    rw [List.drop_append_of_le_length (by omega),
      List.take_append_of_le_length (by simp; omega)]
  · congr 1
    refine Finset.sum_congr rfl fun t _ => ?_
    rw [show u.length - W + (W + t) = u.length + t by omega, List.drop_length_add_append]

/-- The deviation of a window sum from its uniform mean. -/
noncomputable def dev (W : ℕ) (G : List Bool → ℝ) (μ : ℝ) (c : List Bool) : ℝ :=
  wsum W G c - ((c.length : ℝ) - W) * μ

theorem wsum_nonneg (W : ℕ) (G : List Bool → ℝ) (hG0 : ∀ z, 0 ≤ G z) (c : List Bool) :
    0 ≤ wsum W G c :=
  Finset.sum_nonneg fun _ _ => hG0 _

theorem wsum_le (W : ℕ) (G : List Bool → ℝ) (B : ℝ) (hG : ∀ z, G z ≤ B) (c : List Bool) :
    wsum W G c ≤ (c.length - W : ℕ) * B := by
  unfold wsum
  calc _ ≤ ∑ _t ∈ range (c.length - W), B := Finset.sum_le_sum fun _ _ => hG _
    _ = _ := by rw [Finset.sum_const, card_range, nsmul_eq_mul]

theorem dev_append (W : ℕ) (G : List Bool → ℝ) (μ B : ℝ) (hG0 : ∀ z, 0 ≤ G z)
    (hG : ∀ z, G z ≤ B) (hμ0 : 0 ≤ μ) (hμ : μ ≤ B) (u v : List Bool) (hu : W ≤ u.length)
    (hv : W ≤ v.length) :
    |dev W G μ (u ++ v) - dev W G μ u - dev W G μ v| ≤ W * B := by
  unfold dev
  rw [wsum_append W G u v hu hv, List.length_append]
  set S := ∑ t ∈ range W, G (((u ++ v).drop (u.length - W + t)).take (W + 1))
  have hS0 : 0 ≤ S := Finset.sum_nonneg fun _ _ => hG0 _
  have hS : S ≤ W * B := by
    calc S ≤ ∑ _t ∈ range W, B := Finset.sum_le_sum fun _ _ => hG _
      _ = _ := by rw [Finset.sum_const, card_range, nsmul_eq_mul]
  have hW0 : (0 : ℝ) ≤ W := by positivity
  have e : wsum W G u + S + wsum W G v - (((u.length + v.length : ℕ) : ℝ) - W) * μ -
      (wsum W G u - ((u.length : ℝ) - W) * μ) - (wsum W G v - ((v.length : ℝ) - W) * μ) =
      S - W * μ := by push_cast; ring
  rw [e, abs_le]
  constructor <;> nlinarith

theorem dev_abs_le (W : ℕ) (G : List Bool → ℝ) (μ B : ℝ) (hG0 : ∀ z, 0 ≤ G z)
    (hG : ∀ z, G z ≤ B) (hμ0 : 0 ≤ μ) (hμ : μ ≤ B) (c : List Bool) (hc : W ≤ c.length) :
    |dev W G μ c| ≤ c.length * B := by
  unfold dev
  have h1 := wsum_nonneg W G hG0 c
  have h2 := wsum_le W G B hG c
  have hcast : (((c.length - W : ℕ)) : ℝ) = (c.length : ℝ) - W := by push_cast [hc]; ring
  rw [hcast] at h2
  have hW : (0 : ℝ) ≤ W := by positivity
  have hcW : (W : ℝ) ≤ c.length := by exact_mod_cast hc
  rw [abs_le]
  constructor <;> nlinarith

/-- The deviation of a cell is the sum of the deviations of its chunks, up to
the windows that cross chunk boundaries. -/
theorem dev_chunks (W : ℕ) (G : List Bool → ℝ) (μ B : ℝ) (hG0 : ∀ z, 0 ≤ G z)
    (hG : ∀ z, G z ≤ B) (hμ0 : 0 ≤ μ) (hμ : μ ≤ B) (ℓ : ℕ) (hWℓ : W ≤ ℓ) :
    ∀ s : ℕ, 1 ≤ s → ∀ c : List Bool, c.length = s * ℓ →
      |dev W G μ c - ∑ k ∈ range s, dev W G μ (L5342.window c (k * ℓ) ℓ)| ≤ s * W * B := by
  have hB : 0 ≤ B := hμ0.trans hμ
  intro s hs
  induction s, hs using Nat.le_induction with
  | base =>
    intro c hc
    rw [one_mul] at hc
    have : L5342.window c (0 * ℓ) ℓ = c := by
      simp [L5342.window, List.take_of_length_le hc.le]
    rw [Finset.sum_range_one, this, sub_self, abs_zero]
    positivity
  | succ s hs ih =>
    intro c hc
    set u := c.take (s * ℓ)
    set v := c.drop (s * ℓ)
    have hul : u.length = s * ℓ := by simp [u, hc]
    have hvl : v.length = ℓ := by simp [v, hc]; rw [Nat.succ_mul]; omega
    have hcuv : c = u ++ v := (List.take_append_drop _ _).symm
    have hv : L5342.window c (s * ℓ) ℓ = v := by
      simp only [L5342.window, v]; exact List.take_of_length_le hvl.le
    have hwin : ∀ k ∈ range s, L5342.window c (k * ℓ) ℓ = L5342.window u (k * ℓ) ℓ := by
      intro k hk
      have hk' := mem_range.1 hk
      simp only [u]
      rw [L5342.window_take]
      nlinarith
    have h1 : |dev W G μ u - ∑ k ∈ range s, dev W G μ (L5342.window c (k * ℓ) ℓ)| ≤ s * W * B := by
      rw [Finset.sum_congr rfl (fun k hk => congrArg (dev W G μ) (hwin k hk))]; exact ih u hul
    have h2 := dev_append W G μ B hG0 hG hμ0 hμ u v (by rw [hul]; nlinarith) (by omega)
    rw [Finset.sum_range_succ, hv]
    rw [← hcuv] at h2
    have e : dev W G μ c - (∑ k ∈ range s, dev W G μ (L5342.window c (k * ℓ) ℓ) + dev W G μ v) =
        (dev W G μ u - ∑ k ∈ range s, dev W G μ (L5342.window c (k * ℓ) ℓ)) +
          (dev W G μ c - dev W G μ u - dev W G μ v) := by ring
    rw [e]
    refine (abs_add_le _ _).trans ?_
    push_cast
    nlinarith

/-! ## Good cells -/

section GoodSec

variable {n : ℕ} {M₀ M₁ : Matrix (Fin (n + 1)) (Fin (n + 1)) ℝ} {ρ ρ₁ : ℝ}

variable (M₀ M₁) in
/-- A cell whose first-order window statistics are within `η` per letter. -/
def Good (W : ℕ) (η : ℝ) (c : List Bool) : Prop :=
  ∀ l m, FO (avgM M₀ M₁) l m →
    |winSum M₀ M₁ l m W c - (c.length - W) * winMean M₀ M₁ l m W| ≤ η * c.length

variable (H : Hyp M₀ M₁ ρ ρ₁)
include H

theorem Hyp.bridge_unif : ∃ Bb : ℝ, 0 ≤ Bb ∧ ∀ l m, FO (avgM M₀ M₁) l m →
    (∀ x b, bridge M₀ M₁ l m x b ≤ Bb) ∧ ∀ W, winMean M₀ M₁ l m W ≤ Bb := by
  classical
  have h : ∀ l m : Fin (n + 1), ∃ B : ℝ, 0 ≤ B ∧ (FO (avgM M₀ M₁) l m →
      (∀ x b, bridge M₀ M₁ l m x b ≤ B) ∧ ∀ W, winMean M₀ M₁ l m W ≤ B) := by
    intro l m
    by_cases hfo : FO (avgM M₀ M₁) l m
    · obtain ⟨B, hB0, hB1, hB2⟩ := H.bridge_bound hfo.1 hfo.2.2.2
      exact ⟨B, hB0, fun _ => ⟨hB1, fun W => hB2 W⟩⟩
    · exact ⟨0, le_rfl, fun h => absurd h hfo⟩
  choose B hB0 hB using h
  refine ⟨∑ l, ∑ m, B l m, Finset.sum_nonneg fun l _ => Finset.sum_nonneg fun m _ => hB0 l m,
    fun l m hfo => ?_⟩
  have hle : B l m ≤ ∑ l, ∑ m, B l m :=
    (Finset.single_le_sum (f := fun m => B l m) (fun m _ => hB0 l m) (Finset.mem_univ m)).trans
      (Finset.single_le_sum (f := fun l => ∑ m, B l m)
        (fun l _ => Finset.sum_nonneg fun m _ => hB0 l m) (Finset.mem_univ l))
  exact ⟨fun x b => ((hB l m hfo).1 x b).trans hle, fun W => ((hB l m hfo).2 W).trans hle⟩

theorem Hyp.winMean_nonneg (l m : Fin (n + 1)) (W : ℕ) : 0 ≤ winMean M₀ M₁ l m W :=
  Finset.sum_nonneg fun k _ => mul_nonneg (H.Ann l k) (H.Ant W k m)

theorem Hyp.bwin_nonneg (l m : Fin (n + 1)) (W : ℕ) (z : List Bool) : 0 ≤ bwin M₀ M₁ l m W z :=
  H.bridge_nonneg _ _ _ _

open Classical in
/-- The uniform share of cells that are not good decays like `1/L`. -/
theorem Hyp.bad_frac (W : ℕ) (η : ℝ) (hη : 0 < η) : ∃ B : ℝ, 0 ≤ B ∧ ∀ L : ℕ, W ≤ L → 1 ≤ L →
    L5342.wavg (fun c => if Good M₀ M₁ W η c then 0 else 1) L ≤ B / L := by
  obtain ⟨Bb, hBb0, hBb⟩ := H.bridge_unif
  set X := (2 * W + 1) * Bb ^ 2 / η ^ 2 with hX
  have hX0 : 0 ≤ X := by positivity
  refine ⟨((n : ℝ) + 1) ^ 2 * X, by positivity, fun L hWL hL => ?_⟩
  have hLr : (0 : ℝ) < L := by exact_mod_cast hL
  rw [← Ex_unif_eq_wavg]
  set I : Fin (n + 1) → Fin (n + 1) → List Bool → ℝ := fun l m c =>
    if FO (avgM M₀ M₁) l m then
      (if η * L < |winSum M₀ M₁ l m W c - (L - W) * winMean M₀ M₁ l m W| then 1 else 0)
    else 0 with hI
  have hI0 : ∀ l m c, 0 ≤ I l m c := fun l m c => by simp only [hI]; split_ifs <;> norm_num
  have hpt : ∀ c : List Bool, c.length = L →
      (if Good M₀ M₁ W η c then (0 : ℝ) else 1) ≤ ∑ l, ∑ m, I l m c := by
    intro c hc
    split_ifs with hg
    · exact Finset.sum_nonneg fun l _ => Finset.sum_nonneg fun m _ => hI0 l m c
    · simp only [Good, not_forall, not_le] at hg
      obtain ⟨l, m, hfo, hlt⟩ := hg
      rw [hc] at hlt
      refine le_trans ?_ (Finset.single_le_sum (f := fun l => ∑ m, I l m c)
        (fun l _ => Finset.sum_nonneg fun m _ => hI0 l m c) (Finset.mem_univ l))
      refine le_trans ?_ (Finset.single_le_sum (f := fun m => I l m c)
        (fun m _ => hI0 l m c) (Finset.mem_univ m))
      simp [hI, hfo, hlt]
  refine (Ex_mono unif_nonneg L _ _ hpt).trans ?_
  rw [Ex_sum]
  simp_rw [Ex_sum]
  have hterm : ∀ l m, Ex unif L (I l m) ≤ X / L := by
    intro l m
    by_cases hfo : FO (avgM M₀ M₁) l m
    · rw [Ex_congr unif L _ (fun c => if η * L < |winSum M₀ M₁ l m W c - (L - W) *
          winMean M₀ M₁ l m W| then (1 : ℝ) else 0) fun c _ => by simp [hI, hfo]]
      refine (Ex_bad_pair M₀ M₁ l m W L hWL hL η hη Bb (H.bwin_nonneg l m W)
        (fun z => (hBb l m hfo).1 _ _)).trans (le_of_eq ?_)
      rw [hX]; field_simp
    · rw [Ex_congr unif L _ (fun _ => 0) fun c _ => by simp [hI, hfo], Ex_const unif_sum]
      positivity
  calc _ ≤ ∑ _l : Fin (n + 1), ∑ _m : Fin (n + 1), X / L :=
        Finset.sum_le_sum fun l _ => Finset.sum_le_sum fun m _ => hterm l m
    _ = _ := by
      simp only [Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul]
      push_cast; ring

open Classical in
/-- A cell is good when few of its chunks are bad. -/
theorem Hyp.good_of_chunks (Bb : ℝ) (hBb : ∀ l m, FO (avgM M₀ M₁) l m →
    (∀ x b, bridge M₀ M₁ l m x b ≤ Bb) ∧ ∀ W, winMean M₀ M₁ l m W ≤ Bb)
    (W ℓ s : ℕ) (hWℓ : W ≤ ℓ) (hs : 1 ≤ s) (c : List Bool) (hc : c.length = s * ℓ)
    (η' η nb : ℝ) (hη' : 0 ≤ η')
    (hnb : ∑ k ∈ range s,
      (if Good M₀ M₁ W η' (L5342.window c (k * ℓ) ℓ) then (0 : ℝ) else 1) ≤ nb)
    (hineq : s * (η' * ℓ) + nb * (ℓ * Bb) + s * W * Bb ≤ η * (s * ℓ)) :
    Good M₀ M₁ W η c := by
  intro l m hfo
  have hG0 := H.bwin_nonneg l m W
  have hG : ∀ z, bwin M₀ M₁ l m W z ≤ Bb := fun z => (hBb l m hfo).1 _ _
  have hμ0 := H.winMean_nonneg l m W
  have hμ := (hBb l m hfo).2 W
  have hBb0 : 0 ≤ Bb := hμ0.trans hμ
  have hWc : W ≤ c.length := by rw [hc]; nlinarith
  have hwl : ∀ k ∈ range s, (L5342.window c (k * ℓ) ℓ).length = ℓ := fun k hk =>
    L5342.window_length (by have := mem_range.1 hk; rw [hc]; nlinarith)
  rw [winSum_eq_wsum M₀ M₁ l m W c hWc]
  have hsplit := dev_chunks W (bwin M₀ M₁ l m W) (winMean M₀ M₁ l m W) Bb hG0 hG hμ0 hμ ℓ hWℓ s
    hs c hc
  have hchunk : ∀ k ∈ range s, |dev W (bwin M₀ M₁ l m W) (winMean M₀ M₁ l m W)
      (L5342.window c (k * ℓ) ℓ)| ≤ η' * ℓ +
        (if Good M₀ M₁ W η' (L5342.window c (k * ℓ) ℓ) then (0 : ℝ) else 1) * (ℓ * Bb) := by
    intro k hk
    have hl := hwl k hk
    split_ifs with hg
    · have := hg l m hfo
      rw [winSum_eq_wsum M₀ M₁ l m W _ (by omega), hl] at this
      unfold dev; rw [hl]; linarith
    · have := dev_abs_le W (bwin M₀ M₁ l m W) (winMean M₀ M₁ l m W) Bb hG0 hG hμ0 hμ
        (L5342.window c (k * ℓ) ℓ) (by rw [hl]; exact hWℓ)
      rw [hl] at this
      have : 0 ≤ η' * ℓ := by positivity
      linarith
  have hsum := Finset.sum_le_sum hchunk
  rw [Finset.sum_add_distrib, Finset.sum_const, card_range, nsmul_eq_mul, ← Finset.sum_mul] at hsum
  have habs := Finset.abs_sum_le_sum_abs (fun k => dev W (bwin M₀ M₁ l m W) (winMean M₀ M₁ l m W)
    (L5342.window c (k * ℓ) ℓ)) (range s)
  have hnb' := mul_le_mul_of_nonneg_right hnb (by positivity : (0 : ℝ) ≤ ℓ * Bb)
  have e : wsum W (bwin M₀ M₁ l m W) c - (c.length - W) * winMean M₀ M₁ l m W =
      dev W (bwin M₀ M₁ l m W) (winMean M₀ M₁ l m W) c := rfl
  rw [e, hc]
  push_cast
  have := abs_sub_abs_le_abs_sub (dev W (bwin M₀ M₁ l m W) (winMean M₀ M₁ l m W) c)
    (∑ k ∈ range s, dev W (bwin M₀ M₁ l m W) (winMean M₀ M₁ l m W) (L5342.window c (k * ℓ) ℓ))
  linarith

end GoodSec

end Cells

end Collatz.L5356

namespace Collatz.L5356

open Finset Filter Topology Matrix

/-! ## Numerals and word products -/

section Glue

variable {d : ℕ} {M₀ M₁ : Matrix (Fin (d + 1)) (Fin (d + 1)) ℝ} {a : Fin (d + 1) → ℝ}

theorem lowMat_eq_wprod (m R : ℕ) : lowMat M₀ M₁ m R = wprod M₀ M₁ (L5342.toBits m R) := by
  induction m with
  | zero => simp [lowMat, L5342.toBits, wprod]
  | succ m ih =>
    rw [lowMat, ih, show m + 1 = 1 + m by ring, L5342.toBits_add, wprod_append]
    congr 1
    simp only [L5342.toBits, List.nil_append, wprod, Matrix.one_mul, lmat, dig]
    split_ifs with h1 h2 h2 <;> simp_all

theorem binTail_one : L5342.binTail 1 = [] := by decide

theorem state_eq_wprod (k : ℕ) (hk : 1 ≤ k) :
    state M₀ M₁ a k = wprod M₀ M₁ (L5342.binTail k) *ᵥ a := by
  have h := log_decomp k hk
  obtain ⟨e, r, hr, rfl⟩ : ∃ e r, r < 2 ^ e ∧ k = 2 ^ e * 1 + r := ⟨_, _, h.2, h.1⟩
  rw [state_pow_mul_add _ 1 _ le_rfl hr, state_one, lowMat_eq_wprod,
    show 2 ^ e * 1 + r = 1 * 2 ^ e + r by ring, L5342.binTail_shift_add le_rfl hr, binTail_one,
    List.nil_append]

theorem potential_eq_wprod (k : ℕ) (hk : 1 ≤ k) :
    potential M₀ M₁ a k = (wprod M₀ M₁ (L5342.binTail k) *ᵥ a) 0 := by
  rw [potential, state_eq_wprod k hk]

variable (M₀ M₁) in
/-- A coordinate read by the first row of some word product. -/
def ObsW (j : Fin (d + 1)) : Prop :=
  ∃ w, 0 < wprod M₀ M₁ w 0 j

open Classical in
variable (M₀ M₁) in
/-- A digit matrix with the unobservable coordinates removed. -/
noncomputable def trim (M : Matrix (Fin (d + 1)) (Fin (d + 1)) ℝ) :
    Matrix (Fin (d + 1)) (Fin (d + 1)) ℝ :=
  fun i j => if ObsW M₀ M₁ i ∧ ObsW M₀ M₁ j then M i j else 0

theorem obsW_zero : ObsW M₀ M₁ 0 := ⟨[], by simp [wprod]⟩

theorem obs_of_obsW {j : Fin (d + 1)} (h : ObsW M₀ M₁ j) : Obs M₀ M₁ j := by
  obtain ⟨w, hw⟩ := h
  refine ⟨w.length, L5342.bval w, ?_⟩
  rw [lowMat_eq_wprod, L5342.toBits_bval]
  exact hw

theorem obsW_of_obs {j : Fin (d + 1)} (h : Obs M₀ M₁ j) : ObsW M₀ M₁ j := by
  obtain ⟨m, R, h⟩ := h
  exact ⟨L5342.toBits m R, by rw [← lowMat_eq_wprod]; exact h⟩

/-- The first row of a word product does not see the removed coordinates. -/
theorem wprod_trim_row (h0 : ∀ i j, 0 ≤ M₀ i j) (h1 : ∀ i j, 0 ≤ M₁ i j) (w : List Bool)
    (j : Fin (d + 1)) :
    wprod (trim M₀ M₁ M₀) (trim M₀ M₁ M₁) w 0 j = wprod M₀ M₁ w 0 j := by
  classical
  induction w generalizing j with
  | nil => rfl
  | cons b w ih =>
    simp only [wprod, Matrix.mul_apply, ih]
    refine Finset.sum_congr rfl fun i _ => ?_
    by_cases hi : ObsW M₀ M₁ i
    · by_cases hj : ObsW M₀ M₁ j
      · cases b <;> simp [lmat, trim, hi, hj]
      · have hz : wprod M₀ M₁ w 0 i * lmat M₀ M₁ b i j = 0 := by
          by_contra hne
          have hpos : 0 < wprod M₀ M₁ w 0 i * lmat M₀ M₁ b i j :=
            lt_of_le_of_ne (mul_nonneg (wprod_nonneg h0 h1 _ _ _) (lmat_nonneg h0 h1 _ _ _))
              (Ne.symm hne)
          apply hj
          refine ⟨b :: w, ?_⟩
          simp only [wprod, Matrix.mul_apply]
          exact lt_of_lt_of_le hpos (Finset.single_le_sum
            (f := fun i => wprod M₀ M₁ w 0 i * lmat M₀ M₁ b i j)
            (fun i _ => mul_nonneg (wprod_nonneg h0 h1 _ _ _) (lmat_nonneg h0 h1 _ _ _))
            (Finset.mem_univ i))
        rw [hz]; cases b <;> simp [lmat, trim, hj]
    · have hz : wprod M₀ M₁ w 0 i = 0 :=
        le_antisymm (not_lt.1 fun h => hi ⟨w, h⟩) (wprod_nonneg h0 h1 _ _ _)
      rw [hz]; cases b <;> simp [lmat, trim, hi]

theorem potential_eq_trim (h0 : ∀ i j, 0 ≤ M₀ i j) (h1 : ∀ i j, 0 ≤ M₁ i j) (k : ℕ)
    (hk : 1 ≤ k) :
    potential M₀ M₁ a k =
      (wprod (trim M₀ M₁ M₀) (trim M₀ M₁ M₁) (L5342.binTail k) *ᵥ a) 0 := by
  rw [potential_eq_wprod k hk]
  simp only [Matrix.mulVec, dotProduct, wprod_trim_row h0 h1]

/-- The trimmed pair satisfies the standing hypotheses of the critical
analysis once the observable diagonal entries are at most one. -/
theorem hyp_trim (hF : IsFamily M₀ M₁ a) (hd1 : ∀ j, ObsW M₀ M₁ j → M₀ j j ≤ 1) :
    ∃ ρ ρ₁ : ℝ, Hyp (trim M₀ M₁ M₀) (trim M₀ M₁ M₁) ρ ρ₁ := by
  classical
  obtain ⟨h0, h1, u0, u1, hdg, -, -, -, -⟩ := hF
  set A := avgM (trim M₀ M₁ M₀) (trim M₀ M₁ M₁) with hAdef
  have hA : ∀ j, A j j = if ObsW M₀ M₁ j then M₀ j j else 0 := by
    intro j
    simp only [A, avgM, Matrix.smul_apply, Matrix.add_apply, trim, and_self, smul_eq_mul]
    split_ifs
    · rw [hdg j]; ring
    · ring
  have hA1 : ∀ j, A j j ≤ 1 := by
    intro j; rw [hA j]; split_ifs with h
    · exact hd1 j h
    · norm_num
  have hA0 : ∀ j, 0 ≤ A j j := by
    intro j; rw [hA j]; split_ifs
    · exact h0 j j
    · exact le_rfl
  set f : Fin (d + 1) → ℝ := fun j => if A j j < 1 then A j j else 0 with hf
  have hf0 : ∀ j, 0 ≤ f j := fun j => by simp only [hf]; split_ifs; exacts [hA0 j, le_rfl]
  set ρ := Finset.univ.sup' Finset.univ_nonempty f with hρdef
  have hρ1 : ρ < 1 := by
    obtain ⟨j, -, hj⟩ := Finset.exists_mem_eq_sup' Finset.univ_nonempty f
    rw [hρdef, hj]; simp only [hf]; split_ifs with h
    · exact h
    · norm_num
  have hρ0 : 0 ≤ ρ := (hf0 0).trans (Finset.le_sup' f (Finset.mem_univ 0))
  refine ⟨ρ, (ρ + 1) / 2, ⟨?_, ?_, ?_, ?_, ?_, hρ0, by linarith, by linarith, ?_⟩⟩
  · intro i j; simp only [trim]; split_ifs; exacts [h0 i j, le_rfl]
  · intro i j; simp only [trim]; split_ifs; exacts [h1 i j, le_rfl]
  · intro i j hij; simp only [trim]; split_ifs; exacts [u0 i j hij, rfl]
  · intro i j hij; simp only [trim]; split_ifs; exacts [u1 i j hij, rfl]
  · intro i; simp only [trim]; split_ifs; exacts [hdg i, rfl]
  · intro j hj
    have hlt : A j j < 1 := lt_of_le_of_ne (hA1 j) hj
    have : f j = A j j := by simp only [hf, if_pos hlt]
    have h2 := Finset.le_sup' f (Finset.mem_univ j)
    rw [this] at h2
    exact h2

end Glue

/-- The critical analysis in normalized form: a nonnegative pair under the
standing hypotheses, whose first row grows like `(N+1)^q` with `q ≥ 1` and a
critical coordinate of positive weight, admits no potential with weak
descent. -/
def CoreContra : Prop :=
  ∀ (n : ℕ) (M₀ M₁ : Matrix (Fin (n + 1)) (Fin (n + 1)) ℝ) (ρ ρ₁ : ℝ), Hyp M₀ M₁ ρ ρ₁ →
    avgM M₀ M₁ 0 0 = 1 → ∀ (q : ℕ) (lam : Fin (n + 1) → ℝ), 1 ≤ q → (∀ j, 0 ≤ lam j) →
    (∀ j, Tendsto (fun N : ℕ => (avgM M₀ M₁ ^ N) 0 j / ((N : ℝ) + 1) ^ q) atTop
      (𝓝 (lam j))) →
    (∀ j c, Ch (avgM M₀ M₁) 0 j c → c ≤ q + 1) →
    ∀ i : Fin (n + 1), avgM M₀ M₁ i i = 1 → 0 < lam i →
    ∀ a : Fin (n + 1) → ℝ, (∀ j, 0 ≤ a j) → 0 < a i →
    ∀ g : ℕ → ℝ, (∀ k, 1 ≤ k → g k = (wprod M₀ M₁ (L5342.binTail k) *ᵥ a) 0) →
    (∀ k, 2 ≤ k → g (collatzT k) ≤ g k) → False

theorem criticalExcluded_of_core (hcore : CoreContra) : CriticalExcluded := by
  classical
  intro d M₀ M₁ a hF hD ⟨j₀, hj₀, hobs, hdiag⟩
  have hF' := hF
  obtain ⟨h0, h1, u0, u1, hdg, h00, hpos, ha0, hapos⟩ := hF'
  have hd1 : ∀ j, ObsW M₀ M₁ j → M₀ j j ≤ 1 := by
    intro j hj
    by_contra hlt
    exact caseA hF hD ⟨j, obs_of_obsW hj, lt_of_not_ge hlt⟩
  obtain ⟨ρ, ρ₁, H⟩ := hyp_trim hF hd1
  set N₀ := trim M₀ M₁ M₀
  set N₁ := trim M₀ M₁ M₁
  set A := avgM N₀ N₁ with hAdef
  have hA : ∀ j, A j j = if ObsW M₀ M₁ j then M₀ j j else 0 := by
    intro j
    simp only [A, N₀, N₁, avgM, Matrix.smul_apply, Matrix.add_apply, trim, and_self, smul_eq_mul]
    split_ifs
    · rw [hdg j]; ring
    · ring
  have hA00 : A 0 0 = 1 := by rw [hA 0, if_pos obsW_zero, h00]
  have hAd1 : ∀ j, A j j ≤ 1 := by
    intro j; rw [hA j]; split_ifs with h
    · exact hd1 j h
    · norm_num
  obtain ⟨q, lam, hlam0, hlim, hqpos, hq1, hqc⟩ := row_common A H.Ann H.Aut hA00 hAd1
  have hobsW := obsW_of_obs hobs
  have hq : 1 ≤ q := by
    refine hq1 ⟨j₀, hj₀, by rw [hA j₀, if_pos hobsW, hdiag], fun hall => ?_⟩
    obtain ⟨w, hw⟩ := hobsW
    rw [← wprod_trim_row h0 h1] at hw
    have hge := Collatz.L5354.Ex_ge_word Collatz.L5354.unif_nonneg
      (fun x => wprod N₀ N₁ x 0 j₀) (fun x => wprod_nonneg H.h0 H.h1 x 0 j₀) w
    rw [Ex_wprod] at hge
    have hprod : 0 < (w.map Collatz.L5354.unif).prod :=
      List.prod_pos fun x hx => by
        obtain ⟨b, -, rfl⟩ := List.mem_map.1 hx; simp [Collatz.L5354.unif]
    have := mul_pos hprod hw
    rw [hall] at hge
    linarith
  obtain ⟨i, hi0, hii, hlami⟩ := hqpos hq
  have hobsi : ObsW M₀ M₁ i := by
    by_contra h
    rw [hA i, if_neg h] at hii
    norm_num at hii
  exact hcore d N₀ N₁ ρ ρ₁ H hA00 q lam hq hlam0 hlim hqc i hii hlami a
    (fun j => by
      by_cases hj : j = 0
      · subst hj; exact ha0
      · exact (hapos j hj).le) (hapos i hi0) (potential M₀ M₁ a)
    (fun k hk => potential_eq_trim h0 h1 k hk) hD

end Collatz.L5356

namespace Collatz.L5356

open Finset Filter Topology Matrix

/-! ## The leading functional -/

section Phi

open Collatz.L5354 (Ex unif Ex_sum)

variable {n : ℕ} {M₀ M₁ : Matrix (Fin (n + 1)) (Fin (n + 1)) ℝ}

/-- The leading functional `φ(u) = Σ_j λ_j u_j`. -/
def phiL (lam u : Fin (n + 1) → ℝ) : ℝ := ∑ j, lam j * u j

variable (q : ℕ) (lam : Fin (n + 1) → ℝ)
  (hlim : ∀ j, Tendsto (fun N : ℕ => (avgM M₀ M₁ ^ N) 0 j / ((N : ℝ) + 1) ^ q) atTop
    (𝓝 (lam j)))
include hlim

/-- The limit row is a left fixed vector of `A`. -/
theorem lam_invariant (k : Fin (n + 1)) : ∑ j, lam j * avgM M₀ M₁ j k = lam k := by
  set A := avgM M₀ M₁
  have h1 : Tendsto (fun N : ℕ => ∑ j, (A ^ N) 0 j / ((N : ℝ) + 1) ^ q * A j k) atTop
      (𝓝 (∑ j, lam j * A j k)) :=
    tendsto_finset_sum _ fun j _ => (hlim j).mul_const _
  have hr : Tendsto (fun N : ℕ => (((N : ℝ) + 2) / ((N : ℝ) + 1)) ^ q) atTop (𝓝 1) := by
    have h0 : Tendsto (fun N : ℕ => 1 + 1 / ((N : ℝ) + 1)) atTop (𝓝 (1 + 0)) :=
      tendsto_const_nhds.add tendsto_one_div_add_atTop_nhds_zero_nat
    rw [add_zero] at h0
    have := h0.pow q
    rw [one_pow] at this
    refine this.congr fun N => ?_
    congr 1
    have : (0 : ℝ) < (N : ℝ) + 1 := by positivity
    field_simp; ring
  have hs : Tendsto (fun N : ℕ => (A ^ (N + 1)) 0 k / ((((N + 1 : ℕ) : ℝ)) + 1) ^ q) atTop
      (𝓝 (lam k)) :=
    (tendsto_add_atTop_iff_nat 1).2 (hlim k)
  have h2 := hs.mul hr
  rw [mul_one] at h2
  refine tendsto_nhds_unique h1 (h2.congr fun N => ?_)
  have hp1 : (0 : ℝ) < (N : ℝ) + 1 := by positivity
  have hp2 : (0 : ℝ) < (N : ℝ) + 2 := by positivity
  calc (A ^ (N + 1)) 0 k / ((((N + 1 : ℕ) : ℝ)) + 1) ^ q * (((N : ℝ) + 2) / ((N : ℝ) + 1)) ^ q
      = (A ^ (N + 1)) 0 k / ((N : ℝ) + 1) ^ q := by
        rw [div_pow]; push_cast
        rw [show (N : ℝ) + 1 + 1 = (N : ℝ) + 2 by ring]
        field_simp
    _ = _ := by
        rw [pow_succ, Matrix.mul_apply, Finset.sum_div]
        exact Finset.sum_congr rfl fun j _ => by ring

theorem phiL_mulVec (u : Fin (n + 1) → ℝ) : phiL lam (avgM M₀ M₁ *ᵥ u) = phiL lam u := by
  unfold phiL
  simp only [Matrix.mulVec, dotProduct, Finset.mul_sum]
  rw [Finset.sum_comm]
  refine Finset.sum_congr rfl fun k _ => ?_
  rw [← lam_invariant q lam hlim k, Finset.sum_mul]
  exact Finset.sum_congr rfl fun j _ => by ring

theorem phiL_pow (W : ℕ) (u : Fin (n + 1) → ℝ) :
    phiL lam ((avgM M₀ M₁ ^ W) *ᵥ u) = phiL lam u := by
  induction W with
  | zero => simp
  | succ W ih => rw [pow_succ', ← Matrix.mulVec_mulVec, phiL_mulVec q lam hlim, ih]

theorem Ex_phiL (W : ℕ) (u : Fin (n + 1) → ℝ) :
    Ex unif W (fun x => phiL lam (wprod M₀ M₁ x *ᵥ u)) = phiL lam u := by
  rw [← phiL_pow q lam hlim W u]
  unfold phiL
  simp only [Matrix.mulVec, dotProduct]
  rw [Ex_sum]
  refine Finset.sum_congr rfl fun j _ => ?_
  rw [Collatz.L5354.Ex_const_mul, Ex_sum]
  congr 1
  refine Finset.sum_congr rfl fun k _ => ?_
  rw [Collatz.L5354.Ex_mul_const, Ex_wprod]

/-- Some extension by `W` letters does not increase `φ`. -/
theorem exists_ext_le (W : ℕ) (u : Fin (n + 1) → ℝ) :
    ∃ x : List Bool, x.length = W ∧ phiL lam (wprod M₀ M₁ x *ᵥ u) ≤ phiL lam u := by
  obtain ⟨x, hx, hle⟩ := exists_le_Ex W (fun x => phiL lam (wprod M₀ M₁ x *ᵥ u))
  exact ⟨x, hx, hle.trans (le_of_eq (Ex_phiL q lam hlim W u))⟩

end Phi

/-! ## States of numerals -/

section States

variable {n : ℕ} (M₀ M₁ : Matrix (Fin (n + 1)) (Fin (n + 1)) ℝ) (a : Fin (n + 1) → ℝ)

/-- The state vector of a numeral: its binary tail read from `a`. -/
def st (k : ℕ) : Fin (n + 1) → ℝ := wprod M₀ M₁ (L5342.binTail k) *ᵥ a

variable {M₀ M₁ a}

theorem st_shift (P k L : ℕ) (hP : 1 ≤ P) (hL : L < 2 ^ k) :
    st M₀ M₁ a (P * 2 ^ k + L) = wprod M₀ M₁ (L5342.toBits k L) *ᵥ st M₀ M₁ a P := by
  unfold st
  rw [L5342.binTail_shift_add hP hL, wprod_append, Matrix.mulVec_mulVec]

theorem st_nonneg (h0 : ∀ i j, 0 ≤ M₀ i j) (h1 : ∀ i j, 0 ≤ M₁ i j) (ha : ∀ j, 0 ≤ a j)
    (k : ℕ) (j : Fin (n + 1)) : 0 ≤ st M₀ M₁ a k j := by
  simp only [st, Matrix.mulVec, dotProduct]
  exact Finset.sum_nonneg fun i _ => mul_nonneg (wprod_nonneg h0 h1 _ _ _) (ha i)

theorem st_crit_ge (h0 : ∀ i j, 0 ≤ M₀ i j) (h1 : ∀ i j, 0 ≤ M₁ i j)
    (u0 : ∀ i j, j < i → M₀ i j = 0) (u1 : ∀ i j, j < i → M₁ i j = 0)
    (hdg : ∀ i, M₀ i i = M₁ i i) (ha : ∀ j, 0 ≤ a j) (i : Fin (n + 1))
    (hi : avgM M₀ M₁ i i = 1) (k : ℕ) : a i ≤ st M₀ M₁ a k i := by
  have hd : wprod M₀ M₁ (L5342.binTail k) i i = 1 := by rw [wprod_diag u0 u1 hdg, hi, one_pow]
  set Wk := wprod M₀ M₁ (L5342.binTail k)
  calc a i = Wk i i * a i := by rw [hd, one_mul]
    _ ≤ ∑ j, Wk i j * a j := Finset.single_le_sum (f := fun j => Wk i j * a j)
          (fun j _ => mul_nonneg (wprod_nonneg h0 h1 _ _ _) (ha j)) (Finset.mem_univ i)
    _ = st M₀ M₁ a k i := rfl

end States

/-! ## The minimal leading coefficient -/

theorem exists_Hstar (f : ℕ → ℝ) (c₀ : ℝ) (hc₀ : 0 < c₀) (hf : ∀ k, 1 ≤ k → c₀ ≤ f k) :
    ∃ Hs : ℝ, 0 < Hs ∧ (∀ k, 1 ≤ k → Hs ≤ f k) ∧
      ∀ ε : ℝ, 0 < ε → ∃ k, 1 ≤ k ∧ f k < Hs + ε := by
  set S := Set.range (fun k : ℕ => f (k + 1))
  have hne : S.Nonempty := ⟨f 1, 0, rfl⟩
  have hbdd : BddBelow S := ⟨c₀, by rintro _ ⟨k, rfl⟩; exact hf _ (by omega)⟩
  refine ⟨sInf S, lt_of_lt_of_le hc₀ (le_csInf hne (by rintro _ ⟨k, rfl⟩; exact hf _ (by omega))),
    fun k hk => ?_, fun ε hε => ?_⟩
  · obtain ⟨k', rfl⟩ : ∃ k', k = k' + 1 := ⟨k - 1, by omega⟩
    exact csInf_le hbdd ⟨k', rfl⟩
  · obtain ⟨_, ⟨k, rfl⟩, hk⟩ := exists_lt_of_csInf_lt hne (lt_add_of_pos_right (sInf S) hε)
    exact ⟨k + 1, by omega, hk⟩

/-! ## The assembly with the leading functional -/

section AssemblyPhi

variable {n : ℕ} {M₀ M₁ : Matrix (Fin (n + 1)) (Fin (n + 1)) ℝ} {ρ ρ₁ : ℝ}
  (H : Hyp M₀ M₁ ρ ρ₁)
include H

theorem Hyp.assembly_phi (h00 : avgM M₀ M₁ 0 0 = 1) (q : ℕ)
    (hq : ∀ j c, Ch (avgM M₀ M₁) 0 j c → c ≤ q + 1) (lam : Fin (n + 1) → ℝ)
    (hlim : ∀ j, Tendsto (fun N : ℕ => (avgM M₀ M₁ ^ N) 0 j / ((N : ℝ) + 1) ^ q) atTop
      (𝓝 (lam j))) :
    ∃ C, 0 ≤ C ∧ ∀ ε₁ : ℝ, 0 < ε₁ → ∃ N₁ : ℕ, ∀ (W L0 : ℕ) (η θ : ℝ) (x : List Bool)
      (cs : List (List Bool)) (v : Fin (n + 1) → ℝ), x.length = W → 1 ≤ L0 → 0 ≤ η → 0 ≤ θ →
      (∀ c ∈ cs, L0 ≤ c.length ∧ W ≤ c.length ∧ (c.length : ℝ) ≤ θ * cs.flatten.length) →
      (∀ c ∈ cs, Good M₀ M₁ W η c) → (∀ i, 0 ≤ v i) → N₁ ≤ cs.flatten.length →
      |(wprod M₀ M₁ (x ++ cs.flatten) *ᵥ v) 0 -
          phiL lam (wprod M₀ M₁ x *ᵥ v) * ((cs.flatten.length : ℝ) + 1) ^ q| ≤
        (ε₁ * ∑ i, (wprod M₀ M₁ x *ᵥ v) i +
          C * (ρ₁ ^ W + 1 / L0 + W / L0 + θ + η) * ∑ i, v i) *
            ((cs.flatten.length : ℝ) + 1) ^ q := by
  obtain ⟨C, hC0, hC⟩ := H.assembly h00 q hq
  refine ⟨C, hC0, fun ε₁ hε₁ => ?_⟩
  obtain ⟨N₁, hN₁⟩ := H.phi_unif q lam hlim ε₁ hε₁
  refine ⟨N₁, fun W L0 η θ x cs v hx hL0 hη hθ hcell hgood hv hN => ?_⟩
  have h1 := hC W L0 η θ x cs v hx hL0 hη hθ hcell (fun c hc => hgood c hc) hv
  have hu : ∀ i, 0 ≤ (wprod M₀ M₁ x *ᵥ v) i :=
    H.mulVec_nonneg _ (wprod_nonneg H.h0 H.h1 x) v hv
  have h2 := hN₁ _ hN _ hu
  rw [← Matrix.mulVec_mulVec] at h1
  have e : phiL lam (wprod M₀ M₁ x *ᵥ v) = ∑ j, lam j * (wprod M₀ M₁ x *ᵥ v) j := rfl
  rw [e]
  have := abs_sub_le ((wprod M₀ M₁ (x ++ cs.flatten) *ᵥ v) 0)
    (((avgM M₀ M₁ ^ cs.flatten.length) *ᵥ (wprod M₀ M₁ x *ᵥ v)) 0)
    ((∑ j, lam j * (wprod M₀ M₁ x *ᵥ v) j) * ((cs.flatten.length : ℝ) + 1) ^ q)
  nlinarith

end AssemblyPhi

end Collatz.L5356

namespace Collatz.L5356

open Finset Filter Topology Matrix

/-! ## Counting the free words -/

section Counting

/-- A window of the `b`-digit words is uniform. -/
theorem sum_window_ind (P : List Bool → Prop) [DecidablePred P] (o L b : ℕ) (h : o + L ≤ b) :
    ∑ r ∈ range (2 ^ b), (if P (L5342.window (L5342.toBits b r) o L) then (1 : ℝ) else 0) =
      2 ^ b * L5342.wavg (fun c => if P c then 1 else 0) L := by
  rw [← L5342.sum_wordsLen_bval b (fun r => if P (L5342.window (L5342.toBits b r) o L) then
    (1 : ℝ) else 0)]
  have e : ∀ v ∈ L5342.wordsLen b, (if P (L5342.window (L5342.toBits b (L5342.bval v)) o L) then
      (1 : ℝ) else 0) = if P (L5342.window v o L) then 1 else 0 := by
    intro v hv
    rw [← L5342.length_of_mem_wordsLen hv, L5342.toBits_bval]
  rw [Finset.sum_congr rfl e, L5342.sum_window_wordsLen (fun c => if P c then (1 : ℝ) else 0) h,
    L5342.wavg]
  have : (2 : ℝ) ^ b = 2 ^ (b - L) * 2 ^ L := by rw [← pow_add]; congr 1; omega
  rw [this]; field_simp

/-- The affine block `κ + Q U` with `Q` odd is exactly uniform. -/
theorem sum_affine_ind (P : ℕ → Prop) [DecidablePred P] (Q κ F : ℕ) (hQ : Q % 2 = 1) :
    ∑ U ∈ range (2 ^ F), (if P ((κ + Q * U) % 2 ^ F) then (1 : ℝ) else 0) =
      ∑ r ∈ range (2 ^ F), (if P r then (1 : ℝ) else 0) := by
  rw [Finset.sum_boole, Finset.sum_boole]
  have := L5342.affine_perm_card Q κ F hQ P
  simp only [add_comm κ] at this ⊢
  exact_mod_cast this

/-- One fiber of `V ↦ ⌊(A + Q V)/2^F⌋ mod 2^b` is small. -/
theorem fiber_card_le (A Q F b r : ℕ) (hQ : 0 < Q) :
    ((range (2 ^ F)).filter fun V => (A + Q * V) / 2 ^ F % 2 ^ b = r).card ≤
      (Q / 2 ^ b + 2) * (2 ^ F / Q + 1) := by
  set S := (range (2 ^ F)).filter fun V => (A + Q * V) / 2 ^ F % 2 ^ b = r
  set z₀ := A / 2 ^ F / 2 ^ b
  set f : ℕ → ℕ × ℕ := fun V => ((A + Q * V) / 2 ^ F / 2 ^ b, (A + Q * V) % 2 ^ F / Q)
  have hF : 0 < 2 ^ F := by positivity
  have hb : 0 < 2 ^ b := by positivity
  have hmaps : ∀ V ∈ S, f V ∈ (Finset.Icc z₀ (z₀ + Q / 2 ^ b + 1)) ×ˢ range (2 ^ F / Q + 1) := by
    intro V hV
    have hV' := mem_range.1 (mem_filter.1 hV).1
    simp only [f, Finset.mem_product, Finset.mem_Icc, mem_range]
    refine ⟨⟨Nat.div_le_div_right (Nat.div_le_div_right (by omega)), ?_⟩, ?_⟩
    · -- the quotient grows by at most `Q`
      have h1 : (A + Q * V) / 2 ^ F ≤ A / 2 ^ F + Q := by
        rw [Nat.div_le_iff_le_mul_add_pred hF]
        have h2 := Nat.lt_div_mul_add (a := A) hF
        have h3 : Q * V ≤ Q * (2 ^ F - 1) := Nat.mul_le_mul_left _ (by omega)
        have h4 : Q * (2 ^ F - 1) + Q = Q * 2 ^ F := by
          rw [← Nat.mul_succ]; congr 1; omega
        nlinarith
      have h5 : (A / 2 ^ F + Q) / 2 ^ b ≤ A / 2 ^ F / 2 ^ b + Q / 2 ^ b + 1 := by
        have h6 : (A / 2 ^ F + Q) / 2 ^ b = A / 2 ^ F / 2 ^ b + Q / 2 ^ b +
            (if 2 ^ b ≤ A / 2 ^ F % 2 ^ b + Q % 2 ^ b then 1 else 0) := Nat.add_div hb
        split_ifs at h6 <;> omega
      exact (Nat.div_le_div_right h1).trans h5
    · rw [Nat.lt_succ_iff]
      exact Nat.div_le_div_right (Nat.mod_lt _ hF).le
  have hinj : Set.InjOn f S := by
    intro V₁ hV₁ V₂ hV₂ he
    simp only [Finset.coe_filter, Set.mem_setOf_eq, S] at hV₁ hV₂
    simp only [f, Prod.mk.injEq] at he
    obtain ⟨he1, he2⟩ := he
    have hz : (A + Q * V₁) / 2 ^ F = (A + Q * V₂) / 2 ^ F := by
      have a1 := Nat.div_add_mod ((A + Q * V₁) / 2 ^ F) (2 ^ b)
      have a2 := Nat.div_add_mod ((A + Q * V₂) / 2 ^ F) (2 ^ b)
      rw [hV₁.2, he1] at a1
      rw [hV₂.2] at a2
      omega
    have b1 := Nat.div_add_mod (A + Q * V₁) (2 ^ F)
    have b2 := Nat.div_add_mod (A + Q * V₂) (2 ^ F)
    have c1 := Nat.div_add_mod ((A + Q * V₁) % 2 ^ F) Q
    have c2 := Nat.div_add_mod ((A + Q * V₂) % 2 ^ F) Q
    have d1 := Nat.mod_lt ((A + Q * V₁) % 2 ^ F) hQ
    have d2 := Nat.mod_lt ((A + Q * V₂) % 2 ^ F) hQ
    rw [hz] at b1
    rw [he2] at c1
    by_contra hne
    have key : Q * V₁ + Q ≤ Q * V₂ ∨ Q * V₂ + Q ≤ Q * V₁ := by
      rcases Nat.lt_or_gt_of_ne hne with h | h
      · left; rw [← Nat.mul_succ]; exact Nat.mul_le_mul_left _ h
      · right; rw [← Nat.mul_succ]; exact Nat.mul_le_mul_left _ h
    generalize (A + Q * V₁) % 2 ^ F % Q = e₁ at c1 d1
    generalize (A + Q * V₂) % 2 ^ F % Q = e₂ at c2 d2
    generalize Q * ((A + Q * V₂) % 2 ^ F / Q) = Y at c1 c2
    generalize 2 ^ F * ((A + Q * V₂) / 2 ^ F) = X at b1 b2
    generalize (A + Q * V₁) % 2 ^ F = ρ₁ at b1 c1
    generalize (A + Q * V₂) % 2 ^ F = ρ₂ at b2 c2
    generalize Q * V₁ = y₁ at b1 key
    generalize Q * V₂ = y₂ at b2 key
    omega
  calc S.card ≤ ((Finset.Icc z₀ (z₀ + Q / 2 ^ b + 1)) ×ˢ range (2 ^ F / Q + 1)).card :=
        Finset.card_le_card_of_injOn f hmaps hinj
    _ = _ := by
        rw [Finset.card_product, Nat.card_Icc, card_range,
          show z₀ + Q / 2 ^ b + 1 + 1 - z₀ = Q / 2 ^ b + 2 by
            rw [show z₀ + Q / 2 ^ b + 1 + 1 = z₀ + (Q / 2 ^ b + 2) by ring,
              Nat.add_sub_cancel_left]]

/-- The digits of `⌊(A + Q V)/2^F⌋` below `2^b ≤ Q` are nearly uniform: the
probability of any set of residues is at most six times its uniform share. -/
theorem sum_div_mod_ind (P : ℕ → Prop) [DecidablePred P] (A Q F b : ℕ) (hbQ : 2 ^ b ≤ Q)
    (hQF : Q ≤ 2 ^ F) :
    ∑ V ∈ range (2 ^ F), (if P ((A + Q * V) / 2 ^ F % 2 ^ b) then (1 : ℝ) else 0) ≤
      6 * 2 ^ F / 2 ^ b * ∑ r ∈ range (2 ^ b), (if P r then (1 : ℝ) else 0) := by
  have hQ : 0 < Q := lt_of_lt_of_le (by positivity) hbQ
  have hfib : ∀ V ∈ range (2 ^ F), (if P ((A + Q * V) / 2 ^ F % 2 ^ b) then (1 : ℝ) else 0) =
      ∑ r ∈ range (2 ^ b), (if P r then (1 : ℝ) else 0) *
        (if (A + Q * V) / 2 ^ F % 2 ^ b = r then 1 else 0) := by
    intro V _
    rw [Finset.sum_eq_single ((A + Q * V) / 2 ^ F % 2 ^ b)]
    · simp
    · intro r _ hr; rw [if_neg (Ne.symm hr), mul_zero]
    · intro h; exact absurd (mem_range.2 (Nat.mod_lt _ (by positivity))) h
  rw [Finset.sum_congr rfl hfib, Finset.sum_comm, Finset.mul_sum]
  refine Finset.sum_le_sum fun r _ => ?_
  rw [← Finset.mul_sum]
  have hcard : ∑ V ∈ range (2 ^ F), (if (A + Q * V) / 2 ^ F % 2 ^ b = r then (1 : ℝ) else 0) ≤
      6 * 2 ^ F / 2 ^ b := by
    rw [Finset.sum_boole]
    have h1 := fiber_card_le A Q F b r hQ
    have hQr : (0 : ℝ) < Q := by exact_mod_cast hQ
    have hbr : (2 : ℝ) ^ b ≤ Q := by exact_mod_cast hbQ
    have hFr : (Q : ℝ) ≤ 2 ^ F := by exact_mod_cast hQF
    have e1 : ((Q / 2 ^ b : ℕ) : ℝ) ≤ (Q : ℝ) / 2 ^ b := by
      have := Nat.cast_div_le (α := ℝ) (m := Q) (n := 2 ^ b); push_cast at this; exact this
    have e2 : ((2 ^ F / Q : ℕ) : ℝ) ≤ (2 : ℝ) ^ F / Q := by
      have := Nat.cast_div_le (α := ℝ) (m := 2 ^ F) (n := Q); push_cast at this; exact this
    have hx : 1 ≤ (Q : ℝ) / 2 ^ b := by rw [le_div_iff₀ (by positivity)]; linarith
    have hy : 1 ≤ (2 : ℝ) ^ F / Q := by rw [le_div_iff₀ hQr]; linarith
    have hxy : (Q : ℝ) / 2 ^ b * ((2 : ℝ) ^ F / Q) = 2 ^ F / 2 ^ b := by field_simp
    have h1' : ((((range (2 ^ F)).filter fun V => (A + Q * V) / 2 ^ F % 2 ^ b = r).card : ℕ) : ℝ) ≤
        (((Q / 2 ^ b + 2) * (2 ^ F / Q + 1) : ℕ) : ℝ) := by exact_mod_cast h1
    refine h1'.trans ?_
    push_cast
    have e1' : (0 : ℝ) ≤ ((Q / 2 ^ b : ℕ) : ℝ) := by positivity
    have e2' : (0 : ℝ) ≤ ((2 ^ F / Q : ℕ) : ℝ) := by positivity
    calc (((Q / 2 ^ b : ℕ) : ℝ) + 2) * (((2 ^ F / Q : ℕ) : ℝ) + 1) ≤
          ((Q : ℝ) / 2 ^ b + 2) * ((2 : ℝ) ^ F / Q + 1) := by gcongr
      _ ≤ (3 * ((Q : ℝ) / 2 ^ b)) * (2 * ((2 : ℝ) ^ F / Q)) := by gcongr <;> linarith
      _ = 6 * 2 ^ F / 2 ^ b := by
          rw [show (3 * ((Q : ℝ) / 2 ^ b)) * (2 * ((2 : ℝ) ^ F / Q)) =
            6 * ((Q : ℝ) / 2 ^ b * ((2 : ℝ) ^ F / Q)) by ring, hxy]; ring
  calc (if P r then (1 : ℝ) else 0) * _ ≤ (if P r then (1 : ℝ) else 0) * (6 * 2 ^ F / 2 ^ b) :=
        mul_le_mul_of_nonneg_left hcard (by split_ifs <;> norm_num)
    _ = 6 * 2 ^ F / 2 ^ b * (if P r then 1 else 0) := by ring

theorem window_drop_eq (w : List Bool) (o : ℕ) :
    w.drop o = L5342.window w o (w.length - o) := by
  simp [L5342.window]

open Classical in
/-- The free block `U` of the actual pair: some `U` makes every cell of the
source's uniform block and of the image's two blocks good. -/
theorem exists_good_U (Gs Gi : List Bool → Prop) (Bs Bi : ℝ) (K Lc J H' Ji Q κ : ℕ)
    (hLc : 1 ≤ Lc) (hK : K = 2 * J * Lc) (hQ : Q % 2 = 1) (hQ1 : 2 ^ H' ≤ Q) (hQ2 : Q ≤ 2 ^ K)
    (hJi1 : 1 ≤ Ji) (hJi : Ji * Lc ≤ H') (hJiJ : Ji ≤ 2 * J)
    (hBs : ∀ L, Lc ≤ L → L5342.wavg (fun c => if Gs c then 0 else 1) L ≤ Bs / Lc)
    (hBi : ∀ L, Lc ≤ L → L5342.wavg (fun c => if Gi c then 0 else 1) L ≤ Bi / Lc)
    (hsmall : 2 * J * Bs + 14 * J * Bi < Lc) :
    ∃ U, U < 2 ^ K ∧ (∀ j < 2 * J, Gs (L5342.window (L5342.toBits K U) (j * Lc) Lc)) ∧
      (∀ c ∈ L5342.pieces Lc (Ji - 1) (L5342.toBits H' ((κ + Q * U) / 2 ^ K)), Gi c) ∧
      (∀ j < 2 * J, Gi (L5342.window (L5342.toBits K (κ + Q * U)) (j * Lc) Lc)) := by
  have hLcr : (0 : ℝ) < Lc := by exact_mod_cast hLc
  set len : ℕ → ℕ := fun j => if j + 1 < Ji then Lc else H' - j * Lc with hlen
  have hlenLc : ∀ j < Ji, Lc ≤ len j ∧ j * Lc + len j ≤ H' := by
    intro j hj
    simp only [hlen]
    split_ifs with h
    · refine ⟨le_rfl, ?_⟩
      have : (j + 1) * Lc ≤ Ji * Lc := Nat.mul_le_mul_right _ (by omega)
      rw [Nat.succ_mul] at this; omega
    · have hj' : j = Ji - 1 := by omega
      have : (j + 1) * Lc ≤ Ji * Lc := Nat.mul_le_mul_right _ (by omega)
      rw [Nat.succ_mul] at this; omega
  -- the events
  set E1 : ℕ → ℕ → Prop := fun j U => ¬ Gs (L5342.window (L5342.toBits K U) (j * Lc) Lc)
  set E2 : ℕ → ℕ → Prop := fun j U =>
    ¬ Gi (L5342.window (L5342.toBits H' ((κ + Q * U) / 2 ^ K)) (j * Lc) (len j))
  set E3 : ℕ → ℕ → Prop := fun j U =>
    ¬ Gi (L5342.window (L5342.toBits K (κ + Q * U)) (j * Lc) Lc)
  set bad : ℕ → Prop := fun U => (∃ j < 2 * J, E1 j U) ∨ (∃ j < Ji, E2 j U) ∨ (∃ j < 2 * J, E3 j U)
  have hpieces : ∀ U, (∀ j < Ji, ¬ E2 j U) →
      ∀ c ∈ L5342.pieces Lc (Ji - 1) (L5342.toBits H' ((κ + Q * U) / 2 ^ K)), Gi c := by
    intro U hU c hc
    rcases L5342.mem_pieces hc with ⟨j, hj, rfl⟩ | rfl
    · have := hU j (by omega)
      simp only [E2, not_not] at this
      rwa [show len j = Lc by simp only [hlen]; rw [if_pos (by omega)]] at this
    · have := hU (Ji - 1) (by omega)
      simp only [E2, not_not] at this
      rw [window_drop_eq, L5342.toBits_length]
      rwa [show len (Ji - 1) = H' - (Ji - 1) * Lc by simp only [hlen]; rw [if_neg (by omega)]]
        at this
  -- the bad mass
  have hind : ∀ U, (if bad U then (1 : ℝ) else 0) ≤
      ∑ j ∈ range (2 * J), (if E1 j U then (1 : ℝ) else 0) +
        ∑ j ∈ range Ji, (if E2 j U then (1 : ℝ) else 0) +
          ∑ j ∈ range (2 * J), (if E3 j U then (1 : ℝ) else 0) := by
    intro U
    have n1 : 0 ≤ ∑ j ∈ range (2 * J), (if E1 j U then (1 : ℝ) else 0) :=
      Finset.sum_nonneg fun j _ => by split_ifs <;> norm_num
    have n2 : 0 ≤ ∑ j ∈ range Ji, (if E2 j U then (1 : ℝ) else 0) :=
      Finset.sum_nonneg fun j _ => by split_ifs <;> norm_num
    have n3 : 0 ≤ ∑ j ∈ range (2 * J), (if E3 j U then (1 : ℝ) else 0) :=
      Finset.sum_nonneg fun j _ => by split_ifs <;> norm_num
    split_ifs with hb
    · rcases hb with ⟨j, hj, he⟩ | ⟨j, hj, he⟩ | ⟨j, hj, he⟩
      · have := Finset.single_le_sum (f := fun j => if E1 j U then (1 : ℝ) else 0)
          (fun j _ => by split_ifs <;> norm_num) (mem_range.2 hj)
        simp only [he, if_true] at this
        linarith
      · have := Finset.single_le_sum (f := fun j => if E2 j U then (1 : ℝ) else 0)
          (fun j _ => by split_ifs <;> norm_num) (mem_range.2 hj)
        simp only [he, if_true] at this
        linarith
      · have := Finset.single_le_sum (f := fun j => if E3 j U then (1 : ℝ) else 0)
          (fun j _ => by split_ifs <;> norm_num) (mem_range.2 hj)
        simp only [he, if_true] at this
        linarith
    · linarith
  have hK2 : (0 : ℝ) < 2 ^ K := by positivity
  have hc1 : ∀ j ∈ range (2 * J), ∑ U ∈ range (2 ^ K), (if E1 j U then (1 : ℝ) else 0) ≤
      2 ^ K * (Bs / Lc) := by
    intro j hj
    have hj' := mem_range.1 hj
    have hle : j * Lc + Lc ≤ K := by
      rw [hK]; have : (j + 1) * Lc ≤ 2 * J * Lc := Nat.mul_le_mul_right _ (by omega)
      rw [Nat.succ_mul] at this; exact this
    have := sum_window_ind (fun c => ¬ Gs c) (j * Lc) Lc K hle
    simp only [E1]
    rw [this]
    refine mul_le_mul_of_nonneg_left ?_ hK2.le
    refine le_trans (le_of_eq ?_) (hBs Lc le_rfl)
    unfold L5342.wavg
    congr 1
    exact Finset.sum_congr rfl fun c _ => by by_cases h : Gs c <;> simp [h]
  have hc3 : ∀ j ∈ range (2 * J), ∑ U ∈ range (2 ^ K), (if E3 j U then (1 : ℝ) else 0) ≤
      2 ^ K * (Bi / Lc) := by
    intro j hj
    have hj' := mem_range.1 hj
    have hle : j * Lc + Lc ≤ K := by
      rw [hK]; have : (j + 1) * Lc ≤ 2 * J * Lc := Nat.mul_le_mul_right _ (by omega)
      rw [Nat.succ_mul] at this; exact this
    have e : ∀ U, E3 j U ↔ ¬ Gi (L5342.window (L5342.toBits K ((κ + Q * U) % 2 ^ K)) (j * Lc) Lc) := by
      intro U; simp only [E3, L5342.toBits_mod]
    simp_rw [e]
    rw [sum_affine_ind (fun r => ¬ Gi (L5342.window (L5342.toBits K r) (j * Lc) Lc)) Q κ K hQ,
      sum_window_ind (fun c => ¬ Gi c) (j * Lc) Lc K hle]
    refine mul_le_mul_of_nonneg_left ?_ hK2.le
    refine le_trans (le_of_eq ?_) (hBi Lc le_rfl)
    unfold L5342.wavg
    congr 1
    exact Finset.sum_congr rfl fun c _ => by by_cases h : Gi c <;> simp [h]
  have hc2 : ∀ j ∈ range Ji, ∑ U ∈ range (2 ^ K), (if E2 j U then (1 : ℝ) else 0) ≤
      6 * 2 ^ K * (Bi / Lc) := by
    intro j hj
    have hj' := mem_range.1 hj
    obtain ⟨hl1, hl2⟩ := hlenLc j hj'
    have e : ∀ U, E2 j U ↔ ¬ Gi (L5342.window (L5342.toBits H' ((κ + Q * U) / 2 ^ K % 2 ^ H'))
        (j * Lc) (len j)) := by
      intro U; simp only [E2, L5342.toBits_mod]
    simp_rw [e]
    refine (sum_div_mod_ind (fun r => ¬ Gi (L5342.window (L5342.toBits H' r) (j * Lc) (len j)))
      κ Q K H' hQ1 hQ2).trans ?_
    rw [sum_window_ind (fun c => ¬ Gi c) (j * Lc) (len j) H' hl2]
    have hw : L5342.wavg (fun c => if ¬ Gi c then (1 : ℝ) else 0) (len j) ≤ Bi / Lc := by
      refine le_trans (le_of_eq ?_) (hBi (len j) hl1)
      unfold L5342.wavg
      congr 1
      exact Finset.sum_congr rfl fun c _ => by by_cases h : Gi c <;> simp [h]
    have hH : (0 : ℝ) < 2 ^ H' := by positivity
    calc 6 * 2 ^ K / 2 ^ H' * (2 ^ H' * L5342.wavg (fun c => if ¬ Gi c then (1 : ℝ) else 0)
          (len j)) = 6 * 2 ^ K * L5342.wavg (fun c => if ¬ Gi c then (1 : ℝ) else 0) (len j) := by
          field_simp
      _ ≤ _ := by gcongr
  have htot : ∑ U ∈ range (2 ^ K), (if bad U then (1 : ℝ) else 0) < 2 ^ K := by
    refine (Finset.sum_le_sum fun U _ => hind U).trans_lt ?_
    rw [Finset.sum_add_distrib, Finset.sum_add_distrib, Finset.sum_comm,
      Finset.sum_comm (s := range (2 ^ K)) (t := range Ji),
      Finset.sum_comm (s := range (2 ^ K)) (t := range (2 * J))]
    have s1 := Finset.sum_le_sum hc1
    have s2 := Finset.sum_le_sum hc2
    have s3 := Finset.sum_le_sum hc3
    simp only [Finset.sum_const, card_range, nsmul_eq_mul] at s1 s2 s3
    have hJi' : (Ji : ℝ) ≤ 2 * J := by exact_mod_cast hJiJ
    have hBs0 : 0 ≤ Bs / Lc := le_trans (by
      unfold L5342.wavg; exact div_nonneg (Finset.sum_nonneg fun c _ => by split_ifs <;> norm_num)
        (by positivity)) (hBs Lc le_rfl)
    have hBi0 : 0 ≤ Bi / Lc := le_trans (by
      unfold L5342.wavg; exact div_nonneg (Finset.sum_nonneg fun c _ => by split_ifs <;> norm_num)
        (by positivity)) (hBi Lc le_rfl)
    have key : ((2 * J : ℕ) : ℝ) * (2 ^ K * (Bs / Lc)) + (Ji : ℝ) * (6 * 2 ^ K * (Bi / Lc)) +
        ((2 * J : ℕ) : ℝ) * (2 ^ K * (Bi / Lc)) < 2 ^ K := by
      have h1 : (Ji : ℝ) * (6 * 2 ^ K * (Bi / Lc)) ≤ 2 * J * (6 * 2 ^ K * (Bi / Lc)) :=
        mul_le_mul_of_nonneg_right hJi' (by positivity)
      have h2 : ((2 * J : ℕ) : ℝ) * (2 ^ K * (Bs / Lc)) + 2 * J * (6 * 2 ^ K * (Bi / Lc)) +
          ((2 * J : ℕ) : ℝ) * (2 ^ K * (Bi / Lc)) = 2 ^ K * ((2 * J * Bs + 14 * J * Bi) / Lc) := by
        push_cast; field_simp; ring
      have h3 : (2 * J * Bs + 14 * J * Bi) / (Lc : ℝ) < 1 := by
        rw [div_lt_one hLcr]; exact_mod_cast hsmall
      have h4 : 2 ^ K * ((2 * J * Bs + 14 * J * Bi) / Lc) < (2 : ℝ) ^ K := by
        calc _ < (2 : ℝ) ^ K * 1 := mul_lt_mul_of_pos_left h3 hK2
          _ = _ := mul_one _
      linarith
    linarith
  by_contra hno
  push Not at hno
  have hall : ∀ U ∈ range (2 ^ K), (if bad U then (1 : ℝ) else 0) = 1 := by
    intro U hU
    rw [if_pos]
    by_contra hb
    simp only [bad, not_or, not_exists, not_and, E1, E2, E3, not_not] at hb
    obtain ⟨j, hj, hg⟩ := hno U (mem_range.1 hU) (fun j hj => hb.1 j hj)
      (hpieces U fun j hj => by simp only [E2, not_not]; exact hb.2.1 j hj)
    exact hg (hb.2.2 j hj)
  rw [Finset.sum_congr rfl hall, Finset.sum_const, card_range, nsmul_eq_mul, mul_one] at htot
  push_cast at htot
  exact lt_irrefl _ htot

end Counting

end Collatz.L5356

namespace Collatz.L5356

open Finset Filter Topology Matrix

/-! ## Biased parity words -/

section Sigma

theorem window_toBits (m R o ℓ : ℕ) (h : o + ℓ ≤ m) :
    L5342.window (L5342.toBits m R) o ℓ = L5342.toBits ℓ (R / 2 ^ (m - o - ℓ)) := by
  have e1 : L5342.toBits m R = L5342.toBits o (R / 2 ^ (m - o)) ++
      (L5342.toBits ℓ (R / 2 ^ (m - o - ℓ)) ++ L5342.toBits (m - o - ℓ) R) := by
    rw [← L5342.toBits_add, show ℓ + (m - o - ℓ) = m - o by omega, ← L5342.toBits_add,
      show o + (m - o) = m by omega]
  rw [e1, L5342.window, List.drop_left' (L5342.toBits_length _ _),
    List.take_left' (L5342.toBits_length _ _)]

/-- The second moment of the number of odd bits. -/
theorem sum_wt_count_sq (p : ℝ) : ∀ n, ∑ ξ ∈ L5342.wordsLen n, L5342.wt p ξ *
    ((ξ.count true : ℝ)) ^ 2 = p * (1 - p) * n + p ^ 2 * n ^ 2
  | 0 => by simp [L5342.wordsLen]
  | n + 1 => by
    rw [L5342.sum_wordsLen_add n 1]
    have h1 : ∀ u ∈ L5342.wordsLen n, ∑ v ∈ L5342.wordsLen 1, L5342.wt p (u ++ v) *
        (((u ++ v).count true : ℕ) : ℝ) ^ 2 =
        L5342.wt p u * (u.count true : ℝ) ^ 2 + 2 * p * (L5342.wt p u * (u.count true : ℝ)) +
          p * L5342.wt p u := by
      intro u _
      rw [L5342.wordsLen_one, Finset.sum_pair (by decide)]
      simp only [L5342.wt_append, List.count_append]
      simp [L5342.wt, L5342.bern]; ring
    rw [Finset.sum_congr rfl h1, Finset.sum_add_distrib, Finset.sum_add_distrib, sum_wt_count_sq p n,
      ← Finset.mul_sum, ← Finset.mul_sum, L5342.sum_wt_count, L5342.sum_wt]
    push_cast; ring

theorem chunk_mean' (p : ℝ) (ℓ j n : ℕ) (h : (j + 1) * ℓ ≤ n) (g : List Bool → ℝ)
    (hg0 : ∀ w, 0 ≤ g w) (hg1 : ∀ w, g w ≤ 1) :
    ∑ ξ ∈ L5342.wordsLen n, L5342.wt p ξ * g (L5342.toBits ℓ (L5342.resid ξ / 2 ^ (j * ℓ))) ≤
      L5342.wavg g ℓ + 2 * L5354.blockTV p [] ℓ ((j + 1) * ℓ) := by
  have := L5342.chunk_mean p [] ℓ j n h g 1 (fun w _ => by
    rw [abs_le]; constructor <;> linarith [hg0 w, hg1 w])
  simpa using this

theorem sum_late_le (s T₀ : ℕ) :
    ∑ k ∈ range s, (if s < T₀ + k then (1 : ℝ) else 0) ≤ T₀ := by
  rw [Finset.sum_boole]
  have : (range s).filter (fun k => s < T₀ + k) ⊆ Finset.Ico (s - T₀) s := by
    intro k hk
    simp only [mem_filter, mem_range] at hk
    simp only [Finset.mem_Ico]; omega
  have h2 := Finset.card_le_card this
  rw [Nat.card_Ico] at h2
  exact_mod_cast h2.trans (by omega)

/-- Chebyshev for the number of odd bits of a `15/16`-biased word. -/
theorem odd_tail (m : ℕ) (hm1 : 60 ≤ m) : ∑ σ ∈ L5342.wordsLen m, L5342.wt (15 / 16) σ *
    (if 8 * σ.count true < 7 * m then (1 : ℝ) else 0) ≤ 1 / 4 := by
  set p : ℝ := 15 / 16 with hp
  have hmr : (60 : ℝ) ≤ m := by exact_mod_cast hm1
  have hm0 : (0 : ℝ) < m := by linarith
  have hpt : ∀ σ ∈ L5342.wordsLen m, L5342.wt p σ *
      (if 8 * σ.count true < 7 * m then (1 : ℝ) else 0) ≤
        L5342.wt p σ * (((σ.count true : ℝ) - p * m) ^ 2 * (256 / (m : ℝ) ^ 2)) := by
    intro σ _
    have hw := L5342.wt_nonneg (p := p) (by norm_num) (by norm_num) σ
    refine mul_le_mul_of_nonneg_left ?_ hw
    split_ifs with h
    · have h' : (8 : ℝ) * σ.count true < 7 * m := by exact_mod_cast h
      have hgap : (m : ℝ) / 16 ≤ p * m - σ.count true := by rw [hp]; linarith
      have hsq : ((m : ℝ) / 16) ^ 2 ≤ ((σ.count true : ℝ) - p * m) ^ 2 := by
        have : (0 : ℝ) ≤ m / 16 := by positivity
        nlinarith
      calc (1 : ℝ) = ((m : ℝ) / 16) ^ 2 * (256 / (m : ℝ) ^ 2) := by field_simp; ring
        _ ≤ _ := by gcongr
    · positivity
  refine (Finset.sum_le_sum hpt).trans ?_
  have e : ∀ σ ∈ L5342.wordsLen m, L5342.wt p σ * (((σ.count true : ℝ) - p * m) ^ 2 *
      (256 / (m : ℝ) ^ 2)) = (256 / (m : ℝ) ^ 2) * (L5342.wt p σ * (σ.count true : ℝ) ^ 2 -
        2 * (p * m) * (L5342.wt p σ * (σ.count true : ℝ)) + (p * m) ^ 2 * L5342.wt p σ) := by
    intro σ _; ring
  rw [Finset.sum_congr rfl e, ← Finset.mul_sum, Finset.sum_add_distrib, Finset.sum_sub_distrib,
    sum_wt_count_sq, ← Finset.mul_sum, ← Finset.mul_sum, L5342.sum_wt_count, L5342.sum_wt]
  have e2 : (256 / (m : ℝ) ^ 2) * (p * (1 - p) * m + p ^ 2 * m ^ 2 - 2 * (p * m) * (p * m) +
      (p * m) ^ 2 * 1) = 15 / m := by
    rw [hp]; field_simp; ring
  rw [e2, div_le_div_iff₀ hm0 (by norm_num)]
  linarith

/-- Markov's inequality for weighted sums. -/
theorem markov_sum {ι : Type} (S : Finset ι) (w Y : ι → ℝ) (hw : ∀ i, 0 ≤ w i)
    (hY : ∀ i, 0 ≤ Y i) (T : ℝ) (hT : 0 < T) :
    ∑ i ∈ S, w i * (if T < Y i then (1 : ℝ) else 0) ≤ (∑ i ∈ S, w i * Y i) / T := by
  rw [Finset.sum_div]
  refine Finset.sum_le_sum fun i _ => ?_
  rw [mul_div_assoc]
  refine mul_le_mul_of_nonneg_left ?_ (hw i)
  split_ifs with h
  · rw [le_div_iff₀ hT]; linarith
  · exact div_nonneg (hY i) hT.le

/-- The `k`-th chunk of length `ℓ` of the `j`-th cell of length `Lc` of the
`m` digits of `R`. -/
def chunkW (m Lc ℓ R j k : ℕ) : List Bool :=
  L5342.window (L5342.toBits m R) (j * Lc + k * ℓ) ℓ

variable {n : ℕ} {M₀ M₁ : Matrix (Fin (n + 1)) (Fin (n + 1)) ℝ} {ρ ρ₁ : ℝ}

open Classical in
variable (M₀ M₁) in
/-- The number of bad chunks of a cell. -/
noncomputable def badCount (W : ℕ) (η' : ℝ) (m Lc ℓ s R j : ℕ) : ℝ :=
  ∑ k ∈ range s, if Good M₀ M₁ W η' (chunkW m Lc ℓ R j k) then (0 : ℝ) else 1

theorem badCount_nonneg (W : ℕ) (η' : ℝ) (m Lc ℓ s R j : ℕ) :
    0 ≤ badCount M₀ M₁ W η' m Lc ℓ s R j :=
  Finset.sum_nonneg fun k _ => by split_ifs <;> norm_num

variable (H : Hyp M₀ M₁ ρ ρ₁)
include H

open Classical in
/-- A cell with few bad chunks is good. -/
theorem Hyp.cell_good (Bb : ℝ) (hBb : ∀ l m, FO (avgM M₀ M₁) l m →
    (∀ x b, bridge M₀ M₁ l m x b ≤ Bb) ∧ ∀ W, winMean M₀ M₁ l m W ≤ Bb)
    (W ℓ s J j m R : ℕ) (hm : m = J * (s * ℓ)) (hj : j < J) (hWℓ : W ≤ ℓ) (hs1 : 1 ≤ s)
    (η' η κ : ℝ) (hη' : 0 ≤ η')
    (hineq : s * (η' * ℓ) + κ * s * (ℓ * Bb) + s * W * Bb ≤ η * (s * ℓ))
    (hY : badCount M₀ M₁ W η' m (s * ℓ) ℓ s R j ≤ κ * s) :
    Good M₀ M₁ W η (L5342.window (L5342.toBits m R) (j * (s * ℓ)) (s * ℓ)) := by
  have hjm : j * (s * ℓ) + s * ℓ ≤ m := by
    have : (j + 1) * (s * ℓ) ≤ J * (s * ℓ) := Nat.mul_le_mul_right _ (by omega)
    rw [Nat.succ_mul] at this; omega
  have hcl : (L5342.window (L5342.toBits m R) (j * (s * ℓ)) (s * ℓ)).length = s * ℓ :=
    L5342.window_length (by rw [L5342.toBits_length]; exact hjm)
  refine H.good_of_chunks Bb hBb W ℓ s hWℓ hs1 _ hcl η' η (κ * s) hη' (le_trans (le_of_eq ?_) hY)
    hineq
  unfold badCount
  refine Finset.sum_congr rfl fun k hk => ?_
  have hk := mem_range.1 hk
  have hkl : k * ℓ + ℓ ≤ s * ℓ := by
    have : (k + 1) * ℓ ≤ s * ℓ := Nat.mul_le_mul_right _ (by omega)
    rw [Nat.succ_mul] at this; exact this
  rw [L5342.window_window hkl]
  rfl

open Classical in
/-- The mean number of bad chunks of a cell of a biased residue. -/
theorem Hyp.badCount_mean (p : ℝ) (hp0 : 0 ≤ p) (hp1 : p ≤ 1) (W : ℕ) (η' : ℝ) (B' τ : ℝ)
    (ℓ s J j m T₀ : ℕ) (hm : m = J * (s * ℓ)) (hj : j < J)
    (hwav : L5342.wavg (fun c => if Good M₀ M₁ W η' c then (0 : ℝ) else 1) ℓ ≤ B' / ℓ)
    (hB'ℓ : 0 ≤ B' / ℓ) (hT₀ : ∀ M, T₀ ≤ M → L5354.blockTV p [] ℓ M ≤ τ) (hℓ1 : 1 ≤ ℓ) :
    ∑ σ ∈ L5342.wordsLen m, L5342.wt p σ * badCount M₀ M₁ W η' m (s * ℓ) ℓ s (L5342.resid σ) j ≤
      s * (B' / ℓ + 2 * τ) + T₀ := by
  unfold badCount
  simp only [Finset.mul_sum]
  rw [Finset.sum_comm]
  have hk : ∀ k ∈ range s, ∑ σ ∈ L5342.wordsLen m, L5342.wt p σ *
      (if Good M₀ M₁ W η' (chunkW m (s * ℓ) ℓ (L5342.resid σ) j k) then (0 : ℝ) else 1) ≤
        (B' / ℓ + 2 * τ) + (if s < T₀ + k then 1 else 0) := by
    intro k hk
    have hk' := mem_range.1 hk
    have hjs : j * s + k + 1 ≤ J * s := by
      have : (j + 1) * s ≤ J * s := Nat.mul_le_mul_right _ (by omega)
      rw [Nat.succ_mul] at this; omega
    obtain ⟨t, ht⟩ : ∃ t, J * s = t + j * s + k + 1 := ⟨J * s - j * s - k - 1, by omega⟩
    have hts : s ≤ t + k + 1 := by
      have : (j + 1) * s ≤ J * s := Nat.mul_le_mul_right _ (by omega)
      rw [Nat.succ_mul] at this; omega
    have e : m = t * ℓ + j * (s * ℓ) + k * ℓ + ℓ := by
      rw [hm, ← mul_assoc, ht]; ring
    have hwin : ∀ σR, chunkW m (s * ℓ) ℓ σR j k = L5342.toBits ℓ (σR / 2 ^ (t * ℓ)) := by
      intro σR
      unfold chunkW
      rw [window_toBits m σR _ ℓ (by omega)]
      congr 3; omega
    simp_rw [hwin]
    have hg0 : ∀ w, 0 ≤ (if Good M₀ M₁ W η' w then (0 : ℝ) else 1) := fun w => by
      split_ifs <;> norm_num
    have hg1 : ∀ w, (if Good M₀ M₁ W η' w then (0 : ℝ) else 1) ≤ 1 := fun w => by
      split_ifs <;> norm_num
    by_cases hlate : s < T₀ + k
    · rw [if_pos hlate]
      have : ∑ σ ∈ L5342.wordsLen m, L5342.wt p σ *
          (if Good M₀ M₁ W η' (L5342.toBits ℓ (L5342.resid σ / 2 ^ (t * ℓ))) then (0 : ℝ)
            else 1) ≤ ∑ σ ∈ L5342.wordsLen m, L5342.wt p σ := by
        refine Finset.sum_le_sum fun σ _ => ?_
        have := L5342.wt_nonneg hp0 hp1 σ
        have h1 := hg1 (L5342.toBits ℓ (L5342.resid σ / 2 ^ (t * ℓ)))
        calc _ ≤ L5342.wt p σ * 1 := mul_le_mul_of_nonneg_left h1 this
          _ = _ := mul_one _
      rw [L5342.sum_wt] at this
      have : 0 ≤ τ := le_trans (L5354.blockTV_nonneg p [] ℓ _) (hT₀ (max T₀ 0) (le_max_left _ _))
      linarith
    · rw [if_neg hlate]
      have hcm := chunk_mean' p ℓ t m (by rw [e, Nat.succ_mul]; omega)
        (fun w => if Good M₀ M₁ W η' w then (0 : ℝ) else 1) hg0 hg1
      have hM : T₀ ≤ (t + 1) * ℓ := by
        have : T₀ ≤ t + 1 := by omega
        nlinarith
      have := hT₀ _ hM
      linarith
  refine (Finset.sum_le_sum hk).trans ?_
  rw [Finset.sum_add_distrib, Finset.sum_const, card_range, nsmul_eq_mul]
  have := sum_late_le s T₀
  linarith

open Classical in
/-- Some parity word of length `m = J s ℓ` has at least `7m/8` odd steps and a
residue whose `J` cells are all good. -/
theorem Hyp.exists_good_sigma (W : ℕ) (η : ℝ) (hη : 0 < η) (J : ℕ) (hJ : 1 ≤ J) :
    ∃ ℓ : ℕ, W ≤ ℓ ∧ 1 ≤ ℓ ∧ ∃ s₀ : ℕ, ∀ s, s₀ ≤ s →
      ∃ σ ∈ L5342.wordsLen (J * (s * ℓ)), 7 * (J * (s * ℓ)) ≤ 8 * σ.count true ∧
        ∀ j < J, Good M₀ M₁ W η
          (L5342.window (L5342.toBits (J * (s * ℓ)) (L5342.resid σ)) (j * (s * ℓ)) (s * ℓ)) := by
  obtain ⟨Bb, hBb0, hBb⟩ := H.bridge_unif
  have hη'0 : 0 < η / 4 := by positivity
  have hκ0 : 0 < η / (4 * (Bb + 1)) := by positivity
  have hJr : (1 : ℝ) ≤ J := by exact_mod_cast hJ
  obtain ⟨B', hB'0, hB'⟩ := H.bad_frac W (η / 4) hη'0
  obtain ⟨ℓ, hℓ⟩ : ∃ ℓ : ℕ, (W : ℝ) + 1 + 4 * W * (Bb + 1) / η +
      32 * J * B' / (η / (4 * (Bb + 1))) ≤ ℓ := exists_nat_ge _
  have hW0 : (0 : ℝ) ≤ W := by positivity
  have t1 : (0 : ℝ) ≤ 4 * W * (Bb + 1) / η := by positivity
  have t2 : (0 : ℝ) ≤ 32 * J * B' / (η / (4 * (Bb + 1))) := by positivity
  have hℓW : W ≤ ℓ := by exact_mod_cast (show (W : ℝ) ≤ ℓ by linarith)
  have hℓ1 : 1 ≤ ℓ := by exact_mod_cast (show (1 : ℝ) ≤ ℓ by linarith)
  have hℓr : (0 : ℝ) < ℓ := by exact_mod_cast hℓ1
  have hℓa : (W : ℝ) * Bb ≤ η / 4 * ℓ := by
    have h1 : 4 * W * (Bb + 1) / η ≤ ℓ := by linarith
    rw [div_le_iff₀ hη] at h1
    nlinarith
  set κ := η / (4 * (Bb + 1)) with hκ
  have hκBb : κ * Bb ≤ η / 4 := by
    rw [hκ, div_mul_eq_mul_div, div_le_iff₀ (by positivity)]
    nlinarith
  have hℓb : B' / ℓ ≤ κ / (32 * J) := by
    have h1 : 32 * J * B' / κ ≤ ℓ := by linarith
    rw [div_le_iff₀ hκ0] at h1
    rw [div_le_div_iff₀ hℓr (by positivity)]
    linarith
  set τ := κ / (64 * J) with hτ
  have hτ0 : 0 < τ := by positivity
  obtain ⟨T₀, hT₀⟩ : ∃ T₀ : ℕ, ∀ M, T₀ ≤ M → L5354.blockTV (15 / 16) [] ℓ M ≤ τ := by
    have ht := Collatz.L5354.claim.1 (15 / 16) (by norm_num) (by norm_num) ℓ hℓ1
    obtain ⟨T₀, hT₀⟩ := Metric.tendsto_atTop.1 ht τ hτ0
    refine ⟨T₀, fun M hM => ?_⟩
    have := hT₀ M hM
    rw [Real.dist_eq, sub_zero] at this
    exact (le_abs_self _).trans this.le
  refine ⟨ℓ, hℓW, hℓ1, ⌈4 * J * T₀ / κ⌉₊ + 60, fun s hs => ?_⟩
  have hsr : 4 * J * T₀ / κ ≤ (s : ℝ) := by
    have := Nat.le_ceil (4 * J * T₀ / κ)
    have h2 : (⌈4 * J * T₀ / κ⌉₊ : ℝ) ≤ s := by
      exact_mod_cast (show ⌈4 * J * T₀ / κ⌉₊ ≤ s by omega)
    linarith
  have hs1 : 1 ≤ s := by omega
  have hsR : (0 : ℝ) < s := by exact_mod_cast hs1
  have hm1 : 60 ≤ J * (s * ℓ) := by
    have : s ≤ s * ℓ := Nat.le_mul_of_pos_right _ (by omega)
    have : s * ℓ ≤ J * (s * ℓ) := Nat.le_mul_of_pos_left _ (by omega)
    omega
  set m := J * (s * ℓ) with hm
  have hineq : (s : ℝ) * (η / 4 * ℓ) + κ * s * (ℓ * Bb) + s * W * Bb ≤ η * (s * ℓ) := by
    have a1 : κ * s * (ℓ * Bb) ≤ (s * ℓ) * (η / 4) := by
      rw [show κ * s * (ℓ * Bb) = (s * ℓ) * (κ * Bb) by ring]
      exact mul_le_mul_of_nonneg_left hκBb (by positivity)
    have a2 : (s : ℝ) * W * Bb ≤ s * (η / 4 * ℓ) := by
      rw [mul_assoc]; exact mul_le_mul_of_nonneg_left hℓa hsR.le
    have a3 : 0 ≤ η * (s * ℓ) := by positivity
    linarith
  have hodd := odd_tail m hm1
  have hcells : ∀ j < J, ∑ σ ∈ L5342.wordsLen m, L5342.wt (15 / 16) σ *
      (if κ * s < badCount M₀ M₁ W (η / 4) m (s * ℓ) ℓ s (L5342.resid σ) j then (1 : ℝ) else 0) ≤
        1 / (16 * J) + 1 / (4 * J) := by
    intro j hj
    refine (markov_sum _ _ _ (fun σ => L5342.wt_nonneg (by norm_num) (by norm_num) σ)
      (fun σ => badCount_nonneg _ _ _ _ _ _ _ _) _ (by positivity)).trans ?_
    have h1 := H.badCount_mean (15 / 16) (by norm_num) (by norm_num) W (η / 4) B' τ ℓ s J j m T₀
      hm hj (hB' ℓ hℓW hℓ1) (by positivity) hT₀ hℓ1
    rw [div_le_iff₀ (by positivity)]
    have h2 : (s : ℝ) * (B' / ℓ + 2 * τ) ≤ κ * s * (1 / (16 * J)) := by
      have : B' / ℓ + 2 * τ ≤ κ / (16 * J) := by
        rw [hτ]
        have : κ / (32 * J) + 2 * (κ / (64 * J)) = κ / (16 * J) := by field_simp; ring
        linarith
      calc (s : ℝ) * (B' / ℓ + 2 * τ) ≤ s * (κ / (16 * J)) := by gcongr
        _ = _ := by field_simp
    have h3 : (T₀ : ℝ) ≤ κ * s * (1 / (4 * J)) := by
      rw [div_le_iff₀ hκ0] at hsr
      have : κ * s * (1 / (4 * J)) = κ * s / (4 * J) := by ring
      rw [this, le_div_iff₀ (by positivity)]
      linarith
    nlinarith
  have hfail : ∑ σ ∈ L5342.wordsLen m, L5342.wt (15 / 16) σ *
      ((if 8 * σ.count true < 7 * m then (1 : ℝ) else 0) + ∑ j ∈ range J,
        (if κ * s < badCount M₀ M₁ W (η / 4) m (s * ℓ) ℓ s (L5342.resid σ) j then (1 : ℝ)
          else 0)) < 1 := by
    simp only [mul_add, Finset.mul_sum]
    rw [Finset.sum_add_distrib, Finset.sum_comm]
    have h1 := Finset.sum_le_sum fun j hj => hcells j (mem_range.1 hj)
    rw [Finset.sum_const, card_range, nsmul_eq_mul] at h1
    have h2 : (J : ℝ) * (1 / (16 * J) + 1 / (4 * J)) = 5 / 16 := by field_simp; ring
    linarith
  by_contra hno
  push Not at hno
  have hall : ∀ σ ∈ L5342.wordsLen m, 1 ≤ (if 8 * σ.count true < 7 * m then (1 : ℝ) else 0) +
      ∑ j ∈ range J, (if κ * s < badCount M₀ M₁ W (η / 4) m (s * ℓ) ℓ s (L5342.resid σ) j
        then (1 : ℝ) else 0) := by
    intro σ hσ
    have hn0 : 0 ≤ ∑ j ∈ range J, (if κ * s < badCount M₀ M₁ W (η / 4) m (s * ℓ) ℓ s
        (L5342.resid σ) j then (1 : ℝ) else 0) :=
      Finset.sum_nonneg fun j _ => by split_ifs <;> norm_num
    by_cases h8 : 8 * σ.count true < 7 * m
    · rw [if_pos h8]; linarith
    · obtain ⟨j, hj, hbad⟩ := hno σ hσ (by omega)
      have hYj : κ * s < badCount M₀ M₁ W (η / 4) m (s * ℓ) ℓ s (L5342.resid σ) j := by
        by_contra hle
        exact hbad (H.cell_good Bb hBb W ℓ s J j m (L5342.resid σ) hm hj hℓW hs1 (η / 4) η κ
          hη'0.le hineq (not_lt.1 hle))
      have := Finset.single_le_sum (f := fun j => if κ * s < badCount M₀ M₁ W (η / 4) m (s * ℓ)
        ℓ s (L5342.resid σ) j then (1 : ℝ) else 0) (fun j _ => by split_ifs <;> norm_num)
        (mem_range.2 hj)
      simp only [hYj, if_true] at this
      have : 0 ≤ (if 8 * σ.count true < 7 * m then (1 : ℝ) else 0) := by split_ifs <;> norm_num
      linarith
  have := Finset.sum_le_sum fun σ hσ => mul_le_mul_of_nonneg_left (hall σ hσ)
    (L5342.wt_nonneg (p := 15 / 16) (by norm_num) (by norm_num) σ)
  simp only [mul_one] at this
  rw [L5342.sum_wt] at this
  linarith

end Sigma

end Collatz.L5356

namespace Collatz.L5356

open Finset Filter Topology Matrix

/-! ## The actual pair and the final inequality -/

section Final

theorem g_descent_iter (g : ℕ → ℝ) (hD : ∀ k, 2 ≤ k → g (collatzT k) ≤ g k) (x m : ℕ)
    (hx : ∀ i, i < m → 2 ≤ collatzT^[i] x) : g (collatzT^[m] x) ≤ g x := by
  induction m with
  | zero => simp
  | succ m ih =>
    rw [Function.iterate_succ_apply']
    exact le_trans (hD _ (hx m (by omega))) (ih fun i hi => hx i (by omega))

theorem flatten_cells (w : List Bool) (J Lc : ℕ) (h : w.length = J * Lc) :
    ((List.range J).map fun j => L5342.window w (j * Lc) Lc).flatten = w := by
  rw [L5342.flatten_windows, List.take_of_length_le (by rw [h])]

theorem log_three_bounds (o : ℕ) :
    2 ^ Nat.log 2 (3 ^ o) ≤ 3 ^ o ∧ 3 ^ o < 2 ^ (Nat.log 2 (3 ^ o) + 1) ∧
      3 * o / 2 ≤ Nat.log 2 (3 ^ o) ∧ Nat.log 2 (3 ^ o) ≤ 2 * o := by
  have h3 : 3 ^ o ≠ 0 := by positivity
  refine ⟨Nat.pow_log_le_self 2 h3, Nat.lt_pow_succ_log_self (by norm_num) _,
    Nat.le_log_of_pow_le (by norm_num) (L5342.two_pow_le_three_pow o), ?_⟩
  have h4 : 3 ^ o < 2 ^ (2 * o + 1) := by
    calc 3 ^ o ≤ 4 ^ o := Nat.pow_le_pow_left (by norm_num) o
      _ = 2 ^ (2 * o) := by rw [pow_mul]; norm_num
      _ < 2 ^ (2 * o + 1) := Nat.pow_lt_pow_right (by norm_num) (by omega)
  have := Nat.log_lt_of_lt_pow h3 h4
  omega

/-- The error budget of one side of the pair. -/
theorem err_bound (C ρw L W J η S Smax δ : ℝ) (hC : 0 ≤ C) (hS : 0 ≤ S) (hSS : S ≤ Smax)
    (hδ : 0 < δ) (hρw : C * ρw * S ≤ δ / 16) (hL : 0 < L) (hW : 0 ≤ W)
    (hLC : 16 * C * (1 + W) * Smax ≤ δ * L) (hJ : 0 < J) (hJC : 16 * C * Smax ≤ δ * J)
    (hη : η = δ / (16 * (C + 1) * Smax)) (hSmax : 0 < Smax) :
    C * (ρw + 1 / L + W / L + 1 / J + η) * S ≤ δ / 4 := by
  have t2 : C * (1 / L + W / L) * S ≤ δ / 16 := by
    have : C * (1 / L + W / L) * S = C * (1 + W) * S / L := by field_simp
    rw [this, div_le_iff₀ hL]
    have : C * (1 + W) * S ≤ C * (1 + W) * Smax := by gcongr
    linarith
  have t3 : C * (1 / J) * S ≤ δ / 16 := by
    have : C * (1 / J) * S = C * S / J := by field_simp
    rw [this, div_le_iff₀ hJ]
    have : C * S ≤ C * Smax := by gcongr
    linarith
  have t4 : C * η * S ≤ δ / 16 := by
    rw [hη]
    have : C * (δ / (16 * (C + 1) * Smax)) * S = δ / 16 * (C / (C + 1)) * (S / Smax) := by
      field_simp
    rw [this]
    have h1 : C / (C + 1) ≤ 1 := by rw [div_le_one (by linarith)]; linarith
    have h2 : S / Smax ≤ 1 := by rw [div_le_one hSmax]; exact hSS
    have h3 : 0 ≤ C / (C + 1) := by positivity
    have h4 : 0 ≤ S / Smax := by positivity
    calc δ / 16 * (C / (C + 1)) * (S / Smax) ≤ δ / 16 * 1 * 1 := by gcongr
      _ = δ / 16 := by ring
  have e : C * (ρw + 1 / L + W / L + 1 / J + η) * S = C * ρw * S + C * (1 / L + W / L) * S +
      C * (1 / J) * S + C * η * S := by ring
  rw [e]; linarith

theorem final_ineq (Hs δ Fs Fi gs gi : ℝ) (hδ : δ = Hs / 64) (hHs : 0 < Hs) (hFs : 0 < Fs)
    (hFi : 17 / 16 * Fs ≤ Fi) (hgs : gs ≤ (Hs + 9 * δ / 16) * Fs)
    (hgi : (Hs - 5 * δ / 16) * Fi ≤ gi) : gs < gi := by
  have h1 : 0 ≤ Hs - 5 * δ / 16 := by rw [hδ]; linarith
  have h2 : (Hs - 5 * δ / 16) * (17 / 16 * Fs) ≤ (Hs - 5 * δ / 16) * Fi :=
    mul_le_mul_of_nonneg_left hFi h1
  have h3 : (Hs + 9 * δ / 16) * Fs < (Hs - 5 * δ / 16) * (17 / 16 * Fs) := by
    rw [hδ]; nlinarith
  linarith

variable {n : ℕ} {M₀ M₁ : Matrix (Fin (n + 1)) (Fin (n + 1)) ℝ} {a : Fin (n + 1) → ℝ}

theorem st_divmod (N b : ℕ) (hN : 2 ^ b ≤ N) :
    st M₀ M₁ a N = wprod M₀ M₁ (L5342.toBits b N) *ᵥ st M₀ M₁ a (N / 2 ^ b) := by
  have h1 : 1 ≤ N / 2 ^ b := (Nat.one_le_div_iff (by positivity)).2 hN
  have e : N = N / 2 ^ b * 2 ^ b + N % 2 ^ b := (Nat.div_add_mod' N (2 ^ b)).symm
  conv_lhs => rw [e]
  rw [st_shift _ _ _ h1 (Nat.mod_lt _ (by positivity)), L5342.toBits_mod]

theorem st_append (x y : List Bool) (v : Fin (n + 1) → ℝ) :
    wprod M₀ M₁ y *ᵥ (wprod M₀ M₁ x *ᵥ v) = wprod M₀ M₁ (x ++ y) *ᵥ v := by
  rw [wprod_append, Matrix.mulVec_mulVec]

theorem image_bounds (P₀ o c K U H₀ : ℕ) (hP₀ : 1 ≤ P₀) (hc : c < 3 ^ o) (hU : U < 2 ^ K)
    (hH1 : 2 ^ H₀ ≤ 3 ^ o) (hH2 : 3 ^ o < 2 ^ (H₀ + 1)) :
    2 ^ (K + H₀) ≤ c + 3 ^ o * (P₀ * 2 ^ K + U) ∧
      c + 3 ^ o * (P₀ * 2 ^ K + U) < 2 ^ (K + H₀) * (2 * P₀ + 4) := by
  rw [pow_add, pow_succ] at *
  generalize 3 ^ o = Q at *
  generalize 2 ^ K = B at *
  generalize 2 ^ H₀ = E at *
  have hB : 1 ≤ B := by omega
  constructor
  · have h1 : B * E ≤ Q * (P₀ * B) := by
      rw [mul_comm B E]
      calc E * B ≤ Q * B := Nat.mul_le_mul_right _ hH1
        _ ≤ Q * (P₀ * B) := Nat.mul_le_mul_left _ (Nat.le_mul_of_pos_left _ hP₀)
    have h2 : Q * (P₀ * B) ≤ Q * (P₀ * B + U) := Nat.mul_le_mul_left _ (by omega)
    omega
  · have h1 : Q * (P₀ * B + U) < Q * (P₀ * B + B) := Nat.mul_lt_mul_of_pos_left (by omega)
      (by omega)
    have h2 : c + Q * (P₀ * B + B) < Q * ((P₀ + 2) * B) := by nlinarith
    have h3 : Q * ((P₀ + 2) * B) ≤ E * 2 * ((P₀ + 2) * B) := Nat.mul_le_mul_right _ hH2.le
    have h4 : E * 2 * ((P₀ + 2) * B) = B * E * (2 * P₀ + 4) := by ring
    omega

theorem st_image (X K H' Wi : ℕ) (hX : 2 ^ (K + H' + Wi) ≤ X) :
    st M₀ M₁ a X = wprod M₀ M₁ (L5342.toBits Wi (X / 2 ^ K / 2 ^ H') ++
      (L5342.toBits H' (X / 2 ^ K) ++ L5342.toBits K X)) *ᵥ
        st M₀ M₁ a (X / 2 ^ K / 2 ^ H' / 2 ^ Wi) ∧
    st M₀ M₁ a (X / 2 ^ K / 2 ^ H') = wprod M₀ M₁ (L5342.toBits Wi (X / 2 ^ K / 2 ^ H')) *ᵥ
        st M₀ M₁ a (X / 2 ^ K / 2 ^ H' / 2 ^ Wi) := by
  have h3 : 2 ^ Wi ≤ X / 2 ^ K / 2 ^ H' := by
    rw [Nat.div_div_eq_div_mul, ← pow_add, Nat.le_div_iff_mul_le (by positivity), ← pow_add]
    rwa [show Wi + (K + H') = K + H' + Wi by ring]
  have h2 : 2 ^ H' ≤ X / 2 ^ K := by
    rw [Nat.le_div_iff_mul_le (by positivity), ← pow_add]
    exact le_trans (Nat.pow_le_pow_right (by norm_num) (by omega)) hX
  have h1 : 2 ^ K ≤ X := le_trans (Nat.pow_le_pow_right (by norm_num) (by omega)) hX
  have e3 := st_divmod (M₀ := M₀) (M₁ := M₁) (a := a) _ Wi h3
  refine ⟨?_, e3⟩
  rw [st_divmod X K h1, st_divmod _ H' h2, e3, st_append, st_append]

/-- The cells of the source: `2J` cells of the uniform block, then `J` cells of
the residue. -/
def srcCells (K m J Lc U R : ℕ) : List (List Bool) :=
  (List.range (2 * J)).map (fun j => L5342.window (L5342.toBits K U) (j * Lc) Lc) ++
    (List.range J).map (fun j => L5342.window (L5342.toBits m R) (j * Lc) Lc)

/-- The cells of the image: the pieces of the middle block, then `2J` cells of
the low block. -/
def imgCells (H' K J Lc Ji Z X : ℕ) : List (List Bool) :=
  L5342.pieces Lc (Ji - 1) (L5342.toBits H' Z) ++
    (List.range (2 * J)).map (fun j => L5342.window (L5342.toBits K X) (j * Lc) Lc)

theorem srcCells_spec (K m J Lc U R W : ℕ) (hK : K = 2 * J * Lc) (hm : m = J * Lc)
    (hW : W ≤ Lc) (hJ : 1 ≤ J) :
    (srcCells K m J Lc U R).flatten = L5342.toBits K U ++ L5342.toBits m R ∧
      ∀ c ∈ srcCells K m J Lc U R, Lc ≤ c.length ∧ W ≤ c.length ∧
        (c.length : ℝ) ≤ 1 / J * (srcCells K m J Lc U R).flatten.length := by
  have hf : (srcCells K m J Lc U R).flatten = L5342.toBits K U ++ L5342.toBits m R := by
    rw [srcCells, List.flatten_append, flatten_cells _ _ _ (by rw [L5342.toBits_length, hK]),
      flatten_cells _ _ _ (by rw [L5342.toBits_length, hm])]
  refine ⟨hf, fun c hcmem => ?_⟩
  have hlen : c.length = Lc := by
    rw [srcCells, List.mem_append, List.mem_map, List.mem_map] at hcmem
    rcases hcmem with ⟨j, hj, rfl⟩ | ⟨j, hj, rfl⟩
    · have hj := List.mem_range.1 hj
      refine L5342.window_length ?_
      rw [L5342.toBits_length, hK]
      have : (j + 1) * Lc ≤ 2 * J * Lc := Nat.mul_le_mul_right _ (by omega)
      rw [Nat.succ_mul] at this; exact this
    · have hj := List.mem_range.1 hj
      refine L5342.window_length ?_
      rw [L5342.toBits_length, hm]
      have : (j + 1) * Lc ≤ J * Lc := Nat.mul_le_mul_right _ (by omega)
      rw [Nat.succ_mul] at this; exact this
  refine ⟨by omega, by omega, ?_⟩
  rw [hlen, hf, List.length_append, L5342.toBits_length, L5342.toBits_length, hK, hm]
  have hJr : (0 : ℝ) < J := by exact_mod_cast hJ
  push_cast
  rw [div_mul_eq_mul_div, one_mul, le_div_iff₀ hJr]
  have : (0 : ℝ) ≤ Lc := by positivity
  nlinarith

theorem imgCells_spec (H' K J Lc Ji Z X W : ℕ) (hK : K = 2 * J * Lc) (hW : W ≤ Lc)
    (hJ : 1 ≤ J) (hJi1 : 1 ≤ Ji) (hJi : Ji * Lc ≤ H') (hH'lt : H' < (Ji + 1) * Lc) :
    (imgCells H' K J Lc Ji Z X).flatten = L5342.toBits H' Z ++ L5342.toBits K X ∧
      ∀ c ∈ imgCells H' K J Lc Ji Z X, Lc ≤ c.length ∧ W ≤ c.length ∧
        (c.length : ℝ) ≤ 1 / J * (imgCells H' K J Lc Ji Z X).flatten.length := by
  have hf : (imgCells H' K J Lc Ji Z X).flatten = L5342.toBits H' Z ++ L5342.toBits K X := by
    rw [imgCells, List.flatten_append, L5342.pieces_flatten,
      flatten_cells _ _ _ (by rw [L5342.toBits_length, hK])]
  refine ⟨hf, fun c hcmem => ?_⟩
  have hlen : Lc ≤ c.length ∧ c.length ≤ 2 * Lc := by
    rw [imgCells, List.mem_append, List.mem_map] at hcmem
    rcases hcmem with hp | ⟨j, hj, rfl⟩
    · rcases L5342.mem_pieces hp with ⟨j, hj, rfl⟩ | rfl
      · rw [L5342.window_length]
        · omega
        · rw [L5342.toBits_length]
          have : (j + 1) * Lc ≤ Ji * Lc := Nat.mul_le_mul_right _ (by omega)
          rw [Nat.succ_mul] at this; omega
      · rw [List.length_drop, L5342.toBits_length]
        have : (Ji - 1) * Lc + Lc = Ji * Lc := by
          rw [← Nat.succ_mul, Nat.succ_eq_add_one, Nat.sub_add_cancel hJi1]
        rw [Nat.succ_mul] at hH'lt
        constructor <;> omega
    · have hj := List.mem_range.1 hj
      rw [L5342.window_length]
      · omega
      · rw [L5342.toBits_length, hK]
        have : (j + 1) * Lc ≤ 2 * J * Lc := Nat.mul_le_mul_right _ (by omega)
        rw [Nat.succ_mul] at this; exact this
  refine ⟨hlen.1, by omega, ?_⟩
  rw [hf, List.length_append, L5342.toBits_length, L5342.toBits_length]
  have h1 : (c.length : ℝ) ≤ 2 * Lc := by exact_mod_cast hlen.2
  have h2 : (2 * J * Lc : ℝ) ≤ ((H' + K : ℕ) : ℝ) := by
    rw [hK]; push_cast; linarith [(Nat.cast_nonneg H' : (0 : ℝ) ≤ H')]
  have hJr : (0 : ℝ) < J := by exact_mod_cast hJ
  rw [div_mul_eq_mul_div, one_mul, le_div_iff₀ hJr]
  push_cast at h2 ⊢
  have : (0 : ℝ) ≤ Lc := by positivity
  nlinarith

theorem side_upper (gs φ ε S CE Fs Hs δ : ℝ) (habs : |gs - φ * Fs| ≤ (ε * S + CE) * Fs)
    (hφ : φ ≤ Hs + δ / 4) (hεS : ε * S ≤ δ / 16) (hCE : CE ≤ δ / 4) (hFs : 0 ≤ Fs) :
    gs ≤ (Hs + 9 * δ / 16) * Fs := by
  have h1 := (abs_le.1 habs).2
  have h2 : (ε * S + CE) * Fs ≤ (δ / 16 + δ / 4) * Fs :=
    mul_le_mul_of_nonneg_right (by linarith) hFs
  have h3 : φ * Fs ≤ (Hs + δ / 4) * Fs := mul_le_mul_of_nonneg_right hφ hFs
  linarith

theorem side_lower (gi φ ε S CE Fi Hs δ : ℝ) (habs : |gi - φ * Fi| ≤ (ε * S + CE) * Fi)
    (hφ : Hs ≤ φ) (hεS : ε * S ≤ δ / 16) (hCE : CE ≤ δ / 4) (hFi : 0 ≤ Fi) :
    (Hs - 5 * δ / 16) * Fi ≤ gi := by
  have h1 := (abs_le.1 habs).1
  have h2 : (ε * S + CE) * Fi ≤ (δ / 16 + δ / 4) * Fi :=
    mul_le_mul_of_nonneg_right (by linarith) hFi
  have h3 : Hs * Fi ≤ φ * Fi := mul_le_mul_of_nonneg_right hφ hFi
  linarith

theorem ratio_pow (q Ns Ni : ℕ) (hq : 1 ≤ q) (h : 17 * (Ns + 1) ≤ 16 * (Ni + 1)) :
    17 / 16 * ((Ns : ℝ) + 1) ^ q ≤ ((Ni : ℝ) + 1) ^ q := by
  have hb : (17 / 16 : ℝ) * ((Ns : ℝ) + 1) ≤ (Ni : ℝ) + 1 := by
    have : (17 : ℝ) * ((Ns : ℝ) + 1) ≤ 16 * ((Ni : ℝ) + 1) := by exact_mod_cast h
    linarith
  calc 17 / 16 * ((Ns : ℝ) + 1) ^ q ≤ (17 / 16) ^ q * ((Ns : ℝ) + 1) ^ q := by
        gcongr
        exact le_self_pow₀ (by norm_num) (by omega)
    _ = ((17 / 16) * ((Ns : ℝ) + 1)) ^ q := by rw [mul_pow]
    _ ≤ _ := by gcongr

end Final

end Collatz.L5356

namespace Collatz.L5356

open Finset Filter Topology Matrix

set_option maxHeartbeats 1000000 in
open Classical in
/-- The critical case: the actual expanding pair contradicts weak descent. -/
theorem coreContra : CoreContra := by
  intro n M₀ M₁ ρ ρ₁ H h00 q lam hq1 hlam0 hlim hqc i hii hlami a ha hai g hg hD
  -- the leading functional on states
  have hst0 : ∀ k j, 0 ≤ st M₀ M₁ a k j := st_nonneg H.h0 H.h1 ha
  have hphi_lb : ∀ k, 1 ≤ k → lam i * a i ≤ phiL lam (st M₀ M₁ a k) := by
    intro k _
    calc lam i * a i ≤ lam i * st M₀ M₁ a k i :=
          mul_le_mul_of_nonneg_left (st_crit_ge H.h0 H.h1 H.u0 H.u1 H.hdg ha i hii k) (hlam0 i)
      _ ≤ ∑ j, lam j * st M₀ M₁ a k j := Finset.single_le_sum
          (f := fun j => lam j * st M₀ M₁ a k j) (fun j _ => mul_nonneg (hlam0 j) (hst0 k j))
          (Finset.mem_univ i)
  obtain ⟨Hs, hHs0, hHsle, hHsinf⟩ := exists_Hstar (fun k => phiL lam (st M₀ M₁ a k))
    (lam i * a i) (mul_pos hlami hai) hphi_lb
  obtain ⟨δ, hδ⟩ : ∃ δ : ℝ, δ = Hs / 64 := ⟨_, rfl⟩
  have hδ0 : 0 < δ := by rw [hδ]; linarith
  obtain ⟨C, hC0, hC⟩ := H.assembly_phi h00 q hqc lam hlim
  have hρ₁0 : 0 ≤ ρ₁ := H.hρ0.trans H.hρρ₁.le
  have hgeo : ∀ S : ℝ, 0 ≤ S → ∃ W : ℕ, 1 ≤ W ∧ C * ρ₁ ^ W * S ≤ δ / 16 := by
    intro S hS
    have ht : Tendsto (fun W : ℕ => C * ρ₁ ^ W * S) atTop (𝓝 (C * 0 * S)) :=
      ((tendsto_pow_atTop_nhds_zero_of_lt_one hρ₁0 H.hρ₁).const_mul C).mul_const S
    rw [mul_zero, zero_mul] at ht
    obtain ⟨W₀, hW₀⟩ := Metric.tendsto_atTop.1 ht (δ / 16) (by linarith)
    refine ⟨W₀ + 1, by omega, ?_⟩
    have := hW₀ (W₀ + 1) (by omega)
    rw [Real.dist_eq, sub_zero] at this
    exact (le_abs_self _).trans this.le
  have hSle : ∀ Y' y, y < Y' → ∑ j, st M₀ M₁ a y j ≤ ∑ y ∈ range Y', ∑ j, st M₀ M₁ a y j :=
    fun Y' y hy => Finset.single_le_sum (f := fun y => ∑ j, st M₀ M₁ a y j)
      (fun y _ => Finset.sum_nonneg fun j _ => hst0 y j) (mem_range.2 hy)
  have hSnn : ∀ Y', 0 ≤ ∑ y ∈ range Y', ∑ j, st M₀ M₁ a y j :=
    fun Y' => Finset.sum_nonneg fun y _ => Finset.sum_nonneg fun j _ => hst0 y j
  -- a nearly minimal prefix and its extension
  obtain ⟨Ppre, hPpre1, hPpre⟩ := hHsinf (δ / 4) (by linarith)
  obtain ⟨Spre, hSpre⟩ : ∃ S, S = ∑ j, st M₀ M₁ a Ppre j := ⟨_, rfl⟩
  have hSpre0 : 0 ≤ Spre := by rw [hSpre]; exact Finset.sum_nonneg fun j _ => hst0 _ j
  obtain ⟨Ws, hWs1, hWs⟩ := hgeo Spre hSpre0
  obtain ⟨x, hxl, hxφ⟩ := exists_ext_le q lam hlim Ws (st M₀ M₁ a Ppre)
  obtain ⟨P₀, hP₀⟩ : ∃ P, P = Ppre * 2 ^ Ws + L5342.bval x := ⟨_, rfl⟩
  have hbx : L5342.bval x < 2 ^ Ws := by rw [← hxl]; exact L5342.bval_lt x
  have hP₀st : st M₀ M₁ a P₀ = wprod M₀ M₁ x *ᵥ st M₀ M₁ a Ppre := by
    rw [hP₀, st_shift _ _ _ hPpre1 hbx, ← hxl, L5342.toBits_bval]
  have hP₀1 : 1 ≤ P₀ := by
    have : Ppre ≤ Ppre * 2 ^ Ws := Nat.le_mul_of_pos_right _ (by positivity)
    omega
  have hP₀φ : phiL lam (st M₀ M₁ a P₀) ≤ Hs + δ / 4 := by
    rw [hP₀st]; exact hxφ.trans hPpre.le
  obtain ⟨S₀, hS₀⟩ : ∃ S, S = ∑ j, st M₀ M₁ a P₀ j := ⟨_, rfl⟩
  have hS₀0 : 0 ≤ S₀ := by rw [hS₀]; exact Finset.sum_nonneg fun j _ => hst0 _ j
  -- the image prefixes
  obtain ⟨Simg, hSimg⟩ : ∃ S, S = ∑ y ∈ range (2 * P₀ + 4), ∑ j, st M₀ M₁ a y j := ⟨_, rfl⟩
  have hSimg0 : 0 ≤ Simg := by rw [hSimg]; exact hSnn _
  obtain ⟨Wi, hWi1, hWi⟩ := hgeo Simg hSimg0
  obtain ⟨Simg', hSimg'⟩ : ∃ S, S = ∑ y ∈ range ((2 * P₀ + 4) * 2 ^ Wi), ∑ j, st M₀ M₁ a y j :=
    ⟨_, rfl⟩
  have hSimg'0 : 0 ≤ Simg' := by rw [hSimg']; exact hSnn _
  obtain ⟨ε₁, hε₁⟩ : ∃ ε : ℝ, ε = δ / (16 * (S₀ + Simg' + 1)) := ⟨_, rfl⟩
  have hden : 0 < 16 * (S₀ + Simg' + 1) := by linarith
  have hε₁0 : 0 < ε₁ := by rw [hε₁]; exact div_pos hδ0 hden
  have hε₁S : ∀ S, 0 ≤ S → S ≤ S₀ + Simg' → ε₁ * S ≤ δ / 16 := by
    intro S hS0 hS
    rw [hε₁, div_mul_eq_mul_div, div_le_div_iff₀ hden (by norm_num)]
    have : δ * S ≤ δ * (S₀ + Simg' + 1) := mul_le_mul_of_nonneg_left (by linarith) hδ0.le
    linarith
  obtain ⟨N₁, hN₁⟩ := hC ε₁ hε₁0
  -- the number of cells and the precision
  obtain ⟨Smax, hSmax⟩ : ∃ S, S = Spre + Simg + 1 := ⟨_, rfl⟩
  have hSmax0 : 0 < Smax := by rw [hSmax]; linarith
  have hJa : 0 ≤ 16 * C * Smax / δ := div_nonneg (by nlinarith) hδ0.le
  obtain ⟨J, hJ⟩ : ∃ J : ℕ, 16 * C * Smax / δ + 1 ≤ J := exists_nat_ge _
  have hJr1 : (1 : ℝ) ≤ J := by linarith
  have hJ1 : 1 ≤ J := by exact_mod_cast hJr1
  have hJpos : (0 : ℝ) < J := by linarith
  have hJC : 16 * C * Smax ≤ δ * J := by
    have h1 : 16 * C * Smax / δ ≤ J := by linarith
    rw [div_le_iff₀ hδ0] at h1; linarith
  obtain ⟨η, hη⟩ : ∃ η : ℝ, η = δ / (16 * (C + 1) * Smax) := ⟨_, rfl⟩
  have hη0 : 0 < η := by
    rw [hη]; exact div_pos hδ0 (mul_pos (by linarith) hSmax0)
  obtain ⟨Bs, hBs0, hBs⟩ := H.bad_frac Ws η hη0
  obtain ⟨Bi, hBi0, hBi⟩ := H.bad_frac Wi η hη0
  obtain ⟨ℓ, hℓW, hℓ1, s₀, hs₀⟩ := H.exists_good_sigma Ws η hη0 J hJ1
  -- the scale
  have hsa : 0 ≤ 16 * C * (1 + Ws + Wi) * Smax / δ := by
    refine div_nonneg (mul_nonneg (mul_nonneg (by linarith) (by positivity)) hSmax0.le) hδ0.le
  have hsb : 0 ≤ 2 * (J : ℝ) * Bs := by positivity
  have hsc : 0 ≤ 14 * (J : ℝ) * Bi := by positivity
  obtain ⟨s, hs⟩ : ∃ s : ℕ, ((s₀ + Ws + Wi + N₁ + 8 * Wi + 5 : ℕ) : ℝ) +
      16 * C * (1 + Ws + Wi) * Smax / δ + 2 * J * Bs + 14 * J * Bi ≤ s := exists_nat_ge _
  have hsN : s₀ + Ws + Wi + N₁ + 8 * Wi + 5 ≤ s := by
    have : ((s₀ + Ws + Wi + N₁ + 8 * Wi + 5 : ℕ) : ℝ) ≤ s := by linarith
    exact_mod_cast this
  obtain ⟨σ, hσ, h7, hRgood⟩ := hs₀ s (by omega)
  obtain ⟨Lc, hLc⟩ : ∃ L, L = s * ℓ := ⟨_, rfl⟩
  rw [← hLc] at hRgood
  obtain ⟨m, hm⟩ : ∃ m, m = J * Lc := ⟨_, rfl⟩
  rw [← hLc] at hσ h7
  rw [← hm] at hσ h7 hRgood
  have hsLc : s ≤ Lc := by rw [hLc]; exact Nat.le_mul_of_pos_right _ (by omega)
  have hLcm : Lc ≤ m := by rw [hm]; exact Nat.le_mul_of_pos_left _ (by omega)
  have hLc1 : 1 ≤ Lc := by omega
  have hLcr : (0 : ℝ) < Lc := by exact_mod_cast hLc1
  have hsLcr : (s : ℝ) ≤ Lc := by exact_mod_cast hsLc
  have hσl : σ.length = m := L5342.length_of_mem_wordsLen hσ
  obtain ⟨o, ho⟩ : ∃ o, o = σ.count true := ⟨_, rfl⟩
  rw [← ho] at h7
  have hom : o ≤ m := by rw [ho, ← hσl]; exact List.count_le_length
  obtain ⟨hRlt, hclt, hspec⟩ := L5342.resid_spec σ
  rw [hσl] at hRlt
  rw [← ho] at hclt
  rw [hσl, ← ho] at hspec
  obtain ⟨R, hR⟩ : ∃ R, R = L5342.resid σ := ⟨_, rfl⟩
  obtain ⟨c, hc⟩ : ∃ c, c = L5342.offs σ := ⟨_, rfl⟩
  rw [← hR, ← hc] at hspec
  rw [← hR] at hRlt hRgood
  rw [← hc] at hclt
  obtain ⟨H₀, hH₀⟩ : ∃ H, H = Nat.log 2 (3 ^ o) := ⟨_, rfl⟩
  obtain ⟨hH1, hH2, hH3, hH4⟩ := log_three_bounds o
  rw [← hH₀] at hH1 hH2 hH3 hH4
  obtain ⟨K, hK⟩ : ∃ K, K = 2 * J * Lc := ⟨_, rfl⟩
  have hKm : K = 2 * m := by rw [hK, hm]; ring
  obtain ⟨H', hH'⟩ : ∃ H', H' = H₀ - Wi := ⟨_, rfl⟩
  have h16 : 19 * m + 1 ≤ 16 * H' := by omega
  have hH'Lc : Lc ≤ H' := by omega
  obtain ⟨Ji, hJi⟩ : ∃ Ji, Ji = H' / Lc := ⟨_, rfl⟩
  have hJi1 : 1 ≤ Ji := by rw [hJi]; exact (Nat.one_le_div_iff (by omega)).2 hH'Lc
  have hJiLc : Ji * Lc ≤ H' := by rw [hJi]; exact Nat.div_mul_le_self H' Lc
  have hJiJ : Ji ≤ 2 * J := by
    rw [hJi]
    refine Nat.div_le_of_le_mul ?_
    have : H' ≤ 2 * m := by omega
    rw [hm] at this
    linarith
  have hH'lt : H' < (Ji + 1) * Lc := by
    rw [hJi, Nat.succ_mul]; exact Nat.lt_div_mul_add (by omega)
  have h3K : 3 ^ o ≤ 2 ^ K := by
    calc 3 ^ o ≤ 4 ^ o := Nat.pow_le_pow_left (by norm_num) o
      _ ≤ 4 ^ m := Nat.pow_le_pow_right (by norm_num) hom
      _ = 2 ^ K := by rw [hKm, pow_mul]; norm_num
  have h3H' : 2 ^ H' ≤ 3 ^ o := le_trans (Nat.pow_le_pow_right (by norm_num) (by omega)) hH1
  have h3odd : 3 ^ o % 2 = 1 := Nat.odd_iff.1 (Odd.pow (by decide))
  -- the free block
  have hBs' : ∀ L, Lc ≤ L → L5342.wavg (fun c => if Good M₀ M₁ Ws η c then 0 else 1) L ≤
      Bs / Lc := by
    intro L hL
    refine (hBs L (by omega) (by omega)).trans ?_
    exact div_le_div_of_nonneg_left hBs0 hLcr (by exact_mod_cast hL)
  have hBi' : ∀ L, Lc ≤ L → L5342.wavg (fun c => if Good M₀ M₁ Wi η c then 0 else 1) L ≤
      Bi / Lc := by
    intro L hL
    refine (hBi L (by omega) (by omega)).trans ?_
    exact div_le_div_of_nonneg_left hBi0 hLcr (by exact_mod_cast hL)
  have hsmall : 2 * J * Bs + 14 * J * Bi < (Lc : ℝ) := by
    have : ((s₀ + Ws + Wi + N₁ + 8 * Wi + 5 : ℕ) : ℝ) ≥ 5 := by
      have : 5 ≤ s₀ + Ws + Wi + N₁ + 8 * Wi + 5 := by omega
      exact_mod_cast this
    linarith
  obtain ⟨U, hU, hUs, hUmid, hUlow⟩ := exists_good_U (Good M₀ M₁ Ws η) (Good M₀ M₁ Wi η) Bs Bi
    K Lc J H' Ji (3 ^ o) (c + 3 ^ o * (P₀ * 2 ^ K)) hLc1 hK h3odd h3H' h3K hJi1 hJiLc hJiJ
    hBs' hBi' hsmall
  -- the pair
  obtain ⟨t, ht⟩ : ∃ t, t = P₀ * 2 ^ K + U := ⟨_, rfl⟩
  have ht2 : 2 ≤ t := by
    have h1 : 2 ≤ 2 ^ K := by
      calc 2 = 2 ^ 1 := by norm_num
        _ ≤ 2 ^ K := Nat.pow_le_pow_right (by norm_num) (by omega)
    have h2 : 2 ^ K ≤ P₀ * 2 ^ K := Nat.le_mul_of_pos_left _ (by omega)
    omega
  obtain ⟨X, hX⟩ : ∃ X, X = c + 3 ^ o * t := ⟨_, rfl⟩
  have hXκ : X = c + 3 ^ o * (P₀ * 2 ^ K) + 3 ^ o * U := by rw [hX, ht]; ring
  have hdesc : g X ≤ g (R + 2 ^ m * t) := by
    have h1 : collatzT^[m] (R + 2 ^ m * t) = X := by rw [hX]; exact (hspec t).1
    rw [← h1]
    refine g_descent_iter g hD _ m fun i hi => ?_
    have h2 := (hspec t).2.2 i hi.le
    have h3 : 2 ^ (m - i) * 2 ≤ 2 ^ (m - i) * t := Nat.mul_le_mul_left _ ht2
    have h4 : 1 ≤ 2 ^ (m - i) := Nat.one_le_two_pow
    omega
  -- the source side
  have hns1 : 1 ≤ R + 2 ^ m * t := by
    have : t ≤ 2 ^ m * t := Nat.le_mul_of_pos_left _ (by positivity)
    omega
  have hns_st : st M₀ M₁ a (R + 2 ^ m * t) = wprod M₀ M₁ (x ++ (L5342.toBits K U ++
      L5342.toBits m R)) *ᵥ st M₀ M₁ a Ppre := by
    rw [show R + 2 ^ m * t = t * 2 ^ m + R by ring, st_shift _ _ _ (by omega) hRlt, ht,
      st_shift _ _ _ hP₀1 hU, hP₀st, st_append, st_append]
  obtain ⟨hfS, hcellS⟩ := srcCells_spec K m J Lc U R Ws hK hm (by omega) hJ1
  have hgoodS : ∀ c ∈ srcCells K m J Lc U R, Good M₀ M₁ Ws η c := by
    intro c hcmem
    rw [srcCells, List.mem_append, List.mem_map, List.mem_map] at hcmem
    rcases hcmem with ⟨j, hj, rfl⟩ | ⟨j, hj, rfl⟩
    · exact hUs j (List.mem_range.1 hj)
    · exact hRgood j (List.mem_range.1 hj)
  have hNs : (srcCells K m J Lc U R).flatten.length = K + m := by
    rw [hfS, List.length_append, L5342.toBits_length, L5342.toBits_length]
  have hsrc := hN₁ Ws Lc η (1 / J) x (srcCells K m J Lc U R) (st M₀ M₁ a Ppre) hxl hLc1 hη0.le
    (by positivity) hcellS hgoodS (hst0 Ppre) (by rw [hNs]; omega)
  rw [hNs, hfS, ← hns_st, ← hP₀st, ← hS₀, ← hSpre] at hsrc
  -- the image side
  obtain ⟨hXge, hXlt⟩ := image_bounds P₀ o c K U H₀ hP₀1 hclt hU hH1 hH2
  rw [← ht, ← hX] at hXge hXlt
  have hKH : K + H' + Wi = K + H₀ := by omega
  obtain ⟨hX_st, hZ_st⟩ := st_image (M₀ := M₀) (M₁ := M₁) (a := a) X K H' Wi (by rw [hKH]; exact hXge)
  have hZ₃e : X / 2 ^ K / 2 ^ H' / 2 ^ Wi = X / 2 ^ (K + H₀) := by
    rw [Nat.div_div_eq_div_mul, Nat.div_div_eq_div_mul, ← pow_add, ← pow_add, ← add_assoc, hKH]
  have hZ₂e : X / 2 ^ K / 2 ^ H' = X / 2 ^ (K + H') := by
    rw [Nat.div_div_eq_div_mul, ← pow_add]
  have hZ₃Y : X / 2 ^ K / 2 ^ H' / 2 ^ Wi < 2 * P₀ + 4 := by
    rw [hZ₃e]; exact (Nat.div_lt_iff_lt_mul (by positivity)).2 (by rw [mul_comm]; exact hXlt)
  have hZ₂Y : X / 2 ^ K / 2 ^ H' < (2 * P₀ + 4) * 2 ^ Wi := by
    rw [hZ₂e]
    refine (Nat.div_lt_iff_lt_mul (by positivity)).2 ?_
    calc X < 2 ^ (K + H₀) * (2 * P₀ + 4) := hXlt
      _ = (2 * P₀ + 4) * 2 ^ Wi * 2 ^ (K + H') := by rw [← hKH, pow_add]; ring
  have hZ₂1 : 1 ≤ X / 2 ^ K / 2 ^ H' := by
    rw [hZ₂e, Nat.one_le_div_iff (by positivity)]
    exact le_trans (Nat.pow_le_pow_right (by norm_num) (by omega)) hXge
  have hX1 : 1 ≤ X := le_trans Nat.one_le_two_pow hXge
  obtain ⟨hfI, hcellI⟩ := imgCells_spec H' K J Lc Ji (X / 2 ^ K) X Wi hK (by omega) hJ1 hJi1
    hJiLc hH'lt
  have hgoodI : ∀ c ∈ imgCells H' K J Lc Ji (X / 2 ^ K) X, Good M₀ M₁ Wi η c := by
    intro c hcmem
    rw [imgCells, List.mem_append, List.mem_map] at hcmem
    rcases hcmem with hp | ⟨j, hj, rfl⟩
    · rw [hXκ] at hp
      exact hUmid c hp
    · rw [hXκ]; exact hUlow j (List.mem_range.1 hj)
  have hNi : (imgCells H' K J Lc Ji (X / 2 ^ K) X).flatten.length = H' + K := by
    rw [hfI, List.length_append, L5342.toBits_length, L5342.toBits_length]
  have himg := hN₁ Wi Lc η (1 / J) (L5342.toBits Wi (X / 2 ^ K / 2 ^ H'))
    (imgCells H' K J Lc Ji (X / 2 ^ K) X) (st M₀ M₁ a (X / 2 ^ K / 2 ^ H' / 2 ^ Wi))
    (L5342.toBits_length _ _) hLc1 hη0.le (by positivity) hcellI hgoodI (hst0 _)
    (by rw [hNi]; omega)
  rw [hNi, hfI, ← hX_st, ← hZ_st] at himg
  -- the error budgets
  have hLC : ∀ W : ℕ, W ≤ Ws + Wi → 16 * C * (1 + W) * Smax ≤ δ * Lc := by
    intro W hW
    have hWr : (W : ℝ) ≤ Ws + Wi := by exact_mod_cast hW
    have h1 : 16 * C * (1 + Ws + Wi) * Smax / δ ≤ Lc := by
      have : (0 : ℝ) ≤ ((s₀ + Ws + Wi + N₁ + 8 * Wi + 5 : ℕ) : ℝ) := by positivity
      linarith
    rw [div_le_iff₀ hδ0] at h1
    have h2 : 16 * C * (1 + W) ≤ 16 * C * (1 + Ws + Wi) :=
      mul_le_mul_of_nonneg_left (by linarith) (by linarith)
    have h3 := mul_le_mul_of_nonneg_right h2 hSmax0.le
    linarith
  have hEs := err_bound C (ρ₁ ^ Ws) Lc Ws J η Spre Smax δ hC0 hSpre0 (by rw [hSmax]; linarith)
    hδ0 hWs hLcr (by positivity) (hLC Ws (by omega)) hJpos hJC hη hSmax0
  have hZ3S : ∑ j, st M₀ M₁ a (X / 2 ^ K / 2 ^ H' / 2 ^ Wi) j ≤ Simg := by
    rw [hSimg]; exact hSle _ _ hZ₃Y
  have hZ3S0 : 0 ≤ ∑ j, st M₀ M₁ a (X / 2 ^ K / 2 ^ H' / 2 ^ Wi) j :=
    Finset.sum_nonneg fun j _ => hst0 _ j
  have hEi := err_bound C (ρ₁ ^ Wi) Lc Wi J η (∑ j, st M₀ M₁ a (X / 2 ^ K / 2 ^ H' / 2 ^ Wi) j)
    Smax δ hC0 hZ3S0 (by rw [hSmax]; linarith) hδ0
    (le_trans (mul_le_mul_of_nonneg_left hZ3S (mul_nonneg hC0 (pow_nonneg hρ₁0 _))) hWi)
    hLcr (by positivity) (hLC Wi (by omega)) hJpos hJC hη hSmax0
  have hZ2S : ∑ j, st M₀ M₁ a (X / 2 ^ K / 2 ^ H') j ≤ Simg' := by
    rw [hSimg']; exact hSle _ _ hZ₂Y
  have hZ2S0 : 0 ≤ ∑ j, st M₀ M₁ a (X / 2 ^ K / 2 ^ H') j := Finset.sum_nonneg fun j _ => hst0 _ j
  -- the two sides
  have hFs0 : (0 : ℝ) ≤ (((K + m : ℕ) : ℝ) + 1) ^ q := by positivity
  have hFi0 : (0 : ℝ) ≤ (((H' + K : ℕ) : ℝ) + 1) ^ q := by positivity
  have hgs := side_upper (g (R + 2 ^ m * t)) (phiL lam (st M₀ M₁ a P₀)) ε₁ S₀
    (C * (ρ₁ ^ Ws + 1 / Lc + Ws / Lc + 1 / J + η) * Spre) _ Hs δ
    (by rw [hg _ hns1]; exact hsrc) hP₀φ (hε₁S S₀ hS₀0 (by linarith)) hEs hFs0
  have hgi := side_lower (g X) (phiL lam (st M₀ M₁ a (X / 2 ^ K / 2 ^ H'))) ε₁
    (∑ j, st M₀ M₁ a (X / 2 ^ K / 2 ^ H') j)
    (C * (ρ₁ ^ Wi + 1 / Lc + Wi / Lc + 1 / J + η) *
      ∑ j, st M₀ M₁ a (X / 2 ^ K / 2 ^ H' / 2 ^ Wi) j) _ Hs δ
    (by rw [hg _ hX1]; exact himg) (hHsle _ hZ₂1) (hε₁S _ hZ2S0 (by linarith)) hEi hFi0
  have hratio := ratio_pow q (K + m) (H' + K) hq1 (by omega)
  have := final_ineq Hs δ _ _ _ _ hδ hHs0 (by positivity) hratio hgs hgi
  linarith

/-- The claim: weak-descent rigidity and the failure of every strict rule. -/
theorem claim : statement :=
  statement_of_criticalExcluded (criticalExcluded_of_core coreContra)

end Collatz.L5356
