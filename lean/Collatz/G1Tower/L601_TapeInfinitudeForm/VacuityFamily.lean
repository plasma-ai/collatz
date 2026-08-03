/-
Collatz/G1Tower/L601_TapeInfinitudeForm/VacuityFamily.lean -- a
self-contained, continuum-parametrized family witnessing that the pd-free
vacuity convention in L601 is materially inhabited inside DIV*.

This module is a fidelity witness only.  It is imported by Fidelity.lean and
is not on the Statement/Proof critical path.
-/
import Collatz.G1Tower.L601_TapeInfinitudeForm.Proof
import Mathlib.Data.Nat.Find

open Filter Topology

namespace Collatz.L601

/-! ## The encoded sparse-zero family -/

/-- Exponentially separated anchor sites, all divisible by 17. -/
def vacuityAnchor : ℕ → ℕ
  | 0 => 68
  | m + 1 => 4 * vacuityAnchor m

@[simp] lemma vacuityAnchor_zero : vacuityAnchor 0 = 68 := rfl
@[simp] lemma vacuityAnchor_succ (m : ℕ) :
    vacuityAnchor (m + 1) = 4 * vacuityAnchor m := rfl

lemma vacuityAnchor_pos (m : ℕ) : 0 < vacuityAnchor m := by
  induction m with
  | zero => norm_num
  | succ m ih => simp only [vacuityAnchor_succ]; omega

lemma vacuityAnchor_index_le (m : ℕ) : m ≤ vacuityAnchor m := by
  induction m with
  | zero => norm_num
  | succ m ih =>
      rw [vacuityAnchor_succ]
      have hp := vacuityAnchor_pos m
      omega

lemma vacuityAnchor_gap (m : ℕ) :
    vacuityAnchor m + 2 < vacuityAnchor (m + 1) := by
  rw [vacuityAnchor_succ]
  have hp := vacuityAnchor_pos m
  omega

lemma vacuityAnchor_strictMono : StrictMono vacuityAnchor :=
  strictMono_nat_of_lt_succ fun m =>
    (show vacuityAnchor m < vacuityAnchor m + 2 by omega).trans (vacuityAnchor_gap m)

lemma vacuityAnchor_ge_sixty_eight (m : ℕ) : 68 ≤ vacuityAnchor m := by
  induction m with
  | zero => rfl
  | succ m ih => rw [vacuityAnchor_succ]; omega

lemma vacuityAnchor_mod_seventeen (m : ℕ) : vacuityAnchor m % 17 = 0 := by
  induction m with
  | zero => norm_num
  | succ m ih => simp [vacuityAnchor_succ, Nat.mul_mod, ih]

/-- The parameter bit chooses one of the adjacent sites `A_m,A_m+1` as
the unique zero in the m-th anchor interval. -/
def vacuityZero (b : Word) (m : ℕ) : ℕ := vacuityAnchor m + bit b m

lemma vacuityZero_lower (b : Word) (m : ℕ) :
    vacuityAnchor m ≤ vacuityZero b m := by
  simp [vacuityZero]

lemma vacuityZero_upper (b : Word) (m : ℕ) :
    vacuityZero b m ≤ vacuityAnchor m + 1 := by
  simp only [vacuityZero]
  have hb := bit_le_one b m
  omega

lemma vacuityZero_strictMono (b : Word) : StrictMono (vacuityZero b) := by
  apply strictMono_nat_of_lt_succ
  intro m
  have hg := vacuityAnchor_gap m
  have hlo := vacuityZero_lower b (m + 1)
  have hup := vacuityZero_upper b m
  omega

lemma vacuityZero_mod_seventeen (b : Word) (m : ℕ) :
    vacuityZero b m % 17 = bit b m := by
  rw [vacuityZero, Nat.add_mod, vacuityAnchor_mod_seventeen]
  have hb := bit_le_one b m
  simp [Nat.mod_eq_of_lt (show bit b m < 17 by omega)]

lemma vacuityZero_index_eq {b c : Word} {m n : ℕ}
    (h : vacuityZero b m = vacuityZero c n) : m = n := by
  by_contra hne
  rcases lt_or_gt_of_ne hne with hmn | hnm
  · have hmono := vacuityAnchor_strictMono hmn
    have hstep : vacuityAnchor m + 1 < vacuityAnchor n := by
      have hs : m + 1 ≤ n := hmn
      have hg := vacuityAnchor_gap m
      have hm := vacuityAnchor_strictMono.monotone hs
      omega
    have := (vacuityZero_upper b m).trans_lt
      (hstep.trans_le (vacuityZero_lower c n))
    omega
  · have hstep : vacuityAnchor n + 1 < vacuityAnchor m := by
      have hs : n + 1 ≤ m := hnm
      have hg := vacuityAnchor_gap n
      have hm := vacuityAnchor_strictMono.monotone hs
      omega
    have := (vacuityZero_upper c n).trans_lt
      (hstep.trans_le (vacuityZero_lower b m))
    omega

lemma vacuityZero_eq_iff {b c : Word} {m n : ℕ} :
    vacuityZero b m = vacuityZero c n ↔ m = n ∧ b m = c n := by
  constructor
  · intro h
    have hmn := vacuityZero_index_eq h
    subst n
    constructor
    · rfl
    · simp only [vacuityZero] at h
      cases hb : b m <;> cases hc : c m <;> simp [bit, hb, hc] at h ⊢
  · rintro ⟨rfl, h⟩
    simp only [vacuityZero]
    congr 1
    unfold bit
    rw [h]

/-- `vacuityWord b` is one everywhere except at the selected zero site in
each anchor interval.  The full Boolean stream `b` is recoverable from those
choices. -/
noncomputable def vacuityWord (b : Word) : Word := by
  classical
  exact fun k => if ∃ m : ℕ, k = vacuityZero b m then false else true

lemma vacuityWord_false_iff (b : Word) (k : ℕ) :
    vacuityWord b k = false ↔ ∃ m : ℕ, k = vacuityZero b m := by
  classical
  simp [vacuityWord]

@[simp] lemma vacuityWord_at_zero (b : Word) (m : ℕ) :
    vacuityWord b (vacuityZero b m) = false := by
  exact (vacuityWord_false_iff b _).2 ⟨m, rfl⟩

lemma bit_eq_zero_iff_false (w : Word) (k : ℕ) : bit w k = 0 ↔ w k = false := by
  cases h : w k <;> simp [bit, h]

/-- Different parameters give different words; this is the formal continuum
pin (an injection from Cantor space into the witness stratum). -/
theorem vacuityWord_injective : Function.Injective vacuityWord := by
  intro b c hbc
  funext m
  by_contra hbit
  have hw : vacuityWord c (vacuityZero b m) = false := by
    rw [← hbc]
    exact vacuityWord_at_zero b m
  obtain ⟨n, hn⟩ := (vacuityWord_false_iff c _).1 hw
  have hz : vacuityZero b m = vacuityZero c n := hn
  have heq := (vacuityZero_eq_iff.mp hz).2
  exact hbit (heq.trans (congrArg c (vacuityZero_index_eq hz).symm))

/-! ## Exact next-zero depths and pd-freeness -/

lemma runDepth_le_of_bit_zero (w : Word) (k r : ℕ)
    (hr : bit w (k + r) = 0) : runDepth w k ≤ (r : WithTop ℕ) := by
  classical
  rw [runDepth, dif_pos ⟨r, hr⟩]
  norm_cast
  exact Nat.find_min' _ hr

lemma runDepth_eq_of_first_bit_zero (w : Word) (k r : ℕ)
    (hr : bit w (k + r) = 0)
    (hfirst : ∀ s < r, bit w (k + s) ≠ 0) :
    runDepth w k = (r : WithTop ℕ) := by
  classical
  rw [runDepth, dif_pos ⟨r, hr⟩]
  norm_cast
  exact (Nat.find_eq_iff ⟨r, hr⟩).2 ⟨hr, hfirst⟩

lemma vacuityWord_next_anchor_depth (b : Word) (p : ℕ) :
    runDepth (vacuityWord b) (vacuityAnchor p + 2) =
      (vacuityZero b (p + 1) - (vacuityAnchor p + 2) : ℕ) := by
  let q := vacuityAnchor p + 2
  let z := vacuityZero b (p + 1)
  have hqz : q ≤ z := by
    dsimp [q, z]
    exact (vacuityAnchor_gap p).le.trans (vacuityZero_lower b (p + 1))
  have hsum : q + (z - q) = z := Nat.add_sub_of_le hqz
  apply runDepth_eq_of_first_bit_zero
  · rw [hsum, bit_eq_zero_iff_false]
    exact vacuityWord_at_zero b (p + 1)
  · intro s hs hzero
    rw [bit_eq_zero_iff_false] at hzero
    obtain ⟨n, hn⟩ := (vacuityWord_false_iff b _).1 hzero
    have hqsn : q + s = vacuityZero b n := hn
    have hp_lt_n : p < n := by
      by_contra hnot
      have hnp : n ≤ p := Nat.le_of_not_gt hnot
      have hzle := (vacuityZero_strictMono b).monotone hnp
      have hzpq : vacuityZero b p < q := by
        exact (vacuityZero_upper b p).trans_lt (by dsimp [q]; omega)
      omega
    have hznext_le : z ≤ vacuityZero b n := by
      dsimp [z]
      exact (vacuityZero_strictMono b).monotone (Nat.succ_le_iff.mpr hp_lt_n)
    have hltz : q + s < z := by omega
    omega

/-- Every position of every encoded word fails the pd inequality. -/
theorem vacuityWord_not_wordIsPd (b : Word) (p : ℕ) :
    ¬ WordIsPd (vacuityWord b) p := by
  intro hpd
  let z₀ := vacuityZero b p
  let r₀ := z₀ - p
  let q := vacuityAnchor p + 2
  let j := q - p
  let z₁ := vacuityZero b (p + 1)
  let r₁ := z₁ - q
  have hpz₀ : p ≤ z₀ := by
    exact (vacuityAnchor_index_le p).trans (vacuityZero_lower b p)
  have hpq : p ≤ q := by
    dsimp [q]
    exact (vacuityAnchor_index_le p).trans (by omega)
  have hqz₁ : q ≤ z₁ := by
    dsimp [q, z₁]
    exact (vacuityAnchor_gap p).le.trans (vacuityZero_lower b (p + 1))
  have hpadd : p + r₀ = z₀ := by dsimp [r₀]; omega
  have hpj : p + j = q := by dsimp [j]; omega
  have hbit₀ : bit (vacuityWord b) (p + r₀) = 0 := by
    rw [hpadd, bit_eq_zero_iff_false]
    exact vacuityWord_at_zero b p
  have hd₀ : runDepth (vacuityWord b) p ≤ (r₀ : WithTop ℕ) :=
    runDepth_le_of_bit_zero _ _ _ hbit₀
  have hd₁ : runDepth (vacuityWord b) (p + j) = (r₁ : WithTop ℕ) := by
    rw [hpj]
    exact vacuityWord_next_anchor_depth b p
  have harith : 3 * r₀ + 2 * j < 3 * r₁ := by
    have hz₀up := vacuityZero_upper b p
    have hz₁lo := vacuityZero_lower b (p + 1)
    have ha68 := vacuityAnchor_ge_sixty_eight p
    have hstep := vacuityAnchor_succ p
    have hqr₁ : q + r₁ = z₁ := by dsimp [r₁]; omega
    omega
  have hmain := hpd j
  rw [hd₁] at hmain
  have hupper :
      (3 : WithTop ℕ) * runDepth (vacuityWord b) p + (2 * j : ℕ) ≤
        (3 : WithTop ℕ) * (r₀ : ℕ) + (2 * j : ℕ) :=
    add_le_add (mul_le_mul_right hd₀ (3 : WithTop ℕ)) (le_refl _)
  have hbad := hmain.trans hupper
  have hstrict :
      (3 : WithTop ℕ) * (r₀ : ℕ) + (2 * j : ℕ) <
        (3 : WithTop ℕ) * (r₁ : ℕ) := by
    exact_mod_cast harith
  exact (not_le_of_gt hstrict) hbad

/-- The literal implication-form H1 predicate is therefore vacuous on every
member, with the uniform threshold `K₀=0`. -/
theorem vacuityWord_wordH1 (b : Word) : WordH1 (vacuityWord b) := by
  intro V
  refine ⟨0, ?_⟩
  intro k _ hpd
  exact absurd hpd (vacuityWord_not_wordIsPd b k)

/-! ## DIV*: a uniform 15/17 density floor -/

/-- A periodic comparison word that is one in residues 2 through 16.  Every
zero of `vacuityWord b` lies in residue 0 or 1, so this word is a pointwise
lower bound for the encoded family. -/
def vacuityBaseline : Word := fun k => decide (2 ≤ k % 17)

lemma vacuityBaseline_shift (q i : ℕ) :
    bit vacuityBaseline (17 * q + i) = bit vacuityBaseline i := by
  simp [vacuityBaseline, bit, Nat.add_mod]

lemma vacuityBaseline_block_sum (q : ℕ) :
    ∑ i ∈ Finset.range 17, bit vacuityBaseline (17 * q + i) = 15 := by
  simp_rw [vacuityBaseline_shift]
  exact (by decide)

lemma ones_vacuityBaseline_blocks (q : ℕ) :
    ones vacuityBaseline (17 * q) = 15 * q := by
  induction q with
  | zero => simp [ones]
  | succ q ih =>
      rw [show 17 * (q + 1) = 17 * q + 17 by omega, ones,
        Finset.sum_range_add]
      change ones vacuityBaseline (17 * q) +
          ∑ i ∈ Finset.range 17, bit vacuityBaseline (17 * q + i) = 15 * (q + 1)
      rw [ih, vacuityBaseline_block_sum]
      omega

lemma ones_mono {w : Word} {M N : ℕ} (hMN : M ≤ N) : ones w M ≤ ones w N := by
  rw [ones, ones]
  exact Finset.sum_le_sum_of_subset_of_nonneg (Finset.range_mono hMN)
    (fun _ _ _ => Nat.zero_le _)

lemma vacuityBaseline_bit_le (b : Word) (k : ℕ) :
    bit vacuityBaseline k ≤ bit (vacuityWord b) k := by
  cases hw : vacuityWord b k with
  | false =>
      obtain ⟨m, rfl⟩ := (vacuityWord_false_iff b k).1 hw
      have hmod := vacuityZero_mod_seventeen b m
      cases hb : b m <;>
        simp [vacuityBaseline, bit, hw, hmod, hb]
  | true =>
      simpa [bit, hw] using bit_le_one vacuityBaseline k

lemma ones_vacuityWord_lower (b : Word) (N : ℕ) :
    15 * (N / 17) ≤ ones (vacuityWord b) N := by
  let q := N / 17
  have hqN : 17 * q ≤ N := by
    dsimp [q]
    have h := Nat.div_mul_le_self N 17
    omega
  calc
    15 * q = ones vacuityBaseline (17 * q) := (ones_vacuityBaseline_blocks q).symm
    _ ≤ ones (vacuityWord b) (17 * q) := by
      rw [ones, ones]
      exact Finset.sum_le_sum fun i _ => vacuityBaseline_bit_le b i
    _ ≤ ones (vacuityWord b) N := ones_mono hqN

/-- Explicit uniform lower comparison for `pValue`. -/
def vacuityGrowth (N : ℕ) : ℚ :=
  (((3 : ℚ) ^ 15) / ((2 : ℚ) ^ 17)) ^ (N / 17) / ((2 : ℚ) ^ 16)

lemma tendsto_vacuityGrowth : Tendsto vacuityGrowth atTop atTop := by
  have hbase : (1 : ℚ) < (3 : ℚ) ^ 15 / (2 : ℚ) ^ 17 := by norm_num
  have hp := (tendsto_pow_atTop_atTop_of_one_lt hbase).comp
    (Nat.tendsto_div_const_atTop (by norm_num : (17 : ℕ) ≠ 0))
  have hc : (0 : ℚ) < ((2 : ℚ) ^ 16)⁻¹ := by positivity
  change Tendsto
    (fun N => (((3 : ℚ) ^ 15) / ((2 : ℚ) ^ 17)) ^ (N / 17) / ((2 : ℚ) ^ 16))
    atTop atTop
  simpa only [div_eq_mul_inv, Function.comp_apply] using hp.atTop_mul_const hc

lemma vacuityGrowth_eq (N : ℕ) :
    vacuityGrowth N =
      (3 : ℚ) ^ (15 * (N / 17)) / (2 : ℚ) ^ (17 * (N / 17) + 16) := by
  simp [vacuityGrowth, div_pow, div_div, ← pow_mul, ← pow_add]

lemma vacuityGrowth_le_pValue (b : Word) (N : ℕ) :
    vacuityGrowth N ≤ pValue (vacuityWord b) N := by
  let q := N / 17
  have hones := ones_vacuityWord_lower b N
  have hN : N ≤ 17 * q + 16 := by
    have hmod := Nat.mod_lt N (by norm_num : 0 < 17)
    have hdecomp := Nat.mod_add_div N 17
    dsimp [q]
    omega
  have hnum : (3 : ℚ) ^ (15 * q) ≤ (3 : ℚ) ^ ones (vacuityWord b) N :=
    pow_le_pow_right₀ (by norm_num) hones
  have hden : (2 : ℚ) ^ N ≤ (2 : ℚ) ^ (17 * q + 16) :=
    pow_le_pow_right₀ (by norm_num) hN
  rw [vacuityGrowth_eq, pValue]
  push_cast
  exact div_le_div₀ (by positivity) hnum (by positivity) hden

lemma pValue_le_divScale (w : Word) (N : ℕ) : pValue w N ≤ divScale w N := by
  rw [pValue, divScale]
  apply div_le_div_of_nonneg_right
  · exact_mod_cast Nat.le_add_right (3 ^ ones w N) (carry w N)
  · positivity

/-- Every encoded word lies in DIV*.  The comparison factor per complete
17-cell is `3^15/2^17 > 1`; no finite experiment is used. -/
theorem vacuityWord_divStar (b : Word) : DivStar (vacuityWord b) := by
  apply Filter.tendsto_atTop_mono (g := divScale (vacuityWord b)) _ tendsto_vacuityGrowth
  intro N
  exact (vacuityGrowth_le_pValue b N).trans (pValue_le_divScale _ _)

/-- Strong materiality package: Cantor space injects into words satisfying
pd-freeness, literal H1, and DIV*. -/
theorem vacuityWord_materiality :
    Function.Injective vacuityWord ∧
      (∀ b k, ¬ WordIsPd (vacuityWord b) k) ∧
      (∀ b, WordH1 (vacuityWord b) ∧ DivStar (vacuityWord b)) := by
  exact ⟨vacuityWord_injective, vacuityWord_not_wordIsPd,
    fun b => ⟨vacuityWord_wordH1 b, vacuityWord_divStar b⟩⟩

end Collatz.L601
