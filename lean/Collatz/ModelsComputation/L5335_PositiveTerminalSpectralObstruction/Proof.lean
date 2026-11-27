/-
Collatz/ModelsComputation/L5335_PositiveTerminalSpectralObstruction/Proof.lean -- proof of claim L5335.

Wiki claim: wiki/theory/models_computation/weak_proper_interpretations/L5335_positive_terminal_spectral_obstruction
(see Statement.lean for the statement transcription; the card's
_proof.md page carries the prose proof this module renders).

Proof route:

* Retained system: the row vectors `α A_w` vanish off the reachable
  states, so the submatrices on the reachable states carry the same
  series `W` (`restrict_row`, `retained_rowSeries`); every reachable
  state is reached, `T` keeps nonzero rows, and weakness transfers.
  Let `ρ > 2` be the spectral radius of `F + T` there, for a
  contradiction (`exists_spectral_radius`); Gelfand's formula bounds
  the powers of a nonnegative matrix (`esum_pow_le`).
* (PB) `periodic_bound`: every eigenvalue of `A_v` has modulus at most
  `(ρ/2)^|v|`. An eigenvalue of modulus `r` forces an entry of
  `A_v^k` of size `r^k` on an infinite set of `k`; a prefix reaching
  its row and a suffix `[]` or `[1]` (`T β > 0`) give units `n_k` with
  `W(n_k) ≥ c r^k`. L5334 supplies inverse segments, bounded end
  pieces and normal periods; weakness along the segment
  (`weak_iter`) gives `W(x_k) ≥ W(n_k)`. The `r`-block function
  `log max(esum A_block, 1)` integrates under fair Bernoulli to at most
  `log(2^(-r) esum(M^r) + 1)` (`integral_blockFun_le`, by the tangent
  line of `log`), so the period averages are at most `r log(ρθ/2)`
  (`period_block_avg`), and averaging the block decompositions over
  offsets bounds every periodic segment (`block_bound`).
* Internal products: when `j` reaches `i`, a return word gives
  `(A_w)_{ij} ≤ C (ρ/2)^|w|` from the diagonal bound
  (`internal_bound`).
* Class vector: a Cesàro limit of the normalized masses
  `Σ_{m<X} α M^m / ρ^m` along terms that are small relative to the
  partial sum (`cesaro_select`, `mass_unbounded`) is a nonnegative left
  eigenvector `φ` (`eigen_limit`). An upstream-minimal class `P` of its
  support carries a nonnegative `z` with `M z ≥ ρ z`, `M z = ρ z`
  downstream of `P` and `φ·z > 0` (`class_vector`, from the absolute
  value of a real eigenvector).
* Equidistribution: the continuation measures `(A_w z)_i / ρ^|w|` are
  additive with density at most a constant times `2^(-|w|)`, so every
  residue class modulo `3^K` gets half its share at long continuation
  lengths (`per_state_lower`, from the energy argument `ap_finitary`);
  summed over prefixes this bounds the class sums below by the
  `z`-mass (`class_lower`).
* Upper bound: `K` odd steps map the class `-1 (mod 3^K)` of level
  `N + 1 + P` into the ones-suffix numbers of levels `N`, `N + 1`
  (`weak_chain`, `class_le`), whose sum is at most
  `‖α M^N‖ esum(T^K) Σβ`, and `esum(T^K) ≤ C (ρσ/2)^K` by (PB) for
  the word `[1]`.
* Contradiction: with `K = 2m'` and `P ≥ 3m'` the factor
  `δ = 2·3^K W / (c ρ^P)` decays like `(σ²/(ρ/2))^m'` (`key_ineq`);
  summing the shifted inequality along the Cesàro sequence
  (`cesaro_contra`, `tail_contra`) gives `φ·z ≤ 2δ + o(1)`, impossible
  for `δ < φ·z/4` (`second_half`).
* The second conjunct: an L5327 tuple is weak, nonnegative with
  `β > 0`, and its row growth `F 1, T 1 ≥ λ 1`, `λ > 1`, forces
  spectral radius at least `2λ > 2` on the retained states
  (`no_hypotheses`).
-/
import Collatz.ModelsComputation.L5335_PositiveTerminalSpectralObstruction.Statement
import Collatz.ModelsComputation.L5334_IntegralInverseNormalPeriods.Proof
import Collatz.ModelsComputation.L5327_CarryComparisonCriterion.Proof

namespace Collatz.L5335

open Matrix Collatz.L5326

section General

variable {ι : Type} [Fintype ι] [DecidableEq ι]

/-- The product of the matrices of a binary word, in reading order, over any finite index
type. -/
def wp (F T : Matrix ι ι ℝ) (w : List Bool) : Matrix ι ι ℝ :=
  (w.map fun b => if b then T else F).prod

/-- Nonnegativity of a matrix. -/
def NN (A : Matrix ι ι ℝ) : Prop := ∀ i j, 0 ≤ A i j

/-- The entry sum of a matrix. -/
def esum (A : Matrix ι ι ℝ) : ℝ := ∑ i, ∑ j, A i j

variable {F T : Matrix ι ι ℝ}

@[simp] theorem wp_nil : wp F T [] = 1 := by simp [wp]

theorem wp_append (u w : List Bool) : wp F T (u ++ w) = wp F T u * wp F T w := by
  simp [wp, List.map_append, List.prod_append]

theorem wp_cons (b : Bool) (w : List Bool) :
    wp F T (b :: w) = (if b then T else F) * wp F T w := by
  simp [wp]

theorem wp_singleton (b : Bool) : wp F T [b] = if b then T else F := by
  simp [wp]

omit [DecidableEq ι] in
theorem NN.mul {A B : Matrix ι ι ℝ} (hA : NN A) (hB : NN B) : NN (A * B) := fun i j => by
  rw [Matrix.mul_apply]; exact Finset.sum_nonneg fun k _ => mul_nonneg (hA i k) (hB k j)

omit [Fintype ι] in
theorem NN.one : NN (1 : Matrix ι ι ℝ) := fun i j => by
  rw [Matrix.one_apply]; split_ifs <;> norm_num

omit [Fintype ι] [DecidableEq ι] in
theorem NN.add {A B : Matrix ι ι ℝ} (hA : NN A) (hB : NN B) : NN (A + B) := fun i j =>
  add_nonneg (hA i j) (hB i j)

theorem NN.pow {A : Matrix ι ι ℝ} (hA : NN A) (n : ℕ) : NN (A ^ n) := by
  induction n with
  | zero => simpa using NN.one
  | succ n ih => rw [pow_succ]; exact ih.mul hA

theorem wp_nn (hF : NN F) (hT : NN T) (w : List Bool) : NN (wp F T w) := by
  induction w with
  | nil => simpa using NN.one
  | cons b w ih => rw [wp_cons]; exact (by cases b <;> simpa : NN (if b then T else F)).mul ih

omit [DecidableEq ι] in
theorem esum_nonneg {A : Matrix ι ι ℝ} (hA : NN A) : 0 ≤ esum A :=
  Finset.sum_nonneg fun i _ => Finset.sum_nonneg fun j _ => hA i j

omit [DecidableEq ι] in
theorem esum_mul_le {A B : Matrix ι ι ℝ} (hA : NN A) (hB : NN B) :
    esum (A * B) ≤ esum A * esum B := by
  have e : esum (A * B) = ∑ i, ∑ k, A i k * ∑ j, B k j := by
    unfold esum
    simp only [Matrix.mul_apply, Finset.mul_sum]
    exact Finset.sum_congr rfl fun i _ => Finset.sum_comm
  have hrow : ∀ k, ∑ j, B k j ≤ esum B := fun k =>
    Finset.single_le_sum (f := fun k => ∑ j, B k j)
      (fun k _ => Finset.sum_nonneg fun j _ => hB k j) (Finset.mem_univ k)
  rw [e]
  calc ∑ i, ∑ k, A i k * ∑ j, B k j ≤ ∑ i, ∑ k, A i k * esum B :=
        Finset.sum_le_sum fun i _ => Finset.sum_le_sum fun k _ =>
          mul_le_mul_of_nonneg_left (hrow k) (hA i k)
    _ = esum A * esum B := by simp only [esum, Finset.sum_mul]

/-- The `L`-digit binary word of `v`, most significant digit first. -/
def natWord : ℕ → ℕ → List Bool
  | 0, _ => []
  | L + 1, v => natWord L (v / 2) ++ [decide (v % 2 = 1)]

theorem natWord_length (L v : ℕ) : (natWord L v).length = L := by
  induction L generalizing v with
  | zero => rfl
  | succ L ih => simp [natWord, ih]

theorem natWord_two_mul (L v : ℕ) : natWord (L + 1) (2 * v) = natWord L v ++ [false] := by
  simp only [natWord]
  rw [show 2 * v / 2 = v by omega, show 2 * v % 2 = 0 by omega]
  rfl

theorem natWord_two_mul_add_one (L v : ℕ) :
    natWord (L + 1) (2 * v + 1) = natWord L v ++ [true] := by
  simp only [natWord]
  rw [show (2 * v + 1) / 2 = v by omega, show (2 * v + 1) % 2 = 1 by omega]
  rfl

theorem natWord_append (m n p v : ℕ) (hv : v < 2 ^ n) :
    natWord (m + n) (p * 2 ^ n + v) = natWord m p ++ natWord n v := by
  induction n generalizing v with
  | zero => simp at hv; subst hv; simp [natWord]
  | succ n ih =>
    rw [← add_assoc]
    simp only [natWord]
    have e : p * 2 ^ (n + 1) = p * 2 ^ n * 2 := by ring
    have h1 : (p * 2 ^ (n + 1) + v) / 2 = p * 2 ^ n + v / 2 := by rw [e]; omega
    have h2 : (p * 2 ^ (n + 1) + v) % 2 = v % 2 := by rw [e]; omega
    rw [h1, h2, ih (v / 2) (by rw [pow_succ] at hv; omega), List.append_assoc]


theorem abMat_natWord (L v : ℕ) (hv : v < 2 ^ L) :
    abMat F T (2 ^ L + v) = wp F T (natWord L v) := by
  induction L generalizing v with
  | zero => simp at hv; subst hv; simp [abMat_one, natWord]
  | succ L ih =>
    have hm : 1 ≤ 2 ^ L + v / 2 := by have := Nat.one_le_two_pow (n := L); omega
    rcases Nat.even_or_odd v with ⟨u, rfl⟩ | ⟨u, rfl⟩
    · have e : 2 ^ (L + 1) + (u + u) = 2 * (2 ^ L + u) := by rw [pow_succ]; ring
      rw [e, abMat_two_mul F T (by have := Nat.one_le_two_pow (n := L); omega),
        ih u (by rw [pow_succ] at hv; omega), show u + u = 2 * u by ring, natWord_two_mul,
        wp_append, wp_singleton]
      simp
    · have e : 2 ^ (L + 1) + (2 * u + 1) = 2 * (2 ^ L + u) + 1 := by rw [pow_succ]; ring
      rw [e, abMat_two_mul_add_one F T (by have := Nat.one_le_two_pow (n := L); omega),
        ih u (by rw [pow_succ] at hv; omega), natWord_two_mul_add_one, wp_append, wp_singleton]
      simp

theorem sum_wp_natWord (L : ℕ) :
    ∑ v ∈ Finset.range (2 ^ L), wp F T (natWord L v) = (F + T) ^ L := by
  induction L with
  | zero => simp [natWord]
  | succ L ih =>
    rw [show 2 ^ (L + 1) = 2 * 2 ^ L by ring]
    have hpair : ∀ (f : ℕ → Matrix ι ι ℝ) (n : ℕ),
        ∑ u ∈ Finset.range (2 * n), f u = ∑ v ∈ Finset.range n, (f (2 * v) + f (2 * v + 1)) := by
      intro f n
      induction n with
      | zero => simp
      | succ n ih =>
        rw [show 2 * (n + 1) = 2 * n + 1 + 1 by ring, Finset.sum_range_succ,
          Finset.sum_range_succ, ih, Finset.sum_range_succ]
        abel
    rw [hpair]
    simp_rw [natWord_two_mul, natWord_two_mul_add_one, wp_append, wp_singleton]
    simp only [Bool.false_eq_true, ↓reduceIte, ← Matrix.mul_add]
    rw [← Finset.sum_mul, ih, pow_succ]


/-- `A_b(n)` is the product of the word `b(n)`. -/
theorem abMat_binTail (x : ℕ) (hx : 1 ≤ x) : abMat F T x = wp F T (Collatz.L5334.binTail x) := by
  induction x using Nat.strong_induction_on with
  | _ x ih =>
    by_cases h1 : x = 1
    · subst h1; simp [abMat_one, Collatz.L5334.binTail]
    · obtain ⟨m, b, rfl⟩ : ∃ m b, x = 2 * m + Bool.toNat b :=
        ⟨x / 2, decide (x % 2 = 1), by
          rcases Nat.mod_two_eq_zero_or_one x with h | h <;> simp [h] <;> omega⟩
      have hm : 1 ≤ m := by cases b <;> simp at h1 hx ⊢ <;> omega
      have hbits : Nat.bits (2 * m + b.toNat) = b :: Nat.bits m := by
        have := Nat.bits_append_bit m b (fun _ => by omega)
        rw [← this]
        congr 1
        cases b <;> simp [Nat.bit]
      have hne : (Nat.bits m).reverse ≠ [] := by
        have h : (Nat.bits m).length ≠ 0 := by
          rw [Nat.size_eq_bits_len]; exact (Nat.size_pos.mpr (by omega)).ne'
        intro h'
        apply h
        simpa using congrArg List.length h'
      have htail : Collatz.L5334.binTail (2 * m + b.toNat) =
          Collatz.L5334.binTail m ++ [b] := by
        simp only [Collatz.L5334.binTail, hbits, List.reverse_cons]
        rw [List.tail_append_of_ne_nil hne]
      rw [htail, wp_append, wp_singleton, ← ih m (by cases b <;> simp <;> omega) hm]
      cases b
      · simpa using abMat_two_mul F T hm
      · simpa using abMat_two_mul_add_one F T hm

end General

section Gelfand

variable {ι : Type} [Fintype ι] [DecidableEq ι]

attribute [local instance] Matrix.linftyOpNormedRing Matrix.linftyOpNormedAlgebra

/-- The complexification of a real matrix. -/
noncomputable abbrev cx (A : Matrix ι ι ℝ) : Matrix ι ι ℂ := A.map (algebraMap ℝ ℂ)

theorem cx_pow (A : Matrix ι ι ℝ) (n : ℕ) : cx A ^ n = cx (A ^ n) :=
  (map_pow (algebraMap ℝ ℂ).mapMatrix A n).symm

theorem esum_le_card_mul_norm {A : Matrix ι ι ℝ} (hA : NN A) :
    esum A ≤ Fintype.card ι * ‖cx A‖ := by
  unfold esum
  rw [Matrix.linfty_opNorm_def]
  have hrow : ∀ i, ∑ j, A i j ≤
      ((Finset.univ.sup fun i => ∑ j, ‖(cx A) i j‖₊ : NNReal) : ℝ) := by
    intro i
    have h1 : ∑ j, A i j = ((∑ j, ‖(cx A) i j‖₊ : NNReal) : ℝ) := by
      push_cast
      refine Finset.sum_congr rfl fun j _ => ?_
      simp [Real.norm_of_nonneg (hA i j)]
    rw [h1]
    exact_mod_cast Finset.le_sup (f := fun i => ∑ j, ‖(cx A) i j‖₊) (Finset.mem_univ i)
  calc ∑ i, ∑ j, A i j ≤ ∑ _i : ι, ((Finset.univ.sup fun i => ∑ j, ‖(cx A) i j‖₊ : NNReal) : ℝ) :=
        Finset.sum_le_sum fun i _ => hrow i
    _ = _ := by simp

/-- Gelfand: if every eigenvalue has modulus at most `r < s`, then `‖A ^ n‖ ≤ s ^ n`
eventually. -/
theorem eventually_norm_pow_le {A : Matrix ι ι ℂ} {r s : ℝ} (hr0 : 0 ≤ r)
    (hr : ∀ μ ∈ spectrum ℂ A, ‖μ‖ ≤ r) (hs : r < s) :
    ∃ N : ℕ, ∀ n, N ≤ n → ‖A ^ n‖ ≤ s ^ n := by
  have hs0 : 0 < s := lt_of_le_of_lt hr0 hs
  have hrad : spectralRadius ℂ A ≤ ENNReal.ofReal r := by
    unfold spectralRadius
    refine iSup₂_le fun μ hμ => ?_
    rw [quasispectrum_eq_spectrum_union_zero ℂ A] at hμ
    have : ‖μ‖ ≤ r := by
      rcases hμ with h | h
      · exact hr μ h
      · rw [Set.mem_singleton_iff.mp h]; simpa using hr0
    rw [← ENNReal.ofReal_coe_nnreal]
    exact ENNReal.ofReal_le_ofReal (by simpa using this)
  have hlt : spectralRadius ℂ A < ENNReal.ofReal s :=
    lt_of_le_of_lt hrad ((ENNReal.ofReal_lt_ofReal_iff hs0).2 hs)
  have hlim := spectrum.pow_nnnorm_pow_one_div_tendsto_nhds_spectralRadius A
  obtain ⟨N, hN⟩ := Filter.eventually_atTop.1 (hlim.eventually (gt_mem_nhds hlt))
  refine ⟨N + 1, fun n hn => ?_⟩
  have h := hN n (by omega)
  have hn0 : (0 : ℝ) < n := by exact_mod_cast (show 0 < n by omega)
  have h2 : (‖A ^ n‖₊ : ENNReal) < (ENNReal.ofReal s) ^ (n : ℝ) := by
    have := ENNReal.rpow_lt_rpow h (show (0 : ℝ) < n from hn0)
    rwa [← ENNReal.rpow_mul, one_div, inv_mul_cancel₀ hn0.ne', ENNReal.rpow_one] at this
  rw [ENNReal.rpow_natCast, ← ENNReal.ofReal_pow hs0.le, ← ENNReal.ofReal_coe_nnreal] at h2
  have := (ENNReal.ofReal_lt_ofReal_iff (by positivity)).1 h2
  exact le_of_lt (by simpa using this)

/-- The entry sums of the powers of a nonnegative matrix whose eigenvalues have modulus at
most `r < s` grow at most like `s ^ n`. -/
theorem esum_pow_le {B : Matrix ι ι ℝ} (hB : NN B) {r s : ℝ} (hr0 : 0 ≤ r)
    (hr : ∀ μ ∈ spectrum ℂ (cx B), ‖μ‖ ≤ r) (hs : r < s) :
    ∃ C : ℝ, 0 ≤ C ∧ ∀ n, esum (B ^ n) ≤ C * s ^ n := by
  have hs0 : 0 < s := lt_of_le_of_lt hr0 hs
  obtain ⟨N, hN⟩ := eventually_norm_pow_le hr0 hr hs
  refine ⟨Fintype.card ι + ∑ n ∈ Finset.range N, esum (B ^ n) / s ^ n,
    add_nonneg (by positivity) (Finset.sum_nonneg fun n _ =>
      div_nonneg (esum_nonneg (hB.pow n)) (by positivity)), fun n => ?_⟩
  by_cases hn : N ≤ n
  · have h1 := esum_le_card_mul_norm (hB.pow n)
    rw [← cx_pow] at h1
    have h2 := hN n hn
    have h3 : 0 ≤ ∑ n ∈ Finset.range N, esum (B ^ n) / s ^ n :=
      Finset.sum_nonneg fun n _ => div_nonneg (esum_nonneg (hB.pow n)) (by positivity)
    calc esum (B ^ n) ≤ Fintype.card ι * s ^ n :=
          h1.trans (mul_le_mul_of_nonneg_left h2 (by positivity))
      _ ≤ _ := mul_le_mul_of_nonneg_right (by linarith) (by positivity)
  · push Not at hn
    have h1 : esum (B ^ n) / s ^ n ≤ ∑ n ∈ Finset.range N, esum (B ^ n) / s ^ n :=
      Finset.single_le_sum (f := fun n => esum (B ^ n) / s ^ n)
        (fun n _ => div_nonneg (esum_nonneg (hB.pow n)) (by positivity)) (Finset.mem_range.2 hn)
    have h2 : esum (B ^ n) ≤ (∑ n ∈ Finset.range N, esum (B ^ n) / s ^ n) * s ^ n := by
      rwa [div_le_iff₀ (by positivity)] at h1
    have h4 : (0 : ℝ) ≤ Fintype.card ι := Nat.cast_nonneg _
    calc esum (B ^ n) ≤ _ := h2
      _ ≤ _ := mul_le_mul_of_nonneg_right (by linarith) (by positivity)

/-- The spectral radius as a real number: a bound on every eigenvalue that is attained. -/
theorem exists_spectral_radius [Nonempty ι] (A : Matrix ι ι ℂ) :
    ∃ ρ : ℝ, 0 ≤ ρ ∧ (∀ μ ∈ spectrum ℂ A, ‖μ‖ ≤ ρ) ∧ ∃ μ ∈ spectrum ℂ A, ‖μ‖ = ρ := by
  obtain ⟨z, hz, hzr⟩ := spectrum.exists_nnnorm_eq_spectralRadius A
  refine ⟨‖z‖, norm_nonneg _, fun μ hμ => ?_, z, hz, rfl⟩
  have h : (‖μ‖₊ : ENNReal) ≤ spectralRadius ℂ A := by
    unfold spectralRadius
    exact le_iSup₂ (f := fun k (_ : k ∈ quasispectrum ℂ A) => (‖k‖₊ : ENNReal)) μ
      (spectrum_subset_quasispectrum ℂ A hμ)
  rw [← hzr] at h
  exact_mod_cast h

/-- Every eigenvalue's powers are bounded by the norms of the powers. -/
theorem norm_pow_le_of_mem' [Nonempty ι] {A : Matrix ι ι ℂ} {μ : ℂ} (hμ : μ ∈ spectrum ℂ A)
    (n : ℕ) : ‖μ‖ ^ n ≤ ‖A ^ n‖ := by
  have h := spectrum.subset_polynomial_aeval A (Polynomial.monomial n (1 : ℂ)) ⟨μ, hμ, rfl⟩
  simp only [Polynomial.eval_monomial, one_mul, Polynomial.aeval_monomial, map_one] at h
  have := spectrum.norm_le_norm_of_mem h
  simpa using this

theorem norm_cx_le_esum {A : Matrix ι ι ℝ} (hA : NN A) : ‖cx A‖ ≤ esum A := by
  rw [Matrix.linfty_opNorm_def]
  have hR : 0 ≤ esum A := esum_nonneg hA
  have hrow : ∀ i, ((∑ j, ‖(cx A) i j‖₊ : NNReal) : ℝ) ≤ esum A := by
    intro i
    push_cast
    calc ∑ j, ‖(cx A) i j‖ = ∑ j, A i j := by
          refine Finset.sum_congr rfl fun j _ => ?_
          simp [Real.norm_of_nonneg (hA i j)]
      _ ≤ esum A := Finset.single_le_sum (f := fun i => ∑ j, A i j)
            (fun i _ => Finset.sum_nonneg fun j _ => hA i j) (Finset.mem_univ i)
  have : (Finset.univ.sup fun i => ∑ j, ‖(cx A) i j‖₊) ≤ (⟨_, hR⟩ : NNReal) :=
    Finset.sup_le fun i _ => by exact_mod_cast hrow i
  exact_mod_cast this

end Gelfand


section AP


open Finset

theorem sum_range_pair (f : ℕ → ℝ) (n : ℕ) :
    ∑ u ∈ range (2 * n), f u = ∑ v ∈ range n, (f (2 * v) + f (2 * v + 1)) := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [show 2 * (n + 1) = 2 * n + 1 + 1 by ring, sum_range_succ, sum_range_succ, ih,
      sum_range_succ]
    ring

section Additive

variable {μ : ℕ → ℕ → ℝ}

theorem sum_level (hadd : ∀ L v, μ (L + 1) (2 * v) + μ (L + 1) (2 * v + 1) = μ L v) (L : ℕ) :
    ∑ v ∈ range (2 ^ L), μ L v = μ 0 0 := by
  induction L with
  | zero => simp
  | succ L ih =>
    rw [pow_succ, mul_comm, sum_range_pair, ← ih]
    exact sum_congr rfl fun v _ => hadd L v

/-- The `L2` energy of level `L`. -/
noncomputable def energy (μ : ℕ → ℕ → ℝ) (L : ℕ) : ℝ :=
  ∑ v ∈ range (2 ^ L), μ L v ^ 2 * 2 ^ L

/-- The conditional expectation of level `L0` pushed `j` levels down. -/
noncomputable def proj (μ : ℕ → ℕ → ℝ) (L0 : ℕ) : ℕ → ℕ → ℝ
  | 0, v => μ L0 v
  | j + 1, v => proj μ L0 j (v / 2) / 2

theorem proj_eq (L0 j v : ℕ) : proj μ L0 j v = μ L0 (v / 2 ^ j) / 2 ^ j := by
  induction j generalizing v with
  | zero => simp [proj]
  | succ j ih =>
    rw [proj, ih, Nat.div_div_eq_div_mul, pow_succ]
    ring_nf

theorem cross_sum (hadd : ∀ L v, μ (L + 1) (2 * v) + μ (L + 1) (2 * v + 1) = μ L v) (L0 j : ℕ) :
    ∑ v ∈ range (2 ^ (L0 + j)), μ (L0 + j) v * proj μ L0 j v * 2 ^ (L0 + j) = energy μ L0 := by
  induction j with
  | zero => simp [energy, proj, sq]
  | succ j ih =>
    rw [← ih, show L0 + (j + 1) = L0 + j + 1 by ring, pow_succ, mul_comm (2 ^ (L0 + j)) 2,
      sum_range_pair]
    refine sum_congr rfl fun v _ => ?_
    have h1 : (2 * v) / 2 = v := by omega
    have h2 : (2 * v + 1) / 2 = v := by omega
    simp only [proj, h1, h2]
    have := hadd (L0 + j) v
    rw [pow_succ, ← this]
    ring

theorem proj_sq_sum (L0 j : ℕ) :
    ∑ v ∈ range (2 ^ (L0 + j)), proj μ L0 j v ^ 2 * 2 ^ (L0 + j) = energy μ L0 := by
  induction j with
  | zero => simp [energy, proj]
  | succ j ih =>
    rw [← ih, show L0 + (j + 1) = L0 + j + 1 by ring, pow_succ, mul_comm (2 ^ (L0 + j)) 2,
      sum_range_pair]
    refine sum_congr rfl fun v _ => ?_
    have h1 : (2 * v) / 2 = v := by omega
    have h2 : (2 * v + 1) / 2 = v := by omega
    simp only [proj, h1, h2, pow_succ]
    ring

theorem pythagoras (hadd : ∀ L v, μ (L + 1) (2 * v) + μ (L + 1) (2 * v + 1) = μ L v) (L0 j : ℕ) :
    ∑ v ∈ range (2 ^ (L0 + j)), (μ (L0 + j) v - proj μ L0 j v) ^ 2 * 2 ^ (L0 + j) =
      energy μ (L0 + j) - energy μ L0 := by
  have h1 := cross_sum hadd L0 j
  have h2 := proj_sq_sum (μ := μ) L0 j
  have : ∀ v, (μ (L0 + j) v - proj μ L0 j v) ^ 2 * 2 ^ (L0 + j) =
      μ (L0 + j) v ^ 2 * 2 ^ (L0 + j) - 2 * (μ (L0 + j) v * proj μ L0 j v * 2 ^ (L0 + j))
        + proj μ L0 j v ^ 2 * 2 ^ (L0 + j) := fun v => by ring
  simp_rw [this]
  rw [sum_add_distrib, sum_sub_distrib, ← mul_sum, h1, h2]
  unfold energy
  ring

end Additive


theorem card_close (Q : ℕ) (hQ : 0 < Q) (x n r : ℕ) :
    |((Finset.Ico x (x + n)).filter (fun v => v ≡ r [MOD Q])).card - (n : ℝ) / Q| ≤ 1 := by
  have h := Nat.Ico_filter_modEq_card (a := x) (b := x + n) (r := Q) hQ r
  have hQ' : (0 : ℝ) < Q := by exact_mod_cast hQ
  have hc : ((Finset.Ico x (x + n)).filter (fun v => v ≡ r [MOD Q])).card =
      max (⌈((x + n : ℕ) - (r : ℕ)) / (Q : ℚ)⌉ - ⌈((x : ℕ) - (r : ℕ)) / (Q : ℚ)⌉) 0 := h
  set A : ℚ := (((x : ℕ) : ℚ) - (r : ℕ)) / (Q : ℚ) with hA
  set B : ℚ := (((x + n : ℕ) : ℚ) - (r : ℕ)) / (Q : ℚ) with hB
  have hQq : (0 : ℚ) < Q := by exact_mod_cast hQ
  have hBA : B - A = (n : ℚ) / Q := by
    rw [hA, hB]; push_cast; field_simp; ring
  have hle : ⌈A⌉ ≤ ⌈B⌉ := Int.ceil_mono (by
    have : (0 : ℚ) ≤ (n : ℚ) / Q := by positivity
    linarith)
  have hmax : max (⌈B⌉ - ⌈A⌉) 0 = ⌈B⌉ - ⌈A⌉ := max_eq_left (by omega)
  rw [hmax] at hc
  have hcR : (((Finset.Ico x (x + n)).filter (fun v => v ≡ r [MOD Q])).card : ℝ) =
      ((⌈B⌉ : ℝ) - (⌈A⌉ : ℝ)) := by
    exact_mod_cast hc
  have hA1 := Int.le_ceil A
  have hA2 := Int.ceil_lt_add_one A
  have hB1 := Int.le_ceil B
  have hB2 := Int.ceil_lt_add_one B
  have hBAr : (B : ℝ) - (A : ℝ) = (n : ℝ) / Q := by
    have := congrArg (fun q : ℚ => (q : ℝ)) hBA
    simpa using this
  have hA1r : (A : ℝ) ≤ ⌈A⌉ := by exact_mod_cast hA1
  have hA2r : (⌈A⌉ : ℝ) < A + 1 := by exact_mod_cast hA2
  have hB1r : (B : ℝ) ≤ ⌈B⌉ := by exact_mod_cast hB1
  have hB2r : (⌈B⌉ : ℝ) < B + 1 := by exact_mod_cast hB2
  rw [hcR, abs_le]
  constructor <;> linarith

theorem sum_blocks {b : ℕ} (h f : ℕ → ℝ) (n : ℕ) :
    ∑ v ∈ range (n * b), f (v / b) * h v =
      ∑ c ∈ range n, f c * ∑ v ∈ Ico (c * b) (c * b + b), h v := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [show (n + 1) * b = n * b + b by ring, sum_range_succ, ← ih,
      ← Finset.sum_range_add_sum_Ico _ (Nat.le_add_right (n * b) b), Finset.mul_sum]
    congr 1
    refine sum_congr rfl fun v hv => ?_
    rw [Finset.mem_Ico] at hv
    have : v / b = n := by
      exact Nat.div_eq_of_lt_le (by nlinarith [hv.1]) (by nlinarith [hv.2])
    rw [this]


theorem ap_finitary {μ : ℕ → ℕ → ℝ}
    (hadd : ∀ L v, μ (L + 1) (2 * v) + μ (L + 1) (2 * v + 1) = μ L v)
    (hnn : ∀ L v, 0 ≤ μ L v) {C : ℝ} (hdom : ∀ L v, μ L v ≤ C / 2 ^ L)
    {Q : ℕ} (hQ : 0 < Q) {ε : ℝ} (hε : 0 < ε) :
    ∃ L1 : ℕ, ∀ L, L1 ≤ L → ∀ a : ℕ,
      |∑ v ∈ (range (2 ^ L)).filter (fun v => v ≡ a [MOD Q]), μ L v - μ 0 0 / Q| ≤ ε := by
  have hE : ∀ L, energy μ L ≤ C * μ 0 0 := by
    intro L
    unfold energy
    calc ∑ v ∈ range (2 ^ L), μ L v ^ 2 * 2 ^ L ≤ ∑ v ∈ range (2 ^ L), μ L v * C := by
          refine sum_le_sum fun v _ => ?_
          have h1 := hdom L v
          have h2 : μ L v * 2 ^ L ≤ C := by rwa [le_div_iff₀ (by positivity)] at h1
          nlinarith [hnn L v]
      _ = C * μ 0 0 := by rw [← sum_mul, sum_level hadd L]; ring
  have hbdd : BddAbove (Set.range (energy μ)) := ⟨C * μ 0 0, by rintro _ ⟨L, rfl⟩; exact hE L⟩
  have hδpos : 0 < (ε / 2) ^ 2 := by positivity
  obtain ⟨L0, hL0⟩ := exists_lt_of_lt_ciSup (sub_lt_self (⨆ L, energy μ L) hδpos)
  have htail : ∀ j, energy μ (L0 + j) - energy μ L0 < (ε / 2) ^ 2 := fun j => by
    have := le_ciSup hbdd (L0 + j); linarith
  have h00 : 0 ≤ μ 0 0 := hnn 0 0
  obtain ⟨j0, hj0⟩ := pow_unbounded_of_one_lt (μ 0 0 * 2 / ε) (one_lt_two (α := ℝ))
  have hj0' : μ 0 0 / 2 ^ j0 ≤ ε / 2 := by
    rw [div_le_iff₀ (by positivity)]
    rw [div_lt_iff₀ hε] at hj0
    linarith
  refine ⟨L0 + j0, fun L hL a => ?_⟩
  obtain ⟨j, rfl⟩ : ∃ j, L = L0 + j := ⟨L - L0, by omega⟩
  have hj : j0 ≤ j := by omega
  set sel := (range (2 ^ (L0 + j))).filter (fun v => v ≡ a [MOD Q]) with hsel
  have hsplit : ∑ v ∈ sel, μ (L0 + j) v =
      ∑ v ∈ sel, (μ (L0 + j) v - proj μ L0 j v) + ∑ v ∈ sel, proj μ L0 j v := by
    rw [← sum_add_distrib]; exact sum_congr rfl fun v _ => by ring
  -- part 1
  have hp1 : |∑ v ∈ sel, (μ (L0 + j) v - proj μ L0 j v)| ≤ ε / 2 := by
    calc |∑ v ∈ sel, (μ (L0 + j) v - proj μ L0 j v)|
        ≤ ∑ v ∈ sel, |μ (L0 + j) v - proj μ L0 j v| := abs_sum_le_sum_abs _ _
      _ ≤ ∑ v ∈ range (2 ^ (L0 + j)), |μ (L0 + j) v - proj μ L0 j v| :=
          sum_le_sum_of_subset_of_nonneg (filter_subset _ _) fun _ _ _ => abs_nonneg _
      _ ≤ ε / 2 := by
        have hcs := sq_sum_le_card_mul_sum_sq (s := range (2 ^ (L0 + j)))
          (f := fun v => |μ (L0 + j) v - proj μ L0 j v|)
        have hD := pythagoras hadd L0 j
        have hsq : (∑ v ∈ range (2 ^ (L0 + j)), |μ (L0 + j) v - proj μ L0 j v|) ^ 2 <
            (ε / 2) ^ 2 := by
          refine lt_of_le_of_lt hcs ?_
          have : ((range (2 ^ (L0 + j))).card : ℝ) *
              ∑ v ∈ range (2 ^ (L0 + j)), |μ (L0 + j) v - proj μ L0 j v| ^ 2 =
              ∑ v ∈ range (2 ^ (L0 + j)), (μ (L0 + j) v - proj μ L0 j v) ^ 2 * 2 ^ (L0 + j) := by
            rw [card_range, Nat.cast_pow, Nat.cast_ofNat, mul_sum]
            exact sum_congr rfl fun v _ => by rw [sq_abs]; ring
          rw [this, hD]
          exact htail j
        exact le_of_lt (lt_of_pow_lt_pow_left₀ 2 (by positivity) hsq)
  -- part 2
  have hp2 : |∑ v ∈ sel, proj μ L0 j v - μ 0 0 / Q| ≤ ε / 2 := by
    have hb : (0 : ℕ) < 2 ^ j := by positivity
    have e1 : ∑ v ∈ sel, proj μ L0 j v =
        ∑ c ∈ range (2 ^ L0), μ L0 c / 2 ^ j *
          ((((Ico (c * 2 ^ j) (c * 2 ^ j + 2 ^ j)).filter (fun v => v ≡ a [MOD Q])).card : ℕ) : ℝ) := by
      rw [hsel, sum_filter]
      have : ∀ v, (if v ≡ a [MOD Q] then proj μ L0 j v else 0) =
          μ L0 (v / 2 ^ j) / 2 ^ j * (if v ≡ a [MOD Q] then 1 else 0) := by
        intro v; rw [proj_eq]; split_ifs <;> simp
      simp_rw [this]
      rw [pow_add, sum_blocks (fun v => if v ≡ a [MOD Q] then (1 : ℝ) else 0)
        (fun c => μ L0 c / 2 ^ j)]
      refine sum_congr rfl fun c _ => ?_
      rw [sum_boole]
    have e2 : μ 0 0 / Q = ∑ c ∈ range (2 ^ L0), μ L0 c / 2 ^ j * ((2 ^ j : ℝ) / Q) := by
      rw [← sum_mul, ← sum_div, sum_level hadd L0]
      have : (Q : ℝ) ≠ 0 := by exact_mod_cast hQ.ne'
      field_simp
    rw [e1, e2, ← sum_sub_distrib]
    calc |∑ c ∈ range (2 ^ L0), (μ L0 c / 2 ^ j * ((((Ico (c * 2 ^ j) (c * 2 ^ j + 2 ^ j)).filter
              (fun v => v ≡ a [MOD Q])).card : ℕ) : ℝ) - μ L0 c / 2 ^ j * ((2 ^ j : ℝ) / Q))|
        ≤ ∑ c ∈ range (2 ^ L0), |μ L0 c / 2 ^ j * ((((Ico (c * 2 ^ j) (c * 2 ^ j + 2 ^ j)).filter
              (fun v => v ≡ a [MOD Q])).card : ℕ) - (2 ^ j : ℝ) / Q)| := by
          refine (abs_sum_le_sum_abs _ _).trans (le_of_eq (sum_congr rfl fun c _ => ?_))
          rw [← mul_sub]
      _ ≤ ∑ c ∈ range (2 ^ L0), μ L0 c / 2 ^ j := by
          refine sum_le_sum fun c _ => ?_
          rw [abs_mul, abs_of_nonneg (div_nonneg (hnn L0 c) (by positivity))]
          have := card_close Q hQ (c * 2 ^ j) (2 ^ j) a
          have e : c * 2 ^ j + 2 ^ j = c * 2 ^ j + 2 ^ j := rfl
          calc μ L0 c / 2 ^ j * |(((Ico (c * 2 ^ j) (c * 2 ^ j + 2 ^ j)).filter
                (fun v => v ≡ a [MOD Q])).card : ℝ) - (2 ^ j : ℝ) / Q|
              ≤ μ L0 c / 2 ^ j * 1 := by
                refine mul_le_mul_of_nonneg_left ?_ (div_nonneg (hnn L0 c) (by positivity))
                exact_mod_cast this
            _ = _ := mul_one _
      _ = μ 0 0 / 2 ^ j := by rw [← sum_div, sum_level hadd L0]
      _ ≤ μ 0 0 / 2 ^ j0 := by
          apply div_le_div_of_nonneg_left h00 (by positivity)
          exact pow_le_pow_right₀ (by norm_num) hj
      _ ≤ ε / 2 := hj0'
  have := abs_add_le (∑ v ∈ sel, (μ (L0 + j) v - proj μ L0 j v))
    (∑ v ∈ sel, proj μ L0 j v - μ 0 0 / Q)
  rw [hsplit]
  calc _ = |∑ v ∈ sel, (μ (L0 + j) v - proj μ L0 j v) + (∑ v ∈ sel, proj μ L0 j v - μ 0 0 / Q)| := by
        ring_nf
    _ ≤ _ := this
    _ ≤ ε := by linarith


end AP

section RowSum

variable {ι : Type} [Fintype ι] [DecidableEq ι]

theorem pow_rowsum {M : Matrix ι ι ℝ} (hM : ∀ i j, 0 ≤ M i j) {c : ℝ} (hc : 0 ≤ c)
    (hrow : ∀ i, c ≤ ∑ j, M i j) (n : ℕ) :
    (∀ i j, 0 ≤ (M ^ n) i j) ∧ ∀ i, c ^ n ≤ ∑ j, (M ^ n) i j := by
  induction n with
  | zero =>
    refine ⟨fun i j => ?_, fun i => ?_⟩
    · simp only [pow_zero, Matrix.one_apply]; split_ifs <;> norm_num
    · simp [Matrix.one_apply]
  | succ n ih =>
    obtain ⟨h1, h2⟩ := ih
    refine ⟨fun i j => ?_, fun i => ?_⟩
    · rw [pow_succ, Matrix.mul_apply]
      exact Finset.sum_nonneg fun k _ => mul_nonneg (h1 i k) (hM k j)
    · rw [pow_succ' M n]
      have e : ∑ j, (M * M ^ n) i j = ∑ k, M i k * ∑ j, (M ^ n) k j := by
        simp_rw [Matrix.mul_apply, Finset.mul_sum]
        exact Finset.sum_comm
      rw [e]
      calc c ^ (n + 1) = c * c ^ n := by ring
        _ ≤ (∑ k, M i k) * c ^ n := mul_le_mul_of_nonneg_right (hrow i) (pow_nonneg hc n)
        _ = ∑ k, M i k * c ^ n := by rw [Finset.sum_mul]
        _ ≤ _ := Finset.sum_le_sum fun k _ =>
          mul_le_mul_of_nonneg_left (h2 k) (hM i k)

attribute [local instance] Matrix.linftyOpNormedRing Matrix.linftyOpNormedAlgebra

theorem le_of_pow_norm {A : Matrix ι ι ℂ} {c : ℝ} (hc : 0 ≤ c) (hnorm : ∀ n : ℕ, c ^ n ≤ ‖A ^ n‖)
    {r : ℝ} (hr0 : 0 ≤ r) (hr : ∀ μ ∈ spectrum ℂ A, ‖μ‖ ≤ r) : c ≤ r := by
  have hrad : spectralRadius ℂ A ≤ ENNReal.ofReal r := by
    unfold spectralRadius
    refine iSup₂_le fun μ hμ => ?_
    rw [quasispectrum_eq_spectrum_union_zero ℂ A] at hμ
    have : ‖μ‖ ≤ r := by
      rcases hμ with h | h
      · exact hr μ h
      · rw [Set.mem_singleton_iff.mp h]; simpa using hr0
    rw [← ENNReal.ofReal_coe_nnreal]
    exact ENNReal.ofReal_le_ofReal (by simpa using this)
  have hlim := spectrum.pow_nnnorm_pow_one_div_tendsto_nhds_spectralRadius A
  have hge : ∀ n : ℕ, 1 ≤ n →
      ENNReal.ofReal c ≤ (‖A ^ n‖₊ : ENNReal) ^ (1 / (n : ℝ)) := by
    intro n hn
    have hn0 : (0 : ℝ) < n := by exact_mod_cast hn
    have h : (ENNReal.ofReal c) ^ (n : ℝ) ≤ (‖A ^ n‖₊ : ENNReal) := by
      rw [ENNReal.rpow_natCast, ← ENNReal.ofReal_pow hc, ← ENNReal.ofReal_coe_nnreal]
      exact ENNReal.ofReal_le_ofReal (by simpa using hnorm n)
    calc ENNReal.ofReal c = ((ENNReal.ofReal c) ^ (n : ℝ)) ^ (1 / (n : ℝ)) := by
          rw [← ENNReal.rpow_mul]; field_simp; simp
      _ ≤ _ := ENNReal.rpow_le_rpow h (by positivity)
  have h1 : ENNReal.ofReal c ≤ spectralRadius ℂ A :=
    ge_of_tendsto hlim (Filter.eventually_atTop.2 ⟨1, hge⟩)
  exact (ENNReal.ofReal_le_ofReal_iff hr0).1 (h1.trans hrad)

theorem le_of_spectrum_bound [Nonempty ι] {M : Matrix ι ι ℝ} (hM : ∀ i j, 0 ≤ M i j) {c : ℝ}
    (hc : 0 ≤ c) (hrow : ∀ i, c ≤ ∑ j, M i j) {r : ℝ} (hr0 : 0 ≤ r)
    (hr : ∀ μ ∈ spectrum ℂ (M.map (algebraMap ℝ ℂ)), ‖μ‖ ≤ r) : c ≤ r := by
  set A : Matrix ι ι ℂ := M.map (algebraMap ℝ ℂ) with hA
  refine le_of_pow_norm hc (fun n => ?_) hr0 hr
  obtain ⟨i⟩ := ‹Nonempty ι›
  have e : A ^ n = (M ^ n).map (algebraMap ℝ ℂ) := by
    rw [hA]; exact (map_pow (algebraMap ℝ ℂ).mapMatrix M n).symm
  obtain ⟨h1, h2⟩ := pow_rowsum hM hc hrow n
  rw [e, Matrix.linfty_opNorm_def]
  refine (h2 i).trans ?_
  have : ∑ j, (M ^ n) i j = ((∑ j, ‖((M ^ n).map (algebraMap ℝ ℂ)) i j‖₊ : NNReal) : ℝ) := by
    push_cast
    refine Finset.sum_congr rfl fun j _ => ?_
    simp [Real.norm_of_nonneg (h1 i j)]
  rw [this]
  exact_mod_cast Finset.le_sup (f := fun i => ∑ j, ‖((M ^ n).map (algebraMap ℝ ℂ)) i j‖₊)
    (Finset.mem_univ i)

/-- A diagonal entry of a nonnegative matrix is at most any bound on the moduli of its
eigenvalues. -/
theorem diag_le_spectrum_bound {M : Matrix ι ι ℝ} (hM : ∀ i j, 0 ≤ M i j) (i : ι) {r : ℝ}
    (hr0 : 0 ≤ r) (hr : ∀ μ ∈ spectrum ℂ (M.map (algebraMap ℝ ℂ)), ‖μ‖ ≤ r) : M i i ≤ r := by
  set A : Matrix ι ι ℂ := M.map (algebraMap ℝ ℂ) with hA
  have hpow : ∀ n : ℕ, (∀ i j, 0 ≤ (M ^ n) i j) ∧ (M i i) ^ n ≤ (M ^ n) i i := by
    intro n
    induction n with
    | zero => refine ⟨fun a b => ?_, by simp⟩; simp only [pow_zero, Matrix.one_apply]; split_ifs <;> norm_num
    | succ n ih =>
      obtain ⟨h1, h2⟩ := ih
      refine ⟨fun a b => ?_, ?_⟩
      · rw [pow_succ, Matrix.mul_apply]
        exact Finset.sum_nonneg fun k _ => mul_nonneg (h1 a k) (hM k b)
      · rw [pow_succ' M n, show (M * M ^ n) i i = ∑ k, M i k * (M ^ n) k i from Matrix.mul_apply]
        calc M i i ^ (n + 1) = M i i * M i i ^ n := by ring
          _ ≤ M i i * (M ^ n) i i := mul_le_mul_of_nonneg_left h2 (hM i i)
          _ ≤ _ := Finset.single_le_sum (f := fun k => M i k * (M ^ n) k i)
                (fun k _ => mul_nonneg (hM i k) (h1 k i)) (Finset.mem_univ i)
  refine le_of_pow_norm (hM i i) (fun n => ?_) hr0 hr
  have e : A ^ n = (M ^ n).map (algebraMap ℝ ℂ) := by
    rw [hA]; exact (map_pow (algebraMap ℝ ℂ).mapMatrix M n).symm
  obtain ⟨h1, h2⟩ := hpow n
  rw [e, Matrix.linfty_opNorm_def]
  refine h2.trans ?_
  have : (M ^ n) i i ≤ ((∑ j, ‖((M ^ n).map (algebraMap ℝ ℂ)) i j‖₊ : NNReal) : ℝ) := by
    push_cast
    refine le_trans (le_of_eq ?_) (Finset.single_le_sum (f := fun j => ‖((M ^ n).map (algebraMap ℝ ℂ)) i j‖)
      (fun j _ => norm_nonneg _) (Finset.mem_univ i))
    simp [Real.norm_of_nonneg (h1 i i)]
  refine this.trans ?_
  exact_mod_cast Finset.le_sup (f := fun i => ∑ j, ‖((M ^ n).map (algebraMap ℝ ℂ)) i j‖₊)
    (Finset.mem_univ i)

end RowSum

theorem vecMul_nonneg' {ι : Type} [Fintype ι] {v : ι → ℝ} {M : Matrix ι ι ℝ} (hv : ∀ i, 0 ≤ v i)
    (hM : ∀ i j, 0 ≤ M i j) : ∀ j, 0 ≤ (v ᵥ* M) j := fun j =>
  Finset.sum_nonneg fun i _ => mul_nonneg (hv i) (hM i j)

section Chain

variable {ι : Type} [Fintype ι] [DecidableEq ι]

/-- Appending `K` ones to `q` multiplies the row state by `T ^ K`. -/
theorem rowState_ones (F T : Matrix (ι) (ι) ℝ) (α : ι → ℝ) {q : ℕ} (hq : 1 ≤ q)
    (K : ℕ) : rowState α F T (2 ^ K * q + (2 ^ K - 1)) = rowState α F T q ᵥ* T ^ K := by
  induction K with
  | zero => simp
  | succ K ih =>
    have hpos : 1 ≤ 2 ^ K * q + (2 ^ K - 1) := by
      have := Nat.one_le_two_pow (n := K)
      nlinarith
    have e : 2 ^ (K + 1) * q + (2 ^ (K + 1) - 1) = 2 * (2 ^ K * q + (2 ^ K - 1)) + 1 := by
      have := Nat.one_le_two_pow (n := K)
      have ha : 2 ^ K * 2 * q = 2 * (2 ^ K * q) := by ring
      rw [pow_succ]; omega
    rw [e, rowState_two_mul_add_one α F T hpos, ih, pow_succ, Matrix.vecMul_vecMul]

/-- `K` odd shortcut steps from `q` followed by `K` ones: weakness gives
`W(3^K q + 3^K - 1) ≤ W(2^K q + 2^K - 1)`. -/
theorem weak_chain (F T : Matrix (ι) (ι) ℝ) (α β : ι → ℝ)
    (hweak : ∀ n : ℕ, 2 ≤ n → rowSeries α β F T (collatzT n) ≤ rowSeries α β F T n)
    (K : ℕ) : ∀ q : ℕ, 1 ≤ q →
      rowSeries α β F T (3 ^ K * q + (3 ^ K - 1)) ≤
        rowSeries α β F T (2 ^ K * q + (2 ^ K - 1)) := by
  induction K with
  | zero => intro q hq; simp
  | succ K ih =>
    intro q hq
    have h2 := Nat.one_le_two_pow (n := K)
    have h3 := Nat.one_le_pow K 3 (by norm_num)
    have hn : collatzT (2 ^ (K + 1) * q + (2 ^ (K + 1) - 1)) =
        2 ^ K * (3 * q + 2) + (2 ^ K - 1) := by
      have e : 2 ^ (K + 1) * q + (2 ^ (K + 1) - 1) = 2 * (2 ^ K * q + 2 ^ K - 1) + 1 := by
        have ha : 2 ^ K * 2 * q = 2 * (2 ^ K * q) := by ring
        rw [pow_succ]; omega
      have hb : 2 ^ K * (3 * q + 2) = 3 * (2 ^ K * q) + 2 * 2 ^ K := by ring
      rw [e, collatzT_of_odd (by omega), hb]
      omega
    have e3 : 3 ^ (K + 1) * q + (3 ^ (K + 1) - 1) = 3 ^ K * (3 * q + 2) + (3 ^ K - 1) := by
      have ha : 3 ^ K * 3 * q = 3 * (3 ^ K * q) := by ring
      have hb : 3 ^ K * (3 * q + 2) = 3 * (3 ^ K * q) + 2 * 3 ^ K := by ring
      rw [pow_succ, hb]; omega
    have hge : 2 ≤ 2 ^ (K + 1) * q + (2 ^ (K + 1) - 1) := by
      have : 2 ^ (K + 1) ≥ 2 := by
        calc 2 ^ (K + 1) = 2 ^ K * 2 := pow_succ 2 K
          _ ≥ 2 := by omega
      nlinarith
    calc rowSeries α β F T (3 ^ (K + 1) * q + (3 ^ (K + 1) - 1))
        = rowSeries α β F T (3 ^ K * (3 * q + 2) + (3 ^ K - 1)) := by rw [e3]
      _ ≤ rowSeries α β F T (2 ^ K * (3 * q + 2) + (2 ^ K - 1)) := ih _ (by omega)
      _ = rowSeries α β F T (collatzT (2 ^ (K + 1) * q + (2 ^ (K + 1) - 1))) := by rw [hn]
      _ ≤ _ := hweak _ hge

omit [Fintype ι] [DecidableEq ι] in
theorem sum_range_pair_vec {n : ℕ} (f : ℕ → ι → ℝ) :
    ∑ u ∈ Finset.range (2 * n), f u = ∑ v ∈ Finset.range n, (f (2 * v) + f (2 * v + 1)) := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [show 2 * (n + 1) = 2 * n + 1 + 1 by ring, Finset.sum_range_succ, Finset.sum_range_succ,
      ih, Finset.sum_range_succ]
    abel

/-- The row states of the numbers of level `L` sum to `α M ^ L`, `M = F + T`. -/
theorem level_rowState (F T : Matrix (ι) (ι) ℝ) (α : ι → ℝ) (L : ℕ) :
    ∑ v ∈ Finset.range (2 ^ L), rowState α F T (2 ^ L + v) = α ᵥ* (F + T) ^ L := by
  induction L with
  | zero => simp [rowState_one]
  | succ L ih =>
    have h1 : ∀ v' : ℕ, rowState α F T (2 ^ (L + 1) + 2 * v') +
        rowState α F T (2 ^ (L + 1) + (2 * v' + 1)) =
        rowState α F T (2 ^ L + v') ᵥ* (F + T) := by
      intro v'
      have hm : 1 ≤ 2 ^ L + v' := by have := Nat.one_le_two_pow (n := L); omega
      have e1 : 2 ^ (L + 1) + 2 * v' = 2 * (2 ^ L + v') := by rw [pow_succ]; ring
      have e2 : 2 ^ (L + 1) + (2 * v' + 1) = 2 * (2 ^ L + v') + 1 := by rw [pow_succ]; ring
      rw [e1, e2, rowState_two_mul α F T hm, rowState_two_mul_add_one α F T hm,
        Matrix.vecMul_add]
    have hr : ∑ v ∈ Finset.range (2 ^ (L + 1)), rowState α F T (2 ^ (L + 1) + v) =
        ∑ v ∈ Finset.range (2 * 2 ^ L), rowState α F T (2 ^ (L + 1) + v) := by
      rw [show 2 ^ (L + 1) = 2 * 2 ^ L by ring]
    rw [hr, sum_range_pair_vec]
    simp_rw [h1]
    have hs : ∀ (f : ℕ → ι → ℝ) (n : ℕ) (X : Matrix (ι) (ι) ℝ),
        ∑ v ∈ Finset.range n, f v ᵥ* X = (∑ v ∈ Finset.range n, f v) ᵥ* X := by
      intro f n X
      ext a
      simp only [Matrix.vecMul, dotProduct, Finset.sum_apply, Finset.sum_mul]
      exact Finset.sum_comm
    rw [hs, ih, pow_succ, ← Matrix.vecMul_vecMul]

theorem rowState_nonneg {F T : Matrix (ι) (ι) ℝ} {α : ι → ℝ}
    (hF : ∀ i j, 0 ≤ F i j) (hT : ∀ i j, 0 ≤ T i j) (hα : ∀ i, 0 ≤ α i) (n : ℕ) :
    ∀ i, 0 ≤ rowState α F T n i := by
  induction n using Nat.strong_induction_on with
  | _ n ih =>
    by_cases hn : n ≤ 1
    · intro i
      have : rowState α F T n = α := by
        rcases Nat.le_one_iff_eq_zero_or_eq_one.1 hn with h | h <;> simp [rowState, abMat, h]
      rw [this]; exact hα i
    · push Not at hn
      obtain ⟨m, hm⟩ : ∃ m, n = 2 * m ∨ n = 2 * m + 1 := ⟨n / 2, by omega⟩
      have hm1 : 1 ≤ m := by omega
      have hlt : m < n := by omega
      rcases hm with rfl | rfl
      · rw [rowState_two_mul α F T hm1]
        exact vecMul_nonneg' (fun k => ih m hlt k) hF
      · rw [rowState_two_mul_add_one α F T hm1]
        exact vecMul_nonneg' (fun k => ih m hlt k) hT

theorem rowSeries_nonneg {F T : Matrix (ι) (ι) ℝ} {α β : ι → ℝ}
    (hF : ∀ i j, 0 ≤ F i j) (hT : ∀ i j, 0 ≤ T i j) (hα : ∀ i, 0 ≤ α i) (hβ : ∀ i, 0 < β i)
    (n : ℕ) : 0 ≤ rowSeries α β F T n := by
  unfold rowSeries
  simp only [dotProduct]
  exact Finset.sum_nonneg fun i _ => mul_nonneg (rowState_nonneg hF hT hα n i) (hβ i).le

/-- Class sums over level `L` are dominated by the `T ^ K`-tail of the two levels `N'` and
`N' + 1`, where `2 ^ P ≤ 3 ^ K < 2 ^ (P + 1)` and `L = N' + 1 + P`. -/
theorem class_le {F T : Matrix (ι) (ι) ℝ} {α β : ι → ℝ}
    (hF : ∀ i j, 0 ≤ F i j) (hT : ∀ i j, 0 ≤ T i j) (hα : ∀ i, 0 ≤ α i) (hβ : ∀ i, 0 < β i)
    (hweak : ∀ n : ℕ, 2 ≤ n → rowSeries α β F T (collatzT n) ≤ rowSeries α β F T n)
    {K P N' : ℕ} (hP1 : 2 ^ P ≤ 3 ^ K) (hP2 : 3 ^ K < 2 ^ (P + 1)) (hbig : 2 * 3 ^ K ≤ 2 ^ (N' + 1 + P)) :
    ∑ v ∈ (Finset.range (2 ^ (N' + 1 + P))).filter (fun v => 3 ^ K ∣ 2 ^ (N' + 1 + P) + v + 1),
        rowSeries α β F T (2 ^ (N' + 1 + P) + v) ≤
      ((α ᵥ* ((F + T) ^ N' + (F + T) ^ (N' + 1))) ᵥ* T ^ K) ⬝ᵥ β := by
  set L := N' + 1 + P with hLdef
  set S := (Finset.range (2 ^ L)).filter (fun v => 3 ^ K ∣ 2 ^ L + v + 1) with hS
  set φ : ℕ → ℕ := fun v => (2 ^ L + v + 1) / 3 ^ K - 1 with hφ
  have h3pos : 0 < 3 ^ K := by positivity
  have hapos : 0 < 2 ^ P := by positivity
  have hXL : 2 ^ L = 2 ^ (N' + 1) * 2 ^ P := by rw [hLdef, pow_add]
  -- the arithmetic of the quotient
  have harith : ∀ v ∈ S, 3 ^ K * (φ v + 1) = 2 ^ L + v + 1 ∧ 1 ≤ φ v ∧
      2 ^ N' ≤ φ v ∧ φ v < 2 ^ (N' + 2) := by
    intro v hv
    rw [hS, Finset.mem_filter, Finset.mem_range] at hv
    obtain ⟨hvlt, hdvd⟩ := hv
    obtain ⟨c, hc⟩ := hdvd
    have hcφ : φ v = c - 1 := by
      simp only [hφ]; rw [hc, Nat.mul_div_cancel_left _ h3pos]
    have hc2 : 2 ≤ c := by
      by_contra hlt
      rw [not_le] at hlt
      have : 3 ^ K * c ≤ 3 ^ K * 1 := Nat.mul_le_mul_left _ (by omega)
      omega
    have hcc : 3 ^ K * (φ v + 1) = 2 ^ L + v + 1 := by rw [hcφ, Nat.sub_add_cancel (by omega), hc]
    refine ⟨hcc, by omega, ?_, ?_⟩
    · by_contra hlt
      rw [not_le] at hlt
      have h1 : 2 ^ (N' + 1) * 2 ^ P < 3 ^ K * (φ v + 1) := by omega
      have h2 : 3 ^ K * (φ v + 1) ≤ 2 ^ (P + 1) * (φ v + 1) :=
        Nat.mul_le_mul_right _ hP2.le
      have h3 : (φ v + 1) ≤ 2 ^ N' := by omega
      have h4 : 2 ^ (P + 1) * (φ v + 1) ≤ 2 ^ (P + 1) * 2 ^ N' := Nat.mul_le_mul_left _ h3
      have h5 : 2 ^ (N' + 1) * 2 ^ P = 2 ^ (P + 1) * 2 ^ N' := by ring
      omega
    · by_contra hlt
      rw [not_lt] at hlt
      have h1 : 3 ^ K * (φ v + 1) ≤ 2 * 2 ^ L := by omega
      have h2 : 2 ^ P * (φ v + 1) ≤ 3 ^ K * (φ v + 1) := Nat.mul_le_mul_right _ hP1
      have h3 : 2 ^ P * (2 ^ (N' + 2) + 1) ≤ 2 ^ P * (φ v + 1) := Nat.mul_le_mul_left _ (by omega)
      have h5 : 2 * 2 ^ L = 2 ^ P * 2 ^ (N' + 2) := by rw [hXL]; ring
      have : 2 ^ P * (2 ^ (N' + 2) + 1) = 2 ^ P * 2 ^ (N' + 2) + 2 ^ P := by ring
      omega
  have hinj : Set.InjOn φ S := by
    intro v hv v' hv' hvv
    have h1 := (harith v hv).1
    have h2 := (harith v' hv').1
    rw [hvv] at h1
    omega
  -- termwise comparison
  have hterm : ∀ v ∈ S, rowSeries α β F T (2 ^ L + v) ≤
      rowSeries α β F T (2 ^ K * φ v + (2 ^ K - 1)) := by
    intro v hv
    obtain ⟨h1, h2, -, -⟩ := harith v hv
    have e : 2 ^ L + v = 3 ^ K * φ v + (3 ^ K - 1) := by
      have : 1 ≤ 3 ^ K := h3pos
      have e2 : 3 ^ K * (φ v + 1) = 3 ^ K * φ v + 3 ^ K := by ring
      omega
    rw [e]
    exact weak_chain F T α β hweak K (φ v) h2
  have hnonneg : ∀ n, 0 ≤ rowSeries α β F T n := rowSeries_nonneg hF hT hα hβ
  -- identify the tail value
  have hval : ∀ q, 1 ≤ q → rowSeries α β F T (2 ^ K * q + (2 ^ K - 1)) =
      (rowState α F T q ᵥ* T ^ K) ⬝ᵥ β := by
    intro q hq
    unfold rowSeries; rw [rowState_ones F T α hq K]
  have hlin : ∀ (z : ℕ → ι → ℝ) (A : Finset ℕ),
      ∑ q ∈ A, (z q ᵥ* T ^ K) ⬝ᵥ β = ((∑ q ∈ A, z q) ᵥ* T ^ K) ⬝ᵥ β := by
    intro z A
    have e : ∀ x : ι → ℝ, (x ᵥ* T ^ K) ⬝ᵥ β = x ⬝ᵥ (T ^ K *ᵥ β) := fun x => by
      rw [Matrix.dotProduct_mulVec]
    simp_rw [e]
    simp only [dotProduct, Finset.sum_apply, Finset.sum_mul]
    exact Finset.sum_comm
  calc ∑ v ∈ S, rowSeries α β F T (2 ^ L + v)
      ≤ ∑ v ∈ S, rowSeries α β F T (2 ^ K * φ v + (2 ^ K - 1)) := Finset.sum_le_sum hterm
    _ = ∑ q ∈ S.image φ, rowSeries α β F T (2 ^ K * q + (2 ^ K - 1)) :=
        (Finset.sum_image (f := fun q => rowSeries α β F T (2 ^ K * q + (2 ^ K - 1))) hinj).symm
    _ ≤ ∑ q ∈ Finset.Ico (2 ^ N') (2 ^ (N' + 2)), rowSeries α β F T (2 ^ K * q + (2 ^ K - 1)) := by
        refine Finset.sum_le_sum_of_subset_of_nonneg ?_ (fun _ _ _ => hnonneg _)
        intro q hq
        obtain ⟨v, hv, rfl⟩ := Finset.mem_image.1 hq
        obtain ⟨-, -, h3, h4⟩ := harith v hv
        exact Finset.mem_Ico.2 ⟨h3, h4⟩
    _ = ∑ q ∈ Finset.Ico (2 ^ N') (2 ^ (N' + 2)), (rowState α F T q ᵥ* T ^ K) ⬝ᵥ β := by
        refine Finset.sum_congr rfl fun q hq => ?_
        exact hval q (le_trans (Nat.one_le_two_pow) (Finset.mem_Ico.1 hq).1)
    _ = ((∑ q ∈ Finset.Ico (2 ^ N') (2 ^ (N' + 2)), rowState α F T q) ᵥ* T ^ K) ⬝ᵥ β :=
        hlin _ _
    _ = _ := by
        congr 2
        rw [Finset.sum_Ico_eq_sum_range, show 2 ^ (N' + 2) - 2 ^ N' = 2 ^ N' + 2 ^ (N' + 1) by
          rw [pow_succ, pow_succ]; omega, Finset.sum_range_add]
        have e1 := level_rowState F T α N'
        have e2 := level_rowState F T α (N' + 1)
        have e3 : ∀ k, 2 ^ N' + (2 ^ N' + k) = 2 ^ (N' + 1) + k := fun k => by rw [pow_succ]; omega
        simp_rw [e3]
        rw [e1, e2, Matrix.vecMul_add]

end Chain


section Graph

variable {ι : Type} [Fintype ι] [DecidableEq ι]

/-- Reachability along positive entries of `M`. -/
def Rch (M : Matrix ι ι ℝ) : ι → ι → Prop := Relation.ReflTransGen (fun a b => 0 < M a b)

omit [Fintype ι] [DecidableEq ι] in
theorem exists_pos_of_sum_pos {s : Finset ι} {f : ι → ℝ} (h : 0 < ∑ k ∈ s, f k) :
    ∃ k ∈ s, 0 < f k := by
  by_contra hc
  push Not at hc
  have := Finset.sum_nonpos hc
  linarith

theorem rch_of_wp {F T : Matrix ι ι ℝ} (hF : NN F) (hT : NN T) {w : List Bool} {i j : ι}
    (h : 0 < wp F T w i j) : Rch (F + T) i j := by
  induction w generalizing i with
  | nil =>
    simp only [wp_nil, Matrix.one_apply] at h
    split_ifs at h with hij
    · subst hij; exact Relation.ReflTransGen.refl
    · exact absurd h (lt_irrefl 0)
  | cons b w ih =>
    rw [wp_cons, Matrix.mul_apply] at h
    obtain ⟨k, -, hk⟩ := exists_pos_of_sum_pos h
    have hb : NN (if b then T else F) := by cases b <;> simpa
    have h1 : 0 < (if b then T else F) i k := by
      rcases (hb i k).lt_or_eq with h' | h'
      · exact h'
      · rw [← h', zero_mul] at hk; exact absurd hk (lt_irrefl 0)
    have h2 : 0 < wp F T w k j := by
      rcases (wp_nn hF hT w k j).lt_or_eq with h' | h'
      · exact h'
      · rw [← h', mul_zero] at hk; exact absurd hk (lt_irrefl 0)
    have h3 : 0 < (F + T) i k := by
      rw [Matrix.add_apply]
      cases b
      · simp at h1; linarith [hT i k]
      · simp at h1; linarith [hF i k]
    exact Relation.ReflTransGen.head h3 (ih h2)

theorem wp_of_rch {F T : Matrix ι ι ℝ} (hF : NN F) (hT : NN T) {i j : ι}
    (h : Rch (F + T) i j) : ∃ w, 0 < wp F T w i j := by
  induction h with
  | refl => exact ⟨[], by simp⟩
  | @tail b c _ hbc ih =>
    obtain ⟨w, hw⟩ := ih
    have hx : ∃ x : Bool, 0 < (if x then T else F) b c := by
      rw [Matrix.add_apply] at hbc
      by_cases hFp : 0 < F b c
      · exact ⟨false, by simpa using hFp⟩
      · exact ⟨true, by simp; linarith [hF b c, not_lt.1 hFp]⟩
    obtain ⟨x, hx⟩ := hx
    refine ⟨w ++ [x], ?_⟩
    rw [wp_append, wp_singleton, Matrix.mul_apply]
    calc (0 : ℝ) < wp F T w i b * (if x then T else F) b c := mul_pos hw hx
      _ ≤ _ := Finset.single_le_sum (f := fun k => wp F T w i k * (if x then T else F) k c)
          (fun k _ => mul_nonneg (wp_nn hF hT w i k) (by cases x <;> simp [hF k c, hT k c]))
          (Finset.mem_univ b)

theorem wp_le_pow {F T : Matrix ι ι ℝ} (hF : NN F) (hT : NN T) (w : List Bool) (i j : ι) :
    wp F T w i j ≤ ((F + T) ^ w.length) i j := by
  induction w generalizing i with
  | nil => simp
  | cons b w ih =>
    rw [wp_cons, List.length_cons, pow_succ', Matrix.mul_apply, Matrix.mul_apply]
    refine Finset.sum_le_sum fun k _ => ?_
    have hb : (if b then T else F) i k ≤ (F + T) i k := by
      rw [Matrix.add_apply]; cases b <;> simp [hF i k, hT i k]
    exact mul_le_mul hb (ih k) (wp_nn hF hT w k j) ((hF.add hT) i k)

end Graph

section Internal

variable {ι : Type} [Fintype ι] [DecidableEq ι] {F T : Matrix ι ι ℝ} {ρ : ℝ}

/-- The diagonal entries of a word product are bounded by the periodic bound. -/
theorem diag_wp_le (hF : NN F) (hT : NN T) (hρ : 0 ≤ ρ)
    (hPB : ∀ v : List Bool, v ≠ [] → ∀ μ ∈ spectrum ℂ (cx (wp F T v)), ‖μ‖ ≤ (ρ / 2) ^ v.length)
    (u : List Bool) (i : ι) : wp F T u i i ≤ (ρ / 2) ^ u.length := by
  rcases eq_or_ne u [] with rfl | hu
  · simp
  · exact diag_le_spectrum_bound (wp_nn hF hT u) i (by positivity) (hPB u hu)

/-- Internal entries are bounded by the periodic bound: `(A_w)_{ij} ≤ C (ρ/2)^|w|` when `j`
reaches `i`. -/
theorem internal_bound (hF : NN F) (hT : NN T) (hρ : 0 < ρ)
    (hPB : ∀ v : List Bool, v ≠ [] → ∀ μ ∈ spectrum ℂ (cx (wp F T v)), ‖μ‖ ≤ (ρ / 2) ^ v.length)
    {i j : ι} (h : Rch (F + T) j i) : ∃ C : ℝ, 0 ≤ C ∧ ∀ w, wp F T w i j ≤ C * (ρ / 2) ^ w.length := by
  obtain ⟨r, hr⟩ := wp_of_rch hF hT h
  refine ⟨(ρ / 2) ^ r.length / wp F T r j i, by positivity, fun w => ?_⟩
  have h1 : wp F T w i j * wp F T r j i ≤ wp F T (w ++ r) i i := by
    rw [wp_append, Matrix.mul_apply]
    exact Finset.single_le_sum (f := fun k => wp F T w i k * wp F T r k i)
      (fun k _ => mul_nonneg (wp_nn hF hT w i k) (wp_nn hF hT r k i)) (Finset.mem_univ j)
  have h2 := diag_wp_le hF hT hρ.le hPB (w ++ r) i
  rw [List.length_append, pow_add] at h2
  rw [div_mul_eq_mul_div, le_div_iff₀ hr]
  nlinarith

end Internal


section ClassVector

variable {ι : Type} [Fintype ι] [DecidableEq ι]

/-- From a nonnegative left eigenvector for `ρ`, an upstream-minimal class `P` of its support
and a nonnegative vector `z` supported on `P`, satisfying `M z ≥ ρ z`, with `M z = ρ z` on
everything reachable from `P`, and pairing positively with the eigenvector. -/
theorem class_vector {M : Matrix ι ι ℝ} (hM : NN M) {ρ : ℝ} (hρ : 0 < ρ) {φ : ι → ℝ}
    (hφ : ∀ i, 0 ≤ φ i) (hφ0 : φ ≠ 0) (heig : φ ᵥ* M = ρ • φ) :
    ∃ (P : ι → Prop) (z : ι → ℝ), (∀ i, 0 ≤ z i) ∧ 0 < φ ⬝ᵥ z ∧
      (∀ i, ρ * z i ≤ (M *ᵥ z) i) ∧ (∀ j, z j ≠ 0 → P j) ∧
      (∀ i j, P i → P j → Rch M j i) ∧ (∀ i k, P i → Rch M i k → (M *ᵥ z) k = ρ * z k) := by
  classical
  have heig' : ∀ c, ∑ a, φ a * M a c = ρ * φ c := fun c => by
    have := congrFun heig c
    simpa [Matrix.vecMul, dotProduct] using this
  set s := Finset.univ.filter (fun i => 0 < φ i) with hs
  have hsne : s.Nonempty := by
    obtain ⟨i, hi⟩ := Function.ne_iff.1 hφ0
    exact ⟨i, by simp [hs]; exact lt_of_le_of_ne (hφ i) (Ne.symm hi)⟩
  set anc : ι → Finset ι := fun i => Finset.univ.filter (fun k => Rch M k i) with hanc
  obtain ⟨i0, hi0s, hmin⟩ := s.exists_min_image (fun i => (anc i).card) hsne
  have hi0 : 0 < φ i0 := by simpa [hs] using hi0s
  have hminimal : ∀ k, 0 < φ k → Rch M k i0 → Rch M i0 k := by
    intro k hk hki0
    have hsub : anc k ⊆ anc i0 := by
      intro j hj
      simp only [hanc, Finset.mem_filter, Finset.mem_univ, true_and] at hj ⊢
      exact hj.trans hki0
    have hcard := hmin k (by simp [hs, hk])
    have heq := Finset.eq_of_subset_of_card_le hsub hcard
    have : i0 ∈ anc k := by
      rw [heq]; simp [hanc]; exact Relation.ReflTransGen.refl
    simpa [hanc] using this
  set P : ι → Prop := fun j => Rch M i0 j ∧ Rch M j i0 with hP
  have hφpos : ∀ j, Rch M i0 j → 0 < φ j := by
    intro j h
    induction h with
    | refl => exact hi0
    | @tail b c _ hbc ih =>
      have h1 := heig' c
      have h2 : φ b * M b c ≤ ∑ a, φ a * M a c :=
        Finset.single_le_sum (f := fun a => φ a * M a c) (fun a _ => mul_nonneg (hφ a) (hM a c))
          (Finset.mem_univ b)
      have h3 : 0 < φ b * M b c := mul_pos ih hbc
      by_contra hc
      push Not at hc
      nlinarith
  -- the restricted left eigenvector
  let D := {j // P j}
  let MD : Matrix D D ℝ := fun a b => M a.1 b.1
  let φD : D → ℝ := fun a => φ a.1
  have hsubsum : ∀ (f : ι → ℝ), (∀ k, f k ≠ 0 → P k) → ∑ a : D, f a.1 = ∑ k, f k := by
    intro f hf
    have h1 : ∑ k ∈ Finset.univ.filter P, f k = ∑ a : D, f a.1 :=
      Finset.sum_subtype _ (by simp) f
    rw [← h1, Finset.sum_filter_of_ne]
    intro k _ hk
    exact hf k hk
  have hφD : φD ᵥ* MD = ρ • φD := by
    funext b
    simp only [Matrix.vecMul, dotProduct, Pi.smul_apply, smul_eq_mul, MD, φD]
    rw [hsubsum (fun k => φ k * M k b.1), heig' b.1]
    intro k hk
    have hk1 : 0 < φ k := lt_of_le_of_ne (hφ k) (fun h => hk (by rw [← h, zero_mul]))
    have hk2 : 0 < M k b.1 := lt_of_le_of_ne (hM k b.1) (fun h => hk (by rw [← h, mul_zero]))
    have hki0 : Rch M k i0 := Relation.ReflTransGen.head hk2 b.2.2
    exact ⟨hminimal k hk1 hki0, hki0⟩
  have hφD0 : φD ≠ 0 := by
    intro h
    have := congrFun h ⟨i0, Relation.ReflTransGen.refl, Relation.ReflTransGen.refl⟩
    simp [φD] at this
    linarith
  have hdet : (MD - ρ • (1 : Matrix D D ℝ)).det = 0 := by
    refine Matrix.exists_vecMul_eq_zero_iff.1 ⟨φD, hφD0, ?_⟩
    rw [Matrix.vecMul_sub, hφD, Matrix.vecMul_smul, Matrix.vecMul_one, sub_self]
  obtain ⟨y, hy0, hy⟩ := Matrix.exists_mulVec_eq_zero_iff.2 hdet
  have hy' : MD *ᵥ y = ρ • y := by
    rw [Matrix.sub_mulVec, Matrix.smul_mulVec, Matrix.one_mulVec, sub_eq_zero] at hy
    exact hy
  set y' : D → ℝ := fun a => |y a| with hy'def
  have hge : ∀ a, ρ * y' a ≤ (MD *ᵥ y') a := by
    intro a
    have h1 := congrFun hy' a
    simp only [Pi.smul_apply, smul_eq_mul] at h1
    calc ρ * y' a = |(MD *ᵥ y) a| := by rw [h1, abs_mul, abs_of_pos hρ]
      _ ≤ ∑ b, |MD a b * y b| := Finset.abs_sum_le_sum_abs _ _
      _ = (MD *ᵥ y') a := by
          simp only [Matrix.mulVec, dotProduct, hy'def]
          refine Finset.sum_congr rfl fun b _ => ?_
          rw [abs_mul, abs_of_nonneg (hM _ _)]
  have heq : ∀ a, (MD *ᵥ y') a = ρ * y' a := by
    have hsum : ∑ a, φD a * ((MD *ᵥ y') a - ρ * y' a) = 0 := by
      have e1 : ∑ a, φD a * (MD *ᵥ y') a = ∑ a, (φD ᵥ* MD) a * y' a := by
        have := Matrix.dotProduct_mulVec φD MD y'
        simpa [dotProduct] using this
      simp only [mul_sub, Finset.sum_sub_distrib, e1, hφD, Pi.smul_apply, smul_eq_mul]
      rw [sub_eq_zero]
      exact Finset.sum_congr rfl fun a _ => by ring
    have hnn : ∀ a ∈ Finset.univ, 0 ≤ φD a * ((MD *ᵥ y') a - ρ * y' a) :=
      fun a _ => mul_nonneg (hφ _) (by linarith [hge a])
    intro a
    have := (Finset.sum_eq_zero_iff_of_nonneg hnn).1 hsum a (Finset.mem_univ a)
    have hpos : 0 < φD a := hφpos a.1 a.2.1
    rcases mul_eq_zero.1 this with h | h
    · linarith
    · linarith
  -- the extended vector
  set z : ι → ℝ := fun i => if h : P i then |y ⟨i, h⟩| else 0 with hz
  have hz0 : ∀ i, 0 ≤ z i := fun i => by simp only [hz]; split_ifs <;> simp
  have hzP : ∀ j, z j ≠ 0 → P j := fun j hj => by
    by_contra hc; exact hj (by simp [hz, hc])
  have hzD : ∀ a : D, z a.1 = y' a := fun a => by simp [hz, hy'def, a.2]
  have hMz : ∀ k, P k → (M *ᵥ z) k = ρ * z k := by
    intro k hk
    have e : (M *ᵥ z) k = (MD *ᵥ y') ⟨k, hk⟩ := by
      simp only [Matrix.mulVec, dotProduct, MD]
      rw [← hsubsum (fun j => M k j * z j) (fun j hj => hzP j (fun h => hj (by rw [h, mul_zero])))]
      exact Finset.sum_congr rfl fun b _ => by rw [hzD b]
    rw [e, heq, ← hzD ⟨k, hk⟩]
  have hreachP : ∀ i k, P i → Rch M i k → (M *ᵥ z) k = ρ * z k := by
    intro i k hi hik
    by_cases hk : P k
    · exact hMz k hk
    · have hzk : z k = 0 := by simp [hz, hk]
      rw [hzk, mul_zero]
      simp only [Matrix.mulVec, dotProduct]
      refine Finset.sum_eq_zero fun j _ => ?_
      by_contra hne
      have hj1 : 0 < M k j := lt_of_le_of_ne (hM k j) (fun h => hne (by rw [← h, zero_mul]))
      have hj2 : z j ≠ 0 := fun h => hne (by rw [h, mul_zero])
      have hPj := hzP j hj2
      exact hk ⟨hi.1.trans hik, Relation.ReflTransGen.head hj1 hPj.2⟩
  refine ⟨P, z, hz0, ?_, ?_, hzP, fun i j hi hj => hj.2.trans hi.1, hreachP⟩
  · obtain ⟨a, ha⟩ := Function.ne_iff.1 hy0
    have hpos : 0 < φ a.1 * z a.1 := by
      rw [hzD a]
      exact mul_pos (hφpos a.1 a.2.1) (abs_pos.2 ha)
    calc (0 : ℝ) < φ a.1 * z a.1 := hpos
      _ ≤ φ ⬝ᵥ z := Finset.single_le_sum (f := fun i => φ i * z i)
          (fun i _ => mul_nonneg (hφ i) (hz0 i)) (Finset.mem_univ a.1)
  · intro i
    by_cases hi : P i
    · rw [hMz i hi]
    · have hzi : z i = 0 := by simp [hz, hi]
      rw [hzi, mul_zero]
      exact Finset.sum_nonneg fun j _ => mul_nonneg (hM i j) (hz0 j)

end ClassVector


section Cesaro

/-- A nonnegative sequence with divergent partial sums and subexponential growth has
arbitrarily late terms that are small relative to the preceding partial sum. -/
theorem cesaro_select {a : ℕ → ℝ} (hnn : ∀ m, 0 ≤ a m)
    (hgrow : ∀ σ : ℝ, 1 < σ → ∃ C : ℝ, ∀ m, a m ≤ C * σ ^ m)
    (hunb : ∀ B : ℝ, ∃ X, B < ∑ m ∈ Finset.range X, a m) {ε : ℝ} (hε : 0 < ε) (X0 : ℕ) (B : ℝ) :
    ∃ X, X0 ≤ X ∧ B ≤ ∑ m ∈ Finset.range X, a m ∧ a X ≤ ε * ∑ m ∈ Finset.range X, a m := by
  set S : ℕ → ℝ := fun X => ∑ m ∈ Finset.range X, a m with hS
  have hmono : Monotone S := fun X Y hXY =>
    Finset.sum_le_sum_of_subset_of_nonneg (Finset.range_mono hXY) fun m _ _ => hnn m
  obtain ⟨X1, hX1⟩ := hunb (max B 0 + 1)
  set Y := max X0 X1 with hY
  have hSY : max B 0 + 1 < S Y := lt_of_lt_of_le hX1 (hmono (le_max_right _ _))
  by_contra hc
  push Not at hc
  have hbig : ∀ k, a (Y + k) > ε * S (Y + k) := fun k =>
    hc (Y + k) (le_trans (le_max_left _ _) (Nat.le_add_right _ _))
      (le_trans (by linarith [le_max_left B 0]) (hmono (Nat.le_add_right Y k)))
  have hgeo : ∀ k, (1 + ε) ^ k * S Y ≤ S (Y + k) := by
    intro k
    induction k with
    | zero => simp
    | succ k ih =>
      have : S (Y + (k + 1)) = S (Y + k) + a (Y + k) := by
        simp only [hS]; rw [← add_assoc, Finset.sum_range_succ]
      rw [this, pow_succ]
      nlinarith [hbig k]
  obtain ⟨C, hC⟩ := hgrow (1 + ε / 2) (by linarith)
  have hr : 1 < (1 + ε) / (1 + ε / 2) := by rw [one_lt_div (by linarith)]; linarith
  obtain ⟨k, hk⟩ := pow_unbounded_of_one_lt (C * (1 + ε / 2) ^ Y / (ε * S Y) + 1) hr
  have h1 := hbig k
  have h2 := hC (Y + k)
  have h3 := hgeo k
  have hSY0 : 0 < S Y := by linarith [le_max_right B 0]
  have hp : 0 < (1 + ε / 2) ^ k := by positivity
  rw [div_pow, lt_div_iff₀ hp] at hk
  have h4 : ε * ((1 + ε) ^ k * S Y) < C * (1 + ε / 2) ^ Y * (1 + ε / 2) ^ k := by
    calc ε * ((1 + ε) ^ k * S Y) ≤ ε * S (Y + k) := mul_le_mul_of_nonneg_left h3 hε.le
      _ < a (Y + k) := h1
      _ ≤ C * (1 + ε / 2) ^ (Y + k) := h2
      _ = _ := by rw [pow_add]; ring
  have h5 : (C * (1 + ε / 2) ^ Y / (ε * S Y) + 1) * (1 + ε / 2) ^ k * (ε * S Y) <
      (1 + ε) ^ k * (ε * S Y) := mul_lt_mul_of_pos_right hk (by positivity)
  have h6 : (C * (1 + ε / 2) ^ Y / (ε * S Y)) * (ε * S Y) = C * (1 + ε / 2) ^ Y := by
    field_simp
  nlinarith [mul_pos hp (mul_pos hε hSY0)]

/-- A sequence in the standard simplex that is asymptotically a left eigenvector has a
cluster point that is a left eigenvector, and the sequence comes arbitrarily close to it
arbitrarily late. -/
theorem eigen_limit {ι : Type} [Fintype ι] {M : Matrix ι ι ℝ} {ρ : ℝ} {x : ℕ → ι → ℝ}
    (hx : ∀ k i, 0 ≤ x k i) (hs : ∀ k, ∑ i, x k i = 1)
    (happrox : ∀ ε > 0, ∃ k0, ∀ k, k0 ≤ k → ∀ j, |(x k ᵥ* M) j - ρ * x k j| ≤ ε) :
    ∃ φ : ι → ℝ, (∀ i, 0 ≤ φ i) ∧ ∑ i, φ i = 1 ∧ φ ᵥ* M = ρ • φ ∧
      ∀ ε > 0, ∀ k0, ∃ k, k0 ≤ k ∧ ∀ i, |x k i - φ i| ≤ ε := by
  have hmem : ∀ k, x k ∈ Set.pi Set.univ (fun _ : ι => Set.Icc (0 : ℝ) 1) := by
    intro k i _
    refine ⟨hx k i, ?_⟩
    rw [← hs k]
    exact Finset.single_le_sum (f := fun i => x k i) (fun i _ => hx k i) (Finset.mem_univ i)
  obtain ⟨φ, hφ, ψ, hψ, hlim⟩ :=
    (isCompact_univ_pi (fun _ : ι => isCompact_Icc (a := (0 : ℝ)) (b := 1))).tendsto_subseq hmem
  have hlim' : ∀ i, Filter.Tendsto (fun k => x (ψ k) i) Filter.atTop (nhds (φ i)) :=
    fun i => tendsto_pi_nhds.1 hlim i
  have hφ1 : ∑ i, φ i = 1 := by
    have hA : Filter.Tendsto (fun k => ∑ i, x (ψ k) i) Filter.atTop (nhds (∑ i, φ i)) :=
      tendsto_finsetSum _ fun i _ => hlim' i
    have hB : Filter.Tendsto (fun k => ∑ i, x (ψ k) i) Filter.atTop (nhds 1) := by
      simp only [hs]; exact tendsto_const_nhds
    exact tendsto_nhds_unique hA hB
  refine ⟨φ, fun i => (hφ i (Set.mem_univ i)).1, hφ1, ?_, ?_⟩
  · funext j
    have hA : Filter.Tendsto (fun k => (x (ψ k) ᵥ* M) j - ρ * x (ψ k) j) Filter.atTop
        (nhds ((φ ᵥ* M) j - ρ * φ j)) := by
      simp only [Matrix.vecMul, dotProduct]
      exact (tendsto_finsetSum _ fun i _ => (hlim' i).mul_const _).sub ((hlim' j).const_mul ρ)
    have hB : Filter.Tendsto (fun k => (x (ψ k) ᵥ* M) j - ρ * x (ψ k) j) Filter.atTop
        (nhds 0) := by
      rw [Metric.tendsto_atTop]
      intro ε hε
      obtain ⟨k0, hk0⟩ := happrox (ε / 2) (by positivity)
      refine ⟨k0, fun k hk => ?_⟩
      rw [Real.dist_eq, sub_zero]
      exact lt_of_le_of_lt (hk0 (ψ k) (le_trans hk (hψ.id_le k)) j) (by linarith)
    have := tendsto_nhds_unique hA hB
    simp only [Pi.smul_apply, smul_eq_mul]
    linarith
  · intro ε hε k0
    have hev : ∀ᶠ k in Filter.atTop, ∀ i, |x (ψ k) i - φ i| ≤ ε := by
      rw [Filter.eventually_all]
      intro i
      have := (Metric.tendsto_atTop.1 (hlim' i)) ε hε
      obtain ⟨N, hN⟩ := this
      exact Filter.eventually_atTop.2 ⟨N, fun k hk => (hN k hk).le⟩
    obtain ⟨N, hN⟩ := Filter.eventually_atTop.1 hev
    exact ⟨ψ (max N k0), le_trans (le_max_right _ _) (hψ.id_le _), hN _ (le_max_left _ _)⟩

end Cesaro


section Lower

/-- The residue condition `Q ∣ X + v` as a congruence of `v`. -/
theorem modEq_iff_dvd_add {Q : ℕ} (hQ : 0 < Q) (X v : ℕ) :
    v ≡ (Q - X % Q) % Q [MOD Q] ↔ Q ∣ X + v := by
  rw [Nat.ModEq, Nat.mod_mod, Nat.dvd_iff_mod_eq_zero, Nat.add_mod]
  have hx : X % Q < Q := Nat.mod_lt _ hQ
  have hy : v % Q < Q := Nat.mod_lt _ hQ
  set x := X % Q
  set y := v % Q
  rcases Nat.eq_zero_or_pos x with h0 | hpos
  · rw [h0, Nat.sub_zero, Nat.mod_self, zero_add, Nat.mod_eq_of_lt hy]
  · rw [Nat.mod_eq_of_lt (by omega : Q - x < Q)]
    constructor
    · intro h
      rw [h, show x + (Q - x) = Q by omega, Nat.mod_self]
    · intro h
      by_cases hlt : x + y < Q
      · rw [Nat.mod_eq_of_lt hlt] at h; omega
      · have h2 : (x + y) % Q = x + y - Q := by
          rw [Nat.mod_eq_sub_mod (by omega), Nat.mod_eq_of_lt (by omega)]
        omega

theorem sum_range_mul_split {M : Type} [AddCommMonoid M] (f : ℕ → M) (a b : ℕ) :
    ∑ v ∈ Finset.range (a * b), f v = ∑ p ∈ Finset.range a, ∑ v ∈ Finset.range b, f (p * b + v) := by
  induction a with
  | zero => simp
  | succ a ih => rw [add_mul, one_mul, Finset.sum_range_add, ih, Finset.sum_range_succ]

variable {ι : Type} [Fintype ι] [DecidableEq ι] {F T : Matrix ι ι ℝ} {ρ : ℝ}

/-- Equidistribution of the continuation measures from each state: every residue class
modulo `Q` receives at least half its share. -/
theorem per_state_lower (hF : NN F) (hT : NN T) (hρ : 0 < ρ)
    (hPB : ∀ v : List Bool, v ≠ [] → ∀ μ ∈ spectrum ℂ (cx (wp F T v)), ‖μ‖ ≤ (ρ / 2) ^ v.length)
    {P : ι → Prop} {z : ι → ℝ} (hz0 : ∀ i, 0 ≤ z i) (hzP : ∀ j, z j ≠ 0 → P j)
    (hPR : ∀ i j, P i → P j → Rch (F + T) j i)
    (hcons : ∀ i k, P i → Rch (F + T) i k → ((F + T) *ᵥ z) k = ρ * z k)
    {Q : ℕ} (hQ : 0 < Q) (i : ι) :
    ∃ L1 : ℕ, ∀ L, L1 ≤ L → ∀ a : ℕ, z i / (2 * Q) ≤
      ∑ v ∈ (Finset.range (2 ^ L)).filter (fun v => v ≡ a [MOD Q]),
        (wp F T (natWord L v) *ᵥ z) i / ρ ^ L := by
  classical
  have hnnw : ∀ w, ∀ j, 0 ≤ (wp F T w *ᵥ z) j := fun w j =>
    Finset.sum_nonneg fun k _ => mul_nonneg (wp_nn hF hT w j k) (hz0 k)
  have hsum_nn : ∀ L a, 0 ≤ ∑ v ∈ (Finset.range (2 ^ L)).filter (fun v => v ≡ a [MOD Q]),
      (wp F T (natWord L v) *ᵥ z) i / ρ ^ L := fun L a =>
    Finset.sum_nonneg fun v _ => div_nonneg (hnnw _ i) (by positivity)
  by_cases hzi : z i = 0
  · exact ⟨0, fun L _ a => by rw [hzi, zero_div]; exact hsum_nn L a⟩
  have hPi : P i := hzP i hzi
  have hzpos : 0 < z i := lt_of_le_of_ne (hz0 i) (Ne.symm hzi)
  set μ : ℕ → ℕ → ℝ := fun L v => (wp F T (natWord L v) *ᵥ z) i / ρ ^ L with hμ
  have hadd : ∀ L v, μ (L + 1) (2 * v) + μ (L + 1) (2 * v + 1) = μ L v := by
    intro L v
    simp only [hμ, natWord_two_mul, natWord_two_mul_add_one, wp_append, wp_singleton,
      Bool.false_eq_true, ↓reduceIte]
    rw [← add_div, ← Pi.add_apply, ← Matrix.add_mulVec, ← Matrix.mul_add, ← Matrix.mulVec_mulVec]
    have e : (wp F T (natWord L v) *ᵥ ((F + T) *ᵥ z)) i = ρ * (wp F T (natWord L v) *ᵥ z) i := by
      simp only [Matrix.mulVec, dotProduct]
      rw [Finset.mul_sum]
      refine Finset.sum_congr rfl fun k _ => ?_
      rcases (wp_nn hF hT (natWord L v) i k).lt_or_eq with h | h
      · have := hcons i k hPi (rch_of_wp hF hT h)
        simp only [Matrix.mulVec, dotProduct] at this
        rw [this]; ring
      · rw [← h]; ring
    rw [e, pow_succ]
    field_simp
  have hnn : ∀ L v, 0 ≤ μ L v := fun L v => div_nonneg (hnnw _ i) (by positivity)
  have hC : ∀ j, ∃ C : ℝ, 0 ≤ C ∧ (z j ≠ 0 → ∀ w, wp F T w i j ≤ C * (ρ / 2) ^ w.length) := by
    intro j
    by_cases hj : z j = 0
    · exact ⟨0, le_rfl, fun h => absurd hj h⟩
    · obtain ⟨C, hC0, hC⟩ := internal_bound hF hT hρ hPB (hPR i j hPi (hzP j hj))
      exact ⟨C, hC0, fun _ => hC⟩
  choose C hC0 hCb using hC
  have hdom : ∀ L v, μ L v ≤ (∑ j, C j * z j) / 2 ^ L := by
    intro L v
    simp only [hμ]
    rw [div_le_div_iff₀ (by positivity) (by positivity)]
    have h1 : (wp F T (natWord L v) *ᵥ z) i ≤ (∑ j, C j * z j) * (ρ / 2) ^ L := by
      simp only [Matrix.mulVec, dotProduct, Finset.sum_mul]
      refine Finset.sum_le_sum fun j _ => ?_
      by_cases hj : z j = 0
      · rw [hj]; simp
      · have := hCb j hj (natWord L v)
        rw [natWord_length] at this
        nlinarith [hz0 j]
    have h2 : (ρ / 2) ^ L * 2 ^ L = ρ ^ L := by rw [← mul_pow]; congr 1; ring
    calc (wp F T (natWord L v) *ᵥ z) i * 2 ^ L ≤ (∑ j, C j * z j) * (ρ / 2) ^ L * 2 ^ L :=
          mul_le_mul_of_nonneg_right h1 (by positivity)
      _ = _ := by rw [mul_assoc, h2]
  have hε : 0 < z i / (2 * Q) := by positivity
  obtain ⟨L1, hL1⟩ := ap_finitary hadd hnn hdom hQ hε
  refine ⟨L1, fun L hL a => ?_⟩
  have h := hL1 L hL a
  have h00 : μ 0 0 = z i := by simp [hμ, natWord]
  rw [h00, abs_le] at h
  have hQ' : (0 : ℝ) < Q := by exact_mod_cast hQ
  have : z i / Q - z i / (2 * Q) = z i / (2 * Q) := by field_simp; ring
  simp only [hμ] at h
  linarith [h.1]

end Lower


section Lower2

variable {ι : Type} [Fintype ι] [DecidableEq ι] {F T : Matrix ι ι ℝ} {ρ : ℝ}

omit [DecidableEq ι] in
theorem term_lower {x z β : ι → ℝ} {B : Matrix ι ι ℝ} (hx : ∀ i, 0 ≤ x i) (hB : NN B) {c : ℝ}
    (hcz : ∀ i, c * z i ≤ β i) : c * (x ⬝ᵥ (B *ᵥ z)) ≤ x ⬝ᵥ (B *ᵥ β) := by
  simp only [dotProduct, Matrix.mulVec, Finset.mul_sum]
  refine Finset.sum_le_sum fun i _ => Finset.sum_le_sum fun j _ => ?_
  calc c * (x i * (B i j * z j)) = x i * (B i j * (c * z j)) := by ring
    _ ≤ x i * (B i j * β j) :=
        mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_left (hcz j) (hB i j)) (hx i)

/-- The class sums over level `m + n` with residue `-1` modulo `Q` dominate a fixed fraction
`1 / (2 Q)` of the `z`-weighted mass at level `m`, once the continuation length `n` is large. -/
theorem class_lower {α β : ι → ℝ} (hF : NN F) (hT : NN T) (hα : ∀ i, 0 ≤ α i) (hρ : 0 < ρ)
    (hPB : ∀ v : List Bool, v ≠ [] → ∀ μ ∈ spectrum ℂ (cx (wp F T v)), ‖μ‖ ≤ (ρ / 2) ^ v.length)
    {P : ι → Prop} {z : ι → ℝ} (hz0 : ∀ i, 0 ≤ z i) (hzP : ∀ j, z j ≠ 0 → P j)
    (hPR : ∀ i j, P i → P j → Rch (F + T) j i)
    (hcons : ∀ i k, P i → Rch (F + T) i k → ((F + T) *ᵥ z) k = ρ * z k)
    {c : ℝ} (hcz : ∀ i, c * z i ≤ β i) (hc : 0 ≤ c) {Q : ℕ} (hQ : 0 < Q) :
    ∃ L1 : ℕ, ∀ n, L1 ≤ n → ∀ m, c / (2 * Q) * ρ ^ n * ((α ᵥ* (F + T) ^ m) ⬝ᵥ z) ≤
      ∑ v ∈ (Finset.range (2 ^ (m + n))).filter (fun v => Q ∣ 2 ^ (m + n) + v + 1),
        rowSeries α β F T (2 ^ (m + n) + v) := by
  classical
  choose L1i hL1i using fun i => per_state_lower hF hT hρ hPB hz0 hzP hPR hcons hQ i
  refine ⟨Finset.univ.sup L1i, fun n hn m => ?_⟩
  have hlow : ∀ i a, ρ ^ n * (z i / (2 * Q)) ≤
      ∑ v ∈ (Finset.range (2 ^ n)).filter (fun v => v ≡ a [MOD Q]), (wp F T (natWord n v) *ᵥ z) i := by
    intro i a
    have h := hL1i i n (le_trans (Finset.le_sup (Finset.mem_univ i)) hn) a
    rw [← Finset.sum_div, le_div_iff₀ (by positivity)] at h
    linarith
  set L := m + n with hL
  set X : ℕ → ℕ := fun p => 2 ^ L + p * 2 ^ n + 1 with hX
  set A : ℕ → Matrix ι ι ℝ := fun p => wp F T (natWord m p) with hA
  set B : ℕ → Matrix ι ι ℝ := fun v => wp F T (natWord n v) with hB
  have hxnn : ∀ p i, 0 ≤ (α ᵥ* A p) i := fun p i =>
    Finset.sum_nonneg fun k _ => mul_nonneg (hα k) (wp_nn hF hT _ k i)
  -- the inner sum over continuations of a prefix
  have hinner : ∀ p, p < 2 ^ m → c / (2 * Q) * ρ ^ n * ((α ᵥ* A p) ⬝ᵥ z) ≤
      ∑ v ∈ Finset.range (2 ^ n), if Q ∣ 2 ^ L + (p * 2 ^ n + v) + 1 then
        rowSeries α β F T (2 ^ L + (p * 2 ^ n + v)) else 0 := by
    intro p hp
    set a := (Q - X p % Q) % Q
    have hcond : ∀ v, (Q ∣ 2 ^ L + (p * 2 ^ n + v) + 1) ↔ v ≡ a [MOD Q] := by
      intro v
      rw [modEq_iff_dvd_add hQ (X p) v]
      have : 2 ^ L + (p * 2 ^ n + v) + 1 = X p + v := by simp only [hX]; ring
      rw [this]
    have hrow : ∀ v, v < 2 ^ n → rowSeries α β F T (2 ^ L + (p * 2 ^ n + v)) =
        (α ᵥ* A p) ⬝ᵥ (B v *ᵥ β) := by
      intro v hv
      have hlt : p * 2 ^ n + v < 2 ^ L := by
        rw [hL, pow_add]
        calc p * 2 ^ n + v < p * 2 ^ n + 2 ^ n := by omega
          _ = (p + 1) * 2 ^ n := by ring
          _ ≤ 2 ^ m * 2 ^ n := Nat.mul_le_mul_right _ hp
      unfold rowSeries rowState
      rw [abMat_natWord L _ hlt, hL, natWord_append m n p v hv, wp_append,
        ← Matrix.vecMul_vecMul, Matrix.dotProduct_mulVec]
    have e1 : (∑ v ∈ Finset.range (2 ^ n), if Q ∣ 2 ^ L + (p * 2 ^ n + v) + 1 then
        rowSeries α β F T (2 ^ L + (p * 2 ^ n + v)) else 0) =
        ∑ v ∈ (Finset.range (2 ^ n)).filter (fun v => v ≡ a [MOD Q]),
          (α ᵥ* A p) ⬝ᵥ (B v *ᵥ β) := by
      rw [Finset.sum_filter]
      refine Finset.sum_congr rfl fun v hv => ?_
      rw [hrow v (Finset.mem_range.1 hv)]
      simp only [hcond v]
    rw [e1]
    calc c / (2 * Q) * ρ ^ n * ((α ᵥ* A p) ⬝ᵥ z)
        = c * ∑ i, (α ᵥ* A p) i * (ρ ^ n * (z i / (2 * Q))) := by
          simp only [dotProduct, Finset.mul_sum]
          exact Finset.sum_congr rfl fun i _ => by ring
      _ ≤ c * ∑ i, (α ᵥ* A p) i * ∑ v ∈ (Finset.range (2 ^ n)).filter (fun v => v ≡ a [MOD Q]),
            (B v *ᵥ z) i :=
          mul_le_mul_of_nonneg_left (Finset.sum_le_sum fun i _ =>
            mul_le_mul_of_nonneg_left (hlow i a) (hxnn p i)) hc
      _ = ∑ v ∈ (Finset.range (2 ^ n)).filter (fun v => v ≡ a [MOD Q]),
            c * ((α ᵥ* A p) ⬝ᵥ (B v *ᵥ z)) := by
          simp only [dotProduct, Finset.mul_sum]
          rw [Finset.sum_comm]
      _ ≤ _ := Finset.sum_le_sum fun v _ => term_lower (hxnn p) (wp_nn hF hT _) hcz
  have e2 : ∑ v ∈ (Finset.range (2 ^ L)).filter (fun v => Q ∣ 2 ^ L + v + 1),
      rowSeries α β F T (2 ^ L + v) = ∑ p ∈ Finset.range (2 ^ m), ∑ v ∈ Finset.range (2 ^ n),
        if Q ∣ 2 ^ L + (p * 2 ^ n + v) + 1 then rowSeries α β F T (2 ^ L + (p * 2 ^ n + v))
        else 0 := by
    rw [Finset.sum_filter, hL, pow_add, sum_range_mul_split]
  rw [e2]
  have e3 : ∑ p ∈ Finset.range (2 ^ m), (α ᵥ* A p) ⬝ᵥ z = (α ᵥ* (F + T) ^ m) ⬝ᵥ z := by
    rw [← sum_wp_natWord m, Matrix.vecMul_sum, sum_dotProduct]
  rw [← e3, Finset.mul_sum]
  exact Finset.sum_le_sum fun p hp => hinner p (Finset.mem_range.1 hp)

end Lower2


section Mass

variable {ι : Type} [Fintype ι] [DecidableEq ι]

theorem vecMul_pow_nonneg {M : Matrix ι ι ℝ} (hM : NN M) {α : ι → ℝ} (hα : ∀ i, 0 ≤ α i)
    (m : ℕ) (k : ι) : 0 ≤ (α ᵥ* M ^ m) k :=
  Finset.sum_nonneg fun i _ => mul_nonneg (hα i) (hM.pow m i k)

/-- The normalized masses `‖α M^m‖₁ / ρ^m` grow subexponentially. -/
theorem mass_growth {M : Matrix ι ι ℝ} (hM : NN M) {α : ι → ℝ} (hα : ∀ i, 0 ≤ α i) {ρ : ℝ}
    (hρ : 0 < ρ) (hρle : ∀ μ ∈ spectrum ℂ (cx M), ‖μ‖ ≤ ρ) {σ : ℝ} (hσ : 1 < σ) :
    ∃ C : ℝ, ∀ m, (∑ k, (α ᵥ* M ^ m) k) / ρ ^ m ≤ C * σ ^ m := by
  obtain ⟨C0, hC0, hC⟩ := esum_pow_le hM hρ.le hρle (show ρ < ρ * σ by nlinarith)
  refine ⟨(∑ i, α i) * C0, fun m => ?_⟩
  rw [div_le_iff₀ (by positivity)]
  have h1 : ∑ k, (α ᵥ* M ^ m) k ≤ (∑ i, α i) * esum (M ^ m) := by
    simp only [Matrix.vecMul, dotProduct]
    rw [Finset.sum_comm, Finset.sum_mul]
    refine Finset.sum_le_sum fun i _ => ?_
    rw [← Finset.mul_sum]
    refine mul_le_mul_of_nonneg_left ?_ (hα i)
    exact Finset.single_le_sum (f := fun i => ∑ j, (M ^ m) i j)
      (fun i _ => Finset.sum_nonneg fun j _ => hM.pow m i j) (Finset.mem_univ i)
  have hsα : 0 ≤ ∑ i, α i := Finset.sum_nonneg fun i _ => hα i
  calc ∑ k, (α ᵥ* M ^ m) k ≤ (∑ i, α i) * esum (M ^ m) := h1
    _ ≤ (∑ i, α i) * (C0 * (ρ * σ) ^ m) := mul_le_mul_of_nonneg_left (hC m) hsα
    _ = _ := by rw [mul_pow]; ring

/-- The partial sums of the normalized masses diverge. -/
theorem mass_unbounded [Nonempty ι] {M : Matrix ι ι ℝ} (hM : NN M) {α : ι → ℝ}
    (hα : ∀ i, 0 ≤ α i) (hreach : ∀ i, ∃ t, 0 < (α ᵥ* M ^ t) i) {ρ : ℝ} (hρ : 0 < ρ)
    (hatt : ∃ μ ∈ spectrum ℂ (cx M), ‖μ‖ = ρ) (B : ℝ) :
    ∃ X, B < ∑ m ∈ Finset.range X, (∑ k, (α ᵥ* M ^ m) k) / ρ ^ m := by
  set a : ℕ → ℝ := fun m => (∑ k, (α ᵥ* M ^ m) k) / ρ ^ m with ha
  have hann : ∀ m, 0 ≤ a m := fun m =>
    div_nonneg (Finset.sum_nonneg fun k _ => vecMul_pow_nonneg hM hα m k) (by positivity)
  by_contra hc
  push Not at hc
  choose t ht using hreach
  -- entries of the powers are controlled by the masses
  have hent : ∀ i j m, (M ^ m) i j / ρ ^ m ≤ ρ ^ t i / (α ᵥ* M ^ t i) i * a (t i + m) := by
    intro i j m
    have h1 : (α ᵥ* M ^ t i) i * (M ^ m) i j ≤ (α ᵥ* M ^ (t i + m)) j := by
      rw [pow_add, ← Matrix.vecMul_vecMul]
      exact Finset.single_le_sum (f := fun k => (α ᵥ* M ^ t i) k * (M ^ m) k j)
        (fun k _ => mul_nonneg (vecMul_pow_nonneg hM hα _ k) (hM.pow m k j)) (Finset.mem_univ i)
    have h2 : (α ᵥ* M ^ (t i + m)) j ≤ ∑ k, (α ᵥ* M ^ (t i + m)) k :=
      Finset.single_le_sum (f := fun k => (α ᵥ* M ^ (t i + m)) k)
        (fun k _ => vecMul_pow_nonneg hM hα _ k) (Finset.mem_univ j)
    have hti := ht i
    have key : (M ^ m) i j * (α ᵥ* M ^ t i) i ≤ ∑ k, (α ᵥ* M ^ (t i + m)) k := by nlinarith
    simp only [ha]
    rw [show ρ ^ t i / (α ᵥ* M ^ t i) i * ((∑ k, (α ᵥ* M ^ (t i + m)) k) / ρ ^ (t i + m)) =
        (∑ k, (α ᵥ* M ^ (t i + m)) k) / ((α ᵥ* M ^ t i) i * ρ ^ m) by
      rw [pow_add ρ]; field_simp]
    rw [div_le_div_iff₀ (by positivity) (by positivity)]
    nlinarith [show 0 < ρ ^ m by positivity]
  set B' : ℝ := ∑ i, ∑ _j : ι, ρ ^ t i / (α ᵥ* M ^ t i) i * B with hB'
  have hsum : ∀ X, ∑ m ∈ Finset.range X, esum (M ^ m) / ρ ^ m ≤ B' := by
    intro X
    have e : ∑ m ∈ Finset.range X, esum (M ^ m) / ρ ^ m =
        ∑ i, ∑ j, ∑ m ∈ Finset.range X, (M ^ m) i j / ρ ^ m := by
      simp only [esum, Finset.sum_div]
      rw [Finset.sum_comm]
      exact Finset.sum_congr rfl fun i _ => Finset.sum_comm
    rw [e, hB']
    refine Finset.sum_le_sum fun i _ => Finset.sum_le_sum fun j _ => ?_
    calc ∑ m ∈ Finset.range X, (M ^ m) i j / ρ ^ m
        ≤ ∑ m ∈ Finset.range X, ρ ^ t i / (α ᵥ* M ^ t i) i * a (t i + m) :=
          Finset.sum_le_sum fun m _ => hent i j m
      _ = ρ ^ t i / (α ᵥ* M ^ t i) i * ∑ m ∈ Finset.range X, a (t i + m) := by
          rw [Finset.mul_sum]
      _ ≤ ρ ^ t i / (α ᵥ* M ^ t i) i * B := by
          refine mul_le_mul_of_nonneg_left ?_ (div_nonneg (by positivity) (ht i).le)
          have h1 : ∑ m ∈ Finset.range X, a (t i + m) ≤ ∑ m ∈ Finset.range (t i + X), a m := by
            rw [Finset.sum_range_add]
            exact le_add_of_nonneg_left (Finset.sum_nonneg fun m _ => hann m)
          exact h1.trans (hc _)
  obtain ⟨m, hm⟩ : ∃ m, esum (M ^ m) / ρ ^ m ≤ 1 / 2 := by
    by_contra hne
    push Not at hne
    obtain ⟨X, hX⟩ := exists_nat_gt (2 * B')
    have : (X : ℝ) / 2 ≤ ∑ m ∈ Finset.range X, esum (M ^ m) / ρ ^ m := by
      calc (X : ℝ) / 2 = ∑ _m ∈ Finset.range X, (1 / 2 : ℝ) := by simp; ring
        _ ≤ _ := Finset.sum_le_sum fun m _ => (hne m).le
    linarith [hsum X]
  obtain ⟨μ, hμ, hμρ⟩ := hatt
  have h1 := norm_pow_le_of_mem' hμ m
  rw [hμρ, cx_pow] at h1
  have h2 := norm_cx_le_esum (hM.pow m)
  rw [div_le_iff₀ (by positivity)] at hm
  have : 0 < ρ ^ m := by positivity
  linarith

omit [DecidableEq ι] in
/-- `‖(y T^K) β‖ ≤ ‖y‖₁ esum(T^K) Σβ` for nonnegative data. -/
theorem vecMul_dot_le {y β : ι → ℝ} {B : Matrix ι ι ℝ} (hy : ∀ i, 0 ≤ y i) (hB : NN B)
    (hβ : ∀ i, 0 ≤ β i) : (y ᵥ* B) ⬝ᵥ β ≤ (∑ k, y k) * esum B * ∑ j, β j := by
  rw [← Matrix.dotProduct_mulVec]
  have hb : ∀ j, β j ≤ ∑ j, β j := fun j =>
    Finset.single_le_sum (f := β) (fun j _ => hβ j) (Finset.mem_univ j)
  have hk : ∀ k, (B *ᵥ β) k ≤ esum B * ∑ j, β j := by
    intro k
    have hrow : ∑ j, B k j ≤ esum B := Finset.single_le_sum (f := fun i => ∑ j, B i j)
      (fun i _ => Finset.sum_nonneg fun j _ => hB i j) (Finset.mem_univ k)
    calc (B *ᵥ β) k = ∑ j, B k j * β j := rfl
      _ ≤ ∑ j, B k j * ∑ j, β j := Finset.sum_le_sum fun j _ =>
          mul_le_mul_of_nonneg_left (hb j) (hB k j)
      _ = (∑ j, B k j) * ∑ j, β j := by rw [Finset.sum_mul]
      _ ≤ _ := mul_le_mul_of_nonneg_right hrow (Finset.sum_nonneg fun j _ => hβ j)
  calc y ⬝ᵥ (B *ᵥ β) = ∑ k, y k * (B *ᵥ β) k := rfl
    _ ≤ ∑ k, y k * (esum B * ∑ j, β j) := Finset.sum_le_sum fun k _ =>
        mul_le_mul_of_nonneg_left (hk k) (hy k)
    _ = _ := by
        simp only [Finset.sum_mul]
        exact Finset.sum_congr rfl fun k _ => by ring

end Mass


section Assembly

variable {ι : Type} [Fintype ι] [DecidableEq ι]

theorem telescope {M : Matrix ι ι ℝ} {α : ι → ℝ} {ρ : ℝ} (hρ : ρ ≠ 0) (X : ℕ) (j : ι) :
    ∑ i, (∑ m ∈ Finset.range X, (α ᵥ* M ^ m) i / ρ ^ m) * M i j -
      ρ * ∑ m ∈ Finset.range X, (α ᵥ* M ^ m) j / ρ ^ m =
      ρ * ((α ᵥ* M ^ X) j / ρ ^ X - α j) := by
  have e1 : ∑ i, (∑ m ∈ Finset.range X, (α ᵥ* M ^ m) i / ρ ^ m) * M i j =
      ρ * ∑ m ∈ Finset.range X, (α ᵥ* M ^ (m + 1)) j / ρ ^ (m + 1) := by
    simp only [Finset.sum_mul]
    rw [Finset.sum_comm, Finset.mul_sum]
    refine Finset.sum_congr rfl fun m _ => ?_
    rw [pow_succ M, ← Matrix.vecMul_vecMul]
    simp only [Matrix.vecMul, dotProduct]
    rw [Finset.sum_div, Finset.mul_sum]
    refine Finset.sum_congr rfl fun i _ => ?_
    rw [pow_succ]; field_simp
  rw [e1, ← mul_sub, ← Finset.sum_sub_distrib,
    Finset.sum_range_sub (fun m => (α ᵥ* M ^ m) j / ρ ^ m)]
  simp

/-- The Cesàro bookkeeping: the shifted inequality summed over `N < X`. -/
theorem cesaro_contra {a h : ℕ → ℝ} (hann : ∀ m, 0 ≤ a m) (hmono : Monotone h) {zs δ : ℝ}
    (hδ : 0 ≤ δ) (hhz : ∀ m, h m ≤ zs * a m) {a0 : ℕ}
    (hkey : ∀ N, a0 + 1 ≤ N → h (N - a0) ≤ δ * (a N + a (N + 1))) (X : ℕ) (hX : a0 + 1 ≤ X) :
    ∑ m ∈ Finset.range X, h m ≤
      h 0 + (a0 * zs + δ) * a X + 2 * δ * ∑ m ∈ Finset.range X, a m := by
  obtain ⟨Y, rfl⟩ : ∃ Y, X = a0 + 1 + Y := ⟨X - (a0 + 1), by omega⟩
  -- the summed key inequality
  have h1 : ∑ k ∈ Finset.range Y, h (1 + k) ≤
      δ * ∑ k ∈ Finset.range Y, (a (a0 + 1 + k) + a (a0 + 1 + k + 1)) := by
    rw [Finset.mul_sum]
    refine Finset.sum_le_sum fun k _ => ?_
    have := hkey (a0 + 1 + k) (by omega)
    rwa [show a0 + 1 + k - a0 = 1 + k by omega] at this
  have h2 : ∑ k ∈ Finset.range Y, a (a0 + 1 + k) ≤ ∑ m ∈ Finset.range (a0 + 1 + Y), a m := by
    rw [Finset.sum_range_add]
    exact le_add_of_nonneg_left (Finset.sum_nonneg fun m _ => hann m)
  have h3 : ∑ k ∈ Finset.range Y, a (a0 + 1 + k + 1) ≤
      ∑ m ∈ Finset.range (a0 + 1 + Y), a m + a (a0 + 1 + Y) := by
    rw [← Finset.sum_range_succ, show a0 + 1 + Y + 1 = (a0 + 2) + Y by ring, Finset.sum_range_add]
    have : ∑ k ∈ Finset.range Y, a (a0 + 1 + k + 1) = ∑ k ∈ Finset.range Y, a (a0 + 2 + k) :=
      Finset.sum_congr rfl fun k _ => by congr 1; ring
    rw [this]
    exact le_add_of_nonneg_left (Finset.sum_nonneg fun m _ => hann m)
  -- splitting the full sum
  have h4 : ∑ m ∈ Finset.range (a0 + 1 + Y), h m =
      h 0 + ∑ k ∈ Finset.range Y, h (1 + k) + ∑ k ∈ Finset.range a0, h (1 + Y + k) := by
    rw [show a0 + 1 + Y = (1 + Y) + a0 by ring, Finset.sum_range_add, Finset.sum_range_add]
    simp
  have h5 : ∑ k ∈ Finset.range a0, h (1 + Y + k) ≤ a0 * (zs * a (a0 + 1 + Y)) := by
    calc ∑ k ∈ Finset.range a0, h (1 + Y + k) ≤ ∑ _k ∈ Finset.range a0, zs * a (a0 + 1 + Y) :=
          Finset.sum_le_sum fun k hk => (hmono (by simp at hk; omega)).trans (hhz _)
      _ = _ := by simp
  rw [h4, Finset.sum_add_distrib] at *
  nlinarith

end Assembly


section SecondHalf

variable {ι : Type} [Fintype ι] [DecidableEq ι]

/-- The key inequality at depth `K`: the `z`-mass at level `N - a₀` is dominated by `δ` times
the total masses at levels `N` and `N + 1`. -/
theorem key_ineq {F T : Matrix ι ι ℝ} {α β : ι → ℝ} (hF : NN F) (hT : NN T)
    (hα : ∀ i, 0 ≤ α i) (hβ : ∀ i, 0 < β i)
    (hweak : ∀ n : ℕ, 2 ≤ n → rowSeries α β F T (collatzT n) ≤ rowSeries α β F T n)
    {ρ : ℝ} (hρ : 1 ≤ ρ) {z : ι → ℝ} {c W : ℝ} (hc : 0 < c) (hW : 0 ≤ W) {K P n L1 : ℕ}
    (hP1 : 2 ^ P ≤ 3 ^ K) (hP2 : 3 ^ K < 2 ^ (P + 1))
    (hTK : ∀ y : ι → ℝ, (∀ i, 0 ≤ y i) → (y ᵥ* T ^ K) ⬝ᵥ β ≤ (∑ k, y k) * W)
    (hlow : ∀ n, L1 ≤ n → ∀ m, c / (2 * (3 ^ K : ℕ)) * ρ ^ n * ((α ᵥ* (F + T) ^ m) ⬝ᵥ z) ≤
      ∑ v ∈ (Finset.range (2 ^ (m + n))).filter (fun v => (3 ^ K : ℕ) ∣ 2 ^ (m + n) + v + 1),
        rowSeries α β F T (2 ^ (m + n) + v))
    (hn : n = max L1 (P + 1)) (N : ℕ) (hN : n - (P + 1) + 1 ≤ N) :
    (α ᵥ* (F + T) ^ (N - (n - (P + 1)))) ⬝ᵥ z / ρ ^ (N - (n - (P + 1))) ≤
      (2 * (3 ^ K : ℕ) / c * W / ρ ^ P) *
        ((∑ k, (α ᵥ* (F + T) ^ N) k) / ρ ^ N + (∑ k, (α ᵥ* (F + T) ^ (N + 1)) k) / ρ ^ (N + 1)) := by
  set M := F + T with hMdef
  set m := N - (n - (P + 1)) with hm
  have hnP : P + 1 ≤ n := by rw [hn]; exact le_max_right _ _
  have hmn : m + n = N + 1 + P := by omega
  have hlo := hlow n (by rw [hn]; exact le_max_left _ _) m
  rw [hmn] at hlo
  have hbig : 2 * 3 ^ K ≤ 2 ^ (N + 1 + P) := by
    have h1 : 2 ^ (P + 2) ≤ 2 ^ (N + 1 + P) := Nat.pow_le_pow_right (by norm_num) (by omega)
    have h2 : 2 ^ (P + 2) = 2 * 2 ^ (P + 1) := by ring
    omega
  have hup := class_le hF hT hα hβ hweak hP1 hP2 hbig
  have hy : ∀ i, 0 ≤ (α ᵥ* (M ^ N + M ^ (N + 1))) i := fun i =>
    Finset.sum_nonneg fun k _ => mul_nonneg (hα k) (((hF.add hT).pow N).add ((hF.add hT).pow (N + 1)) k i)
  have hTb := hTK _ hy
  have hsum : ∑ k, (α ᵥ* (M ^ N + M ^ (N + 1))) k =
      ∑ k, (α ᵥ* M ^ N) k + ∑ k, (α ᵥ* M ^ (N + 1)) k := by
    rw [Matrix.vecMul_add, ← Finset.sum_add_distrib]; rfl
  have hchain : c / (2 * (3 ^ K : ℕ)) * ρ ^ n * ((α ᵥ* M ^ m) ⬝ᵥ z) ≤
      (∑ k, (α ᵥ* M ^ N) k + ∑ k, (α ᵥ* M ^ (N + 1)) k) * W := by
    rw [← hsum]; exact (hlo.trans hup).trans hTb
  have hρ0 : 0 < ρ := by linarith
  have hQ : (0 : ℝ) < (3 ^ K : ℕ) := by positivity
  set A1 := ∑ k, (α ᵥ* M ^ N) k
  set A2 := ∑ k, (α ᵥ* M ^ (N + 1)) k
  have hA1 : 0 ≤ A1 := Finset.sum_nonneg fun k _ => vecMul_pow_nonneg (hF.add hT) hα N k
  have hA2 : 0 ≤ A2 := Finset.sum_nonneg fun k _ => vecMul_pow_nonneg (hF.add hT) hα (N + 1) k
  set Z := (α ᵥ* M ^ m) ⬝ᵥ z
  have hρN : ρ ^ N ≤ ρ ^ (N + 1) := pow_le_pow_right₀ hρ (by omega)
  have e1 : ρ ^ n * ρ ^ m = ρ ^ (N + 1 + P) := by rw [← pow_add, add_comm, hmn]
  -- clear denominators
  have hgoal : Z / ρ ^ m * (c / (2 * (3 ^ K : ℕ)) * ρ ^ (N + 1 + P)) ≤
      (2 * (3 ^ K : ℕ) / c * W / ρ ^ P) * (A1 / ρ ^ N + A2 / ρ ^ (N + 1)) *
        (c / (2 * (3 ^ K : ℕ)) * ρ ^ (N + 1 + P)) := by
    have l1 : Z / ρ ^ m * (c / (2 * (3 ^ K : ℕ)) * ρ ^ (N + 1 + P)) =
        c / (2 * (3 ^ K : ℕ)) * ρ ^ n * Z := by
      rw [← e1]; field_simp
    have r1 : (2 * (3 ^ K : ℕ) / c * W / ρ ^ P) * (A1 / ρ ^ N + A2 / ρ ^ (N + 1)) *
        (c / (2 * (3 ^ K : ℕ)) * ρ ^ (N + 1 + P)) = W * (A1 * ρ + A2) := by
      rw [show N + 1 + P = N + P + 1 by ring, pow_succ, pow_add, pow_succ]
      field_simp
      ring
    rw [l1, r1]
    calc c / (2 * (3 ^ K : ℕ)) * ρ ^ n * Z ≤ (A1 + A2) * W := hchain
      _ ≤ W * (A1 * ρ + A2) := by nlinarith [mul_nonneg (mul_nonneg hW hA1) (sub_nonneg.2 hρ)]
  exact le_of_mul_le_mul_right hgoal (by positivity)

end SecondHalf


section Tail

variable {ι : Type} [Fintype ι] [DecidableEq ι]

theorem zmass_mono {M : Matrix ι ι ℝ} (hM : NN M) {α z : ι → ℝ} (hα : ∀ i, 0 ≤ α i) {ρ : ℝ}
    (hρ : 0 < ρ) (hMz : ∀ i, ρ * z i ≤ (M *ᵥ z) i) :
    Monotone (fun m => (α ᵥ* M ^ m) ⬝ᵥ z / ρ ^ m) := by
  refine monotone_nat_of_le_succ fun m => ?_
  have hy : ∀ i, 0 ≤ (α ᵥ* M ^ m) i := vecMul_pow_nonneg hM hα m
  have e : (α ᵥ* M ^ (m + 1)) ⬝ᵥ z = (α ᵥ* M ^ m) ⬝ᵥ (M *ᵥ z) := by
    rw [pow_succ, ← Matrix.vecMul_vecMul, Matrix.dotProduct_mulVec]
  have h1 : ρ * ((α ᵥ* M ^ m) ⬝ᵥ z) ≤ (α ᵥ* M ^ (m + 1)) ⬝ᵥ z := by
    rw [e]
    simp only [dotProduct, Finset.mul_sum]
    refine Finset.sum_le_sum fun i _ => ?_
    have := mul_le_mul_of_nonneg_left (hMz i) (hy i)
    linarith
  show (α ᵥ* M ^ m) ⬝ᵥ z / ρ ^ m ≤ (α ᵥ* M ^ (m + 1)) ⬝ᵥ z / ρ ^ (m + 1)
  rw [div_le_div_iff₀ (by positivity) (by positivity), pow_succ]
  nlinarith [show 0 < ρ ^ m by positivity]

theorem zmass_le {M : Matrix ι ι ℝ} (hM : NN M) {α z : ι → ℝ} (hα : ∀ i, 0 ≤ α i) {ρ zs : ℝ}
    (hρ : 0 < ρ) (hzle : ∀ i, z i ≤ zs) (m : ℕ) :
    (α ᵥ* M ^ m) ⬝ᵥ z / ρ ^ m ≤ zs * ((∑ k, (α ᵥ* M ^ m) k) / ρ ^ m) := by
  have h : (α ᵥ* M ^ m) ⬝ᵥ z ≤ zs * ∑ k, (α ᵥ* M ^ m) k := by
    simp only [dotProduct, Finset.mul_sum]
    refine Finset.sum_le_sum fun i _ => ?_
    have := mul_le_mul_of_nonneg_left (hzle i) (vecMul_pow_nonneg hM hα m i)
    linarith
  rw [← mul_div_assoc]
  exact div_le_div_of_nonneg_right h (by positivity)

/-- The final real-variable contradiction. -/
theorem tail_contra {a hz xz : ℕ → ℝ} {X : ℕ → ℕ} {φz zs δ : ℝ} {a0 : ℕ}
    (hann : ∀ m, 0 ≤ a m) (hmono : Monotone hz) (hδ0 : 0 ≤ δ) (hhz : ∀ m, hz m ≤ zs * a m)
    (hkey : ∀ N, a0 + 1 ≤ N → hz (N - a0) ≤ δ * (a N + a (N + 1))) (hzs0 : 0 ≤ zs)
    (hφz : 0 < φz) (hδ : δ < φz / 4) (hhz0 : 0 ≤ hz 0) (hXk : ∀ k, k ≤ X k)
    (hXS : ∀ k : ℕ, (k : ℝ) + 1 ≤ ∑ m ∈ Finset.range (X k), a m)
    (hXa : ∀ k : ℕ, a (X k) ≤ 1 / ((k : ℝ) + 1) * ∑ m ∈ Finset.range (X k), a m)
    (hsum : ∀ k, ∑ m ∈ Finset.range (X k), hz m = (∑ m ∈ Finset.range (X k), a m) * xz k)
    (hclose : ∀ k0, ∃ k, k0 ≤ k ∧ φz ≤ xz k + φz / 8) : False := by
  set E := hz 0 + a0 * zs + δ with hE
  have hE0 : 0 ≤ E := by positivity
  obtain ⟨k0, hk0⟩ := exists_nat_gt (8 * E / φz)
  obtain ⟨k, hk, hclose'⟩ := hclose (max k0 (a0 + 1))
  have hXk' : a0 + 1 ≤ X k := le_trans (le_trans (le_max_right _ _) hk) (hXk k)
  have hc1 := cesaro_contra hann hmono hδ0 hhz hkey (X k) hXk'
  set S := ∑ m ∈ Finset.range (X k), a m with hSdef
  have hk1 : (0 : ℝ) < (k : ℝ) + 1 := by positivity
  have hXS' : (k : ℝ) + 1 ≤ S := hXS k
  have hSk : 0 < S := by linarith
  have hXa' : a (X k) ≤ S / ((k : ℝ) + 1) := by
    rw [div_eq_mul_inv, mul_comm, ← one_div]; exact hXa k
  have hbound : xz k ≤ E / ((k : ℝ) + 1) + 2 * δ := by
    rw [hsum k] at hc1
    have h0 : hz 0 ≤ hz 0 * S / ((k : ℝ) + 1) := by
      rw [le_div_iff₀ hk1]; nlinarith
    have h3 : (a0 * zs + δ) * a (X k) ≤ (a0 * zs + δ) * (S / ((k : ℝ) + 1)) :=
      mul_le_mul_of_nonneg_left hXa' (by positivity)
    have h4 : S * xz k ≤ S * (E / ((k : ℝ) + 1) + 2 * δ) := by
      have : S * (E / ((k : ℝ) + 1) + 2 * δ) =
          hz 0 * S / ((k : ℝ) + 1) + (a0 * zs + δ) * (S / ((k : ℝ) + 1)) + 2 * δ * S := by
        rw [hE]; ring
      rw [this]; linarith
    exact le_of_mul_le_mul_left h4 hSk
  have hkE : E / ((k : ℝ) + 1) < φz / 8 := by
    have : (k0 : ℝ) ≤ k := by exact_mod_cast le_trans (le_max_left _ _) hk
    rw [div_lt_iff₀ hk1]
    rw [div_lt_iff₀ hφz] at hk0
    nlinarith
  linarith

end Tail

section SecondHalf2

variable {ι : Type} [Fintype ι] [DecidableEq ι]

/-- The averaging half of the proof: given the periodic bound, a spectral radius `ρ > 2`
contradicts weakness. -/
theorem second_half [Nonempty ι] {F T : Matrix ι ι ℝ} {α β : ι → ℝ} (hF : NN F) (hT : NN T)
    (hα : ∀ i, 0 ≤ α i) (hβ : ∀ i, 0 < β i) (hreach : ∀ i, ∃ w, 0 < (α ᵥ* wp F T w) i)
    (hweak : ∀ n : ℕ, 2 ≤ n → rowSeries α β F T (collatzT n) ≤ rowSeries α β F T n)
    {ρ : ℝ} (hρ2 : 2 < ρ) (hρle : ∀ μ ∈ spectrum ℂ (cx (F + T)), ‖μ‖ ≤ ρ)
    (hatt : ∃ μ ∈ spectrum ℂ (cx (F + T)), ‖μ‖ = ρ)
    (hPB : ∀ v : List Bool, v ≠ [] → ∀ μ ∈ spectrum ℂ (cx (wp F T v)), ‖μ‖ ≤ (ρ / 2) ^ v.length) :
    False := by
  classical
  set M := F + T with hMdef
  have hM : NN M := hF.add hT
  have hρ : 0 < ρ := by linarith
  set a : ℕ → ℝ := fun m => (∑ k, (α ᵥ* M ^ m) k) / ρ ^ m with ha
  have hann : ∀ m, 0 ≤ a m := fun m =>
    div_nonneg (Finset.sum_nonneg fun k _ => vecMul_pow_nonneg hM hα m k) (by positivity)
  have hreachM : ∀ i, ∃ t, 0 < (α ᵥ* M ^ t) i := by
    intro i
    obtain ⟨w, hw⟩ := hreach i
    refine ⟨w.length, lt_of_lt_of_le hw ?_⟩
    exact Finset.sum_le_sum fun k _ => mul_le_mul_of_nonneg_left (wp_le_pow hF hT w k i) (hα k)
  have hgrow : ∀ σ : ℝ, 1 < σ → ∃ C : ℝ, ∀ m, a m ≤ C * σ ^ m :=
    fun σ hσ => mass_growth hM hα hρ hρle hσ
  have hunb : ∀ B : ℝ, ∃ X, B < ∑ m ∈ Finset.range X, a m :=
    mass_unbounded hM hα hreachM hρ hatt
  set S : ℕ → ℝ := fun X => ∑ m ∈ Finset.range X, a m with hS
  -- the Cesàro sequence
  have hsel : ∀ k : ℕ, ∃ X, k ≤ X ∧ ((k : ℝ) + 1) ≤ S X ∧ a X ≤ 1 / ((k : ℝ) + 1) * S X :=
    fun k => cesaro_select hann hgrow hunb (by positivity) k ((k : ℝ) + 1)
  choose X hXk hXS hXa using hsel
  have hSpos : ∀ k, 0 < S (X k) := fun k => by linarith [hXS k, (Nat.cast_nonneg k : (0 : ℝ) ≤ k)]
  set x : ℕ → ι → ℝ := fun k i => (∑ m ∈ Finset.range (X k), (α ᵥ* M ^ m) i / ρ ^ m) / S (X k)
    with hx
  have hx0 : ∀ k i, 0 ≤ x k i := fun k i =>
    div_nonneg (Finset.sum_nonneg fun m _ => div_nonneg (vecMul_pow_nonneg hM hα m i)
      (by positivity)) (hSpos k).le
  have hxS : ∀ k, ∑ i, (∑ m ∈ Finset.range (X k), (α ᵥ* M ^ m) i / ρ ^ m) = S (X k) := by
    intro k
    simp only [hS, ha, Finset.sum_div]
    exact Finset.sum_comm
  have hxs : ∀ k, ∑ i, x k i = 1 := by
    intro k
    simp only [hx]
    rw [← Finset.sum_div, hxS k, div_self (hSpos k).ne']
  have hsα : 0 ≤ ∑ i, α i := Finset.sum_nonneg fun i _ => hα i
  have happrox : ∀ ε > 0, ∃ k0, ∀ k, k0 ≤ k → ∀ j, |(x k ᵥ* M) j - ρ * x k j| ≤ ε := by
    intro ε hε
    obtain ⟨k0, hk0⟩ := exists_nat_gt (ρ * (1 + ∑ i, α i) / ε)
    refine ⟨k0, fun k hk j => ?_⟩
    have e : (x k ᵥ* M) j - ρ * x k j =
        ρ * ((α ᵥ* M ^ X k) j / ρ ^ X k - α j) / S (X k) := by
      rw [← telescope hρ.ne' (X k) j]
      simp only [hx, Matrix.vecMul, dotProduct]
      rw [sub_div, Finset.sum_div, mul_div_assoc]
      congr 1
      · rw [Finset.sum_div]
        refine Finset.sum_congr rfl fun i _ => ?_
        ring
      · rw [Finset.sum_div]
    rw [e, abs_div, abs_of_pos (hSpos k), div_le_iff₀ (hSpos k), abs_mul, abs_of_pos hρ]
    have h1 : (α ᵥ* M ^ X k) j / ρ ^ X k ≤ a (X k) := by
      simp only [ha]
      exact div_le_div_of_nonneg_right (Finset.single_le_sum (f := fun l => (α ᵥ* M ^ X k) l)
        (fun l _ => vecMul_pow_nonneg hM hα _ l) (Finset.mem_univ j)) (by positivity)
    have h2 : α j ≤ ∑ i, α i := Finset.single_le_sum (f := α) (fun i _ => hα i) (Finset.mem_univ j)
    have h3 : 0 ≤ (α ᵥ* M ^ X k) j / ρ ^ X k :=
      div_nonneg (vecMul_pow_nonneg hM hα _ j) (by positivity)
    have h4 : |(α ᵥ* M ^ X k) j / ρ ^ X k - α j| ≤ (1 + ∑ i, α i) * S (X k) / ((k : ℝ) + 1) := by
      have hk1 : (0 : ℝ) < (k : ℝ) + 1 := by positivity
      have h5 : a (X k) ≤ S (X k) / ((k : ℝ) + 1) := by
        rw [div_eq_mul_inv, mul_comm, ← one_div]; exact hXa k
      have h6 : ∑ i, α i ≤ (∑ i, α i) * S (X k) / ((k : ℝ) + 1) := by
        rw [le_div_iff₀ hk1]; nlinarith [hXS k]
      have hq : 0 ≤ S (X k) / ((k : ℝ) + 1) := div_nonneg (hSpos k).le hk1.le
      have e7 : (1 + ∑ i, α i) * S (X k) / ((k : ℝ) + 1) =
          S (X k) / ((k : ℝ) + 1) + (∑ i, α i) * S (X k) / ((k : ℝ) + 1) := by ring
      have := hα j
      rw [e7, abs_le]
      constructor <;> linarith
    have hkε : ρ * (1 + ∑ i, α i) / ε < (k : ℝ) + 1 := by
      have : (k0 : ℝ) ≤ k := by exact_mod_cast hk
      linarith
    rw [div_lt_iff₀ hε] at hkε
    calc ρ * |(α ᵥ* M ^ X k) j / ρ ^ X k - α j| ≤ ρ * ((1 + ∑ i, α i) * S (X k) / ((k : ℝ) + 1)) :=
          mul_le_mul_of_nonneg_left h4 hρ.le
      _ ≤ ε * S (X k) := by
          rw [mul_div_assoc', div_le_iff₀ (by positivity)]
          nlinarith [hSpos k]
  obtain ⟨φ, hφ0, hφ1, hφeig, hφclose⟩ := eigen_limit hx0 hxs happrox
  have hφne : φ ≠ 0 := by
    intro h; rw [h] at hφ1; simp at hφ1
  obtain ⟨Pc, z, hz0, hφz, hMz, hzP, hPR, hcons⟩ := class_vector hM hρ hφ0 hφne hφeig
  -- constants
  set zs := ∑ j, z j with hzs
  have hzle : ∀ j, z j ≤ zs := fun j =>
    Finset.single_le_sum (f := z) (fun j _ => hz0 j) (Finset.mem_univ j)
  have hzs0 : 0 ≤ zs := Finset.sum_nonneg fun j _ => hz0 j
  obtain ⟨i1, -, hi1⟩ := Finset.exists_min_image Finset.univ β Finset.univ_nonempty
  set c := β i1 / (zs + 1) with hcdef
  have hc : 0 < c := div_pos (hβ i1) (by linarith)
  have hcz : ∀ i, c * z i ≤ β i := by
    intro i
    calc c * z i ≤ c * (zs + 1) := mul_le_mul_of_nonneg_left (by linarith [hzle i]) hc.le
      _ = β i1 := by rw [hcdef]; field_simp
      _ ≤ β i := hi1 i (Finset.mem_univ i)
  set βs := ∑ j, β j with hβs
  have hβs0 : 0 ≤ βs := Finset.sum_nonneg fun j _ => (hβ j).le
  set τ := ρ / 2 with hτ
  have hτ1 : 1 < τ := by rw [hτ]; linarith
  set σ := (1 + Real.sqrt τ) / 2 with hσ
  have hsq1 : 1 < Real.sqrt τ := (Real.lt_sqrt (by norm_num)).2 (by nlinarith)
  have hσ1 : 1 < σ := by rw [hσ]; linarith
  have hσsq : σ ^ 2 < τ := by
    have h1 : σ < Real.sqrt τ := by rw [hσ]; linarith
    have h2 : Real.sqrt τ ^ 2 = τ := Real.sq_sqrt (by linarith)
    nlinarith
  -- the bound on the powers of `T`
  have hTspec : ∀ μ ∈ spectrum ℂ (cx T), ‖μ‖ ≤ τ := by
    intro μ hμ
    have := hPB [true] (by simp) μ (by simpa [wp_singleton] using hμ)
    simpa [hτ] using this
  obtain ⟨CT, hCT0, hCT⟩ := esum_pow_le hT (by linarith) hTspec (show τ < τ * σ by nlinarith)
  -- the depth
  set φz := φ ⬝ᵥ z with hφzdef
  set D0 := 4 / c * βs * CT + 1 with hD0
  have hD0pos : 0 < D0 := by positivity
  obtain ⟨m', hm'⟩ := exists_pow_lt_of_lt_one (show 0 < φz / 4 / D0 by positivity)
    (show σ ^ 2 / τ < 1 by rw [div_lt_one (by linarith)]; exact hσsq)
  set K := 2 * m' with hK
  set P := Nat.log 2 (3 ^ K) with hP
  have hP1 : 2 ^ P ≤ 3 ^ K := Nat.pow_log_le_self 2 (by positivity)
  have hP2 : 3 ^ K < 2 ^ (P + 1) := Nat.lt_pow_succ_log_self (by norm_num) _
  have hP3 : 3 * m' ≤ P := Nat.le_log_of_pow_le (by norm_num) (by
    rw [hK, pow_mul, pow_mul]; exact Nat.pow_le_pow_left (by norm_num) m')
  set W := CT * (τ * σ) ^ K * βs with hW
  have hW0 : 0 ≤ W := by positivity
  have hTK : ∀ y : ι → ℝ, (∀ i, 0 ≤ y i) → (y ᵥ* T ^ K) ⬝ᵥ β ≤ (∑ k, y k) * W := by
    intro y hy
    have h1 := vecMul_dot_le hy (hT.pow K) (fun i => (hβ i).le)
    have hsy : 0 ≤ ∑ k, y k := Finset.sum_nonneg fun k _ => hy k
    calc (y ᵥ* T ^ K) ⬝ᵥ β ≤ (∑ k, y k) * esum (T ^ K) * βs := h1
      _ ≤ (∑ k, y k) * (CT * (τ * σ) ^ K) * βs :=
          mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_left (hCT K) hsy) hβs0
      _ = _ := by rw [hW]; ring
  set δ := 2 * ((3 ^ K : ℕ) : ℝ) / c * W / ρ ^ P with hδdef
  have hδ0 : 0 ≤ δ := by positivity
  have hδ : δ < φz / 4 := by
    have hQ : ((3 ^ K : ℕ) : ℝ) ≤ 2 * 2 ^ P := by
      have : 3 ^ K ≤ 2 * 2 ^ P := by rw [pow_succ] at hP2; omega
      exact_mod_cast this
    have hρP : ρ ^ P = 2 ^ P * τ ^ P := by rw [hτ, div_pow]; field_simp
    have hτP : τ ^ (3 * m') ≤ τ ^ P := pow_le_pow_right₀ hτ1.le hP3
    have hpow : (τ * σ) ^ K = τ ^ (2 * m') * (σ ^ 2) ^ m' := by
      rw [hK, mul_pow, pow_mul σ]
    have hτ3 : τ ^ (3 * m') = τ ^ (2 * m') * τ ^ m' := by rw [← pow_add]; ring_nf
    have hq : (σ ^ 2 / τ) ^ m' = (σ ^ 2) ^ m' / τ ^ m' := div_pow _ _ _
    have e1 : δ ≤ 4 / c * βs * CT * ((τ * σ) ^ K / τ ^ P) := by
      rw [hδdef, hW, hρP]
      rw [div_le_iff₀ (by positivity)]
      have : 2 * ((3 ^ K : ℕ) : ℝ) / c * (CT * (τ * σ) ^ K * βs) ≤
          2 * (2 * 2 ^ P) / c * (CT * (τ * σ) ^ K * βs) := by gcongr
      calc _ ≤ 2 * (2 * 2 ^ P) / c * (CT * (τ * σ) ^ K * βs) := this
        _ = _ := by field_simp; ring
    have e2 : (τ * σ) ^ K / τ ^ P ≤ (σ ^ 2 / τ) ^ m' := by
      rw [hq, hpow, div_le_div_iff₀ (by positivity) (by positivity)]
      calc τ ^ (2 * m') * (σ ^ 2) ^ m' * τ ^ m' = (σ ^ 2) ^ m' * τ ^ (3 * m') := by
            rw [hτ3]; ring
        _ ≤ (σ ^ 2) ^ m' * τ ^ P := mul_le_mul_of_nonneg_left hτP (by positivity)
    have e3 : 4 / c * βs * CT * ((τ * σ) ^ K / τ ^ P) ≤ D0 * (σ ^ 2 / τ) ^ m' := by
      have h0 : 0 ≤ 4 / c * βs * CT := by positivity
      calc 4 / c * βs * CT * ((τ * σ) ^ K / τ ^ P) ≤ 4 / c * βs * CT * (σ ^ 2 / τ) ^ m' :=
            mul_le_mul_of_nonneg_left e2 h0
        _ ≤ D0 * (σ ^ 2 / τ) ^ m' :=
            mul_le_mul_of_nonneg_right (by rw [hD0]; linarith) (by positivity)
    have e4 : D0 * (σ ^ 2 / τ) ^ m' < φz / 4 := by
      rw [lt_div_iff₀ hD0pos] at hm'
      linarith
    linarith
  -- the equidistribution lower bound and the key inequality
  obtain ⟨L1, hL1⟩ := class_lower (α := α) (β := β) hF hT hα hρ hPB hz0 hzP hPR hcons hcz hc.le
    (Q := 3 ^ K) (by positivity)
  have hkey : ∀ N, max L1 (P + 1) - (P + 1) + 1 ≤ N →
      (fun m => (α ᵥ* M ^ m) ⬝ᵥ z / ρ ^ m) (N - (max L1 (P + 1) - (P + 1))) ≤
        δ * (a N + a (N + 1)) := fun N hN =>
    key_ineq hF hT hα hβ hweak (by linarith) hc hW0 hP1 hP2 hTK hL1 rfl N hN
  have hsumhz : ∀ k, ∑ m ∈ Finset.range (X k), (fun m => (α ᵥ* M ^ m) ⬝ᵥ z / ρ ^ m) m =
      S (X k) * (x k ⬝ᵥ z) := by
    intro k
    have hSx : ∀ i, S (X k) * x k i = ∑ m ∈ Finset.range (X k), (α ᵥ* M ^ m) i / ρ ^ m := by
      intro i; simp only [hx]; field_simp [(hSpos k).ne']
    have e1 : S (X k) * (x k ⬝ᵥ z) = ∑ i, (S (X k) * x k i) * z i := by
      rw [dotProduct, Finset.mul_sum]; exact Finset.sum_congr rfl fun i _ => by ring
    simp_rw [hSx] at e1
    rw [e1]
    simp only [dotProduct, Finset.sum_div, Finset.sum_mul]
    rw [Finset.sum_comm]
    refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun m _ => ?_
    ring
  have hclose' : ∀ k0, ∃ k, k0 ≤ k ∧ φz ≤ x k ⬝ᵥ z + φz / 8 := by
    intro k0
    obtain ⟨k, hk, hcl⟩ := hφclose (φz / (8 * (zs + 1))) (by positivity) k0
    refine ⟨k, hk, ?_⟩
    have h1 : φz - x k ⬝ᵥ z ≤ φz / (8 * (zs + 1)) * zs := by
      set ε' := φz / (8 * (zs + 1)) with hε'
      have e : φz - x k ⬝ᵥ z = ∑ i, (φ i - x k i) * z i := by
        rw [hφzdef]; simp only [dotProduct]; rw [← Finset.sum_sub_distrib]
        exact Finset.sum_congr rfl fun i _ => by ring
      rw [e, hzs, Finset.mul_sum]
      refine Finset.sum_le_sum fun i _ => ?_
      have := (abs_le.1 (hcl i)).1
      nlinarith [hz0 i]
    have h2 : φz / (8 * (zs + 1)) * zs ≤ φz / 8 := by
      rw [div_mul_eq_mul_div, div_le_div_iff₀ (by positivity) (by positivity)]
      nlinarith
    linarith
  have hhz0 : 0 ≤ (α ᵥ* M ^ 0) ⬝ᵥ z / ρ ^ 0 :=
    div_nonneg (Finset.sum_nonneg fun i _ => mul_nonneg (vecMul_pow_nonneg hM hα 0 i) (hz0 i))
      (by positivity)
  exact tail_contra hann (zmass_mono hM hα hρ hMz) hδ0 (zmass_le hM hα hρ hzle) hkey hzs0 hφz hδ
    hhz0 hXk hXS hXa hsumhz hclose'

end SecondHalf2


section Words

open Collatz.L5334

variable {ι : Type} [Fintype ι] [DecidableEq ι] {F T : Matrix ι ι ℝ}

theorem foldl_bits (w : List Bool) (a : ℕ) :
    w.foldl (fun acc d => 2 * acc + d.toNat) a =
      a * 2 ^ w.length + w.foldl (fun acc d => 2 * acc + d.toNat) 0 := by
  induction w generalizing a with
  | nil => simp
  | cons b w ih =>
    simp only [List.foldl_cons, List.length_cons]
    rw [ih, ih (2 * 0 + b.toNat)]
    ring

theorem wordValue_append_single (u : List Bool) (b : Bool) :
    wordValue (true :: (u ++ [b])) = 2 * wordValue (true :: u) + b.toNat := by
  simp [wordValue, List.foldl_append]

theorem wordValue_pos (u : List Bool) : 1 ≤ wordValue (true :: u) := by
  have := foldl_bits u 1
  simp only [wordValue, List.foldl_cons]
  rw [show 2 * 0 + true.toNat = 1 by rfl, this]
  have : 1 ≤ 2 ^ u.length := Nat.one_le_two_pow
  omega

theorem wordValue_lt (u : List Bool) : wordValue (true :: u) < 2 ^ (u.length + 1) := by
  induction u using List.reverseRecOn with
  | nil => simp [wordValue]
  | append_singleton u b ih =>
    rw [wordValue_append_single, List.length_append, List.length_singleton, pow_succ]
    cases b <;> simp <;> omega

theorem abMat_wordValue (u : List Bool) : abMat F T (wordValue (true :: u)) = wp F T u := by
  induction u using List.reverseRecOn with
  | nil => simp [wordValue, abMat_one]
  | append_singleton u b ih =>
    rw [wordValue_append_single, wp_append, wp_singleton, ← ih]
    cases b
    · simpa using abMat_two_mul F T (wordValue_pos u)
    · simpa using abMat_two_mul_add_one F T (wordValue_pos u)

theorem wp_replicate (v : List Bool) (k : ℕ) :
    wp F T (List.replicate k v).flatten = wp F T v ^ k := by
  induction k with
  | zero => simp
  | succ k ih => rw [List.replicate_succ, List.flatten_cons, wp_append, ih, pow_succ']

theorem numeratorWord_true (p v : List Bool) (k : ℕ) :
    numeratorWord p v [true] k = 2 * numeratorWord p v [] k + 1 := by
  unfold numeratorWord
  have h := wordValue_append_single (p ++ (List.replicate k v).flatten) true
  simpa using h

theorem rowSeries_numeratorWord (α β : ι → ℝ) (p v s : List Bool) (k : ℕ) :
    rowSeries α β F T (numeratorWord p v s k) =
      (α ᵥ* (wp F T p * wp F T v ^ k * wp F T s)) ⬝ᵥ β := by
  unfold rowSeries rowState numeratorWord
  rw [abMat_wordValue, wp_append, wp_append, wp_replicate]

/-- The binary reading step. -/
def bstep (acc : ℕ) (d : Bool) : ℕ := 2 * acc + d.toNat

theorem foldl_bstep (w : List Bool) (a : ℕ) :
    w.foldl bstep a = a * 2 ^ w.length + w.foldl bstep 0 := foldl_bits w a

/-- `n_k = A 2^(lk) + B` with explicit rationals. -/
theorem numeratorWord_affine (p v s : List Bool) (hl : 0 < v.length) :
    ∃ A B : ℚ, ∀ k : ℕ, (numeratorWord p v s k : ℚ) = A * 2 ^ (v.length * k) + B := by
  have hl2 : (2 : ℚ) ^ v.length - 1 ≠ 0 := by
    have : (1 : ℚ) < 2 ^ v.length := one_lt_pow₀ (by norm_num) hl.ne'
    linarith
  refine ⟨2 ^ s.length * (((p.foldl bstep 1 : ℕ) : ℚ) + ((v.foldl bstep 0 : ℕ) : ℚ) /
      (2 ^ v.length - 1)), ((s.foldl bstep 0 : ℕ) : ℚ) - 2 ^ s.length *
      ((v.foldl bstep 0 : ℕ) : ℚ) / (2 ^ v.length - 1), fun k => ?_⟩
  have hrep : ∀ (k : ℕ) (a : ℕ), (((List.replicate k v).flatten.foldl bstep a : ℕ) : ℚ) =
      (a : ℚ) * 2 ^ (v.length * k) + ((v.foldl bstep 0 : ℕ) : ℚ) * (2 ^ (v.length * k) - 1) /
        (2 ^ v.length - 1) := by
    intro k
    induction k with
    | zero => intro a; simp
    | succ k ih =>
      intro a
      rw [List.replicate_succ, List.flatten_cons, List.foldl_append, ih, foldl_bstep v a]
      push_cast
      rw [show v.length * (k + 1) = v.length + v.length * k by ring, pow_add]
      field_simp
      ring
  have hlen : (List.replicate k v).flatten.length = v.length * k := by
    simp [List.length_flatten, List.sum_replicate, mul_comm]
  have hcast : numeratorWord p v s k =
      (p.foldl bstep 1 * 2 ^ (v.length * k) + (List.replicate k v).flatten.foldl bstep 0) *
        2 ^ s.length + s.foldl bstep 0 := by
    change (p ++ (List.replicate k v).flatten ++ s).foldl bstep 1 = _
    rw [List.foldl_append, foldl_bstep s, List.foldl_append,
      foldl_bstep (List.replicate k v).flatten, hlen]
  rw [hcast]
  push_cast
  have := hrep k 0
  push_cast at this
  rw [this]
  field_simp
  ring

end Words

section WeakIter

theorem collatzT_lt_three {n : ℕ} (h : n ≤ 2) : collatzT n ≤ 2 := by
  interval_cases n <;> simp [collatzT]

/-- Weakness along an orbit segment that ends at a value at least 3. -/
theorem weak_iter {W : ℕ → ℝ} (hweak : ∀ n : ℕ, 2 ≤ n → W (collatzT n) ≤ W n) (x : ℕ) :
    ∀ N, 3 ≤ collatzT^[N] x → W (collatzT^[N] x) ≤ W x := by
  intro N
  induction N with
  | zero => intro _; simp
  | succ N ih =>
    intro h
    rw [Function.iterate_succ_apply'] at h ⊢
    have h3 : 3 ≤ collatzT^[N] x := by
      by_contra hc
      have := collatzT_lt_three (show collatzT^[N] x ≤ 2 by omega)
      omega
    exact (hweak _ (by omega)).trans (ih h3)

end WeakIter

section Period

open Collatz.L5334

theorem periodLength_pos (q : ℚ) : 0 < periodLength q := by
  set Q := oddPart q.den with hQ
  have hQ0 : 0 < Q := oddPart_den_pos q
  have hodd : ¬ 2 ∣ Q := not_two_dvd_oddPart q.den_pos.ne'
  have hcop : Nat.Coprime 2 Q := (Nat.Prime.coprime_iff_not_dvd Nat.prime_two).2 hodd
  have : NeZero Q := ⟨hQ0.ne'⟩
  unfold periodLength
  rw [← hQ]
  have h1 : orderOf (ZMod.unitOfCoprime 2 hcop) = orderOf (2 : ZMod Q) := by
    rw [← orderOf_units]; rfl
  rw [← h1]
  exact orderOf_pos _

theorem periodDigit_periodic (q : ℚ) (i : ℕ) :
    periodDigit q (i + periodLength q) = periodDigit q i := by
  set Q := oddPart q.den with hQ
  set H := periodLength q with hH
  have hpow : (2 : ZMod Q) ^ H = 1 := by rw [hH, periodLength, ← hQ]; exact pow_orderOf_eq_one _
  have hmod : 2 ^ H % Q = 1 % Q := by
    have : ((2 ^ H : ℕ) : ZMod Q) = ((1 : ℕ) : ZMod Q) := by push_cast; exact hpow
    exact (ZMod.natCast_eq_natCast_iff' _ _ _).1 this
  have h := shift_eq_of_mod_eq q (i := i + H) (i' := i) (by
    rw [← hQ, pow_add]
    have : (q.num % (Q : ℤ)).toNat * (2 ^ i * 2 ^ H) =
        ((q.num % (Q : ℤ)).toNat * 2 ^ i) * 2 ^ H := by ring
    rw [this, Nat.mul_mod, hmod, ← Nat.mul_mod, mul_one])
  have := congrFun h 0
  simpa using this

end Period


section Blocks

variable {ι : Type} [Fintype ι] [DecidableEq ι] {F T : Matrix ι ι ℝ}

/-- The segment `d a, …, d (a + len - 1)` of a digit sequence. -/
def seg (d : ℕ → Bool) (a len : ℕ) : List Bool := (List.range len).map (fun i => d (a + i))

theorem seg_length (d : ℕ → Bool) (a len : ℕ) : (seg d a len).length = len := by
  simp [seg]

theorem seg_add (d : ℕ → Bool) (a l1 l2 : ℕ) :
    seg d a (l1 + l2) = seg d a l1 ++ seg d (a + l1) l2 := by
  simp only [seg, List.range_add, List.map_append, List.map_map]
  congr 1
  refine List.map_congr_left fun i _ => ?_
  simp [add_assoc]

/-- A crude growth constant for word products. -/
noncomputable def gam (F T : Matrix ι ι ℝ) : ℝ := esum F + esum T + Fintype.card ι + 1

omit [DecidableEq ι] in
theorem one_le_gam (hF : NN F) (hT : NN T) : 1 ≤ gam F T := by
  unfold gam; linarith [esum_nonneg hF, esum_nonneg hT, (Nat.cast_nonneg _ : (0 : ℝ) ≤ Fintype.card ι)]

theorem esum_wp_le (hF : NN F) (hT : NN T) (w : List Bool) :
    esum (wp F T w) ≤ gam F T ^ (w.length + 1) := by
  have hg := one_le_gam hF hT
  induction w with
  | nil =>
    simp only [wp_nil, List.length_nil, zero_add, pow_one]
    have : esum (1 : Matrix ι ι ℝ) = Fintype.card ι := by
      simp [esum, Matrix.one_apply]
    rw [this]; unfold gam; linarith [esum_nonneg hF, esum_nonneg hT]
  | cons b w ih =>
    rw [wp_cons, List.length_cons, pow_succ']
    have hb : esum (if b then T else F) ≤ gam F T := by
      unfold gam
      cases b <;> simp <;> linarith [esum_nonneg hF, esum_nonneg hT,
        (Nat.cast_nonneg _ : (0 : ℝ) ≤ Fintype.card ι)]
    calc esum ((if b then T else F) * wp F T w) ≤ esum (if b then T else F) * esum (wp F T w) :=
          esum_mul_le (by cases b <;> simpa) (wp_nn hF hT w)
      _ ≤ gam F T * gam F T ^ (w.length + 1) :=
          mul_le_mul hb ih (esum_nonneg (wp_nn hF hT w)) (by linarith)

/-- The block value: the logarithm of the (floored) entry sum of an `r`-block. -/
noncomputable def bv (F T : Matrix ι ι ℝ) (d : ℕ → Bool) (r a : ℕ) : ℝ :=
  Real.log (max (esum (wp F T (seg d a r))) 1)

theorem bv_nonneg (d : ℕ → Bool) (r a : ℕ) : 0 ≤ bv F T d r a :=
  Real.log_nonneg (le_max_right _ _)

theorem esum_seg_blocks (hF : NN F) (hT : NN T) (d : ℕ → Bool) (r a Q : ℕ) :
    esum (wp F T (seg d a (Q * r))) ≤
      gam F T * ∏ q ∈ Finset.range Q, max (esum (wp F T (seg d (a + q * r) r))) 1 := by
  induction Q with
  | zero =>
    simp only [zero_mul, Finset.range_zero, Finset.prod_empty, mul_one]
    have := esum_wp_le hF hT (F := F) (T := T) []
    simpa [seg] using this
  | succ Q ih =>
    rw [add_mul, one_mul, seg_add, wp_append, Finset.prod_range_succ]
    have h1 := esum_mul_le (wp_nn hF hT (seg d a (Q * r))) (wp_nn hF hT (seg d (a + Q * r) r))
    have h2 : 0 ≤ esum (wp F T (seg d (a + Q * r) r)) := esum_nonneg (wp_nn hF hT _)
    have h3 : 0 ≤ gam F T * ∏ q ∈ Finset.range Q, max (esum (wp F T (seg d (a + q * r) r))) 1 :=
      mul_nonneg (by linarith [one_le_gam hF hT])
        (Finset.prod_nonneg fun q _ => le_trans zero_le_one (le_max_right _ _))
    calc _ ≤ _ := h1
      _ ≤ (gam F T * ∏ q ∈ Finset.range Q, max (esum (wp F T (seg d (a + q * r) r))) 1) *
            max (esum (wp F T (seg d (a + Q * r) r))) 1 :=
          mul_le_mul ih (le_max_left _ _) h2 h3
      _ = _ := by ring

theorem periodic_sum_shift {G : ℕ → ℝ} {H : ℕ} (hG : ∀ i, G (i + H) = G i) (s : ℕ) :
    ∑ i ∈ Finset.range H, G (s + i) = ∑ i ∈ Finset.range H, G i := by
  induction s with
  | zero => simp
  | succ s ih =>
    rw [← ih]
    rcases Nat.eq_zero_or_pos H with rfl | hH
    · simp
    obtain ⟨H', rfl⟩ : ∃ H', H = H' + 1 := ⟨H - 1, by omega⟩
    have e1 : ∑ i ∈ Finset.range (H' + 1), G (s + 1 + i) =
        ∑ i ∈ Finset.range H', G (s + (i + 1)) + G (s + 1 + H') := by
      rw [Finset.sum_range_succ]
      congr 1
      exact Finset.sum_congr rfl fun i _ => by congr 1; ring
    have e2 : ∑ i ∈ Finset.range (H' + 1), G (s + i) =
        ∑ i ∈ Finset.range H', G (s + (i + 1)) + G (s + 0) := Finset.sum_range_succ' _ _
    have e3 : G (s + 1 + H') = G (s + 0) := by
      rw [show s + 1 + H' = s + (H' + 1) by ring, hG]; simp
    rw [e1, e2, e3]

/-- The segment bound: if the `r`-block values average at most `r λ` over a period, every
segment of length `m` has entry sum at most `Γ^(2r+1) e^(λ (m + h))`. -/
theorem block_bound (hF : NN F) (hT : NN T) {d : ℕ → Bool} {h r : ℕ} (hh : 0 < h) (hr : 0 < r)
    (hper : ∀ i, d (i + h) = d i) {lam : ℝ} (hlam : 0 ≤ lam)
    (havg : ∑ i ∈ Finset.range h, bv F T d r i ≤ h * (r * lam)) (s0 m : ℕ) :
    esum (wp F T (seg d s0 m)) ≤ gam F T ^ (2 * r + 1) * Real.exp (lam * (m + h)) := by
  have hg := one_le_gam hF hT
  have hg0 : 0 < gam F T := by linarith
  have hexp : 1 ≤ Real.exp (lam * (m + h)) := Real.one_le_exp (by positivity)
  by_cases hmr : m < r
  · calc esum (wp F T (seg d s0 m)) ≤ gam F T ^ (m + 1) := by
          simpa [seg_length] using esum_wp_le hF hT (seg d s0 m)
      _ ≤ gam F T ^ (2 * r + 1) := pow_le_pow_right₀ hg (by omega)
      _ ≤ _ := le_mul_of_one_le_right (by positivity) hexp
  push Not at hmr
  set P := esum (wp F T (seg d s0 m)) with hPdef
  have hP0 : 0 ≤ P := esum_nonneg (wp_nn hF hT _)
  rcases hP0.lt_or_eq with hPpos | hPz
  swap
  · rw [← hPz]; positivity
  set g : ℕ → ℝ := fun a => bv F T d r a with hg'
  -- per offset
  have hoff : ∀ o, o < r → Real.log P ≤ (2 * r + 1) * Real.log (gam F T) +
      ∑ q ∈ Finset.range ((m - o) / r), g (s0 + o + q * r) := by
    intro o ho
    set Q := (m - o) / r
    have hsplit : seg d s0 m = seg d s0 o ++ seg d (s0 + o) (Q * r) ++
        seg d (s0 + o + Q * r) (m - o - Q * r) := by
      have : Q * r ≤ m - o := Nat.div_mul_le_self _ _
      conv_lhs => rw [show m = o + (Q * r + (m - o - Q * r)) by omega]
      rw [seg_add, seg_add, ← List.append_assoc]
    have hrem : m - o - Q * r < r := by
      have h' : m - o < Q * r + r := Nat.lt_div_mul_add hr
      omega
    have h1 : P ≤ gam F T ^ (o + 1) * (gam F T * ∏ q ∈ Finset.range Q,
        max (esum (wp F T (seg d (s0 + o + q * r) r))) 1) * gam F T ^ (m - o - Q * r + 1) := by
      have hA := wp_nn hF hT (seg d s0 o)
      have hB := wp_nn hF hT (seg d (s0 + o) (Q * r))
      have hC := wp_nn hF hT (seg d (s0 + o + Q * r) (m - o - Q * r))
      have e1 := esum_mul_le hA hB
      have e2 := esum_mul_le (hA.mul hB) hC
      have e3 := esum_wp_le hF hT (seg d s0 o)
      have e4 := esum_seg_blocks hF hT d r (s0 + o) Q
      have e5 := esum_wp_le hF hT (seg d (s0 + o + Q * r) (m - o - Q * r))
      rw [seg_length] at e3 e5
      have hpw : ∀ k : ℕ, 0 ≤ gam F T ^ k := fun k => pow_nonneg hg0.le k
      have hprod0 : 0 ≤ gam F T * ∏ q ∈ Finset.range Q,
          max (esum (wp F T (seg d (s0 + o + q * r) r))) 1 :=
        mul_nonneg hg0.le (Finset.prod_nonneg fun q _ => le_trans zero_le_one (le_max_right _ _))
      have e6 : esum (wp F T (seg d s0 o) * wp F T (seg d (s0 + o) (Q * r))) ≤
          gam F T ^ (o + 1) * (gam F T * ∏ q ∈ Finset.range Q,
            max (esum (wp F T (seg d (s0 + o + q * r) r))) 1) :=
        e1.trans (mul_le_mul e3 e4 (esum_nonneg hB) (hpw _))
      have e7 := mul_le_mul e6 e5 (esum_nonneg hC) (mul_nonneg (hpw _) hprod0)
      have e8 : P = esum (wp F T (seg d s0 o) * wp F T (seg d (s0 + o) (Q * r)) *
          wp F T (seg d (s0 + o + Q * r) (m - o - Q * r))) := by
        rw [hPdef, hsplit, wp_append, wp_append]
      rw [e8]
      exact e2.trans e7
    have hprod : 0 < ∏ q ∈ Finset.range Q, max (esum (wp F T (seg d (s0 + o + q * r) r))) 1 :=
      Finset.prod_pos fun q _ => lt_of_lt_of_le zero_lt_one (le_max_right _ _)
    have h2 := Real.log_le_log hPpos h1
    have hm1 : ∀ q ∈ Finset.range Q, max (esum (wp F T (seg d (s0 + o + q * r) r))) 1 ≠ 0 :=
      fun q _ => (lt_of_lt_of_le zero_lt_one (le_max_right _ _)).ne'
    rw [Real.log_mul (mul_ne_zero (pow_pos hg0 _).ne' (mul_ne_zero hg0.ne' hprod.ne'))
        (pow_pos hg0 _).ne', Real.log_mul (pow_pos hg0 _).ne' (mul_ne_zero hg0.ne' hprod.ne'),
      Real.log_mul hg0.ne' hprod.ne', Real.log_prod hm1, Real.log_pow, Real.log_pow] at h2
    have hlg : 0 ≤ Real.log (gam F T) := Real.log_nonneg hg
    have : ((o + 1 : ℕ) : ℝ) * Real.log (gam F T) + Real.log (gam F T) +
        ((m - o - Q * r + 1 : ℕ) : ℝ) * Real.log (gam F T) ≤ (2 * r + 1) * Real.log (gam F T) := by
      have ho' : ((o + 1 : ℕ) : ℝ) + 1 + ((m - o - Q * r + 1 : ℕ) : ℝ) ≤ 2 * r + 1 := by
        have : o + 1 + 1 + (m - o - Q * r + 1) ≤ 2 * r + 1 := by omega
        exact_mod_cast this
      nlinarith
    simp only [hg', bv] at h2 ⊢
    linarith
  -- average over offsets
  have hsum : (r : ℝ) * Real.log P ≤ r * ((2 * r + 1) * Real.log (gam F T)) +
      ∑ o ∈ Finset.range r, ∑ q ∈ Finset.range ((m - o) / r), g (s0 + o + q * r) := by
    have := Finset.sum_le_sum (s := Finset.range r) fun o ho => hoff o (Finset.mem_range.1 ho)
    simp only [Finset.sum_const, Finset.card_range, nsmul_eq_mul, Finset.sum_add_distrib] at this
    linarith
  have hgnn : ∀ a, 0 ≤ g a := fun a => bv_nonneg d r a
  have hdouble : ∑ o ∈ Finset.range r, ∑ q ∈ Finset.range ((m - o) / r), g (s0 + o + q * r) ≤
      ∑ i ∈ Finset.range m, g (s0 + i) := by
    rw [Finset.sum_sigma']
    have hinj : Set.InjOn (fun x : (_ : ℕ) × ℕ => x.1 + x.2 * r)
        ((Finset.range r).sigma fun o => Finset.range ((m - o) / r) : Set ((_ : ℕ) × ℕ)) := by
      rintro ⟨o, q⟩ hx ⟨o', q'⟩ hx' he
      simp only [Finset.coe_sigma, Set.mem_sigma_iff, Finset.coe_range, Set.mem_Iio] at hx hx'
      simp only at he
      have h1 : (o + q * r) % r = o := by rw [Nat.add_mul_mod_self_right, Nat.mod_eq_of_lt hx.1]
      have h2 : (o' + q' * r) % r = o' := by rw [Nat.add_mul_mod_self_right, Nat.mod_eq_of_lt hx'.1]
      have hoo : o = o' := by rw [← h1, ← h2, he]
      subst hoo
      have : q * r = q' * r := by omega
      have hqq : q = q' := Nat.eq_of_mul_eq_mul_right hr this
      subst hqq; rfl
    have e := Finset.sum_image (f := fun i => g (s0 + i)) hinj
    have e' : ∑ x ∈ (Finset.range r).sigma fun o => Finset.range ((m - o) / r),
        g (s0 + x.1 + x.2 * r) = ∑ x ∈ (Finset.range r).sigma fun o => Finset.range ((m - o) / r),
        g (s0 + (x.1 + x.2 * r)) := Finset.sum_congr rfl fun x _ => by rw [add_assoc]
    rw [e', ← e]
    refine Finset.sum_le_sum_of_subset_of_nonneg ?_ fun i _ _ => hgnn _
    intro i hi
    simp only [Finset.mem_image, Finset.mem_sigma, Finset.mem_range] at hi
    obtain ⟨⟨o, q⟩, ⟨ho, hq⟩, rfl⟩ := hi
    simp only [Finset.mem_range]
    have : (q + 1) * r ≤ m - o :=
      calc (q + 1) * r ≤ (m - o) / r * r := Nat.mul_le_mul_right _ hq
        _ ≤ m - o := Nat.div_mul_le_self _ _
    rw [add_mul, one_mul] at this
    omega
  -- periodic window
  have hgper : ∀ a, g (a + h) = g a := by
    intro a
    simp only [hg', bv, seg]
    congr 4
    refine List.map_congr_left fun i _ => ?_
    rw [show a + h + i = (a + i) + h by ring, hper]
  have hwin : ∑ i ∈ Finset.range m, g (s0 + i) ≤ (m + h) * (r * lam) := by
    have hm1 : m ≤ h * (m / h + 1) := by
      have := Nat.lt_div_mul_add (a := m) hh
      nlinarith
    have hper' : ∀ i, (fun i => g (s0 + i)) (i + h) = (fun i => g (s0 + i)) i := fun i => by
      simp only; rw [← add_assoc, hgper]
    calc ∑ i ∈ Finset.range m, g (s0 + i) ≤ ∑ i ∈ Finset.range (h * (m / h + 1)), g (s0 + i) :=
          Finset.sum_le_sum_of_subset_of_nonneg (Finset.range_mono hm1) fun i _ _ => hgnn _
      _ = (m / h + 1 : ℕ) * ∑ i ∈ Finset.range h, g (s0 + i) :=
          Collatz.L5334.sum_range_mul_of_periodic hper' _
      _ = (m / h + 1 : ℕ) * ∑ i ∈ Finset.range h, g i := by
          rw [periodic_sum_shift hgper s0]
      _ ≤ (m / h + 1 : ℕ) * (h * (r * lam)) :=
          mul_le_mul_of_nonneg_left havg (by positivity)
      _ ≤ (m + h) * (r * lam) := by
          rw [← mul_assoc]
          refine mul_le_mul_of_nonneg_right ?_ (by positivity)
          have : (m / h + 1) * h ≤ m + h := by
            rw [add_mul, one_mul]; exact Nat.add_le_add_right (Nat.div_mul_le_self m h) h
          exact_mod_cast this
  have hr0 : (0 : ℝ) < r := by exact_mod_cast hr
  have hlog : Real.log P ≤ (2 * r + 1) * Real.log (gam F T) + lam * (m + h) := by
    have h2 : (r : ℝ) * Real.log P ≤ r * ((2 * r + 1) * Real.log (gam F T) + lam * (m + h)) := by
      calc (r : ℝ) * Real.log P ≤ r * ((2 * r + 1) * Real.log (gam F T)) +
            ∑ o ∈ Finset.range r, ∑ q ∈ Finset.range ((m - o) / r), g (s0 + o + q * r) := hsum
        _ ≤ r * ((2 * r + 1) * Real.log (gam F T)) + (m + h) * (r * lam) := by
            linarith [hdouble, hwin]
        _ = _ := by ring
    exact le_of_mul_le_mul_left h2 hr0
  have hlp : (2 * (r : ℝ) + 1) * Real.log (gam F T) = Real.log (gam F T ^ (2 * r + 1)) := by
    rw [Real.log_pow]; push_cast; ring
  calc P = Real.exp (Real.log P) := (Real.exp_log hPpos).symm
    _ ≤ Real.exp ((2 * r + 1) * Real.log (gam F T) + lam * (m + h)) := Real.exp_le_exp.2 hlog
    _ = gam F T ^ (2 * r + 1) * Real.exp (lam * (m + h)) := by
        rw [Real.exp_add, hlp, Real.exp_log (pow_pos hg0 _)]

end Blocks


section TestFunction

open Collatz.L5334 MeasureTheory

variable {ι : Type} [Fintype ι] [DecidableEq ι] {F T : Matrix ι ι ℝ}

theorem natWord_eq_map (r z : ℕ) :
    natWord r z = (List.range r).map (fun i => z.testBit (r - 1 - i)) := by
  induction r generalizing z with
  | zero => rfl
  | succ r ih =>
    rw [natWord, ih, List.range_succ, List.map_append, List.map_singleton]
    congr 1
    · refine List.map_congr_left fun i hi => ?_
      have hi' := List.mem_range.1 hi
      rw [show r + 1 - 1 - i = (r - 1 - i) + 1 by omega, ← Nat.testBit_div_two]
    · congr 1
      rw [show r + 1 - 1 - r = 0 by omega, Nat.testBit_zero]

theorem map_extendBlock_blockOf (r z : ℕ) :
    (List.range r).map (extendBlock r (blockOf r z)) = natWord r z := by
  rw [natWord_eq_map]
  refine List.map_congr_left fun i hi => ?_
  have hi' := List.mem_range.1 hi
  simp [extendBlock, blockOf, hi']

omit [DecidableEq ι] in
theorem esum_sum {s : Finset ℕ} (A : ℕ → Matrix ι ι ℝ) :
    esum (∑ z ∈ s, A z) = ∑ z ∈ s, esum (A z) := by
  simp only [esum, Matrix.sum_apply]
  exact (Finset.sum_congr rfl fun i _ => Finset.sum_comm).trans Finset.sum_comm

/-- The `r`-block test function `ω ↦ log max(esum A_{ω_0 … ω_{r-1}}, 1)`. -/
noncomputable def blockFun (F T : Matrix ι ι ℝ) (r : ℕ) : BoundedContinuousFunction (ℕ → Bool) ℝ :=
  BoundedContinuousFunction.mkOfCompact
    ⟨fun ω => Real.log (max (esum (wp F T ((List.range r).map
        (extendBlock r ((Finset.range r).restrict ω))))) 1),
      (continuous_of_discreteTopology (f := fun x : Finset.range r → Bool =>
        Real.log (max (esum (wp F T ((List.range r).map (extendBlock r x)))) 1))).comp
        (continuous_pi fun _ => continuous_apply _)⟩

theorem map_extendBlock_restrict (r : ℕ) (ω : ℕ → Bool) :
    (List.range r).map (extendBlock r ((Finset.range r).restrict ω)) = (List.range r).map ω := by
  refine List.map_congr_left fun i hi => ?_
  have hi' := List.mem_range.1 hi
  simp [extendBlock, hi']

theorem blockFun_apply (r : ℕ) (ω : ℕ → Bool) :
    blockFun F T r ω = Real.log (max (esum (wp F T ((List.range r).map ω))) 1) := by
  show Real.log (max (esum (wp F T ((List.range r).map
        (extendBlock r ((Finset.range r).restrict ω))))) 1) = _
  rw [map_extendBlock_restrict]

/-- The Bernoulli integral of the block function is at most `log(2^(-r) esum(M^r) + 1)`. -/
theorem integral_blockFun_le (hF : NN F) (hT : NN T) (r : ℕ) :
    ∫ ω, blockFun F T r ω ∂fairBernoulli ≤ Real.log ((2⁻¹ : ℝ) ^ r * esum ((F + T) ^ r) + 1) := by
  have htr : ∀ ω, blockFun F T r (truncate r ω) = blockFun F T r ω := by
    intro ω
    rw [blockFun_apply, blockFun_apply]
    congr 4
    refine List.map_congr_left fun i hi => ?_
    exact truncate_apply_of_lt ω (List.mem_range.1 hi)
  have h1 : ∫ ω, blockFun F T r ω ∂fairBernoulli =
      ∑ z ∈ Finset.range (2 ^ r), (2⁻¹ : ℝ) ^ r *
        Real.log (max (esum (wp F T (natWord r z))) 1) := by
    rw [← integral_congr_ae (Filter.Eventually.of_forall htr),
      integral_truncate_fairBernoulli r (blockFun F T r),
      sum_blocks_eq r (fun x => (2⁻¹ : ℝ) ^ r * blockFun F T r (extendBlock r x))]
    refine Finset.sum_congr rfl fun z _ => ?_
    rw [blockFun_apply, ← map_extendBlock_blockOf r z]
  rw [h1]
  set y : ℕ → ℝ := fun z => max (esum (wp F T (natWord r z))) 1 with hy
  set Y := ∑ z ∈ Finset.range (2 ^ r), (2⁻¹ : ℝ) ^ r * y z with hY
  have hy1 : ∀ z, 1 ≤ y z := fun z => le_max_right _ _
  have hw : ∑ _z ∈ Finset.range (2 ^ r), (2⁻¹ : ℝ) ^ r = 1 := by
    simp
  have hY1 : 1 ≤ Y := by
    calc (1 : ℝ) = ∑ _z ∈ Finset.range (2 ^ r), (2⁻¹ : ℝ) ^ r * 1 := by simp only [mul_one, hw]
      _ ≤ Y := Finset.sum_le_sum fun z _ => mul_le_mul_of_nonneg_left (hy1 z) (by positivity)
  have hY0 : 0 < Y := by linarith
  have hjensen : ∑ z ∈ Finset.range (2 ^ r), (2⁻¹ : ℝ) ^ r * Real.log (y z) ≤ Real.log Y := by
    have hz : ∀ z, Real.log (y z) ≤ Real.log Y + y z / Y - 1 := by
      intro z
      have := Real.log_le_sub_one_of_pos (show 0 < y z / Y by
        exact div_pos (by linarith [hy1 z]) hY0)
      rw [Real.log_div (by linarith [hy1 z]) hY0.ne'] at this
      linarith
    calc ∑ z ∈ Finset.range (2 ^ r), (2⁻¹ : ℝ) ^ r * Real.log (y z)
        ≤ ∑ z ∈ Finset.range (2 ^ r), (2⁻¹ : ℝ) ^ r * (Real.log Y + y z / Y - 1) :=
          Finset.sum_le_sum fun z _ => mul_le_mul_of_nonneg_left (hz z) (by positivity)
      _ = Real.log Y * ∑ _z ∈ Finset.range (2 ^ r), (2⁻¹ : ℝ) ^ r + Y / Y -
            ∑ _z ∈ Finset.range (2 ^ r), (2⁻¹ : ℝ) ^ r := by
          rw [hY]
          simp only [mul_add, mul_sub, Finset.sum_add_distrib, Finset.sum_sub_distrib,
            Finset.sum_div, Finset.mul_sum]
          congr 1
          · congr 1
            · exact Finset.sum_congr rfl fun z _ => by ring
            · exact Finset.sum_congr rfl fun z _ => by ring
          · exact Finset.sum_congr rfl fun z _ => by ring
      _ = Real.log Y := by rw [hw, div_self hY0.ne']; ring
  have hYle : Y ≤ (2⁻¹ : ℝ) ^ r * esum ((F + T) ^ r) + 1 := by
    rw [← sum_wp_natWord r, esum_sum, Finset.mul_sum, ← hw, ← Finset.sum_add_distrib]
    refine Finset.sum_le_sum fun z _ => ?_
    have h1 : y z ≤ esum (wp F T (natWord r z)) + 1 :=
      max_le (by linarith) (by linarith [esum_nonneg (wp_nn hF hT (natWord r z))])
    have h2 : (0 : ℝ) ≤ (2⁻¹ : ℝ) ^ r := by positivity
    nlinarith
  exact hjensen.trans (Real.log_le_log hY0 hYle)

/-- The period average of the block values, from closeness of the period measure to fair
Bernoulli. -/
theorem period_block_avg (hF : NN F) (hT : NN T) {ρ : ℝ} (hρ2 : 2 < ρ)
    (hρle : ∀ μ ∈ spectrum ℂ (cx (F + T)), ‖μ‖ ≤ ρ) {θ : ℝ} (hθ : 1 < θ) :
    ∃ r : ℕ, 0 < r ∧ ∀ q : ℚ,
      |∫ ω, blockFun F T r ω ∂(periodMeasure q) - ∫ ω, blockFun F T r ω ∂fairBernoulli| < 1 →
        ∑ i ∈ Finset.range (periodLength q), bv F T (periodDigit q) r i ≤
          periodLength q * (r * Real.log (ρ * θ / 2)) := by
  set θ1 := (1 + θ) / 2 with hθ1
  have hθ1' : 1 < θ1 := by rw [hθ1]; linarith
  have hθθ1 : θ1 < θ := by rw [hθ1]; linarith
  have hρ0 : 0 < ρ := by linarith
  obtain ⟨C, hC0, hC⟩ := esum_pow_le (hF.add hT) hρ0.le hρle (show ρ < ρ * θ1 by nlinarith)
  have hb1 : 1 < ρ * θ1 / 2 := by nlinarith
  have hlq : 0 < Real.log (θ / θ1) := Real.log_pos (by rw [one_lt_div (by linarith)]; exact hθθ1)
  set r := ⌈(Real.log (C + 1) + 1) / Real.log (θ / θ1)⌉₊ + 1 with hr
  have hr0 : 0 < r := by omega
  refine ⟨r, hr0, fun q hq => ?_⟩
  have hB := integral_blockFun_le hF hT r (F := F) (T := T)
  have hBle : (2⁻¹ : ℝ) ^ r * esum ((F + T) ^ r) + 1 ≤ (C + 1) * (ρ * θ1 / 2) ^ r := by
    have h1 : (2⁻¹ : ℝ) ^ r * esum ((F + T) ^ r) ≤ C * (ρ * θ1 / 2) ^ r := by
      calc (2⁻¹ : ℝ) ^ r * esum ((F + T) ^ r) ≤ (2⁻¹ : ℝ) ^ r * (C * (ρ * θ1) ^ r) :=
            mul_le_mul_of_nonneg_left (hC r) (by positivity)
        _ = C * (ρ * θ1 / 2) ^ r := by rw [div_eq_mul_inv, mul_pow, mul_pow, mul_pow]; ring
    have h2 : (1 : ℝ) ≤ (ρ * θ1 / 2) ^ r := one_le_pow₀ hb1.le
    nlinarith
  have hlogB : Real.log ((2⁻¹ : ℝ) ^ r * esum ((F + T) ^ r) + 1) ≤
      Real.log (C + 1) + r * Real.log (ρ * θ1 / 2) := by
    have hpos : 0 < (2⁻¹ : ℝ) ^ r * esum ((F + T) ^ r) + 1 := by
      have := esum_nonneg ((hF.add hT).pow r); positivity
    calc _ ≤ Real.log ((C + 1) * (ρ * θ1 / 2) ^ r) := Real.log_le_log hpos hBle
      _ = _ := by rw [Real.log_mul (by linarith) (by positivity), Real.log_pow]
  have hrbig : Real.log (C + 1) + 1 ≤ r * Real.log (θ / θ1) := by
    have h1 := Nat.le_ceil ((Real.log (C + 1) + 1) / Real.log (θ / θ1))
    rw [div_le_iff₀ hlq] at h1
    have h2 : ((⌈(Real.log (C + 1) + 1) / Real.log (θ / θ1)⌉₊ : ℕ) : ℝ) ≤ r := by
      rw [hr]; push_cast; linarith
    nlinarith
  have hsplit : Real.log (ρ * θ / 2) = Real.log (ρ * θ1 / 2) + Real.log (θ / θ1) := by
    rw [← Real.log_mul (by positivity) (by positivity)]
    congr 1
    field_simp
  have hP := integral_periodMeasure q (blockFun F T r)
  have hH : 0 < periodLength q := periodLength_pos q
  have hHr : (0 : ℝ) < periodLength q := by exact_mod_cast hH
  have hsum_eq : ∑ i ∈ Finset.range (periodLength q),
      blockFun F T r (fun n => periodDigit q (i + n)) =
      ∑ i ∈ Finset.range (periodLength q), bv F T (periodDigit q) r i := by
    refine Finset.sum_congr rfl fun i _ => ?_
    rw [blockFun_apply]; rfl
  rw [hsum_eq] at hP
  have hint : ∫ ω, blockFun F T r ω ∂(periodMeasure q) ≤ r * Real.log (ρ * θ / 2) := by
    have := (abs_lt.1 hq).2
    rw [hsplit]
    nlinarith
  rw [hP] at hint
  rw [inv_mul_le_iff₀ hHr] at hint
  exact hint

end TestFunction


section PBHelpers

open Collatz.L5334

variable {ι : Type} [Fintype ι] [DecidableEq ι]

omit [DecidableEq ι] in
theorem triple_lower {x β : ι → ℝ} {B C : Matrix ι ι ℝ} (hx : ∀ i, 0 ≤ x i) (hB : NN B)
    (hC : NN C) (hβ : ∀ i, 0 ≤ β i) (i j : ι) :
    x i * B i j * (C *ᵥ β) j ≤ (x ᵥ* (B * C)) ⬝ᵥ β := by
  rw [← Matrix.vecMul_vecMul, ← Matrix.dotProduct_mulVec]
  have hCβ : ∀ k, 0 ≤ (C *ᵥ β) k := fun k => Finset.sum_nonneg fun l _ => mul_nonneg (hC k l) (hβ l)
  have hxB : ∀ k, 0 ≤ (x ᵥ* B) k := fun k => Finset.sum_nonneg fun l _ => mul_nonneg (hx l) (hB l k)
  calc x i * B i j * (C *ᵥ β) j ≤ (x ᵥ* B) j * (C *ᵥ β) j := by
        refine mul_le_mul_of_nonneg_right ?_ (hCβ j)
        exact Finset.single_le_sum (f := fun l => x l * B l j) (fun l _ => mul_nonneg (hx l) (hB l j))
          (Finset.mem_univ i)
    _ ≤ (x ᵥ* B) ⬝ᵥ (C *ᵥ β) := Finset.single_le_sum (f := fun k => (x ᵥ* B) k * (C *ᵥ β) k)
        (fun k _ => mul_nonneg (hxB k) (hCβ k)) (Finset.mem_univ j)

omit [DecidableEq ι] in
theorem exists_big_entry [Nonempty ι] {B : Matrix ι ι ℝ} {c : ℝ} (h : c ≤ esum B) :
    ∃ i j, c ≤ (Fintype.card ι : ℝ) ^ 2 * B i j := by
  by_contra hc
  push Not at hc
  have hcard : (0 : ℝ) < Fintype.card ι := by exact_mod_cast Fintype.card_pos
  have h1 : esum B < ∑ _i : ι, ∑ _j : ι, c / (Fintype.card ι : ℝ) ^ 2 := by
    unfold esum
    refine Finset.sum_lt_sum_of_nonempty Finset.univ_nonempty fun i _ =>
      Finset.sum_lt_sum_of_nonempty Finset.univ_nonempty fun j _ => ?_
    rw [lt_div_iff₀ (by positivity)]
    linarith [hc i j]
  have h2 : ∑ _i : ι, ∑ _j : ι, c / (Fintype.card ι : ℝ) ^ 2 = c := by
    simp only [Finset.sum_const, Finset.card_univ, nsmul_eq_mul]
    field_simp
  linarith

theorem size_le_of_inverseSource {x t j n e : ℕ} (hx : (x : ℚ) = inverseSource t j n)
    (hn : n < 2 ^ e) : x.size ≤ t + j + e := by
  rw [Nat.size_le]
  have h1 : ((x + 1 : ℕ) : ℚ) * 3 ^ t = 2 ^ t * (2 ^ j * n + 1) := by
    push_cast; rw [hx, inverseSource]; field_simp; ring
  have h2 : (x + 1) * 3 ^ t = 2 ^ t * (2 ^ j * n + 1) := by exact_mod_cast h1
  have h3 : x + 1 ≤ 2 ^ t * (2 ^ j * n + 1) := by
    calc x + 1 ≤ (x + 1) * 3 ^ t := Nat.le_mul_of_pos_right _ (by positivity)
      _ = _ := h2
  have h4 : 2 ^ j * n + 1 ≤ 2 ^ j * 2 ^ e := by
    have : n + 1 ≤ 2 ^ e := hn
    nlinarith [Nat.one_le_two_pow (n := j)]
  have h5 : 2 ^ t * (2 ^ j * n + 1) ≤ 2 ^ (t + j + e) := by
    rw [pow_add, pow_add, mul_assoc]; exact Nat.mul_le_mul_left _ h4
  omega

theorem exists_theta {ρ rr : ℝ} {l : ℕ} (h : (ρ / 2) ^ l < rr) :
    ∃ θ : ℝ, 1 < θ ∧ (ρ * θ / 2) ^ l < rr := by
  have hc : Continuous fun t : ℝ => (ρ * t / 2) ^ l := by fun_prop
  have hev : ∀ᶠ t in nhds (1 : ℝ), (ρ * t / 2) ^ l < rr :=
    hc.continuousAt.eventually_lt continuousAt_const (by simpa using h)
  obtain ⟨ε, hε, hball⟩ := Metric.eventually_nhds_iff.1 hev
  refine ⟨1 + ε / 2, by linarith, hball ?_⟩
  rw [Real.dist_eq, abs_lt]; constructor <;> linarith

end PBHelpers


section PeriodicBound

open Collatz.L5334

variable {ι : Type} [Fintype ι] [DecidableEq ι]

/-- The periodic spectral bound (PB): every eigenvalue of a word product `A_v` has modulus at
most `(ρ/2)^|v|`. -/
theorem periodic_bound [Nonempty ι] {F T : Matrix ι ι ℝ} {α β : ι → ℝ} (hF : NN F) (hT : NN T)
    (hα : ∀ i, 0 ≤ α i) (hβ : ∀ i, 0 < β i) (hTr : ∀ i, ∃ j, 0 < T i j)
    (hreach : ∀ i, ∃ w, 0 < (α ᵥ* wp F T w) i)
    (hweak : ∀ n : ℕ, 2 ≤ n → rowSeries α β F T (collatzT n) ≤ rowSeries α β F T n)
    {ρ : ℝ} (hρ2 : 2 < ρ) (hρle : ∀ μ ∈ spectrum ℂ (cx (F + T)), ‖μ‖ ≤ ρ)
    (v : List Bool) (hv : v ≠ []) (μ : ℂ) (hμ : μ ∈ spectrum ℂ (cx (wp F T v))) :
    ‖μ‖ ≤ (ρ / 2) ^ v.length := by
  classical
  by_contra hlt
  push Not at hlt
  set rr := ‖μ‖ with hrr
  set l := v.length with hl
  have hl0 : 0 < l := List.length_pos_iff.2 hv
  have hρ0 : 0 < ρ := by linarith
  obtain ⟨θ, hθ, hθr⟩ := exists_theta hlt
  have hb1 : 1 < ρ * θ / 2 := by nlinarith
  set lam := Real.log (ρ * θ / 2) with hlam
  have hlam0 : 0 < lam := Real.log_pos hb1
  obtain ⟨r, hr0, havg⟩ := period_block_avg hF hT hρ2 hρle hθ
  -- the lower bound along an infinite set of exponents
  have hbig : ∀ k : ℕ, ∃ ij : ι × ι, rr ^ k ≤ (Fintype.card ι : ℝ) ^ 2 * (wp F T v ^ k) ij.1 ij.2 := by
    intro k
    have h1 := norm_pow_le_of_mem' hμ k
    rw [cx_pow] at h1
    obtain ⟨i, j, h⟩ := exists_big_entry (h1.trans (norm_cx_le_esum ((wp_nn hF hT v).pow k)))
    exact ⟨(i, j), h⟩
  choose pk hpk using hbig
  obtain ⟨⟨i, j⟩, hinf⟩ := Finite.exists_infinite_fiber pk
  have hE0 : (pk ⁻¹' {(i, j)}).Infinite := Set.infinite_coe_iff.1 hinf
  obtain ⟨p, hp⟩ := hreach i
  -- a suffix making the numerators units
  obtain ⟨s, hs, hEinf⟩ : ∃ s : List Bool, (s = [] ∨ s = [true]) ∧
      {k | k ∈ pk ⁻¹' {(i, j)} ∧ ¬ 3 ∣ numeratorWord p v s k}.Infinite := by
    have hcover : pk ⁻¹' {(i, j)} ⊆ {k | k ∈ pk ⁻¹' {(i, j)} ∧ ¬ 3 ∣ numeratorWord p v [] k} ∪
        {k | k ∈ pk ⁻¹' {(i, j)} ∧ ¬ 3 ∣ numeratorWord p v [true] k} := by
      intro k hk
      by_cases h3 : 3 ∣ numeratorWord p v [] k
      · right; refine ⟨hk, ?_⟩; rw [numeratorWord_true]; omega
      · left; exact ⟨hk, h3⟩
    rcases Set.infinite_union.1 (hE0.mono hcover) with h | h
    · exact ⟨[], Or.inl rfl, h⟩
    · exact ⟨[true], Or.inr rfl, h⟩
  set E := {k | k ∈ pk ⁻¹' {(i, j)} ∧ ¬ 3 ∣ numeratorWord p v s k} with hEdef
  have hκ : 0 < (wp F T s *ᵥ β) j := by
    rcases hs with rfl | rfl
    · simpa [Matrix.mulVec, dotProduct, Matrix.one_apply] using hβ j
    · obtain ⟨j', hj'⟩ := hTr j
      rw [wp_singleton]
      simp only [ite_true]
      calc (0 : ℝ) < T j j' * β j' := mul_pos hj' (hβ j')
        _ ≤ (T *ᵥ β) j := Finset.single_le_sum (f := fun l => T j l * β l)
            (fun l _ => mul_nonneg (hT j l) (hβ l).le) (Finset.mem_univ j')
  have hcard : (0 : ℝ) < Fintype.card ι := by exact_mod_cast Fintype.card_pos
  set c0 := (α ᵥ* wp F T p) i * (wp F T s *ᵥ β) j / (Fintype.card ι : ℝ) ^ 2 with hc0
  have hc0pos : 0 < c0 := by positivity
  have hlower : ∀ k ∈ E, c0 * rr ^ k ≤ rowSeries α β F T (numeratorWord p v s k) := by
    intro k hk
    have hkij : pk k = (i, j) := hk.1
    have h1 := hpk k
    rw [hkij] at h1
    have hx : ∀ l, 0 ≤ (α ᵥ* wp F T p) l := vecMul_nonneg' hα (wp_nn hF hT p)
    have h2 := triple_lower hx ((wp_nn hF hT v).pow k) (wp_nn hF hT s) (fun l => (hβ l).le) i j
    rw [rowSeries_numeratorWord, mul_assoc, ← Matrix.vecMul_vecMul]
    refine le_trans ?_ h2
    rw [hc0, div_mul_eq_mul_div, div_le_iff₀ (by positivity)]
    have hxi := hx i
    have := mul_le_mul_of_nonneg_left h1 (mul_nonneg hxi hκ.le)
    nlinarith
  -- the inverse segments, end pieces and normal periods of L5334
  obtain ⟨A, B, hAB⟩ := numeratorWord_affine p v s hl0
  have h3E : ∀ k ∈ E, ¬ 3 ∣ numeratorWord p v s k := fun k hk => hk.2
  obtain ⟨jt, E', hseg, ⟨t0, hpcs⟩, hnorm⟩ := Collatz.L5334.claim p v s hl0 A B hAB E hEinf h3E
  obtain ⟨t1, ht1⟩ := hnorm (blockFun F T r) 1 one_pos
  set t := max t0 t1 with ht
  set Cq := leadCoeff A t (jt t) with hCq
  set h := periodLength Cq with hh
  have hhpos : 0 < h := periodLength_pos Cq
  have havg' := havg Cq (ht1 t (le_max_right _ _) Cq rfl)
  have hblock := block_bound hF hT hhpos hr0 (periodDigit_periodic Cq) hlam0.le havg'
  obtain ⟨hE'sub, hE'inf, K0, hK0⟩ := hseg t
  obtain ⟨Lb, K1, hK1⟩ := hpcs t (le_max_left _ _)
  set Γ := gam F T with hΓ
  have hΓ1 : 1 ≤ Γ := one_le_gam hF hT
  set Kt := (∑ i, α i) * (∑ j, β j) * (Γ ^ (Lb + 1) * Γ ^ (Lb + 1) * Γ ^ (2 * r + 1)) *
    Real.exp (lam * (h + (t + jt t + p.length + s.length))) with hKt
  have hsα : 0 ≤ ∑ i, α i := Finset.sum_nonneg fun i _ => hα i
  have hsβ : 0 ≤ ∑ j, β j := Finset.sum_nonneg fun j _ => (hβ j).le
  -- the upper bound on the inverse sources
  have hupper : ∀ k ∈ E' t, max (max K0 K1) 2 ≤ k →
      c0 * rr ^ k ≤ Kt * ((ρ * θ / 2) ^ l) ^ k := by
    intro k hk hkK
    obtain ⟨x, hx, hxpos, -, -, -, hxn⟩ := hK0 k hk (le_trans (le_trans (le_max_left _ _)
      (le_max_left _ _)) hkK)
    obtain ⟨P, S, s0, m, hPl, hSl, hbin⟩ := hK1 k hk (le_trans (le_trans (le_max_right _ _)
      (le_max_left _ _)) hkK) x hx
    have hnk3 : 3 ≤ numeratorWord p v s k := by
      have h1 := numeratorWord_ge p v s k
      have h2 : 2 ^ 2 ≤ 2 ^ (v.length * k) :=
        Nat.pow_le_pow_right (by norm_num) (by nlinarith [le_max_right (max K0 K1) 2])
      omega
    have hW1 : rowSeries α β F T (numeratorWord p v s k) ≤ rowSeries α β F T x := by
      have := weak_iter hweak x (t + jt t) (by rw [hxn]; exact hnk3)
      rwa [hxn] at this
    have hW2 : rowSeries α β F T x ≤ (∑ i, α i) * esum (wp F T (binTail x)) * ∑ j, β j := by
      unfold rowSeries rowState
      rw [abMat_binTail x hxpos]
      exact vecMul_dot_le hα (wp_nn hF hT _) (fun j => (hβ j).le)
    -- the length of the middle segment
    have hnlt : numeratorWord p v s k < 2 ^ (p.length + l * k + s.length + 1) := by
      have := wordValue_lt (p ++ (List.replicate k v).flatten ++ s)
      have hlen : (p ++ (List.replicate k v).flatten ++ s).length = p.length + l * k + s.length := by
        simp [List.length_flatten, List.sum_replicate, mul_comm, hl]; omega
      rw [hlen] at this
      exact this
    have hsize := size_le_of_inverseSource hx hnlt
    have hm : m ≤ t + jt t + p.length + s.length + l * k := by
      have h1 := congrArg List.length hbin
      rw [binTail_length] at h1
      simp only [List.length_append, List.length_map, List.length_range] at h1
      omega
    have hseg_eq : (List.range m).map (fun i => periodDigit Cq (s0 + i)) = seg (periodDigit Cq) s0 m :=
      rfl
    rw [hseg_eq] at hbin
    have hP := esum_wp_le hF hT P
    have hS := esum_wp_le hF hT S
    have hmid := hblock s0 m
    have hPΓ : esum (wp F T P) ≤ Γ ^ (Lb + 1) :=
      hP.trans (pow_le_pow_right₀ hΓ1 (by omega))
    have hSΓ : esum (wp F T S) ≤ Γ ^ (Lb + 1) :=
      hS.trans (pow_le_pow_right₀ hΓ1 (by omega))
    have hprod : esum (wp F T (binTail x)) ≤
        Γ ^ (Lb + 1) * Γ ^ (Lb + 1) * Γ ^ (2 * r + 1) * Real.exp (lam * (m + h)) := by
      rw [hbin, wp_append, wp_append]
      have e1 := esum_mul_le (wp_nn hF hT P) (wp_nn hF hT (seg (periodDigit Cq) s0 m))
      have e2 := esum_mul_le ((wp_nn hF hT P).mul (wp_nn hF hT (seg (periodDigit Cq) s0 m)))
        (wp_nn hF hT S)
      have hpw : ∀ n : ℕ, 0 ≤ Γ ^ n := fun n => pow_nonneg (by linarith) n
      have e3 : esum (wp F T P * wp F T (seg (periodDigit Cq) s0 m)) ≤
          Γ ^ (Lb + 1) * (Γ ^ (2 * r + 1) * Real.exp (lam * (m + h))) :=
        e1.trans (mul_le_mul hPΓ hmid (esum_nonneg (wp_nn hF hT _)) (hpw _))
      have e4 := mul_le_mul e3 hSΓ (esum_nonneg (wp_nn hF hT S))
        (mul_nonneg (hpw _) (mul_nonneg (hpw _) (Real.exp_pos _).le))
      calc _ ≤ _ := e2
        _ ≤ _ := e4
        _ = _ := by ring
    have hexp : Real.exp (lam * (m + h)) ≤
        Real.exp (lam * (h + (t + jt t + p.length + s.length))) * ((ρ * θ / 2) ^ l) ^ k := by
      have e1 : ((ρ * θ / 2) ^ l) ^ k = Real.exp (lam * (l * k)) := by
        rw [← pow_mul, hlam, ← Real.exp_log (by positivity : (0 : ℝ) < ρ * θ / 2), ← Real.exp_nat_mul,
          Real.exp_log (by positivity)]
        push_cast; ring_nf
      rw [e1, ← Real.exp_add]
      refine Real.exp_le_exp.2 ?_
      have : (m : ℝ) ≤ t + jt t + p.length + s.length + l * k := by exact_mod_cast hm
      nlinarith
    calc c0 * rr ^ k ≤ rowSeries α β F T (numeratorWord p v s k) := hlower k (hE'sub hk)
      _ ≤ rowSeries α β F T x := hW1
      _ ≤ (∑ i, α i) * esum (wp F T (binTail x)) * ∑ j, β j := hW2
      _ ≤ (∑ i, α i) * (Γ ^ (Lb + 1) * Γ ^ (Lb + 1) * Γ ^ (2 * r + 1) *
            Real.exp (lam * (m + h))) * ∑ j, β j := by gcongr
      _ ≤ (∑ i, α i) * (Γ ^ (Lb + 1) * Γ ^ (Lb + 1) * Γ ^ (2 * r + 1) *
            (Real.exp (lam * (h + (t + jt t + p.length + s.length))) * ((ρ * θ / 2) ^ l) ^ k)) *
            ∑ j, β j := by
          gcongr
      _ = Kt * ((ρ * θ / 2) ^ l) ^ k := by rw [hKt]; ring
  -- the contradiction
  set b := (ρ * θ / 2) ^ l with hb
  have hb0 : 0 < b := by positivity
  have hrb : 1 < rr / b := by rw [one_lt_div hb0]; exact hθr
  obtain ⟨N, hN⟩ := pow_unbounded_of_one_lt (Kt / c0) hrb
  obtain ⟨k, hk, hkN⟩ := hE'inf.exists_gt (max (max (max K0 K1) 2) N)
  have h1 := hupper k hk (le_trans (le_max_left _ _) hkN.le)
  have h2 : (rr / b) ^ N ≤ (rr / b) ^ k := pow_le_pow_right₀ hrb.le (le_trans (le_max_right _ _) hkN.le)
  have h3 : Kt / c0 < (rr / b) ^ k := lt_of_lt_of_le hN h2
  rw [div_pow, lt_div_iff₀ (by positivity), div_mul_eq_mul_div, div_lt_iff₀ hc0pos] at h3
  linarith

end PeriodicBound


section Retained

variable {d : ℕ} {F T : Matrix (Fin d) (Fin d) ℝ} {α : Fin d → ℝ}

theorem abMat_eq_wp {ι : Type} [Fintype ι] [DecidableEq ι] (F T : Matrix ι ι ℝ) (n : ℕ) :
    abMat F T n = wp F T (if n = 0 then [] else Collatz.L5334.binTail n) := by
  rcases Nat.eq_zero_or_pos n with rfl | hn
  · simp [abMat]
  · simp only [Nat.pos_iff_ne_zero.1 hn, ↓reduceIte]; exact abMat_binTail n hn

open Classical in
/-- Row vectors of the retained system are the restrictions of those of the original system,
which vanish off the reachable states. -/
theorem restrict_row (hF : ∀ i j, 0 ≤ F i j) (hT : ∀ i j, 0 ≤ T i j) (hα : ∀ i, 0 ≤ α i)
    (w : List Bool) (k : {i : Fin d // Reachable F T α i}) :
    ((fun i : {i : Fin d // Reachable F T α i} => α i.1) ᵥ*
      wp (F.submatrix Subtype.val Subtype.val) (T.submatrix Subtype.val Subtype.val) w) k =
      (α ᵥ* wp F T w) k.1 := by
  have hzero : ∀ (u : List Bool) (j : Fin d), ¬ Reachable F T α j → (α ᵥ* wp F T u) j = 0 := by
    intro u j hj
    have h0 : 0 ≤ (α ᵥ* wp F T u) j := vecMul_nonneg' hα (wp_nn hF hT u) j
    by_contra hne
    exact hj ⟨u, lt_of_le_of_ne h0 (Ne.symm hne)⟩
  induction w using List.reverseRecOn generalizing k with
  | nil => simp [Matrix.vecMul_one]
  | append_singleton w b ih =>
    rw [wp_append, wp_append, wp_singleton, wp_singleton, ← Matrix.vecMul_vecMul,
      ← Matrix.vecMul_vecMul]
    have hsub : ∑ j : {i : Fin d // Reachable F T α i}, (α ᵥ* wp F T w) j.1 *
        (if b then T else F) j.1 k.1 = ∑ j, (α ᵥ* wp F T w) j * (if b then T else F) j k.1 := by
      have h1 : ∑ j ∈ Finset.univ.filter (Reachable F T α),
          (α ᵥ* wp F T w) j * (if b then T else F) j k.1 =
          ∑ j : {i : Fin d // Reachable F T α i}, (α ᵥ* wp F T w) j.1 *
            (if b then T else F) j.1 k.1 :=
        Finset.sum_subtype _ (by simp) (fun j => (α ᵥ* wp F T w) j * (if b then T else F) j k.1)
      rw [← h1, Finset.sum_filter_of_ne]
      intro j _ hj
      by_contra hr
      exact hj (by rw [hzero w j hr, zero_mul])
    calc _ = ∑ j : {i : Fin d // Reachable F T α i},
          ((fun i : {i : Fin d // Reachable F T α i} => α i.1) ᵥ*
            wp (F.submatrix Subtype.val Subtype.val) (T.submatrix Subtype.val Subtype.val) w) j *
          (if b then T.submatrix Subtype.val Subtype.val else F.submatrix Subtype.val Subtype.val)
            j k := rfl
      _ = ∑ j : {i : Fin d // Reachable F T α i}, (α ᵥ* wp F T w) j.1 *
          (if b then T else F) j.1 k.1 := by
          refine Finset.sum_congr rfl fun j _ => ?_
          rw [ih j]
          cases b <;> rfl
      _ = _ := hsub

end Retained

section Reach

variable {d : ℕ} {F T : Matrix (Fin d) (Fin d) ℝ} {α : Fin d → ℝ}

theorem wordProd_nonneg (hF : ∀ i j, 0 ≤ F i j) (hT : ∀ i j, 0 ≤ T i j) (w : List Bool) :
    ∀ i j, 0 ≤ wordProd F T w i j := by
  apply Collatz.L5327.matNonneg_list_prod
  intro M hM
  simp only [List.mem_map] at hM
  obtain ⟨b, -, rfl⟩ := hM
  cases b <;> simpa using ‹_›

theorem wordProd_append (w : List Bool) (b : Bool) :
    wordProd F T (w ++ [b]) = wordProd F T w * (if b then T else F) := by
  simp [wordProd, List.map_append, List.prod_append]

theorem reachable_step (hF : ∀ i j, 0 ≤ F i j) (hT : ∀ i j, 0 ≤ T i j) (hα : ∀ i, 0 ≤ α i)
    {i j : Fin d} (hi : Reachable F T α i) (b : Bool) (hij : 0 < (if b then T else F) i j) :
    Reachable F T α j := by
  obtain ⟨w, hw⟩ := hi
  refine ⟨w ++ [b], ?_⟩
  rw [wordProd_append, ← Matrix.vecMul_vecMul]
  simp only [Matrix.vecMul, dotProduct]
  have hnn : ∀ k, 0 ≤ (α ᵥ* wordProd F T w) k := by
    exact Collatz.L5327.vecMul_nonneg (fun k => hα k) (wordProd_nonneg hF hT w)
  calc (0 : ℝ) < (α ᵥ* wordProd F T w) i * (if b then T else F) i j := mul_pos hw hij
    _ ≤ _ := Finset.single_le_sum (f := fun k => (α ᵥ* wordProd F T w) k *
        (if b then T else F) k j) (fun k _ => mul_nonneg (hnn k) (by cases b <;> simp [hF, hT])) (Finset.mem_univ i)

end Reach

section Obstruction

open Classical in
theorem retained_rowsum {d : ℕ} {F T : Matrix (Fin d) (Fin d) ℝ} {α : Fin d → ℝ}
    (hF : ∀ i j, 0 ≤ F i j) (hT : ∀ i j, 0 ≤ T i j) (hα : ∀ i, 0 ≤ α i)
    (i : {i : Fin d // Reachable F T α i}) :
    ∑ j, (retainedSum F T α) i j = ∑ j, F i.1 j + ∑ j, T i.1 j := by
  unfold retainedSum
  simp only [Matrix.submatrix_apply, Matrix.add_apply]
  rw [← Finset.sum_add_distrib]
  have h : ∑ j ∈ Finset.univ.filter (Reachable F T α), (F i.1 j + T i.1 j) =
      ∑ j : {j : Fin d // Reachable F T α j}, (F i.1 j.1 + T i.1 j.1) :=
    Finset.sum_subtype _ (by simp) (fun j => F i.1 j + T i.1 j)
  rw [← h, Finset.sum_filter_of_ne]
  intro j _ hne
  by_contra hnr
  have h0 : ¬ 0 < F i.1 j := fun hp => hnr (reachable_step hF hT hα i.2 false (by simpa using hp))
  have h1 : ¬ 0 < T i.1 j := fun hp => hnr (reachable_step hF hT hα i.2 true (by simpa using hp))
  have := hF i.1 j
  have := hT i.1 j
  apply hne
  linarith [not_lt.1 h0, not_lt.1 h1]


open Classical in
theorem retained_rowSeries {d : ℕ} {F T : Matrix (Fin d) (Fin d) ℝ} {α : Fin d → ℝ}
    (hF : ∀ i j, 0 ≤ F i j) (hT : ∀ i j, 0 ≤ T i j) (hα : ∀ i, 0 ≤ α i) (β : Fin d → ℝ)
    (n : ℕ) :
    rowSeries (fun i : {i : Fin d // Reachable F T α i} => α i.1) (fun i => β i.1)
      (F.submatrix Subtype.val Subtype.val) (T.submatrix Subtype.val Subtype.val) n =
      rowSeries α β F T n := by
  unfold rowSeries rowState
  rw [abMat_eq_wp, abMat_eq_wp]
  set w := if n = 0 then [] else Collatz.L5334.binTail n
  simp only [dotProduct]
  rw [show ∑ k : {i : Fin d // Reachable F T α i}, ((fun i : {i : Fin d // Reachable F T α i} =>
      α i.1) ᵥ* wp (F.submatrix Subtype.val Subtype.val) (T.submatrix Subtype.val Subtype.val) w) k *
      β k.1 = ∑ k : {i : Fin d // Reachable F T α i}, (α ᵥ* wp F T w) k.1 * β k.1 from
    Finset.sum_congr rfl fun k _ => by rw [restrict_row hF hT hα w k]]
  have h1 : ∑ j ∈ Finset.univ.filter (Reachable F T α), (α ᵥ* wp F T w) j * β j =
      ∑ j : {i : Fin d // Reachable F T α i}, (α ᵥ* wp F T w) j.1 * β j.1 :=
    Finset.sum_subtype _ (by simp) (fun j => (α ᵥ* wp F T w) j * β j)
  rw [← h1, Finset.sum_filter_of_ne]
  intro j _ hj
  by_contra hr
  have h0 : 0 ≤ (α ᵥ* wp F T w) j := vecMul_nonneg' hα (wp_nn hF hT w) j
  have : (α ᵥ* wp F T w) j = 0 := by
    by_contra hne
    exact hr ⟨w, lt_of_le_of_ne h0 (Ne.symm hne)⟩
  exact hj (by rw [this, zero_mul])

open Classical in
theorem spectral_bound {d : ℕ} (F T : Matrix (Fin d) (Fin d) ℝ) (α β : Fin d → ℝ)
    (hF : ∀ i j, 0 ≤ F i j) (hT : ∀ i j, 0 ≤ T i j) (hα : ∀ i, 0 ≤ α i) (hα0 : α ≠ 0)
    (hβ : ∀ i, 0 < β i) (hTr : ∀ i, T i ≠ 0)
    (hweak : ∀ n : ℕ, 2 ≤ n → rowSeries α β F T (collatzT n) ≤ rowSeries α β F T n) :
    SpectralRadiusLE F T α := by
  intro μ hμ
  by_contra hgt
  push Not at hgt
  set R := {i : Fin d // Reachable F T α i}
  obtain ⟨i0, hi0⟩ := Function.ne_iff.1 hα0
  have hne : Nonempty R :=
    ⟨⟨i0, [], by simpa [wordProd] using lt_of_le_of_ne (hα i0) (Ne.symm hi0)⟩⟩
  set F' : Matrix R R ℝ := F.submatrix Subtype.val Subtype.val
  set T' : Matrix R R ℝ := T.submatrix Subtype.val Subtype.val
  set α' : R → ℝ := fun i => α i.1
  set β' : R → ℝ := fun i => β i.1
  have hF' : NN F' := fun i j => hF _ _
  have hT' : NN T' := fun i j => hT _ _
  have hα' : ∀ i, 0 ≤ α' i := fun i => hα _
  have hβ' : ∀ i, 0 < β' i := fun i => hβ _
  have hTr' : ∀ i : R, ∃ j : R, 0 < T' i j := by
    intro i
    obtain ⟨j, hj⟩ := Function.ne_iff.1 (hTr i.1)
    have hpos : 0 < T i.1 j := lt_of_le_of_ne (hT _ _) (Ne.symm hj)
    exact ⟨⟨j, reachable_step hF hT hα i.2 true (by simpa using hpos)⟩, hpos⟩
  have hreach' : ∀ i : R, ∃ w, 0 < (α' ᵥ* wp F' T' w) i := by
    intro i
    obtain ⟨w, hw⟩ := i.2
    exact ⟨w, by rw [restrict_row hF hT hα w i]; exact hw⟩
  have hweak' : ∀ n : ℕ, 2 ≤ n → rowSeries α' β' F' T' (collatzT n) ≤ rowSeries α' β' F' T' n := by
    intro n hn
    rw [retained_rowSeries hF hT hα β, retained_rowSeries hF hT hα β]
    exact hweak n hn
  have hsum : retainedSum F T α = F' + T' := by
    ext i j; simp [retainedSum, F', T']
  rw [hsum] at hμ
  obtain ⟨ρ, hρ0, hρle, hatt⟩ := exists_spectral_radius (cx (F' + T'))
  have hρ2 : 2 < ρ := lt_of_lt_of_le hgt (hρle μ hμ)
  have hPB := periodic_bound hF' hT' hα' hβ' hTr' hreach' hweak' hρ2 hρle
  exact second_half hF' hT' hα' hβ' hreach' hweak' hρ2 hρle hatt hPB

open Classical in
theorem no_hypotheses (d : ℕ) (F T : Matrix (Fin d) (Fin d) ℝ)
    (B : Fin 3 → Matrix (Fin d) (Fin d) ℝ) (α β : Fin d → ℝ) (lam : ℝ) :
    ¬ Collatz.L5327.Hypotheses F T B α β lam := by
  intro H
  have hw := (Collatz.L5327.claim d F T B α β lam H).1
  obtain ⟨hF, hT, -, hα, hα0, hβ, hlam, -, -, -, -, -, -, -, -, -, -, -, hFr, hTr⟩ := H
  have hTne : ∀ i, T i ≠ 0 := by
    intro i h0
    have := hTr i
    simp [h0] at this
    linarith
  have hspec := spectral_bound F T α β hF hT hα hα0 hβ hTne hw
  obtain ⟨i0, hi0⟩ := Function.ne_iff.1 hα0
  have hne : Nonempty {i : Fin d // Reachable F T α i} :=
    ⟨⟨i0, [], by simpa [wordProd] using lt_of_le_of_ne (hα i0) (Ne.symm hi0)⟩⟩
  have := le_of_spectrum_bound (M := retainedSum F T α) (c := 2 * lam) (r := 2)
    (fun i j => by
      simp only [retainedSum, Matrix.submatrix_apply, Matrix.add_apply]
      exact add_nonneg (hF _ _) (hT _ _))
    (by linarith) (fun i => by rw [retained_rowsum hF hT hα]; linarith [hFr i.1, hTr i.1])
    (by norm_num) hspec
  linarith

end Obstruction

/-- Claim L5335. -/
theorem claim : statement :=
  ⟨fun _ F T α β hF hT hα hα0 hβ hTr hweak => spectral_bound F T α β hF hT hα hα0 hβ hTr hweak,
    fun d F T B α β lam => no_hypotheses d F T B α β lam⟩

end Collatz.L5335
