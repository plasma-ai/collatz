/-
Collatz/ModelsComputation/L5337_SignedQuadraticAlgebraObstruction/Proof.lean -- proof of claim L5337.

Wiki claim: wiki/theory/models_computation/weak_proper_interpretations/L5337_signed_quadratic_algebra_obstruction
(see Statement.lean for the statement transcription; the card's
_proof.md page carries the prose proof this module renders).

Proof route:

* Words and norms: the canonical word of `2^b n + j` splits the digit
  product (`amat_concat`); the squared Frobenius norm is
  submultiplicative (`fro2_mul_le`), and a continuous positive
  quadratic function dominates the squared norm
  (`exists_pos_mul_norm_sq_le`), which gives the lower bound of `H`
  (`posDef_lower`).
* The rate: `S_N = Σ_{|w|=N} ‖A_w‖_F^2` is submultiplicative
  (`wsum_add_le`); `rho = inf_N S_N^(1/N)` (`rho`) satisfies
  `rho^N ≤ S_N` (`rho_pow_le_wsum`), and Jensen bounds the fair average
  of `log max(‖A_w‖_F^2, 1)` by `r (log kappa + ε)`,
  `kappa = max(rho/2, 1)` (`fair_rate_le`).
* Periodic windows: subadditivity and a sliding-window count bound a
  long window of a periodic digit sequence by its period's `r`-window
  average (`glogw_periodic_le`); the period measures of L5334 against
  the window function turn normal periods into that average bound
  (`period_avg_le`).
* Irreducibility: case (ii) makes every matrix preserve an invariant row
  space (`rowIrred_of_adjoin`); case (i) has no real left eigenvector
  (`disc_neg_of_nonreal`, `rowIrred_of_two`). Prefix rows observe every
  complex eigenvector (`exists_prefix`), and by Cayley-Hamilton the unit
  suffixes `0^j 1`, `j < d`, observe every row (`exists_suffix`).
* (SPB): pumping an eigenvector of `A_v` gives `W(n_k) ≥ c |z|^(2k)`
  along numerators prime to 3 (`lower_family`); the integral inverse
  sources of L5334 (claim) with weakness give
  `W(n_k) ≤ C (kappa e^(2ε))^(l k)` (`upper_family`); hence
  `|z|^2 ≤ kappa^|v|` for every complex eigenvalue (`spb`).
* The uniform product bound `‖A_w‖_F^2 ≤ C kappa^|w|`: in case (ii)
  word products span the matrices and traces of word products bound the
  entries (`uniform_of_adjoin`); in case (i) the trace, twisted trace and
  determinant form is positive definite (`phi2_pos`, `uniform_two`).
  With `rho ≤ 2` this bounds `W`.
* `rho > 2` is impossible: Cesàro averages of `Σ A_w A_w^T / rho^|w|`
  give a positive semidefinite Perron eigenmatrix `V` of
  `X ↦ F X F^T + T X T^T` (`exists_perron`), in place of the prose's
  Brouwer step, positive along `alpha` by irreducibility; the cell
  masses `μ_L` have bounded density and an energy argument
  equidistributes them in residue classes (`ap_equidist`), in place of
  the prose's entropy step. The progressions
  `2^K(q+1) - 1 → 3^K(q+1) - 1` then force
  `rho^(floor(K log_2 3)) ≤ D (3 rho / 2)^K` for every `K`
  (`no_growth`), contradicting `rho > 2` (`growth_contra`).
* `T = 0` makes `W` vanish beyond `n = 4` (`bounded_of_T_zero`); a
  bounded value is not uniformly proper (`claim`).
-/
import Collatz.ModelsComputation.L5337_SignedQuadraticAlgebraObstruction.Statement
import Collatz.ModelsComputation.L5334_IntegralInverseNormalPeriods.Proof

namespace Collatz.L5337

open Matrix Collatz.L5334

/-! ## Words, binary tails and digit products -/

section Words

variable {d : ℕ} (F T : Matrix (Fin d) (Fin d) ℝ)

theorem wordMatrix_nil : wordMatrix F T [] = 1 := by
  simp [wordMatrix]

theorem wordMatrix_append (u v : List Bool) :
    wordMatrix F T (u ++ v) = wordMatrix F T u * wordMatrix F T v := by
  simp [wordMatrix, List.prod_append]

theorem wordMatrix_cons (b : Bool) (w : List Bool) :
    wordMatrix F T (b :: w) = cond b T F * wordMatrix F T w := by
  simp [wordMatrix]

theorem wordMatrix_singleton (b : Bool) : wordMatrix F T [b] = cond b T F := by
  simp [wordMatrix]

theorem wordMatrix_replicate (k : ℕ) (v : List Bool) :
    wordMatrix F T (List.replicate k v).flatten = wordMatrix F T v ^ k := by
  induction k with
  | zero => simp [wordMatrix_nil]
  | succ k ih =>
    rw [List.replicate_succ', List.flatten_append, wordMatrix_append, ih]
    simp [pow_succ]

theorem binTail_one : binTail 1 = [] := by
  simp [binTail, Nat.one_bits]

theorem bits_reverse_ne_nil {n : ℕ} (hn : n ≠ 0) : n.bits.reverse ≠ [] := by
  simp only [ne_eq, List.reverse_eq_nil_iff]
  intro h
  apply hn
  have h1 := Nat.size_eq_bits_len n
  rw [h, List.length_nil] at h1
  exact Nat.size_eq_zero.mp h1.symm

theorem binTail_double {n : ℕ} (hn : n ≠ 0) : binTail (2 * n) = binTail n ++ [false] := by
  unfold binTail
  rw [Nat.bit0_bits n hn, List.reverse_cons, List.tail_append_of_ne_nil (bits_reverse_ne_nil hn)]

theorem binTail_double_add_one {n : ℕ} (hn : n ≠ 0) :
    binTail (2 * n + 1) = binTail n ++ [true] := by
  unfold binTail
  rw [Nat.bit1_bits n, List.reverse_cons, List.tail_append_of_ne_nil (bits_reverse_ne_nil hn)]

/-- The digit product of the canonical word of `n`. -/
noncomputable def amat (n : ℕ) : Matrix (Fin d) (Fin d) ℝ :=
  wordMatrix F T (binTail n)

theorem amat_one : amat F T 1 = 1 := by
  simp [amat, binTail_one, wordMatrix_nil]

theorem amat_double {n : ℕ} (hn : n ≠ 0) : amat F T (2 * n) = amat F T n * F := by
  simp [amat, binTail_double hn, wordMatrix_append, wordMatrix_singleton]

theorem amat_double_add_one {n : ℕ} (hn : n ≠ 0) : amat F T (2 * n + 1) = amat F T n * T := by
  simp [amat, binTail_double_add_one hn, wordMatrix_append, wordMatrix_singleton]

/-- Concatenation: the low `b` bits of `2^b n + j` multiply on the right. -/
theorem amat_concat {n : ℕ} (hn : n ≠ 0) (b : ℕ) :
    ∀ j < 2 ^ b, amat F T (2 ^ b * n + j) = amat F T n * amat F T (2 ^ b + j) := by
  induction b with
  | zero =>
    intro j hj
    have : j = 0 := by simpa using hj
    subst this
    simp [amat_one]
  | succ b ih =>
    intro j hj
    have hj2 : j / 2 < 2 ^ b := by rw [pow_succ] at hj; omega
    have hm : 2 ^ b * n + j / 2 ≠ 0 := by
      have := Nat.one_le_two_pow (n := b); positivity
    have hm' : 2 ^ b + j / 2 ≠ 0 := by positivity
    have hp1 : 2 ^ (b + 1) * n = 2 * (2 ^ b * n) := by ring
    have hp2 : 2 ^ (b + 1) = 2 * 2 ^ b := by ring
    rcases Nat.mod_two_eq_zero_or_one j with h | h
    · have e1 : 2 ^ (b + 1) * n + j = 2 * (2 ^ b * n + j / 2) := by omega
      have e2 : 2 ^ (b + 1) + j = 2 * (2 ^ b + j / 2) := by omega
      rw [e1, e2, amat_double F T hm, amat_double F T hm', ih _ hj2, mul_assoc]
    · have e1 : 2 ^ (b + 1) * n + j = 2 * (2 ^ b * n + j / 2) + 1 := by omega
      have e2 : 2 ^ (b + 1) + j = 2 * (2 ^ b + j / 2) + 1 := by omega
      rw [e1, e2, amat_double_add_one F T hm, amat_double_add_one F T hm', ih _ hj2, mul_assoc]

theorem binTail_length_pow_add {L i : ℕ} (hi : i < 2 ^ L) : (binTail (2 ^ L + i)).length = L := by
  rw [binTail_length]
  have h1 : (2 ^ L + i).size ≤ L + 1 := by
    rw [Nat.size_le, pow_succ]; omega
  have h2 : L < (2 ^ L + i).size := by
    rw [Nat.lt_size]; omega
  omega

theorem wordValue_cons_true_concat (w : List Bool) (b : Bool) :
    wordValue (true :: (w ++ [b])) = 2 * wordValue (true :: w) + b.toNat := by
  simp [wordValue, List.foldl_append]

theorem wordValue_cons_true_pos (w : List Bool) : 0 < wordValue (true :: w) := by
  have := foldl_ge w 1
  simp only [wordValue, List.foldl_cons]
  have h2 : 0 < 2 ^ w.length := by positivity
  simp at this ⊢
  omega

theorem binTail_wordValue (w : List Bool) : binTail (wordValue (true :: w)) = w := by
  induction w using List.reverseRecOn with
  | nil => simp [wordValue, binTail_one]
  | append_singleton w b ih =>
    rw [wordValue_cons_true_concat]
    have hne : wordValue (true :: w) ≠ 0 := (wordValue_cons_true_pos w).ne'
    cases b
    · simp only [Bool.toNat_false, add_zero]
      rw [binTail_double hne, ih]
    · simp only [Bool.toNat_true]
      rw [binTail_double_add_one hne, ih]

theorem amat_wordValue (w : List Bool) : amat F T (wordValue (true :: w)) = wordMatrix F T w := by
  simp [amat, binTail_wordValue]

/-- The canonical word of `2^r + z`, `z < 2^r`, lists the bits of `z`
from the top. -/
theorem binTail_pow_add {r z : ℕ} (hz : z < 2 ^ r) :
    binTail (2 ^ r + z) = List.ofFn (fun i : Fin r => z.testBit (r - 1 - i)) := by
  apply List.ext_getElem
  · simp [binTail_length_pow_add hz]
  · intro i h1 h2
    rw [binTail_getElem, List.getElem_ofFn]
    have hs : (2 ^ r + z).size = r + 1 := by
      have := binTail_length_pow_add hz
      rw [binTail_length] at this
      have : 0 < (2 ^ r + z).size := Nat.size_pos.mpr (by positivity)
      omega
    simp only [List.length_ofFn] at h2
    rw [hs, show r + 1 - 2 - i = r - 1 - i by omega, Nat.testBit_two_pow_add_gt (by omega)]

end Words

/-! ## Weak chains -/

theorem collatzT_le_two {y : ℕ} (hy : y ≤ 2) : collatzT y ≤ 2 := by
  interval_cases y <;> decide

theorem iterate_le_two {x i : ℕ} (h : collatzT^[i] x ≤ 2) : ∀ j, collatzT^[i + j] x ≤ 2 := by
  intro j
  induction j with
  | zero => simpa using h
  | succ j ih =>
    rw [← add_assoc, Function.iterate_succ_apply']
    exact collatzT_le_two ih

/-- A weak value does not increase along an actual orbit segment ending
at a value at least 3. -/
theorem weak_chain {W : ℕ → ℝ} (hW : IsWeak W) {x m : ℕ} (hm : 3 ≤ collatzT^[m] x) :
    W (collatzT^[m] x) ≤ W x := by
  have hall : ∀ i < m, 2 ≤ collatzT^[i] x := by
    intro i hi
    by_contra hlt
    have := iterate_le_two (x := x) (i := i) (by omega) (m - i)
    rw [show i + (m - i) = m by omega] at this
    omega
  clear hm
  induction m with
  | zero => simp
  | succ m ih =>
    rw [Function.iterate_succ_apply']
    exact (hW _ (hall m (by omega))).trans (ih fun i hi => hall i (by omega))

end Collatz.L5337

namespace Collatz.L5337

open Matrix Collatz.L5334

/-! ## Squared norms -/

section Norms

variable {d : ℕ}

/-- The squared Frobenius norm. -/
def fro2 (M : Matrix (Fin d) (Fin d) ℝ) : ℝ :=
  ∑ i, ∑ j, M i j ^ 2

/-- The squared Euclidean norm of a row. -/
def nsq (x : Fin d → ℝ) : ℝ :=
  x ⬝ᵥ x

theorem fro2_nonneg (M : Matrix (Fin d) (Fin d) ℝ) : 0 ≤ fro2 M := by
  unfold fro2; positivity

theorem nsq_nonneg (x : Fin d → ℝ) : 0 ≤ nsq x := by
  unfold nsq dotProduct; exact Finset.sum_nonneg fun i _ => mul_self_nonneg _

theorem nsq_eq_sum (x : Fin d → ℝ) : nsq x = ∑ i, x i ^ 2 := by
  simp [nsq, dotProduct, sq]

theorem fro2_mul_le (A B : Matrix (Fin d) (Fin d) ℝ) : fro2 (A * B) ≤ fro2 A * fro2 B := by
  unfold fro2
  calc ∑ i, ∑ j, (A * B) i j ^ 2
      ≤ ∑ i, ∑ j, (∑ k, A i k ^ 2) * (∑ k, B k j ^ 2) := by
        apply Finset.sum_le_sum; intro i _
        apply Finset.sum_le_sum; intro j _
        rw [mul_apply]
        exact Finset.sum_mul_sq_le_sq_mul_sq _ _ _
    _ = (∑ i, ∑ k, A i k ^ 2) * ∑ j, ∑ k, B k j ^ 2 := by
        rw [Finset.sum_mul]
        apply Finset.sum_congr rfl; intro i _
        rw [Finset.mul_sum]
    _ = (∑ i, ∑ j, A i j ^ 2) * ∑ i, ∑ j, B i j ^ 2 := by
        rw [Finset.sum_comm (f := fun j k => B k j ^ 2)]

theorem nsq_vecMul_le (x : Fin d → ℝ) (A : Matrix (Fin d) (Fin d) ℝ) :
    nsq (x ᵥ* A) ≤ nsq x * fro2 A := by
  rw [nsq_eq_sum, nsq_eq_sum, fro2]
  calc ∑ j, (x ᵥ* A) j ^ 2 ≤ ∑ j, (∑ i, x i ^ 2) * ∑ i, A i j ^ 2 := by
        apply Finset.sum_le_sum; intro j _
        simp only [vecMul, dotProduct]
        exact Finset.sum_mul_sq_le_sq_mul_sq _ _ _
    _ = (∑ i, x i ^ 2) * ∑ i, ∑ j, A i j ^ 2 := by
        rw [← Finset.mul_sum, Finset.sum_comm]

theorem fro2_one : fro2 (1 : Matrix (Fin d) (Fin d) ℝ) = d := by
  simp [fro2, one_apply]

theorem fro2_eq_trace (A : Matrix (Fin d) (Fin d) ℝ) : fro2 A = (A * Aᵀ).trace := by
  simp [fro2, trace, mul_apply, sq]

/-- A quadratic form is bounded by the absolute entry sum. -/
theorem quad_le (M : Matrix (Fin d) (Fin d) ℝ) (x : Fin d → ℝ) :
    x ⬝ᵥ (M *ᵥ x) ≤ (∑ i, ∑ j, |M i j|) * nsq x := by
  have hx : ∀ i j, |x i * x j| ≤ nsq x := by
    intro i j
    rw [nsq_eq_sum, abs_mul]
    have hi : x i ^ 2 ≤ ∑ k, x k ^ 2 :=
      Finset.single_le_sum (f := fun k => x k ^ 2) (fun k _ => sq_nonneg _) (Finset.mem_univ i)
    have hj : x j ^ 2 ≤ ∑ k, x k ^ 2 :=
      Finset.single_le_sum (f := fun k => x k ^ 2) (fun k _ => sq_nonneg _) (Finset.mem_univ j)
    nlinarith [sq_nonneg (|x i| - |x j|), sq_abs (x i), sq_abs (x j), abs_nonneg (x i),
      abs_nonneg (x j)]
  simp only [dotProduct, mulVec, Finset.mul_sum, Finset.sum_mul]
  apply Finset.sum_le_sum; intro i _
  apply Finset.sum_le_sum; intro j _
  calc x i * (M i j * x j) ≤ |x i * (M i j * x j)| := le_abs_self _
    _ = |M i j| * |x i * x j| := by simp only [abs_mul]; ring
    _ ≤ |M i j| * nsq x := mul_le_mul_of_nonneg_left (hx i j) (abs_nonneg _)

/-- The letter bound `G`. -/
noncomputable def letterBound (F T : Matrix (Fin d) (Fin d) ℝ) : ℝ :=
  max (max (fro2 F) (fro2 T)) 1

theorem one_le_letterBound (F T : Matrix (Fin d) (Fin d) ℝ) : 1 ≤ letterBound F T :=
  le_max_right _ _

theorem fro2_wordMatrix_le (F T : Matrix (Fin d) (Fin d) ℝ) (w : List Bool) :
    fro2 (wordMatrix F T w) ≤ d * letterBound F T ^ w.length := by
  induction w with
  | nil => simp [wordMatrix_nil, fro2_one]
  | cons b w ih =>
    rw [wordMatrix_cons, List.length_cons, pow_succ]
    have hb : fro2 (cond b T F) ≤ letterBound F T := by
      cases b
      · exact (le_max_left _ _).trans (le_max_left _ _)
      · exact (le_max_right _ _).trans (le_max_left _ _)
    calc fro2 (cond b T F * wordMatrix F T w) ≤ fro2 (cond b T F) * fro2 (wordMatrix F T w) :=
          fro2_mul_le _ _
      _ ≤ letterBound F T * (d * letterBound F T ^ w.length) :=
          mul_le_mul hb ih (fro2_nonneg _) ((zero_le_one).trans (one_le_letterBound F T))
      _ = d * (letterBound F T ^ w.length * letterBound F T) := by ring

end Norms

/-! ## Positive homogeneous quadratic functions -/

/-- A continuous function, homogeneous of degree two and positive off
the origin, dominates a multiple of the squared norm. -/
theorem exists_pos_mul_norm_sq_le {E : Type} [NormedAddCommGroup E] [NormedSpace ℝ E]
    [FiniteDimensional ℝ E] (φ : E → ℝ) (hc : Continuous φ)
    (hh : ∀ (c : ℝ) (x : E), φ (c • x) = c ^ 2 * φ x) (hp : ∀ x, x ≠ 0 → 0 < φ x) :
    ∃ c > 0, ∀ x, c * ‖x‖ ^ 2 ≤ φ x := by
  have h0 : φ 0 = 0 := by
    have := hh 0 0
    simpa using this
  rcases subsingleton_or_nontrivial E with hE | hE
  · refine ⟨1, one_pos, fun x => ?_⟩
    rw [Subsingleton.elim x 0, h0, norm_zero]; simp
  · obtain ⟨x₀, hx₀, hmin⟩ := (isCompact_sphere (0 : E) 1).exists_isMinOn
      (NormedSpace.sphere_nonempty.mpr zero_le_one) hc.continuousOn
    have hx₀n : ‖x₀‖ = 1 := by simpa using hx₀
    have hx₀0 : x₀ ≠ 0 := by
      intro h; rw [h, norm_zero] at hx₀n; exact zero_ne_one hx₀n
    refine ⟨φ x₀, hp x₀ hx₀0, fun x => ?_⟩
    rcases eq_or_ne x 0 with rfl | hx
    · rw [h0, norm_zero]; simp
    · have hn : 0 < ‖x‖ := norm_pos_iff.mpr hx
      set u := ‖x‖⁻¹ • x with hu
      have hus : u ∈ Metric.sphere (0 : E) 1 := by
        simp [hu, norm_smul, hn.ne']
      have hxu : x = ‖x‖ • u := by
        rw [hu, smul_smul, mul_inv_cancel₀ hn.ne', one_smul]
      have := hmin hus
      rw [hxu, hh, norm_smul, norm_norm]
      have hu1 : ‖u‖ = 1 := by simpa using hus
      rw [hu1, mul_one, mul_comm]
      exact mul_le_mul_of_nonneg_left this (sq_nonneg _)

/-- The same bound for rows, in the squared Euclidean norm. -/
theorem exists_pos_mul_nsq_le {d : ℕ} (φ : (Fin d → ℝ) → ℝ) (hc : Continuous φ)
    (hh : ∀ (c : ℝ) (x : Fin d → ℝ), φ (c • x) = c ^ 2 * φ x) (hp : ∀ x, x ≠ 0 → 0 < φ x) :
    ∃ c > 0, ∀ x, c * nsq x ≤ φ x := by
  obtain ⟨c, hc0, hcx⟩ := exists_pos_mul_norm_sq_le φ hc hh hp
  refine ⟨c / (d + 1), by positivity, fun x => ?_⟩
  have hx : nsq x ≤ (d + 1) * ‖x‖ ^ 2 := by
    rw [nsq_eq_sum]
    calc ∑ i, x i ^ 2 ≤ ∑ _i : Fin d, ‖x‖ ^ 2 := by
          apply Finset.sum_le_sum; intro i _
          have := norm_le_pi_norm x i
          rw [Real.norm_eq_abs] at this
          rw [← sq_abs]
          exact pow_le_pow_left₀ (abs_nonneg _) this 2
      _ = d * ‖x‖ ^ 2 := by simp
      _ ≤ (d + 1) * ‖x‖ ^ 2 := by nlinarith [sq_nonneg ‖x‖]
  calc c / (d + 1) * nsq x ≤ c / (d + 1) * ((d + 1) * ‖x‖ ^ 2) :=
        mul_le_mul_of_nonneg_left hx (by positivity)
    _ = c * ‖x‖ ^ 2 := by field_simp
    _ ≤ φ x := hcx x

/-- A positive definite form dominates a multiple of the squared norm. -/
theorem posDef_lower {d : ℕ} {H : Matrix (Fin d) (Fin d) ℝ} (hH : H.PosDef) :
    ∃ c > 0, ∀ x, c * nsq x ≤ x ⬝ᵥ (H *ᵥ x) := by
  apply exists_pos_mul_nsq_le
  · fun_prop
  · intro c x
    rw [mulVec_smul, dotProduct_smul, smul_dotProduct, smul_eq_mul, smul_eq_mul]; ring
  · intro x hx
    have := hH.dotProduct_mulVec_pos hx
    simpa using this

end Collatz.L5337

namespace Collatz.L5337

open Matrix Collatz.L5334

/-! ## Level sums, the growth rate and the fair rate bound -/

theorem sum_range_mul_split (m n : ℕ) (f : ℕ → ℝ) :
    ∑ i ∈ Finset.range (m * n), f i = ∑ i ∈ Finset.range m, ∑ j ∈ Finset.range n, f (i * n + j) := by
  induction m with
  | zero => simp
  | succ m ih =>
    rw [show (m + 1) * n = m * n + n by ring, Finset.sum_range_add, ih, Finset.sum_range_succ]

section Rate

variable {d : ℕ} (F T : Matrix (Fin d) (Fin d) ℝ)

/-- `S_N`: the sum of `‖A_w‖_F^2` over the words of length `N`. -/
noncomputable def wsum (N : ℕ) : ℝ :=
  ∑ i ∈ Finset.range (2 ^ N), fro2 (amat F T (2 ^ N + i))

theorem wsum_nonneg (N : ℕ) : 0 ≤ wsum F T N :=
  Finset.sum_nonneg fun _ _ => fro2_nonneg _

theorem amat_split (a b i j : ℕ) (hj : j < 2 ^ b) :
    amat F T (2 ^ (a + b) + (i * 2 ^ b + j)) = amat F T (2 ^ a + i) * amat F T (2 ^ b + j) := by
  rw [← amat_concat F T (by positivity) b j hj]
  congr 1; ring

theorem wsum_add_le (a b : ℕ) : wsum F T (a + b) ≤ wsum F T a * wsum F T b := by
  unfold wsum
  rw [pow_add, sum_range_mul_split, Finset.sum_mul]
  apply Finset.sum_le_sum; intro i _
  rw [Finset.mul_sum]
  apply Finset.sum_le_sum; intro j hj
  rw [← pow_add, amat_split F T a b i j (Finset.mem_range.mp hj)]
  exact fro2_mul_le _ _

theorem wsum_mul_le (N : ℕ) : ∀ m, 1 ≤ m → wsum F T (m * N) ≤ wsum F T N ^ m := by
  intro m hm
  induction m, hm using Nat.le_induction with
  | base => simp
  | succ m hm ih =>
    rw [show (m + 1) * N = m * N + N by ring, pow_succ]
    exact (wsum_add_le F T _ _).trans
      (mul_le_mul_of_nonneg_right ih (wsum_nonneg F T N))

/-- The exponential growth rate `rho = inf_N S_N^(1/N)`. -/
noncomputable def rho : ℝ :=
  sInf {c : ℝ | 0 ≤ c ∧ ∃ N, 1 ≤ N ∧ wsum F T N ≤ c ^ N}

theorem rho_set_nonempty : {c : ℝ | 0 ≤ c ∧ ∃ N, 1 ≤ N ∧ wsum F T N ≤ c ^ N}.Nonempty :=
  ⟨wsum F T 1, wsum_nonneg F T 1, 1, le_rfl, by simp⟩

theorem rho_set_bdd : BddBelow {c : ℝ | 0 ≤ c ∧ ∃ N, 1 ≤ N ∧ wsum F T N ≤ c ^ N} :=
  ⟨0, fun _ hc => hc.1⟩

theorem rho_nonneg : 0 ≤ rho F T :=
  le_csInf (rho_set_nonempty F T) fun _ hc => hc.1

theorem exists_wsum_le_of_rho_lt {c : ℝ} (hc : rho F T < c) :
    ∃ N, 1 ≤ N ∧ wsum F T N ≤ c ^ N := by
  obtain ⟨c', ⟨hc'0, N, hN, hN'⟩, hc'⟩ := exists_lt_of_csInf_lt (rho_set_nonempty F T) hc
  exact ⟨N, hN, hN'.trans (pow_le_pow_left₀ hc'0 hc'.le N)⟩

theorem rho_pow_le_wsum {N : ℕ} (hN : 1 ≤ N) : rho F T ^ N ≤ wsum F T N := by
  set c := wsum F T N ^ ((N : ℝ)⁻¹) with hc
  have hc0 : 0 ≤ c := Real.rpow_nonneg (wsum_nonneg F T N) _
  have hcN : c ^ N = wsum F T N := Real.rpow_inv_natCast_pow (wsum_nonneg F T N) (by omega)
  have : rho F T ≤ c := csInf_le (rho_set_bdd F T) ⟨hc0, N, hN, hcN.ge⟩
  rw [← hcN]
  exact pow_le_pow_left₀ (rho_nonneg F T) this N

/-- `kappa = max(rho/2, 1)`. -/
noncomputable def kappa : ℝ :=
  max (rho F T / 2) 1

theorem one_le_kappa : 1 ≤ kappa F T := le_max_right _ _

theorem kappa_pos : 0 < kappa F T := lt_of_lt_of_le one_pos (one_le_kappa F T)

/-- `log max(‖M‖_F^2, 1)`. -/
noncomputable def glog (M : Matrix (Fin d) (Fin d) ℝ) : ℝ :=
  Real.log (max (fro2 M) 1)

theorem glog_nonneg (M : Matrix (Fin d) (Fin d) ℝ) : 0 ≤ glog M :=
  Real.log_nonneg (le_max_right _ _)

theorem glog_mul_le (A B : Matrix (Fin d) (Fin d) ℝ) : glog (A * B) ≤ glog A + glog B := by
  unfold glog
  rw [← Real.log_mul (by positivity) (by positivity)]
  apply Real.log_le_log (by positivity)
  have h1 := fro2_mul_le A B
  have hA := fro2_nonneg A
  have hB := fro2_nonneg B
  apply max_le
  · exact h1.trans (mul_le_mul (le_max_left _ _) (le_max_left _ _) hB (by positivity))
  · nlinarith [le_max_right (fro2 A) 1, le_max_right (fro2 B) 1]

/-- Jensen for `log`: a finite average of logarithms is at most the
logarithm of the average. -/
theorem sum_log_le {n : ℕ} (hn : 0 < n) (y : ℕ → ℝ) (hy : ∀ i, 0 < y i) :
    ∑ i ∈ Finset.range n, Real.log (y i) ≤
      n * Real.log ((∑ i ∈ Finset.range n, y i) / n) := by
  set Y := (∑ i ∈ Finset.range n, y i) / n with hY
  have hn' : (0 : ℝ) < n := by exact_mod_cast hn
  have hsum : 0 < ∑ i ∈ Finset.range n, y i :=
    Finset.sum_pos (fun i _ => hy i) (Finset.nonempty_range_iff.mpr hn.ne')
  have hY0 : 0 < Y := div_pos hsum hn'
  have hle : ∀ i, Real.log (y i) - Real.log Y ≤ y i / Y - 1 := by
    intro i
    rw [← Real.log_div (hy i).ne' hY0.ne']
    exact Real.log_le_sub_one_of_pos (div_pos (hy i) hY0)
  have := Finset.sum_le_sum (s := Finset.range n) fun i _ => hle i
  rw [Finset.sum_sub_distrib, Finset.sum_sub_distrib, ← Finset.sum_div] at this
  simp only [Finset.sum_const, Finset.card_range, nsmul_eq_mul, mul_one] at this
  have hYn : (∑ i ∈ Finset.range n, y i) / Y = n := by
    rw [hY]; field_simp
  rw [hYn] at this
  linarith

/-- The fair rate bound: for every `ε > 0` some length `r ≥ 1` has
average `log max(‖A_w‖_F^2, 1)` at most `r (log kappa + ε)`. -/
theorem fair_rate_le {ε : ℝ} (hε : 0 < ε) :
    ∃ r : ℕ, 1 ≤ r ∧ ∑ i ∈ Finset.range (2 ^ r), glog (amat F T (2 ^ r + i)) ≤
      (2 : ℝ) ^ r * ((r : ℝ) * (Real.log (kappa F T) + ε)) := by
  set κ := kappa F T with hκ
  have hκ1 : 1 ≤ κ := one_le_kappa F T
  set c := 2 * κ * Real.exp (ε / 2) with hc
  have hexp : 1 < Real.exp (ε / 2) := Real.one_lt_exp_iff.mpr (by linarith)
  have hρc : rho F T < c := by
    have : rho F T ≤ 2 * κ := by
      have : rho F T / 2 ≤ κ := le_max_left _ _
      linarith
    nlinarith
  obtain ⟨N₀, hN₀, hN₀'⟩ := exists_wsum_le_of_rho_lt F T hρc
  obtain ⟨m, hm⟩ := exists_nat_gt (2 * Real.log 2 / ε)
  have hm1 : 1 ≤ m := by
    have : 0 < 2 * Real.log 2 / ε := by positivity
    exact_mod_cast (show (0 : ℝ) < m by linarith)
  set r := m * N₀ with hr
  have hr1 : 1 ≤ r := Nat.one_le_iff_ne_zero.mpr (by positivity)
  have hwr : wsum F T r ≤ c ^ r := by
    calc wsum F T r ≤ wsum F T N₀ ^ m := wsum_mul_le F T N₀ m hm1
      _ ≤ (c ^ N₀) ^ m := pow_le_pow_left₀ (wsum_nonneg F T N₀) hN₀' m
      _ = c ^ r := by rw [← pow_mul, hr, mul_comm]
  refine ⟨r, hr1, ?_⟩
  set y : ℕ → ℝ := fun i => max (fro2 (amat F T (2 ^ r + i))) 1 with hy
  have hy0 : ∀ i, 0 < y i := fun i => lt_of_lt_of_le one_pos (le_max_right _ _)
  have h2r : (0 : ℝ) < 2 ^ r := by positivity
  have hjen := sum_log_le (n := 2 ^ r) (by positivity) y hy0
  push_cast at hjen
  have hsumy : ∑ i ∈ Finset.range (2 ^ r), y i ≤ wsum F T r + 2 ^ r := by
    have : ∑ i ∈ Finset.range (2 ^ r), y i ≤
        ∑ i ∈ Finset.range (2 ^ r), (fro2 (amat F T (2 ^ r + i)) + 1) :=
      Finset.sum_le_sum fun i _ => max_le (by linarith) (by linarith [fro2_nonneg (amat F T (2 ^ r + i))])
    rw [Finset.sum_add_distrib] at this
    simpa [wsum] using this
  have hc2 : 1 ≤ c / 2 := by
    rw [hc]; nlinarith
  have hY : (∑ i ∈ Finset.range (2 ^ r), y i) / 2 ^ r ≤ 2 * (c / 2) ^ r := by
    rw [div_le_iff₀ h2r]
    have : c ^ r = (c / 2) ^ r * 2 ^ r := by rw [← mul_pow]; ring
    have h1 : 1 ≤ (c / 2) ^ r := one_le_pow₀ hc2
    nlinarith
  have hYpos : 0 < (∑ i ∈ Finset.range (2 ^ r), y i) / 2 ^ r :=
    div_pos (Finset.sum_pos (fun i _ => hy0 i) (Finset.nonempty_range_iff.mpr (by positivity))) h2r
  have hlog : Real.log ((∑ i ∈ Finset.range (2 ^ r), y i) / 2 ^ r) ≤
      Real.log 2 + r * (Real.log κ + ε / 2) := by
    calc _ ≤ Real.log (2 * (c / 2) ^ r) := Real.log_le_log hYpos hY
      _ = Real.log 2 + r * (Real.log κ + ε / 2) := by
        rw [Real.log_mul (by norm_num) (by positivity), Real.log_pow, hc,
          show 2 * κ * Real.exp (ε / 2) / 2 = κ * Real.exp (ε / 2) by ring,
          Real.log_mul (by positivity) (by positivity), Real.log_exp]
  have hlog2 : Real.log 2 ≤ r * (ε / 2) := by
    have hmr : (m : ℝ) ≤ r := by rw [hr]; push_cast; nlinarith [show (1 : ℝ) ≤ N₀ by exact_mod_cast hN₀]
    have : 2 * Real.log 2 / ε * ε = 2 * Real.log 2 := by field_simp
    nlinarith
  calc ∑ i ∈ Finset.range (2 ^ r), glog (amat F T (2 ^ r + i))
      = ∑ i ∈ Finset.range (2 ^ r), Real.log (y i) := rfl
    _ ≤ 2 ^ r * Real.log ((∑ i ∈ Finset.range (2 ^ r), y i) / 2 ^ r) := hjen
    _ ≤ 2 ^ r * (Real.log 2 + r * (Real.log κ + ε / 2)) := mul_le_mul_of_nonneg_left hlog h2r.le
    _ ≤ 2 ^ r * (r * (Real.log κ + ε)) := by nlinarith

end Rate

end Collatz.L5337

namespace Collatz.L5337

open Matrix Collatz.L5334 MeasureTheory

/-! ## Windows of digit sequences -/

/-- The window of length `m` starting at `s` of a digit sequence. -/
def seg (ω : ℕ → Bool) (s m : ℕ) : List Bool :=
  List.ofFn fun i : Fin m => ω (s + i)

theorem seg_length (ω : ℕ → Bool) (s m : ℕ) : (seg ω s m).length = m := by
  simp [seg]

theorem seg_add (ω : ℕ → Bool) (s m n : ℕ) : seg ω s (m + n) = seg ω s m ++ seg ω (s + m) n := by
  unfold seg
  rw [List.ofFn_add]
  congr 1; congr 1; funext i; simp [add_assoc]

theorem seg_periodic {ω : ℕ → Bool} {h : ℕ} (hω : ∀ i, ω (i + h) = ω i) (x r : ℕ) :
    seg ω (x + h) r = seg ω x r := by
  unfold seg
  congr 1; funext i
  rw [show x + h + (i : ℕ) = x + i + h by ring, hω]

section Windows

variable {d : ℕ} (F T : Matrix (Fin d) (Fin d) ℝ)

/-- `log max(‖A_w‖_F^2, 1)` of a word. -/
noncomputable def glogw (w : List Bool) : ℝ :=
  glog (wordMatrix F T w)

theorem glogw_nonneg (w : List Bool) : 0 ≤ glogw F T w :=
  glog_nonneg _

theorem glogw_append (u v : List Bool) : glogw F T (u ++ v) ≤ glogw F T u + glogw F T v := by
  unfold glogw
  rw [wordMatrix_append]
  exact glog_mul_le _ _

/-- The constant term `log(d+1)`. -/
noncomputable def gam0 (_F _T : Matrix (Fin d) (Fin d) ℝ) : ℝ :=
  Real.log (d + 1)

/-- The per-letter term `log G`. -/
noncomputable def gam1 : ℝ :=
  Real.log (letterBound F T)

theorem gam0_nonneg : 0 ≤ gam0 F T := Real.log_nonneg (by linarith [(Nat.cast_nonneg d : (0 : ℝ) ≤ d)])

theorem gam1_nonneg : 0 ≤ gam1 F T := Real.log_nonneg (one_le_letterBound F T)

theorem glogw_le (w : List Bool) : glogw F T w ≤ gam0 F T + w.length * gam1 F T := by
  unfold glogw glog gam0 gam1
  have hG := one_le_letterBound F T
  have hd : (0 : ℝ) ≤ d := Nat.cast_nonneg d
  have hpow : 1 ≤ letterBound F T ^ w.length := one_le_pow₀ hG
  rw [← Real.log_pow, ← Real.log_mul (by positivity) (by positivity)]
  apply Real.log_le_log (by positivity)
  apply max_le
  · have := fro2_wordMatrix_le F T w
    nlinarith
  · nlinarith

theorem glogw_blocks (ω : ℕ → Bool) (s r : ℕ) :
    ∀ B, glogw F T (seg ω s (B * r)) ≤
      gam0 F T + ∑ c ∈ Finset.range B, glogw F T (seg ω (s + c * r) r) := by
  intro B
  induction B with
  | zero =>
    simp only [zero_mul, Finset.range_zero, Finset.sum_empty, add_zero]
    have := glogw_le F T (seg ω s 0)
    rw [seg_length] at this
    simpa using this
  | succ B ih =>
    rw [show (B + 1) * r = B * r + r by ring, seg_add, Finset.sum_range_succ]
    have := glogw_append F T (seg ω s (B * r)) (seg ω (s + B * r) r)
    linarith

/-- One offset of the sliding-window decomposition. -/
theorem glogw_offset (ω : ℕ → Bool) (s m r o : ℕ) (hr : 1 ≤ r) (ho : o < r) :
    glogw F T (seg ω s m) ≤ 3 * (gam0 F T + r * gam1 F T) +
      ∑ c ∈ Finset.range ((m - o) / r), glogw F T (seg ω (s + o + c * r) r) := by
  have h0 := gam0_nonneg F T
  have h1 := gam1_nonneg F T
  rcases lt_or_ge m o with hmo | hmo
  · have hB : (m - o) / r = 0 := by rw [show m - o = 0 by omega]; simp
    rw [hB, Finset.sum_range_zero, add_zero]
    have := glogw_le F T (seg ω s m)
    rw [seg_length] at this
    have : (m : ℝ) ≤ r := by exact_mod_cast (by omega : m ≤ r)
    nlinarith
  · set B := (m - o) / r with hB
    set rest := m - o - B * r with hrest
    have hrest_eq : rest = (m - o) % r := by
      rw [hrest, hB, Nat.mod_eq_sub_mul_div, mul_comm]
    have hrest_lt : rest < r := by
      rw [hrest_eq]; exact Nat.mod_lt _ (by omega)
    have hsplit : m = o + B * r + rest := by
      have := Nat.div_mul_le_self (m - o) r
      rw [← hB] at this
      omega
    have hseg : seg ω s m = seg ω s o ++ seg ω (s + o) (B * r) ++ seg ω (s + o + B * r) rest := by
      rw [hsplit, seg_add, seg_add, add_assoc s o]
    rw [hseg]
    have e1 := glogw_le F T (seg ω s o)
    have e3 := glogw_le F T (seg ω (s + o + B * r) rest)
    rw [seg_length] at e1 e3
    have e2 := glogw_blocks F T ω (s + o) r B
    have ho' : (o : ℝ) ≤ r := by exact_mod_cast ho.le
    have hr' : (rest : ℝ) ≤ r := by exact_mod_cast hrest_lt.le
    calc glogw F T (seg ω s o ++ seg ω (s + o) (B * r) ++ seg ω (s + o + B * r) rest)
        ≤ glogw F T (seg ω s o) + glogw F T (seg ω (s + o) (B * r)) +
            glogw F T (seg ω (s + o + B * r) rest) :=
          (glogw_append F T _ _).trans (add_le_add (glogw_append F T _ _) le_rfl)
      _ ≤ _ := by nlinarith

/-- The sliding-window inequality: `r` times the value of a window is at
most the sum of its `r`-windows plus a constant. -/
theorem glogw_sliding (ω : ℕ → Bool) (s m r : ℕ) (hr : 1 ≤ r) :
    r * glogw F T (seg ω s m) ≤ 3 * r * (gam0 F T + r * gam1 F T) +
      ∑ p ∈ Finset.range m, glogw F T (seg ω (s + p) r) := by
  have hsum := Finset.sum_le_sum (s := Finset.range r) fun o ho =>
    glogw_offset F T ω s m r o hr (Finset.mem_range.mp ho)
  rw [Finset.sum_add_distrib, Finset.sum_const, Finset.card_range, nsmul_eq_mul,
    Finset.sum_const, Finset.card_range, nsmul_eq_mul] at hsum
  have hinj : ∑ o ∈ Finset.range r, ∑ c ∈ Finset.range ((m - o) / r),
      glogw F T (seg ω (s + o + c * r) r) ≤ ∑ p ∈ Finset.range m, glogw F T (seg ω (s + p) r) := by
    rw [Finset.sum_sigma']
    apply Finset.sum_le_sum_of_injOn (fun x => x.1 + x.2 * r)
    · rintro ⟨o, c⟩ ho ⟨o', c'⟩ ho' he
      simp only [Finset.coe_sigma, Set.mem_sigma_iff, Finset.coe_range, Set.mem_Iio] at ho ho'
      simp only at he
      have h1 : (o + c * r) % r = o := by rw [Nat.add_mul_mod_self_right, Nat.mod_eq_of_lt ho.1]
      have h2 : (o' + c' * r) % r = o' := by rw [Nat.add_mul_mod_self_right, Nat.mod_eq_of_lt ho'.1]
      have hoo : o = o' := by rw [← h1, ← h2, he]
      subst hoo
      have : c * r = c' * r := by omega
      have hcc : c = c' := Nat.eq_of_mul_eq_mul_right (by omega) this
      subst hcc; rfl
    · intro p hp
      rw [Finset.mem_image] at hp
      rcases hp with ⟨⟨o, c⟩, hoc, rfl⟩
      simp only [Finset.mem_sigma, Finset.mem_range] at hoc
      simp only [Finset.mem_range]
      have h1 : (c + 1) * r ≤ (m - o) / r * r := Nat.mul_le_mul_right r hoc.2
      have h2 := Nat.div_mul_le_self (m - o) r
      have h3 : (c + 1) * r = c * r + r := by ring
      omega
    · rintro ⟨o, c⟩ _
      simp only
      rw [add_assoc]
    · intro p _ _
      exact glogw_nonneg F T _
  have hr' : (1 : ℝ) ≤ r := by exact_mod_cast hr
  nlinarith

/-- A periodic nonnegative function: a sum over `m` consecutive values is
at most `m/h + 1` periods. -/
theorem sum_periodic_le {f : ℕ → ℝ} {h : ℕ} (hh : 0 < h) (hf : ∀ i, f (i + h) = f i)
    (hf0 : ∀ i, 0 ≤ f i) (s m : ℕ) :
    ∑ p ∈ Finset.range m, f (s + p) ≤ (m / h + 1 : ℕ) * ∑ i ∈ Finset.range h, f i := by
  have hshift : ∀ s, ∑ i ∈ Finset.range h, f (s + i) = ∑ i ∈ Finset.range h, f i := by
    intro s
    induction s with
    | zero => simp
    | succ s ih =>
      rw [← ih]
      have e1 := Finset.sum_range_succ (fun i => f (s + i)) h
      have e2 := Finset.sum_range_succ' (fun i => f (s + i)) h
      rw [hf s] at e1
      have e3 : ∑ i ∈ Finset.range h, f (s + (i + 1)) = ∑ i ∈ Finset.range h, f (s + 1 + i) :=
        Finset.sum_congr rfl fun i _ => by rw [show s + (i + 1) = s + 1 + i by ring]
      rw [e3, add_zero] at e2
      linarith
  have hm : m ≤ h * (m / h + 1) := by
    have := Nat.lt_div_mul_add (a := m) hh
    nlinarith [Nat.div_add_mod m h, Nat.mod_lt m hh]
  calc ∑ p ∈ Finset.range m, f (s + p) ≤ ∑ p ∈ Finset.range (h * (m / h + 1)), f (s + p) :=
        Finset.sum_le_sum_of_subset_of_nonneg (Finset.range_subset_range.mpr hm)
          (fun i _ _ => hf0 _)
    _ = (m / h + 1 : ℕ) * ∑ i ∈ Finset.range h, f (s + i) :=
        sum_range_mul_of_periodic (F := fun p => f (s + p))
          (fun i => by rw [← add_assoc, hf]) _
    _ = (m / h + 1 : ℕ) * ∑ i ∈ Finset.range h, f i := by rw [hshift]

/-- The middle-product bound along a periodic digit sequence. -/
theorem glogw_periodic_le {ω : ℕ → Bool} {h : ℕ} (hh : 0 < h) (hω : ∀ i, ω (i + h) = ω i)
    (s m r : ℕ) (hr : 1 ≤ r) :
    r * glogw F T (seg ω s m) ≤ 3 * r * (gam0 F T + r * gam1 F T) +
      (m / h + 1 : ℕ) * ∑ i ∈ Finset.range h, glogw F T (seg ω i r) := by
  have := glogw_sliding F T ω s m r hr
  have hp := sum_periodic_le (f := fun x => glogw F T (seg ω x r)) hh
    (fun i => by rw [seg_periodic hω]) (fun i => glogw_nonneg F T _) s m
  linarith

end Windows

/-! ## Periodicity of the expansion -/

theorem periodLength_pos (q : ℚ) : 0 < periodLength q := by
  set Q := oddPart q.den with hQ
  have hQ0 : 0 < Q := oddPart_den_pos q
  have hcop : Nat.Coprime 2 Q :=
    (Nat.Prime.coprime_iff_not_dvd Nat.prime_two).mpr (not_two_dvd_oddPart q.den_nz)
  have hpow : (2 : ZMod Q) ^ Nat.totient Q = 1 := by
    have := Nat.ModEq.pow_totient hcop
    have h := (ZMod.natCast_eq_natCast_iff _ _ Q).mpr this
    push_cast at h
    exact h
  exact orderOf_pos_iff.mpr (isOfFinOrder_iff_pow_eq_one.mpr
    ⟨_, Nat.totient_pos.mpr hQ0, hpow⟩)

theorem periodDigit_periodic (q : ℚ) (i : ℕ) :
    periodDigit q (i + periodLength q) = periodDigit q i := by
  set Q := oddPart q.den with hQ
  have h1 : (2 : ZMod Q) ^ periodLength q = 1 := pow_orderOf_eq_one _
  have h2 : 2 ^ periodLength q ≡ 1 [MOD Q] := by
    rw [← ZMod.natCast_eq_natCast_iff]; push_cast; exact h1
  have h3 : (q.num % (Q : ℤ)).toNat * 2 ^ (i + periodLength q) % Q =
      (q.num % (Q : ℤ)).toNat * 2 ^ i % Q := by
    have : (q.num % (Q : ℤ)).toNat * 2 ^ i * 2 ^ periodLength q ≡
        (q.num % (Q : ℤ)).toNat * 2 ^ i * 1 [MOD Q] := Nat.ModEq.mul_left _ h2
    rw [pow_add, ← mul_assoc]
    simpa [Nat.ModEq] using this
  have := congrFun (shift_eq_of_mod_eq q h3) 0
  simpa using this

end Collatz.L5337

namespace Collatz.L5337

open Matrix Collatz.L5334 MeasureTheory

/-! ## The window function against the period and fair measures -/

section Measures

variable {d : ℕ} (F T : Matrix (Fin d) (Fin d) ℝ)

/-- The window function `ω ↦ log max(‖A_(ω_0 … ω_(r-1))‖_F^2, 1)`. -/
noncomputable def winFun (r : ℕ) : BoundedContinuousFunction (ℕ → Bool) ℝ :=
  BoundedContinuousFunction.mkOfBound
    ⟨fun ω => glogw F T (seg ω 0 r), by
      have : (fun ω : ℕ → Bool => glogw F T (seg ω 0 r)) =
          (fun v : Fin r → Bool => glogw F T (List.ofFn v)) ∘
            (fun ω : ℕ → Bool => fun i : Fin r => ω (0 + (i : ℕ))) := rfl
      rw [this]
      exact continuous_of_discreteTopology.comp (continuous_pi fun i => continuous_apply _)⟩
    (gam0 F T + r * gam1 F T)
    (fun x y => by
      simp only [ContinuousMap.coe_mk, Real.dist_eq]
      have h1 := glogw_nonneg F T (seg x 0 r)
      have h2 := glogw_nonneg F T (seg y 0 r)
      have h3 := glogw_le F T (seg x 0 r)
      have h4 := glogw_le F T (seg y 0 r)
      rw [seg_length] at h3 h4
      rw [abs_le]; constructor <;> linarith)

theorem winFun_apply (r : ℕ) (ω : ℕ → Bool) : winFun F T r ω = glogw F T (seg ω 0 r) := rfl

theorem integral_winFun_fair (r : ℕ) :
    ∫ ω, winFun F T r ω ∂fairBernoulli =
      (2⁻¹ : ℝ) ^ r * ∑ z ∈ Finset.range (2 ^ r), glog (amat F T (2 ^ r + z)) := by
  have htr : (fun ω => winFun F T r ω) = fun ω => winFun F T r (truncate r ω) := by
    funext ω
    rw [winFun_apply, winFun_apply]
    have : seg ω 0 r = seg (truncate r ω) 0 r := by
      unfold seg
      congr 1; funext i
      rw [truncate_apply_of_lt _ (by simp)]
    rw [this]
  rw [htr, integral_truncate_fairBernoulli r (fun ω => winFun F T r ω),
    sum_blocks_eq r (fun x => (2⁻¹ : ℝ) ^ r * winFun F T r (extendBlock r x)), Finset.mul_sum]
  apply Finset.sum_congr rfl
  intro z hz
  congr 1
  rw [winFun_apply]
  unfold glogw amat
  rw [binTail_pow_add (Finset.mem_range.mp hz)]
  congr 2
  unfold seg
  congr 1; funext i
  simp [extendBlock, blockOf, i.isLt]

theorem integral_winFun_period (r : ℕ) (q : ℚ) :
    ∫ ω, winFun F T r ω ∂(periodMeasure q) = (periodLength q : ℝ)⁻¹ *
      ∑ i ∈ Finset.range (periodLength q), glogw F T (seg (periodDigit q) i r) := by
  rw [integral_periodMeasure]
  congr 1
  apply Finset.sum_congr rfl
  intro i _
  rw [winFun_apply]
  congr 1
  unfold seg
  simp

/-- Normal periods bound the window averages of the periods of `C_t`
by the fair average. -/
theorem period_avg_le {A : ℚ} {j : ℕ → ℕ} (hN : NormalPeriods A j) (r : ℕ) {η : ℝ}
    (hη : 0 < η) : ∃ t₀ : ℕ, ∀ t, t₀ ≤ t →
      ∑ i ∈ Finset.range (periodLength (leadCoeff A t (j t))),
          glogw F T (seg (periodDigit (leadCoeff A t (j t))) i r) ≤
        periodLength (leadCoeff A t (j t)) *
          ((2⁻¹ : ℝ) ^ r * ∑ z ∈ Finset.range (2 ^ r), glog (amat F T (2 ^ r + z)) + η) := by
  obtain ⟨t₀, ht₀⟩ := hN (winFun F T r) η hη
  refine ⟨t₀, fun t ht => ?_⟩
  have h := ht₀ t ht (leadCoeff A t (j t)) rfl
  rw [integral_winFun_period, integral_winFun_fair] at h
  have hh : (0 : ℝ) < periodLength (leadCoeff A t (j t)) := by
    exact_mod_cast periodLength_pos _
  have h' := (abs_lt.mp h).2
  rw [inv_mul_eq_div, div_sub' hh.ne', div_lt_iff₀ hh] at h'
  nlinarith

end Measures

/-! ## The pumped numerators -/

/-- Reading a word from the accumulator `a`. -/
def readFrom (a : ℕ) (w : List Bool) : ℕ :=
  w.foldl (fun acc d => 2 * acc + d.toNat) a

theorem readFrom_eq (a : ℕ) (w : List Bool) :
    readFrom a w = a * 2 ^ w.length + readFrom 0 w := by
  induction w generalizing a with
  | nil => simp [readFrom]
  | cons b w ih =>
    simp only [readFrom, List.foldl_cons, List.length_cons] at ih ⊢
    rw [ih, ih (2 * 0 + b.toNat)]
    ring

theorem readFrom_append (a : ℕ) (u v : List Bool) :
    readFrom a (u ++ v) = readFrom (readFrom a u) v := by
  simp [readFrom, List.foldl_append]

theorem readFrom_lt (a : ℕ) (w : List Bool) : readFrom a w < (a + 1) * 2 ^ w.length := by
  induction w generalizing a with
  | nil => simp [readFrom]
  | cons b w ih =>
    simp only [readFrom, List.foldl_cons, List.length_cons] at ih ⊢
    refine (ih _).trans_le ?_
    have : b.toNat ≤ 1 := Bool.toNat_le b
    rw [pow_succ]
    nlinarith [Nat.one_le_two_pow (n := w.length)]

theorem wordValue_eq_readFrom (w : List Bool) : wordValue (true :: w) = readFrom 1 w := by
  simp [wordValue, readFrom]

theorem readFrom_replicate (a : ℕ) (v : List Bool) (k : ℕ) :
    (readFrom a (List.replicate k v).flatten : ℚ) =
      a * 2 ^ (v.length * k) + readFrom 0 v * (2 ^ (v.length * k) - 1) / (2 ^ v.length - 1) := by
  induction k with
  | zero => simp [readFrom]
  | succ k ih =>
    rw [List.replicate_succ', List.flatten_append, List.flatten_singleton, readFrom_append,
      readFrom_eq, ← readFrom_eq]
    rw [readFrom_eq (readFrom a _) v]
    push_cast
    rw [ih]
    rcases Nat.eq_zero_or_pos v.length with hl | hl
    · rw [List.length_eq_zero_iff.mp hl]; simp [readFrom]
    · have h2 : (2 : ℚ) ^ v.length - 1 ≠ 0 := by
        have : (2 : ℚ) ≤ 2 ^ v.length := by
          calc (2 : ℚ) = 2 ^ 1 := by norm_num
            _ ≤ 2 ^ v.length := pow_le_pow_right₀ (by norm_num) hl
        linarith
      field_simp
      ring

/-- `n_k = A 2^(l k) + B` with explicit rationals. -/
theorem numeratorWord_affine (p v s : List Bool) (hl : 0 < v.length) :
    ∃ A B : ℚ, ∀ k : ℕ, (numeratorWord p v s k : ℚ) = A * 2 ^ (v.length * k) + B := by
  refine ⟨(readFrom 1 p + readFrom 0 v / (2 ^ v.length - 1)) * 2 ^ s.length,
    readFrom 0 s - readFrom 0 v / (2 ^ v.length - 1) * 2 ^ s.length, fun k => ?_⟩
  have h2 : (2 : ℚ) ^ v.length - 1 ≠ 0 := by
    have : (2 : ℚ) ≤ 2 ^ v.length := by
      calc (2 : ℚ) = 2 ^ 1 := by norm_num
        _ ≤ 2 ^ v.length := pow_le_pow_right₀ (by norm_num) hl
    linarith
  rw [numeratorWord, wordValue_eq_readFrom, readFrom_append, readFrom_append, readFrom_eq _ s]
  push_cast
  rw [readFrom_replicate]
  field_simp
  ring

theorem numeratorWord_lt (p v s : List Bool) (k : ℕ) :
    numeratorWord p v s k < 2 ^ (1 + p.length + v.length * k + s.length) := by
  have := readFrom_lt 1 (p ++ (List.replicate k v).flatten ++ s)
  rw [numeratorWord, wordValue_eq_readFrom]
  refine this.trans_le (le_of_eq ?_)
  simp only [List.length_append, List.length_flatten, List.map_replicate, List.sum_replicate,
    smul_eq_mul]
  rw [show 1 + p.length + v.length * k + s.length = 1 + (p.length + k * v.length + s.length) by ring,
    pow_add]
  ring

theorem numeratorWord_suffix (p v : List Bool) (j k : ℕ) :
    numeratorWord p v (List.replicate j false ++ [true]) k = 2 ^ (j + 1) * numeratorWord p v [] k + 1 := by
  rw [numeratorWord, numeratorWord, wordValue_eq_readFrom, wordValue_eq_readFrom, List.append_nil,
    readFrom_append, readFrom_eq _ (List.replicate j false ++ [true])]
  have : readFrom 0 (List.replicate j false ++ [true]) = 1 := by
    rw [readFrom_append]
    have hz : readFrom 0 (List.replicate j false) = 0 := by
      induction j with
      | zero => simp [readFrom]
      | succ j ih => rw [List.replicate_succ', readFrom_append, ih]; simp [readFrom]
    rw [hz]; simp [readFrom]
  rw [this]
  simp [mul_comm]

theorem amat_numeratorWord {d : ℕ} (F T : Matrix (Fin d) (Fin d) ℝ) (p v s : List Bool) (k : ℕ) :
    amat F T (numeratorWord p v s k) =
      wordMatrix F T p * wordMatrix F T v ^ k * wordMatrix F T s := by
  rw [numeratorWord, amat_wordValue, wordMatrix_append, wordMatrix_append, wordMatrix_replicate]

end Collatz.L5337

namespace Collatz.L5337

open Matrix Collatz.L5334

/-! ## Irreducibility -/

section Irred

variable {d : ℕ}

/-- No nonzero proper row subspace is invariant under right
multiplication by both digit matrices. -/
def RowIrred (F T : Matrix (Fin d) (Fin d) ℝ) : Prop :=
  ∀ K : Submodule ℝ (Fin d → ℝ), (∀ z ∈ K, z ᵥ* F ∈ K) → (∀ z ∈ K, z ᵥ* T ∈ K) → K = ⊥ ∨ K = ⊤

/-- Every matrix preserving a row subspace containing a nonzero row
makes it the whole space once all matrices preserve it. -/
theorem eq_top_of_all_preserve (K : Submodule ℝ (Fin d → ℝ))
    (hK : ∀ M : Matrix (Fin d) (Fin d) ℝ, ∀ z ∈ K, z ᵥ* M ∈ K) : K = ⊥ ∨ K = ⊤ := by
  by_cases hb : K = ⊥
  · exact Or.inl hb
  right
  obtain ⟨z, hzK, hz0⟩ := Submodule.exists_mem_ne_zero_of_ne_bot hb
  obtain ⟨i, hi⟩ : ∃ i, z i ≠ 0 := by
    by_contra h; push Not at h; exact hz0 (funext h)
  rw [eq_top_iff]
  intro y _
  have : z ᵥ* (Matrix.of fun a b => if a = i then y b / z i else 0) = y := by
    funext b
    simp [vecMul, dotProduct]
    field_simp
  rw [← this]
  exact hK _ z hzK

theorem rowIrred_of_adjoin {F T : Matrix (Fin d) (Fin d) ℝ} (h : Algebra.adjoin ℝ {F, T} = ⊤) :
    RowIrred F T := by
  intro K hF hT
  let S : Subalgebra ℝ (Matrix (Fin d) (Fin d) ℝ) :=
    { carrier := {M | ∀ z ∈ K, z ᵥ* M ∈ K}
      mul_mem' := fun {a b} ha hb z hz => by
        rw [← vecMul_vecMul]; exact hb _ (ha z hz)
      one_mem' := fun z hz => by rw [vecMul_one]; exact hz
      add_mem' := fun {a b} ha hb z hz => by
        rw [vecMul_add]; exact K.add_mem (ha z hz) (hb z hz)
      zero_mem' := fun z _ => by rw [vecMul_zero]; exact K.zero_mem
      algebraMap_mem' := fun c z hz => by
        rw [Algebra.algebraMap_eq_smul_one, vecMul_smul, vecMul_one]; exact K.smul_mem c hz }
  have hle : Algebra.adjoin ℝ {F, T} ≤ S := by
    apply Algebra.adjoin_le
    intro M hM
    rcases hM with rfl | rfl
    · exact hF
    · exact hT
  rw [h] at hle
  exact eq_top_of_all_preserve K fun M => hle (Algebra.mem_top (x := M))

/-- A real `2 × 2` matrix with a nonreal eigenvalue has negative
discriminant. -/
theorem disc_neg_of_nonreal {T : Matrix (Fin 2) (Fin 2) ℝ} (hT : NonrealEigenvalue T) :
    (T 0 0 - T 1 1) ^ 2 + 4 * (T 0 1 * T 1 0) < 0 := by
  obtain ⟨z, h, hzi, hh, heq⟩ := hT
  have e0 := congrFun heq 0
  have e1 := congrFun heq 1
  simp [mulVec, dotProduct, Fin.sum_univ_two] at e0 e1
  set a := (T 0 0 : ℂ); set b := (T 0 1 : ℂ); set c := (T 1 0 : ℂ); set e := (T 1 1 : ℂ)
  have hp : ((a - z) * (e - z) - b * c) * h 0 = 0 := by linear_combination (e - z) * e0 - b * e1
  have hp' : ((a - z) * (e - z) - b * c) * h 1 = 0 := by linear_combination (a - z) * e1 - c * e0
  have hroot : (a - z) * (e - z) - b * c = 0 := by
    by_contra hne
    apply hh
    funext k
    fin_cases k
    · exact (mul_eq_zero.mp hp).resolve_left hne
    · exact (mul_eq_zero.mp hp').resolve_left hne
  have hre := congrArg Complex.re hroot
  have him := congrArg Complex.im hroot
  simp [a, b, c, e, Complex.mul_re, Complex.mul_im] at hre him
  have hx : 2 * z.re = T 0 0 + T 1 1 := by
    have : z.im * (2 * z.re - (T 0 0 + T 1 1)) = 0 := by linarith
    rcases mul_eq_zero.mp this with h0 | h0
    · exact absurd h0 hzi
    · linarith
  have hy : 0 < z.im ^ 2 := by positivity
  nlinarith

theorem rowIrred_of_two {F T : Matrix (Fin 2) (Fin 2) ℝ} (hT : NonrealEigenvalue T) :
    RowIrred F T := by
  have hdisc := disc_neg_of_nonreal hT
  intro K _ hTK
  by_cases hb : K = ⊥
  · exact Or.inl hb
  right
  obtain ⟨z, hzK, hz0⟩ := Submodule.exists_mem_ne_zero_of_ne_bot hb
  set w := z ᵥ* T with hw
  have hwK : w ∈ K := hTK z hzK
  have hw0 : w 0 = z 0 * T 0 0 + z 1 * T 1 0 := by simp [hw, vecMul, dotProduct, Fin.sum_univ_two]
  have hw1 : w 1 = z 0 * T 0 1 + z 1 * T 1 1 := by simp [hw, vecMul, dotProduct, Fin.sum_univ_two]
  -- the determinant of the rows `z`, `zT`
  set D := z 0 * w 1 - z 1 * w 0 with hD
  have hDne : D ≠ 0 := by
    intro hD0
    rw [hD, hw0, hw1] at hD0
    have hq : T 0 1 * z 0 ^ 2 + (T 1 1 - T 0 0) * (z 0 * z 1) - T 1 0 * z 1 ^ 2 = 0 := by
      linear_combination hD0
    have hz0' : z 0 = 0 ∧ z 1 = 0 := by
      have h01 : T 0 1 ≠ 0 := by intro h; rw [h] at hdisc; nlinarith [sq_nonneg (T 0 0 - T 1 1)]
      have hsq : (2 * T 0 1 * z 0 + (T 1 1 - T 0 0) * z 1) ^ 2 -
          ((T 0 0 - T 1 1) ^ 2 + 4 * (T 0 1 * T 1 0)) * z 1 ^ 2 = 0 := by
        linear_combination 4 * T 0 1 * hq
      have hz1 : z 1 = 0 := by
        by_contra hz1
        have : 0 < z 1 ^ 2 := by positivity
        nlinarith [sq_nonneg (2 * T 0 1 * z 0 + (T 1 1 - T 0 0) * z 1)]
      refine ⟨?_, hz1⟩
      rw [hz1] at hsq
      have : (2 * T 0 1 * z 0) ^ 2 = 0 := by nlinarith
      have : 2 * T 0 1 * z 0 = 0 := by simpa using this
      rcases mul_eq_zero.mp this with h | h
      · exfalso; apply h01; linarith
      · exact h
    apply hz0
    funext k; fin_cases k
    · exact hz0'.1
    · exact hz0'.2
  rw [eq_top_iff]
  intro y _
  have hy : y = ((y 0 * w 1 - y 1 * w 0) / D) • z + ((z 0 * y 1 - z 1 * y 0) / D) • w := by
    funext k; fin_cases k
    · simp only [Fin.zero_eta, Pi.add_apply, Pi.smul_apply, smul_eq_mul]
      field_simp
      rw [hD]; ring
    · simp only [Fin.mk_one, Pi.add_apply, Pi.smul_apply, smul_eq_mul]
      field_simp
      rw [hD]; ring
  rw [hy]
  exact K.add_mem (K.smul_mem _ hzK) (K.smul_mem _ hwK)

end Irred

/-! ## Observability by prefixes and suffixes -/

section Observe

variable {d : ℕ} {F T : Matrix (Fin d) (Fin d) ℝ}

/-- The pairing of a real row with a complex column. -/
def cpair (y : Fin d → ℝ) (h : Fin d → ℂ) : ℂ :=
  ∑ i, (y i : ℂ) * h i

/-- Some prefix row `alpha A_p` pairs nonzero with a nonzero complex
column. -/
theorem exists_prefix (hI : RowIrred F T) {α : Fin d → ℝ} (hα : α ≠ 0) {h : Fin d → ℂ}
    (hh : h ≠ 0) : ∃ p : List Bool, cpair (α ᵥ* wordMatrix F T p) h ≠ 0 := by
  by_contra hall
  push Not at hall
  set K := Submodule.span ℝ (Set.range fun p => α ᵥ* wordMatrix F T p) with hK
  have hinv : ∀ (M : Matrix (Fin d) (Fin d) ℝ) (b : Bool), M = cond b T F → ∀ z ∈ K, z ᵥ* M ∈ K := by
    intro M b hM z hz
    have : K ≤ K.comap (vecMulLinear M) := by
      rw [hK, Submodule.span_le]
      rintro _ ⟨p, rfl⟩
      simp only [SetLike.mem_coe, Submodule.mem_comap, vecMulLinear_apply, vecMul_vecMul]
      apply Submodule.subset_span
      refine ⟨p ++ [b], ?_⟩
      simp only
      rw [wordMatrix_append, wordMatrix_singleton, hM]
    exact this hz
  have hαK : α ∈ K := Submodule.subset_span ⟨[], by simp [wordMatrix_nil]⟩
  rcases hI K (hinv F false rfl) (hinv T true rfl) with hb | ht
  · apply hα; rw [hb] at hαK; exact (Submodule.mem_bot ℝ).mp hαK
  · apply hh
    have hzero : ∀ z ∈ K, cpair z h = 0 := by
      intro z hz
      induction hz using Submodule.span_induction with
      | mem x hx => obtain ⟨p, rfl⟩ := hx; exact hall p
      | zero => simp [cpair]
      | add x y _ _ hx hy =>
        simp only [cpair, Pi.add_apply, Complex.ofReal_add, add_mul, Finset.sum_add_distrib] at hx hy ⊢
        rw [hx, hy, add_zero]
      | smul c x _ hx =>
        simp only [cpair, Pi.smul_apply, smul_eq_mul, Complex.ofReal_mul, mul_assoc] at hx ⊢
        rw [← Finset.mul_sum, hx, mul_zero]
    funext j
    have := hzero (Pi.single j 1) (by rw [ht]; exact Submodule.mem_top)
    simp only [cpair, Pi.single_apply, apply_ite Complex.ofReal, Complex.ofReal_one,
      Complex.ofReal_zero, ite_mul, one_mul, zero_mul, Finset.sum_ite_eq', Finset.mem_univ,
      ite_true] at this
    simpa using this

/-- Cayley–Hamilton: `F^d` is a combination of lower powers. -/
theorem pow_dim_eq (F : Matrix (Fin d) (Fin d) ℝ) :
    F ^ d = -∑ i ∈ Finset.range d, F.charpoly.coeff i • F ^ i := by
  have h := aeval_self_charpoly F
  rw [Polynomial.aeval_eq_sum_range, charpoly_natDegree_eq_dim, Fintype.card_fin,
    Finset.sum_range_succ] at h
  have hm : F.charpoly.coeff d = 1 := by
    have := (charpoly_monic F).coeff_natDegree
    rwa [charpoly_natDegree_eq_dim, Fintype.card_fin] at this
  rw [hm, one_smul] at h
  rw [eq_neg_iff_add_eq_zero, add_comm]
  exact h

/-- The unit suffixes `0^j 1`, `j < d`, observe every row. -/
theorem exists_suffix (hI : RowIrred F T) (hT : T ≠ 0) :
    ∃ c > 0, ∀ y : Fin d → ℝ, c * nsq y ≤
      ∑ j ∈ Finset.range d, nsq (y ᵥ* (F ^ j * T)) := by
  have hd : 0 < d := by
    rcases Nat.eq_zero_or_pos d with h | h
    · subst h; exact absurd (Subsingleton.elim T 0) hT
    · exact h
  let K : Submodule ℝ (Fin d → ℝ) :=
    { carrier := {z | ∀ j < d, z ᵥ* (F ^ j * T) = 0}
      add_mem' := fun {a b} ha hb j hj => by rw [add_vecMul, ha j hj, hb j hj, add_zero]
      zero_mem' := fun j _ => zero_vecMul _
      smul_mem' := fun c z hz j hj => by rw [smul_vecMul, hz j hj, smul_zero] }
  have hKF : ∀ z ∈ K, z ᵥ* F ∈ K := by
    intro z hz j hj
    rw [vecMul_vecMul, ← mul_assoc, ← pow_succ']
    rcases lt_or_eq_of_le (Nat.succ_le_of_lt hj) with hlt | heq
    · exact hz _ hlt
    · rw [show j + 1 = d from heq, pow_dim_eq F, neg_mul, Finset.sum_mul, vecMul_neg, vecMul_sum]
      rw [Finset.sum_eq_zero, neg_zero]
      intro i hi
      rw [smul_mul_assoc, vecMul_smul, hz i (Finset.mem_range.mp hi), smul_zero]
  have hKT : ∀ z ∈ K, z ᵥ* T ∈ K := by
    intro z hz j _
    have : z ᵥ* T = 0 := by simpa using hz 0 hd
    rw [this, zero_vecMul]
  have hKb : K = ⊥ := by
    rcases hI K hKF hKT with hb | ht
    · exact hb
    · exfalso; apply hT
      ext a b
      have : Pi.single a 1 ∈ K := by rw [ht]; exact Submodule.mem_top
      have h0 := congrFun (by simpa using this 0 hd : Pi.single a (1 : ℝ) ᵥ* T = 0) b
      simpa [vecMul, dotProduct, Pi.single_apply] using h0
  apply exists_pos_mul_nsq_le
  · unfold nsq; fun_prop
  · intro c y
    simp only [smul_vecMul, nsq, smul_dotProduct, dotProduct_smul, smul_eq_mul, Finset.mul_sum]
    apply Finset.sum_congr rfl; intro j _; ring
  · intro y hy
    have hyK : y ∉ K := by rw [hKb]; simpa using hy
    simp only [K, Submodule.mem_mk, AddSubmonoid.mem_mk, AddSubsemigroup.mem_mk, Set.mem_ofPred_eq,
      not_forall] at hyK
    obtain ⟨j, hj, hne⟩ := hyK
    have hpos : 0 < nsq (y ᵥ* (F ^ j * T)) := by
      rcases (nsq_nonneg (y ᵥ* (F ^ j * T))).lt_or_eq with h | h
      · exact h
      · exact absurd (dotProduct_self_eq_zero.mp h.symm) hne
    exact lt_of_lt_of_le hpos (Finset.single_le_sum (f := fun j => nsq (y ᵥ* (F ^ j * T)))
      (fun j _ => nsq_nonneg _) (Finset.mem_range.mpr hj))

end Observe

end Collatz.L5337

namespace Collatz.L5337

open Matrix Collatz.L5334

/-! ## The spectral bound on every word product -/

section SPB

variable {d : ℕ} {F T : Matrix (Fin d) (Fin d) ℝ} {α : Fin d → ℝ} {H : Matrix (Fin d) (Fin d) ℝ}

theorem quadValue_le (n : ℕ) :
    quadValue F T α H n ≤ (∑ i, ∑ j, |H i j|) * nsq α * fro2 (amat F T n) := by
  unfold quadValue
  have h1 := quad_le H (α ᵥ* wordMatrix F T (binTail n))
  have h2 := nsq_vecMul_le α (wordMatrix F T (binTail n))
  have h3 : 0 ≤ ∑ i, ∑ j, |H i j| := by positivity
  calc _ ≤ _ := h1
    _ ≤ (∑ i, ∑ j, |H i j|) * (nsq α * fro2 (amat F T n)) := mul_le_mul_of_nonneg_left h2 h3
    _ = _ := by ring

theorem cpair_vecMul (x : Fin d → ℝ) (M : Matrix (Fin d) (Fin d) ℝ) (h : Fin d → ℂ) :
    cpair (x ᵥ* M) h = cpair x (M.map (algebraMap ℝ ℂ) *ᵥ h) := by
  simp only [cpair, vecMul, dotProduct, mulVec, map_apply, Complex.ofReal_sum, Complex.ofReal_mul,
    Finset.sum_mul, Finset.mul_sum]
  rw [Finset.sum_comm]
  apply Finset.sum_congr rfl; intro i _
  apply Finset.sum_congr rfl; intro j _
  simp only [Complex.coe_algebraMap]
  ring

theorem cpair_smul (x : Fin d → ℝ) (c : ℂ) (h : Fin d → ℂ) : cpair x (c • h) = c * cpair x h := by
  simp only [cpair, Pi.smul_apply, smul_eq_mul, Finset.mul_sum]
  apply Finset.sum_congr rfl; intro i _; ring

theorem norm_cpair_sq_le (y : Fin d → ℝ) (h : Fin d → ℂ) :
    ‖cpair y h‖ ^ 2 ≤ nsq y * ∑ i, ‖h i‖ ^ 2 := by
  have h1 : ‖cpair y h‖ ≤ ∑ i, |y i| * ‖h i‖ := by
    unfold cpair
    refine (norm_sum_le _ _).trans (le_of_eq ?_)
    apply Finset.sum_congr rfl; intro i _
    rw [norm_mul, Complex.norm_real, Real.norm_eq_abs]
  have h2 := Finset.sum_mul_sq_le_sq_mul_sq Finset.univ (fun i => |y i|) (fun i => ‖h i‖)
  simp only [sq_abs] at h2
  rw [nsq_eq_sum]
  calc ‖cpair y h‖ ^ 2 ≤ (∑ i, |y i| * ‖h i‖) ^ 2 := pow_le_pow_left₀ (norm_nonneg _) h1 2
    _ ≤ _ := h2

theorem pow_mulVec_eigen {M : Matrix (Fin d) (Fin d) ℂ} {h : Fin d → ℂ} {z : ℂ}
    (heq : M *ᵥ h = z • h) (k : ℕ) : (M ^ k) *ᵥ h = z ^ k • h := by
  induction k with
  | zero => simp
  | succ k ih =>
    rw [pow_succ, ← mulVec_mulVec, heq, mulVec_smul, ih, smul_smul, pow_succ, mul_comm]

theorem wordMatrix_replicate_false (j : ℕ) : wordMatrix F T (List.replicate j false) = F ^ j := by
  induction j with
  | zero => simp [wordMatrix_nil]
  | succ j ih => rw [List.replicate_succ', wordMatrix_append, ih, wordMatrix_singleton, pow_succ]; rfl

/-- The pumped lower bound: a prefix, a unit suffix and an infinite set
of pump exponents along which `W` grows like `|z|^(2k)`. -/
theorem lower_family (hα : α ≠ 0) (hH : H.PosDef) (hI : RowIrred F T) (hT0 : T ≠ 0)
    {v : List Bool} {z : ℂ} {h : Fin d → ℂ} (hh : h ≠ 0)
    (heq : (wordMatrix F T v).map (algebraMap ℝ ℂ) *ᵥ h = z • h) :
    ∃ (p s : List Bool) (E : Set ℕ) (c : ℝ), 0 < c ∧ E.Infinite ∧
      (∀ k ∈ E, ¬ 3 ∣ numeratorWord p v s k) ∧
      ∀ k ∈ E, c * (‖z‖ ^ 2) ^ k ≤ quadValue F T α H (numeratorWord p v s k) := by
  obtain ⟨p, hζ⟩ := exists_prefix hI hα hh
  set ζ := cpair (α ᵥ* wordMatrix F T p) h with hζdef
  set y : ℕ → Fin d → ℝ := fun k => (α ᵥ* wordMatrix F T p) ᵥ* wordMatrix F T v ^ k with hy
  set hn := ∑ i, ‖h i‖ ^ 2 with hhn
  have hn0 : 0 < hn := by
    obtain ⟨i, hi⟩ : ∃ i, h i ≠ 0 := by
      by_contra hc; push Not at hc; exact hh (funext hc)
    exact lt_of_lt_of_le (by positivity) (Finset.single_le_sum (f := fun i => ‖h i‖ ^ 2)
      (fun i _ => sq_nonneg _) (Finset.mem_univ i))
  have hylow : ∀ k, ‖ζ‖ ^ 2 * (‖z‖ ^ 2) ^ k ≤ nsq (y k) * hn := by
    intro k
    have hc : cpair (y k) h = z ^ k * ζ := by
      rw [hy]; simp only
      rw [cpair_vecMul, Matrix.map_pow, pow_mulVec_eigen heq, cpair_smul]
    have := norm_cpair_sq_le (y k) h
    rw [hc, norm_mul, norm_pow, mul_pow] at this
    have e : (‖z‖ ^ 2) ^ k = (‖z‖ ^ k) ^ 2 := by rw [← pow_mul, ← pow_mul, mul_comm]
    rw [e]; linarith
  obtain ⟨cH, hcH, hcHx⟩ := posDef_lower hH
  -- the suffix: no suffix on unit numerators, otherwise an observing `0^j 1`
  have hsuf : ∃ (s : List Bool) (E : Set ℕ) (c₁ : ℝ), 0 < c₁ ∧ E.Infinite ∧
      (∀ k ∈ E, ¬ 3 ∣ numeratorWord p v s k) ∧
      ∀ k ∈ E, c₁ * nsq (y k) ≤ nsq (y k ᵥ* wordMatrix F T s) := by
    by_cases hA : {k | ¬ 3 ∣ numeratorWord p v [] k}.Infinite
    · refine ⟨[], _, 1, one_pos, hA, fun k hk => hk, fun k _ => ?_⟩
      rw [wordMatrix_nil, vecMul_one, one_mul]
    · rw [Set.not_infinite] at hA
      have hB : {k | 3 ∣ numeratorWord p v [] k}.Infinite := by
        have := hA.infinite_compl
        convert this using 1
        ext k; simp
      obtain ⟨cG, hcG, hcGy⟩ := exists_suffix hI hT0
      have hd : 0 < d := by
        rcases Nat.eq_zero_or_pos d with h0 | h0
        · subst h0; exact absurd (Subsingleton.elim T 0) hT0
        · exact h0
      have hcover : ∀ k, ∃ j < d, cG / d * nsq (y k) ≤ nsq (y k ᵥ* (F ^ j * T)) := by
        intro k
        have hsum : ∑ _j ∈ Finset.range d, cG / d * nsq (y k) ≤
            ∑ j ∈ Finset.range d, nsq (y k ᵥ* (F ^ j * T)) := by
          rw [Finset.sum_const, Finset.card_range, nsmul_eq_mul]
          have hd' : (d : ℝ) ≠ 0 := by exact_mod_cast hd.ne'
          rw [← mul_assoc, mul_div_cancel₀ _ hd']
          exact hcGy (y k)
        obtain ⟨j, hj, hj'⟩ := Finset.exists_le_of_sum_le (Finset.nonempty_range_iff.mpr hd.ne') hsum
        exact ⟨j, Finset.mem_range.mp hj, hj'⟩
      have hunion : {k | 3 ∣ numeratorWord p v [] k} ⊆ ⋃ j ∈ {j | j < d},
          {k | 3 ∣ numeratorWord p v [] k ∧ cG / d * nsq (y k) ≤ nsq (y k ᵥ* (F ^ j * T))} := by
        intro k hk
        obtain ⟨j, hj, hj'⟩ := hcover k
        exact Set.mem_biUnion hj ⟨hk, hj'⟩
      obtain ⟨j, hj, hjinf⟩ : ∃ j < d, {k | 3 ∣ numeratorWord p v [] k ∧
          cG / d * nsq (y k) ≤ nsq (y k ᵥ* (F ^ j * T))}.Infinite := by
        by_contra hc
        push Not at hc
        exact hB ((Set.Finite.biUnion (Set.finite_lt_nat d) fun j hj =>
          hc j hj).subset hunion)
      refine ⟨List.replicate j false ++ [true], _, cG / d, by positivity, hjinf, fun k hk => ?_,
        fun k hk => ?_⟩
      · rw [numeratorWord_suffix]
        intro h3
        have := hk.1
        have h3' : 3 ∣ 2 ^ (j + 1) * numeratorWord p v [] k := Dvd.dvd.mul_left this _
        omega
      · rw [wordMatrix_append, wordMatrix_replicate_false, wordMatrix_singleton]
        exact hk.2
  obtain ⟨s, E, c₁, hc₁, hEinf, hE3, hEc⟩ := hsuf
  refine ⟨p, s, E, cH * c₁ * ‖ζ‖ ^ 2 / hn, by
    have : 0 < ‖ζ‖ := norm_pos_iff.mpr hζ
    positivity, hEinf, hE3, fun k hk => ?_⟩
  have hW : cH * nsq (y k ᵥ* wordMatrix F T s) ≤ quadValue F T α H (numeratorWord p v s k) := by
    have hA : wordMatrix F T (binTail (numeratorWord p v s k)) =
        wordMatrix F T p * wordMatrix F T v ^ k * wordMatrix F T s := amat_numeratorWord F T p v s k
    have := hcHx (y k ᵥ* wordMatrix F T s)
    unfold quadValue
    rw [hA, ← vecMul_vecMul, ← vecMul_vecMul]
    exact this
  have h1 := hEc k hk
  have h2 := hylow k
  have h3 : cH * c₁ * nsq (y k) ≤ quadValue F T α H (numeratorWord p v s k) := by
    calc cH * c₁ * nsq (y k) = cH * (c₁ * nsq (y k)) := by ring
      _ ≤ cH * nsq (y k ᵥ* wordMatrix F T s) := mul_le_mul_of_nonneg_left h1 hcH.le
      _ ≤ _ := hW
  rw [div_mul_eq_mul_div, div_le_iff₀ hn0]
  calc cH * c₁ * ‖ζ‖ ^ 2 * (‖z‖ ^ 2) ^ k = cH * c₁ * (‖ζ‖ ^ 2 * (‖z‖ ^ 2) ^ k) := by ring
    _ ≤ cH * c₁ * (nsq (y k) * hn) := mul_le_mul_of_nonneg_left h2 (by positivity)
    _ = cH * c₁ * nsq (y k) * hn := by ring
    _ ≤ _ := mul_le_mul_of_nonneg_right h3 hn0.le

end SPB

end Collatz.L5337

namespace Collatz.L5337

open Matrix Collatz.L5334

section SPB2

variable {d : ℕ} {F T : Matrix (Fin d) (Fin d) ℝ} {α : Fin d → ℝ} {H : Matrix (Fin d) (Fin d) ℝ}

theorem range_map_eq_seg (ω : ℕ → Bool) (s m : ℕ) :
    (List.range m).map (fun i => ω (s + i)) = seg ω s m := by
  apply List.ext_getElem
  · simp [seg_length]
  · intro i h1 h2
    simp [seg]

theorem inverseSource_lt {t j n x : ℕ} (hx : (x : ℚ) = inverseSource t j n) :
    x < 2 ^ t * (2 ^ j * n + 1) := by
  have h3 : (1 : ℚ) ≤ 3 ^ t := one_le_pow₀ (by norm_num)
  have hpos : (0 : ℚ) ≤ 2 ^ t * (2 ^ j * n + 1) := by positivity
  have : (x : ℚ) < 2 ^ t * (2 ^ j * n + 1) := by
    rw [hx, inverseSource]
    have : 2 ^ t * (2 ^ j * (n : ℚ) + 1) / 3 ^ t ≤ 2 ^ t * (2 ^ j * n + 1) :=
      div_le_self hpos h3
    linarith
  exact_mod_cast this

/-- The pumped upper bound: along the inverse sources of L5334 the value
grows at most like `(kappa e^(2ε))^(l k)`. -/
theorem upper_family (hW : IsWeak (quadValue F T α H)) {p v s : List Bool} (hl : 0 < v.length)
    {A B : ℚ} (hAB : ∀ k : ℕ, (numeratorWord p v s k : ℚ) = A * 2 ^ (v.length * k) + B)
    {E : Set ℕ} (hE : E.Infinite) (h3E : ∀ k ∈ E, ¬ 3 ∣ numeratorWord p v s k)
    {ε : ℝ} (hε : 0 < ε) :
    ∃ (E'' : Set ℕ) (C : ℝ), E''.Infinite ∧ E'' ⊆ E ∧ ∀ k ∈ E'',
      quadValue F T α H (numeratorWord p v s k) ≤
        C * ((kappa F T * Real.exp (2 * ε)) ^ v.length) ^ k := by
  obtain ⟨j, E', hseg, ⟨t₁, hpieces⟩, hnormal⟩ := Collatz.L5334.claim p v s hl A B hAB E hE h3E
  obtain ⟨r, hr1, hr⟩ := fair_rate_le F T hε
  have hr1' : (1 : ℝ) ≤ r := by exact_mod_cast hr1
  obtain ⟨t₂, ht₂⟩ := period_avg_le F T hnormal r (η := r * ε) (by positivity)
  set t := max t₁ t₂ with htdef
  obtain ⟨hsub, hinf, K₁, hK₁⟩ := hseg t
  obtain ⟨L, K₂, hLK⟩ := hpieces t (le_max_left _ _)
  set q := leadCoeff A t (j t) with hq
  set hp := periodLength q with hhp
  have hhp0 : 0 < hp := periodLength_pos q
  have hper := ht₂ t (le_max_right _ _)
  set κ := kappa F T with hκ
  have hκ1 : 1 ≤ κ := one_le_kappa F T
  have hlogκ : 0 ≤ Real.log κ := Real.log_nonneg hκ1
  set lam := Real.log κ + 2 * ε with hlam
  have hlam0 : 0 ≤ lam := by rw [hlam]; linarith
  have havg : ∑ i ∈ Finset.range hp, glogw F T (seg (periodDigit q) i r) ≤ hp * (r * lam) := by
    have h2r : (0 : ℝ) < 2 ^ r := by positivity
    have h1 : (2⁻¹ : ℝ) ^ r * ∑ z ∈ Finset.range (2 ^ r), glog (amat F T (2 ^ r + z)) ≤
        r * (Real.log κ + ε) := by
      rw [inv_pow, inv_mul_le_iff₀ h2r]; exact hr
    have hhp' : (0 : ℝ) ≤ hp := Nat.cast_nonneg _
    calc _ ≤ _ := hper
      _ ≤ hp * (r * (Real.log κ + ε) + r * ε) := by
        apply mul_le_mul_of_nonneg_left _ hhp'; linarith
      _ = hp * (r * lam) := by rw [hlam]; ring
  -- constants
  set cH := ∑ i, ∑ j, |H i j| with hcH
  have hcH0 : 0 ≤ cH := by positivity
  set G := letterBound F T with hG
  have hG1 : 1 ≤ G := one_le_letterBound F T
  set ct : ℕ := t + j t + 2 + p.length + s.length with hct
  set γ := 3 * (gam0 F T + r * gam1 F T) with hγ
  set D := (d : ℝ) * G ^ L with hD
  have hD0 : 0 ≤ D := by positivity
  set C := cH * nsq α * (D ^ 2 * Real.exp (γ + (ct + hp) * lam)) with hC
  refine ⟨{k | k ∈ E' t ∧ max K₁ K₂ ≤ k ∧ 2 ≤ k}, C, ?_, fun k hk => hsub hk.1, ?_⟩
  · have hfin : {k : ℕ | k < max (max K₁ K₂) 2}.Finite := Set.finite_lt_nat _
    refine (hinf.sdiff hfin).mono ?_
    rintro k ⟨hk, hk'⟩
    simp only [Set.mem_ofPred_eq, not_lt, max_le_iff] at hk' ⊢
    exact ⟨hk, hk'⟩
  · rintro k ⟨hkE, hkK, hk2⟩
    obtain ⟨x, hx, -, -, -, -, hxn⟩ := hK₁ k hkE (le_of_max_le_left hkK)
    set n := numeratorWord p v s k with hn
    have hn4 : 4 ≤ n := by
      have := numeratorWord_ge p v s k
      have h4 : 4 ≤ 2 ^ (v.length * k) := by
        calc 4 = 2 ^ 2 := by norm_num
          _ ≤ 2 ^ (v.length * k) := Nat.pow_le_pow_right (by norm_num) (by nlinarith)
      omega
    have hweak : quadValue F T α H n ≤ quadValue F T α H x := by
      have := weak_chain hW (x := x) (m := t + j t) (by rw [hxn]; omega)
      rwa [hxn] at this
    obtain ⟨P, S, s₀, m, hPL, hSL, hbx⟩ := hLK k hkE (le_of_max_le_right hkK) x hx
    rw [range_map_eq_seg] at hbx
    -- the length of the middle piece
    have hm : m ≤ ct + v.length * k := by
      have hxlt := inverseSource_lt hx
      have hnlt := numeratorWord_lt p v s k
      have hx2 : x < 2 ^ (ct + v.length * k) := by
        calc x < 2 ^ t * (2 ^ j t * n + 1) := hxlt
          _ ≤ 2 ^ t * (2 ^ j t * (2 * n)) := by
            gcongr; nlinarith [Nat.one_le_two_pow (n := j t)]
          _ = 2 ^ (t + j t + 1) * n := by ring
          _ < 2 ^ (t + j t + 1) * 2 ^ (1 + p.length + v.length * k + s.length) := by
            gcongr
          _ = 2 ^ (ct + v.length * k) := by rw [← pow_add, hct]; ring_nf
      have hlen : (binTail x).length ≤ ct + v.length * k := by
        rw [binTail_length]
        have := Nat.size_le.mpr hx2
        omega
      rw [hbx] at hlen
      simp only [List.length_append, seg_length] at hlen
      omega
    -- the middle product
    have hmid : glogw F T (seg (periodDigit q) s₀ m) ≤ γ + (m + hp) * lam := by
      have h1 := glogw_periodic_le F T hhp0 (periodDigit_periodic q) s₀ m r hr1
      have h2 : ((m / hp + 1 : ℕ) : ℝ) * hp ≤ m + hp := by
        have : (m / hp + 1) * hp ≤ m + hp := by
          rw [add_mul, one_mul]; exact Nat.add_le_add_right (Nat.div_mul_le_self m hp) hp
        exact_mod_cast this
      have h3 : ((m / hp + 1 : ℕ) : ℝ) * ∑ i ∈ Finset.range hp, glogw F T (seg (periodDigit q) i r) ≤
          (m + hp) * (r * lam) := by
        calc _ ≤ ((m / hp + 1 : ℕ) : ℝ) * (hp * (r * lam)) :=
              mul_le_mul_of_nonneg_left havg (Nat.cast_nonneg _)
          _ = (((m / hp + 1 : ℕ) : ℝ) * hp) * (r * lam) := by ring
          _ ≤ (m + hp) * (r * lam) := mul_le_mul_of_nonneg_right h2 (by positivity)
      have h4 : r * glogw F T (seg (periodDigit q) s₀ m) ≤ r * (γ + (m + hp) * lam) := by
        rw [hγ]; nlinarith
      exact le_of_mul_le_mul_left h4 (by positivity)
    have hfroM : fro2 (wordMatrix F T (seg (periodDigit q) s₀ m)) ≤ Real.exp (γ + (m + hp) * lam) := by
      calc _ ≤ max (fro2 (wordMatrix F T (seg (periodDigit q) s₀ m))) 1 := le_max_left _ _
        _ = Real.exp (glogw F T (seg (periodDigit q) s₀ m)) := by
          rw [glogw, glog, Real.exp_log (by positivity)]
        _ ≤ _ := Real.exp_le_exp.mpr hmid
    have hfroP : fro2 (wordMatrix F T P) ≤ D := by
      refine (fro2_wordMatrix_le F T P).trans ?_
      rw [hD]; gcongr
    have hfroS : fro2 (wordMatrix F T S) ≤ D := by
      refine (fro2_wordMatrix_le F T S).trans ?_
      rw [hD]; gcongr
    have hfrox : fro2 (amat F T x) ≤ D ^ 2 * Real.exp (γ + (m + hp) * lam) := by
      unfold amat
      rw [hbx, wordMatrix_append, wordMatrix_append]
      calc _ ≤ fro2 (wordMatrix F T P * wordMatrix F T (seg (periodDigit q) s₀ m)) *
              fro2 (wordMatrix F T S) := fro2_mul_le _ _
        _ ≤ (fro2 (wordMatrix F T P) * fro2 (wordMatrix F T (seg (periodDigit q) s₀ m))) *
              fro2 (wordMatrix F T S) :=
            mul_le_mul_of_nonneg_right (fro2_mul_le _ _) (fro2_nonneg _)
        _ ≤ (D * Real.exp (γ + (m + hp) * lam)) * D :=
            mul_le_mul (mul_le_mul hfroP hfroM (fro2_nonneg _) hD0) hfroS (fro2_nonneg _)
              (mul_nonneg hD0 (Real.exp_pos _).le)
        _ = _ := by ring
    have hexp : Real.exp (γ + (m + hp) * lam) ≤
        Real.exp (γ + (ct + hp) * lam) * ((κ * Real.exp (2 * ε)) ^ v.length) ^ k := by
      have hb : ((κ * Real.exp (2 * ε)) ^ v.length) ^ k = Real.exp ((v.length * k : ℕ) * lam) := by
        rw [← pow_mul, ← Real.exp_log (show 0 < κ * Real.exp (2 * ε) by positivity), ← Real.exp_nat_mul,
          Real.log_mul (by positivity) (by positivity), Real.log_exp, hlam]
      rw [hb, ← Real.exp_add]
      apply Real.exp_le_exp.mpr
      have : (m : ℝ) ≤ ct + (v.length * k : ℕ) := by exact_mod_cast hm
      nlinarith
    calc quadValue F T α H n ≤ quadValue F T α H x := hweak
      _ ≤ cH * nsq α * fro2 (amat F T x) := quadValue_le x
      _ ≤ cH * nsq α * (D ^ 2 * Real.exp (γ + (m + hp) * lam)) :=
          mul_le_mul_of_nonneg_left hfrox (mul_nonneg hcH0 (nsq_nonneg α))
      _ ≤ cH * nsq α * (D ^ 2 * (Real.exp (γ + (ct + hp) * lam) *
            ((κ * Real.exp (2 * ε)) ^ v.length) ^ k)) :=
          mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_left hexp (sq_nonneg D))
            (mul_nonneg hcH0 (nsq_nonneg α))
      _ = C * ((κ * Real.exp (2 * ε)) ^ v.length) ^ k := by rw [hC]; ring

/-- Eventual domination along an infinite set compares the bases. -/
theorem le_of_pow_le_infinite {a b C : ℝ} (_ha : 0 < a) (hb : 0 < b) {S : Set ℕ} (hS : S.Infinite)
    (h : ∀ k ∈ S, a ^ k ≤ C * b ^ k) : a ≤ b := by
  by_contra hab
  push Not at hab
  have h1 : 1 < a / b := (one_lt_div hb).mpr hab
  obtain ⟨K, hK⟩ := (Filter.tendsto_atTop_atTop.mp (tendsto_pow_atTop_atTop_of_one_lt h1)) (C + 1)
  obtain ⟨k, hkS, hkK⟩ := hS.exists_gt K
  have := hK k hkK.le
  have h2 := h k hkS
  rw [div_pow, le_div_iff₀ (by positivity)] at this
  nlinarith [pow_pos hb k]

/-- (SPB): every complex eigenvalue of every word product has
`|z|^2 ≤ kappa^|w|`. -/
theorem spb (hW : IsWeak (quadValue F T α H)) (hα : α ≠ 0) (hH : H.PosDef) (hI : RowIrred F T)
    (hT0 : T ≠ 0) (w : List Bool) {z : ℂ} {h : Fin d → ℂ} (hh : h ≠ 0)
    (heq : (wordMatrix F T w).map (algebraMap ℝ ℂ) *ᵥ h = z • h) :
    ‖z‖ ^ 2 ≤ kappa F T ^ w.length := by
  have hκ0 := kappa_pos F T
  by_cases hw : w = []
  · subst hw
    rw [wordMatrix_nil, Matrix.map_one _ (map_zero _) (map_one _), one_mulVec] at heq
    have hz : z = 1 := by
      have : (z - 1) • h = 0 := by rw [sub_smul, ← heq, one_smul, sub_self]
      rcases smul_eq_zero.mp this with h1 | h1
      · exact (sub_eq_zero.mp h1)
      · exact absurd h1 hh
    rw [hz]; simp
  rcases eq_or_ne z 0 with rfl | hz0
  · simp only [norm_zero, ne_eq, OfNat.ofNat_ne_zero, not_false_eq_true, zero_pow]
    positivity
  have hl : 0 < w.length := List.length_pos_iff.mpr hw
  obtain ⟨p, s, E, c, hc, hEinf, hE3, hEc⟩ := lower_family hα hH hI hT0 hh heq
  obtain ⟨A, B, hAB⟩ := numeratorWord_affine p w s hl
  have hz2 : 0 < ‖z‖ ^ 2 := by have := norm_pos_iff.mpr hz0; positivity
  have heps : ∀ ε > 0, ‖z‖ ^ 2 ≤ (kappa F T * Real.exp (2 * ε)) ^ w.length := by
    intro ε hε
    obtain ⟨E'', C, hinf, hsub, hup⟩ := upper_family (F := F) (T := T) (α := α) (H := H) hW hl hAB hEinf hE3 hε
    apply le_of_pow_le_infinite hz2 (by positivity) hinf (C := C / c)
    intro k hk
    have h1 := hEc k (hsub hk)
    have h2 := hup k hk
    rw [div_mul_eq_mul_div, le_div_iff₀ hc]
    linarith
  by_contra hlt
  push Not at hlt
  set R := ‖z‖ ^ 2 / kappa F T ^ w.length with hR
  have hR1 : 1 < R := by rw [hR, one_lt_div (by positivity)]; exact hlt
  set ε := Real.log R / (4 * w.length) with hε
  have hl' : (0 : ℝ) < w.length := by exact_mod_cast hl
  have hε0 : 0 < ε := div_pos (Real.log_pos hR1) (by positivity)
  have := heps ε hε0
  rw [mul_pow, ← Real.exp_nat_mul] at this
  have hexp : Real.exp (w.length * (2 * ε)) < R := by
    have : (w.length : ℝ) * (2 * ε) = Real.log R / 2 := by rw [hε]; field_simp; ring
    rw [this]
    calc Real.exp (Real.log R / 2) < Real.exp (Real.log R) :=
          Real.exp_lt_exp.mpr (by linarith [Real.log_pos hR1])
      _ = R := Real.exp_log (by linarith)
  have hκl : 0 < kappa F T ^ w.length := by positivity
  rw [hR, lt_div_iff₀ hκl] at hexp
  linarith

end SPB2

end Collatz.L5337

namespace Collatz.L5337

open Matrix Collatz.L5334

/-! ## From eigenvalue bounds to the uniform product bound -/

section Uniform

variable {d : ℕ}

/-- Every root of the characteristic polynomial of a real matrix is a
complex eigenvalue. -/
theorem exists_eigvec_of_root {P : Matrix (Fin d) (Fin d) ℝ} {z : ℂ}
    (hz : z ∈ (P.map (algebraMap ℝ ℂ)).charpoly.roots) :
    ∃ h : Fin d → ℂ, h ≠ 0 ∧ P.map (algebraMap ℝ ℂ) *ᵥ h = z • h := by
  have hne : (P.map (algebraMap ℝ ℂ)).charpoly ≠ 0 := (charpoly_monic _).ne_zero
  have hroot := (Polynomial.mem_roots hne).mp hz
  rw [Polynomial.IsRoot, eval_charpoly] at hroot
  obtain ⟨h, hh, hker⟩ := exists_mulVec_eq_zero_iff.mpr hroot
  refine ⟨h, hh, ?_⟩
  rw [sub_mulVec, sub_eq_zero] at hker
  rw [← hker]
  funext i
  simp [scalar_apply, mulVec_diagonal]

/-- An eigenvalue bound `‖z‖ ≤ B` bounds the trace by `d B`, and in
dimension two the determinant by `B^2`. -/
theorem trace_le_of_eig {P : Matrix (Fin d) (Fin d) ℝ} {B : ℝ}
    (hP : ∀ (z : ℂ) (h : Fin d → ℂ), h ≠ 0 → P.map (algebraMap ℝ ℂ) *ᵥ h = z • h → ‖z‖ ≤ B) :
    |P.trace| ≤ d * B := by
  set Pc := P.map (algebraMap ℝ ℂ)
  have hs : Pc.charpoly.Splits := IsAlgClosed.splits _
  have htr : (P.trace : ℂ) = Pc.trace := by
    simp [Pc, trace, map_apply]
  have hcard : Pc.charpoly.roots.card = d := by
    rw [← hs.natDegree_eq_card_roots, charpoly_natDegree_eq_dim, Fintype.card_fin]
  rw [trace_eq_sum_roots_charpoly_of_splits hs] at htr
  have h1 : ‖(P.trace : ℂ)‖ ≤ d * B := by
    rw [htr]
    refine (norm_multiset_sum_le _).trans ?_
    have := Multiset.sum_le_card_nsmul (Pc.charpoly.roots.map fun x => ‖x‖) B (by
      intro x hx
      obtain ⟨z, hz, rfl⟩ := Multiset.mem_map.mp hx
      obtain ⟨h, hh, he⟩ := exists_eigvec_of_root hz
      exact hP z h hh he)
    rw [Multiset.card_map, hcard, nsmul_eq_mul] at this
    exact this
  rwa [Complex.norm_real, Real.norm_eq_abs] at h1

theorem det_le_of_eig_two {P : Matrix (Fin 2) (Fin 2) ℝ} {B : ℝ}
    (hP : ∀ (z : ℂ) (h : Fin 2 → ℂ), h ≠ 0 → P.map (algebraMap ℝ ℂ) *ᵥ h = z • h → ‖z‖ ≤ B) :
    |P.det| ≤ B ^ 2 := by
  set Pc := P.map (algebraMap ℝ ℂ)
  have hs : Pc.charpoly.Splits := IsAlgClosed.splits _
  have hdet : (P.det : ℂ) = Pc.det := by
    rw [det_fin_two, det_fin_two]; simp [Pc]
  have hcard : Pc.charpoly.roots.card = 2 := by
    rw [← hs.natDegree_eq_card_roots, charpoly_natDegree_eq_dim, Fintype.card_fin]
  rw [det_eq_prod_roots_charpoly_of_splits hs] at hdet
  obtain ⟨x, y, hxy⟩ := Multiset.card_eq_two.mp hcard
  have hx : ‖x‖ ≤ B := by
    obtain ⟨h, hh, he⟩ := exists_eigvec_of_root (P := P) (z := x) (by rw [hxy]; simp)
    exact hP x h hh he
  have hy : ‖y‖ ≤ B := by
    obtain ⟨h, hh, he⟩ := exists_eigvec_of_root (P := P) (z := y) (by rw [hxy]; simp)
    exact hP y h hh he
  rw [hxy] at hdet
  simp only [Multiset.insert_eq_cons, Multiset.prod_cons, Multiset.prod_singleton] at hdet
  have h1 : ‖(P.det : ℂ)‖ ≤ B ^ 2 := by
    rw [hdet, norm_mul, sq]
    exact mul_le_mul hx hy (norm_nonneg _) ((norm_nonneg _).trans hx)
  rwa [Complex.norm_real, Real.norm_eq_abs] at h1

variable {F T : Matrix (Fin d) (Fin d) ℝ}

/-- The eigenvalue bound in root form. -/
theorem eig_norm_le {κ : ℝ} (hκ : 0 ≤ κ)
    (hspec : ∀ (w : List Bool) (z : ℂ) (h : Fin d → ℂ), h ≠ 0 →
      (wordMatrix F T w).map (algebraMap ℝ ℂ) *ᵥ h = z • h → ‖z‖ ^ 2 ≤ κ ^ w.length)
    (w : List Bool) (z : ℂ) (h : Fin d → ℂ) (hh : h ≠ 0)
    (he : (wordMatrix F T w).map (algebraMap ℝ ℂ) *ᵥ h = z • h) :
    ‖z‖ ≤ Real.sqrt κ ^ w.length := by
  have h1 : ‖z‖ ^ 2 ≤ (Real.sqrt κ ^ w.length) ^ 2 := by
    rw [← pow_mul, mul_comm, pow_mul, Real.sq_sqrt hκ]
    exact hspec w z h hh he
  exact (pow_le_pow_iff_left₀ (norm_nonneg _) (by positivity) two_ne_zero).mp h1

theorem closure_subset_range (F T : Matrix (Fin d) (Fin d) ℝ) :
    (Submonoid.closure ({F, T} : Set (Matrix (Fin d) (Fin d) ℝ)) : Set _) ⊆
      Set.range (wordMatrix F T) := by
  intro M hM
  induction hM using Submonoid.closure_induction with
  | mem x hx =>
    rw [Set.mem_insert_iff, Set.mem_singleton_iff] at hx
    rcases hx with h | h
    · exact ⟨[false], by rw [h]; exact wordMatrix_singleton F T false⟩
    · exact ⟨[true], by rw [h]; exact wordMatrix_singleton F T true⟩
  | one => exact ⟨[], wordMatrix_nil F T⟩
  | mul x y _ _ hx hy =>
    obtain ⟨u, rfl⟩ := hx
    obtain ⟨v, rfl⟩ := hy
    exact ⟨u ++ v, wordMatrix_append F T u v⟩

/-- Case (ii): a full matrix algebra turns trace bounds into entry
bounds. -/
theorem uniform_of_adjoin (hadj : Algebra.adjoin ℝ {F, T} = ⊤) {κ : ℝ} (hκ : 0 ≤ κ)
    (hspec : ∀ (w : List Bool) (z : ℂ) (h : Fin d → ℂ), h ≠ 0 →
      (wordMatrix F T w).map (algebraMap ℝ ℂ) *ᵥ h = z • h → ‖z‖ ^ 2 ≤ κ ^ w.length) :
    ∃ C : ℝ, ∀ w : List Bool, fro2 (wordMatrix F T w) ≤ C * κ ^ w.length := by
  set R := Real.sqrt κ with hR
  have hR0 : 0 ≤ R := Real.sqrt_nonneg _
  have hRκ : R ^ 2 = κ := Real.sq_sqrt hκ
  have hspan : ∀ M : Matrix (Fin d) (Fin d) ℝ, ∃ (n : ℕ) (f : Fin n → ℝ) (u : Fin n → List Bool),
      ∑ i, f i • wordMatrix F T (u i) = M := by
    intro M
    have hM : M ∈ Submodule.span ℝ (Set.range (wordMatrix F T)) := by
      have h1 : M ∈ Subalgebra.toSubmodule
          (Algebra.adjoin ℝ ({F, T} : Set (Matrix (Fin d) (Fin d) ℝ))) := by
        rw [Subalgebra.mem_toSubmodule, hadj]; exact Algebra.mem_top
      rw [Algebra.adjoin_eq_span] at h1
      exact Submodule.span_mono (closure_subset_range F T) h1
    obtain ⟨n, f, g, hg⟩ := Submodule.mem_span_set'.mp hM
    choose u hu using fun i => (g i).2
    exact ⟨n, f, u, by rw [← hg]; simp [hu]⟩
  choose n f u hfu using fun ab : Fin d × Fin d => hspan (single ab.2 ab.1 1)
  set c : Fin d × Fin d → ℝ := fun ab => ∑ i, |f ab i| * (d * R ^ (u ab i).length) with hc
  refine ⟨∑ a, ∑ b, c (a, b) ^ 2, fun w => ?_⟩
  have hentry : ∀ a b, |wordMatrix F T w a b| ≤ c (a, b) * R ^ w.length := by
    intro a b
    have htr : wordMatrix F T w a b = ∑ i, f (a, b) i * (wordMatrix F T (w ++ u (a, b) i)).trace := by
      have := congrArg (fun M => (wordMatrix F T w * M).trace) (hfu (a, b))
      simp only [trace_mul_single, MulOpposite.op_one, one_smul] at this
      rw [← this, Finset.mul_sum, trace_sum]
      apply Finset.sum_congr rfl; intro i _
      rw [mul_smul_comm, trace_smul, wordMatrix_append, smul_eq_mul]
    rw [htr, hc, Finset.sum_mul]
    refine (Finset.abs_sum_le_sum_abs _ _).trans (Finset.sum_le_sum fun i _ => ?_)
    rw [abs_mul]
    have ht := trace_le_of_eig (P := wordMatrix F T (w ++ u (a, b) i))
      (fun z h hh he => eig_norm_le hκ hspec _ z h hh he)
    rw [List.length_append, pow_add] at ht
    calc |f (a, b) i| * |(wordMatrix F T (w ++ u (a, b) i)).trace|
        ≤ |f (a, b) i| * (d * (R ^ w.length * R ^ (u (a, b) i).length)) :=
          mul_le_mul_of_nonneg_left ht (abs_nonneg _)
      _ = |f (a, b) i| * (d * R ^ (u (a, b) i).length) * R ^ w.length := by ring
  unfold fro2
  rw [Finset.sum_mul]
  apply Finset.sum_le_sum; intro a _
  rw [Finset.sum_mul]
  apply Finset.sum_le_sum; intro b _
  have := hentry a b
  have hc0 : 0 ≤ c (a, b) * R ^ w.length := (abs_nonneg _).trans this
  calc wordMatrix F T w a b ^ 2 = |wordMatrix F T w a b| ^ 2 := (sq_abs _).symm
    _ ≤ (c (a, b) * R ^ w.length) ^ 2 := pow_le_pow_left₀ (abs_nonneg _) this 2
    _ = c (a, b) ^ 2 * κ ^ w.length := by rw [mul_pow, ← pow_mul, mul_comm w.length 2, pow_mul, hRκ]

end Uniform

/-! ## Case (i): two dimensions -/

section Two

/-- The trace, twisted trace and determinant form of a `2 × 2` matrix. -/
noncomputable def phi2 (T : Matrix (Fin 2) (Fin 2) ℝ) (P : Fin 2 → Fin 2 → ℝ) : ℝ :=
  (P 0 0 + P 1 1) ^ 2 + (P 0 0 * T 0 0 + P 0 1 * T 1 0 + P 1 0 * T 0 1 + P 1 1 * T 1 1) ^ 2 +
    |P 0 0 * P 1 1 - P 0 1 * P 1 0|

theorem phi2_pos {T : Matrix (Fin 2) (Fin 2) ℝ}
    (hdisc : (T 0 0 - T 1 1) ^ 2 + 4 * (T 0 1 * T 1 0) < 0) (P : Fin 2 → Fin 2 → ℝ) (hP : P ≠ 0) :
    0 < phi2 T P := by
  unfold phi2
  by_contra hle
  push Not at hle
  have h1 : (P 0 0 + P 1 1) ^ 2 = 0 := by
    nlinarith [sq_nonneg (P 0 0 + P 1 1), sq_nonneg (P 0 0 * T 0 0 + P 0 1 * T 1 0 + P 1 0 * T 0 1 + P 1 1 * T 1 1),
      abs_nonneg (P 0 0 * P 1 1 - P 0 1 * P 1 0)]
  have h2 : (P 0 0 * T 0 0 + P 0 1 * T 1 0 + P 1 0 * T 0 1 + P 1 1 * T 1 1) ^ 2 = 0 := by
    nlinarith [sq_nonneg (P 0 0 + P 1 1), sq_nonneg (P 0 0 * T 0 0 + P 0 1 * T 1 0 + P 1 0 * T 0 1 + P 1 1 * T 1 1),
      abs_nonneg (P 0 0 * P 1 1 - P 0 1 * P 1 0)]
  have h3 : |P 0 0 * P 1 1 - P 0 1 * P 1 0| = 0 := by
    nlinarith [sq_nonneg (P 0 0 + P 1 1), sq_nonneg (P 0 0 * T 0 0 + P 0 1 * T 1 0 + P 1 0 * T 0 1 + P 1 1 * T 1 1),
      abs_nonneg (P 0 0 * P 1 1 - P 0 1 * P 1 0)]
  have e1 : P 1 1 = -P 0 0 := by have := pow_eq_zero_iff (n := 2) (by norm_num) |>.mp h1; linarith
  have e2 := pow_eq_zero_iff (n := 2) (by norm_num) |>.mp h2
  have e3 := abs_eq_zero.mp h3
  rw [e1] at e2 e3
  set x := P 0 0; set y := P 0 1; set z := P 1 0
  set p := T 0 0 - T 1 1; set q := T 0 1; set r := T 1 0
  have l1 : x * p + y * r + z * q = 0 := by
    have : x * p = x * T 0 0 - x * T 1 1 := by rw [show p = T 0 0 - T 1 1 from rfl]; ring
    linarith
  have l2 : y * z = -x ^ 2 := by linear_combination -e3
  have hqr : q * r < 0 := by nlinarith [sq_nonneg p]
  have hq : q ≠ 0 := by intro h; rw [h] at hqr; simp at hqr
  have hr : r ≠ 0 := by intro h; rw [h] at hqr; simp at hqr
  have l3 : q * z ^ 2 + p * x * z - r * x ^ 2 = 0 := by
    have : z * (x * p + y * r + z * q) = 0 := by rw [l1, mul_zero]
    linear_combination this - r * l2
  have l4 : (2 * q * z + p * x) ^ 2 - (p ^ 2 + 4 * q * r) * x ^ 2 = 0 := by
    linear_combination 4 * q * l3
  have hx : x = 0 := by
    by_contra hx
    have : 0 < x ^ 2 := by positivity
    nlinarith [sq_nonneg (2 * q * z + p * x)]
  have hz : z = 0 := by
    rw [hx] at l4
    have : (2 * q * z) ^ 2 = 0 := by nlinarith
    have : 2 * q * z = 0 := by simpa using this
    rcases mul_eq_zero.mp this with h | h
    · exfalso; apply hq; linarith
    · exact h
  have hy : y = 0 := by
    rw [hx, hz] at l1
    have : y * r = 0 := by linarith
    exact (mul_eq_zero.mp this).resolve_right hr
  apply hP
  funext a b
  fin_cases a <;> fin_cases b
  · exact hx
  · exact hy
  · exact hz
  · simp only [Fin.mk_one, Pi.zero_apply]
    rw [e1, hx, neg_zero]

/-- Case (i): in dimension two the trace, twisted trace and determinant
control every entry. -/
theorem uniform_two {F T : Matrix (Fin 2) (Fin 2) ℝ}
    (hdisc : (T 0 0 - T 1 1) ^ 2 + 4 * (T 0 1 * T 1 0) < 0) {κ : ℝ} (hκ : 0 ≤ κ)
    (hspec : ∀ (w : List Bool) (z : ℂ) (h : Fin 2 → ℂ), h ≠ 0 →
      (wordMatrix F T w).map (algebraMap ℝ ℂ) *ᵥ h = z • h → ‖z‖ ^ 2 ≤ κ ^ w.length) :
    ∃ C : ℝ, ∀ w : List Bool, fro2 (wordMatrix F T w) ≤ C * κ ^ w.length := by
  obtain ⟨c, hc, hcP⟩ := exists_pos_mul_norm_sq_le (E := Fin 2 → Fin 2 → ℝ) (phi2 T)
    (by unfold phi2; fun_prop)
    (by intro a P; simp only [phi2, Pi.smul_apply, smul_eq_mul]
        rw [show a * P 0 0 * (a * P 1 1) - a * P 0 1 * (a * P 1 0) =
          a ^ 2 * (P 0 0 * P 1 1 - P 0 1 * P 1 0) by ring, abs_mul, abs_of_nonneg (sq_nonneg a)]
        ring)
    (phi2_pos hdisc)
  set R := Real.sqrt κ with hR
  have hR0 : 0 ≤ R := Real.sqrt_nonneg _
  have hRκ : R ^ 2 = κ := Real.sq_sqrt hκ
  refine ⟨4 / c * (5 + 4 * κ), fun w => ?_⟩
  set P := wordMatrix F T w with hP
  have hτ : |P 0 0 + P 1 1| ≤ 2 * R ^ w.length := by
    have := trace_le_of_eig (P := P) (fun z h hh he => eig_norm_le hκ hspec w z h hh he)
    rwa [trace_fin_two, Nat.cast_ofNat] at this
  have hσ : |P 0 0 * T 0 0 + P 0 1 * T 1 0 + P 1 0 * T 0 1 + P 1 1 * T 1 1| ≤ 2 * R ^ (w.length + 1) := by
    have := trace_le_of_eig (P := wordMatrix F T (w ++ [true]))
      (fun z h hh he => eig_norm_le hκ hspec _ z h hh he)
    rw [wordMatrix_append, wordMatrix_singleton, trace_fin_two, List.length_append,
      List.length_singleton, Nat.cast_ofNat] at this
    simp only [Bool.cond_true, mul_apply, Fin.sum_univ_two] at this
    rw [← hP] at this
    convert this using 2; ring
  have hδ : |P 0 0 * P 1 1 - P 0 1 * P 1 0| ≤ (R ^ w.length) ^ 2 := by
    have := det_le_of_eig_two (P := P) (fun z h hh he => eig_norm_le hκ hspec w z h hh he)
    rwa [det_fin_two] at this
  have hRw : (R ^ w.length) ^ 2 = κ ^ w.length := by rw [← pow_mul, mul_comm, pow_mul, hRκ]
  have hphi : phi2 T P ≤ (5 + 4 * κ) * κ ^ w.length := by
    unfold phi2
    have e1 : (P 0 0 + P 1 1) ^ 2 ≤ 4 * κ ^ w.length := by
      rw [← sq_abs, ← hRw]
      nlinarith [abs_nonneg (P 0 0 + P 1 1), pow_nonneg hR0 w.length]
    have e2 : (P 0 0 * T 0 0 + P 0 1 * T 1 0 + P 1 0 * T 0 1 + P 1 1 * T 1 1) ^ 2 ≤
        4 * κ * κ ^ w.length := by
      rw [← sq_abs, ← hRw, ← hRκ]
      have : R ^ (w.length + 1) = R ^ w.length * R := pow_succ _ _
      rw [this] at hσ
      nlinarith [abs_nonneg (P 0 0 * T 0 0 + P 0 1 * T 1 0 + P 1 0 * T 0 1 + P 1 1 * T 1 1),
        pow_nonneg hR0 w.length, mul_nonneg (pow_nonneg hR0 w.length) hR0]
    rw [hRw] at hδ
    nlinarith
  set Pf : Fin 2 → Fin 2 → ℝ := fun i j => P i j with hPf
  have hnorm : fro2 P ≤ 4 * ‖Pf‖ ^ 2 := by
    unfold fro2
    simp only [Fin.sum_univ_two]
    have hij : ∀ i j, P i j ^ 2 ≤ ‖Pf‖ ^ 2 := by
      intro i j
      have h1 : ‖Pf i j‖ ≤ ‖Pf i‖ := norm_le_pi_norm (Pf i) j
      have h2 : ‖Pf i‖ ≤ ‖Pf‖ := norm_le_pi_norm Pf i
      rw [← sq_abs, ← Real.norm_eq_abs]
      exact pow_le_pow_left₀ (norm_nonneg _) (h1.trans h2) 2
    linarith [hij 0 0, hij 0 1, hij 1 0, hij 1 1]
  have hphiP : phi2 T Pf = phi2 T P := rfl
  have := hcP Pf
  rw [hphiP] at this
  calc fro2 P ≤ 4 * ‖Pf‖ ^ 2 := hnorm
    _ ≤ 4 * (phi2 T P / c) := by
      apply mul_le_mul_of_nonneg_left _ (by norm_num)
      rw [le_div_iff₀ hc]; linarith
    _ ≤ 4 * ((5 + 4 * κ) * κ ^ w.length / c) := by gcongr
    _ = 4 / c * (5 + 4 * κ) * κ ^ w.length := by ring

end Two

end Collatz.L5337

namespace Collatz.L5337

open Matrix Collatz.L5334

/-! ## Residue classes against a measure with bounded density -/

section AP

/-- The residue weight `1[k ≡ c] - 1/Q`. -/
noncomputable def resW (Q c k : ℕ) : ℝ :=
  (if k % Q = c then 1 else 0) - 1 / (Q : ℝ)

theorem abs_resW_le {Q c k : ℕ} (hQ : 0 < Q) : |resW Q c k| ≤ 1 := by
  have hQ' : (1 : ℝ) ≤ Q := by exact_mod_cast hQ
  have h0 : 0 < 1 / (Q : ℝ) := by positivity
  have h1 : 1 / (Q : ℝ) ≤ 1 := by rw [div_le_one (by positivity)]; exact hQ'
  unfold resW
  split_ifs <;> rw [abs_le] <;> constructor <;> linarith

/-- An interval holds its share of a residue class up to one element. -/
theorem sum_Ico_resW {A B Q c : ℕ} (hQ : 0 < Q) (hc : c < Q) :
    |∑ k ∈ Finset.Ico A B, resW Q c k| ≤ 1 := by
  rcases lt_or_ge B A with hBA | hAB
  · rw [Finset.Ico_eq_empty_of_le hBA.le]; simp
  unfold resW
  rw [Finset.sum_sub_distrib, Finset.sum_boole, Finset.sum_const, Nat.card_Ico, nsmul_eq_mul]
  have h := Nat.Ico_filter_modEq_card A B (r := Q) hQ c
  have hfilt : (Finset.Ico A B).filter (fun k => k % Q = c) =
      (Finset.Ico A B).filter (fun k => k ≡ c [MOD Q]) := by
    ext k; simp [Nat.ModEq, Nat.mod_eq_of_lt hc]
  rw [hfilt]
  set X : ℚ := ((B : ℚ) - c) / Q with hX
  set Y : ℚ := ((A : ℚ) - c) / Q with hY
  have hQq : (0 : ℚ) < Q := by exact_mod_cast hQ
  have hXY : X - Y = ((B : ℚ) - A) / Q := by rw [hX, hY]; field_simp; ring
  have hYX : Y ≤ X := by
    have : (0 : ℚ) ≤ ((B : ℚ) - A) / Q := div_nonneg (by
      have : (A : ℚ) ≤ B := by exact_mod_cast hAB
      linarith) hQq.le
    linarith
  have hdiff : (0 : ℤ) ≤ ⌈X⌉ - ⌈Y⌉ := by have := Int.ceil_le_ceil hYX; omega
  rw [max_eq_left hdiff] at h
  have h1 := Int.le_ceil X
  have h2 := Int.ceil_lt_add_one X
  have h3 := Int.le_ceil Y
  have h4 := Int.ceil_lt_add_one Y
  have hq : (((Finset.Ico A B).filter (fun k => k ≡ c [MOD Q])).card : ℚ) = ⌈X⌉ - ⌈Y⌉ := by
    exact_mod_cast h
  have hfin : |(((Finset.Ico A B).filter (fun k => k ≡ c [MOD Q])).card : ℚ) -
      ((B : ℚ) - A) * (1 / Q)| ≤ 1 := by
    rw [mul_one_div, ← hXY, hq, abs_le]
    constructor <;> linarith
  rw [Nat.cast_sub hAB]
  have := (Rat.cast_le (K := ℝ)).mpr hfin
  push_cast at this
  exact this

/-- A window of consecutive integers cut by an interval holds its share
of a residue class up to one element. -/
theorem sum_window_resW (u n a b Q c : ℕ) (hQ : 0 < Q) (hc : c < Q) :
    |∑ j ∈ Finset.range n, (if a ≤ u + j ∧ u + j < b then (1 : ℝ) else 0) * resW Q c (u + j)| ≤ 1 := by
  have e1 : ∑ j ∈ Finset.range n, (if a ≤ u + j ∧ u + j < b then (1 : ℝ) else 0) * resW Q c (u + j) =
      ∑ k ∈ Finset.Ico u (u + n), (if k ∈ Finset.Ico a b then resW Q c k else 0) := by
    rw [Finset.sum_Ico_eq_sum_range, show u + n - u = n by omega]
    apply Finset.sum_congr rfl; intro j _
    simp only [Finset.mem_Ico, ite_mul, one_mul, zero_mul]
  rw [e1, ← Finset.sum_filter, Finset.filter_mem_eq_inter, Finset.Ico_inter_Ico]
  exact sum_Ico_resW hQ hc

theorem sum_range_two_mul (n : ℕ) (f : ℕ → ℝ) :
    ∑ j ∈ Finset.range (2 * n), f j = ∑ j ∈ Finset.range n, (f (2 * j) + f (2 * j + 1)) := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [show 2 * (n + 1) = 2 * n + 1 + 1 by ring, Finset.sum_range_succ, Finset.sum_range_succ, ih,
      Finset.sum_range_succ]
    ring

variable (μ : ℕ → ℕ → ℝ)

theorem block_sum (hcons : ∀ L i, μ L i = μ (L + 1) (2 * i) + μ (L + 1) (2 * i + 1)) :
    ∀ s L i, ∑ j ∈ Finset.range (2 ^ s), μ (L + s) (i * 2 ^ s + j) = μ L i := by
  intro s
  induction s with
  | zero => intro L i; simp
  | succ s ih =>
    intro L i
    rw [pow_succ, mul_comm (2 ^ s) 2, sum_range_two_mul, ← ih L i]
    apply Finset.sum_congr rfl; intro j _
    rw [hcons (L + s) (i * 2 ^ s + j)]
    congr 2 <;> ring

/-- The energy `2^L Σ μ_L(k)^2`. -/
noncomputable def energy (L : ℕ) : ℝ :=
  2 ^ L * ∑ k ∈ Finset.range (2 ^ L), μ L k ^ 2

theorem pythagoras (hcons : ∀ L i, μ L i = μ (L + 1) (2 * i) + μ (L + 1) (2 * i + 1)) (r s : ℕ) :
    ∑ i ∈ Finset.range (2 ^ r), ∑ j ∈ Finset.range (2 ^ s),
        (μ (r + s) (i * 2 ^ s + j) - (2⁻¹ : ℝ) ^ s * μ r i) ^ 2 =
      (energy μ (r + s) - energy μ r) / 2 ^ (r + s) := by
  have hper : ∀ i, ∑ j ∈ Finset.range (2 ^ s), (μ (r + s) (i * 2 ^ s + j) - (2⁻¹ : ℝ) ^ s * μ r i) ^ 2 =
      ∑ j ∈ Finset.range (2 ^ s), μ (r + s) (i * 2 ^ s + j) ^ 2 - (2⁻¹ : ℝ) ^ s * μ r i ^ 2 := by
    intro i
    have hb := block_sum μ hcons s r i
    simp only [sub_sq, Finset.sum_add_distrib, Finset.sum_sub_distrib, Finset.sum_const,
      Finset.card_range, nsmul_eq_mul]
    rw [← Finset.sum_mul, ← Finset.mul_sum, hb]
    push_cast
    have h2 : (2 : ℝ) ^ s * (2⁻¹ : ℝ) ^ s = 1 := by rw [← mul_pow]; norm_num
    have : (2 : ℝ) ^ s * ((2⁻¹ : ℝ) ^ s * μ r i) ^ 2 = (2⁻¹ : ℝ) ^ s * μ r i ^ 2 := by
      rw [mul_pow, ← mul_assoc, sq ((2⁻¹ : ℝ) ^ s), ← mul_assoc, h2, one_mul]
    rw [this]; ring
  simp only [hper, Finset.sum_sub_distrib]
  rw [← sum_range_mul_split (2 ^ r) (2 ^ s) (fun k => μ (r + s) k ^ 2), ← Finset.mul_sum,
    eq_div_iff (by positivity), energy, energy, ← pow_add]
  have h2 : (2⁻¹ : ℝ) ^ s * 2 ^ s = 1 := by rw [← mul_pow]; norm_num
  linear_combination (-(∑ k ∈ Finset.range (2 ^ r), μ r k ^ 2) * 2 ^ r) * h2

theorem energy_mono (hcons : ∀ L i, μ L i = μ (L + 1) (2 * i) + μ (L + 1) (2 * i + 1)) (r s : ℕ) :
    energy μ r ≤ energy μ (r + s) := by
  have h := pythagoras μ hcons r s
  have h0 : 0 ≤ ∑ i ∈ Finset.range (2 ^ r), ∑ j ∈ Finset.range (2 ^ s),
      (μ (r + s) (i * 2 ^ s + j) - (2⁻¹ : ℝ) ^ s * μ r i) ^ 2 := by positivity
  rw [h] at h0
  have : (0 : ℝ) < 2 ^ (r + s) := by positivity
  have := (div_nonneg_iff.mp h0)
  rcases this with ⟨h1, _⟩ | ⟨_, h2⟩
  · linarith
  · linarith

theorem total_mass (hcons : ∀ L i, μ L i = μ (L + 1) (2 * i) + μ (L + 1) (2 * i + 1)) (L : ℕ) :
    ∑ k ∈ Finset.range (2 ^ L), μ L k = μ 0 0 := by
  have := block_sum μ hcons L 0 0
  simpa using this

/-- Equidistribution in residue classes: for a fixed modulus, every
interval at a deep level carries its share of the mass up to `ε`. -/
theorem ap_equidist (hcons : ∀ L i, μ L i = μ (L + 1) (2 * i) + μ (L + 1) (2 * i + 1))
    (hnn : ∀ L i, 0 ≤ μ L i) {C : ℝ} (hbd : ∀ L i, i < 2 ^ L → μ L i ≤ C * (2⁻¹ : ℝ) ^ L)
    {Q : ℕ} (hQ : 0 < Q) {ε : ℝ} (hε : 0 < ε) :
    ∃ L₀ : ℕ, ∀ L, L₀ ≤ L → ∀ a b c v : ℕ, c < Q →
      |∑ k ∈ Finset.range (2 ^ L), (if a ≤ k ∧ k < b then (1 : ℝ) else 0) * resW Q c (k + v) * μ L k| ≤
        ε := by
  -- the energy is bounded and monotone
  have hEb : ∀ L, energy μ L ≤ C * μ 0 0 := by
    intro L
    unfold energy
    have : ∑ k ∈ Finset.range (2 ^ L), μ L k ^ 2 ≤
        ∑ k ∈ Finset.range (2 ^ L), μ L k * (C * (2⁻¹ : ℝ) ^ L) := by
      apply Finset.sum_le_sum; intro k hk
      rw [sq]; exact mul_le_mul_of_nonneg_left (hbd L k (Finset.mem_range.mp hk)) (hnn L k)
    rw [← Finset.sum_mul, total_mass μ hcons] at this
    have h2 : (2 : ℝ) ^ L * (2⁻¹ : ℝ) ^ L = 1 := by rw [← mul_pow]; norm_num
    calc (2 : ℝ) ^ L * ∑ k ∈ Finset.range (2 ^ L), μ L k ^ 2
        ≤ 2 ^ L * (μ 0 0 * (C * (2⁻¹ : ℝ) ^ L)) := mul_le_mul_of_nonneg_left this (by positivity)
      _ = C * μ 0 0 * (2 ^ L * (2⁻¹ : ℝ) ^ L) := by ring
      _ = C * μ 0 0 := by rw [h2, mul_one]
  set η := ε / 2 with hη
  have hη0 : 0 < η := by positivity
  have hne : (Set.range (energy μ)).Nonempty := ⟨_, ⟨0, rfl⟩⟩
  have hbdd : BddAbove (Set.range (energy μ)) := ⟨C * μ 0 0, by rintro _ ⟨L, rfl⟩; exact hEb L⟩
  obtain ⟨_, ⟨r, rfl⟩, hr⟩ := exists_lt_of_lt_csSup hne
    (show sSup (Set.range (energy μ)) - η ^ 2 < sSup (Set.range (energy μ)) by
      have : 0 < η ^ 2 := by positivity
      linarith)
  have hgap : ∀ s, energy μ (r + s) - energy μ r < η ^ 2 := by
    intro s
    have := le_csSup hbdd ⟨r + s, rfl⟩
    linarith
  have hμ00 : 0 ≤ μ 0 0 := hnn 0 0
  obtain ⟨s₀, hs₀⟩ : ∃ s₀ : ℕ, (2⁻¹ : ℝ) ^ s₀ * μ 0 0 ≤ ε / 2 := by
    obtain ⟨s₀, hs₀⟩ := exists_pow_lt_of_lt_one (show 0 < ε / 2 / (μ 0 0 + 1) by positivity)
      (show (2⁻¹ : ℝ) < 1 by norm_num)
    refine ⟨s₀, ?_⟩
    rw [lt_div_iff₀ (by positivity)] at hs₀
    nlinarith [pow_nonneg (show (0 : ℝ) ≤ 2⁻¹ by norm_num) s₀]
  refine ⟨r + s₀, fun L hL a b c v hc => ?_⟩
  obtain ⟨s, rfl⟩ : ∃ s, L = r + s := ⟨L - r, by omega⟩
  have hs : s₀ ≤ s := by omega
  set w : ℕ → ℝ := fun k => (if a ≤ k ∧ k < b then (1 : ℝ) else 0) * resW Q c (k + v) with hw
  have hw1 : ∀ k, |w k| ≤ 1 := by
    intro k
    rw [hw, abs_mul]
    have := abs_resW_le (c := c) (k := k + v) hQ
    split_ifs <;> simp [this]
  set σ : ℕ → ℕ → ℝ := fun i j => (2⁻¹ : ℝ) ^ s * μ r i with hσ
  rw [pow_add, sum_range_mul_split]
  have hsum : ∑ i ∈ Finset.range (2 ^ r), ∑ j ∈ Finset.range (2 ^ s),
      (if a ≤ i * 2 ^ s + j ∧ i * 2 ^ s + j < b then (1 : ℝ) else 0) * resW Q c (i * 2 ^ s + j + v) *
        μ (r + s) (i * 2 ^ s + j) =
      ∑ i ∈ Finset.range (2 ^ r), ∑ j ∈ Finset.range (2 ^ s),
        w (i * 2 ^ s + j) * (μ (r + s) (i * 2 ^ s + j) - σ i j) +
      ∑ i ∈ Finset.range (2 ^ r), ∑ j ∈ Finset.range (2 ^ s), σ i j * w (i * 2 ^ s + j) := by
    rw [← Finset.sum_add_distrib]
    apply Finset.sum_congr rfl; intro i _
    rw [← Finset.sum_add_distrib]
    apply Finset.sum_congr rfl; intro j _
    simp only [hw]; ring
  rw [hsum]
  -- the fluctuation term
  have hfluct : |∑ i ∈ Finset.range (2 ^ r), ∑ j ∈ Finset.range (2 ^ s),
      w (i * 2 ^ s + j) * (μ (r + s) (i * 2 ^ s + j) - σ i j)| ≤ η := by
    have hcs : (∑ i ∈ Finset.range (2 ^ r), ∑ j ∈ Finset.range (2 ^ s),
        |μ (r + s) (i * 2 ^ s + j) - σ i j|) ^ 2 ≤ energy μ (r + s) - energy μ r := by
      have hpy := pythagoras μ hcons r s
      rw [← Finset.sum_product', ← Finset.sum_product'] at *
      have := Finset.sum_mul_sq_le_sq_mul_sq (Finset.range (2 ^ r) ×ˢ Finset.range (2 ^ s))
        (fun _ => (1 : ℝ)) (fun p => |μ (r + s) (p.1 * 2 ^ s + p.2) - σ p.1 p.2|)
      simp only [one_mul, one_pow, Finset.sum_const, Finset.card_product, Finset.card_range, sq_abs,
        nsmul_eq_mul, mul_one] at this
      have hσ' : ∀ p : ℕ × ℕ, σ p.1 p.2 = (2⁻¹ : ℝ) ^ s * μ r p.1 := fun p => rfl
      simp only [hσ'] at this ⊢
      rw [hpy] at this
      push_cast at this
      rw [← pow_add] at this
      have h2 : (0 : ℝ) < 2 ^ (r + s) := by positivity
      rwa [mul_div_cancel₀ _ h2.ne'] at this
    have hl1 : ∑ i ∈ Finset.range (2 ^ r), ∑ j ∈ Finset.range (2 ^ s),
        |μ (r + s) (i * 2 ^ s + j) - σ i j| ≤ η := by
      have h0 : 0 ≤ ∑ i ∈ Finset.range (2 ^ r), ∑ j ∈ Finset.range (2 ^ s),
          |μ (r + s) (i * 2 ^ s + j) - σ i j| := by positivity
      have := hcs.trans (hgap s).le
      exact (pow_le_pow_iff_left₀ h0 hη0.le two_ne_zero).mp this
    refine (Finset.abs_sum_le_sum_abs _ _).trans ((Finset.sum_le_sum fun i _ =>
      (Finset.abs_sum_le_sum_abs _ _).trans (Finset.sum_le_sum fun j _ => ?_)).trans hl1)
    rw [abs_mul]
    exact mul_le_of_le_one_left (abs_nonneg _) (hw1 _)
  -- the mean term
  have hmean : |∑ i ∈ Finset.range (2 ^ r), ∑ j ∈ Finset.range (2 ^ s), σ i j * w (i * 2 ^ s + j)| ≤
      ε / 2 := by
    have hi : ∀ i, |∑ j ∈ Finset.range (2 ^ s), σ i j * w (i * 2 ^ s + j)| ≤ (2⁻¹ : ℝ) ^ s * μ r i := by
      intro i
      rw [hσ]; simp only
      rw [← Finset.mul_sum, abs_mul, abs_of_nonneg (by have := hnn r i; positivity)]
      apply mul_le_of_le_one_right (by have := hnn r i; positivity)
      have heq : ∑ j ∈ Finset.range (2 ^ s), w (i * 2 ^ s + j) =
          ∑ j ∈ Finset.range (2 ^ s), (if a + v ≤ i * 2 ^ s + v + j ∧ i * 2 ^ s + v + j < b + v
            then (1 : ℝ) else 0) * resW Q c (i * 2 ^ s + v + j) := by
        apply Finset.sum_congr rfl; intro j _
        simp only [hw]
        rw [show i * 2 ^ s + j + v = i * 2 ^ s + v + j by ring]
        congr 1
        by_cases h1 : a ≤ i * 2 ^ s + j ∧ i * 2 ^ s + j < b
        · have h2 : a + v ≤ i * 2 ^ s + v + j ∧ i * 2 ^ s + v + j < b + v := by omega
          simp only [h1, h2, and_self, ↓reduceIte]
        · have h2 : ¬ (a + v ≤ i * 2 ^ s + v + j ∧ i * 2 ^ s + v + j < b + v) := by omega
          simp only [h1, h2, ↓reduceIte]
      rw [heq]
      exact sum_window_resW (i * 2 ^ s + v) (2 ^ s) (a + v) (b + v) Q c hQ hc
    calc _ ≤ ∑ i ∈ Finset.range (2 ^ r), |∑ j ∈ Finset.range (2 ^ s), σ i j * w (i * 2 ^ s + j)| :=
          Finset.abs_sum_le_sum_abs _ _
      _ ≤ ∑ i ∈ Finset.range (2 ^ r), (2⁻¹ : ℝ) ^ s * μ r i := Finset.sum_le_sum fun i _ => hi i
      _ = (2⁻¹ : ℝ) ^ s * μ 0 0 := by rw [← Finset.mul_sum, total_mass μ hcons]
      _ ≤ (2⁻¹ : ℝ) ^ s₀ * μ 0 0 := by
          apply mul_le_mul_of_nonneg_right _ hμ00
          exact pow_le_pow_of_le_one (by norm_num) (by norm_num) hs
      _ ≤ ε / 2 := hs₀
  calc _ ≤ _ := abs_add_le _ _
    _ ≤ η + ε / 2 := add_le_add hfluct hmean
    _ = ε := by rw [hη]; ring

end AP

end Collatz.L5337

namespace Collatz.L5337

open Matrix Collatz.L5334 Filter Topology

/-! ## A positive semidefinite Perron eigenmatrix -/

section Perron

variable {d : ℕ} (F T : Matrix (Fin d) (Fin d) ℝ)

/-- The positive map `L(X) = F X F^T + T X T^T`. -/
def Lam (M : Matrix (Fin d) (Fin d) ℝ) : Matrix (Fin d) (Fin d) ℝ :=
  F * M * Fᵀ + T * M * Tᵀ

theorem Lam_add (A B : Matrix (Fin d) (Fin d) ℝ) : Lam F T (A + B) = Lam F T A + Lam F T B := by
  simp only [Lam, mul_add, add_mul]; abel

theorem Lam_smul (c : ℝ) (A : Matrix (Fin d) (Fin d) ℝ) : Lam F T (c • A) = c • Lam F T A := by
  simp only [Lam, Matrix.mul_smul, Matrix.smul_mul, smul_add]

theorem Lam_apply (M : Matrix (Fin d) (Fin d) ℝ) (i j : Fin d) :
    Lam F T M i j = ∑ l, (∑ k, F i k * M k l) * F j l + ∑ l, (∑ k, T i k * M k l) * T j l := by
  simp only [Lam, Matrix.add_apply, mul_apply, transpose_apply]

/-- The quadratic form of `L(V)` splits along the two digits. -/
theorem quad_Lam (V : Matrix (Fin d) (Fin d) ℝ) (x : Fin d → ℝ) :
    x ⬝ᵥ (Lam F T V *ᵥ x) = (x ᵥ* F) ⬝ᵥ (V *ᵥ (x ᵥ* F)) + (x ᵥ* T) ⬝ᵥ (V *ᵥ (x ᵥ* T)) := by
  simp only [Lam, add_mulVec, dotProduct_add, ← mulVec_mulVec, dotProduct_mulVec, mulVec_transpose]

/-- `Y_k = Σ_{|w| = k} A_w A_w^T`. -/
noncomputable def ysum (k : ℕ) : Matrix (Fin d) (Fin d) ℝ :=
  ∑ i ∈ Finset.range (2 ^ k), amat F T (2 ^ k + i) * (amat F T (2 ^ k + i))ᵀ

theorem amat_two : amat F T 2 = F := by
  have := amat_double F T (n := 1) one_ne_zero
  rwa [amat_one, one_mul] at this

theorem amat_three : amat F T 3 = T := by
  have := amat_double_add_one F T (n := 1) one_ne_zero
  rwa [amat_one, one_mul] at this

theorem sum_range_mul_split' {M : Type} [AddCommMonoid M] (m n : ℕ) (f : ℕ → M) :
    ∑ i ∈ Finset.range (m * n), f i = ∑ i ∈ Finset.range m, ∑ j ∈ Finset.range n, f (i * n + j) := by
  induction m with
  | zero => simp
  | succ m ih =>
    rw [show (m + 1) * n = m * n + n by ring, Finset.sum_range_add, ih, Finset.sum_range_succ]

theorem Lam_ysum (k : ℕ) : Lam F T (ysum F T k) = ysum F T (k + 1) := by
  have hg : ∀ a j, j < 2 ^ k →
      amat F T (2 ^ (k + 1) + (a * 2 ^ k + j)) = amat F T (2 + a) * amat F T (2 ^ k + j) := by
    intro a j hj; rw [show k + 1 = 1 + k by ring]; exact amat_split F T 1 k a j hj
  unfold ysum Lam
  rw [show Finset.range (2 ^ (k + 1)) = Finset.range (2 * 2 ^ k) by rw [pow_succ, mul_comm],
    sum_range_mul_split', Finset.sum_range_succ, Finset.sum_range_one]
  have h0 : ∀ j ∈ Finset.range (2 ^ k),
      amat F T (2 ^ (k + 1) + (0 * 2 ^ k + j)) * (amat F T (2 ^ (k + 1) + (0 * 2 ^ k + j)))ᵀ =
        F * (amat F T (2 ^ k + j) * (amat F T (2 ^ k + j))ᵀ) * Fᵀ := by
    intro j hj
    rw [hg 0 j (Finset.mem_range.mp hj), show 2 + 0 = 2 by rfl, amat_two, transpose_mul]
    simp only [Matrix.mul_assoc]
  have h1 : ∀ j ∈ Finset.range (2 ^ k),
      amat F T (2 ^ (k + 1) + (1 * 2 ^ k + j)) * (amat F T (2 ^ (k + 1) + (1 * 2 ^ k + j)))ᵀ =
        T * (amat F T (2 ^ k + j) * (amat F T (2 ^ k + j))ᵀ) * Tᵀ := by
    intro j hj
    rw [hg 1 j (Finset.mem_range.mp hj), show 2 + 1 = 3 by rfl, amat_three, transpose_mul]
    simp only [Matrix.mul_assoc]
  rw [Finset.sum_congr rfl h0, Finset.sum_congr rfl h1, ← Finset.sum_mul, ← Finset.mul_sum,
    ← Finset.sum_mul, ← Finset.mul_sum]

theorem trace_ysum (k : ℕ) : (ysum F T k).trace = wsum F T k := by
  simp only [ysum, trace_sum, wsum, fro2_eq_trace]

theorem abs_entry_le_fro2 (A : Matrix (Fin d) (Fin d) ℝ) (i j : Fin d) :
    |(A * Aᵀ) i j| ≤ fro2 A := by
  have hi : ∑ l, A i l ^ 2 ≤ fro2 A :=
    Finset.single_le_sum (f := fun i => ∑ l, A i l ^ 2) (fun _ _ => by positivity) (Finset.mem_univ i)
  have hj : ∑ l, A j l ^ 2 ≤ fro2 A :=
    Finset.single_le_sum (f := fun i => ∑ l, A i l ^ 2) (fun _ _ => by positivity) (Finset.mem_univ j)
  rw [mul_apply]
  calc |∑ l, A i l * Aᵀ l j| ≤ ∑ l, |A i l * Aᵀ l j| := Finset.abs_sum_le_sum_abs _ _
    _ ≤ ∑ l, (A i l ^ 2 + A j l ^ 2) / 2 := by
      apply Finset.sum_le_sum; intro l _
      rw [transpose_apply, abs_mul]
      nlinarith [sq_nonneg (|A i l| - |A j l|), sq_abs (A i l), sq_abs (A j l)]
    _ = (∑ l, A i l ^ 2 + ∑ l, A j l ^ 2) / 2 := by rw [← Finset.sum_div, Finset.sum_add_distrib]
    _ ≤ fro2 A := by linarith

theorem abs_ysum_le (k : ℕ) (i j : Fin d) : |ysum F T k i j| ≤ wsum F T k := by
  unfold ysum wsum
  rw [Matrix.sum_apply]
  exact (Finset.abs_sum_le_sum_abs _ _).trans (Finset.sum_le_sum fun l _ => abs_entry_le_fro2 _ i j)

theorem quad_ysum_nonneg (k : ℕ) (x : Fin d → ℝ) : 0 ≤ x ⬝ᵥ (ysum F T k *ᵥ x) := by
  unfold ysum
  rw [Matrix.sum_mulVec, dotProduct_sum]
  apply Finset.sum_nonneg; intro i _
  rw [← mulVec_mulVec, dotProduct_mulVec, mulVec_transpose]
  exact nsq_nonneg _

theorem ysum_symm (k : ℕ) (i j : Fin d) : ysum F T k i j = ysum F T k j i := by
  unfold ysum
  rw [Matrix.sum_apply, Matrix.sum_apply]
  apply Finset.sum_congr rfl; intro l _
  simp only [mul_apply, transpose_apply, mul_comm]

/-- `Z_N = Σ_{k<N} rho^(-k) Y_k`. -/
noncomputable def zsum (ρ : ℝ) (N : ℕ) : Matrix (Fin d) (Fin d) ℝ :=
  ∑ k ∈ Finset.range N, (ρ ^ k)⁻¹ • ysum F T k

theorem Lam_zsum {ρ : ℝ} (hρ : ρ ≠ 0) (N : ℕ) :
    Lam F T (zsum F T ρ N) = ρ • (zsum F T ρ N + (ρ ^ N)⁻¹ • ysum F T N - ysum F T 0) := by
  induction N with
  | zero =>
    simp only [zsum, Finset.range_zero, Finset.sum_empty, pow_zero, inv_one, one_smul, zero_add,
      sub_self, smul_zero]
    simp [Lam]
  | succ N ih =>
    have hz : zsum F T ρ (N + 1) = zsum F T ρ N + (ρ ^ N)⁻¹ • ysum F T N := by
      simp only [zsum, Finset.sum_range_succ]
    rw [hz, Lam_add, Lam_smul, ih, Lam_ysum]
    ext i j
    simp only [Matrix.add_apply, Matrix.sub_apply, Matrix.smul_apply, smul_eq_mul]
    rw [pow_succ]
    field_simp
    ring

end Perron


section PerronLimit

variable {d : ℕ} {F T : Matrix (Fin d) (Fin d) ℝ}

theorem tendsto_quad {M : ℕ → Matrix (Fin d) (Fin d) ℝ} {V : Matrix (Fin d) (Fin d) ℝ}
    (h : ∀ i j, Tendsto (fun n => M n i j) atTop (𝓝 (V i j))) (x : Fin d → ℝ) :
    Tendsto (fun n => x ⬝ᵥ (M n *ᵥ x)) atTop (𝓝 (x ⬝ᵥ (V *ᵥ x))) := by
  simp only [dotProduct, mulVec]
  refine tendsto_finsetSum _ fun i _ => Tendsto.const_mul _ (tendsto_finsetSum _ fun j _ => ?_)
  exact (h i j).mul_const _

theorem tendsto_Lam {M : ℕ → Matrix (Fin d) (Fin d) ℝ} {V : Matrix (Fin d) (Fin d) ℝ}
    (h : ∀ i j, Tendsto (fun n => M n i j) atTop (𝓝 (V i j))) (i j : Fin d) :
    Tendsto (fun n => Lam F T (M n) i j) atTop (𝓝 (Lam F T V i j)) := by
  simp only [Lam_apply]
  refine Tendsto.add (tendsto_finsetSum _ fun l _ => Tendsto.mul_const _
    (tendsto_finsetSum _ fun k _ => Tendsto.const_mul _ (h k l)))
    (tendsto_finsetSum _ fun l _ => Tendsto.mul_const _
    (tendsto_finsetSum _ fun k _ => Tendsto.const_mul _ (h k l)))

/-- A positive semidefinite Perron eigenmatrix of `L` for the growth
rate `rho`, from Cesàro averages of the level sums. -/
theorem exists_perron {ρ C : ℝ} (hρ : 1 ≤ ρ)
    (hlow : ∀ k, ρ ^ k ≤ wsum F T k) (hup : ∀ k, wsum F T k ≤ C * ρ ^ k) :
    ∃ V : Matrix (Fin d) (Fin d) ℝ, V.PosSemidef ∧ V.trace = 1 ∧ Lam F T V = ρ • V := by
  have hρ0 : 0 < ρ := lt_of_lt_of_le one_pos hρ
  set σ : ℕ → ℝ := fun N => ∑ k ∈ Finset.range N, wsum F T k / ρ ^ k with hσ
  have hσN : ∀ N : ℕ, (N : ℝ) ≤ σ N := by
    intro N
    have : ∑ _k ∈ Finset.range N, (1 : ℝ) ≤ σ N := by
      apply Finset.sum_le_sum; intro k _
      rw [le_div_iff₀ (by positivity), one_mul]; exact hlow k
    simpa using this
  have htr : ∀ N, (zsum F T ρ N).trace = σ N := by
    intro N
    simp only [zsum, trace_sum, trace_smul, trace_ysum, smul_eq_mul, hσ, div_eq_inv_mul]
  have hzabs : ∀ N i j, |zsum F T ρ N i j| ≤ σ N := by
    intro N i j
    simp only [zsum, Matrix.sum_apply, Matrix.smul_apply, smul_eq_mul]
    refine (Finset.abs_sum_le_sum_abs _ _).trans (Finset.sum_le_sum fun k _ => ?_)
    rw [abs_mul, abs_of_pos (by positivity), inv_mul_eq_div]
    exact div_le_div_of_nonneg_right (abs_ysum_le F T k i j) (by positivity)
  obtain ⟨VM, hVM⟩ : ∃ VM : ℕ → Matrix (Fin d) (Fin d) ℝ,
      ∀ N, VM N = (σ (N + 1))⁻¹ • zsum F T ρ (N + 1) := ⟨_, fun N => rfl⟩
  have hσpos : ∀ N, 0 < σ (N + 1) := fun N => lt_of_lt_of_le (by positivity) (hσN (N + 1))
  have hVabs : ∀ N i j, |VM N i j| ≤ 1 := by
    intro N i j
    rw [hVM N]
    simp only [Matrix.smul_apply, smul_eq_mul, abs_mul, abs_inv, abs_of_pos (hσpos N)]
    rw [inv_mul_le_iff₀ (hσpos N), mul_one]; exact hzabs _ i j
  have hmem : ∀ N, (fun i j => VM N i j : Fin d → Fin d → ℝ) ∈ Metric.closedBall (0 : Fin d → Fin d → ℝ) 1 := by
    intro N
    rw [mem_closedBall_zero_iff, pi_norm_le_iff_of_nonneg zero_le_one]
    intro i
    rw [pi_norm_le_iff_of_nonneg zero_le_one]
    intro j
    rw [Real.norm_eq_abs]; exact hVabs N i j
  obtain ⟨V, -, φ, hφ, hlim⟩ := tendsto_subseq_of_bounded Metric.isBounded_closedBall hmem
  have hent : ∀ i j, Tendsto (fun n => VM (φ n) i j) atTop (𝓝 (V i j)) := by
    intro i j
    have h1 := (tendsto_pi_nhds.mp hlim) i
    exact (tendsto_pi_nhds.mp h1) j
  set W : Matrix (Fin d) (Fin d) ℝ := Matrix.of V with hW
  have hentW : ∀ i j, Tendsto (fun n => VM (φ n) i j) atTop (𝓝 (W i j)) := hent
  refine ⟨W, ?_, ?_, ?_⟩
  · rw [posSemidef_iff_dotProduct_mulVec]
    refine ⟨?_, fun x => ?_⟩
    · rw [isHermitian_iff_isSymm]
      ext i j
      rw [transpose_apply]
      have h1 : Tendsto (fun n => VM (φ n) i j) atTop (𝓝 (W j i)) := by
        have : (fun n => VM (φ n) i j) = fun n => VM (φ n) j i := by
          funext n
          simp only [hVM, Matrix.smul_apply, smul_eq_mul, zsum, Matrix.sum_apply, ysum_symm F T _ i j]
        rw [this]; exact hentW j i
      exact tendsto_nhds_unique h1 (hentW i j)
    · have := tendsto_quad hentW x
      simp only [star_trivial]
      refine ge_of_tendsto' this fun n => ?_
      rw [hVM]
      simp only [smul_mulVec, dotProduct_smul, smul_eq_mul]
      apply mul_nonneg (inv_nonneg.mpr (hσpos _).le)
      simp only [zsum, Matrix.sum_mulVec, dotProduct_sum, smul_mulVec, dotProduct_smul, smul_eq_mul]
      exact Finset.sum_nonneg fun k _ => mul_nonneg (by positivity) (quad_ysum_nonneg F T k x)
  · have h1 : Tendsto (fun n => ∑ i, VM (φ n) i i) atTop (𝓝 (∑ i, W i i)) :=
      tendsto_finsetSum _ fun i _ => hentW i i
    have h2 : (fun n => ∑ i, VM (φ n) i i) = fun _ => (1 : ℝ) := by
      funext n
      have : ∑ i, VM (φ n) i i = (VM (φ n)).trace := rfl
      rw [this, hVM]
      simp only [trace_smul, htr, smul_eq_mul]
      exact inv_mul_cancel₀ (hσpos _).ne'
    rw [h2] at h1
    exact (tendsto_nhds_unique h1 tendsto_const_nhds).symm.symm
  · ext i j
    have hL := tendsto_Lam (F := F) (T := T) hentW i j
    -- the defect tends to zero
    have hdef : ∀ N, |Lam F T (VM N) i j - ρ * VM N i j| ≤ 2 * C * ρ / (N + 1) := by
      intro N
      have hz := Lam_zsum F T hρ0.ne' (N + 1)
      have : Lam F T (VM N) i j - ρ * VM N i j =
          (σ (N + 1))⁻¹ * (ρ * ((ρ ^ (N + 1))⁻¹ * ysum F T (N + 1) i j - ysum F T 0 i j)) := by
        rw [hVM N, Lam_smul, hz]
        simp only [Matrix.smul_apply, Matrix.add_apply, Matrix.sub_apply, smul_eq_mul]
        ring
      rw [this, abs_mul, abs_inv, abs_of_pos (hσpos N), inv_mul_le_iff₀ (hσpos N)]
      have hY1 := abs_ysum_le F T (N + 1) i j
      have hY0 := abs_ysum_le F T 0 i j
      have hu1 := hup (N + 1)
      have hu0 := hup 0
      simp only [pow_zero, mul_one] at hu0
      have hρN : 0 < ρ ^ (N + 1) := by positivity
      have hq : |(ρ ^ (N + 1))⁻¹ * ysum F T (N + 1) i j| ≤ C := by
        rw [abs_mul, abs_inv, abs_of_pos hρN, inv_mul_le_iff₀ hρN]; linarith
      have hC : 0 ≤ C := by have := abs_nonneg (ysum F T 0 i j); linarith
      calc |ρ * ((ρ ^ (N + 1))⁻¹ * ysum F T (N + 1) i j - ysum F T 0 i j)|
          ≤ ρ * (C + C) := by
            rw [abs_mul, abs_of_pos hρ0]
            apply mul_le_mul_of_nonneg_left _ hρ0.le
            exact (abs_sub _ _).trans (add_le_add hq (hY0.trans hu0))
        _ ≤ σ (N + 1) * (2 * C * ρ / (N + 1)) := by
            have h1 : ((N : ℝ) + 1) ≤ σ (N + 1) := by have := hσN (N + 1); push_cast at this; exact this
            rw [mul_div_assoc', le_div_iff₀ (by positivity)]
            nlinarith [mul_nonneg hC hρ0.le]
    have hzero : Tendsto (fun n => Lam F T (VM (φ n)) i j - ρ * VM (φ n) i j) atTop (𝓝 0) := by
      have hC2 : 0 ≤ 2 * C * ρ := by
        have h0 := (abs_nonneg _).trans (hdef 0)
        simpa using h0
      rw [tendsto_zero_iff_abs_tendsto_zero]
      have hb : Tendsto (fun n : ℕ => 2 * C * ρ * (1 / ((n : ℝ) + 1))) atTop (𝓝 0) := by
        simpa using (tendsto_one_div_add_atTop_nhds_zero_nat).const_mul (2 * C * ρ)
      refine squeeze_zero (fun n => abs_nonneg _) (fun n => (hdef (φ n)).trans ?_) hb
      have hn : (n : ℝ) + 1 ≤ (φ n : ℝ) + 1 := by
        have := hφ.id_le n; simp only [id] at this
        exact_mod_cast Nat.add_le_add_right this 1
      rw [mul_one_div]
      exact div_le_div_of_nonneg_left hC2 (by positivity) hn
    have hlim2 := hL.sub ((hentW i j).const_mul ρ)
    have := tendsto_nhds_unique hlim2 hzero
    rw [Matrix.smul_apply, smul_eq_mul]
    linarith

end PerronLimit

end Collatz.L5337

namespace Collatz.L5337

open Matrix Collatz.L5334 Filter Topology

/-! ## The zero odd digit -/

section Zero

variable {d : ℕ} {F T : Matrix (Fin d) (Fin d) ℝ} {α : Fin d → ℝ} {H : Matrix (Fin d) (Fin d) ℝ}

theorem amat_of_T_zero (hT : T = 0) :
    ∀ n, 1 ≤ n → amat F T n = 0 ∨ ∃ k, n = 2 ^ k ∧ amat F T n = F ^ k := by
  intro n
  induction n using Nat.strong_induction_on with
  | _ n ih =>
    intro hn
    rcases Nat.even_or_odd' n with ⟨m, rfl | rfl⟩
    · have hm : m ≠ 0 := by omega
      rw [amat_double F T hm]
      rcases ih m (by omega) (by omega) with h | ⟨k, hk, hk'⟩
      · left; rw [h, zero_mul]
      · right; exact ⟨k + 1, by rw [hk, pow_succ]; ring, by rw [hk', pow_succ]⟩
    · rcases Nat.eq_zero_or_pos m with rfl | hm
      · right; exact ⟨0, rfl, by simp [amat_one]⟩
      · left; rw [amat_double_add_one F T hm.ne', hT, mul_zero]

theorem quadValue_eq (n : ℕ) :
    quadValue F T α H n = (α ᵥ* amat F T n) ⬝ᵥ (H *ᵥ (α ᵥ* amat F T n)) := rfl

theorem bounded_of_T_zero (hH : H.PosDef) (hW : IsWeak (quadValue F T α H)) (hT : T = 0) :
    BoundedAbove (quadValue F T α H) := by
  obtain ⟨c, hc, hcx⟩ := posDef_lower hH
  have hW0 : ∀ n, 0 ≤ quadValue F T α H n := fun n =>
    le_trans (mul_nonneg hc.le (nsq_nonneg _)) (hcx _)
  -- weakness at `5 → 8`
  have h58 : quadValue F T α H 8 ≤ quadValue F T α H 5 := by
    have := hW 5 (by norm_num)
    rwa [show collatzT 5 = 8 by decide] at this
  have h5 : amat F T 5 = 0 := by
    rw [show 5 = 2 * 2 + 1 by rfl, amat_double_add_one F T (by norm_num), hT, mul_zero]
  have h8 : amat F T 8 = F ^ 3 := by
    rw [show 8 = 2 * 4 by rfl, amat_double F T (by norm_num), show 4 = 2 * 2 by rfl,
      amat_double F T (by norm_num), amat_two]
    simp [pow_succ]
  have hF3 : α ᵥ* F ^ 3 = 0 := by
    have h1 : quadValue F T α H 5 = 0 := by rw [quadValue_eq, h5]; simp
    have h2 := hcx (α ᵥ* F ^ 3)
    rw [← h8, ← quadValue_eq] at h2
    have h3 : nsq (α ᵥ* F ^ 3) ≤ 0 := by
      have := h58.trans h1.le
      rw [h8] at h2
      nlinarith
    exact dotProduct_self_eq_zero.mp (le_antisymm h3 (nsq_nonneg _))
  refine ⟨quadValue F T α H 1 + quadValue F T α H 2 + quadValue F T α H 4, fun n hn => ?_⟩
  have h1 := hW0 1
  have h2 := hW0 2
  have h4 := hW0 4
  rcases amat_of_T_zero hT n hn with h | ⟨k, rfl, hk⟩
  · rw [quadValue_eq, h]; simp; linarith
  · rcases lt_or_ge k 3 with hk3 | hk3
    · interval_cases k <;> simp <;> linarith
    · rw [quadValue_eq, hk, show k = 3 + (k - 3) by omega, pow_add, ← vecMul_vecMul, hF3, zero_vecMul]
      simp; linarith

end Zero

/-! ## The growth of the dyadic and ternary scales -/

theorem growth_contra {ρ D₀ : ℝ} (hρ : 2 < ρ)
    (hD : ∀ K : ℕ, 1 ≤ K → ρ ^ Nat.log 2 (3 ^ K) ≤ D₀ * (3 * ρ / 2) ^ K) : False := by
  have hρ0 : 0 < ρ := by linarith
  have hD0 : 0 < D₀ := by
    have h := hD 1 le_rfl
    have : 0 < ρ ^ Nat.log 2 (3 ^ 1) := by positivity
    have h3 : 0 < (3 * ρ / 2) ^ 1 := by positivity
    by_contra hc; push Not at hc
    nlinarith
  set a := Real.log ρ
  set b := Real.log 2
  set c := Real.log 3
  have hb : 0 < b := Real.log_pos (by norm_num)
  have hab : b < a := Real.log_lt_log (by norm_num) hρ
  have hbc : b < c := Real.log_lt_log (by norm_num) (by norm_num)
  obtain ⟨K₀, hK₀⟩ := exists_nat_gt (b * (Real.log D₀ + a) / ((c - b) * (a - b)))
  set K := K₀ + 1
  have hK := hD K (by omega)
  set P := Nat.log 2 (3 ^ K)
  have h1 : (P : ℝ) * a ≤ Real.log D₀ + K * (c + a - b) := by
    have := Real.log_le_log (by positivity) hK
    rw [Real.log_mul hD0.ne' (by positivity), Real.log_pow, Real.log_pow,
      Real.log_div (by positivity) (by norm_num), Real.log_mul (by norm_num) hρ0.ne'] at this
    linarith
  have h2 : (K : ℝ) * c < (P + 1) * b := by
    have h := Nat.lt_pow_succ_log_self (by norm_num : 1 < 2) (3 ^ K)
    have h' : ((3 : ℕ) ^ K : ℝ) < (2 : ℕ) ^ (P + 1) := by exact_mod_cast h
    have := Real.log_lt_log (by positivity) h'
    rw [Real.log_pow, Real.log_pow] at this
    push_cast at this
    linarith
  have h3 : (K : ℝ) * c * a < (P + 1) * b * a := mul_lt_mul_of_pos_right h2 (by linarith)
  have h4 : (P : ℝ) * a * b ≤ (Real.log D₀ + K * (c + a - b)) * b := mul_le_mul_of_nonneg_right h1 hb.le
  have h5 : (K : ℝ) * ((c - b) * (a - b)) < b * (Real.log D₀ + a) := by nlinarith
  have hcb : 0 < (c - b) * (a - b) := mul_pos (by linarith) (by linarith)
  have h6 : b * (Real.log D₀ + a) / ((c - b) * (a - b)) < K := by
    have : (K₀ : ℝ) < K := by push_cast [K]; linarith
    linarith
  rw [div_lt_iff₀ hcb] at h6
  linarith

/-! ## Reindexing residue progressions -/

theorem sum_progression (lo Q n : ℕ) (hQ : 0 < Q) (f : ℕ → ℝ) :
    ∑ q ∈ Finset.range n, f (lo + Q * q) =
      ∑ m ∈ Finset.Ico lo (lo + Q * n), if m % Q = lo % Q then f m else 0 := by
  rw [← Finset.sum_filter]
  have himg : (Finset.Ico lo (lo + Q * n)).filter (fun m => m % Q = lo % Q) =
      (Finset.range n).image (fun q => lo + Q * q) := by
    ext m
    simp only [Finset.mem_filter, Finset.mem_Ico, Finset.mem_image, Finset.mem_range]
    constructor
    · rintro ⟨⟨h1, h2⟩, h3⟩
      have hdvd : Q ∣ m - lo := by
        apply Nat.dvd_of_mod_eq_zero
        exact Nat.sub_mod_eq_zero_of_mod_eq h3
      obtain ⟨q, hq⟩ := hdvd
      refine ⟨q, ?_, by omega⟩
      by_contra hqn; push Not at hqn
      have : Q * n ≤ Q * q := Nat.mul_le_mul_left Q hqn
      omega
    · rintro ⟨q, hq, rfl⟩
      refine ⟨⟨by omega, ?_⟩, by rw [Nat.add_mul_mod_self_left]⟩
      have : Q * q < Q * n := Nat.mul_lt_mul_of_pos_left hq hQ
      omega
  rw [himg, Finset.sum_image]
  intro q₁ _ q₂ _ h
  have : Q * q₁ = Q * q₂ := by simpa using h
  exact Nat.eq_of_mul_eq_mul_left hQ this

theorem sum_Ico_shift (u a b n : ℕ) (hb : b ≤ n) (f : ℕ → ℝ) :
    ∑ m ∈ Finset.Ico (u + a) (u + b), f m =
      ∑ k ∈ Finset.range n, (if a ≤ k ∧ k < b then (1 : ℝ) else 0) * f (u + k) := by
  simp only [ite_mul, one_mul, zero_mul]
  rw [← Finset.sum_filter]
  have : (Finset.range n).filter (fun k => a ≤ k ∧ k < b) = Finset.Ico a b := by
    ext k; simp only [Finset.mem_filter, Finset.mem_range, Finset.mem_Ico]; omega
  rw [this, show u + a = a + u by ring, show u + b = b + u by ring, ← Finset.sum_Ico_add']
  apply Finset.sum_congr rfl; intro k _; rw [add_comm]

end Collatz.L5337

namespace Collatz.L5337

open Matrix Collatz.L5334 Filter Topology

/-! ## Mass bookkeeping at two consecutive levels -/

section Mass

variable (μ : ℕ → ℕ → ℝ)

/-- The selected cells carry at least their share of the mass. -/
theorem ap_lower {L a b c v Q : ℕ} {ε : ℝ}
    (h : |∑ k ∈ Finset.range (2 ^ L), (if a ≤ k ∧ k < b then (1 : ℝ) else 0) * resW Q c (k + v) *
      μ L k| ≤ ε) :
    (1 / (Q : ℝ)) * ∑ k ∈ Finset.range (2 ^ L), (if a ≤ k ∧ k < b then (1 : ℝ) else 0) * μ L k - ε ≤
      ∑ k ∈ Finset.range (2 ^ L), (if a ≤ k ∧ k < b then (1 : ℝ) else 0) *
        (if (v + k) % Q = c then μ L k else 0) := by
  have heq : ∑ k ∈ Finset.range (2 ^ L), (if a ≤ k ∧ k < b then (1 : ℝ) else 0) *
        (if (v + k) % Q = c then μ L k else 0) =
      ∑ k ∈ Finset.range (2 ^ L), (if a ≤ k ∧ k < b then (1 : ℝ) else 0) * resW Q c (k + v) * μ L k +
      (1 / (Q : ℝ)) * ∑ k ∈ Finset.range (2 ^ L), (if a ≤ k ∧ k < b then (1 : ℝ) else 0) * μ L k := by
    rw [Finset.mul_sum, ← Finset.sum_add_distrib]
    apply Finset.sum_congr rfl; intro k _
    unfold resW
    rw [add_comm k v]
    split_ifs <;> ring
  rw [heq]
  have := (abs_le.mp h).1
  linarith

theorem mass_lower (hcons : ∀ L i, μ L i = μ (L + 1) (2 * i) + μ (L + 1) (2 * i + 1))
    (hnn : ∀ L i, 0 ≤ μ L i) {C : ℝ} (hbd : ∀ L i, i < 2 ^ L → μ L i ≤ C * (2⁻¹ : ℝ) ^ L)
    (L a₁ b₂ Q : ℕ) (hab : a₁ ≤ (b₂ - 1) / 2 + Q) :
    μ 0 0 - Q * (C * (2⁻¹ : ℝ) ^ L) ≤
      ∑ k ∈ Finset.range (2 ^ L), (if a₁ ≤ k ∧ k < 2 ^ L then (1 : ℝ) else 0) * μ L k +
      ∑ k ∈ Finset.range (2 ^ (L + 1)), (if 0 ≤ k ∧ k < b₂ then (1 : ℝ) else 0) * μ (L + 1) k := by
  have hC : 0 ≤ C * (2⁻¹ : ℝ) ^ L := le_trans (hnn L 0) (hbd L 0 (by positivity))
  -- the second level, paired into the first
  have h2 : ∑ k ∈ Finset.range (2 ^ L), (if 2 * k + 1 < b₂ then (1 : ℝ) else 0) * μ L k ≤
      ∑ k ∈ Finset.range (2 ^ (L + 1)), (if 0 ≤ k ∧ k < b₂ then (1 : ℝ) else 0) * μ (L + 1) k := by
    rw [pow_succ, mul_comm, sum_range_two_mul]
    apply Finset.sum_le_sum; intro k _
    rw [hcons L k]
    have h0 := hnn (L + 1) (2 * k)
    have h1 := hnn (L + 1) (2 * k + 1)
    by_cases hk : 2 * k + 1 < b₂
    · have hk' : 0 ≤ 2 * k ∧ 2 * k < b₂ := ⟨Nat.zero_le _, by omega⟩
      have hk'' : 0 ≤ 2 * k + 1 ∧ 2 * k + 1 < b₂ := ⟨Nat.zero_le _, hk⟩
      simp only [hk, hk', hk'', and_self, ↓reduceIte]; linarith
    · simp only [hk, ↓reduceIte, zero_mul]
      split_ifs <;> linarith
  -- the bad cells between the two levels
  have hbad : ∑ k ∈ Finset.range (2 ^ L), (if (b₂ - 1) / 2 ≤ k ∧ k < a₁ then (1 : ℝ) else 0) * μ L k ≤
      Q * (C * (2⁻¹ : ℝ) ^ L) := by
    calc _ ≤ ∑ k ∈ Finset.range (2 ^ L), (if (b₂ - 1) / 2 ≤ k ∧ k < a₁ then (1 : ℝ) else 0) *
          (C * (2⁻¹ : ℝ) ^ L) := by
          apply Finset.sum_le_sum; intro k hk
          apply mul_le_mul_of_nonneg_left (hbd L k (Finset.mem_range.mp hk))
          split_ifs <;> norm_num
      _ = (((Finset.range (2 ^ L)).filter fun k => (b₂ - 1) / 2 ≤ k ∧ k < a₁).card : ℝ) *
          (C * (2⁻¹ : ℝ) ^ L) := by
          rw [← Finset.sum_mul, Finset.sum_boole]
      _ ≤ Q * (C * (2⁻¹ : ℝ) ^ L) := by
          apply mul_le_mul_of_nonneg_right _ hC
          have hsub : (Finset.range (2 ^ L)).filter (fun k => (b₂ - 1) / 2 ≤ k ∧ k < a₁) ⊆
              Finset.Ico ((b₂ - 1) / 2) a₁ := by
            intro k hk
            simp only [Finset.mem_filter, Finset.mem_Ico] at hk ⊢
            exact hk.2
          have := Finset.card_le_card hsub
          rw [Nat.card_Ico] at this
          exact_mod_cast this.trans (by omega)
  have hpt : ∀ k, μ L k - (if (b₂ - 1) / 2 ≤ k ∧ k < a₁ then (1 : ℝ) else 0) * μ L k ≤
      (if a₁ ≤ k ∧ k < 2 ^ L then (1 : ℝ) else 0) * μ L k +
        (if 2 * k + 1 < b₂ then (1 : ℝ) else 0) * μ L k ∨ 2 ^ L ≤ k := by
    intro k
    by_cases hkL : k < 2 ^ L
    · left
      have := hnn L k
      by_cases h1 : a₁ ≤ k
      · simp only [h1, hkL, and_self, ↓reduceIte]
        split_ifs <;> linarith
      · by_cases h2 : 2 * k + 1 < b₂
        · simp only [h2, ↓reduceIte]
          split_ifs <;> linarith
        · have h3 : (b₂ - 1) / 2 ≤ k ∧ k < a₁ := ⟨by omega, by omega⟩
          simp only [h3, and_self, ↓reduceIte]
          split_ifs <;> linarith
    · right; omega
  have hsum : ∑ k ∈ Finset.range (2 ^ L), μ L k -
      ∑ k ∈ Finset.range (2 ^ L), (if (b₂ - 1) / 2 ≤ k ∧ k < a₁ then (1 : ℝ) else 0) * μ L k ≤
      ∑ k ∈ Finset.range (2 ^ L), (if a₁ ≤ k ∧ k < 2 ^ L then (1 : ℝ) else 0) * μ L k +
      ∑ k ∈ Finset.range (2 ^ L), (if 2 * k + 1 < b₂ then (1 : ℝ) else 0) * μ L k := by
    rw [← Finset.sum_sub_distrib, ← Finset.sum_add_distrib]
    apply Finset.sum_le_sum; intro k hk
    rcases hpt k with h | h
    · exact h
    · exact absurd (Finset.mem_range.mp hk) (by omega)
  rw [total_mass μ hcons] at hsum
  linarith

end Mass

end Collatz.L5337

namespace Collatz.L5337

open Matrix Collatz.L5334 Filter Topology

/-! ## Excluding `rho > 2` -/

section Main

variable {d : ℕ} {F T : Matrix (Fin d) (Fin d) ℝ} {α : Fin d → ℝ} {H : Matrix (Fin d) (Fin d) ℝ}

/-- The arithmetic of the two progressions `2^K(q+1) - 1` and
`3^K(q+1) - 1` at the levels `N + P` and `N + P + 1`. -/
theorem level_facts {N P Q : ℕ} (hP1 : 2 ^ P ≤ Q) (hP2 : Q < 2 ^ (P + 1)) (hN : P + 1 ≤ N) :
    2 ^ (N + P) ≤ Q * (2 ^ N + 1) - 1 ∧ Q * (2 ^ N + 1) - 1 ≤ 2 ^ (N + P + 1) ∧
      2 ^ (N + P + 1) ≤ Q * (2 ^ N + 1) - 1 + Q * 2 ^ N ∧
      Q * (2 ^ N + 1) - 1 + Q * 2 ^ N ≤ 2 ^ (N + P + 1 + 1) - 1 + 1 ∧
      Q * (2 ^ N + 1) - 1 - 2 ^ (N + P) ≤
        (Q * (2 ^ N + 1) - 1 + Q * 2 ^ N - 2 ^ (N + P + 1) - 1) / 2 + Q := by
  have hQ1 : 1 ≤ Q := le_trans Nat.one_le_two_pow hP1
  have hQN : Q ≤ 2 ^ N := by
    have : 2 ^ (P + 1) ≤ 2 ^ N := Nat.pow_le_pow_right (by norm_num) hN
    omega
  have hY : 2 ^ (N + P) = 2 ^ N * 2 ^ P := pow_add _ _ _
  have hY1 : 2 ^ (N + P + 1) = 2 * (2 ^ N * 2 ^ P) := by rw [pow_succ, hY]; ring
  have hY2 : 2 ^ (N + P + 1 + 1) = 4 * (2 ^ N * 2 ^ P) := by rw [pow_succ, hY1]; ring
  have hX1 : 2 ^ N * 2 ^ P ≤ Q * 2 ^ N := by rw [mul_comm]; exact Nat.mul_le_mul_right _ hP1
  have hX2 : Q * 2 ^ N + 2 ^ N ≤ 2 * (2 ^ N * 2 ^ P) := by
    have : (Q + 1) * 2 ^ N ≤ 2 ^ (P + 1) * 2 ^ N := Nat.mul_le_mul_right _ hP2
    rw [pow_succ] at this; nlinarith
  have hlo : Q * (2 ^ N + 1) = Q * 2 ^ N + Q := by ring
  rw [hY, hY1, hY2, hlo]
  omega

theorem no_growth (hW : IsWeak (quadValue F T α H)) (hα : α ≠ 0) (hH : H.PosDef)
    (hI : RowIrred F T) (hρ : 2 < rho F T) {CU : ℝ}
    (hU : ∀ w, fro2 (wordMatrix F T w) ≤ CU * (rho F T / 2) ^ w.length) : False := by
  set ρ := rho F T with hρdef
  have hρ0 : 0 < ρ := by linarith
  have hρ1 : 1 ≤ ρ := by linarith
  have hd : 0 < d := by
    rcases Nat.eq_zero_or_pos d with h | h
    · subst h; exact absurd (Subsingleton.elim α 0) hα
    · exact h
  have hamatU : ∀ k i, i < 2 ^ k → fro2 (amat F T (2 ^ k + i)) ≤ CU * (ρ / 2) ^ k := by
    intro k i hi
    have := hU (binTail (2 ^ k + i))
    rwa [binTail_length_pow_add hi] at this
  have hlow : ∀ k, ρ ^ k ≤ wsum F T k := by
    intro k
    rcases Nat.eq_zero_or_pos k with rfl | hk
    · simp only [pow_zero, wsum, Finset.range_one, Finset.sum_singleton, add_zero, amat_one, fro2_one]
      exact_mod_cast hd
    · exact rho_pow_le_wsum F T hk
  have hup : ∀ k, wsum F T k ≤ CU * ρ ^ k := by
    intro k
    unfold wsum
    calc _ ≤ ∑ _i ∈ Finset.range (2 ^ k), CU * (ρ / 2) ^ k :=
          Finset.sum_le_sum fun i hi => hamatU k i (Finset.mem_range.mp hi)
      _ = CU * ρ ^ k := by
          rw [Finset.sum_const, Finset.card_range, nsmul_eq_mul, div_pow]; push_cast
          field_simp
  obtain ⟨V, hVpsd, hVtr, hVeig⟩ := exists_perron (F := F) (T := T) (C := CU) hρ1 hlow hup
  have hVq : ∀ x, 0 ≤ x ⬝ᵥ (V *ᵥ x) := fun x => by simpa using hVpsd.dotProduct_mulVec_nonneg x
  have hVz : ∀ x, x ⬝ᵥ (V *ᵥ x) = 0 → V *ᵥ x = 0 := fun x hx =>
    hVpsd.dotProduct_mulVec_zero_iff.mp (by simpa using hx)
  have hαV : 0 < α ⬝ᵥ (V *ᵥ α) := by
    let K : Submodule ℝ (Fin d → ℝ) := LinearMap.ker (mulVecLin V)
    have hinv : ∀ (M : Matrix (Fin d) (Fin d) ℝ), (M = F ∨ M = T) → ∀ z ∈ K, z ᵥ* M ∈ K := by
      intro M hM z hz
      have hz' : V *ᵥ z = 0 := hz
      have hq := quad_Lam F T V z
      rw [hVeig, smul_mulVec, dotProduct_smul, hz', dotProduct_zero, smul_zero] at hq
      have hF := hVq (z ᵥ* F)
      have hT := hVq (z ᵥ* T)
      show V *ᵥ (z ᵥ* M) = 0
      rcases hM with rfl | rfl
      · exact hVz _ (by linarith)
      · exact hVz _ (by linarith)
    rcases hI K (hinv F (Or.inl rfl)) (hinv T (Or.inr rfl)) with hb | ht
    · have hα' : V *ᵥ α ≠ 0 := by
        intro h0
        have : α ∈ K := h0
        rw [hb] at this
        exact hα ((Submodule.mem_bot ℝ).mp this)
      rcases (hVq α).lt_or_eq with h | h
      · exact h
      · exact absurd (hVz α h.symm) hα'
    · exfalso
      have hV0 : V = 0 := by
        ext i j
        have : Pi.single j 1 ∈ K := by rw [ht]; exact Submodule.mem_top
        have h0 := congrFun (show V *ᵥ Pi.single j (1 : ℝ) = 0 from this) i
        simpa [mulVec, dotProduct, Pi.single_apply] using h0
      rw [hV0, trace_zero] at hVtr
      exact zero_ne_one hVtr
  -- the cell masses
  set X : ℕ → ℝ := fun m => (α ᵥ* amat F T m) ⬝ᵥ (V *ᵥ (α ᵥ* amat F T m)) with hX
  set μ : ℕ → ℕ → ℝ := fun L i => X (2 ^ L + i) / ρ ^ L with hμ
  have hXnn : ∀ m, 0 ≤ X m := fun m => hVq _
  have hcons : ∀ L i, μ L i = μ (L + 1) (2 * i) + μ (L + 1) (2 * i + 1) := by
    intro L i
    have hne : 2 ^ L + i ≠ 0 := by positivity
    have e1 : 2 ^ (L + 1) + 2 * i = 2 * (2 ^ L + i) := by ring
    have e2 : 2 ^ (L + 1) + (2 * i + 1) = 2 * (2 ^ L + i) + 1 := by ring
    simp only [hμ, hX]
    rw [e1, e2, amat_double F T hne, amat_double_add_one F T hne, ← vecMul_vecMul, ← vecMul_vecMul]
    have hq := quad_Lam F T V (α ᵥ* amat F T (2 ^ L + i))
    rw [hVeig, smul_mulVec, dotProduct_smul, smul_eq_mul] at hq
    rw [← add_div, ← hq, pow_succ]
    field_simp
  have hμnn : ∀ L i, 0 ≤ μ L i := fun L i => div_nonneg (hXnn _) (by positivity)
  set cV := ∑ i, ∑ j, |V i j| with hcV
  have hcV0 : 0 ≤ cV := by positivity
  set Cμ := cV * nsq α * CU with hCμ
  have hμbd : ∀ L i, i < 2 ^ L → μ L i ≤ Cμ * (2⁻¹ : ℝ) ^ L := by
    intro L i hi
    have h1 := quad_le V (α ᵥ* amat F T (2 ^ L + i))
    have h2 := nsq_vecMul_le α (amat F T (2 ^ L + i))
    have h3 := hamatU L i hi
    have hX' : X (2 ^ L + i) ≤ cV * (nsq α * (CU * (ρ / 2) ^ L)) :=
      h1.trans (mul_le_mul_of_nonneg_left (h2.trans (mul_le_mul_of_nonneg_left h3 (nsq_nonneg α)))
        hcV0)
    simp only [hμ]
    rw [div_le_iff₀ (by positivity)]
    calc X (2 ^ L + i) ≤ cV * (nsq α * (CU * (ρ / 2) ^ L)) := hX'
      _ = Cμ * (2⁻¹ : ℝ) ^ L * ρ ^ L := by
        rw [hCμ, div_pow, inv_pow]; field_simp
  have hμ00 : μ 0 0 = α ⬝ᵥ (V *ᵥ α) := by
    simp only [hμ, hX, pow_zero, add_zero, amat_one, vecMul_one, div_one]
  -- constants independent of the depth `K`
  obtain ⟨cHl, hcHl, hcHlx⟩ := posDef_lower hH
  set cH := ∑ i, ∑ j, |H i j| with hcH
  have hcH0 : 0 ≤ cH := by positivity
  set cV1 := cV + 1 with hcV1
  have hcV10 : 0 < cV1 := by positivity
  set m₀ := α ⬝ᵥ (V *ᵥ α) with hm₀
  set D₀ := 2 * cV1 * (cH * nsq α * CU * CU) / (cHl * m₀) with hD₀
  -- `W ≥ (cHl / cV1) X`
  have hWX : ∀ m, cHl / cV1 * X m ≤ quadValue F T α H m := by
    intro m
    have h1 := hcHlx (α ᵥ* amat F T m)
    have h2 := quad_le V (α ᵥ* amat F T m)
    have h3 : X m ≤ cV1 * nsq (α ᵥ* amat F T m) := by
      have := nsq_nonneg (α ᵥ* amat F T m); simp only [hX]; nlinarith
    calc cHl / cV1 * X m ≤ cHl / cV1 * (cV1 * nsq (α ᵥ* amat F T m)) :=
          mul_le_mul_of_nonneg_left h3 (by positivity)
      _ = cHl * nsq (α ᵥ* amat F T m) := by field_simp
      _ ≤ _ := h1
  apply growth_contra hρ (D₀ := D₀)
  intro K hK
  set Q := 3 ^ K with hQ
  set P := Nat.log 2 Q with hP
  have hQ0 : 0 < Q := by positivity
  have hP1 : 2 ^ P ≤ Q := Nat.pow_log_le_self 2 hQ0.ne'
  have hP2 : Q < 2 ^ (P + 1) := Nat.lt_pow_succ_log_self (by norm_num) Q
  have hQr : (0 : ℝ) < Q := by exact_mod_cast hQ0
  set ε' := m₀ / (8 * Q) with hε'
  obtain ⟨L₀, hL₀⟩ := ap_equidist μ hcons hμnn hμbd hQ0 (ε := ε') (by positivity)
  -- the depth of the window
  have hCμ0 : 0 ≤ Cμ := le_trans (hμnn 0 0) ((hμbd 0 0 (by norm_num)).trans (by simp))
  obtain ⟨n₀, hn₀⟩ := exists_pow_lt_of_lt_one (show 0 < m₀ / (4 * Q * (Cμ + 1)) by positivity)
    (show (2⁻¹ : ℝ) < 1 by norm_num)
  set N := n₀ + P + 1 + L₀ with hN
  set L := N + P with hL
  have hNP : P + 1 ≤ N := by omega
  have hsmall : Q * (Cμ * (2⁻¹ : ℝ) ^ L) ≤ m₀ / 4 := by
    have h1 : (2⁻¹ : ℝ) ^ L ≤ (2⁻¹ : ℝ) ^ n₀ := pow_le_pow_of_le_one (by norm_num) (by norm_num) (by omega)
    rw [lt_div_iff₀ (by positivity)] at hn₀
    have h2 : 0 ≤ (2⁻¹ : ℝ) ^ L := by positivity
    have h3 : (Q : ℝ) * (Cμ * (2⁻¹ : ℝ) ^ L) ≤ Q * ((Cμ + 1) * (2⁻¹ : ℝ) ^ n₀) := by
      apply mul_le_mul_of_nonneg_left _ hQr.le
      exact mul_le_mul (by linarith) h1 h2 (by linarith)
    nlinarith
  obtain ⟨f1, f2, f3, f4, f5⟩ := level_facts hP1 hP2 hNP
  rw [← hL] at f1 f2 f3 f4 f5
  set lo := Q * (2 ^ N + 1) - 1 with hlo
  set hi := lo + Q * 2 ^ N with hhi
  have hcQ : lo % Q < Q := Nat.mod_lt _ hQ0
  have hL2 : 2 ^ (L + 1) = 2 ^ L + 2 ^ L := by ring
  have hL3 : 2 ^ (L + 1 + 1) = 2 * 2 ^ (L + 1) := by ring
  -- the target progression `3^K (q+1) - 1`
  set G : ℕ → ℝ := fun m => if m < 2 ^ (L + 1) then μ L (m - 2 ^ L) else μ (L + 1) (m - 2 ^ (L + 1))
    with hG
  have hXG : ∀ m, 2 ^ L ≤ m → m < 2 ^ (L + 1 + 1) → ρ ^ L * G m ≤ X m := by
    intro m hm1 hm2
    simp only [hG]
    split_ifs with h
    · simp only [hμ]
      rw [show 2 ^ L + (m - 2 ^ L) = m by omega]
      rw [mul_div_cancel₀ _ (by positivity)]
    · simp only [hμ]
      rw [show 2 ^ (L + 1) + (m - 2 ^ (L + 1)) = m by omega, pow_succ]
      have := hXnn m
      have hρL : 0 < ρ ^ L := by positivity
      calc ρ ^ L * (X m / (ρ ^ L * ρ)) = X m / ρ := by field_simp
        _ ≤ X m := div_le_self this hρ1
  have htarget : ρ ^ L * (m₀ / (2 * Q)) ≤
      ∑ q ∈ Finset.range (2 ^ N), X (lo + Q * q) := by
    have hpart1 : ∑ m ∈ Finset.Ico lo (2 ^ (L + 1)), (if m % Q = lo % Q then G m else 0) =
        ∑ k ∈ Finset.range (2 ^ L), (if lo - 2 ^ L ≤ k ∧ k < 2 ^ L then (1 : ℝ) else 0) *
          (if (2 ^ L + k) % Q = lo % Q then μ L k else 0) := by
      have := sum_Ico_shift (2 ^ L) (lo - 2 ^ L) (2 ^ L) (2 ^ L) le_rfl
        (fun m => if m % Q = lo % Q then G m else 0)
      rw [show 2 ^ L + (lo - 2 ^ L) = lo by omega, ← hL2] at this
      rw [this]
      apply Finset.sum_congr rfl; intro k _
      by_cases hkk : lo - 2 ^ L ≤ k ∧ k < 2 ^ L
      · have h1 : 2 ^ L + k < 2 ^ (L + 1) := by omega
        simp only [hkk, and_self, ↓reduceIte, one_mul, hG, h1, show 2 ^ L + k - 2 ^ L = k by omega]
      · simp only [hkk, ↓reduceIte, zero_mul]
    have hpart2 : ∑ m ∈ Finset.Ico (2 ^ (L + 1)) hi, (if m % Q = lo % Q then G m else 0) =
        ∑ k ∈ Finset.range (2 ^ (L + 1)), (if 0 ≤ k ∧ k < hi - 2 ^ (L + 1) then (1 : ℝ) else 0) *
          (if (2 ^ (L + 1) + k) % Q = lo % Q then μ (L + 1) k else 0) := by
      have hb : hi - 2 ^ (L + 1) ≤ 2 ^ (L + 1) := by
        have h4 := f4; rw [hL3] at h4
        have h6 : 0 < 2 ^ (L + 1) := by positivity
        omega
      have := sum_Ico_shift (2 ^ (L + 1)) 0 (hi - 2 ^ (L + 1)) (2 ^ (L + 1)) hb
        (fun m => if m % Q = lo % Q then G m else 0)
      rw [add_zero, show 2 ^ (L + 1) + (hi - 2 ^ (L + 1)) = hi by omega] at this
      rw [this]
      apply Finset.sum_congr rfl; intro k _
      by_cases hkk : 0 ≤ k ∧ k < hi - 2 ^ (L + 1)
      · have h1 : ¬ (2 ^ (L + 1) + k < 2 ^ (L + 1)) := by omega
        simp only [hkk, and_self, ↓reduceIte, one_mul, hG, h1, show 2 ^ (L + 1) + k - 2 ^ (L + 1) = k by omega]
      · simp only [hkk, ↓reduceIte, zero_mul]
    have hsumG : ∑ q ∈ Finset.range (2 ^ N), G (lo + Q * q) =
        ∑ k ∈ Finset.range (2 ^ L), (if lo - 2 ^ L ≤ k ∧ k < 2 ^ L then (1 : ℝ) else 0) *
          (if (2 ^ L + k) % Q = lo % Q then μ L k else 0) +
        ∑ k ∈ Finset.range (2 ^ (L + 1)), (if 0 ≤ k ∧ k < hi - 2 ^ (L + 1) then (1 : ℝ) else 0) *
          (if (2 ^ (L + 1) + k) % Q = lo % Q then μ (L + 1) k else 0) := by
      rw [sum_progression lo Q (2 ^ N) hQ0, ← Finset.sum_Ico_consecutive _ f2 f3, hpart1, hpart2]
    have hGX : ∑ q ∈ Finset.range (2 ^ N), ρ ^ L * G (lo + Q * q) ≤
        ∑ q ∈ Finset.range (2 ^ N), X (lo + Q * q) := by
      apply Finset.sum_le_sum; intro q hq
      have hq' := Finset.mem_range.mp hq
      have hQq : Q * q < Q * 2 ^ N := Nat.mul_lt_mul_of_pos_left hq' hQ0
      have h4 := f4; rw [hL3] at h4
      have h6 : 0 < 2 ^ (L + 1) := by positivity
      apply hXG
      · omega
      · rw [hL3]; omega
    have hap1 := ap_lower μ (hL₀ L (by omega) (lo - 2 ^ L) (2 ^ L) (lo % Q) (2 ^ L) hcQ)
    have hap2 := ap_lower μ (hL₀ (L + 1) (by omega) 0 (hi - 2 ^ (L + 1)) (lo % Q) (2 ^ (L + 1)) hcQ)
    have hmass := mass_lower μ hcons hμnn hμbd L (lo - 2 ^ L) (hi - 2 ^ (L + 1)) Q f5
    rw [hμ00] at hmass
    have hG2 : m₀ / (2 * Q) ≤ ∑ q ∈ Finset.range (2 ^ N), G (lo + Q * q) := by
      rw [hsumG]
      have e1 : (1 / (Q : ℝ)) * (m₀ - Q * (Cμ * (2⁻¹ : ℝ) ^ L)) ≤ (1 / (Q : ℝ)) *
          (∑ k ∈ Finset.range (2 ^ L), (if lo - 2 ^ L ≤ k ∧ k < 2 ^ L then (1 : ℝ) else 0) * μ L k +
           ∑ k ∈ Finset.range (2 ^ (L + 1)),
             (if 0 ≤ k ∧ k < hi - 2 ^ (L + 1) then (1 : ℝ) else 0) * μ (L + 1) k) :=
        mul_le_mul_of_nonneg_left hmass (by positivity)
      have e2 : m₀ / (2 * Q) + 2 * ε' ≤ (1 / (Q : ℝ)) * (m₀ - Q * (Cμ * (2⁻¹ : ℝ) ^ L)) := by
        rw [hε']
        have : (1 / (Q : ℝ)) * (m₀ - Q * (Cμ * (2⁻¹ : ℝ) ^ L)) ≥ (1 / (Q : ℝ)) * (m₀ - m₀ / 4) :=
          mul_le_mul_of_nonneg_left (by linarith) (by positivity)
        have h' : (1 / (Q : ℝ)) * (m₀ - m₀ / 4) = m₀ / (2 * Q) + 2 * (m₀ / (8 * Q)) := by
          field_simp; ring
        linarith
      rw [mul_add] at e1
      linarith
    calc ρ ^ L * (m₀ / (2 * Q)) ≤ ρ ^ L * ∑ q ∈ Finset.range (2 ^ N), G (lo + Q * q) :=
          mul_le_mul_of_nonneg_left hG2 (by positivity)
      _ = ∑ q ∈ Finset.range (2 ^ N), ρ ^ L * G (lo + Q * q) := Finset.mul_sum _ _ _
      _ ≤ _ := hGX
  -- the source progression `2^K (q+1) - 1` and weakness
  have hsrc : ∑ q ∈ Finset.range (2 ^ N), quadValue F T α H (2 ^ K * (2 ^ N + q + 1) - 1) ≤
      cH * nsq α * (CU * (ρ / 2) ^ K) * (CU * ρ ^ N) := by
    have hM := hamatU K (2 ^ K - 1) (by have := Nat.one_le_two_pow (n := K); omega)
    have hterm : ∀ q, quadValue F T α H (2 ^ K * (2 ^ N + q + 1) - 1) ≤
        cH * nsq α * (CU * (ρ / 2) ^ K) * fro2 (amat F T (2 ^ N + q)) := by
      intro q
      have hne : 2 ^ N + q ≠ 0 := by positivity
      have he : 2 ^ K * (2 ^ N + q + 1) - 1 = 2 ^ K * (2 ^ N + q) + (2 ^ K - 1) := by
        have := Nat.one_le_two_pow (n := K)
        have : 2 ^ K * (2 ^ N + q + 1) = 2 ^ K * (2 ^ N + q) + 2 ^ K := by ring
        omega
      rw [he]
      refine (quadValue_le _).trans ?_
      rw [amat_concat F T hne K _ (by have := Nat.one_le_two_pow (n := K); omega)]
      have h1 := fro2_mul_le (amat F T (2 ^ N + q)) (amat F T (2 ^ K + (2 ^ K - 1)))
      have h2 := fro2_nonneg (amat F T (2 ^ N + q))
      have h3 : 0 ≤ cH * nsq α := mul_nonneg hcH0 (nsq_nonneg α)
      calc cH * nsq α * fro2 (amat F T (2 ^ N + q) * amat F T (2 ^ K + (2 ^ K - 1)))
          ≤ cH * nsq α * (fro2 (amat F T (2 ^ N + q)) * (CU * (ρ / 2) ^ K)) :=
            mul_le_mul_of_nonneg_left (h1.trans (mul_le_mul_of_nonneg_left hM h2)) h3
        _ = _ := by ring
    calc _ ≤ ∑ q ∈ Finset.range (2 ^ N), cH * nsq α * (CU * (ρ / 2) ^ K) * fro2 (amat F T (2 ^ N + q)) :=
          Finset.sum_le_sum fun q _ => hterm q
      _ = cH * nsq α * (CU * (ρ / 2) ^ K) * wsum F T N := by rw [← Finset.mul_sum]; rfl
      _ ≤ _ := by
          have : 0 ≤ cH * nsq α * (CU * (ρ / 2) ^ K) := by
            have h0 := fro2_nonneg (amat F T (2 ^ K + (2 ^ K - 1)))
            have := mul_nonneg hcH0 (nsq_nonneg α)
            exact mul_nonneg this (h0.trans hM)
          exact mul_le_mul_of_nonneg_left (hup N) this
  have hweak : ∀ q, quadValue F T α H (lo + Q * q) ≤ quadValue F T α H (2 ^ K * (2 ^ N + q + 1) - 1) := by
    intro q
    set x := 2 ^ K * (2 ^ N + q + 1) - 1 with hx
    have hw : 0 < 2 ^ N + q + 1 := by positivity
    have hx1 : x + 1 = 2 ^ K * (2 ^ N + q + 1) := by
      have : 1 ≤ 2 ^ K * (2 ^ N + q + 1) := Nat.one_le_iff_ne_zero.mpr (by positivity)
      omega
    have hph := (odd_phase hw hx1 K le_rfl).1
    rw [Nat.sub_self, pow_zero, mul_one] at hph
    have hQ3 : 3 ≤ Q := by
      calc 3 = 3 ^ 1 := by norm_num
        _ ≤ 3 ^ K := Nat.pow_le_pow_right (by norm_num) hK
    have hid : Q * (2 ^ N + q + 1) = Q * (2 ^ N + 1) + Q * q := by ring
    have hTx : collatzT^[K] x = lo + Q * q := by
      have : 1 ≤ Q * (2 ^ N + 1) := Nat.one_le_iff_ne_zero.mpr (by positivity)
      rw [← hQ] at hph
      omega
    have := weak_chain hW (x := x) (m := K) (by
      rw [hTx]
      have : 2 ^ L ≤ lo := f1
      have : 1 ≤ 2 ^ L := Nat.one_le_two_pow
      have : 3 * 2 ≤ Q * (2 ^ N + 1) := Nat.mul_le_mul hQ3 (by have := Nat.one_le_two_pow (n := N); omega)
      have h7 : lo = Q * (2 ^ N + 1) - 1 := hlo
      omega)
    rwa [hTx] at this
  -- comparison
  have hchain : cHl / cV1 * (ρ ^ L * (m₀ / (2 * Q))) ≤
      cH * nsq α * (CU * (ρ / 2) ^ K) * (CU * ρ ^ N) := by
    calc cHl / cV1 * (ρ ^ L * (m₀ / (2 * Q)))
        ≤ cHl / cV1 * ∑ q ∈ Finset.range (2 ^ N), X (lo + Q * q) :=
          mul_le_mul_of_nonneg_left htarget (by positivity)
      _ = ∑ q ∈ Finset.range (2 ^ N), cHl / cV1 * X (lo + Q * q) := Finset.mul_sum _ _ _
      _ ≤ ∑ q ∈ Finset.range (2 ^ N), quadValue F T α H (lo + Q * q) :=
          Finset.sum_le_sum fun q _ => hWX _
      _ ≤ ∑ q ∈ Finset.range (2 ^ N), quadValue F T α H (2 ^ K * (2 ^ N + q + 1) - 1) :=
          Finset.sum_le_sum fun q _ => hweak q
      _ ≤ _ := hsrc
  have hρN : 0 < ρ ^ N := by positivity
  have hA : 0 < cHl / cV1 * (m₀ / (2 * Q)) := by positivity
  rw [hL, pow_add] at hchain
  have h1 : cHl / cV1 * (m₀ / (2 * Q)) * ρ ^ P ≤ cH * nsq α * (CU * (ρ / 2) ^ K) * CU := by
    have : (cHl / cV1 * (m₀ / (2 * Q)) * ρ ^ P) * ρ ^ N ≤ (cH * nsq α * (CU * (ρ / 2) ^ K) * CU) * ρ ^ N := by
      calc _ = cHl / cV1 * (ρ ^ N * ρ ^ P * (m₀ / (2 * Q))) := by ring
        _ ≤ _ := hchain
        _ = _ := by ring
    exact le_of_mul_le_mul_right this hρN
  have hQK : ((Q : ℕ) : ℝ) = 3 ^ K := by rw [hQ]; push_cast; ring
  have hfinal : ρ ^ P ≤ cH * nsq α * (CU * (ρ / 2) ^ K) * CU / (cHl / cV1 * (m₀ / (2 * Q))) := by
    rw [le_div_iff₀ hA]; linarith [h1]
  have heq : cH * nsq α * (CU * (ρ / 2) ^ K) * CU / (cHl / cV1 * (m₀ / (2 * Q))) =
      D₀ * (3 * ρ / 2) ^ K := by
    rw [hD₀, hQK, show (3 * ρ / 2) ^ K = 3 ^ K * (ρ / 2) ^ K by rw [← mul_pow]; ring]
    field_simp
  exact hfinal.trans heq.le

end Main

end Collatz.L5337

namespace Collatz.L5337

open Matrix Collatz.L5334

/-! ## The claim -/

theorem claim : statement := by
  intro d F T α H hα hH hcase hW
  have hbdd : BoundedAbove (quadValue F T α H) := by
    by_cases hT0 : T = 0
    · exact bounded_of_T_zero hH hW hT0
    have hI : RowIrred F T := by
      rcases hcase with ⟨rfl, hT⟩ | hadj
      · exact rowIrred_of_two hT
      · exact rowIrred_of_adjoin hadj
    have hspec : ∀ (w : List Bool) (z : ℂ) (h : Fin d → ℂ), h ≠ 0 →
        (wordMatrix F T w).map (algebraMap ℝ ℂ) *ᵥ h = z • h → ‖z‖ ^ 2 ≤ kappa F T ^ w.length :=
      fun w z h hh he => spb hW hα hH hI hT0 w hh he
    have hκ0 : 0 ≤ kappa F T := (kappa_pos F T).le
    obtain ⟨CU, hU⟩ : ∃ C : ℝ, ∀ w : List Bool, fro2 (wordMatrix F T w) ≤ C * kappa F T ^ w.length := by
      rcases hcase with ⟨rfl, hT⟩ | hadj
      · exact uniform_two (disc_neg_of_nonreal hT) hκ0 hspec
      · exact uniform_of_adjoin hadj hκ0 hspec
    by_cases hρ : rho F T ≤ 2
    · have hκ : kappa F T = 1 := by unfold kappa; rw [max_eq_right]; linarith
      refine ⟨(∑ i, ∑ j, |H i j|) * nsq α * CU, fun n _ => ?_⟩
      have h1 := quadValue_le (F := F) (T := T) (α := α) (H := H) n
      have h2 := hU (binTail n)
      rw [hκ, one_pow, mul_one] at h2
      exact h1.trans (mul_le_mul_of_nonneg_left h2 (mul_nonneg (by positivity) (nsq_nonneg α)))
    · push Not at hρ
      have hκ : kappa F T = rho F T / 2 := by unfold kappa; rw [max_eq_left]; linarith
      rw [hκ] at hU
      exact (no_growth hW hα hH hI hρ hU).elim
  refine ⟨hbdd, fun hprop => ?_⟩
  obtain ⟨B, hB⟩ := hbdd
  obtain ⟨N₀, hN₀⟩ := hprop (B + 1)
  have hlen : (binTail (2 ^ N₀)).length = N₀ := by
    have h := binTail_length_pow_add (L := N₀) (i := 0) (by positivity)
    rwa [add_zero] at h
  have h1 := hN₀ (2 ^ N₀) Nat.one_le_two_pow hlen.ge
  have h2 := hB (2 ^ N₀) Nat.one_le_two_pow
  linarith

end Collatz.L5337
