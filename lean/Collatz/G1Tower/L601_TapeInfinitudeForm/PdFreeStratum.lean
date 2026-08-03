import Collatz.G1Tower.L601_TapeInfinitudeForm.Statement

open Filter Topology
open scoped BigOperators

namespace Collatz.L601

/-- The run length in block `m` of the pd-free family. -/
def wBRun (b : ℕ → Bool) (m : ℕ) : ℕ := 16 * 4 ^ m + if b m then 1 else 0

/-- The position at which block `m` starts. -/
def wBStart (b : ℕ → Bool) (m : ℕ) : ℕ :=
  ∑ i ∈ Finset.range m, (wBRun b i + 1)

/-- The unique zero terminating block `m`. -/
def wBZero (b : ℕ → Bool) (m : ℕ) : ℕ := wBStart b m + wBRun b m

/-- `w_b = 1^(L_0) 0 1^(L_1) 0 ...`, where `L_m = 16*4^m+b_m`. -/
noncomputable def wB (b : ℕ → Bool) : Word := by
  classical
  exact fun k => decide (¬ ∃ m, wBZero b m = k)

lemma wBRun_lower (b : ℕ → Bool) (m : ℕ) : 16 * 4 ^ m ≤ wBRun b m := by
  simp only [wBRun]
  split <;> omega

lemma wBRun_upper (b : ℕ → Bool) (m : ℕ) : wBRun b m ≤ 16 * 4 ^ m + 1 := by
  simp only [wBRun]
  split <;> omega

@[simp] lemma wBStart_zero (b : ℕ → Bool) : wBStart b 0 = 0 := by simp [wBStart]

lemma wBStart_succ (b : ℕ → Bool) (m : ℕ) :
    wBStart b (m + 1) = wBStart b m + wBRun b m + 1 := by
  simp only [wBStart, Finset.sum_range_succ]
  omega

lemma wBStart_succ_eq (b : ℕ → Bool) (m : ℕ) :
    wBStart b (m + 1) = wBZero b m + 1 := by
  rw [wBStart_succ]
  simp [wBZero]

lemma wBZero_succ (b : ℕ → Bool) (m : ℕ) :
    wBZero b (m + 1) = wBZero b m + 1 + wBRun b (m + 1) := by
  rw [wBZero, wBStart_succ_eq]

lemma wBZero_strictMono (b : ℕ → Bool) : StrictMono (wBZero b) := by
  apply strictMono_nat_of_lt_succ
  intro m
  rw [wBZero_succ]
  have h := wBRun_lower b (m + 1)
  omega

lemma wBStart_ge_index (b : ℕ → Bool) (m : ℕ) : m ≤ wBStart b m := by
  induction m with
  | zero => simp
  | succ m ih =>
      rw [wBStart_succ]
      omega

lemma exists_wBZero_ge (b : ℕ → Bool) (k : ℕ) : ∃ m, k ≤ wBZero b m := by
  refine ⟨k, ?_⟩
  exact le_trans (wBStart_ge_index b k) (Nat.le_add_right _ _)

/-- The first block whose terminating zero is not before `k`. -/
def wBBlock (b : ℕ → Bool) (k : ℕ) : ℕ := Nat.find (exists_wBZero_ge b k)

lemma wBBlock_spec (b : ℕ → Bool) (k : ℕ) :
    k ≤ wBZero b (wBBlock b k) := Nat.find_spec (exists_wBZero_ge b k)

lemma wBBlock_start_le (b : ℕ → Bool) (k : ℕ) :
    wBStart b (wBBlock b k) ≤ k := by
  by_cases hzero : wBBlock b k = 0
  · simp [hzero]
  · obtain ⟨m, hm⟩ := Nat.exists_eq_succ_of_ne_zero hzero
    rw [hm, Nat.succ_eq_add_one, wBStart_succ_eq]
    have hm_lt : m < wBBlock b k := by omega
    have hmin := Nat.find_min (exists_wBZero_ge b k) hm_lt
    omega

@[simp] lemma wB_at_zero (b : ℕ → Bool) (m : ℕ) : wB b (wBZero b m) = false := by
  simp [wB]

lemma wB_true_of_between (b : ℕ → Bool) (m t : ℕ) (ht : t < wBRun b m) :
    wB b (wBStart b m + t) = true := by
  classical
  change decide (¬ ∃ n, wBZero b n = wBStart b m + t) = true
  rw [decide_eq_true_iff]
  rintro ⟨n, hn⟩
  by_cases hnm : n < m
  · have hm0 : m ≠ 0 := by omega
    obtain ⟨p, rfl⟩ := Nat.exists_eq_succ_of_ne_zero hm0
    have hnp : n ≤ p := by omega
    have hzle := (wBZero_strictMono b).monotone hnp
    have hs := wBStart_succ_eq b p
    simp only [Nat.succ_eq_add_one] at *
    omega
  · have hmn : m ≤ n := Nat.le_of_not_gt hnm
    have hmono := (wBZero_strictMono b).monotone hmn
    have hz : wBZero b m = wBStart b m + wBRun b m := rfl
    omega

lemma bit_wB_at_zero (b : ℕ → Bool) (m : ℕ) : bit (wB b) (wBZero b m) = 0 := by
  simp [bit]

lemma bit_wB_true_of_between (b : ℕ → Bool) (m t : ℕ) (ht : t < wBRun b m) :
    bit (wB b) (wBStart b m + t) = 1 := by
  rw [bit, wB_true_of_between b m t ht]
  rfl

lemma runDepth_eq_of_segment (w : Word) (k L : ℕ)
    (hzero : bit w (k + L) = 0)
    (hone : ∀ r, r < L → bit w (k + r) = 1) :
    runDepth w k = (L : WithTop ℕ) := by
  classical
  let hex : ∃ r : ℕ, bit w (k + r) = 0 := ⟨L, hzero⟩
  rw [runDepth, dif_pos hex]
  norm_cast
  apply Nat.le_antisymm
  · exact Nat.find_min' hex hzero
  · by_contra hnot
    have hlt : Nat.find hex < L := Nat.lt_of_not_ge hnot
    have hone' := hone (Nat.find hex) hlt
    exact Nat.one_ne_zero (hone'.symm.trans (Nat.find_spec hex))

lemma runDepth_wB_start (b : ℕ → Bool) (m : ℕ) :
    runDepth (wB b) (wBStart b m) = (wBRun b m : WithTop ℕ) := by
  apply runDepth_eq_of_segment
  · simpa [wBZero] using bit_wB_at_zero b m
  · intro r hr
    exact bit_wB_true_of_between b m r hr

lemma runDepth_wB_le_current (b : ℕ → Bool) (k : ℕ) :
    runDepth (wB b) k ≤ (wBRun b (wBBlock b k) : WithTop ℕ) := by
  classical
  let r := wBZero b (wBBlock b k) - k
  have hkr : k + r = wBZero b (wBBlock b k) := by
    dsimp [r]
    have hk := wBBlock_spec b k
    omega
  have hzero : bit (wB b) (k + r) = 0 := by rw [hkr]; apply bit_wB_at_zero
  have hex : ∃ s : ℕ, bit (wB b) (k + s) = 0 := ⟨r, hzero⟩
  rw [runDepth, dif_pos hex]
  norm_cast
  calc
    Nat.find hex ≤ r := Nat.find_min' hex hzero
    _ ≤ wBRun b (wBBlock b k) := by
      dsimp [r]
      have hs := wBBlock_start_le b k
      simp only [wBZero]
      omega


lemma wB_not_pd (b : ℕ → Bool) (k : ℕ) : ¬ WordIsPd (wB b) k := by
  intro hpd
  let m := wBBlock b k
  let j := wBStart b (m + 1) - k
  have hkzero : k ≤ wBZero b m := wBBlock_spec b k
  have hkstart : wBStart b m ≤ k := wBBlock_start_le b k
  have hstartnext : wBStart b (m + 1) = wBZero b m + 1 := wBStart_succ_eq b m
  have hkj : k + j = wBStart b (m + 1) := by
    dsimp [j]
    omega
  have hj : j ≤ wBRun b m + 1 := by
    dsimp [j]
    rw [wBStart_succ]
    omega
  have hdnext : runDepth (wB b) (k + j) = (wBRun b (m + 1) : WithTop ℕ) := by
    rw [hkj]
    apply runDepth_wB_start
  have hdcur := runDepth_wB_le_current b k
  change runDepth (wB b) k ≤ (wBRun b m : WithTop ℕ) at hdcur
  have hLm := wBRun_upper b m
  have hLnext0 := wBRun_lower b (m + 1)
  have hLnext : 64 * 4 ^ m ≤ wBRun b (m + 1) := by
    rw [pow_succ] at hLnext0
    omega
  have hpdj := hpd j
  have hchain : (192 * 4 ^ m : WithTop ℕ) ≤ (80 * 4 ^ m + 7 : WithTop ℕ) := by
    calc
      (192 * 4 ^ m : WithTop ℕ) ≤
          (3 : WithTop ℕ) * (wBRun b (m + 1) : WithTop ℕ) := by
            norm_cast
            omega
      _ = (3 : WithTop ℕ) * runDepth (wB b) (k + j) := by rw [hdnext]
      _ ≤ (3 : WithTop ℕ) * runDepth (wB b) k + (2 * j : ℕ) := hpdj
      _ ≤ (3 : WithTop ℕ) * (wBRun b m : WithTop ℕ) + (2 * j : ℕ) := by
            exact add_le_add (mul_le_mul_right hdcur 3) (le_refl _)
      _ ≤ (80 * 4 ^ m + 7 : WithTop ℕ) := by
            norm_cast
            omega
  norm_cast at hchain
  have hp : 1 ≤ 4 ^ m := one_le_pow₀ (by omega)
  omega

lemma wB_wordH1 (b : ℕ → Bool) : WordH1 (wB b) := by
  intro V
  refine ⟨0, ?_⟩
  intro k _ hpd
  exact absurd hpd (wB_not_pd b k)


lemma wBStart_congr_before {b c : ℕ → Bool} {m : ℕ}
    (h : ∀ i, i < m → b i = c i) : wBStart b m = wBStart c m := by
  unfold wBStart
  apply Finset.sum_congr rfl
  intro i hi
  have hic := h i (Finset.mem_range.mp hi)
  simp [wBRun, hic]

lemma wB_injective : Function.Injective wB := by
  intro b c hbc
  funext m
  induction m using Nat.strong_induction_on with
  | h m ih =>
      have hstart : wBStart b m = wBStart c m :=
        wBStart_congr_before (fun i hi => ih i hi)
      cases hb : b m <;> cases hc : c m
      · rfl
      · have hzero_b : wBZero b m = wBStart b m + 16 * 4 ^ m := by
          simp [wBZero, wBRun, hb]
        have hrun_c : 16 * 4 ^ m < wBRun c m := by simp [wBRun, hc]
        have hbval : wB b (wBStart b m + 16 * 4 ^ m) = false := by
          rw [← hzero_b]
          exact wB_at_zero b m
        have hcval : wB c (wBStart b m + 16 * 4 ^ m) = true := by
          rw [hstart]
          exact wB_true_of_between c m _ hrun_c
        have := congrFun hbc (wBStart b m + 16 * 4 ^ m)
        rw [hbval, hcval] at this
        contradiction
      · have hzero_c : wBZero c m = wBStart c m + 16 * 4 ^ m := by
          simp [wBZero, wBRun, hc]
        have hrun_b : 16 * 4 ^ m < wBRun b m := by simp [wBRun, hb]
        have hcval : wB c (wBStart b m + 16 * 4 ^ m) = false := by
          rw [hstart, ← hzero_c]
          exact wB_at_zero c m
        have hbval : wB b (wBStart b m + 16 * 4 ^ m) = true :=
          wB_true_of_between b m _ hrun_b
        have := congrFun hbc (wBStart b m + 16 * 4 ^ m)
        rw [hbval, hcval] at this
        contradiction
      · rfl


lemma wB_false_iff (b : ℕ → Bool) (k : ℕ) :
    wB b k = false ↔ ∃ m, wBZero b m = k := by
  classical
  change decide (¬ ∃ m, wBZero b m = k) = false ↔ _
  rw [decide_eq_false_iff_not]
  simp

lemma wBZero_block_eq_of_false {b : ℕ → Bool} {k : ℕ} (hk : wB b k = false) :
    wBZero b (wBBlock b k) = k := by
  obtain ⟨n, hn⟩ := (wB_false_iff b k).mp hk
  have hspec := wBBlock_spec b k
  have hle : wBBlock b k ≤ n := by
    unfold wBBlock
    apply Nat.find_min'
    omega
  by_cases heq : wBBlock b k = n
  · simpa [heq] using hn
  · have hlt : wBBlock b k < n := lt_of_le_of_ne hle heq
    have hmono := wBZero_strictMono b hlt
    omega

lemma wBStart_ge_seventeen (b : ℕ → Bool) (m : ℕ) : 17 * m ≤ wBStart b m := by
  induction m with
  | zero => simp
  | succ m ih =>
      rw [wBStart_succ]
      have hl := wBRun_lower b m
      have hp : 1 ≤ 4 ^ m := one_le_pow₀ (by omega)
      omega

lemma wBZero_ge_seventeen (b : ℕ → Bool) (m : ℕ) :
    17 * m + 16 ≤ wBZero b m := by
  have hs := wBStart_ge_seventeen b m
  have hl := wBRun_lower b m
  have hp : 1 ≤ 4 ^ m := one_le_pow₀ (by omega)
  simp only [wBZero]
  omega

private lemma wB_zero_count_le (b : ℕ → Bool) (N : ℕ) :
    ((Finset.range N).filter (fun k => wB b k = false)).card ≤ N / 17 := by
  classical
  rw [← Finset.card_range (N / 17)]
  apply Finset.card_le_card_of_injOn (wBBlock b)
  · intro k hk
    change k ∈ (Finset.range N).filter (fun k => wB b k = false) at hk
    change wBBlock b k ∈ Finset.range (N / 17)
    simp only [Finset.mem_filter, Finset.mem_range] at hk
    simp only [Finset.mem_range]
    rcases hk with ⟨hkN, hkfalse⟩
    have hz := wBZero_block_eq_of_false hkfalse
    have hlower := wBZero_ge_seventeen b (wBBlock b k)
    have hmul : (wBBlock b k + 1) * 17 ≤ N := by omega
    have hdiv : wBBlock b k + 1 ≤ N / 17 :=
      (Nat.le_div_iff_mul_le (by omega)).2 hmul
    omega
  · intro x hx y hy heq
    change x ∈ (Finset.range N).filter (fun k => wB b k = false) at hx
    change y ∈ (Finset.range N).filter (fun k => wB b k = false) at hy
    simp only [Finset.mem_filter, Finset.mem_range] at hx hy
    have hzx := wBZero_block_eq_of_false hx.2
    have hzy := wBZero_block_eq_of_false hy.2
    rw [heq] at hzx
    omega

private lemma ones_wB_eq_true_count (b : ℕ → Bool) (N : ℕ) :
    ones (wB b) N = ((Finset.range N).filter (fun k => wB b k = true)).card := by
  classical
  calc
    ones (wB b) N = ∑ k ∈ Finset.range N,
        if wB b k = true then 1 else 0 := by
          apply Finset.sum_congr rfl
          intro k _
          cases h : wB b k <;> simp [bit, h]
    _ = ((Finset.range N).filter (fun k => wB b k = true)).card := by
          exact Finset.sum_boole (fun k => wB b k = true) (Finset.range N)

lemma ones_wB_lower (b : ℕ → Bool) (N : ℕ) : 16 * (N / 17) ≤ ones (wB b) N := by
  classical
  rw [ones_wB_eq_true_count]
  have hpart := Finset.card_filter_add_card_filter_not
    (s := Finset.range N) (fun k => wB b k = true)
  have hzero := wB_zero_count_le b N
  have hfilters :
      ((Finset.range N).filter (fun k => ¬ wB b k = true)).card =
        ((Finset.range N).filter (fun k => wB b k = false)).card := by
    congr 1
    ext k
    simp
  rw [hfilters] at hpart
  simp only [Finset.card_range] at hpart
  have hmul := Nat.div_mul_le_self N 17
  omega


private lemma sValue_nonneg_wB (b : ℕ → Bool) (N : ℕ) : 0 ≤ sValue (wB b) N := by
  apply Finset.sum_nonneg
  intro k _
  positivity

private lemma pValue_le_divScale_wB (b : ℕ → Bool) (N : ℕ) :
    pValue (wB b) N ≤ divScale (wB b) N := by
  rw [divScale_eq_pValue_mul_one_add_sValue]
  have hp : 0 ≤ pValue (wB b) N := by
    rw [pValue]
    positivity
  have hs := sValue_nonneg_wB b N
  nlinarith

private lemma pValue_wB_lower (b : ℕ → Bool) (N : ℕ) :
    ((1 : ℚ) / 2 ^ 16) * (((3 : ℚ) ^ 16 / 2 ^ 17) ^ (N / 17)) ≤
      pValue (wB b) N := by
  let q := N / 17
  have hones : 16 * q ≤ ones (wB b) N := ones_wB_lower b N
  have hmod := Nat.mod_lt N (by omega : 0 < 17)
  have hdivmod := Nat.mod_add_div N 17
  have hN : N ≤ 17 * q + 16 := by
    dsimp [q]
    omega
  have hnum : ((3 : ℚ) ^ (16 * q)) ≤ (3 : ℚ) ^ ones (wB b) N :=
    pow_le_pow_right₀ (by norm_num) hones
  have hden : ((2 : ℚ) ^ N) ≤ (2 : ℚ) ^ (17 * q + 16) :=
    pow_le_pow_right₀ (by norm_num) hN
  have hfrac :
      ((3 : ℚ) ^ (16 * q)) / ((2 : ℚ) ^ (17 * q + 16)) ≤
        ((3 : ℚ) ^ ones (wB b) N) / ((2 : ℚ) ^ N) := by
    exact div_le_div₀ (by positivity) hnum (by positivity) hden
  have hrearrange :
      ((1 : ℚ) / 2 ^ 16) * (((3 : ℚ) ^ 16 / 2 ^ 17) ^ q) =
        ((3 : ℚ) ^ (16 * q)) / ((2 : ℚ) ^ (17 * q + 16)) := by
    rw [div_pow, ← pow_mul, ← pow_mul, pow_add]
    ring
  rw [pValue]
  push_cast
  rw [hrearrange]
  exact hfrac

lemma wB_divStar (b : ℕ → Bool) : DivStar (wB b) := by
  let a : ℚ := (3 : ℚ) ^ 16 / 2 ^ 17
  have ha : 1 < a := by
    dsimp [a]
    norm_num
  have hpow : Tendsto (fun q : ℕ => a ^ q) atTop atTop :=
    tendsto_pow_atTop_atTop_of_one_lt ha
  have hdiv : Tendsto (fun N : ℕ => N / 17) atTop atTop :=
    Nat.tendsto_div_const_atTop (by norm_num)
  have hcomp : Tendsto (fun N : ℕ => a ^ (N / 17)) atTop atTop := hpow.comp hdiv
  have hscaled : Tendsto
      (fun N : ℕ => ((1 : ℚ) / 2 ^ 16) * a ^ (N / 17)) atTop atTop :=
    hcomp.const_mul_atTop (by positivity)
  apply Filter.tendsto_atTop_mono _ hscaled
  intro N
  calc
    ((1 : ℚ) / 2 ^ 16) * a ^ (N / 17) ≤ pValue (wB b) N := by
      dsimp [a]
      exact pValue_wB_lower b N
    _ ≤ divScale (wB b) N := pValue_le_divScale_wB b N

end Collatz.L601
