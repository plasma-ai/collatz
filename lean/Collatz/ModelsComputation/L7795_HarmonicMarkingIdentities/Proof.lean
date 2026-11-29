/-
Collatz/ModelsComputation/L7795_HarmonicMarkingIdentities/Proof.lean -- proof of claim L7795.

Wiki claim: wiki/theory/models_computation/pair_trace/L7795_harmonic_marking_identities
(see Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Marking: the word-sum recursion `word_iter` (first-letter decomposition of
  `Fin n → Bool`) turns weighted word sums into iterates of
  `F ↦ a F∘E + b F∘O`; the binomial theorem gives the expansion of
  `P_n(1 + t)` (`part1`). The corpus operator `K` of L7778 agrees with
  the weight operator on the states `1 ≤ r < q = 3^i` (`Kop_iter_eq`), and
  `D_0 = f / q` there (`DD0_eq`, from L7778's harmonic finite part), so the
  root value is `b^n P_n(c) / (3 2^n)` (`root_eq`); the binomial
  reweighting gives the second form (`binom_term`, `root_binom`).
* Loss: the functional equation `L(t/2) + L((t+1)/2) = 2 L(t) + 2 log 2`
  (`LL_fe`) by doubling the partial sums (`sig_double`) and
  `H_{2K} - H_K → log 2`; the termwise series for `L(u) - L(v)`
  (`hasSum_LL_diff`) gives `Δ = L(y/2q) - L(y/2q + 1/6q)` (`Dterm_hasSum`),
  and so `J f = f + δ/2 - Δ/2` (`Jff`).
* `M_{n,0}`: `M_{n,0} = (J^n f)(2,3)` (`MM_zero`); linearity and
  congruence of `J^n` on states give the telescoped formula (`part4`).
* Source sum: `ω_n(m) = 1/θ_n(m) - 1/θ_{n+1}(m)` satisfies the first-step
  recursion `ω_{n+1}(m) = λ_1(m) ω_n(T m)` (`om_succ`), the level-zero
  values (`om_zero_odd`, `om_zero_even`) and the bound
  `0 ≤ ω_n(x) ≤ 6^n / (3 x^2)` (`om_bound`). The residue-class sum
  `(J^n Δ)(r,q) = 2q ∑_j ω_n(r + q j)` (`JDlt_eq`) follows at every
  state by induction on `n` from the even/odd split of the progression
  (`split_sum`) over the two children, so no word enumeration is needed;
  at `(2,3)` it is the statement (`part5`).
-/
import Mathlib
import Collatz.ModelsComputation.L7795_HarmonicMarkingIdentities.Statement
import Collatz.ModelsComputation.L7778_RealizerHarmonicTransport.Proof

namespace Collatz.L7795
open Finset Filter Topology

/-- weight -/
noncomputable def wt (a b : ℝ) {n : ℕ} (w : Fin n → Bool) : ℝ := ∏ i, if w i then b else a

def wordFrom {n : ℕ} (s : ℕ × ℕ) (w : Fin n → Bool) : ℕ × ℕ :=
  (List.ofFn w).foldl (fun s b => stStep b s) s

noncomputable def Phi (a b : ℝ) (F : ℕ × ℕ → ℝ) : ℕ × ℕ → ℝ :=
  fun s => a * F (stE s) + b * F (stO s)

theorem wordFrom_succ {n : ℕ} (s : ℕ × ℕ) (w : Fin (n + 1) → Bool) :
    wordFrom s w = wordFrom (stStep (w 0) s) (fun i => w i.succ) := by
  unfold wordFrom; rw [List.ofFn_succ]; rfl

theorem sum_succ_words {n : ℕ} (g : (Fin (n + 1) → Bool) → ℝ) :
    ∑ w : Fin (n + 1) → Bool, g w =
      ∑ x : Bool, ∑ w : Fin n → Bool, g (Fin.cons x w) := by
  rw [← Fintype.sum_prod_type']
  exact (Fintype.sum_equiv (Fin.consEquiv (fun _ => Bool)) _ _ (fun _ => rfl)).symm

theorem word_iter (a b : ℝ) (n : ℕ) :
    ∀ (F : ℕ × ℕ → ℝ) (s : ℕ × ℕ),
      ∑ w : Fin n → Bool, wt a b w * F (wordFrom s w) = (Phi a b)^[n] F s := by
  induction n with
  | zero => intro F s; simp [wt, wordFrom]
  | succ n ih =>
    intro F s
    have key : ∀ x : Bool, ∑ w : Fin n → Bool,
        wt a b (Fin.cons x w : Fin (n + 1) → Bool) * F (wordFrom s (Fin.cons x w)) =
          (if x then b else a) * (Phi a b)^[n] F (stStep x s) := by
      intro x
      rw [← ih F (stStep x s), mul_sum]
      refine sum_congr rfl (fun w _ => ?_)
      simp only [wt, Fin.prod_univ_succ, Fin.cons_zero, Fin.cons_succ, wordFrom_succ]
      ring
    rw [sum_succ_words, Function.iterate_succ_apply']
    simp_rw [key]
    rw [Fintype.sum_bool]
    simp only [Phi, stStep, ↓reduceIte]
    simp
    ring

/-! Weights and the odd-letter count -/

theorem oddOf_eq_sum {n : ℕ} (w : Fin n → Bool) :
    oddOf w = ∑ i, if w i = true then 1 else 0 := by
  unfold oddOf
  rw [Finset.card_filter]

theorem oddOf_cons {n : ℕ} (x : Bool) (w : Fin n → Bool) :
    oddOf (Fin.cons x w : Fin (n + 1) → Bool) = (if x = true then 1 else 0) + oddOf w := by
  rw [oddOf_eq_sum, oddOf_eq_sum, Fin.sum_univ_succ]
  simp

theorem oddOf_le {n : ℕ} (w : Fin n → Bool) : oddOf w ≤ n := by
  unfold oddOf
  calc _ ≤ (univ : Finset (Fin n)).card := Finset.card_le_card (Finset.filter_subset _ _)
    _ = n := by simp

theorem wt_one_pow (c : ℝ) {n : ℕ} (w : Fin n → Bool) : wt 1 c w = c ^ oddOf w := by
  unfold wt oddOf
  rw [Finset.prod_ite]
  simp

theorem wt_half {n : ℕ} (w : Fin n → Bool) : wt (1 / 2) (1 / 2) w = (1 / 2) ^ n := by
  unfold wt
  simp

theorem a_eq : Collatz.L7778.a = Collatz.L7778.b * cc := by
  unfold Collatz.L7778.a cc
  rw [← Collatz.L7778.half_rpow, ← Real.mul_rpow (by norm_num) (by norm_num)]
  norm_num

theorem wt_root {n : ℕ} (w : Fin n → Bool) :
    wt Collatz.L7778.beta Collatz.L7778.gamma w =
      (Collatz.L7778.b / 2) ^ n * (3 * cc) ^ oddOf w := by
  have h : ∀ i, (if w i then Collatz.L7778.gamma else Collatz.L7778.beta) =
      Collatz.L7778.b / 2 * (if w i = true then 3 * cc else 1) := by
    intro i
    unfold Collatz.L7778.gamma Collatz.L7778.beta
    rw [a_eq]
    cases w i
    · simp
    · simp; ring
  unfold wt oddOf
  simp_rw [h]
  rw [Finset.prod_mul_distrib, Finset.prod_ite]
  simp [div_pow]

/-! Valid states -/

/-- The states `1 ≤ r < q = 3^i`, `i ≥ 1`. -/
def Valid (s : ℕ × ℕ) : Prop := ∃ i : ℕ, 1 ≤ i ∧ s.2 = 3 ^ i ∧ 1 ≤ s.1 ∧ s.1 < s.2

theorem Valid.odd {s : ℕ × ℕ} (h : Valid s) : s.2 % 2 = 1 := by
  obtain ⟨i, _, hq, _⟩ := h
  rw [hq]; exact Collatz.L7778.odd_three_pow i

theorem stE_valid {s : ℕ × ℕ} (h : Valid s) : Valid (stE s) := by
  have hq := h.odd
  obtain ⟨i, hi, hq3, hr1, hr2⟩ := h
  refine ⟨i, hi, hq3, ?_⟩
  unfold stE
  simp only
  split_ifs <;> omega

theorem stO_valid {s : ℕ × ℕ} (h : Valid s) : Valid (stO s) := by
  have hq := h.odd
  obtain ⟨i, hi, hq3, hr1, hr2⟩ := h
  refine ⟨i + 1, by omega, by simp [stO, hq3, pow_succ, mul_comm], ?_⟩
  unfold stO
  simp only
  split_ifs <;> omega

theorem stStep_valid {s : ℕ × ℕ} (h : Valid s) (x : Bool) : Valid (stStep x s) := by
  unfold stStep
  split_ifs
  · exact stO_valid h
  · exact stE_valid h

theorem stE_snd (s : ℕ × ℕ) : (stE s).2 = s.2 := rfl

theorem stO_snd (s : ℕ × ℕ) : (stO s).2 = 3 * s.2 := rfl

theorem wordFrom_valid {n : ℕ} : ∀ (s : ℕ × ℕ) (w : Fin n → Bool), Valid s →
    Valid (wordFrom s w) ∧ (wordFrom s w).2 = s.2 * 3 ^ oddOf w := by
  induction n with
  | zero => intro s w h; simp [wordFrom, oddOf, h]
  | succ n ih =>
    intro s w h
    rw [wordFrom_succ]
    obtain ⟨h1, h2⟩ := ih (stStep (w 0) s) (fun i => w i.succ) (stStep_valid h _)
    refine ⟨h1, ?_⟩
    rw [h2]
    have : oddOf w = (if w 0 = true then 1 else 0) + oddOf (fun i => w i.succ) := by
      have := oddOf_cons (w 0) (fun i => w i.succ)
      rwa [show (Fin.cons (w 0) (fun i => w i.succ) : Fin (n + 1) → Bool) = w from
        Fin.cons_self_tail w] at this
    rw [this]
    unfold stStep
    cases w 0 <;> simp [stE_snd, stO_snd]; ring

/-! The signed root value -/

theorem stE_eq (s : ℕ × ℕ) (h : Valid s) : Collatz.L7778.stE s = stE s := by
  have hq := h.odd
  obtain ⟨k, _, hq3, hr1, hr2⟩ := h
  obtain ⟨r, q⟩ := s
  simp only at hq hq3 hr1 hr2
  obtain ⟨i, hi | hi⟩ := Nat.even_or_odd' r
  · refine Prod.ext ?_ rfl
    rw [Collatz.L7778.stE_val_even q r i hq hr2 hi]
    simp only [stE]
    split_ifs <;> omega
  · refine Prod.ext ?_ rfl
    rw [Collatz.L7778.stE_val_odd q r i hq hr2 hi]
    simp only [stE]
    split_ifs <;> omega

theorem stO_eq (s : ℕ × ℕ) (h : Valid s) : Collatz.L7778.stO s = stO s := by
  have hq := h.odd
  obtain ⟨k, _, hq3, hr1, hr2⟩ := h
  obtain ⟨r, q⟩ := s
  simp only at hq hq3 hr1 hr2
  obtain ⟨i, hi | hi⟩ := Nat.even_or_odd' r
  · refine Prod.ext ?_ rfl
    rw [Collatz.L7778.stO_val_even q r i hq hr2 hi]
    simp only [stO]
    split_ifs <;> omega
  · refine Prod.ext ?_ rfl
    rw [Collatz.L7778.stO_val_odd q r i hq hr2 hi]
    simp only [stO]
    split_ifs <;> omega

theorem Kop_iter_eq (F : ℕ × ℕ → ℝ) (n : ℕ) :
    ∀ s : ℕ × ℕ, Valid s →
      Collatz.L7778.Kop^[n] F s = (Phi Collatz.L7778.beta Collatz.L7778.gamma)^[n] F s := by
  induction n with
  | zero => intro s _; rfl
  | succ n ih =>
    intro s h
    rw [Function.iterate_succ_apply', Function.iterate_succ_apply']
    have h1 : Collatz.L7778.Kop (Collatz.L7778.Kop^[n] F) s =
        Collatz.L7778.beta * Collatz.L7778.Kop^[n] F (Collatz.L7778.stE s) +
          Collatz.L7778.gamma * Collatz.L7778.Kop^[n] F (Collatz.L7778.stO s) := rfl
    have h2 : Phi Collatz.L7778.beta Collatz.L7778.gamma
        ((Phi Collatz.L7778.beta Collatz.L7778.gamma)^[n] F) s =
        Collatz.L7778.beta * (Phi Collatz.L7778.beta Collatz.L7778.gamma)^[n] F (stE s) +
          Collatz.L7778.gamma * (Phi Collatz.L7778.beta Collatz.L7778.gamma)^[n] F (stO s) := rfl
    rw [h1, h2, stE_eq s h, stO_eq s h, ih _ (stE_valid h), ih _ (stO_valid h)]

theorem DD0_eq (s : ℕ × ℕ) (h : Valid s) :
    Collatz.L7778.DD 0 s.1 s.2 = ff s / (s.2 : ℝ) := by
  obtain ⟨i, hi, hq3, hr1, hr2⟩ := h
  obtain ⟨r, q⟩ := s
  simp only at hq3 hr1 hr2 ⊢
  subst hq3
  rw [Collatz.L7778.part4 i r hi hr2]
  unfold ff Collatz.L7778.rstar
  simp only [show r ≠ 0 from by omega, ↓reduceIte]
  push_cast
  rfl

theorem root_eq (n : ℕ) :
    Collatz.L7778.Kop^[n] (fun s => Collatz.L7778.DD 0 s.1 s.2) (2, 3) =
      Collatz.L7778.b ^ n * PP n cc / (3 * 2 ^ n) := by
  have hv : Valid (2, 3) := ⟨1, le_refl _, by norm_num, by norm_num, by norm_num⟩
  rw [Kop_iter_eq _ n _ hv, ← word_iter]
  unfold PP
  rw [Finset.mul_sum, Finset.sum_div]
  refine Finset.sum_congr rfl (fun w _ => ?_)
  obtain ⟨hw1, hw2⟩ := wordFrom_valid (2, 3) w hv
  have hws : wordState w = wordFrom (2, 3) w := rfl
  rw [DD0_eq _ hw1, wt_root, hws, hw2]
  push_cast
  have h3 : (3 : ℝ) ^ oddOf w ≠ 0 := by positivity
  rw [div_pow, mul_pow]
  field_simp

/-! The marking expansion and the binomial form -/

theorem part1 (n : ℕ) (t : ℝ) : PP n (1 + t) = ∑ k ∈ range (n + 1), AA n k * t ^ k := by
  unfold PP AA
  have h : ∀ w : Fin n → Bool, (1 + t) ^ oddOf w =
      ∑ k ∈ range (n + 1), ((oddOf w).choose k : ℝ) * t ^ k := by
    intro w
    rw [add_comm, add_pow]
    have hle : oddOf w + 1 ≤ n + 1 := by have := oddOf_le w; omega
    refine (Finset.sum_subset (Finset.range_mono hle) ?_).trans ?_
    · intro k _ hk
      simp only [mem_range, not_lt] at hk
      rw [Nat.choose_eq_zero_of_lt (by omega)]
      simp
    · refine Finset.sum_congr rfl (fun k _ => ?_)
      simp [mul_comm]
  simp_rw [h, Finset.sum_mul]
  rw [Finset.sum_comm]
  refine Finset.sum_congr rfl (fun k _ => Finset.sum_congr rfl (fun w _ => ?_))
  ring

theorem binom_term (b c A C : ℝ) (hc : 0 < c) (hC : C ≠ 0) (k d : ℕ) :
    ((b * (1 + c) / 2) ^ (k + d)) * (C * ((c - 1) / (c + 1)) ^ k *
      (1 - (c - 1) / (c + 1)) ^ (k + d - k) * (A / (C * 2 ^ (k + d - k)))) =
      b ^ (k + d) / 2 ^ (k + d) * (A * (c - 1) ^ k) := by
  have hc1 : c + 1 ≠ 0 := by positivity
  rw [Nat.add_sub_cancel_left, pow_add, pow_add, pow_add]
  have h1 : (b * (1 + c) / 2) ^ k * ((c - 1) / (c + 1)) ^ k = (b / 2) ^ k * (c - 1) ^ k := by
    rw [← mul_pow, ← mul_pow]
    congr 1
    field_simp
    ring
  have h2 : (b * (1 + c) / 2) ^ d * (1 - (c - 1) / (c + 1)) ^ d / 2 ^ d = (b / 2) ^ d := by
    rw [← mul_pow, ← div_pow]
    congr 1
    field_simp
    ring
  have : (b * (1 + c) / 2) ^ k * (b * (1 + c) / 2) ^ d *
      (C * ((c - 1) / (c + 1)) ^ k * (1 - (c - 1) / (c + 1)) ^ d * (A / (C * 2 ^ d))) =
      ((b * (1 + c) / 2) ^ k * ((c - 1) / (c + 1)) ^ k) *
        ((b * (1 + c) / 2) ^ d * (1 - (c - 1) / (c + 1)) ^ d / 2 ^ d) * A := by
    field_simp
  rw [this, h1, h2]
  rw [div_pow, div_pow]
  ring

theorem cc_pos : 0 < cc := by unfold cc; positivity

theorem root_binom (n : ℕ) :
    Collatz.L7778.b ^ n * PP n cc / (3 * 2 ^ n) =
      kap ^ n * binomExp n ((cc - 1) / (cc + 1)) (MM n) / 3 := by
  have hP : PP n cc = ∑ k ∈ range (n + 1), AA n k * (cc - 1) ^ k := by
    have := part1 n (cc - 1)
    rwa [add_sub_cancel] at this
  have key : kap ^ n * binomExp n ((cc - 1) / (cc + 1)) (MM n) =
      Collatz.L7778.b ^ n / 2 ^ n * PP n cc := by
    rw [hP, binomExp, Finset.mul_sum, Finset.mul_sum]
    refine Finset.sum_congr rfl (fun k hk => ?_)
    have hk' : k ≤ n := by simpa [Nat.lt_succ_iff] using hk
    obtain ⟨d, hd⟩ := Nat.exists_eq_add_of_le hk'
    have hC : ((n.choose k : ℕ) : ℝ) ≠ 0 := by
      exact_mod_cast (Nat.choose_pos hk').ne'
    have := binom_term Collatz.L7778.b cc (AA n k) (n.choose k) cc_pos hC k d
    rw [← hd] at this
    unfold kap MM
    rw [← this]
  rw [key]
  field_simp

/-! The functional equation of `L` and the series for differences -/

/-- The partial sum `∑_{k<K} (1/(k+u) - 1/(k+1))`. -/
noncomputable def sig (u : ℝ) (K : ℕ) : ℝ :=
  ∑ k ∈ range K, (1 / ((k : ℝ) + u) - 1 / ((k : ℝ) + 1))

theorem tendsto_sig {u : ℝ} (hu : 0 < u) :
    Tendsto (sig u) atTop (𝓝 (Collatz.L7778.LL u)) := by
  have := Collatz.L7778.tendsto_Lpart hu
  exact (tendsto_add_atTop_iff_nat 1).mp this

theorem sig_double {t : ℝ} (ht : 0 < t) (K : ℕ) :
    sig (t / 2) K + sig ((t + 1) / 2) K =
      2 * sig t (2 * K) + 2 * (Collatz.L7778.Hh (2 * K) - Collatz.L7778.Hh K) := by
  induction K with
  | zero => simp [sig, Collatz.L7778.Hh]
  | succ K ih =>
    have e : 2 * (K + 1) = 2 * K + 1 + 1 := by ring
    unfold sig at ih ⊢
    unfold Collatz.L7778.Hh at ih ⊢
    rw [e]
    simp only [sum_range_succ]
    push_cast
    have hK : (0 : ℝ) ≤ K := Nat.cast_nonneg K
    have iden : (1 / ((K : ℝ) + t / 2) - 1 / ((K : ℝ) + 1)) +
        (1 / ((K : ℝ) + (t + 1) / 2) - 1 / ((K : ℝ) + 1)) =
        2 * ((1 / (2 * (K : ℝ) + t) - 1 / (2 * (K : ℝ) + 1)) +
          (1 / (2 * (K : ℝ) + 1 + t) - 1 / (2 * (K : ℝ) + 1 + 1))) +
        2 * ((1 / (2 * (K : ℝ) + 1) + 1 / (2 * (K : ℝ) + 1 + 1)) - 1 / ((K : ℝ) + 1)) := by
      have h1 : (0 : ℝ) < (K : ℝ) + t / 2 := by positivity
      have h2 : (0 : ℝ) < (K : ℝ) + (t + 1) / 2 := by positivity
      have h3 : (0 : ℝ) < 2 * (K : ℝ) + t := by positivity
      have h4 : (0 : ℝ) < 2 * (K : ℝ) + 1 + t := by positivity
      have h5 : (0 : ℝ) < 2 * (K : ℝ) + 1 := by positivity
      have h6 : (0 : ℝ) < 2 * (K : ℝ) + 1 + 1 := by positivity
      have h7 : (0 : ℝ) < (K : ℝ) + 1 := by positivity
      field_simp
      ring
    linarith

theorem tendsto_two_mul : Tendsto (fun K : ℕ => 2 * K) atTop atTop :=
  tendsto_atTop_mono (fun n => by simp only [id]; omega) tendsto_id

theorem tendsto_Hh_double :
    Tendsto (fun K : ℕ => Collatz.L7778.Hh (2 * K) - Collatz.L7778.Hh K) atTop
      (𝓝 (Real.log 2)) := by
  have h := Collatz.L7778.tendsto_Hh_sub_log
  have h2 : Tendsto (fun K : ℕ => 2 * K) atTop atTop := tendsto_two_mul
  have h3 := (h.comp h2).sub h
  have h4 := h3.add_const (Real.log 2)
  rw [sub_self, zero_add] at h4
  refine h4.congr' ?_
  filter_upwards [eventually_ge_atTop 1] with K hK
  have hK' : (0 : ℝ) < K := by exact_mod_cast hK
  simp only [Function.comp]
  push_cast
  rw [Real.log_mul (by norm_num) hK'.ne']
  ring

theorem LL_fe {t : ℝ} (ht : 0 < t) :
    Collatz.L7778.LL (t / 2) + Collatz.L7778.LL ((t + 1) / 2) =
      2 * Collatz.L7778.LL t + 2 * Real.log 2 := by
  have h1 := (tendsto_sig (by positivity : 0 < t / 2)).add
    (tendsto_sig (by positivity : 0 < (t + 1) / 2))
  have h2 : Tendsto (fun K : ℕ => 2 * K) atTop atTop := tendsto_two_mul
  have h3 := (((tendsto_sig ht).comp h2).const_mul 2).add (tendsto_Hh_double.const_mul 2)
  have h4 : (fun K : ℕ => sig (t / 2) K + sig ((t + 1) / 2) K) =
      fun K : ℕ => 2 * (sig t ∘ fun K : ℕ => 2 * K) K +
        2 * (Collatz.L7778.Hh (2 * K) - Collatz.L7778.Hh K) := by
    funext K
    exact sig_double ht K
  rw [h4] at h1
  exact tendsto_nhds_unique h1 h3

theorem summable_sq : Summable (fun k : ℕ => 1 / ((k : ℝ) + 1) ^ 2) := by
  have h := (summable_nat_add_iff 1).mpr
    (Real.summable_one_div_nat_pow.mpr (one_lt_two : 1 < 2))
  simpa using h

theorem summable_sig_term {u : ℝ} (hu : 0 < u) :
    Summable (fun l : ℕ => 1 / ((l : ℝ) + u) - 1 / ((l : ℝ) + 1)) := by
  rw [← summable_nat_add_iff 1]
  refine Summable.of_norm_bounded (summable_sq.mul_left |1 - u|) (fun l => ?_)
  have hl : (0 : ℝ) < (l : ℝ) + 1 := by positivity
  have h1 : (0 : ℝ) < ((l + 1 : ℕ) : ℝ) + u := by positivity
  have h2 : (0 : ℝ) < ((l + 1 : ℕ) : ℝ) + 1 := by positivity
  have e : 1 / (((l + 1 : ℕ) : ℝ) + u) - 1 / (((l + 1 : ℕ) : ℝ) + 1) =
      (1 - u) / ((((l + 1 : ℕ) : ℝ) + u) * (((l + 1 : ℕ) : ℝ) + 1)) := by
    field_simp
    ring
  have hD : (0 : ℝ) < (((l + 1 : ℕ) : ℝ) + u) * (((l + 1 : ℕ) : ℝ) + 1) := by positivity
  rw [e, Real.norm_eq_abs, abs_div, abs_of_pos hD]
  rw [div_le_iff₀ hD]
  have h3 : ((l : ℝ) + 1) ^ 2 ≤ (((l + 1 : ℕ) : ℝ) + u) * (((l + 1 : ℕ) : ℝ) + 1) := by
    push_cast
    nlinarith
  calc |1 - u| = |1 - u| * (1 / ((l : ℝ) + 1) ^ 2) * ((l : ℝ) + 1) ^ 2 := by
        field_simp
    _ ≤ _ := by
        apply mul_le_mul_of_nonneg_left h3 (by positivity)

theorem hasSum_LL {u : ℝ} (hu : 0 < u) :
    HasSum (fun l : ℕ => 1 / ((l : ℝ) + u) - 1 / ((l : ℝ) + 1)) (Collatz.L7778.LL u) := by
  have hs := (summable_sig_term hu).hasSum
  have h1 := hs.tendsto_sum_nat
  exact (tendsto_nhds_unique h1 (tendsto_sig hu)) ▸ hs

theorem hasSum_LL_diff {u v : ℝ} (hu : 0 < u) (hv : 0 < v) :
    HasSum (fun l : ℕ => 1 / ((l : ℝ) + u) - 1 / ((l : ℝ) + v))
      (Collatz.L7778.LL u - Collatz.L7778.LL v) := by
  have h := (hasSum_LL hu).sub (hasSum_LL hv)
  convert h using 2 with l
  ring

/-! The loss `Δ` and the identity `J f = f + δ/2 - Δ/2` -/

theorem Valid.pos_q {s : ℕ × ℕ} (h : Valid s) : 0 < s.2 := by
  obtain ⟨_, _, _, h1, h2⟩ := h
  omega

theorem Valid.pos_r {s : ℕ × ℕ} (h : Valid s) : 1 ≤ s.1 := by
  obtain ⟨_, _, _, h1, _⟩ := h
  exact h1

theorem Valid.lt {s : ℕ × ℕ} (h : Valid s) : s.1 < s.2 := by
  obtain ⟨_, _, _, _, h2⟩ := h
  exact h2

theorem stE_two_mul (s : ℕ × ℕ) (h : Valid s) :
    2 * (stE s).1 = s.1 + (if s.1 % 2 = 1 then s.2 else 0) := by
  have := h.odd
  unfold stE
  simp only
  split_ifs <;> omega

theorem stO_two_mul (s : ℕ × ℕ) (h : Valid s) :
    2 * (stO s).1 = 3 * s.1 + 1 + (if s.1 % 2 = 0 then 3 * s.2 else 0) := by
  have := h.odd
  unfold stO
  simp only
  split_ifs <;> omega

theorem yy_pos {s : ℕ × ℕ} (h : Valid s) : 1 ≤ yy s := by
  have := h.pos_r
  unfold yy
  split_ifs <;> omega

theorem argE_fe {s : ℕ × ℕ} (h : Valid s) :
    Collatz.L7778.LL (((stE s).1 : ℝ) / ((stE s).2 : ℝ)) +
        Collatz.L7778.LL ((yy s : ℝ) / (2 * (s.2 : ℝ))) =
      2 * Collatz.L7778.LL ((s.1 : ℝ) / (s.2 : ℝ)) + 2 * Real.log 2 := by
  have hq : (0 : ℝ) < (s.2 : ℝ) := by exact_mod_cast h.pos_q
  have hr : (0 : ℝ) < (s.1 : ℝ) := by exact_mod_cast h.pos_r
  have h2 := congrArg (Nat.cast : ℕ → ℝ) (stE_two_mul s h)
  rw [stE_snd]
  have ht : 0 < (s.1 : ℝ) / (s.2 : ℝ) := by positivity
  have := LL_fe ht
  rcases Nat.mod_two_eq_zero_or_one s.1 with h1 | h1
  · have hy : (yy s : ℝ) = (s.1 : ℝ) + (s.2 : ℝ) := by
      unfold yy; rw [Collatz.L7778.ite_no (by omega)]; push_cast; ring
    rw [Collatz.L7778.ite_no (by omega)] at h2
    push_cast at h2
    have ea : ((stE s).1 : ℝ) / (s.2 : ℝ) = ((s.1 : ℝ) / (s.2 : ℝ)) / 2 := by
      field_simp; linarith
    have eb : (yy s : ℝ) / (2 * (s.2 : ℝ)) = ((s.1 : ℝ) / (s.2 : ℝ) + 1) / 2 := by
      rw [hy]; field_simp
    rw [ea, eb]; exact this
  · have hy : (yy s : ℝ) = (s.1 : ℝ) := by
      unfold yy; rw [Collatz.L7778.ite_yes h1]
    rw [Collatz.L7778.ite_yes h1] at h2
    push_cast at h2
    have ea : ((stE s).1 : ℝ) / (s.2 : ℝ) = ((s.1 : ℝ) / (s.2 : ℝ) + 1) / 2 := by
      field_simp; linarith
    have eb : (yy s : ℝ) / (2 * (s.2 : ℝ)) = ((s.1 : ℝ) / (s.2 : ℝ)) / 2 := by
      rw [hy]; field_simp
    rw [ea, eb, add_comm]; exact this

theorem argO_eq {s : ℕ × ℕ} (h : Valid s) :
    ((stO s).1 : ℝ) / ((stO s).2 : ℝ) = (yy s : ℝ) / (2 * (s.2 : ℝ)) + 1 / (6 * (s.2 : ℝ)) := by
  have hq : (0 : ℝ) < (s.2 : ℝ) := by exact_mod_cast h.pos_q
  have h2 := congrArg (Nat.cast : ℕ → ℝ) (stO_two_mul s h)
  rw [stO_snd]
  push_cast
  rcases Nat.mod_two_eq_zero_or_one s.1 with h1 | h1
  · have hy : (yy s : ℝ) = (s.1 : ℝ) + (s.2 : ℝ) := by
      unfold yy; rw [Collatz.L7778.ite_no (by omega)]; push_cast; ring
    rw [Collatz.L7778.ite_yes h1] at h2
    push_cast at h2
    rw [hy]; field_simp; linarith
  · have hy : (yy s : ℝ) = (s.1 : ℝ) := by
      unfold yy; rw [Collatz.L7778.ite_yes h1]
    rw [Collatz.L7778.ite_no (by omega)] at h2
    push_cast at h2
    rw [hy]; field_simp; linarith

theorem Dterm_eq {s : ℕ × ℕ} (h : Valid s) (l : ℕ) :
    Dterm s l = 1 / ((l : ℝ) + (yy s : ℝ) / (2 * (s.2 : ℝ))) -
      1 / ((l : ℝ) + ((yy s : ℝ) / (2 * (s.2 : ℝ)) + 1 / (6 * (s.2 : ℝ)))) := by
  have hq : (0 : ℝ) < (s.2 : ℝ) := by exact_mod_cast h.pos_q
  have hy : (0 : ℝ) < (yy s : ℝ) := by exact_mod_cast yy_pos h
  unfold Dterm
  have hl : (0 : ℝ) ≤ (l : ℝ) := Nat.cast_nonneg l
  have h1 : (0 : ℝ) < (yy s : ℝ) + 2 * (s.2 : ℝ) * (l : ℝ) := by positivity
  have h2 : (0 : ℝ) < 3 * (yy s : ℝ) + 6 * (s.2 : ℝ) * (l : ℝ) + 1 := by positivity
  have h3 : (0 : ℝ) < (l : ℝ) + (yy s : ℝ) / (2 * (s.2 : ℝ)) := by positivity
  have h4 : (0 : ℝ) < (l : ℝ) + ((yy s : ℝ) / (2 * (s.2 : ℝ)) + 1 / (6 * (s.2 : ℝ))) := by positivity
  field_simp
  ring

theorem Dterm_hasSum {s : ℕ × ℕ} (h : Valid s) :
    HasSum (Dterm s) (Collatz.L7778.LL ((yy s : ℝ) / (2 * (s.2 : ℝ))) -
      Collatz.L7778.LL ((yy s : ℝ) / (2 * (s.2 : ℝ)) + 1 / (6 * (s.2 : ℝ)))) := by
  have hq : (0 : ℝ) < (s.2 : ℝ) := by exact_mod_cast h.pos_q
  have hy : (0 : ℝ) < (yy s : ℝ) := by exact_mod_cast yy_pos h
  have := hasSum_LL_diff (u := (yy s : ℝ) / (2 * (s.2 : ℝ)))
    (v := (yy s : ℝ) / (2 * (s.2 : ℝ)) + 1 / (6 * (s.2 : ℝ))) (by positivity) (by positivity)
  convert this using 2 with l
  exact Dterm_eq h l

theorem Jff {s : ℕ × ℕ} (h : Valid s) :
    JOp ff s = ff s + Real.log (4 / 3) / 2 - Dlt s / 2 := by
  have hq : (0 : ℝ) < (s.2 : ℝ) := by exact_mod_cast h.pos_q
  have hD : Dlt s = Collatz.L7778.LL ((yy s : ℝ) / (2 * (s.2 : ℝ))) -
      Collatz.L7778.LL ((yy s : ℝ) / (2 * (s.2 : ℝ)) + 1 / (6 * (s.2 : ℝ))) :=
    (Dterm_hasSum h).tsum_eq
  have hfe := argE_fe h
  have hO := argO_eq h
  unfold JOp ff
  rw [hO, hD, stE_snd, stO_snd]
  push_cast
  have hl4 : Real.log (4 / 3) = 2 * Real.log 2 - Real.log 3 := by
    rw [Real.log_div (by norm_num) (by norm_num),
      show (4 : ℝ) = 2 ^ 2 by norm_num, Real.log_pow]
    push_cast; ring
  rw [Real.log_mul (by norm_num) hq.ne', hl4]
  rw [stE_snd] at hfe
  linarith

/-! The formula for `M_{n,0}` -/

theorem JOp_eq_Phi : JOp = Phi (1 / 2) (1 / 2) := by
  funext F s
  unfold JOp Phi
  ring

theorem MM_zero (n : ℕ) : MM n 0 = (JOp^[n] ff) (2, 3) := by
  have hv : Valid (2, 3) := ⟨1, le_refl _, by norm_num, by norm_num, by norm_num⟩
  rw [JOp_eq_Phi, ← word_iter]
  unfold MM AA
  simp only [wt_half, Nat.choose_zero_right, Nat.cast_one, one_mul, Nat.sub_zero]
  rw [← Finset.mul_sum, one_div, inv_pow, ← div_eq_inv_mul]
  rfl

theorem JOp_iter_lin (g h : ℕ × ℕ → ℝ) (c : ℝ) (n : ℕ) :
    JOp^[n] (fun t => g t + c - h t / 2) = fun s => JOp^[n] g s + c - JOp^[n] h s / 2 := by
  induction n with
  | zero => rfl
  | succ n ih =>
    rw [Function.iterate_succ_apply', Function.iterate_succ_apply', Function.iterate_succ_apply', ih]
    funext s
    unfold JOp
    ring

theorem JOp_iter_congr (g h : ℕ × ℕ → ℝ) (hgh : ∀ t, Valid t → g t = h t) (n : ℕ) :
    ∀ s, Valid s → JOp^[n] g s = JOp^[n] h s := by
  induction n with
  | zero => intro s hs; exact hgh s hs
  | succ n ih =>
    intro s hs
    rw [Function.iterate_succ_apply', Function.iterate_succ_apply']
    have e : ∀ F : ℕ × ℕ → ℝ, JOp F s = (F (stE s) + F (stO s)) / 2 := fun F => rfl
    rw [e, e, ih _ (stE_valid hs), ih _ (stO_valid hs)]

theorem JOp_iter_ff_succ (n : ℕ) (s : ℕ × ℕ) (hs : Valid s) :
    JOp^[n + 1] ff s = JOp^[n] ff s + Real.log (4 / 3) / 2 - JOp^[n] Dlt s / 2 := by
  rw [Function.iterate_succ_apply]
  rw [JOp_iter_congr (JOp ff) (fun t => ff t + Real.log (4 / 3) / 2 - Dlt t / 2)
    (fun t ht => Jff ht) n s hs, JOp_iter_lin]

theorem part4 (n : ℕ) : MM n 0 =
    ff (2, 3) + (n : ℝ) * Real.log (4 / 3) / 2 -
      (1 / 2) * ∑ j ∈ range n, (JOp^[j] Dlt) (2, 3) := by
  have hv : Valid (2, 3) := ⟨1, le_refl _, by norm_num, by norm_num, by norm_num⟩
  rw [MM_zero]
  induction n with
  | zero => simp
  | succ n ih =>
    rw [JOp_iter_ff_succ n _ hv, ih, sum_range_succ]
    push_cast
    ring

/-! The same-positive-source terms -/

/-- `1/θ_n(m) - 1/θ_{n+1}(m)`. -/
noncomputable def om (n m : ℕ) : ℝ :=
  1 / Collatz.L7778.theta n m - 1 / Collatz.L7778.theta (n + 1) m

/-- The first-step factor `λ_1(m)`. -/
noncomputable def c1 (m : ℕ) : ℝ := if m % 2 = 1 then 3 / 2 else 1 / 2

theorem theta_succ_first (n m : ℕ) :
    Collatz.L7778.theta (n + 1) m = Collatz.L7778.theta n (collatzT m) / c1 m := by
  unfold Collatz.L7778.theta c1
  rw [Collatz.L7778.iter_succ, Collatz.L7778.lam_succ, ← div_div]

theorem c1_pos (m : ℕ) : 0 < c1 m := by
  unfold c1; split_ifs <;> norm_num

theorem om_succ (n m : ℕ) : om (n + 1) m = c1 m * om n (collatzT m) := by
  unfold om
  rw [theta_succ_first n m, theta_succ_first (n + 1) m]
  have := c1_pos m
  field_simp

theorem om_succ_even (n m : ℕ) : om (n + 1) (2 * m) = 1 / 2 * om n m := by
  rw [om_succ, Collatz.L7778.T_even]
  unfold c1
  simp

theorem om_succ_odd (n m : ℕ) : om (n + 1) (2 * m + 1) = 3 / 2 * om n (3 * m + 2) := by
  rw [om_succ, Collatz.L7778.T_odd]
  unfold c1
  have : (2 * m + 1) % 2 = 1 := by omega
  simp [this]

theorem theta_zero (m : ℕ) : Collatz.L7778.theta 0 m = (m : ℝ) := by
  simp [Collatz.L7778.theta, Collatz.L7778.lam, Collatz.L7778.oddCount_zero]

theorem om_zero_even (m : ℕ) : om 0 (2 * m) = 0 := by
  unfold om
  rw [theta_succ_first, Collatz.L7778.T_even, theta_zero, theta_zero]
  unfold c1
  push_cast
  simp
  ring

theorem om_zero_odd {m : ℕ} (hm : 1 ≤ m) (h : m % 2 = 1) :
    om 0 m = 1 / ((m : ℝ) * (3 * (m : ℝ) + 1)) := by
  unfold om
  rw [theta_succ_first, theta_zero, theta_zero, collatzT_of_odd h]
  unfold c1
  rw [Collatz.L7778.ite_yes h]
  have e : 2 * ((3 * m + 1) / 2) = 3 * m + 1 := by omega
  have e' : (2 : ℝ) * (((3 * m + 1) / 2 : ℕ) : ℝ) = 3 * (m : ℝ) + 1 := by exact_mod_cast e
  have hm' : (0 : ℝ) < m := by exact_mod_cast hm
  have : (((3 * m + 1) / 2 : ℕ) : ℝ) = (3 * (m : ℝ) + 1) / 2 := by linarith
  rw [this]
  field_simp
  ring

theorem T_two_mul_ge (x : ℕ) : x ≤ 2 * collatzT x := by
  unfold collatzT; split_ifs <;> omega

theorem om_bound (n : ℕ) :
    ∀ x : ℕ, 1 ≤ x → 0 ≤ om n x ∧ om n x ≤ 6 ^ n / (3 * (x : ℝ) ^ 2) := by
  induction n with
  | zero =>
    intro x hx
    have hx' : (0 : ℝ) < x := by exact_mod_cast hx
    rcases Nat.even_or_odd' x with ⟨m, hm | hm⟩
    · rw [hm, om_zero_even]
      refine ⟨le_refl _, ?_⟩
      positivity
    · have h1 : x % 2 = 1 := by omega
      rw [om_zero_odd hx h1]
      refine ⟨by positivity, ?_⟩
      rw [pow_zero, div_le_div_iff₀ (by positivity) (by positivity)]
      nlinarith
  | succ n ih =>
    intro x hx
    obtain ⟨h1, h2⟩ := ih (collatzT x) (Collatz.L7778.T_pos hx)
    rw [om_succ]
    have hc := c1_pos x
    have hc2 : c1 x ≤ 3 / 2 := by unfold c1; split_ifs <;> norm_num
    have hx' : (0 : ℝ) < x := by exact_mod_cast hx
    have hT : (x : ℝ) ≤ 2 * (collatzT x : ℝ) := by exact_mod_cast T_two_mul_ge x
    have hT0 : (0 : ℝ) < (collatzT x : ℝ) := by exact_mod_cast Collatz.L7778.T_pos hx
    refine ⟨by positivity, ?_⟩
    have h3 : 6 ^ n / (3 * (collatzT x : ℝ) ^ 2) ≤ 4 * 6 ^ n / (3 * (x : ℝ) ^ 2) := by
      rw [div_le_div_iff₀ (by positivity) (by positivity)]
      have : (x : ℝ) ^ 2 ≤ 4 * (collatzT x : ℝ) ^ 2 := by nlinarith
      have h6 : (0 : ℝ) < 6 ^ n := by positivity
      nlinarith
    calc c1 x * om n (collatzT x) ≤ 3 / 2 * (6 ^ n / (3 * (collatzT x : ℝ) ^ 2)) := by
          apply mul_le_mul hc2 h2 h1 (by norm_num)
      _ ≤ 3 / 2 * (4 * 6 ^ n / (3 * (x : ℝ) ^ 2)) := by gcongr
      _ = 6 ^ (n + 1) / (3 * (x : ℝ) ^ 2) := by rw [pow_succ]; ring

theorem om_nonneg (n x : ℕ) (hx : 1 ≤ x) : 0 ≤ om n x := (om_bound n x hx).1

theorem om_summable (n r q : ℕ) (hr : 1 ≤ r) (hq : 1 ≤ q) :
    Summable (fun j : ℕ => om n (r + q * j)) := by
  refine Summable.of_nonneg_of_le (fun j => om_nonneg n _ (by nlinarith)) (fun j => ?_)
    (summable_sq.mul_left (6 ^ n / 3))
  have hx : (j : ℝ) + 1 ≤ ((r + q * j : ℕ) : ℝ) := by
    have : j + 1 ≤ r + q * j := by nlinarith
    exact_mod_cast this
  have hj : (0 : ℝ) < (j : ℝ) + 1 := by positivity
  refine (om_bound n _ (by nlinarith)).2.trans ?_
  have : 6 ^ n / (3 * ((r + q * j : ℕ) : ℝ) ^ 2) = 6 ^ n / 3 * (1 / ((r + q * j : ℕ) : ℝ) ^ 2) := by
    field_simp
  rw [this]
  apply mul_le_mul_of_nonneg_left _ (by positivity)
  exact one_div_le_one_div_of_le (by positivity) (pow_le_pow_left₀ hj.le hx 2)

theorem tsum_split (F : ℕ → ℝ) (hF : Summable F) :
    ∑' j, F j = ∑' i, F (2 * i) + ∑' i, F (2 * i + 1) := by
  have h1 : Summable (fun i => F (2 * i)) :=
    hF.comp_injective (fun a b h => by have h' : 2 * a = 2 * b := h; omega)
  have h2 : Summable (fun i => F (2 * i + 1)) :=
    hF.comp_injective (fun a b h => by have h' : 2 * a + 1 = 2 * b + 1 := h; omega)
  exact (tsum_even_add_odd h1 h2).symm

theorem om_zero_of_even {x : ℕ} (h : x % 2 = 0) : om 0 x = 0 := by
  have : x = 2 * (x / 2) := by omega
  rw [this, om_zero_even]

theorem yy_odd {s : ℕ × ℕ} (h : Valid s) : yy s % 2 = 1 := by
  have hq := h.odd
  unfold yy
  split_ifs with h1
  · exact h1
  · omega

theorem Dterm_om {s : ℕ × ℕ} (h : Valid s) (l : ℕ) :
    Dterm s l = 2 * (s.2 : ℝ) * om 0 (yy s + 2 * (s.2 * l)) := by
  have hy : (1 : ℕ) ≤ yy s + 2 * (s.2 * l) := by have := yy_pos h; omega
  have ho : (yy s + 2 * (s.2 * l)) % 2 = 1 := by have := yy_odd h; omega
  rw [om_zero_odd hy ho]
  have hq : (0 : ℝ) < (s.2 : ℝ) := by exact_mod_cast h.pos_q
  have hy' : (0 : ℝ) < (yy s : ℝ) := by exact_mod_cast yy_pos h
  have hl : (0 : ℝ) ≤ (l : ℝ) := Nat.cast_nonneg l
  unfold Dterm
  push_cast
  have h1 : (0 : ℝ) < (yy s : ℝ) + 2 * ((s.2 : ℝ) * (l : ℝ)) := by positivity
  have h2 : (0 : ℝ) < 3 * ((yy s : ℝ) + 2 * ((s.2 : ℝ) * (l : ℝ))) + 1 := by positivity
  have h3 : (0 : ℝ) < (yy s : ℝ) + 2 * (s.2 : ℝ) * (l : ℝ) := by positivity
  have h4 : (0 : ℝ) < 3 * (yy s : ℝ) + 6 * (s.2 : ℝ) * (l : ℝ) + 1 := by positivity
  field_simp
  ring

theorem Dlt_eq {s : ℕ × ℕ} (h : Valid s) :
    Dlt s = 2 * (s.2 : ℝ) * ∑' j : ℕ, om 0 (s.1 + s.2 * j) := by
  have hq := h.odd
  have hr := h.pos_r
  have hq1 := h.pos_q
  have hsum := om_summable 0 s.1 s.2 hr hq1
  rw [tsum_split _ hsum]
  have e1 : ∀ i : ℕ, s.2 * (2 * i) = 2 * (s.2 * i) := fun i => by ring
  have e2 : ∀ i : ℕ, s.2 * (2 * i + 1) = 2 * (s.2 * i) + s.2 := fun i => by ring
  unfold Dlt
  simp_rw [Dterm_om h, tsum_mul_left]
  congr 1
  rcases Nat.mod_two_eq_zero_or_one s.1 with h1 | h1
  · have hy : yy s = s.1 + s.2 := by unfold yy; rw [Collatz.L7778.ite_no (by omega)]
    have z : ∀ i : ℕ, om 0 (s.1 + s.2 * (2 * i)) = 0 := fun i =>
      om_zero_of_even (by rw [e1]; omega)
    simp_rw [z, tsum_zero, zero_add, e2, hy]
    refine tsum_congr (fun i => ?_)
    congr 1
    omega
  · have hy : yy s = s.1 := by unfold yy; rw [Collatz.L7778.ite_yes h1]
    have z : ∀ i : ℕ, om 0 (s.1 + s.2 * (2 * i + 1)) = 0 := fun i =>
      om_zero_of_even (by rw [e2]; omega)
    simp_rw [z, tsum_zero, add_zero, e1, hy]

theorem split_sum (n : ℕ) {s : ℕ × ℕ} (h : Valid s) :
    ∑' j : ℕ, om (n + 1) (s.1 + s.2 * j) =
      1 / 2 * ∑' i : ℕ, om n ((stE s).1 + s.2 * i) +
        3 / 2 * ∑' i : ℕ, om n ((stO s).1 + 3 * s.2 * i) := by
  have hq := h.odd
  have hr := h.pos_r
  have hq1 := h.pos_q
  have hsum := om_summable (n + 1) s.1 s.2 hr hq1
  have hE := stE_two_mul s h
  have hO := stO_two_mul s h
  rw [tsum_split _ hsum]
  have e1 : ∀ i : ℕ, s.2 * (2 * i) = 2 * (s.2 * i) := fun i => by ring
  have e2 : ∀ i : ℕ, s.2 * (2 * i + 1) = 2 * (s.2 * i) + s.2 := fun i => by ring
  have e3 : ∀ i : ℕ, 3 * s.2 * i = 3 * (s.2 * i) := fun i => by ring
  rcases Nat.mod_two_eq_zero_or_one s.1 with h1 | h1
  · rw [Collatz.L7778.ite_no (by omega)] at hE
    rw [Collatz.L7778.ite_yes h1] at hO
    have k1 : ∀ i : ℕ, om (n + 1) (s.1 + s.2 * (2 * i)) = 1 / 2 * om n ((stE s).1 + s.2 * i) := by
      intro i
      have : s.1 + s.2 * (2 * i) = 2 * ((stE s).1 + s.2 * i) := by rw [e1]; omega
      rw [this, om_succ_even]
    have k2 : ∀ i : ℕ, om (n + 1) (s.1 + s.2 * (2 * i + 1)) =
        3 / 2 * om n ((stO s).1 + 3 * s.2 * i) := by
      intro i
      have : s.1 + s.2 * (2 * i + 1) = 2 * ((stE s).1 + (s.2 - 1) / 2 + s.2 * i) + 1 := by
        rw [e2]; omega
      rw [this, om_succ_odd]
      congr 2
      rw [e3]; omega
    simp_rw [k1, k2, tsum_mul_left]
  · rw [Collatz.L7778.ite_yes h1] at hE
    rw [Collatz.L7778.ite_no (by omega)] at hO
    have k1 : ∀ i : ℕ, om (n + 1) (s.1 + s.2 * (2 * i)) =
        3 / 2 * om n ((stO s).1 + 3 * s.2 * i) := by
      intro i
      have : s.1 + s.2 * (2 * i) = 2 * (s.1 / 2 + s.2 * i) + 1 := by rw [e1]; omega
      rw [this, om_succ_odd]
      congr 2
      rw [e3]; omega
    have k2 : ∀ i : ℕ, om (n + 1) (s.1 + s.2 * (2 * i + 1)) =
        1 / 2 * om n ((stE s).1 + s.2 * i) := by
      intro i
      have : s.1 + s.2 * (2 * i + 1) = 2 * ((stE s).1 + s.2 * i) := by rw [e2]; omega
      rw [this, om_succ_even]
    simp_rw [k1, k2, tsum_mul_left]
    ring

theorem JDlt_eq (n : ℕ) :
    ∀ s : ℕ × ℕ, Valid s →
      JOp^[n] Dlt s = 2 * (s.2 : ℝ) * ∑' j : ℕ, om n (s.1 + s.2 * j) := by
  induction n with
  | zero => intro s h; exact Dlt_eq h
  | succ n ih =>
    intro s h
    rw [Function.iterate_succ_apply']
    have e : ∀ F : ℕ × ℕ → ℝ, JOp F s = (F (stE s) + F (stO s)) / 2 := fun F => rfl
    rw [e, ih _ (stE_valid h), ih _ (stO_valid h), split_sum n h]
    simp only [stE_snd, stO_snd]
    push_cast
    ring

theorem srcTerm_eq (n j : ℕ) : srcTerm n (2 + 3 * j) = om n (2 + 3 * j) := by
  unfold srcTerm om
  rw [Collatz.L7778.ite_yes (by omega)]

theorem srcTerm_nonneg (n m : ℕ) : 0 ≤ srcTerm n m := by
  unfold srcTerm
  split_ifs with h
  · exact om_nonneg n m (by omega)
  · exact le_refl _

theorem srcTerm_support (n : ℕ) : Function.support (srcTerm n) ⊆ Set.range (fun j : ℕ => 2 + 3 * j) := by
  intro m hm
  have h : m % 3 = 2 := by
    by_contra h
    exact hm (by unfold srcTerm; rw [Collatz.L7778.ite_no h])
  exact ⟨m / 3, by simp only; omega⟩

theorem part5 (n : ℕ) : Summable (fun m => |srcTerm n m|) ∧
    (JOp^[n] Dlt) (2, 3) = 6 * ∑' m : ℕ, srcTerm n m := by
  have hv : Valid (2, 3) := ⟨1, le_refl _, by norm_num, by norm_num, by norm_num⟩
  have hg : Function.Injective (fun j : ℕ => 2 + 3 * j) := fun a b h => by
    have h' : 2 + 3 * a = 2 + 3 * b := h
    omega
  refine ⟨?_, ?_⟩
  · refine (hg.summable_iff (f := fun m => |srcTerm n m|) ?_).mp ?_
    · intro m hm
      have : srcTerm n m = 0 := by
        by_contra hne
        exact hm (srcTerm_support n hne)
      simp [this]
    · have := om_summable n 2 3 (by norm_num) (by norm_num)
      refine this.congr (fun j => ?_)
      simp only [Function.comp]
      rw [abs_of_nonneg (srcTerm_nonneg n _), srcTerm_eq]
  · rw [JDlt_eq n _ hv]
    rw [← hg.tsum_eq (srcTerm_support n)]
    simp_rw [srcTerm_eq]
    norm_num

theorem claim : statement := by
  refine ⟨part1, fun n => ⟨root_eq n, root_binom n⟩, ?_, part4, part5⟩
  intro j r hr1 hr2
  have hj : 1 ≤ j := by
    by_contra h
    have : j = 0 := by omega
    subst this
    simp at hr2
    omega
  have hv : Valid (r, 3 ^ j) := ⟨j, hj, rfl, hr1, hr2⟩
  exact ⟨(Dterm_hasSum hv).summable, Jff hv⟩

end Collatz.L7795
