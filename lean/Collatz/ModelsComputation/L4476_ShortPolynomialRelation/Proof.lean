/-
Collatz/ModelsComputation/L4476_ShortPolynomialRelation/Proof.lean -- proof of
claim L4476.

Wiki claim: wiki/theory/models_computation/burst_compression/L4476_short_polynomial_relation
(see Statement.lean for the statement transcription; the card's _proof.md page
carries the prose proof this module renders).

Proof route:

* Exponent bounds: `exp_le` bounds each exponent `u_(i-k)` of `A` by the
  card's quadratic `k(k+1)/2 - ik + i(i+1)/2` (`fin_up`, `fin_down` bound the
  prefix-sum differences).
* Maximal-minor degrees: `minor_sum_le` (rearrangement to decreasing columns,
  then Abel summation) bounds the degree of every term of every maximal minor
  by `Dn n` (`det_deg_le`); `Dn_le` gives `Dn n <= (n+1)(35n^2+16n)/48`.
* Full row rank: `exists_nonzero_minor` pulls L4471's local rank-`n` result
  (`localMat_rank`) back through the translation of the local word and the
  nonzero row scalars, giving a nonzero maximal minor.
* Filtered kernel dimension: `exists_unimodular_kernel_columns` (Smith normal
  form of the kernel) completes a kernel basis to a unimodular matrix, and
  `reduced_family` reduces it to independent leading vectors and bounds the sum
  of the degrees by a maximal-minor degree through a block-determinant
  identity. `kerSpaceGen_finrank_ge` turns that family into
  `dim K_L >= (n+1)(L+1) - D_n`, and `kerSpaceGen_eval_rank` is the evaluation
  rank, with kernel `(Y - q) K_(L-1)`.
* One small integral relation: `exists_small_kernel` is the pigeonhole on the
  coefficient box against a maximal independent set of coefficient rows;
  `final_poly` and `short_relation_claim` supply the counting inequality
  `8 dim K_(n^2) > (2n+1)(n^2+1)`; `reduce_eval` divides out the common factor
  `9Y - 8` without increasing the coefficient norm.
-/
import Collatz.ModelsComputation.L4476_ShortPolynomialRelation.Statement
import Collatz.ModelsComputation.L4471_RectangularEvaluationRank.Proof

namespace Collatz.L4476

open Polynomial

/-! ### Shared preamble for the proof -/

/-- The largest degree of an entry of a polynomial vector. -/
def vecDeg {ι : Type} [Fintype ι] (v : ι → ℚ[X]) : ℕ :=
  Finset.univ.sup fun k => (v k).natDegree

/-- Generic `K_L`: polynomial kernel vectors of `A` of degree at most `L`. -/
noncomputable def kerSpaceGen {α ι : Type} [Fintype α] [Fintype ι] (A : Matrix α ι ℚ[X])
    (L : ℕ) : Submodule ℚ (ι → ℚ[X]) :=
  (LinearMap.ker (Matrix.mulVecLin A)).restrictScalars ℚ ⊓
    ⨅ k, Submodule.comap (LinearMap.proj (R := ℚ) k) (Polynomial.degreeLE ℚ (L : WithBot ℕ))

/-- Generic `K_(L-1)`, with `K_(-1) = 0`. -/
noncomputable def kerPrevGen {α ι : Type} [Fintype α] [Fintype ι] (A : Matrix α ι ℚ[X]) :
    ℕ → Submodule ℚ (ι → ℚ[X])
  | 0 => ⊥
  | L + 1 => kerSpaceGen A L

/-- Generic evaluation of a polynomial vector at `q`. -/
noncomputable def evalAtGen {ι : Type} [Fintype ι] (q : ℚ) : (ι → ℚ[X]) →ₗ[ℚ] (ι → ℚ) :=
  LinearMap.pi fun k => (Polynomial.leval q).comp (LinearMap.proj (R := ℚ) k)

/-- The monomial matrix with entries `Y^(e i k)`. -/
noncomputable def monoMat (R : Type) [CommRing R] {n : ℕ} (e : Fin n → Fin (2 * n + 1) → ℕ) :
    Matrix (Fin n) (Fin (2 * n + 1)) R[X] :=
  fun i k => X ^ e i k

theorem kerSpace_eq_gen (n M : ℕ) (C : ℕ → ℤ) (L : ℕ) :
    kerSpace n M C L = kerSpaceGen (relMat ℚ n M C) L := rfl

theorem kerPrev_eq_gen (n M : ℕ) (C : ℕ → ℤ) (L : ℕ) :
    kerPrev n M C L = kerPrevGen (relMat ℚ n M C) L := by
  cases L <;> rfl

theorem evalAt_eq_gen (n : ℕ) (q : ℚ) : evalAt n q = evalAtGen (ι := Fin (2 * n + 1)) q := rfl

theorem relMat_eq_mono (R : Type) [CommRing R] (n M : ℕ) (C : ℕ → ℤ) :
    relMat R n M C =
      monoMat R (fun (i : Fin n) (k : Fin (2 * n + 1)) =>
        (shiftExp M C ((i : ℤ) + 1 - (k : ℤ))).toNat) := rfl

section PieceA

open Finset

noncomputable def pA_T (n : ℕ) (k : Fin n → ℕ) : ℚ :=
  ∑ i : Fin n, (((k i : ℚ) * (k i + 1)) / 2 - ((i : ℚ) + 1) * k i +
    ((i : ℚ) + 1) * ((i : ℚ) + 2) / 2)

theorem pA_swap (n : ℕ) (m : Fin n → ℕ) (i j : Fin n) (hij : i < j) :
    pA_T n (m ∘ Equiv.swap i j) = pA_T n m + ((j : ℚ) - i) * ((m j : ℚ) - m i) := by
  unfold pA_T
  rw [← sub_eq_iff_eq_add', ← Finset.sum_sub_distrib]
  rw [Finset.sum_eq_add i j (ne_of_lt hij) (by
    intro c _ hc
    simp [Equiv.swap_apply_of_ne_of_ne hc.1 hc.2]) (by simp) (by simp)]
  simp [Equiv.swap_apply_left, Equiv.swap_apply_right]
  ring

theorem pA_exists_anti (n : ℕ) (k : Fin n → ℕ) (hinj : Function.Injective k)
    (hk : ∀ i, k i ≤ 2 * n) :
    ∃ m : Fin n → ℕ, (∀ i j, i < j → m j < m i) ∧ (∀ i, m i ≤ 2 * n) ∧
      pA_T n k ≤ pA_T n m := by
  classical
  let S : Finset (Fin n → Fin (2 * n + 1)) := Finset.univ.filter (fun g => Function.Injective g)
  let k0 : Fin n → Fin (2 * n + 1) := fun i => ⟨k i, by have := hk i; omega⟩
  have hk0 : k0 ∈ S := by
    simp only [S, Finset.mem_filter, Finset.mem_univ, true_and]
    intro a b h
    apply hinj
    simpa [k0] using congrArg Fin.val h
  obtain ⟨g, hgS, hgmax⟩ := Finset.exists_max_image S
    (fun g : Fin n → Fin (2 * n + 1) => pA_T n (fun i => (g i : ℕ))) ⟨k0, hk0⟩
  have hginj : Function.Injective g := by
    simpa only [S, Finset.mem_filter, Finset.mem_univ, true_and] using hgS
  refine ⟨fun i => g i, ?_, fun i => by show (g i : ℕ) ≤ 2 * n; have := (g i).2; omega, ?_⟩
  · intro i j hij
    by_contra hnot
    replace hnot := not_lt.1 hnot
    have hne : (g i : ℕ) ≠ g j := fun h => (ne_of_lt hij) (hginj (Fin.ext h))
    have hlt : (g i : ℕ) < g j := lt_of_le_of_ne hnot hne
    have hg'S : g ∘ Equiv.swap i j ∈ S := by
      simp only [S, Finset.mem_filter, Finset.mem_univ, true_and]
      exact hginj.comp (Equiv.injective _)
    have h1 := hgmax _ hg'S
    have h2 := pA_swap n (fun l => (g l : ℕ)) i j hij
    have h3 : (fun l => ((g ∘ Equiv.swap i j) l : ℕ)) = (fun l => (g l : ℕ)) ∘ Equiv.swap i j := rfl
    simp only [h3, h2] at h1
    have hij' : (i : ℚ) < j := by exact_mod_cast hij
    have hlt' : ((g i : ℕ) : ℚ) < ((g j : ℕ) : ℚ) := by exact_mod_cast hlt
    nlinarith [mul_pos (sub_pos.2 hij') (sub_pos.2 hlt')]
  · exact hgmax k0 hk0

theorem pA_abel (s w : ℕ → ℚ) (M : ℚ) (N : ℕ) (hs : ∀ i, i < N → s (i + 1) ≤ s i)
    (hM : ∀ T, T ≤ N → ∑ i ∈ range T, w i ≤ M) :
    ∑ i ∈ range N, s i * w i + s N * (M - ∑ i ∈ range N, w i) ≤ s 0 * M := by
  induction N with
  | zero => simp
  | succ N ih =>
    have ih' := ih (fun i hi => hs i (by omega)) (fun T hT => hM T (by omega))
    have h1 := hs N (by omega)
    have h2 := hM (N + 1) le_rfl
    have h3 := mul_nonneg (sub_nonneg.2 h1) (sub_nonneg.2 h2)
    rw [Finset.sum_range_succ] at h3
    rw [Finset.sum_range_succ, Finset.sum_range_succ]
    nlinarith [h3, ih']

theorem pA_cst (N m : ℕ) :
    ∑ i ∈ range m, (((N : ℚ) - 1 - i) * ((N : ℚ) - 1 - i + 1) / 2 - ((i : ℚ) + 1) * ((N : ℚ) - 1 - i)
      + ((i : ℚ) + 1) * ((i : ℚ) + 2) / 2) =
      m * (((N : ℚ) ^ 2 - 3 * N) / 2 + 2) + (2 - N) * m * (m - 1) + m * (m - 1) * (2 * m - 1) / 3 := by
  induction m with
  | zero => simp
  | succ m ih =>
    rw [Finset.sum_range_succ, ih]
    push_cast
    ring

theorem pA_W (n T : ℕ) :
    ∑ i ∈ range T, (3 * (n : ℚ) / 2 - 2 * i - 1) = (T : ℚ) * (3 * (n : ℚ) / 2 - T) := by
  induction T with
  | zero => simp
  | succ T ih =>
    rw [Finset.sum_range_succ, ih]
    push_cast
    ring

theorem pA_main (n : ℕ) (c : ℕ → ℚ) (hanti : ∀ i, i + 1 < n → c (i + 1) + 1 ≤ c i)
    (hnn : ∀ i, i < n → 0 ≤ c i) (hle : ∀ i, i < n → c i ≤ 2 * n) :
    ∑ i ∈ range n, (c i * (c i + 1) / 2 - ((i : ℚ) + 1) * c i + ((i : ℚ) + 1) * ((i : ℚ) + 2) / 2)
      ≤ Dn n := by
  have h1 : ∀ d i, i + d + 1 = n → (d : ℚ) ≤ c i := by
    intro d
    induction d with
    | zero => intro i hi; simpa using hnn i (by omega)
    | succ d ih =>
      intro i hi
      have a := ih (i + 1) (by omega)
      have b := hanti i (by omega)
      push_cast
      linarith
  have h2 : ∀ i, i < n → c i + i ≤ 2 * n := by
    intro i
    induction i with
    | zero => intro h; simpa using hle 0 h
    | succ i ih =>
      intro hi
      have a := ih (by omega)
      have b := hanti i hi
      push_cast
      linarith
  let s : ℕ → ℚ := fun i => if i < n then c i - ((n : ℚ) - 1 - i) else 0
  have hs0 : ∀ i, i < n → 0 ≤ s i := by
    intro i hi
    obtain ⟨d, hd⟩ : ∃ d, i + d + 1 = n := ⟨n - 1 - i, by omega⟩
    have a := h1 d i hd
    have b : (n : ℚ) = i + d + 1 := by exact_mod_cast hd.symm
    simp only [s, if_pos hi]
    linarith
  have hsanti : ∀ i, i < n → s (i + 1) ≤ s i := by
    intro i hi
    by_cases h : i + 1 < n
    · have b := hanti i h
      simp only [s, if_pos h, if_pos hi]
      push_cast
      linarith
    · have : s (i + 1) = 0 := by simp only [s, if_neg h]
      rw [this]
      exact hs0 i hi
  have hsle : ∀ i, i < n → s i ≤ (n : ℚ) + 1 := by
    intro i hi
    have a := h2 i hi
    simp only [s, if_pos hi]
    linarith
  have hsn : s n = 0 := by simp [s]
  have hs00 : s 0 ≤ (n : ℚ) + 1 := by
    by_cases h : 0 < n
    · exact hsle 0 h
    · have : s 0 = 0 := by simp only [s, if_neg h]
      rw [this]; positivity
  let w : ℕ → ℚ := fun i => 3 * (n : ℚ) / 2 - 2 * i - 1
  let M : ℚ := (range (n + 1)).sup' (Finset.nonempty_range_iff.mpr (Nat.succ_ne_zero n))
    (fun t : ℕ => (t : ℚ) * (3 * (n : ℚ) / 2 - t))
  have hWM : ∀ T, T ≤ n → ∑ i ∈ range T, w i ≤ M := by
    intro T hT
    have : ∑ i ∈ range T, w i = (T : ℚ) * (3 * (n : ℚ) / 2 - T) := pA_W n T
    rw [this]
    exact Finset.le_sup' (fun t : ℕ => (t : ℚ) * (3 * (n : ℚ) / 2 - t)) (by simp; omega)
  have hM0 : 0 ≤ M := by
    have := hWM 0 (Nat.zero_le _)
    simpa using this
  have hab := pA_abel s w M n hsanti hWM
  rw [hsn, zero_mul, add_zero] at hab
  have hterm : ∀ i ∈ range n, (c i * (c i + 1) / 2 - ((i : ℚ) + 1) * c i + ((i : ℚ) + 1) * ((i : ℚ) + 2) / 2)
      ≤ (((n : ℚ) - 1 - i) * ((n : ℚ) - 1 - i + 1) / 2 - ((i : ℚ) + 1) * ((n : ℚ) - 1 - i)
      + ((i : ℚ) + 1) * ((i : ℚ) + 2) / 2) + s i * w i := by
    intro i hi
    have hi' : i < n := Finset.mem_range.1 hi
    have hc : c i = (n : ℚ) - 1 - i + s i := by simp only [s, if_pos hi']; ring
    have a := hs0 i hi'
    have b := hsle i hi'
    have e : (c i * (c i + 1) / 2 - ((i : ℚ) + 1) * c i + ((i : ℚ) + 1) * ((i : ℚ) + 2) / 2) =
      (((n : ℚ) - 1 - i) * ((n : ℚ) - 1 - i + 1) / 2 - ((i : ℚ) + 1) * ((n : ℚ) - 1 - i)
      + ((i : ℚ) + 1) * ((i : ℚ) + 2) / 2) + s i * w i + s i * (s i - ((n : ℚ) + 1)) / 2 := by
      rw [hc]; simp only [w]; ring
    rw [e]
    have : s i * (s i - ((n : ℚ) + 1)) ≤ 0 := mul_nonpos_of_nonneg_of_nonpos a (by linarith)
    linarith
  calc _ ≤ ∑ i ∈ range n, ((((n : ℚ) - 1 - i) * ((n : ℚ) - 1 - i + 1) / 2 - ((i : ℚ) + 1) * ((n : ℚ) - 1 - i)
      + ((i : ℚ) + 1) * ((i : ℚ) + 2) / 2) + s i * w i) := Finset.sum_le_sum hterm
    _ = (n : ℚ) * (n + 1) * (n + 2) / 6 + ∑ i ∈ range n, s i * w i := by
      rw [Finset.sum_add_distrib, pA_cst n n]; ring
    _ ≤ (n : ℚ) * (n + 1) * (n + 2) / 6 + ((n : ℚ) + 1) * M := by
      have : s 0 * M ≤ ((n : ℚ) + 1) * M := mul_le_mul_of_nonneg_right hs00 hM0
      linarith
    _ = Dn n := by unfold Dn; ring

theorem minor_sum_le (n : ℕ) (k : Fin n → ℕ) (hinj : Function.Injective k)
    (hk : ∀ i, k i ≤ 2 * n) :
    ∑ i : Fin n, (((k i : ℚ) * (k i + 1)) / 2 - ((i : ℚ) + 1) * k i +
      ((i : ℚ) + 1) * ((i : ℚ) + 2) / 2) ≤ Dn n := by
  obtain ⟨m, hm, hmle, hkm⟩ := pA_exists_anti n k hinj hk
  refine le_trans hkm ?_
  let c : ℕ → ℚ := fun i => if h : i < n then (m ⟨i, h⟩ : ℚ) else 0
  have hc : ∀ i : Fin n, c i = m i := fun i => by simp [c, i.2]
  have hsum : pA_T n m = ∑ i ∈ range n, (c i * (c i + 1) / 2 - ((i : ℚ) + 1) * c i +
      ((i : ℚ) + 1) * ((i : ℚ) + 2) / 2) := by
    unfold pA_T
    rw [← Fin.sum_univ_eq_sum_range (fun i : ℕ => (c i * (c i + 1) / 2 - ((i : ℚ) + 1) * c i +
      ((i : ℚ) + 1) * ((i : ℚ) + 2) / 2)) n]
    refine Finset.sum_congr rfl fun i _ => ?_
    rw [hc]
  rw [hsum]
  apply pA_main
  · intro i hi
    have := hm ⟨i, by omega⟩ ⟨i + 1, hi⟩ (by simp [Fin.lt_def])
    simp only [c, dif_pos hi, dif_pos (show i < n by omega)]
    have : (m ⟨i + 1, hi⟩ : ℚ) + 1 ≤ m ⟨i, by omega⟩ := by exact_mod_cast this
    exact this
  · intro i hi
    simp only [c, dif_pos hi]
    positivity
  · intro i hi
    simp only [c, dif_pos hi]
    exact_mod_cast hmle ⟨i, hi⟩

theorem Dn_le (n : ℕ) : Dn n ≤ ((n : ℚ) + 1) * (35 * (n : ℚ) ^ 2 + 16 * n) / 48 := by
  unfold Dn
  have h : (Finset.range (n + 1)).sup' (Finset.nonempty_range_iff.mpr (Nat.succ_ne_zero n))
      (fun t : ℕ => (t : ℚ) * (3 * (n : ℚ) / 2 - t)) ≤ 9 * (n : ℚ) ^ 2 / 16 := by
    apply Finset.sup'_le
    intro t _
    nlinarith [sq_nonneg ((t : ℚ) - 3 * n / 4)]
  have hn : (0 : ℚ) ≤ (n : ℚ) + 1 := by positivity
  nlinarith [mul_le_mul_of_nonneg_left h hn]

end PieceA

section PieceB1
open Polynomial

theorem pB1_cols_indep {n m : ℕ} (A : Matrix (Fin n) (Fin m) ℚ[X]) (g : Fin n → Fin m)
    (hg : (A.submatrix id g).det ≠ 0) :
    LinearIndependent ℚ[X] (fun i : Fin n => (fun k => A k (g i))) := by
  rw [Fintype.linearIndependent_iff]
  intro c hc
  have h : (A.submatrix id g).mulVec c = 0 := by
    funext r
    have := congrFun hc r
    simpa [Matrix.mulVec, dotProduct, mul_comm] using this
  exact fun i => congrFun (Matrix.eq_zero_of_mulVec_eq_zero hg h) i

theorem pB1_kernel_vecs {n : ℕ} (A : Matrix (Fin n) (Fin (2 * n + 1)) ℚ[X])
    (g : Fin n → Fin (2 * n + 1)) (hg : (A.submatrix id g).det ≠ 0) :
    ∃ v : {j // j ∉ Set.range g} → (Fin (2 * n + 1) → ℚ[X]),
      (∀ j, A.mulVec (v j) = 0) ∧ LinearIndependent ℚ[X] v := by
  classical
  set B := A.submatrix id g with hB
  let w : Fin (2 * n + 1) → (Fin n → ℚ[X]) := fun j => B.adjugate.mulVec (fun r => A r j)
  let v : {j // j ∉ Set.range g} → (Fin (2 * n + 1) → ℚ[X]) := fun j =>
    B.det • Pi.single j.1 1 - ∑ i, (w j.1 i) • Pi.single (g i) 1
  have hv : ∀ j, ∀ k, v j k = B.det * (Pi.single j.1 (1 : ℚ[X]) : Fin (2 * n + 1) → ℚ[X]) k -
      ∑ i, w j.1 i * (Pi.single (g i) (1 : ℚ[X]) : Fin (2 * n + 1) → ℚ[X]) k := by
    intro j k
    simp [v]
  refine ⟨v, ?_, ?_⟩
  · intro j
    have h1 : B.mulVec (w j.1) = B.det • (fun r => A r j.1) := by
      simp only [w, Matrix.mulVec_mulVec, Matrix.mul_adjugate]
      simp [Matrix.smul_mulVec]
    funext r
    have h2 := congrFun h1 r
    simp only [hB, Matrix.mulVec, dotProduct, Matrix.submatrix_apply, id, Pi.smul_apply,
      smul_eq_mul] at h2
    simp only [Matrix.mulVec, dotProduct, hv, mul_sub, Finset.sum_sub_distrib, Pi.zero_apply]
    have e1 : ∑ x, A r x * (B.det * (Pi.single j.1 (1 : ℚ[X]) :
        Fin (2 * n + 1) → ℚ[X]) x) = B.det * A r j.1 := by
      simp [Pi.single_apply, mul_comm]
    have e2 : ∑ x, A r x * ∑ i, w j.1 i * (Pi.single (g i) (1 : ℚ[X]) :
        Fin (2 * n + 1) → ℚ[X]) x = ∑ x, A r (g x) * w j.1 x := by
      simp only [Finset.mul_sum]
      rw [Finset.sum_comm]
      refine Finset.sum_congr rfl fun i _ => ?_
      simp [Pi.single_apply, mul_comm]
    rw [e1, e2, h2]
    ring
  · rw [Fintype.linearIndependent_iff]
    intro c hc j0
    have h := congrFun hc j0.1
    simp only [Finset.sum_apply, Pi.smul_apply, smul_eq_mul, hv, Pi.zero_apply] at h
    have hj : ∀ i, (Pi.single (g i) (1 : ℚ[X]) : Fin (2 * n + 1) → ℚ[X]) j0.1 = 0 :=
      fun i => Pi.single_eq_of_ne (fun h => j0.2 ⟨i, h.symm⟩) _
    simp only [hj] at h
    rw [Finset.sum_eq_single j0] at h
    · simpa [hg] using h
    · intro b _ hb
      have : j0.1 ≠ b.1 := fun h => hb (Subtype.ext h.symm)
      simp [this]
    · simp

theorem exists_unimodular_kernel_columns (n : ℕ) (A : Matrix (Fin n) (Fin (2 * n + 1)) ℚ[X])
    (hne : ∃ g : Fin n → Fin (2 * n + 1), Function.Injective g ∧
      (A.submatrix id g).det ≠ 0) :
    ∃ (U : Matrix (Fin (2 * n + 1)) (Fin (2 * n + 1)) ℚ[X]) (J : Finset (Fin (2 * n + 1))),
      IsUnit U.det ∧ J.card = n + 1 ∧ ∀ j ∈ J, A.mulVec (fun k => U k j) = 0 := by
  classical
  obtain ⟨g, hginj, hgdet⟩ := hne
  let K : Submodule ℚ[X] (Fin (2 * n + 1) → ℚ[X]) := LinearMap.ker A.mulVecLin
  obtain ⟨r, snf⟩ := K.smithNormalForm (Pi.basisFun ℚ[X] (Fin (2 * n + 1)))
  have hker : ∀ i, A.mulVec (snf.bM (snf.f i)) = 0 := by
    intro i
    have h1 : (snf.bN i : Fin (2 * n + 1) → ℚ[X]) ∈ K := (snf.bN i).2
    have h2 := snf.snf i
    have ha : snf.a i ≠ 0 := by
      intro h0
      have : snf.bN i = 0 := by
        apply Subtype.ext
        simp [h2, h0]
      exact snf.bN.ne_zero i this
    rw [h2] at h1
    have h3 : snf.a i • A.mulVec (snf.bM (snf.f i)) = 0 := by
      simpa [K, Matrix.mulVec_smul] using h1
    exact (smul_eq_zero.mp h3).resolve_left ha
  have hrank : Module.finrank ℚ[X] K = r := by
    rw [Module.finrank_eq_card_basis snf.bN]
    simp
  -- lower bound
  have hlow : n + 1 ≤ r := by
    obtain ⟨v, hv, hvi⟩ := pB1_kernel_vecs A g hgdet
    let v' : {j // j ∉ Set.range g} → K := fun j => ⟨v j, hv j⟩
    have hvi' : LinearIndependent ℚ[X] v' := LinearIndependent.of_comp K.subtype hvi
    have := hvi'.fintype_card_le_finrank
    rw [hrank] at this
    have hc : Fintype.card {j // j ∉ Set.range g} = n + 1 := by
      have hr : Fintype.card {x // x ∈ Set.range g} = n := by
        have h := Set.card_range_of_injective hginj
        rw [Fintype.card_fin] at h
        convert h
      rw [Fintype.card_subtype_compl, hr]
      simp
      omega
    omega
  -- upper bound
  have hle : r ≤ 2 * n + 1 := by
    simpa using Fintype.card_le_of_embedding snf.f
  let J : Finset (Fin (2 * n + 1)) := Finset.univ.image snf.f
  have hJ : J.card = r := by
    rw [Finset.card_image_of_injective _ snf.f.injective]
    simp
  have hup : n ≤ (2 * n + 1) - r := by
    let w : {j // j ∉ J} → (Fin n → ℚ[X]) := fun j => A.mulVec (snf.bM j.1)
    have hcol : ∀ i : Fin n, (fun k => A k (g i)) ∈ Submodule.span ℚ[X] (Set.range w) := by
      intro i
      have hx : (fun k => A k (g i)) = A.mulVec (Pi.single (g i) 1) := by
        ext k
        simp [Matrix.mulVec, dotProduct, Pi.single_apply]
      rw [hx]
      have hrepr := (snf.bM).sum_repr (Pi.single (g i) (1 : ℚ[X]))
      rw [← hrepr, Matrix.mulVec_sum]
      refine Submodule.sum_mem _ fun j _ => ?_
      rw [Matrix.mulVec_smul]
      by_cases hj : j ∈ J
      · obtain ⟨i', _, rfl⟩ := Finset.mem_image.mp hj
        rw [hker i', smul_zero]
        exact Submodule.zero_mem _
      · exact Submodule.smul_mem _ _ (Submodule.subset_span ⟨⟨j, hj⟩, rfl⟩)
    have hind := pB1_cols_indep A g hgdet
    have h1 : Module.finrank ℚ[X] (Submodule.span ℚ[X]
        (Set.range (fun i : Fin n => (fun k => A k (g i))))) = n := by
      rw [finrank_span_eq_card hind]
      simp
    have h2 := Submodule.finrank_mono (Submodule.span_le.mpr (Set.range_subset_iff.mpr hcol))
    have h3 : Module.finrank ℚ[X] (Submodule.span ℚ[X] (Set.range w)) ≤
        Fintype.card {j // j ∉ J} := finrank_range_le_card (R := ℚ[X]) w
    have hc : Fintype.card {j // j ∉ J} = 2 * n + 1 - r := by
      rw [Fintype.card_subtype_compl, Fintype.card_coe, hJ]
      simp
    omega
  refine ⟨(Pi.basisFun ℚ[X] (Fin (2 * n + 1))).toMatrix snf.bM, J, ?_, hJ.trans (by omega), ?_⟩
  · rw [← Module.Basis.det_apply]
    exact (Pi.basisFun ℚ[X] (Fin (2 * n + 1))).isUnit_det snf.bM
  · intro j hj
    obtain ⟨i, _, rfl⟩ := Finset.mem_image.mp hj
    simpa [Module.Basis.toMatrix_apply] using hker i

end PieceB1


section PieceB2

open Matrix

theorem pB2_compl (k l m : ℕ) (h : k + l = m) (f : Fin k → Fin m)
    (hf : Function.Injective f) :
    ∃ f' : Fin l → Fin m, Function.Bijective (Sum.elim f f') := by
  classical
  set S : Finset (Fin m) := (Finset.univ.image f)ᶜ with hS
  have hc : S.card = l := by
    rw [hS, Finset.card_compl, Finset.card_image_of_injective _ hf]
    simp; omega
  refine ⟨fun i => S.orderEmbOfFin hc i, ?_⟩
  rw [Fintype.bijective_iff_injective_and_card]
  refine ⟨?_, by simp [h]⟩
  have hmem : ∀ i, S.orderEmbOfFin hc i ∈ S := fun i => Finset.orderEmbOfFin_mem S hc i
  rintro (a | a) (b | b) hab
  · simp only [Sum.elim_inl] at hab; rw [hf hab]
  · simp only [Sum.elim_inl, Sum.elim_inr] at hab
    exfalso
    have : S.orderEmbOfFin hc b ∉ Finset.univ.image f := Finset.mem_compl.mp (hmem b)
    rw [← hab] at this
    exact this (Finset.mem_image_of_mem _ (Finset.mem_univ _))
  · simp only [Sum.elim_inl, Sum.elim_inr] at hab
    exfalso
    have : S.orderEmbOfFin hc a ∉ Finset.univ.image f := Finset.mem_compl.mp (hmem a)
    rw [hab] at this
    exact this (Finset.mem_image_of_mem _ (Finset.mem_univ _))
  · simp only [Sum.elim_inr] at hab
    rw [(S.orderEmbOfFin hc).injective hab]

theorem pB2_compl' (k l m : ℕ) (h : k + l = m) (f : Fin k → Fin m)
    (hf : Function.Injective f) :
    ∃ f' : Fin l → Fin m, Function.Bijective (Sum.elim f' f) := by
  obtain ⟨f', hf'⟩ := pB2_compl k l m h f hf
  refine ⟨f', ?_⟩
  have : Sum.elim f' f = Sum.elim f f' ∘ Sum.swap := by
    funext x; cases x <;> rfl
  rw [this]
  exact hf'.comp (Equiv.sumComm (Fin l) (Fin k)).bijective

theorem pB2_ident {n : ℕ} (A : Matrix (Fin n) (Fin (2 * n + 1)) ℚ[X])
    (U : Matrix (Fin (2 * n + 1)) (Fin (2 * n + 1)) ℚ[X])
    (ρ γ : Fin n ⊕ Fin (n + 1) ≃ Fin (2 * n + 1))
    (hker : ∀ b, A.mulVec (fun k => U k (γ (Sum.inr b))) = 0) :
    ∃ s : ℚ[X], IsUnit s ∧
      (A.submatrix id (fun i => ρ (Sum.inl i))).det * (s * U.det) =
        ((A * U).submatrix id (fun i => γ (Sum.inl i))).det *
          (U.submatrix (fun a => ρ (Sum.inr a)) (fun b => γ (Sum.inr b))).det := by
  classical
  set Wq : Matrix (Fin n ⊕ Fin (n + 1)) (Fin n ⊕ Fin (n + 1)) ℚ[X] :=
    Matrix.fromBlocks (A.submatrix id (fun i => ρ (Sum.inl i)))
      (A.submatrix id (fun a => ρ (Sum.inr a))) 0 1 with hWq
  set Uq : Matrix (Fin n ⊕ Fin (n + 1)) (Fin n ⊕ Fin (n + 1)) ℚ[X] := U.submatrix ρ γ with hUq
  have hdetW : Wq.det = (A.submatrix id (fun i => ρ (Sum.inl i))).det := by
    rw [hWq, Matrix.det_fromBlocks_zero₂₁]; simp
  have hprod : Wq * Uq = Matrix.fromBlocks ((A * U).submatrix id (fun i => γ (Sum.inl i))) 0
      (U.submatrix (fun a => ρ (Sum.inr a)) (fun i => γ (Sum.inl i)))
      (U.submatrix (fun a => ρ (Sum.inr a)) (fun b => γ (Sum.inr b))) := by
    have hrow : ∀ i y, ∑ x, A i (ρ x) * U (ρ x) (γ y) = (A * U) i (γ y) := by
      intro i y
      rw [Matrix.mul_apply]
      exact Equiv.sum_comp ρ (fun z => A i z * U z (γ y))
    refine Matrix.ext fun i k => ?_
    rcases i with i | a <;> rcases k with k | b
    · simp only [hWq, hUq, Matrix.mul_apply, Fintype.sum_sum_type, Matrix.fromBlocks_apply₁₁,
        Matrix.fromBlocks_apply₁₂, Matrix.submatrix_apply, id]
      have := hrow i (Sum.inl k)
      simp only [Fintype.sum_sum_type] at this
      exact this
    · have h0 := congrFun (hker b) i
      simp only [Matrix.mulVec, dotProduct] at h0
      simp only [hWq, hUq, Matrix.mul_apply, Fintype.sum_sum_type, Matrix.fromBlocks_apply₁₁,
        Matrix.fromBlocks_apply₁₂, Matrix.submatrix_apply, id, Matrix.zero_apply]
      have := hrow i (Sum.inr b)
      simp only [Fintype.sum_sum_type] at this
      rw [this, Matrix.mul_apply]
      simpa using h0
    · simp [hWq, hUq, Matrix.mul_apply, Fintype.sum_sum_type, Matrix.one_apply]
    · simp [hWq, hUq, Matrix.mul_apply, Fintype.sum_sum_type, Matrix.one_apply]
  have hdetUq : Uq.det = ((Equiv.Perm.sign (γ.trans ρ.symm) : ℤˣ) : ℤ) * U.det := by
    have : Uq = (U.submatrix ρ ρ).submatrix id (γ.trans ρ.symm) := by
      refine Matrix.ext fun x y => ?_; simp [hUq]
    rw [this, Matrix.det_permute', Matrix.det_submatrix_equiv_self]
  refine ⟨(((Equiv.Perm.sign (γ.trans ρ.symm) : ℤˣ) : ℤ) : ℚ[X]), ?_, ?_⟩
  · exact (Units.isUnit _).map (Int.castRingHom ℚ[X])
  · have h1 := congrArg Matrix.det hprod
    rw [Matrix.det_mul, hdetW, hdetUq, Matrix.det_fromBlocks_zero₁₂] at h1
    rw [← h1]

theorem pB2_deg_bound (n D : ℕ) (A : Matrix (Fin n) (Fin (2 * n + 1)) ℚ[X])
    (hD : ∀ g : Fin n → Fin (2 * n + 1), Function.Injective g →
      ((A.submatrix id g).det).natDegree ≤ D)
    (hne : ∃ g : Fin n → Fin (2 * n + 1), Function.Injective g ∧
      (A.submatrix id g).det ≠ 0)
    (U : Matrix (Fin (2 * n + 1)) (Fin (2 * n + 1)) ℚ[X]) (hU : IsUnit U.det)
    (jJ : Fin (n + 1) → Fin (2 * n + 1)) (hjJ : Function.Injective jJ)
    (hker : ∀ b, A.mulVec (fun k => U k (jJ b)) = 0)
    (tT : Fin (n + 1) → Fin (2 * n + 1)) (htT : Function.Injective tT) :
    (U.submatrix tT jJ).det.natDegree ≤ D := by
  classical
  have hcard : n + (n + 1) = 2 * n + 1 := by omega
  have hcard' : n + 1 + n = 2 * n + 1 := by omega
  obtain ⟨jc, hjc⟩ := pB2_compl' (n + 1) n _ hcard' jJ hjJ
  let γ : Fin n ⊕ Fin (n + 1) ≃ Fin (2 * n + 1) := Equiv.ofBijective _ hjc
  have hγl : ∀ i, γ (Sum.inl i) = jc i := fun i => rfl
  have hγr : ∀ b, γ (Sum.inr b) = jJ b := fun b => rfl
  have hker' : ∀ b, A.mulVec (fun k => U k (γ (Sum.inr b))) = 0 := by
    intro b; rw [hγr]; exact hker b
  have hUne : U.det ≠ 0 := hU.ne_zero
  -- the determinant of `P` is nonzero
  have hP : ((A * U).submatrix id jc).det ≠ 0 := by
    obtain ⟨g0, hg0, hg0ne⟩ := hne
    obtain ⟨t0, ht0⟩ := pB2_compl n (n + 1) _ hcard g0 hg0
    let ρ0 : Fin n ⊕ Fin (n + 1) ≃ Fin (2 * n + 1) := Equiv.ofBijective _ ht0
    obtain ⟨s, hs, hid⟩ := pB2_ident A U ρ0 γ hker'
    have h1 : (A.submatrix id (fun i => ρ0 (Sum.inl i))).det * (s * U.det) ≠ 0 :=
      mul_ne_zero hg0ne (mul_ne_zero hs.ne_zero hUne)
    rw [hid] at h1
    exact left_ne_zero_of_mul h1
  by_cases hB : (U.submatrix tT jJ).det = 0
  · rw [hB]; simp
  obtain ⟨g, hg⟩ := pB2_compl' (n + 1) n _ hcard' tT htT
  let ρ : Fin n ⊕ Fin (n + 1) ≃ Fin (2 * n + 1) := Equiv.ofBijective _ hg
  obtain ⟨s, hs, hid⟩ := pB2_ident A U ρ γ hker'
  have hginj : Function.Injective g := fun a b hab => by
    exact Sum.inl_injective (hg.1 (show Sum.elim g tT (Sum.inl a) = Sum.elim g tT (Sum.inl b)
      from hab))
  have hl : ((A.submatrix id g).det * (s * U.det)).natDegree ≤ D := by
    have h0 : (s * U.det).natDegree = 0 := Polynomial.natDegree_eq_zero_of_isUnit (hs.mul hU)
    refine (Polynomial.natDegree_mul_le).trans ?_
    rw [h0, add_zero]
    exact hD g hginj
  have hid' : (A.submatrix id g).det * (s * U.det) =
      ((A * U).submatrix id jc).det * (U.submatrix tT jJ).det := hid
  rw [hid'] at hl
  rw [Polynomial.natDegree_mul hP hB] at hl
  exact le_trans (Nat.le_add_left _ _) hl


theorem pB2_coeff_prod {N : Type} [DecidableEq N] (s : Finset N) (f : N → ℚ[X]) (d : N → ℕ)
    (h : ∀ i ∈ s, (f i).natDegree ≤ d i) :
    (∏ i ∈ s, f i).natDegree ≤ ∑ i ∈ s, d i ∧
      (∏ i ∈ s, f i).coeff (∑ i ∈ s, d i) = ∏ i ∈ s, (f i).coeff (d i) := by
  induction s using Finset.induction_on with
  | empty => simp
  | insert a s ha ih =>
    have ih' := ih (fun i hi => h i (Finset.mem_insert_of_mem hi))
    have ha' := h a (Finset.mem_insert_self a s)
    rw [Finset.prod_insert ha, Finset.sum_insert ha, Finset.prod_insert ha]
    refine ⟨?_, ?_⟩
    · exact Polynomial.natDegree_mul_le.trans (add_le_add ha' ih'.1)
    · exact (Polynomial.coeff_mul_add_eq_of_natDegree_le ha' ih'.1).trans (by rw [ih'.2])

theorem pB2_det_lead {N : Type} [Fintype N] [DecidableEq N] (B : Matrix N N ℚ[X])
    (mu : N → ℕ) (hmu : ∀ a b, (B a b).natDegree ≤ mu b) :
    B.det.natDegree ≤ ∑ b, mu b ∧
      B.det.coeff (∑ b, mu b) = (Matrix.of fun a b => (B a b).coeff (mu b)).det := by
  have key : ∀ σ : Equiv.Perm N, (∏ i, B (σ i) i).natDegree ≤ ∑ b, mu b ∧
      (∏ i, B (σ i) i).coeff (∑ b, mu b) = ∏ i, (B (σ i) i).coeff (mu i) :=
    fun σ => pB2_coeff_prod Finset.univ _ mu (fun i _ => hmu _ _)
  constructor
  · rw [Matrix.det_apply]
    apply Polynomial.natDegree_sum_le_of_forall_le
    intro σ _
    rw [Units.smul_def]
    exact (Polynomial.natDegree_smul_le _ _).trans (key σ).1
  · rw [Matrix.det_apply, Matrix.det_apply, Polynomial.finsetSum_coeff]
    refine Finset.sum_congr rfl fun σ _ => ?_
    rw [Units.smul_def, Units.smul_def, Polynomial.coeff_smul, (key σ).2]
    rfl

theorem pB2_sum_le_natDegree {N : Type} [Fintype N] [DecidableEq N] (B : Matrix N N ℚ[X])
    (mu : N → ℕ) (hmu : ∀ a b, (B a b).natDegree ≤ mu b)
    (hlead : (Matrix.of fun a b => (B a b).coeff (mu b)).det ≠ 0) :
    ∑ b, mu b ≤ B.det.natDegree := by
  have h := (pB2_det_lead B mu hmu).2
  rw [← h] at hlead
  exact Polynomial.le_natDegree_of_ne_zero hlead


theorem pB2_exists_rows {m N : ℕ} (ell : Fin N → (Fin m → ℚ)) (hli : LinearIndependent ℚ ell) :
    ∃ t : Fin N → Fin m, Function.Injective t ∧
      (Matrix.of fun a b => ell b (t a)).det ≠ 0 := by
  classical
  let L : Matrix (Fin m) (Fin N) ℚ := Matrix.of fun k a => ell a k
  have hcols : LinearIndependent ℚ L.col := hli
  have hrank : L.rank = N := by
    rw [Matrix.rank_eq_finrank_span_cols, finrank_span_eq_card hcols]; simp
  have hrow : Module.finrank ℚ (Submodule.span ℚ (Set.range L.row)) = N := by
    rw [← Matrix.rank_eq_finrank_span_row, hrank]
  have htop : Submodule.span ℚ (Set.range L.row) = ⊤ := by
    apply Submodule.eq_top_of_finrank_eq
    rw [hrow]; simp
  obtain ⟨κ, a, ainj, hsp, hli'⟩ := exists_linearIndependent' ℚ (fun k => L.row k)
  have : Fintype κ := Fintype.ofInjective a ainj
  have hcard : Fintype.card κ = N := by
    have h1 := finrank_span_eq_card hli'
    have h2 : Submodule.span ℚ (Set.range ((fun k => L.row k) ∘ a)) = ⊤ := by
      rw [hsp]; exact htop
    rw [h2, finrank_top] at h1
    simpa using h1.symm
  let e : Fin N ≃ κ := (Fintype.equivFinOfCardEq hcard).symm
  refine ⟨fun i => a (e i), ainj.comp e.injective, ?_⟩
  have hM : LinearIndependent ℚ (Matrix.of fun i b => ell b (a (e i))).row := by
    have := hli'.comp e e.injective
    exact this
  have hu := Matrix.linearIndependent_rows_iff_isUnit.mp hM
  exact (isUnit_iff_ne_zero.mp ((Matrix.isUnit_iff_isUnit_det _).mp hu))


theorem pB2_det_update {m : ℕ} {κ : Type} [DecidableEq κ] (U : Matrix (Fin m) (Fin m) ℚ[X])
    (j0 : Fin m) (e : κ → Fin m) (f : κ → ℚ[X]) (t : Finset κ)
    (he : ∀ a ∈ t, e a ≠ j0) :
    (Matrix.updateCol U j0 (fun k => U k j0 + ∑ a ∈ t, f a * U k (e a))).det = U.det := by
  induction t using Finset.induction_on with
  | empty => simp
  | insert a t ha ih =>
    have ih' := ih (fun b hb => he b (Finset.mem_insert_of_mem hb))
    have hae : e a ≠ j0 := he a (Finset.mem_insert_self a t)
    set U1 := Matrix.updateCol U j0 (fun k => U k j0 + ∑ a ∈ t, f a * U k (e a)) with hU1
    have hEq : Matrix.updateCol U j0 (fun k => U k j0 + ∑ b ∈ insert a t, f b * U k (e b)) =
        Matrix.updateCol U1 j0 (fun k => U1 k j0 + f a * U1 k (e a)) := by
      refine Matrix.ext fun i j => ?_
      by_cases hj : j = j0
      · subst hj
        simp [hU1, Finset.sum_insert ha, Matrix.updateCol_ne hae]
        ring
      · simp [hU1, Matrix.updateCol_ne hj]
    rw [hEq]
    have := Matrix.det_updateCol_add_smul_self U1 (i := j0) (j := e a) (Ne.symm hae) (f a)
    simp only [smul_eq_mul] at this
    rw [this, ih']


/-- Degree of a column. -/
def pB2_mu {m : ℕ} (U : Matrix (Fin m) (Fin m) ℚ[X]) (j : Fin m) : ℕ :=
  vecDeg (fun k => U k j)

/-- Leading coefficient vector of a column. -/
noncomputable def pB2_ell {m : ℕ} (U : Matrix (Fin m) (Fin m) ℚ[X]) (j : Fin m) : Fin m → ℚ :=
  fun k => (U k j).coeff (pB2_mu U j)

theorem pB2_natDegree_le_mu {m : ℕ} (U : Matrix (Fin m) (Fin m) ℚ[X]) (k j : Fin m) :
    (U k j).natDegree ≤ pB2_mu U j :=
  Finset.le_sup (f := fun k => (U k j).natDegree) (Finset.mem_univ k)

theorem pB2_col_ne {m : ℕ} (U : Matrix (Fin m) (Fin m) ℚ[X]) (hU : IsUnit U.det) (j : Fin m) :
    ∃ k, U k j ≠ 0 := by
  by_contra h
  push Not at h
  exact hU.ne_zero (Matrix.det_eq_zero_of_column_eq_zero j h)

theorem pB2_reduce {n : ℕ} (A : Matrix (Fin n) (Fin (2 * n + 1)) ℚ[X])
    (U : Matrix (Fin (2 * n + 1)) (Fin (2 * n + 1)) ℚ[X]) (hU : IsUnit U.det)
    (jJ : Fin (n + 1) → Fin (2 * n + 1)) (hjJ : Function.Injective jJ)
    (hker : ∀ b, A.mulVec (fun k => U k (jJ b)) = 0)
    (hdep : ¬ LinearIndependent ℚ (fun a => pB2_ell U (jJ a))) :
    ∃ U' : Matrix (Fin (2 * n + 1)) (Fin (2 * n + 1)) ℚ[X], IsUnit U'.det ∧
      (∀ b, A.mulVec (fun k => U' k (jJ b)) = 0) ∧
      ∑ b, pB2_mu U' (jJ b) < ∑ b, pB2_mu U (jJ b) := by
  classical
  obtain ⟨c, hc, a1, ha1⟩ := Fintype.not_linearIndependent_iff.mp hdep
  set s : Finset (Fin (n + 1)) := Finset.univ.filter (fun a => c a ≠ 0) with hs
  have hsne : s.Nonempty := ⟨a1, by simp [hs, ha1]⟩
  obtain ⟨a0, ha0s, ha0max⟩ := Finset.exists_max_image s (fun a => pB2_mu U (jJ a)) hsne
  have hca0 : c a0 ≠ 0 := by simpa [hs] using ha0s
  set t := s.erase a0 with ht
  set j0 := jJ a0 with hj0
  set mu0 := pB2_mu U j0 with hmu0
  let f : Fin (n + 1) → ℚ[X] := fun a =>
    Polynomial.C (c a / c a0) * Polynomial.X ^ (mu0 - pB2_mu U (jJ a))
  let v : Fin (2 * n + 1) → ℚ[X] := fun k => U k j0 + ∑ a ∈ t, f a * U k (jJ a)
  have hta : ∀ a ∈ t, a ≠ a0 := fun a ha => Finset.ne_of_mem_erase ha
  have htmu : ∀ a ∈ t, pB2_mu U (jJ a) ≤ mu0 := fun a ha =>
    ha0max a (Finset.mem_of_mem_erase ha)
  have hne0 : ∀ a ∈ t, jJ a ≠ j0 := fun a ha h => hta a ha (hjJ h)
  -- the new matrix
  let U' := Matrix.updateCol U j0 v
  have hU'det : U'.det = U.det := pB2_det_update U j0 jJ f t hne0
  have hU' : IsUnit U'.det := by rw [hU'det]; exact hU
  -- kernel property
  have hv : v = (fun k => U k j0) + ∑ a ∈ t, f a • (fun k => U k (jJ a)) := by
    funext k; simp [v, Finset.sum_apply]
  have hAv : A.mulVec v = 0 := by
    rw [hv, Matrix.mulVec_add, Matrix.mulVec_sum]
    simp only [Matrix.mulVec_smul]
    rw [hker a0]
    simp [hker]
  -- degree bound
  have hdeg : ∀ k, (v k).natDegree ≤ mu0 := by
    intro k
    refine Polynomial.natDegree_add_le_of_degree_le (pB2_natDegree_le_mu U k j0) ?_
    apply Polynomial.natDegree_sum_le_of_forall_le
    intro a ha
    have h1 : (f a).natDegree ≤ mu0 - pB2_mu U (jJ a) := Polynomial.natDegree_C_mul_X_pow_le _ _
    have h2 := pB2_natDegree_le_mu U k (jJ a)
    have h3 := htmu a ha
    refine Polynomial.natDegree_mul_le.trans ?_
    omega
  -- coefficient vanishes
  have hcoef : ∀ k, (v k).coeff mu0 = 0 := by
    intro k
    have hterm : ∀ a ∈ t, (f a * U k (jJ a)).coeff mu0 = (c a / c a0) * pB2_ell U (jJ a) k := by
      intro a ha
      have h3 := htmu a ha
      simp only [f, mul_assoc, Polynomial.coeff_C_mul, Polynomial.coeff_X_pow_mul', pB2_ell]
      rw [ite_eq_left_iff.mpr (fun h => absurd (Nat.sub_le _ _) h)]
      congr 2
      omega
    have hsum := congrFun hc k
    simp only [Finset.sum_apply, Pi.smul_apply, smul_eq_mul, Pi.zero_apply] at hsum
    have hsum2 : ∑ a ∈ s, c a * pB2_ell U (jJ a) k = 0 := by
      rw [hs, Finset.sum_filter_of_ne, hsum]
      intro a _ h hca
      exact h (by rw [hca, zero_mul])
    rw [← Finset.add_sum_erase s _ ha0s] at hsum2
    simp only [v, Polynomial.coeff_add, Polynomial.finsetSum_coeff]
    rw [Finset.sum_congr rfl hterm]
    have hS : ∑ x ∈ t, c x / c a0 * pB2_ell U (jJ x) k =
        (c a0)⁻¹ * ∑ x ∈ t, c x * pB2_ell U (jJ x) k := by
      rw [Finset.mul_sum]
      exact Finset.sum_congr rfl fun a _ => by rw [div_eq_inv_mul, mul_assoc]
    have hS2 : ∑ x ∈ t, c x * pB2_ell U (jJ x) k = -(c a0 * pB2_ell U (jJ a0) k) := by
      rw [ht]; linarith
    rw [hS, hS2]
    show pB2_ell U (jJ a0) k + _ = 0
    field_simp
    ring
  -- the new column is nonzero
  obtain ⟨k0, hk0⟩ := pB2_col_ne U' hU' j0
  have hk0' : v k0 ≠ 0 := by simpa [U'] using hk0
  have hlt : ∀ k, (v k).natDegree < mu0 ∨ v k = 0 := by
    intro k
    by_cases hk : v k = 0
    · exact Or.inr hk
    · refine Or.inl (lt_of_le_of_ne (hdeg k) fun h => hk ?_)
      have := hcoef k
      rwa [← h, Polynomial.coeff_natDegree, Polynomial.leadingCoeff_eq_zero] at this
  have hmu0pos : 0 < mu0 := by
    rcases hlt k0 with h | h
    · exact lt_of_le_of_lt (Nat.zero_le _) h
    · exact absurd h hk0'
  have hnewlt : vecDeg (fun k => U' k j0) < mu0 := by
    rw [vecDeg, Finset.sup_lt_iff (by simpa using hmu0pos)]
    intro k _
    simp only [U', Matrix.updateCol_self]
    rcases hlt k with h | h
    · exact h
    · rw [h]; simpa using hmu0pos
  refine ⟨U', hU', ?_, ?_⟩
  · intro b
    by_cases hb : b = a0
    · subst hb
      simpa [U', hj0] using hAv
    · have : jJ b ≠ j0 := fun h => hb (hjJ h)
      simpa [U', Matrix.updateCol_ne this] using hker b
  · apply Finset.sum_lt_sum
    · intro b _
      by_cases hb : b = a0
      · subst hb
        exact le_of_lt hnewlt
      · have : jJ b ≠ j0 := fun h => hb (hjJ h)
        simp [pB2_mu, U', Matrix.updateCol_ne this]
    · exact ⟨a0, Finset.mem_univ _, hnewlt⟩


theorem pB2_indep (n D : ℕ) (A : Matrix (Fin n) (Fin (2 * n + 1)) ℚ[X])
    (hD : ∀ g : Fin n → Fin (2 * n + 1), Function.Injective g →
      ((A.submatrix id g).det).natDegree ≤ D)
    (hne : ∃ g : Fin n → Fin (2 * n + 1), Function.Injective g ∧
      (A.submatrix id g).det ≠ 0)
    (U : Matrix (Fin (2 * n + 1)) (Fin (2 * n + 1)) ℚ[X]) (hU : IsUnit U.det)
    (jJ : Fin (n + 1) → Fin (2 * n + 1)) (hjJ : Function.Injective jJ)
    (hker : ∀ b, A.mulVec (fun k => U k (jJ b)) = 0)
    (hli : LinearIndependent ℚ (fun a => pB2_ell U (jJ a))) :
    ∑ b, pB2_mu U (jJ b) ≤ D := by
  obtain ⟨t, htinj, hdet⟩ := pB2_exists_rows (fun a => pB2_ell U (jJ a)) hli
  have h1 := pB2_sum_le_natDegree (U.submatrix t jJ) (fun b => pB2_mu U (jJ b))
    (fun a b => pB2_natDegree_le_mu U _ _) hdet
  exact h1.trans (pB2_deg_bound n D A hD hne U hU jJ hjJ hker t htinj)

theorem pB2_main (n D : ℕ) (A : Matrix (Fin n) (Fin (2 * n + 1)) ℚ[X])
    (hD : ∀ g : Fin n → Fin (2 * n + 1), Function.Injective g →
      ((A.submatrix id g).det).natDegree ≤ D)
    (hne : ∃ g : Fin n → Fin (2 * n + 1), Function.Injective g ∧
      (A.submatrix id g).det ≠ 0)
    (jJ : Fin (n + 1) → Fin (2 * n + 1)) (hjJ : Function.Injective jJ) :
    ∀ (w : ℕ) (U : Matrix (Fin (2 * n + 1)) (Fin (2 * n + 1)) ℚ[X]), IsUnit U.det →
      (∀ b, A.mulVec (fun k => U k (jJ b)) = 0) → ∑ b, pB2_mu U (jJ b) = w →
      ∃ U' : Matrix (Fin (2 * n + 1)) (Fin (2 * n + 1)) ℚ[X], IsUnit U'.det ∧
        (∀ b, A.mulVec (fun k => U' k (jJ b)) = 0) ∧ ∑ b, pB2_mu U' (jJ b) ≤ D := by
  intro w
  induction w using Nat.strong_induction_on with
  | _ w ih =>
    intro U hU hker hw
    by_cases hli : LinearIndependent ℚ (fun a => pB2_ell U (jJ a))
    · exact ⟨U, hU, hker, pB2_indep n D A hD hne U hU jJ hjJ hker hli⟩
    · obtain ⟨U', hU', hker', hlt⟩ := pB2_reduce A U hU jJ hjJ hker hli
      exact ih _ (hw ▸ hlt) U' hU' hker' rfl

theorem reduced_family (n D : ℕ) (A : Matrix (Fin n) (Fin (2 * n + 1)) ℚ[X])
    (hD : ∀ g : Fin n → Fin (2 * n + 1), Function.Injective g →
      ((A.submatrix id g).det).natDegree ≤ D)
    (hne : ∃ g : Fin n → Fin (2 * n + 1), Function.Injective g ∧
      (A.submatrix id g).det ≠ 0)
    (U : Matrix (Fin (2 * n + 1)) (Fin (2 * n + 1)) ℚ[X]) (J : Finset (Fin (2 * n + 1)))
    (hU : IsUnit U.det) (hJ : J.card = n + 1)
    (hker : ∀ j ∈ J, A.mulVec (fun k => U k j) = 0) :
    ∃ b : Fin (n + 1) → (Fin (2 * n + 1) → ℚ[X]),
      (∀ j, A.mulVec (b j) = 0) ∧ LinearIndependent ℚ[X] b ∧ ∑ j, vecDeg (b j) ≤ D := by
  classical
  let jJ : Fin (n + 1) → Fin (2 * n + 1) := fun a => J.orderEmbOfFin hJ a
  have hjJ : Function.Injective jJ := (J.orderEmbOfFin hJ).injective
  have hker' : ∀ b, A.mulVec (fun k => U k (jJ b)) = 0 := fun b =>
    hker _ (Finset.orderEmbOfFin_mem J hJ b)
  obtain ⟨U', hU', hkU', hle⟩ := pB2_main n D A hD hne jJ hjJ _ U hU hker' rfl
  refine ⟨fun a k => U' k (jJ a), hkU', ?_, hle⟩
  have hcols := Matrix.linearIndependent_cols_of_det_ne_zero hU'.ne_zero
  exact hcols.comp jJ hjJ


end PieceB2

section PieceCD

open Polynomial

theorem pCD_mem {α ι : Type} [Fintype α] [Fintype ι] (A : Matrix α ι ℚ[X]) (L : ℕ)
    (R : ι → ℚ[X]) :
    R ∈ kerSpaceGen A L ↔ A.mulVec R = 0 ∧ ∀ k, (R k).degree ≤ (L : WithBot ℕ) := by
  simp [kerSpaceGen, Submodule.mem_inf, Submodule.mem_iInf, Polynomial.mem_degreeLE]

theorem pCD_finLE (L : ℕ) : Module.Finite ℚ (Polynomial.degreeLE ℚ (L : WithBot ℕ)) := by
  rw [← Polynomial.degreeLT_succ_eq_degreeLE]
  exact Module.Finite.equiv (Polynomial.degreeLTEquiv ℚ (L+1)).symm

theorem kerSpaceGen_finite {α ι : Type} [Fintype α] [Fintype ι] (A : Matrix α ι ℚ[X]) (L : ℕ) :
    Module.Finite ℚ (kerSpaceGen A L) := by
  have := pCD_finLE L
  let f : kerSpaceGen A L →ₗ[ℚ] (ι → Polynomial.degreeLE ℚ (L : WithBot ℕ)) :=
    LinearMap.pi fun k => LinearMap.codRestrict _
      ((LinearMap.proj (R := ℚ) (φ := fun _ : ι => ℚ[X]) k).comp (kerSpaceGen A L).subtype)
      (fun R => Polynomial.mem_degreeLE.mpr (((pCD_mem A L R.1).mp R.2).2 k))
  refine Module.Finite.of_injective f ?_
  intro R S h
  apply Subtype.ext
  funext k
  exact congrArg (fun g => (g k : ℚ[X])) h

theorem kerSpaceGen_finrank_ge {α ι : Type} [Fintype α] [Fintype ι] (A : Matrix α ι ℚ[X])
    {r : ℕ} (b : Fin r → (ι → ℚ[X])) (hb : ∀ j, A.mulVec (b j) = 0)
    (hli : LinearIndependent ℚ[X] b) (L : ℕ) :
    (r : ℤ) * (L + 1) - ∑ j, (vecDeg (b j) : ℤ) ≤ Module.finrank ℚ (kerSpaceGen A L) := by
  have := kerSpaceGen_finite A L
  let v : (Σ j : Fin r, Fin (L + 1 - vecDeg (b j))) → (ι → ℚ[X]) :=
    fun p => (X ^ (p.2 : ℕ) : ℚ[X]) • b p.1
  have hv : ∀ p, v p ∈ kerSpaceGen A L := by
    intro p
    rw [pCD_mem]
    refine ⟨?_, fun k => ?_⟩
    · simp only [v, Matrix.mulVec_smul, hb, smul_zero]
    · apply Polynomial.degree_le_of_natDegree_le
      have h1 : (b p.1 k).natDegree ≤ vecDeg (b p.1) :=
        Finset.le_sup (f := fun k => (b p.1 k).natDegree) (Finset.mem_univ k)
      have h2 := p.2.isLt
      calc (((X ^ (p.2 : ℕ) : ℚ[X]) • b p.1) k).natDegree
          = ((X ^ (p.2 : ℕ) : ℚ[X]) * b p.1 k).natDegree := rfl
        _ ≤ (X ^ (p.2 : ℕ) : ℚ[X]).natDegree + (b p.1 k).natDegree := natDegree_mul_le
        _ ≤ (p.2 : ℕ) + vecDeg (b p.1) := by
            gcongr
            exact (natDegree_X_pow_le _)
        _ ≤ L := by omega
  have hind : LinearIndependent ℚ (fun p => (⟨v p, hv p⟩ : kerSpaceGen A L)) := by
    apply LinearIndependent.of_comp (kerSpaceGen A L).subtype
    show LinearIndependent ℚ v
    rw [Fintype.linearIndependent_iff]
    intro g hg
    have key : ∀ j, (∑ a : Fin (L + 1 - vecDeg (b j)),
        (C (g ⟨j, a⟩) * X ^ (a : ℕ) : ℚ[X])) = 0 := by
      have h2 := (Fintype.linearIndependent_iff.mp hli)
        (fun j => ∑ a : Fin (L + 1 - vecDeg (b j)), (C (g ⟨j, a⟩) * X ^ (a : ℕ) : ℚ[X])) (by
          funext k
          have := congrFun hg k
          simp only [v, Finset.sum_apply, Pi.smul_apply, Pi.zero_apply] at this ⊢
          rw [← this, Fintype.sum_sigma]
          refine Finset.sum_congr rfl fun j _ => ?_
          rw [Finset.sum_smul]
          refine Finset.sum_congr rfl fun a _ => ?_
          rw [smul_eq_mul, smul_eq_mul, Polynomial.smul_eq_C_mul]
          ring)
      exact h2
    rintro ⟨j, a⟩
    have := congrArg (fun p => p.coeff (a : ℕ)) (key j)
    simp only [finsetSum_coeff, coeff_C_mul_X_pow, coeff_zero] at this
    simpa [Fin.val_inj] using this
  have hc := hind.fintype_card_le_finrank
  rw [Fintype.card_sigma] at hc
  simp only [Fintype.card_fin] at hc
  have : (r : ℤ) * (L + 1) - ∑ j, (vecDeg (b j) : ℤ) ≤
      ((∑ j, (L + 1 - vecDeg (b j)) : ℕ) : ℤ) := by
    push_cast
    have h3 : (r : ℤ) * (L + 1) = ∑ _j : Fin r, ((L : ℤ) + 1) := by simp
    rw [h3, ← Finset.sum_sub_distrib]
    refine Finset.sum_le_sum fun j _ => ?_
    have h4 : ((L + 1 - vecDeg (b j) : ℕ) : ℤ) ≥ (L : ℤ) + 1 - vecDeg (b j) := by omega
    exact h4
  exact this.trans (by exact_mod_cast hc)

/-- Multiplication of a polynomial vector by `X - C q`. -/
noncomputable def pCD_mulXq {ι : Type} [Fintype ι] (q : ℚ) : (ι → ℚ[X]) →ₗ[ℚ] (ι → ℚ[X]) :=
  LinearMap.pi fun k => (LinearMap.mulLeft ℚ (X - C q : ℚ[X])).comp
    (LinearMap.proj (R := ℚ) (φ := fun _ : ι => ℚ[X]) k)

theorem pCD_mulXq_apply {ι : Type} [Fintype ι] (q : ℚ) (R : ι → ℚ[X]) (k : ι) :
    pCD_mulXq q R k = (X - C q) * R k := rfl

theorem pCD_mulXq_injective {ι : Type} [Fintype ι] (q : ℚ) :
    Function.Injective (pCD_mulXq (ι := ι) q) := by
  intro R S h
  funext k
  have := congrFun h k
  rw [pCD_mulXq_apply, pCD_mulXq_apply] at this
  exact mul_left_cancel₀ (X_sub_C_ne_zero q) this

theorem pCD_ker_eq {α ι : Type} [Fintype α] [Fintype ι] (A : Matrix α ι ℚ[X]) (q : ℚ) (L : ℕ) :
    LinearMap.ker (evalAtGen (ι := ι) q) ⊓ kerSpaceGen A L =
      (kerPrevGen A L).map (pCD_mulXq q) := by
  have hev : ∀ R : ι → ℚ[X], R ∈ LinearMap.ker (evalAtGen (ι := ι) q) ↔ ∀ k, (R k).eval q = 0 := by
    intro R
    simp only [LinearMap.mem_ker]
    constructor
    · intro h k
      exact congrFun h k
    · intro h
      funext k
      exact h k
  have hmul : ∀ R : ι → ℚ[X], A.mulVec (pCD_mulXq q R) = (X - C q) • A.mulVec R := by
    intro R
    have : pCD_mulXq q R = (X - C q : ℚ[X]) • R := rfl
    rw [this, Matrix.mulVec_smul]
  cases L with
  | zero =>
    have : kerPrevGen A 0 = ⊥ := rfl
    rw [this, Submodule.map_bot]
    rw [eq_bot_iff]
    intro R hR
    rw [Submodule.mem_inf] at hR
    obtain ⟨h1, h2⟩ := hR
    rw [hev] at h1
    rw [Submodule.mem_bot]
    have h3 := ((pCD_mem A 0 R).mp h2).2
    funext k
    have h4 := Polynomial.eq_C_of_degree_le_zero (by simpa using h3 k)
    have h5 := h1 k
    rw [h4, eval_C] at h5
    rw [h4, h5]
    simp
  | succ L =>
    have : kerPrevGen A (L + 1) = kerSpaceGen A L := rfl
    rw [this]
    ext R
    rw [Submodule.mem_inf, hev, Submodule.mem_map, pCD_mem]
    constructor
    · rintro ⟨h1, h2, h3⟩
      refine ⟨fun k => R k /ₘ (X - C q), ?_, ?_⟩
      · have hdiv : ∀ k, (X - C q) * (R k /ₘ (X - C q)) = R k := fun k =>
          mul_divByMonic_eq_iff_isRoot.mpr (h1 k)
        have hRq : R = pCD_mulXq q (fun k => R k /ₘ (X - C q)) := by
          funext k
          exact (hdiv k).symm
        rw [pCD_mem]
        constructor
        · rw [hRq, hmul] at h2
          funext a
          have := congrFun h2 a
          simp only [Pi.smul_apply, Pi.zero_apply, smul_eq_mul] at this
          exact (mul_eq_zero.mp this).resolve_left (X_sub_C_ne_zero q)
        · intro k
          have hk := (h3 k)
          rw [← hdiv k] at hk
          by_cases h0 : R k /ₘ (X - C q) = 0
          · simp [h0]
          · rw [degree_mul, degree_X_sub_C] at hk
            have hd : (R k /ₘ (X - C q)).degree = ((R k /ₘ (X - C q)).natDegree : WithBot ℕ) :=
              degree_eq_natDegree h0
            rw [hd] at hk ⊢
            have : 1 + (R k /ₘ (X - C q)).natDegree ≤ L + 1 := by exact_mod_cast hk
            exact_mod_cast (by omega : (R k /ₘ (X - C q)).natDegree ≤ L)
      · funext k
        exact (mul_divByMonic_eq_iff_isRoot.mpr (h1 k))
    · rintro ⟨R', hR', rfl⟩
      obtain ⟨h1, h2⟩ := (pCD_mem A L R').mp hR'
      refine ⟨fun k => ?_, ?_, fun k => ?_⟩
      · rw [pCD_mulXq_apply]; simp
      · rw [hmul, h1, smul_zero]
      · rw [pCD_mulXq_apply]
        by_cases h0 : R' k = 0
        · simp [h0]
        · rw [degree_mul, degree_X_sub_C, degree_eq_natDegree h0]
          have := h2 k
          rw [degree_eq_natDegree h0] at this
          have : (R' k).natDegree ≤ L := by exact_mod_cast this
          have : 1 + (R' k).natDegree ≤ L + 1 := by omega
          exact_mod_cast this

theorem kerSpaceGen_eval_rank {α ι : Type} [Fintype α] [Fintype ι] (A : Matrix α ι ℚ[X])
    (q : ℚ) (L : ℕ) :
    (Module.finrank ℚ ((kerSpaceGen A L).map (evalAtGen q)) : ℤ) =
      Module.finrank ℚ (kerSpaceGen A L) - Module.finrank ℚ (kerPrevGen A L) := by
  have := kerSpaceGen_finite A L
  have hrn := LinearMap.finrank_range_add_finrank_ker
    ((evalAtGen (ι := ι) q).comp (kerSpaceGen A L).subtype)
  have hr : LinearMap.range ((evalAtGen (ι := ι) q).comp (kerSpaceGen A L).subtype) =
      (kerSpaceGen A L).map (evalAtGen q) := by
    rw [LinearMap.range_comp, Submodule.range_subtype]
  have hk : Module.finrank ℚ (LinearMap.ker
      ((evalAtGen (ι := ι) q).comp (kerSpaceGen A L).subtype)) =
      Module.finrank ℚ (kerPrevGen A L) := by
    rw [← Submodule.finrank_map_subtype_eq, LinearMap.ker_comp,
      Submodule.map_comap_subtype, inf_comm, pCD_ker_eq]
    exact (Submodule.equivMapOfInjective _ (pCD_mulXq_injective q) _).finrank_eq.symm
  rw [hr, hk] at hrn
  omega

end PieceCD


section PieceEF
open Polynomial

theorem pEF_coeff_X_pow_mul {S : Type} [Semiring S] (p : S[X]) (L e t : ℕ)
    (hp : p.natDegree ≤ L) :
    (X ^ e * p).coeff t = ∑ j : Fin (L + 1), if e + (j : ℕ) = t then p.coeff j else 0 := by
  rw [Fin.sum_univ_eq_sum_range (fun j => if e + j = t then p.coeff j else 0) (L + 1)]
  conv_lhs => rw [p.as_sum_range' (L + 1) (by omega)]
  simp only [Finset.mul_sum, finsetSum_coeff, X_pow_mul_monomial, coeff_monomial]
  refine Finset.sum_congr rfl fun j _ => ?_
  by_cases h : e + j = t
  · simp [h, add_comm]
  · simp [h, add_comm]

noncomputable def pEF_rho {n : ℕ} (e : Fin n → Fin (2 * n + 1) → ℕ) (L : ℕ) (c : Fin n × ℕ) :
    Module.Dual ℚ (Fin (2 * n + 1) × Fin (L + 1) → ℚ) :=
  ∑ p : Fin (2 * n + 1) × Fin (L + 1),
    if e c.1 p.1 + (p.2 : ℕ) = c.2 then LinearMap.proj p else 0

theorem pEF_rho_apply {n : ℕ} (e : Fin n → Fin (2 * n + 1) → ℕ) (L : ℕ) (c : Fin n × ℕ)
    (r : Fin (2 * n + 1) × Fin (L + 1) → ℚ) :
    pEF_rho e L c r = ∑ p : Fin (2 * n + 1) × Fin (L + 1),
      if e c.1 p.1 + (p.2 : ℕ) = c.2 then r p else 0 := by
  simp only [pEF_rho, LinearMap.sum_apply]
  refine Finset.sum_congr rfl fun p _ => ?_
  split_ifs <;> simp

theorem pEF_coeff_mulVec {S : Type} [CommRing S] {n : ℕ} (e : Fin n → Fin (2 * n + 1) → ℕ)
    (L : ℕ) (R : Fin (2 * n + 1) → S[X]) (hR : ∀ k, (R k).natDegree ≤ L) (c : Fin n × ℕ) :
    ((monoMat S e).mulVec R c.1).coeff c.2 =
      ∑ p : Fin (2 * n + 1) × Fin (L + 1),
        if e c.1 p.1 + (p.2 : ℕ) = c.2 then (R p.1).coeff p.2 else 0 := by
  simp only [Matrix.mulVec, dotProduct, monoMat, finsetSum_coeff]
  rw [Fintype.sum_prod_type]
  refine Finset.sum_congr rfl fun k _ => ?_
  exact pEF_coeff_X_pow_mul (R k) L (e c.1 k) c.2 (hR k)

noncomputable def pEF_coefMap (n : ℕ) (L : ℕ) :
    (Fin (2 * n + 1) → ℚ[X]) →ₗ[ℚ] (Fin (2 * n + 1) × Fin (L + 1) → ℚ) :=
  LinearMap.pi fun p => (Polynomial.lcoeff ℚ (p.2 : ℕ)).comp (LinearMap.proj p.1)

theorem pEF_mem_ker {n : ℕ} (e : Fin n → Fin (2 * n + 1) → ℕ) (L : ℕ)
    (R : Fin (2 * n + 1) → ℚ[X]) (hR : R ∈ kerSpaceGen (monoMat ℚ e) L) :
    (∀ k, (R k).natDegree ≤ L) ∧ (monoMat ℚ e).mulVec R = 0 := by
  simp only [kerSpaceGen, Submodule.mem_inf, Submodule.mem_iInf, Submodule.mem_comap,
    LinearMap.mem_ker, Submodule.restrictScalars_mem, Matrix.mulVecLin_apply,
    LinearMap.coe_proj, Polynomial.mem_degreeLE] at hR
  exact ⟨fun k => natDegree_le_of_degree_le (hR.2 k), hR.1⟩

theorem pEF_finrank_le {n : ℕ} (e : Fin n → Fin (2 * n + 1) → ℕ) (L : ℕ) :
    Module.finrank ℚ (kerSpaceGen (monoMat ℚ e) L) ≤
      Module.finrank ℚ (Submodule.span ℚ (Set.range (pEF_rho e L))).dualCoannihilator := by
  have hmaps : ∀ R ∈ kerSpaceGen (monoMat ℚ e) L, pEF_coefMap n L R ∈
      (Submodule.span ℚ (Set.range (pEF_rho e L))).dualCoannihilator := by
    intro R hR
    obtain ⟨hdeg, hmul⟩ := pEF_mem_ker e L R hR
    rw [Submodule.mem_dualCoannihilator]
    intro φ hφ
    induction hφ using Submodule.span_induction with
    | mem φ hφ =>
      obtain ⟨c, rfl⟩ := hφ
      rw [pEF_rho_apply]
      have h := pEF_coeff_mulVec e L R hdeg c
      rw [hmul] at h
      simp only [Pi.zero_apply, coeff_zero] at h
      refine Eq.trans (Finset.sum_congr rfl fun p _ => ?_) h.symm
      simp [pEF_coefMap]
    | zero => simp
    | add x y _ _ hx hy => simp [hx, hy]
    | smul a x _ hx => simp [hx]
  let f := ((pEF_coefMap n L).domRestrict (kerSpaceGen (monoMat ℚ e) L)).codRestrict _
    (fun R => hmaps R.1 R.2)
  refine LinearMap.finrank_le_finrank_of_injective (f := f) ?_
  rw [← LinearMap.ker_eq_bot, LinearMap.ker_eq_bot']
  intro R hR
  obtain ⟨hdeg, -⟩ := pEF_mem_ker e L R.1 R.2
  have h0 : pEF_coefMap n L R.1 = 0 := by
    exact congrArg Subtype.val hR
  apply Subtype.ext
  funext k
  refine Polynomial.ext fun j => ?_
  by_cases hj : j ≤ L
  · have := congrFun h0 (k, ⟨j, Nat.lt_succ_of_le hj⟩)
    simpa [pEF_coefMap] using this
  · simp [coeff_eq_zero_of_natDegree_lt (lt_of_le_of_lt (hdeg k) (not_le.mp hj))]

theorem pEF_coeff_sum {L : ℕ} (w : Fin (L + 1) → ℤ) (j : ℕ) :
    (∑ j' : Fin (L + 1), monomial (j' : ℕ) (w j')).coeff j =
      if h : j < L + 1 then w ⟨j, h⟩ else 0 := by
  simp only [finsetSum_coeff, coeff_monomial]
  split_ifs with h
  · rw [Finset.sum_eq_single ⟨j, h⟩]
    · simp
    · intro b _ hb
      have : (b : ℕ) ≠ j := fun h' => hb (Fin.ext h')
      simp [this]
    · simp
  · refine Finset.sum_eq_zero fun b _ => ?_
    have : (b : ℕ) ≠ j := fun h' => h (h' ▸ b.2)
    simp [this]

theorem pEF_natDegree_sum {L : ℕ} (w : Fin (L + 1) → ℤ) :
    (∑ j' : Fin (L + 1), monomial (j' : ℕ) (w j')).natDegree ≤ L := by
  refine natDegree_sum_le_of_forall_le _ _ fun j _ => ?_
  exact (natDegree_monomial_le _).trans (Nat.lt_succ_iff.mp j.2)

theorem pEF_card_filter_le {n : ℕ} (e : Fin n → Fin (2 * n + 1) → ℕ) (L : ℕ) (c : Fin n × ℕ) :
    (Finset.univ.filter fun p : Fin (2 * n + 1) × Fin (L + 1) =>
      e c.1 p.1 + (p.2 : ℕ) = c.2).card ≤ 2 * n + 1 := by
  calc _ ≤ (Finset.univ : Finset (Fin (2 * n + 1))).card := by
        refine Finset.card_le_card_of_injOn (fun p => p.1) (fun _ _ => Finset.mem_univ _) ?_
        intro p hp q hq hpq
        simp only [Finset.coe_filter, Finset.mem_univ, true_and, Set.mem_ofPred_eq] at hp hq
        have h1 : p.1 = q.1 := hpq
        have h2 : (p.2 : ℕ) = q.2 := by rw [h1] at hp; omega
        exact Prod.ext h1 (Fin.ext h2)
    _ = 2 * n + 1 := by simp

theorem exists_small_kernel (n : ℕ) (e : Fin n → Fin (2 * n + 1) → ℕ) (L B : ℕ)
    (hnum : (2 * n + 1) ^ ((2 * n + 1) * (L + 1) -
        Module.finrank ℚ (kerSpaceGen (monoMat ℚ e) L)) <
      (B + 1) ^ Module.finrank ℚ (kerSpaceGen (monoMat ℚ e) L)) :
    ∃ R : Fin (2 * n + 1) → ℤ[X], R ≠ 0 ∧ (monoMat ℤ e).mulVec R = 0 ∧
      (∀ k, (R k).natDegree ≤ L) ∧ ∀ k j, |(R k).coeff j| ≤ (B : ℤ) := by
  classical
  obtain ⟨b, hbsub, hspan, hli⟩ := exists_linearIndependent ℚ (Set.range (pEF_rho e L))
  have : Finite b := hli.finite
  let _ : Fintype b := Fintype.ofFinite b
  have hcard : Fintype.card b =
      Module.finrank ℚ (Submodule.span ℚ (Set.range (pEF_rho e L))) := by
    have h := finrank_span_eq_card hli
    rw [Subtype.range_coe, hspan] at h
    exact h.symm
  have hdim := Subspace.finrank_add_finrank_dualCoannihilator_eq
    (Submodule.span ℚ (Set.range (pEF_rho e L)))
  have hN : Module.finrank ℚ (Fin (2 * n + 1) × Fin (L + 1) → ℚ) = (2 * n + 1) * (L + 1) := by
    simp
  have hκ := pEF_finrank_le e L
  -- the chosen functionals
  have hb : ∀ f : b, ∃ c, pEF_rho e L c = f.1 := fun f => hbsub f.2
  choose cf hcf using hb
  let natval : b → (Fin (2 * n + 1) × Fin (L + 1) → Fin (B + 1)) → ℕ := fun f x =>
    ∑ p : Fin (2 * n + 1) × Fin (L + 1),
      if e (cf f).1 p.1 + (p.2 : ℕ) = (cf f).2 then (x p : ℕ) else 0
  have hbound : ∀ f x, natval f x ≤ (2 * n + 1) * B := by
    intro f x
    simp only [natval]
    rw [← Finset.sum_filter]
    calc _ ≤ (Finset.univ.filter fun p : Fin (2 * n + 1) × Fin (L + 1) =>
          e (cf f).1 p.1 + (p.2 : ℕ) = (cf f).2).card • B := by
          refine Finset.sum_le_card_nsmul _ _ _ fun p _ => ?_
          exact Nat.lt_succ_iff.mp (x p).2
      _ ≤ (2 * n + 1) * B := by
          rw [smul_eq_mul]
          exact Nat.mul_le_mul_right _ (pEF_card_filter_le e L _)
  let g : (Fin (2 * n + 1) × Fin (L + 1) → Fin (B + 1)) →
      (b → Fin ((2 * n + 1) * B + 1)) := fun x f => ⟨natval f x, Nat.lt_succ_of_le (hbound f x)⟩
  have hlt : Fintype.card (b → Fin ((2 * n + 1) * B + 1)) <
      Fintype.card (Fin (2 * n + 1) × Fin (L + 1) → Fin (B + 1)) := by
    simp only [Fintype.card_fun, Fintype.card_fin, Fintype.card_prod, hcard]
    set κ := Module.finrank ℚ (kerSpaceGen (monoMat ℚ e) L)
    set s := Module.finrank ℚ (Submodule.span ℚ (Set.range (pEF_rho e L)))
    have hsN : s ≤ (2 * n + 1) * (L + 1) - κ := by omega
    have hm : 0 < 2 * n + 1 := Nat.succ_pos _
    calc ((2 * n + 1) * B + 1) ^ s ≤ ((2 * n + 1) * (B + 1)) ^ s :=
          Nat.pow_le_pow_left (by nlinarith) _
      _ = (2 * n + 1) ^ s * (B + 1) ^ s := mul_pow _ _ _
      _ ≤ (2 * n + 1) ^ ((2 * n + 1) * (L + 1) - κ) * (B + 1) ^ s :=
          Nat.mul_le_mul_right _ (Nat.pow_le_pow_right hm hsN)
      _ < (B + 1) ^ κ * (B + 1) ^ s :=
          Nat.mul_lt_mul_of_pos_right hnum (pow_pos (Nat.succ_pos _) _)
      _ = (B + 1) ^ (κ + s) := (pow_add _ _ _).symm
      _ ≤ (B + 1) ^ ((2 * n + 1) * (L + 1)) :=
          Nat.pow_le_pow_right (Nat.succ_pos _) (by omega)
  obtain ⟨x, y, hxy, hg⟩ := Fintype.exists_ne_map_eq_of_card_lt g hlt
  have hnat : ∀ f, natval f x = natval f y := fun f => by
    have := congrFun hg f
    exact congrArg Fin.val this
  let z : Fin (2 * n + 1) × Fin (L + 1) → ℤ := fun p => (x p : ℤ) - (y p : ℤ)
  have hz : ∀ c : Fin n × ℕ, ∑ p : Fin (2 * n + 1) × Fin (L + 1),
      (if e c.1 p.1 + (p.2 : ℕ) = c.2 then z p else 0) = 0 := by
    intro c
    have hmem : (fun p => (z p : ℚ)) ∈
        (Submodule.span ℚ (Set.range (pEF_rho e L))).dualCoannihilator := by
      rw [Submodule.mem_dualCoannihilator]
      intro φ hφ
      rw [← hspan] at hφ
      induction hφ using Submodule.span_induction with
      | mem φ hφ =>
        have h1 := hcf ⟨φ, hφ⟩
        have h2 := hnat ⟨φ, hφ⟩
        simp only at h1
        rw [← h1, pEF_rho_apply]
        simp only [natval] at h2
        have h3 : ((∑ p : Fin (2 * n + 1) × Fin (L + 1),
            if e (cf ⟨φ, hφ⟩).1 p.1 + (p.2 : ℕ) = (cf ⟨φ, hφ⟩).2 then (x p : ℕ) else 0 : ℕ) : ℚ)
            = ((∑ p : Fin (2 * n + 1) × Fin (L + 1),
            if e (cf ⟨φ, hφ⟩).1 p.1 + (p.2 : ℕ) = (cf ⟨φ, hφ⟩).2 then (y p : ℕ) else 0 : ℕ) : ℚ) := by
          rw [h2]
        push_cast at h3
        have h4 : ∀ p : Fin (2 * n + 1) × Fin (L + 1),
            (if e (cf ⟨φ, hφ⟩).1 p.1 + (p.2 : ℕ) = (cf ⟨φ, hφ⟩).2 then (z p : ℚ) else 0) =
            (if e (cf ⟨φ, hφ⟩).1 p.1 + (p.2 : ℕ) = (cf ⟨φ, hφ⟩).2 then ((x p : ℕ) : ℚ) else 0) -
            (if e (cf ⟨φ, hφ⟩).1 p.1 + (p.2 : ℕ) = (cf ⟨φ, hφ⟩).2 then ((y p : ℕ) : ℚ) else 0) := by
          intro p
          split_ifs <;> simp [z]
        rw [Finset.sum_congr rfl fun p _ => h4 p, Finset.sum_sub_distrib, h3, sub_self]
      | zero => simp
      | add u v _ _ hu hv => simp [hu, hv]
      | smul a u _ hu => simp [hu]
    have hρ : pEF_rho e L c ∈ Submodule.span ℚ (Set.range (pEF_rho e L)) :=
      Submodule.subset_span ⟨c, rfl⟩
    have := (Submodule.mem_dualCoannihilator _).mp hmem _ hρ
    rw [pEF_rho_apply] at this
    exact_mod_cast this
  have hzB : ∀ p, |z p| ≤ (B : ℤ) := fun p => by
    have h1 := (x p).2
    have h2 := (y p).2
    simp only [z]
    rw [abs_le]
    omega
  refine ⟨fun k => ∑ j : Fin (L + 1), monomial (j : ℕ) (z (k, j)), ?_, ?_, ?_, ?_⟩
  · intro h0
    apply hxy
    funext p
    have h1 := congrArg (fun R => (R p.1).coeff p.2) h0
    simp only [Pi.zero_apply, coeff_zero, pEF_coeff_sum, p.2.2] at h1
    have h2 : z p = 0 := by simpa using h1
    simp only [z] at h2
    exact Fin.ext (by omega)
  · ext i t
    have h := pEF_coeff_mulVec e L (fun k => ∑ j : Fin (L + 1), monomial (j : ℕ) (z (k, j)))
      (fun k => pEF_natDegree_sum _) (i, t)
    simp only at h
    rw [Pi.zero_apply, coeff_zero, h]
    refine Eq.trans (Finset.sum_congr rfl fun p _ => ?_) (hz (i, t))
    simp only [pEF_coeff_sum, p.2.2, dite_true, Fin.eta, Prod.mk.eta]
  · exact fun k => pEF_natDegree_sum _
  · intro k j
    rw [pEF_coeff_sum]
    split_ifs
    · exact hzB _
    · simp
/-- The primitive integer polynomial `9 X - 8` with root `8/9`. -/
noncomputable def pEF_P : ℤ[X] := C 9 * X + C (-8)

theorem pEF_P_ne : pEF_P ≠ 0 := by
  intro h
  have := congrArg (fun p => p.coeff 1) h
  simp [pEF_P, coeff_X] at this

theorem pEF_P_primitive : pEF_P.IsPrimitive := by
  intro r hr
  rw [C_dvd_iff_dvd_coeff] at hr
  have h1 := hr 1
  have h0 := hr 0
  simp [pEF_P, coeff_X] at h1 h0
  have h2 : r ∣ 9 - 8 := dvd_sub h1 h0
  exact isUnit_of_dvd_one (by simpa using h2)

theorem pEF_dvd (p : ℤ[X]) (h : Polynomial.aeval (8 / 9 : ℚ) p = 0) : pEF_P ∣ p := by
  rw [Polynomial.IsPrimitive.Int.dvd_iff_map_cast_dvd_map_cast _ _ pEF_P_primitive]
  have hroot : IsRoot (p.map (Int.castRingHom ℚ)) (8 / 9 : ℚ) := by
    rw [IsRoot.def, ← eval₂_eq_eval_map ]
    rw [Polynomial.aeval_def] at h
    simpa using h
  have h1 : X - C (8 / 9 : ℚ) ∣ p.map (Int.castRingHom ℚ) := dvd_iff_isRoot.mpr hroot
  have h2 : pEF_P.map (Int.castRingHom ℚ) = C (9 : ℚ) * (X - C (8 / 9 : ℚ)) := by
    have h3 : C (9 : ℚ) * (X - C (8 / 9 : ℚ)) = C 9 * X + C (-8) := by
      rw [mul_sub, ← C_mul, sub_eq_add_neg, ← C_neg]
      norm_num
    rw [h3]
    simp only [pEF_P, Polynomial.map_add, Polynomial.map_mul, map_C, Polynomial.map_X]
    norm_num
  rw [h2, (isUnit_C.mpr (by norm_num : IsUnit (9 : ℚ))).mul_left_dvd]
  exact h1

theorem pEF_coeff_bound (R S : ℤ[X]) (B : ℕ) (h : R = pEF_P * S)
    (hB : ∀ j, |R.coeff j| ≤ (B : ℤ)) : ∀ j, |S.coeff j| ≤ (B : ℤ) := by
  obtain ⟨j0, -, hmax⟩ := Finset.exists_max_image (Finset.range (S.natDegree + 1))
    (fun j => |S.coeff j|) ⟨0, by simp⟩
  have hall : ∀ j, |S.coeff j| ≤ |S.coeff j0| := by
    intro j
    by_cases hj : j ≤ S.natDegree
    · exact hmax j (Finset.mem_range.mpr (Nat.lt_succ_of_le hj))
    · rw [coeff_eq_zero_of_natDegree_lt (not_le.mp hj)]
      simp
  have hc : R.coeff (j0 + 1) = 9 * S.coeff j0 + (-8) * S.coeff (j0 + 1) := by
    rw [h]
    simp [pEF_P, add_mul, mul_assoc, coeff_X_mul]
  have h1 := abs_le.mp (hB (j0 + 1))
  have h2 := abs_le.mp (hall (j0 + 1))
  have h3 : |S.coeff j0| ≤ (B : ℤ) := by
    rcases abs_cases (S.coeff j0) with ⟨h4, _⟩ | ⟨h4, _⟩ <;> rw [h4] at h2 ⊢ <;> linarith
  exact fun j => (hall j).trans h3

theorem pEF_step {α ι : Type} [Fintype α] [Fintype ι] (A : Matrix α ι ℤ[X]) (L B : ℕ)
    (R : ι → ℤ[X]) (hR : R ≠ 0) (hA : A.mulVec R = 0) (hdeg : ∀ k, (R k).natDegree ≤ L)
    (hB : ∀ k j, |(R k).coeff j| ≤ (B : ℤ))
    (hz : (fun k => Polynomial.aeval (8 / 9 : ℚ) (R k)) = 0) :
    ∃ L' : ℕ, ∃ S : ι → ℤ[X], L = L' + 1 ∧ S ≠ 0 ∧ A.mulVec S = 0 ∧
      (∀ k, (S k).natDegree ≤ L') ∧ ∀ k j, |(S k).coeff j| ≤ (B : ℤ) := by
  have hd : ∀ k, pEF_P ∣ R k := fun k => pEF_dvd _ (congrFun hz k)
  choose S hS using hd
  have hSne : S ≠ 0 := by
    intro h
    apply hR
    funext k
    simp [hS k, h]
  have hAS : A.mulVec S = 0 := by
    funext i
    have h1 : (A.mulVec R) i = pEF_P * (A.mulVec S) i := by
      simp [Matrix.mulVec, dotProduct, hS, Finset.mul_sum, mul_left_comm]
    have := congrFun hA i
    rw [h1] at this
    exact (mul_eq_zero.mp this).resolve_left pEF_P_ne
  have hP1 : pEF_P.natDegree = 1 := by
    simp only [pEF_P]
    exact natDegree_linear (by norm_num)
  have hdS : ∀ k, S k ≠ 0 → (S k).natDegree + 1 ≤ L := by
    intro k hk
    have := hdeg k
    rw [hS k, natDegree_mul pEF_P_ne hk, hP1] at this
    omega
  obtain ⟨k0, hk0⟩ := Function.ne_iff.mp hSne
  have hL := hdS k0 hk0
  refine ⟨L - 1, S, by omega, hSne, hAS, fun k => ?_, fun k => ?_⟩
  · by_cases hk : S k = 0
    · simp [hk]
    · have := hdS k hk
      omega
  · exact pEF_coeff_bound (R k) (S k) B (hS k) (hB k)

theorem reduce_eval {α ι : Type} [Fintype α] [Fintype ι] (A : Matrix α ι ℤ[X]) (L B : ℕ)
    (R : ι → ℤ[X]) (hR : R ≠ 0) (hA : A.mulVec R = 0) (hdeg : ∀ k, (R k).natDegree ≤ L)
    (hB : ∀ k j, |(R k).coeff j| ≤ (B : ℤ)) :
    ∃ R' : ι → ℤ[X], R' ≠ 0 ∧ A.mulVec R' = 0 ∧ (∀ k, (R' k).natDegree ≤ L) ∧
      (∀ k j, |(R' k).coeff j| ≤ (B : ℤ)) ∧
      (fun k => Polynomial.aeval (8 / 9 : ℚ) (R' k)) ≠ 0 := by
  induction L generalizing R with
  | zero =>
    by_cases hz : (fun k => Polynomial.aeval (8 / 9 : ℚ) (R k)) = 0
    · obtain ⟨L', S, hL, -⟩ := pEF_step A 0 B R hR hA hdeg hB hz
      omega
    · exact ⟨R, hR, hA, hdeg, hB, hz⟩
  | succ L ih =>
    by_cases hz : (fun k => Polynomial.aeval (8 / 9 : ℚ) (R k)) = 0
    · obtain ⟨L', S, hL, hS, hAS, hdS, hBS⟩ := pEF_step A (L + 1) B R hR hA hdeg hB hz
      have hL' : L' = L := by omega
      subst hL'
      obtain ⟨R', h1, h2, h3, h4, h5⟩ := ih S hS hAS hdS hBS
      exact ⟨R', h1, h2, fun k => (h3 k).trans (Nat.le_succ _), h4, h5⟩
    · exact ⟨R, hR, hA, hdeg, hB, hz⟩

end PieceEF

section PieceG

theorem pG_exists_cols (n m : ℕ) (B : Matrix (Fin n) (Fin m) ℚ) (hB : B.rank = n) :
    ∃ g : Fin n → Fin m, Function.Injective g ∧ (B.submatrix id g).det ≠ 0 := by
  obtain ⟨κ, a, ha, hsp, hli⟩ := exists_linearIndependent' ℚ (fun k => B.col k)
  have : Finite κ := Finite.of_injective a ha
  have : Fintype κ := Fintype.ofFinite κ
  have hrank : Module.finrank ℚ (Submodule.span ℚ (Set.range (fun k => B.col k))) = n := by
    rw [← Matrix.rank_eq_finrank_span_cols]; exact hB
  have hcard : Fintype.card κ = n := by
    have := linearIndependent_iff_card_eq_finrank_span.mp hli
    rw [this, Set.finrank, hsp, hrank]
  let e : Fin n ≃ κ := (Fintype.equivFinOfCardEq hcard).symm
  refine ⟨a ∘ e, ha.comp e.injective, ?_⟩
  have hli2 : LinearIndependent ℚ (B.submatrix id (a ∘ e)).col := by
    have := hli.comp e e.injective
    convert this using 1
    funext j i
    rfl
  have := Matrix.linearIndependent_cols_iff_isUnit.mp hli2
  rw [Matrix.isUnit_iff_isUnit_det] at this
  exact this.ne_zero

theorem pG_C_diff (n M : ℕ) (hM : 2 * n ≤ M) (ε : ℕ → Bool) (C : ℕ → ℤ)
    (hC : IsCompatible n M ε C) (s d : ℕ) (hsd : s + d ≤ 3 * n) :
    0 ≤ C (M - 2 * n + s + d) - C (M - 2 * n + s) ∧
      C (M - 2 * n + s + d) - C (M - 2 * n + s) ≤ d := by
  induction d with
  | zero => simp
  | succ d ih =>
    obtain ⟨h1, h2⟩ := ih (by omega)
    have h3 := hC (M - 2 * n + s + d) (by omega) (by omega)
    have h4 : M - 2 * n + s + (d + 1) = M - 2 * n + s + d + 1 := by omega
    rw [h4, h3]
    cases ε (M - 2 * n + s + d) <;> simp <;> omega

/-- The shifted word `ε'`. -/
def pG_eps' (n M : ℕ) (ε : ℕ → Bool) : ℕ → Bool := fun j => ε (j + M - 8 * n)

theorem pG_pc_succ (e : ℕ → Bool) (j : ℕ) :
    Collatz.L4471.prefixCount e (j + 1) = Collatz.L4471.prefixCount e j + (e j).toNat :=
  Finset.sum_range_succ _ _

theorem pG_prefix (n M : ℕ) (hM : 2 * n ≤ M) (ε : ℕ → Bool) (C : ℕ → ℤ)
    (hC : IsCompatible n M ε C) (t : ℕ) (ht : t ≤ 3 * n) :
    (Collatz.L4471.prefixCount (pG_eps' n M ε) (6 * n + t) : ℤ) -
        Collatz.L4471.prefixCount (pG_eps' n M ε) (6 * n) =
      C (M - 2 * n + t) - C (M - 2 * n) := by
  induction t with
  | zero => simp
  | succ t ih =>
    have h1 := ih (by omega)
    have h3 := hC (M - 2 * n + t) (by omega) (by omega)
    have h4 : 6 * n + (t + 1) = 6 * n + t + 1 := by omega
    have h5 : M - 2 * n + (t + 1) = M - 2 * n + t + 1 := by omega
    rw [h4, h5, h3, pG_pc_succ]
    have h6 : pG_eps' n M ε (6 * n + t) = ε (M - 2 * n + t) := by
      simp only [pG_eps']; congr 1; omega
    rw [h6]
    push_cast
    linarith

theorem pG_tri_nat (j : ℕ) : 2 * (((j * (j - 1) / 2 : ℕ)) : ℤ) = (j : ℤ) * ((j : ℤ) - 1) := by
  obtain ⟨r, hr⟩ := Nat.even_mul_pred_self j
  have h2 : j * (j - 1) / 2 = r := by omega
  rw [h2]
  rcases j with _ | m
  · simp at hr ⊢; omega
  · simp only [Nat.add_sub_cancel] at hr
    push_cast
    have : ((m + 1 : ℕ) : ℤ) * (m : ℤ) = r + r := by exact_mod_cast hr
    push_cast at this
    linarith

theorem pG_tri_int (h : ℤ) : 2 * (h * (h - 1) / 2) = h * (h - 1) := by
  obtain ⟨r, hr⟩ := Int.even_mul_pred_self h
  rw [hr]; omega

/-- The row scalar exponent. -/
def pG_rhoExp (n M : ℕ) (ε : ℕ → Bool) (i : ℕ) : ℕ :=
  8 * n * (i + 1) + 8 * n * (8 * n - 1) / 2 +
    Collatz.L4471.prefixCount (pG_eps' n M ε) (8 * n)

theorem pG_u_nonneg (n M : ℕ) (hM : 2 * n ≤ M) (ε : ℕ → Bool) (C : ℕ → ℤ)
    (hC : IsCompatible n M ε C) (i k : ℕ) (hi : i < n) (hk : k ≤ 2 * n) :
    0 ≤ shiftExp M C ((i : ℤ) + 1 - (k : ℤ)) := by
  have hidx : ((M : ℤ) + ((i : ℤ) + 1 - k)).toNat = M - 2 * n + (i + 1 + 2 * n - k) := by omega
  have hCM : C M = C (M - 2 * n + 2 * n) := by congr 1; omega
  have hh := pG_tri_int ((i : ℤ) + 1 - (k : ℤ))
  have hn1 : 0 ≤ ((i : ℤ) + 1 - (k : ℤ)) * (((i : ℤ) + 1 - (k : ℤ)) - 1) := by
    rcases le_or_gt ((i : ℤ) + 1 - (k : ℤ)) 0 with h | h <;> nlinarith
  have hn2 : 0 ≤ ((i : ℤ) + 1 - (k : ℤ)) * (((i : ℤ) + 1 - (k : ℤ)) + 1) := by
    rcases le_or_gt ((i : ℤ) + 1 - (k : ℤ)) 0 with h | h <;> nlinarith
  unfold shiftExp
  rw [hidx, hCM]
  generalize ((i : ℤ) + 1 - (k : ℤ)) * (((i : ℤ) + 1 - (k : ℤ)) - 1) / 2 = Th at hh ⊢
  by_cases hc : 2 * n ≤ i + 1 + 2 * n - k
  · obtain ⟨h1, h2⟩ := pG_C_diff n M hM ε C hC (2 * n) (i + 1 + 2 * n - k - 2 * n) (by omega)
    have e : M - 2 * n + 2 * n + (i + 1 + 2 * n - k - 2 * n) = M - 2 * n + (i + 1 + 2 * n - k) := by
      omega
    rw [e] at h1 h2
    nlinarith
  · obtain ⟨h1, h2⟩ := pG_C_diff n M hM ε C hC (i + 1 + 2 * n - k) (2 * n - (i + 1 + 2 * n - k)) (by omega)
    have e : M - 2 * n + (i + 1 + 2 * n - k) + (2 * n - (i + 1 + 2 * n - k)) =
        M - 2 * n + 2 * n := by omega
    rw [e] at h1 h2
    have e2 : ((2 * n - (i + 1 + 2 * n - k) : ℕ) : ℤ) = (k : ℤ) - (i : ℤ) - 1 := by omega
    rw [e2] at h2
    nlinarith

theorem pG_exp_eq (n M : ℕ) (hM : 2 * n ≤ M) (ε : ℕ → Bool) (C : ℕ → ℤ)
    (hC : IsCompatible n M ε C) (i k : ℕ) (hi : i < n) (hk : k ≤ 2 * n) :
    k * (8 * n) + ((8 * n + 1 + i - k) * (8 * n + 1 + i - k - 1) / 2 +
        Collatz.L4471.prefixCount (pG_eps' n M ε) (8 * n + 1 + i - k)) =
      pG_rhoExp n M ε i + (shiftExp M C ((i : ℤ) + 1 - (k : ℤ))).toNat := by
  have hu := pG_u_nonneg n M hM ε C hC i k hi hk
  have hidx : ((M : ℤ) + ((i : ℤ) + 1 - k)).toNat = M - 2 * n + (i + 1 + 2 * n - k) := by omega
  have hCM : C M = C (M - 2 * n + 2 * n) := by congr 1; omega
  have hp1 := pG_prefix n M hM ε C hC (i + 1 + 2 * n - k) (by omega)
  have hp2 := pG_prefix n M hM ε C hC (2 * n) (by omega)
  have hj1 : 8 * n + 1 + i - k = 6 * n + (i + 1 + 2 * n - k) := by omega
  have hj2 : 8 * n = 6 * n + 2 * n := by omega
  have hTj := pG_tri_nat (8 * n + 1 + i - k)
  have hTx := pG_tri_nat (8 * n)
  have hTh := pG_tri_int ((i : ℤ) + 1 - (k : ℤ))
  have hjc : ((8 * n + 1 + i - k : ℕ) : ℤ) = 8 * (n : ℤ) + ((i : ℤ) + 1 - (k : ℤ)) := by omega
  rw [hjc] at hTj
  have hxc : ((8 * n : ℕ) : ℤ) = 8 * (n : ℤ) := by push_cast; ring
  rw [hxc] at hTx
  have hshift : (shiftExp M C ((i : ℤ) + 1 - (k : ℤ))).toNat = (shiftExp M C ((i : ℤ) + 1 - (k : ℤ)) : ℤ) :=
    by exact_mod_cast Int.toNat_of_nonneg hu
  have hsh : shiftExp M C ((i : ℤ) + 1 - (k : ℤ)) =
      ((i : ℤ) + 1 - (k : ℤ)) * (((i : ℤ) + 1 - (k : ℤ)) - 1) / 2 +
        C (M - 2 * n + (i + 1 + 2 * n - k)) - C (M - 2 * n + 2 * n) := by
    unfold shiftExp; rw [hidx, hCM]
  rw [← hj1] at hp1
  rw [← hj2] at hp2
  zify
  unfold pG_rhoExp
  push_cast
  rw [hshift, hsh]
  zify at hTj hTx
  generalize ((i : ℤ) + 1 - (k : ℤ)) * (((i : ℤ) + 1 - (k : ℤ)) - 1) / 2 = Th at hTh ⊢
  nlinarith

theorem pG_entry (n M : ℕ) (hM : 2 * n ≤ M) (ε : ℕ → Bool) (C : ℕ → ℤ)
    (hC : IsCompatible n M ε C) (i : Fin n) (k : Fin (2 * n + 1)) :
    Collatz.L4471.localMat (pG_eps' n M ε) n i k =
      Collatz.L4471.qBase ^ pG_rhoExp n M ε i *
        Polynomial.eval (8 / 9 : ℚ) (relMat ℚ n M C i k) := by
  have hk : (k : ℕ) ≤ 2 * n := by omega
  have hle : (k : ℕ) ≤ 8 * n + 1 + (i : ℕ) := by omega
  have h := pG_exp_eq n M hM ε C hC i k i.2 hk
  have hq : Collatz.L4471.qBase = 8 / 9 := rfl
  simp only [Collatz.L4471.localMat, Collatz.L4471.basisCoeff, relMat, Collatz.L4471.coeffA,
    hle, ite_true, eval_pow, eval_X]
  rw [← hq, ← pow_add, h, pow_add]

theorem exists_nonzero_minor (n M : ℕ) (hn : 1 ≤ n) (hM : 2 * n ≤ M) (ε : ℕ → Bool)
    (C : ℕ → ℤ) (hC : IsCompatible n M ε C) :
    ∃ g : Fin n → Fin (2 * n + 1), Function.Injective g ∧
      ((relMat ℚ n M C).submatrix id g).det ≠ 0 := by
  obtain ⟨g, hg, hdet⟩ := pG_exists_cols n (2 * n + 1) (Collatz.L4471.localMat (pG_eps' n M ε) n)
    (Collatz.L4471.localMat_rank _ n hn)
  refine ⟨g, hg, fun h0 => hdet ?_⟩
  have hsub : (Collatz.L4471.localMat (pG_eps' n M ε) n).submatrix id g =
      Matrix.diagonal (fun i : Fin n => Collatz.L4471.qBase ^ pG_rhoExp n M ε i) *
        ((Polynomial.evalRingHom (8 / 9 : ℚ)).mapMatrix ((relMat ℚ n M C).submatrix id g)) := by
    ext i k
    rw [Matrix.diagonal_mul]
    simp [pG_entry n M hM ε C hC]
  have hev := RingHom.map_det (Polynomial.evalRingHom (8 / 9 : ℚ)) ((relMat ℚ n M C).submatrix id g)
  rw [h0, map_zero] at hev
  rw [hsub, Matrix.det_mul, ← hev, mul_zero]

end PieceG


/-! ### Exponent bounds -/

section Final

open Polynomial

theorem fin_up (n M : ℕ) (ε : ℕ → Bool) (C : ℕ → ℤ) (hC : IsCompatible n M ε C) (hM : 2 * n ≤ M) :
    ∀ d : ℕ, d ≤ n → C (M + d) ≤ C M + d := by
  intro d
  induction d with
  | zero => intro _; simp
  | succ d ih =>
    intro hd
    have h1 := hC (M + d) (by omega) (by omega)
    have h2 := ih (by omega)
    have h3 : ((ε (M + d)).toNat : ℤ) ≤ 1 := by
      cases ε (M + d) <;> simp
    rw [← add_assoc, h1]
    push_cast
    omega

theorem fin_down (n M : ℕ) (ε : ℕ → Bool) (C : ℕ → ℤ) (hC : IsCompatible n M ε C)
    (hM : 2 * n ≤ M) : ∀ d : ℕ, d ≤ 2 * n → C (M - d) ≤ C M := by
  intro d
  induction d with
  | zero => intro _; simp
  | succ d ih =>
    intro hd
    have h1 := hC (M - (d + 1)) (by omega) (by omega)
    have h2 := ih (by omega)
    have h3 : (0 : ℤ) ≤ ((ε (M - (d + 1))).toNat : ℤ) := by positivity
    rw [show M - (d + 1) + 1 = M - d by omega] at h1
    omega

theorem exp_le (n M : ℕ) (ε : ℕ → Bool) (C : ℕ → ℤ) (hC : IsCompatible n M ε C)
    (hM : 2 * n ≤ M) (i : Fin n) (k : Fin (2 * n + 1)) :
    (((shiftExp M C ((i : ℤ) + 1 - (k : ℤ))).toNat : ℕ) : ℚ) ≤
      ((k : ℚ) * (k + 1)) / 2 - ((i : ℚ) + 1) * k + ((i : ℚ) + 1) * ((i : ℚ) + 2) / 2 := by
  have hi := i.2
  have hk := k.2
  set h : ℤ := (i : ℤ) + 1 - (k : ℤ) with hh
  have hev : 2 * (h * (h - 1) / 2) = h * (h - 1) :=
    Int.mul_ediv_cancel' (by
      have := Int.even_mul_pred_self h
      exact even_iff_two_dvd.mp this)
  have hc : C ((M : ℤ) + h).toNat - C M ≤ (i : ℤ) + 1 := by
    rcases le_or_gt 0 h with h0 | h0
    · have := fin_up n M ε C hC hM h.toNat (by omega)
      have e : ((M : ℤ) + h).toNat = M + h.toNat := by omega
      rw [e]; omega
    · have := fin_down n M ε C hC hM (-h).toNat (by omega)
      have e : ((M : ℤ) + h).toNat = M - (-h).toNat := by omega
      rw [e]; omega
  set c : ℤ := C ((M : ℤ) + h).toNat - C M with hcdef
  have hx : (shiftExp M C h : ℚ) = (h : ℚ) * (h - 1) / 2 + (c : ℚ) := by
    have h2 : ((2 * (h * (h - 1) / 2) : ℤ) : ℚ) = ((h * (h - 1) : ℤ) : ℚ) := by rw [hev]
    push_cast at h2
    have : (shiftExp M C h : ℚ) = ((h * (h - 1) / 2 : ℤ) : ℚ) + (c : ℚ) := by
      simp only [shiftExp, hcdef]; push_cast; ring
    rw [this]; linarith
  have hcq : (c : ℚ) ≤ (i : ℚ) + 1 := by exact_mod_cast hc
  have hhq : (h : ℚ) = (i : ℚ) + 1 - (k : ℚ) := by simp [hh]
  rw [hhq] at hx
  have hrhs : (0 : ℚ) ≤ ((k : ℚ) * (k + 1)) / 2 - ((i : ℚ) + 1) * k + ((i : ℚ) + 1) * ((i : ℚ) + 2) / 2 := by
    have : ((k : ℚ) * (k + 1)) / 2 - ((i : ℚ) + 1) * k + ((i : ℚ) + 1) * ((i : ℚ) + 2) / 2 =
      (((i : ℚ) + 1 - k) ^ 2 + ((i : ℚ) + 1) + k) / 2 := by ring
    rw [this]; positivity
  have hcast : (((shiftExp M C h).toNat : ℕ) : ℚ) = max (shiftExp M C h : ℚ) 0 := by
    have : (((shiftExp M C h).toNat : ℕ) : ℤ) = max (shiftExp M C h) 0 := Int.toNat_eq_max _
    have h2 : ((((shiftExp M C h).toNat : ℕ) : ℤ) : ℚ) = ((max (shiftExp M C h) 0 : ℤ) : ℚ) := by rw [this]
    push_cast at h2
    exact h2
  rw [hcast]
  refine max_le ?_ hrhs
  rw [hx]; nlinarith


theorem det_deg_le (n M : ℕ) (ε : ℕ → Bool) (C : ℕ → ℤ) (hC : IsCompatible n M ε C)
    (hM : 2 * n ≤ M) (g : Fin n → Fin (2 * n + 1)) (hg : Function.Injective g) :
    ((((relMat ℚ n M C).submatrix id g).det).natDegree : ℚ) ≤ Dn n := by
  set e : Fin n → Fin (2 * n + 1) → ℕ :=
    fun i k => (shiftExp M C ((i : ℤ) + 1 - (k : ℤ))).toNat with he
  have hnd : ∀ σ : Equiv.Perm (Fin n),
      (((Equiv.Perm.sign σ : ℤ) : ℚ[X]) * ∏ i, ((relMat ℚ n M C).submatrix id g) (σ i) i).natDegree
        ≤ ∑ j, e j (g (σ.symm j)) := by
    intro σ
    have hp : ∏ i, ((relMat ℚ n M C).submatrix id g) (σ i) i = X ^ (∑ i, e (σ i) (g i)) := by
      rw [← Finset.prod_pow_eq_pow_sum]
      rfl
    rw [hp]
    refine (natDegree_mul_le).trans ?_
    rw [natDegree_intCast, zero_add, natDegree_X_pow]
    apply le_of_eq
    rw [← Equiv.sum_comp σ (fun j => e j (g (σ.symm j)))]
    simp
  have hdet : ((relMat ℚ n M C).submatrix id g).det.natDegree ≤ ⌊Dn n⌋₊ := by
    rw [Matrix.det_apply']
    refine natDegree_sum_le_of_forall_le _ _ (fun σ _ => ?_)
    refine (hnd σ).trans ?_
    apply Nat.le_floor
    have h1 : (((∑ j, e j (g (σ.symm j)) : ℕ)) : ℚ) ≤
        ∑ j : Fin n, ((((g (σ.symm j) : ℕ) : ℚ) * ((g (σ.symm j) : ℕ) + 1)) / 2 -
          ((j : ℚ) + 1) * (g (σ.symm j) : ℕ) + ((j : ℚ) + 1) * ((j : ℚ) + 2) / 2) := by
      push_cast
      exact Finset.sum_le_sum (fun j _ => exp_le n M ε C hC hM j (g (σ.symm j)))
    refine h1.trans (minor_sum_le n (fun j => (g (σ.symm j) : ℕ)) ?_ ?_)
    · intro a b hab
      exact σ.symm.injective (hg (Fin.ext hab))
    · intro j; have := (g (σ.symm j)).2; omega
  have h0 : (0 : ℚ) ≤ Dn n := by
    have hs : (0 : ℚ) ≤ (Finset.range (n + 1)).sup' (Finset.nonempty_range_iff.mpr (Nat.succ_ne_zero n))
        (fun t : ℕ => (t : ℚ) * (3 * (n : ℚ) / 2 - t)) := by
      have := Finset.le_sup' (fun t : ℕ => (t : ℚ) * (3 * (n : ℚ) / 2 - t))
        (Finset.mem_range.mpr (Nat.succ_pos n) : 0 ∈ Finset.range (n + 1))
      exact le_trans (by simp) this
    unfold Dn
    positivity
  have := (Nat.floor_le h0)
  exact_mod_cast (Nat.cast_le.mpr hdet).trans this


theorem family_exists (n M : ℕ) (hn : 1 ≤ n) (ε : ℕ → Bool) (C : ℕ → ℤ)
    (hC : IsCompatible n M ε C) (hM : 2 * n ≤ M) :
    ∃ b : Fin (n + 1) → (Fin (2 * n + 1) → ℚ[X]),
      (∀ j, (relMat ℚ n M C).mulVec (b j) = 0) ∧ LinearIndependent ℚ[X] b ∧
        ((∑ j, vecDeg (b j) : ℕ) : ℚ) ≤ Dn n := by
  have hne := exists_nonzero_minor n M hn hM ε C hC
  have hD : ∀ g : Fin n → Fin (2 * n + 1), Function.Injective g →
      (((relMat ℚ n M C).submatrix id g).det).natDegree ≤ ⌊Dn n⌋₊ := fun g hg =>
    Nat.le_floor (det_deg_le n M ε C hC hM g hg)
  obtain ⟨g0, hg0, hg0'⟩ := hne
  have h0 : (0 : ℚ) ≤ Dn n :=
    (Nat.cast_nonneg _).trans (det_deg_le n M ε C hC hM g0 hg0)
  obtain ⟨U, J, hU, hJ, hker⟩ := exists_unimodular_kernel_columns n (relMat ℚ n M C) ⟨g0, hg0, hg0'⟩
  obtain ⟨b, hb, hli, hsum⟩ := reduced_family n ⌊Dn n⌋₊ (relMat ℚ n M C) hD ⟨g0, hg0, hg0'⟩ U J hU hJ hker
  exact ⟨b, hb, hli, (Nat.cast_le.mpr hsum).trans (Nat.floor_le h0)⟩

theorem kernel_dim_bound (n M : ℕ) (hn : 1 ≤ n) (ε : ℕ → Bool) (C : ℕ → ℤ)
    (hC : IsCompatible n M ε C) (hM : 2 * n ≤ M) : kernelDimBound n M C := by
  obtain ⟨b, hb, hli, hsum⟩ := family_exists n M hn ε C hC hM
  intro L
  refine ⟨kerSpaceGen_finite (relMat ℚ n M C) L, ?_⟩
  have h := kerSpaceGen_finrank_ge (relMat ℚ n M C) b hb hli L
  have h' : (((n + 1 : ℕ) : ℤ) * (L + 1) - ∑ j, (vecDeg (b j) : ℤ) : ℚ) ≤
      (Module.finrank ℚ (kerSpaceGen (relMat ℚ n M C) L) : ℚ) := by exact_mod_cast h
  push_cast at h' hsum
  show ((n : ℚ) + 1) * (L + 1) - Dn n ≤ (Module.finrank ℚ (kerSpaceGen (relMat ℚ n M C) L) : ℚ)
  linarith

theorem eval_rank_claim (n M : ℕ) (C : ℕ → ℤ) : evalRank n M C := by
  intro q L
  have := kerSpaceGen_eval_rank (relMat ℚ n M C) q L
  rw [kerPrev_eq_gen]
  exact this

theorem final_poly (n : ℕ) (hn : 1 ≤ n) : (0 : ℚ) < (n : ℚ) * (n - 4) * (n - 5) + 42 := by
    have hn' : (1 : ℚ) ≤ n := by exact_mod_cast hn
    rcases le_or_gt n 5 with h5 | h5
    · interval_cases n <;> norm_num
    · have : (6 : ℚ) ≤ n := by exact_mod_cast h5
      nlinarith [mul_pos (by linarith : (0 : ℚ) < n) (by linarith : (0 : ℚ) < n - 5),
        mul_pos (mul_pos (by linarith : (0 : ℚ) < n) (by linarith : (0 : ℚ) < n - 5))
          (by linarith : (0 : ℚ) < n - 4)]

theorem short_relation_claim (n M : ℕ) (hn : 1 ≤ n) (ε : ℕ → Bool) (C : ℕ → ℤ)
    (hC : IsCompatible n M ε C) (hM : 2 * n ≤ M) : shortRelation n M C := by
  set e : Fin n → Fin (2 * n + 1) → ℕ :=
    fun i k => (shiftExp M C ((i : ℤ) + 1 - (k : ℤ))).toNat with he
  have hdim := kernel_dim_bound n M hn ε C hC hM (n ^ 2)
  have hDn := Dn_le n
  set κ := Module.finrank ℚ (kerSpaceGen (monoMat ℚ e) (n ^ 2)) with hκ
  have hdim' : ((n : ℚ) + 1) * ((n ^ 2 : ℕ) + 1) - Dn n ≤ (κ : ℚ) := hdim.2
  push_cast at hdim'
  have hpoly := final_poly n hn
  have hN : (((2 * n + 1) * (n ^ 2 + 1) : ℕ) : ℚ) < 8 * κ := by
    push_cast
    nlinarith
  have hN' : (2 * n + 1) * (n ^ 2 + 1) < 8 * κ := by exact_mod_cast hN
  have hκ1 : 1 ≤ κ := by
    have : 1 ≤ (2 * n + 1) * (n ^ 2 + 1) := Nat.one_le_iff_ne_zero.mpr (by positivity)
    omega
  have hnum : (2 * n + 1) ^ ((2 * n + 1) * (n ^ 2 + 1) - κ) <
      ((2 * n + 1) ^ 7 + 1) ^ κ := by
    calc (2 * n + 1) ^ ((2 * n + 1) * (n ^ 2 + 1) - κ) ≤ (2 * n + 1) ^ (7 * κ) :=
          Nat.pow_le_pow_right (by omega) (by omega)
      _ = ((2 * n + 1) ^ 7) ^ κ := by rw [← pow_mul]
      _ < ((2 * n + 1) ^ 7 + 1) ^ κ := Nat.pow_lt_pow_left (by omega) (by omega)
  obtain ⟨R, hR0, hRA, hRdeg, hRB⟩ := exists_small_kernel n e (n ^ 2) ((2 * n + 1) ^ 7) hnum
  obtain ⟨R', h0, hA, hdeg, hB, hev⟩ := reduce_eval (monoMat ℤ e) (n ^ 2) ((2 * n + 1) ^ 7) R hR0 hRA hRdeg hRB
  exact ⟨R', h0, hA, hdeg, hB, hev⟩

end Final

theorem claim : statement := by
  intro n M hn hM ε C hC
  exact ⟨short_relation_claim n M hn ε C hC hM, kernel_dim_bound n M hn ε C hC hM,
    eval_rank_claim n M C⟩

end Collatz.L4476
