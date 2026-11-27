/-
Collatz/G0Cycles/L893_FoldedConditionalCoarseGain/Proof.lean -- proof of
claim L893.

Wiki claim: wiki/theory/g0_cycles/L893_folded_conditional_coarse_gain (see
Statement.lean for the statement transcription; the card's _proof.md page
carries the prose proof this module renders).

Proof route:

* Carry algebra: the centered identity
  `alpha T(u) + 2^a T(v) = 2 S(uv) - 3D` (`T_cat`, from L889's `S_cat`)
  and the support maximum `S(w) <= Smax` (`S_le_Smax`, from L889's
  `S_bound`).
* Counting one folded difference: a set of distinct carries in `[0, Smax]`
  that are pairwise congruent modulo `D` has at most `J` elements
  (`card_le_of_emod_eq`); since `L0 > 2D` the difference
  `x = f(u) - g(v)` in `(-D, D)` is fixed by its residue modulo `L0`,
  `x = 2 S(uv) mod D` and `D` is odd (`dvd_of_odd_dvd_two_mul`), and the
  carries are injective on labelled pairs (L889's `S_inj`), so each class
  holds at most `J` pairs (`pair_fiber`).
* One coarse output: the quotient-remainder decomposition at width `w`
  puts `(f + y) mod L0` in `[wz, wz + 2w - 1)` for every pair at `z`, so
  at most `2w - 1` difference classes, hence `2wJ` pairs, meet `z`
  (`coarse_fiber`).
* Laws and the circle: the circle convolution of the two uniform laws is
  the law of the folded sum on the product (`conv_law`), whose point
  `fract(X + Y)` is `z(u,v)/2^m` (`fract_int_div`); the counting norm of a
  law is its sum over the support (`lpNorm_law`), and the `l^q` upper and
  lower bounds come from the maximal mass and the support size
  (`lp_upper`, `lp_lower`).
* Labelled operator: Holder on each row (Mathlib's
  `Real.rpow_sum_le_const_mul_sum_rpow_of_nonneg`) and the fiberwise
  resummation in which every left label meets all `Nv` right labels
  (`op_bound`).
* Constants: L889's central entropy estimate gives
  `Nv >= 2^(9A/20)/(a+1)` (`nv_lower`), the strip and `D >= 2^(A-1)` give
  `J < 3 * 2^(3A/8)` (`J_lt`), and `6400 (n+1)^2 <= 2^n` for `n >= 25`
  gives `6w(a+1) <= 2^(A/40)` at `A >= 1024`, `w <= A`
  (`pow_large`, `poly_le`).
* Assembly: `claim` composes the maximal-mass bound, the relative norm
  bound, the strict constant bound, the large-`A` decay and the operator
  estimate.
-/
import Collatz.G0Cycles.L893_FoldedConditionalCoarseGain.Statement
import Collatz.G0Cycles.L889_CentralBalancedCarryEnvelope.Proof

namespace Collatz.L893

open Finset

lemma T_cat {a j K : ℕ} (hj : j ≤ K) {u v : L889.Word a} (hu : L889.wt u = j)
    (hv : L889.wt v = K - j) :
    (3 : ℤ) ^ (K - j) * T u + 2 ^ a * T v =
      2 * (L889.S (L889.cat u v) : ℤ) - 3 * (2 ^ (a + a) - 3 ^ K) := by
  have hS := L889.S_cat u v
  rw [hv] at hS
  have h3 : (3 : ℤ) ^ K = 3 ^ j * 3 ^ (K - j) := by rw [← pow_add, Nat.add_sub_cancel' hj]
  unfold T
  rw [hu, hv, hS, h3, pow_add]
  push_cast
  ring

lemma S_le_Smax {L K : ℕ} (hK : K ≤ L) (w : L889.Word L) (hw : L889.wt w = K) :
    (L889.S w : ℤ) ≤ 2 ^ (L - K) * (3 ^ K - 2 ^ K) := by
  have hb := L889.S_bound L w
  rw [hw] at hb
  have hL : (2 : ℕ) ^ L = 2 ^ K * 2 ^ (L - K) := by rw [← pow_add, Nat.add_sub_cancel' hK]
  rw [hL] at hb
  have h1 : L889.S w + 2 ^ K * 2 ^ (L - K) ≤ 2 ^ (L - K) * 3 ^ K := by
    apply Nat.le_of_mul_le_mul_left _ (show 0 < 2 ^ K by positivity)
    calc 2 ^ K * (L889.S w + 2 ^ K * 2 ^ (L - K)) ≤ 2 ^ K * 2 ^ (L - K) * 3 ^ K := hb
      _ = _ := by ring
  have h2 : (L889.S w : ℤ) + 2 ^ K * 2 ^ (L - K) ≤ 2 ^ (L - K) * 3 ^ K := by exact_mod_cast h1
  linarith

lemma card_le_of_emod_eq {β : Type*} (s : Finset β) (F : β → ℤ) {D N : ℤ} (hD : 0 < D)
    (hN : 0 ≤ N) (hinj : Set.InjOn F s) (hr : ∀ b ∈ s, 0 ≤ F b ∧ F b ≤ N)
    (hc : ∀ b ∈ s, ∀ b' ∈ s, F b % D = F b' % D) : (s.card : ℤ) ≤ N / D + 1 := by
  have h := card_le_card_of_injOn (fun b => F b / D) (s := s) (t := Icc 0 (N / D)) ?_ ?_
  · rw [Int.card_Icc] at h
    have h0 : 0 ≤ N / D + 1 - 0 := by have := Int.ediv_nonneg hN hD.le; omega
    have h' : ((s.card : ℕ) : ℤ) ≤ ((N / D + 1 - 0).toNat : ℤ) := by exact_mod_cast h
    rw [Int.toNat_of_nonneg h0] at h'
    linarith
  · intro b hb
    rw [mem_coe] at hb
    rw [mem_coe, mem_Icc]
    exact ⟨Int.ediv_nonneg (hr b hb).1 hD.le, Int.ediv_le_ediv hD (hr b hb).2⟩
  · intro b hb b' hb' hbb
    apply hinj hb hb'
    have e1 := Int.emod_def (F b) D
    have e2 := Int.emod_def (F b') D
    simp only at hbb
    rw [hc b hb b' hb', e2, hbb] at e1
    linarith

lemma dvd_of_odd_dvd_two_mul {D x : ℤ} (hD : Odd D) (h : D ∣ 2 * x) : D ∣ x := by
  obtain ⟨k, hk⟩ := hD
  have hc : IsCoprime D 2 := ⟨1, -k, by rw [hk]; ring⟩
  exact hc.dvd_of_dvd_mul_left h

/-- Fixed folded difference class: at most `J` labelled pairs. -/
lemma pair_fiber {a K j : ℕ} (hj : j ≤ K) (hK : K ≤ a + a) {D : ℤ} (hD : 0 < D)
    (hDodd : Odd D) {U V : Finset (L889.Word a)} (hU : ∀ u ∈ U, L889.wt u = j)
    (hV : ∀ v ∈ V, L889.wt v = K - j) {f g : L889.Word a → ℤ}
    (hf : ∀ u, 0 ≤ f u ∧ f u < D) (hg : ∀ v, 0 ≤ g v ∧ g v < D)
    (hfg : ∀ u ∈ U, ∀ v ∈ V, (f u - g v) % D = (2 * (L889.S (L889.cat u v) : ℤ)) % D)
    {L0 : ℤ} (hL : 2 * D < L0) (c : ℤ) :
    (((U ×ˢ V).filter fun p => (f p.1 - g p.2) % L0 = c % L0).card : ℤ) ≤
      2 ^ (a + a - K) * (3 ^ K - 2 ^ K) / D + 1 := by
  have hwt : ∀ p ∈ U ×ˢ V, L889.wt (L889.cat p.1 p.2) = K := by
    intro p hp
    rw [mem_product] at hp
    rw [L889.wt_cat, hU _ hp.1, hV _ hp.2]; omega
  apply card_le_of_emod_eq _ (fun p => (L889.S (L889.cat p.1 p.2) : ℤ)) hD
  · exact mul_nonneg (by positivity) (sub_nonneg.2 (pow_le_pow_left₀ (by norm_num) (by norm_num) K))
  · intro p hp p' hp' hpp
    rw [mem_coe, mem_filter] at hp hp'
    have hw : L889.wt (L889.cat p.1 p.2) = L889.wt (L889.cat p'.1 p'.2) := by
      rw [hwt p hp.1, hwt p' hp'.1]
    have := L889.S_inj _ _ _ hw (by simp only at hpp; exact_mod_cast hpp)
    have e1 := congrArg L889.lft this
    have e2 := congrArg L889.rgt this
    rw [L889.lft_cat, L889.lft_cat] at e1
    rw [L889.rgt_cat, L889.rgt_cat] at e2
    exact Prod.ext e1 e2
  · intro p hp
    rw [mem_filter] at hp
    exact ⟨Nat.cast_nonneg _, S_le_Smax hK _ (hwt p hp.1)⟩
  · intro p hp p' hp'
    rw [mem_filter, mem_product] at hp hp'
    have hx : f p.1 - g p.2 = f p'.1 - g p'.2 := by
      have hm : (f p.1 - g p.2) % L0 = (f p'.1 - g p'.2) % L0 := by rw [hp.2, hp'.2]
      have hdv : L0 ∣ (f p'.1 - g p'.2) - (f p.1 - g p.2) := Int.ModEq.dvd hm
      have h0 := Int.eq_zero_of_abs_lt_dvd hdv (by
        have := hf p.1; have := hf p'.1; have := hg p.2; have := hg p'.2
        rw [abs_lt]; constructor <;> linarith)
      linarith
    have h1 := hfg _ hp.1.1 _ hp.1.2
    have h2 := hfg _ hp'.1.1 _ hp'.1.2
    rw [hx, h2] at h1
    have hdv : D ∣ 2 * ((L889.S (L889.cat p.1 p.2) : ℤ) - L889.S (L889.cat p'.1 p'.2)) := by
      have := Int.ModEq.dvd h1
      rw [mul_sub]; exact this
    have := dvd_of_odd_dvd_two_mul hDodd hdv
    exact (Int.ModEq.symm ((Int.modEq_iff_dvd).2 this))

/-- One coarse output: at most `2w - 1` folded difference classes, hence `2wJ` pairs. -/
lemma coarse_fiber {a K j : ℕ} (hj : j ≤ K) (hK : K ≤ a + a) {D : ℤ} (hD : 0 < D)
    (hDodd : Odd D) {U V : Finset (L889.Word a)} (hU : ∀ u ∈ U, L889.wt u = j)
    (hV : ∀ v ∈ V, L889.wt v = K - j) {f g : L889.Word a → ℤ}
    (hf : ∀ u, 0 ≤ f u ∧ f u < D) (hg : ∀ v, 0 ≤ g v ∧ g v < D)
    (hfg : ∀ u ∈ U, ∀ v ∈ V, (f u - g v) % D = (2 * (L889.S (L889.cat u v) : ℤ)) % D)
    {w : ℤ} (hw : 0 < w) (m : ℕ) {L0 : ℤ} (hL0 : L0 = w * 2 ^ m) (hL : 2 * D < L0) (z0 : ℤ) :
    (((U ×ˢ V).filter fun p => (f p.1 / w + (-g p.2) % L0 / w) % 2 ^ m = z0).card : ℤ) ≤
      2 * w * (2 ^ (a + a - K) * (3 ^ K - 2 ^ K) / D + 1) := by
  have hsub : ((U ×ˢ V).filter fun p => (f p.1 / w + (-g p.2) % L0 / w) % 2 ^ m = z0) ⊆
      (range (2 * w - 1).toNat).biUnion fun r =>
        (U ×ˢ V).filter fun p => (f p.1 - g p.2) % L0 = (w * z0 + r) % L0 := by
    intro p hp
    rw [mem_filter] at hp
    rw [mem_biUnion]
    have e1 := Int.emod_def (f p.1) w
    have e2 := Int.emod_def ((-g p.2) % L0) w
    have e3 := Int.emod_def (-g p.2) L0
    have e4 := Int.emod_def (f p.1 / w + (-g p.2) % L0 / w) (2 ^ m)
    rw [hp.2] at e4
    have r1 := Int.emod_nonneg (f p.1) hw.ne'
    have r2 := Int.emod_lt_of_pos (f p.1) hw
    have r3 := Int.emod_nonneg ((-g p.2) % L0) hw.ne'
    have r4 := Int.emod_lt_of_pos ((-g p.2) % L0) hw
    refine ⟨(f p.1 % w + (-g p.2) % L0 % w).toNat, ?_, ?_⟩
    · rw [mem_range]; omega
    · rw [mem_filter]
      refine ⟨hp.1, ?_⟩
      rw [Int.toNat_of_nonneg (by omega)]
      refine (Int.modEq_iff_dvd).2 ⟨-((f p.1 / w + (-g p.2) % L0 / w) / 2 ^ m + (-g p.2) / L0), ?_⟩
      linear_combination w * e4 + e1 + e2 + e3 + ((f p.1 / w + (-g p.2) % L0 / w) / 2 ^ m) * hL0
  have hS0 : (0 : ℤ) ≤ 2 ^ (a + a - K) * (3 ^ K - 2 ^ K) :=
    mul_nonneg (by positivity) (sub_nonneg.2 (pow_le_pow_left₀ (by norm_num) (by norm_num) K))
  have hJ0 := Int.ediv_nonneg hS0 hD.le
  have h1 := (card_le_card hsub).trans card_biUnion_le
  have h2 : ((∑ r ∈ range (2 * w - 1).toNat,
      ((U ×ˢ V).filter fun p => (f p.1 - g p.2) % L0 = (w * z0 + r) % L0).card : ℕ) : ℤ) ≤
      ∑ _r ∈ range (2 * w - 1).toNat, (2 ^ (a + a - K) * (3 ^ K - 2 ^ K) / D + 1) := by
    push_cast
    exact sum_le_sum fun r _ => pair_fiber hj hK hD hDodd hU hV hf hg hfg hL _
  rw [sum_const, card_range, nsmul_eq_mul] at h2
  have h3 : (((2 * w - 1).toNat : ℕ) : ℤ) = 2 * w - 1 := Int.toNat_of_nonneg (by omega)
  rw [h3] at h2
  calc (((U ×ˢ V).filter fun p => (f p.1 / w + (-g p.2) % L0 / w) % 2 ^ m = z0).card : ℤ)
      ≤ _ := by exact_mod_cast h1
    _ ≤ _ := h2
    _ ≤ _ := by nlinarith

lemma law_nonneg {β : Type*} (s : Finset β) (f : β → ℚ) (x : ℚ) : 0 ≤ law s f x := by
  unfold law; positivity

lemma law_eq_zero {β : Type*} (s : Finset β) (f : β → ℚ) {x : ℚ} (hx : x ∉ s.image f) :
    law s f x = 0 := by
  unfold law
  rw [filter_eq_empty_iff.2 fun b hb hfb => hx (mem_image.2 ⟨b, hb, hfb⟩), card_empty]
  simp

lemma sum_law {β : Type*} (s : Finset β) (hs : s.Nonempty) (f : β → ℚ) :
    ∑ x ∈ s.image f, law s f x = 1 := by
  unfold law
  rw [← Finset.sum_div, ← Nat.cast_sum, ← card_eq_sum_card_image]
  exact div_self (by exact_mod_cast hs.card_pos.ne')

lemma law_eq_sum {β : Type*} (s : Finset β) (f : β → ℚ) (x : ℚ) :
    law s f x = ∑ b ∈ s, if f b = x then (1 : ℝ) / s.card else 0 := by
  unfold law
  rw [card_filter, Nat.cast_sum, sum_div]
  refine sum_congr rfl fun b _ => ?_
  split_ifs <;> simp

/-- The circle convolution of the two uniform laws is the law of the folded sum
under the product measure. -/
lemma conv_law {β γ : Type*} (s : Finset β) (t : Finset γ) (X : β → ℚ) (Y : γ → ℚ) (z : ℚ) :
    conv (law s X) (law t Y) z = law (s ×ˢ t) (fun p => Int.fract (X p.1 + Y p.2)) z := by
  unfold conv
  have hin : ∀ x, (∑ᶠ y : ℚ, if Int.fract (x + y) = z then law s X x * law t Y y else 0) =
      ∑ y ∈ t.image Y, if Int.fract (x + y) = z then law s X x * law t Y y else 0 := by
    intro x
    apply finsum_eq_finsetSum_of_support_subset
    intro y hy
    rw [Function.mem_support] at hy
    rw [mem_coe]
    by_contra hny
    apply hy
    rw [law_eq_zero t Y hny]; simp
  simp_rw [hin]
  rw [finsum_eq_finsetSum_of_support_subset _ (s := s.image X) ?_]
  · have hR : law (s ×ˢ t) (fun p => Int.fract (X p.1 + Y p.2)) z =
        ∑ b ∈ s, ∑ c ∈ t,
          (if Int.fract (X b + Y c) = z then (1 : ℝ) / (s.card * t.card) else 0) := by
      rw [law_eq_sum, sum_product, card_product]; push_cast; rfl
    rw [hR]
    have h1 : ∀ b, (∑ c ∈ t,
        (if Int.fract (X b + Y c) = z then (1 : ℝ) / (s.card * t.card) else 0)) =
        ∑ y ∈ t.image Y, (t.filter fun c => Y c = y).card •
          (if Int.fract (X b + y) = z then (1 : ℝ) / (s.card * t.card) else 0) :=
      fun b => sum_comp (fun y => if Int.fract (X b + y) = z then
        (1 : ℝ) / (s.card * t.card) else 0) Y
    rw [sum_congr rfl fun b _ => h1 b]
    rw [sum_comp (fun x => ∑ y ∈ t.image Y, (t.filter fun c => Y c = y).card •
      (if Int.fract (x + y) = z then (1 : ℝ) / (s.card * t.card) else 0)) X]
    refine sum_congr rfl fun x _ => ?_
    rw [smul_sum]
    refine sum_congr rfl fun y _ => ?_
    unfold law
    split_ifs
    · simp only [nsmul_eq_mul]; ring
    · simp
  · intro x hx
    rw [Function.mem_support] at hx
    rw [mem_coe]
    by_contra hnx
    apply hx
    refine sum_eq_zero fun y _ => ?_
    rw [law_eq_zero s X hnx]; simp

lemma lpNorm_law {β : Type*} (s : Finset β) (f : β → ℚ) {q : ℝ} (hq : 0 < q) :
    lpNorm (law s f) q = (∑ x ∈ s.image f, law s f x ^ q) ^ (1 / q) := by
  unfold lpNorm
  rw [finsum_eq_finsetSum_of_support_subset _ (s := s.image f) ?_]
  · congr 1
    refine sum_congr rfl fun x _ => ?_
    rw [Real.norm_of_nonneg (law_nonneg s f x)]
  · intro x hx
    rw [Function.mem_support] at hx
    rw [mem_coe]
    by_contra hnx
    apply hx
    rw [law_eq_zero s f hnx, norm_zero, Real.zero_rpow hq.ne']

lemma lp_upper {β : Type*} (s : Finset β) (hs : s.Nonempty) (f : β → ℚ) (c : ℝ)
    (hc : ∀ x, ((s.filter fun b => f b = x).card : ℝ) ≤ c) (q : ℝ) (hq : 1 < q) :
    (∑ x ∈ s.image f, law s f x ^ q) ^ (1 / q) ≤ (c / s.card) ^ (1 / (q / (q - 1))) := by
  have hsc : (0 : ℝ) < s.card := by exact_mod_cast hs.card_pos
  have hc0 : 0 ≤ c := le_trans (Nat.cast_nonneg _) (hc 0)
  have hlawc : ∀ x, law s f x ≤ c / s.card := fun x => by
    unfold law; exact div_le_div_of_nonneg_right (hc x) hsc.le
  have hsum : ∑ x ∈ s.image f, law s f x ^ q ≤ (c / s.card) ^ (q - 1) := by
    calc ∑ x ∈ s.image f, law s f x ^ q
        = ∑ x ∈ s.image f, law s f x * law s f x ^ (q - 1) := by
          refine sum_congr rfl (fun x _ => ?_)
          rw [← Real.rpow_one_add' (law_nonneg s f x) (by linarith)]; congr 1; ring
      _ ≤ ∑ x ∈ s.image f, law s f x * (c / s.card) ^ (q - 1) := by
          refine sum_le_sum (fun x _ => ?_)
          exact mul_le_mul_of_nonneg_left
            (Real.rpow_le_rpow (law_nonneg s f x) (hlawc x) (by linarith)) (law_nonneg s f x)
      _ = (c / s.card) ^ (q - 1) := by rw [← sum_mul, sum_law s hs f, one_mul]
  calc (∑ x ∈ s.image f, law s f x ^ q) ^ (1 / q) ≤ ((c / s.card) ^ (q - 1)) ^ (1 / q) :=
        Real.rpow_le_rpow (sum_nonneg (fun x _ => Real.rpow_nonneg (law_nonneg s f x) _)) hsum
          (by have : 0 < q := by linarith
              positivity)
    _ = _ := by rw [← Real.rpow_mul (by positivity), L889.exp_eq q hq]

lemma lp_lower {β : Type*} (s : Finset β) (hs : s.Nonempty) (f : β → ℚ) (n : ℝ)
    (hn : ((s.image f).card : ℝ) ≤ n) (q : ℝ) (hq : 1 < q) :
    (1 / n) ^ (1 / (q / (q - 1))) ≤ (∑ x ∈ s.image f, law s f x ^ q) ^ (1 / q) := by
  set I := s.image f with hIdef
  have hI : (0 : ℝ) < I.card := by exact_mod_cast (hs.image f).card_pos
  have hn0 : 0 < n := lt_of_lt_of_le hI hn
  have hm := Real.rpow_arith_mean_le_arith_mean_rpow I (fun _ => 1 / (I.card : ℝ)) (law s f)
    (fun _ _ => by positivity) (by rw [sum_const, nsmul_eq_mul]; field_simp)
    (fun x _ => law_nonneg s f x) hq.le
  rw [← mul_sum, ← mul_sum, hIdef, sum_law s hs f, mul_one, ← hIdef] at hm
  have hq0 : 0 < q := by linarith
  have h2 : (1 / (I.card : ℝ)) ^ (q - 1) ≤ ∑ x ∈ I, law s f x ^ q := by
    have e : (1 / (I.card : ℝ)) ^ q = (1 / (I.card : ℝ)) * (1 / (I.card : ℝ)) ^ (q - 1) := by
      rw [← Real.rpow_one_add' (by positivity) (by linarith)]; congr 1; ring
    rw [e] at hm
    exact le_of_mul_le_mul_left hm (by positivity)
  have he : 0 ≤ 1 / (q / (q - 1)) := by
    have : 0 < q - 1 := by linarith
    positivity
  calc (1 / n) ^ (1 / (q / (q - 1))) ≤ (1 / (I.card : ℝ)) ^ (1 / (q / (q - 1))) :=
        Real.rpow_le_rpow (by positivity) (one_div_le_one_div_of_le hI hn) he
    _ = ((1 / (I.card : ℝ)) ^ (q - 1)) ^ (1 / q) := by
        rw [← Real.rpow_mul (by positivity), L889.exp_eq q hq]
    _ ≤ _ := Real.rpow_le_rpow (by positivity) h2 (by positivity)

/-- Row-wise Holder for a labelled operator whose fibers have at most `c` labels. -/
lemma op_bound {ι κ : Type*} [DecidableEq κ] (P : Finset ι) (zf : ι → κ) (H : ι → ℂ)
    (G : ι → ℝ) (hHG : ∀ p ∈ P, ‖H p‖ ≤ G p) (c : ℝ) (N : ℕ)
    (hc : ∀ z, ((P.filter fun p => zf p = z).card : ℝ) ≤ c) (q : ℝ) (hq : 1 < q) :
    lpNorm (fun z => ((N : ℂ))⁻¹ * ∑ p ∈ P.filter (fun p => zf p = z), H p) q ≤
      (c ^ (q - 1) * ((N : ℝ)⁻¹) ^ q * ∑ p ∈ P, G p ^ q) ^ (1 / q) := by
  have hq0 : 0 < q := by linarith
  have hG0 : ∀ p ∈ P, 0 ≤ G p := fun p hp => (norm_nonneg _).trans (hHG p hp)
  unfold lpNorm
  rw [finsum_eq_finsetSum_of_support_subset _ (s := P.image zf) ?_]
  · apply Real.rpow_le_rpow (sum_nonneg fun z _ => by positivity) _ (by positivity)
    calc ∑ z ∈ P.image zf, ‖((N : ℂ))⁻¹ * ∑ p ∈ P.filter (fun p => zf p = z), H p‖ ^ q
        ≤ ∑ z ∈ P.image zf, c ^ (q - 1) * ((N : ℝ)⁻¹) ^ q *
            ∑ p ∈ P.filter (fun p => zf p = z), G p ^ q := by
          refine sum_le_sum fun z _ => ?_
          have hG0z : ∀ p ∈ P.filter (fun p => zf p = z), 0 ≤ G p :=
            fun p hp => hG0 p (mem_filter.1 hp).1
          have e1 : ‖((N : ℂ))⁻¹ * ∑ p ∈ P.filter (fun p => zf p = z), H p‖ ≤
              (N : ℝ)⁻¹ * ∑ p ∈ P.filter (fun p => zf p = z), G p := by
            rw [norm_mul, norm_inv, Complex.norm_natCast]
            exact mul_le_mul_of_nonneg_left ((norm_sum_le _ _).trans
              (sum_le_sum fun p hp => hHG p (mem_filter.1 hp).1)) (by positivity)
          have e2 := Real.rpow_sum_le_const_mul_sum_rpow_of_nonneg
            (P.filter fun p => zf p = z) hq.le hG0z
          have e3 : ((P.filter fun p => zf p = z).card : ℝ) ^ (q - 1) ≤ c ^ (q - 1) :=
            Real.rpow_le_rpow (by positivity) (hc z) (by linarith)
          calc _ ≤ ((N : ℝ)⁻¹ * ∑ p ∈ P.filter (fun p => zf p = z), G p) ^ q :=
                Real.rpow_le_rpow (norm_nonneg _) e1 hq0.le
            _ = ((N : ℝ)⁻¹) ^ q * (∑ p ∈ P.filter (fun p => zf p = z), G p) ^ q :=
                Real.mul_rpow (by positivity) (sum_nonneg hG0z)
            _ ≤ ((N : ℝ)⁻¹) ^ q * (((P.filter fun p => zf p = z).card : ℝ) ^ (q - 1) *
                  ∑ p ∈ P.filter (fun p => zf p = z), G p ^ q) :=
                mul_le_mul_of_nonneg_left e2 (by positivity)
            _ ≤ ((N : ℝ)⁻¹) ^ q * (c ^ (q - 1) *
                  ∑ p ∈ P.filter (fun p => zf p = z), G p ^ q) :=
                mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_right e3
                  (sum_nonneg fun p hp => Real.rpow_nonneg (hG0z p hp) _)) (by positivity)
            _ = _ := by ring
      _ = c ^ (q - 1) * ((N : ℝ)⁻¹) ^ q * ∑ p ∈ P, G p ^ q := by
          rw [← mul_sum, sum_fiberwise_of_maps_to (fun p hp => mem_image_of_mem zf hp)]
  · intro z hz
    rw [Function.mem_support] at hz
    rw [mem_coe]
    by_contra hnz
    apply hz
    have : P.filter (fun p => zf p = z) = ∅ :=
      filter_eq_empty_iff.2 fun p hp hpz => hnz (hpz ▸ mem_image_of_mem zf hp)
    show ‖((N : ℂ))⁻¹ * ∑ p ∈ P.filter (fun p => zf p = z), H p‖ ^ q = 0
    rw [this, sum_empty, mul_zero, norm_zero, Real.zero_rpow hq0.ne']

lemma fract_int_div (n : ℤ) (m : ℕ) :
    Int.fract ((n : ℚ) / 2 ^ m) = ((n % 2 ^ m : ℤ) : ℚ) / 2 ^ m := by
  rw [Int.fract_eq_iff]
  have hM : (0 : ℚ) < 2 ^ m := by positivity
  have h0 := Int.emod_nonneg n (show (2 : ℤ) ^ m ≠ 0 by positivity)
  have h1 := Int.emod_lt_of_pos n (show (0 : ℤ) < 2 ^ m by positivity)
  refine ⟨div_nonneg (by exact_mod_cast h0) hM.le, ?_, n / 2 ^ m, ?_⟩
  · rw [div_lt_one hM]; exact_mod_cast h1
  · rw [Int.emod_def]; push_cast; field_simp; ring

lemma le_two_rpow {X y : ℝ} (hX : 0 < X) (h : Real.log X ≤ y * Real.log 2) :
    X ≤ (2 : ℝ) ^ y := by
  rw [← Real.log_le_log_iff hX (by positivity), Real.log_rpow (by norm_num)]
  exact h

/-- `Nv >= 2^(9A/20)/(a+1)` from L889's central entropy estimate. -/
lemma nv_lower (a K : ℕ) (ha : 16 ≤ a) (h1 : 8 * a < 7 * K) (h3 : 11 * K < 14 * a) :
    (2 : ℝ) ^ (9 * ((a + a : ℕ) : ℝ) / 20) ≤ ((a : ℝ) + 1) * a.choose (K - K / 2) := by
  have hE := L889.entropy a (K - K / 2) (by omega) (by omega) (by omega)
  have h47 : 47 * Real.log 2 ≤ 30 * Real.log 3 := by
    have := Real.log_le_log (by positivity) (show (2 : ℝ) ^ 47 ≤ 3 ^ 30 by norm_num)
    rw [Real.log_pow, Real.log_pow] at this; push_cast at this; linarith
  have hC : (0 : ℝ) < a.choose (K - K / 2) := by exact_mod_cast Nat.choose_pos (by omega)
  apply L889.two_rpow_le (by positivity)
  have ha0 : (0 : ℝ) ≤ a := Nat.cast_nonneg a
  push_cast
  nlinarith [mul_le_mul_of_nonneg_left h47 ha0]

/-- `J < 3 * 2^(3A/8)` from `Smax < 2^(A-K) 3^K`, `D >= 2^(A-1)` and the strip. -/
lemma J_lt (a K : ℕ) (hK : K ≤ a + a) (h1 : 1 ≤ a)
    (hlogK : (K : ℝ) * Real.log 3 < ((a + a : ℕ) : ℝ) * Real.log 2)
    (hD : (2 : ℤ) ^ (a + a - 1) ≤ 2 ^ (a + a) - 3 ^ K) :
    ((2 ^ (a + a - K) * (3 ^ K - 2 ^ K) / (2 ^ (a + a) - 3 ^ K) + 1 : ℤ) : ℝ) <
      3 * (2 : ℝ) ^ (3 * ((a + a : ℕ) : ℝ) / 8) := by
  set D : ℤ := 2 ^ (a + a) - 3 ^ K with hDdef
  set Smax : ℤ := 2 ^ (a + a - K) * (3 ^ K - 2 ^ K) with hSdef
  set Q : ℤ := Smax / D with hQ
  have hDpos : 0 < D := lt_of_lt_of_le (by positivity) hD
  have hS0 : 0 ≤ Smax :=
    mul_nonneg (by positivity) (sub_nonneg.2 (pow_le_pow_left₀ (by norm_num) (by norm_num) K))
  have hQ0 : 0 ≤ Q := Int.ediv_nonneg hS0 hDpos.le
  have hQD : Q * D ≤ Smax := Int.ediv_mul_le Smax hDpos.ne'
  have hA : (2 : ℤ) ^ (a + a) = 2 * 2 ^ (a + a - 1) := by
    rw [← pow_succ']; congr 1; omega
  have hAK : (2 : ℤ) ^ (a + a) = 2 ^ K * 2 ^ (a + a - K) := by
    rw [← pow_add]; congr 1; omega
  have hmain : Q * 2 ^ K < 2 * 3 ^ K := by
    have h2 : Q * 2 ^ (a + a - 1) ≤ Q * D := mul_le_mul_of_nonneg_left hD hQ0
    have h3 : Smax < 2 ^ (a + a - K) * 3 ^ K := by
      rw [hSdef, mul_sub]
      have : (0 : ℤ) < 2 ^ (a + a - K) * 2 ^ K := by positivity
      linarith
    have h4 : Q * 2 ^ (a + a - 1) < 2 ^ (a + a - K) * 3 ^ K := by linarith
    have hP : (0 : ℤ) < 2 ^ (a + a - 1) := by positivity
    have h5 : (Q * 2 ^ K) * 2 ^ (a + a - 1) < (2 * 3 ^ K) * 2 ^ (a + a - 1) := by
      have := mul_lt_mul_of_pos_left h4 (show (0 : ℤ) < 2 ^ K by positivity)
      calc (Q * 2 ^ K) * 2 ^ (a + a - 1) = 2 ^ K * (Q * 2 ^ (a + a - 1)) := by ring
        _ < 2 ^ K * (2 ^ (a + a - K) * 3 ^ K) := this
        _ = 3 ^ K * (2 ^ K * 2 ^ (a + a - K)) := by ring
        _ = 3 ^ K * (2 * 2 ^ (a + a - 1)) := by rw [← hAK, hA]
        _ = _ := by ring
    exact lt_of_mul_lt_mul_right h5 hP.le
  set E : ℝ := (2 : ℝ) ^ (3 * ((a + a : ℕ) : ℝ) / 8) with hE
  have h35 : 5 * Real.log 3 ≤ 8 * Real.log 2 := by
    have := Real.log_le_log (by positivity) (show ((3 : ℝ) ^ 5) ≤ (2 : ℝ) ^ 8 by norm_num)
    rw [Real.log_pow, Real.log_pow] at this; push_cast at this; linarith
  have h3K : (3 : ℝ) ^ K ≤ 2 ^ K * E := by
    have h := le_two_rpow (show (0 : ℝ) < 3 ^ K by positivity)
      (y := (K : ℝ) + 3 * ((a + a : ℕ) : ℝ) / 8) (by
        rw [Real.log_pow]
        have hK0 : (0 : ℝ) ≤ K := Nat.cast_nonneg K
        nlinarith [mul_le_mul_of_nonneg_left h35 hK0])
    rw [Real.rpow_add (by norm_num), Real.rpow_natCast] at h
    exact h
  have hmainR : (Q : ℝ) * 2 ^ K < 2 * 3 ^ K := by exact_mod_cast hmain
  have hQE : (Q : ℝ) < 2 * E := by
    have h2K : (0 : ℝ) < 2 ^ K := by positivity
    have : (Q : ℝ) * 2 ^ K < (2 * E) * 2 ^ K := by nlinarith
    exact lt_of_mul_lt_mul_right this h2K.le
  have hE1 : 1 ≤ E := Real.one_le_rpow (by norm_num) (by positivity)
  push_cast
  linarith

lemma pow_large : ∀ n : ℕ, 25 ≤ n → 6400 * (n + 1) ^ 2 ≤ 2 ^ n := by
  intro n hn
  induction n, hn using Nat.le_induction with
  | base => norm_num
  | succ n hn ih => rw [pow_succ 2 n]; nlinarith

/-- For `A >= 1024` and `w <= A`, `6w(a+1) <= 2^(A/40)`. -/
lemma poly_le (a w : ℕ) (hA : 1024 ≤ a + a) (hw : w ≤ a + a) :
    6 * (w : ℝ) * ((a : ℝ) + 1) ≤ (2 : ℝ) ^ (((a + a : ℕ) : ℝ) / 40) := by
  set n := (a + a) / 40 with hn
  have hn25 : 25 ≤ n := by omega
  have h1 := pow_large n hn25
  have h2 : 6 * w * (a + 1) ≤ 2 ^ n := by
    have h40 : a + a < 40 * (n + 1) := by omega
    have hsq : (a + a) * (a + a) ≤ (40 * (n + 1)) * (40 * (n + 1)) :=
      Nat.mul_le_mul h40.le h40.le
    nlinarith [Nat.mul_le_mul_right (a + 1) hw]
  calc 6 * (w : ℝ) * ((a : ℝ) + 1) = ((6 * w * (a + 1) : ℕ) : ℝ) := by push_cast; ring
    _ ≤ ((2 ^ n : ℕ) : ℝ) := by exact_mod_cast h2
    _ = (2 : ℝ) ^ (n : ℝ) := by rw [Real.rpow_natCast]; push_cast; rfl
    _ ≤ _ := Real.rpow_le_rpow_of_exponent_le (by norm_num) (by
        rw [le_div_iff₀ (by norm_num)]
        exact_mod_cast (show n * 40 ≤ a + a by omega))

theorem claim : statement := by
  intro a K hA h47 hlog hDle A D j α Nv V Smax J U hUne hUsub f g t m ht hm w L0 hL X Y μ ν zc B
  have ha16 : 16 ≤ a := by omega
  have hAr : (A : ℝ) = (a : ℝ) + a := by show ((a + a : ℕ) : ℝ) = _; push_cast; ring
  obtain ⟨hF1, hD3, hF3⟩ := L889.strip_facts a K ha16 h47 hlog
  have hj : j ≤ K := Nat.div_le_self K 2
  have hKA : K ≤ a + a := by omega
  have hDpos : 0 < D := lt_of_lt_of_le (by positivity) hDle
  have hDodd : Odd D := by
    show Odd ((2 : ℤ) ^ (a + a) - 3 ^ K)
    exact Even.sub_odd (even_two.pow_of_ne_zero (by omega)) (Odd.pow ⟨1, by norm_num⟩)
  have hU : ∀ u ∈ U, L889.wt u = j := fun u hu => (mem_filter.1 (hUsub hu)).2
  have hV : ∀ v ∈ V, L889.wt v = K - j := fun v hv => (mem_filter.1 hv).2
  have hf : ∀ u, 0 ≤ f u ∧ f u < D :=
    fun u => ⟨Int.emod_nonneg _ hDpos.ne', Int.emod_lt_of_pos _ hDpos⟩
  have hg : ∀ v, 0 ≤ g v ∧ g v < D :=
    fun v => ⟨Int.emod_nonneg _ hDpos.ne', Int.emod_lt_of_pos _ hDpos⟩
  have hfg : ∀ u ∈ U, ∀ v ∈ V,
      (f u - g v) % D = (2 * (L889.S (L889.cat u v) : ℤ)) % D := by
    intro u hu v hv
    have e := T_cat hj (hU u hu) (hV v hv)
    have h1 : f u - g v ≡ α * T u - (-(2 ^ a)) * T v [ZMOD D] :=
      Int.ModEq.sub (Int.mod_modEq _ _) (Int.mod_modEq _ _)
    refine h1.trans ((Int.modEq_iff_dvd).2 ⟨3, ?_⟩)
    show 2 * (L889.S (L889.cat u v) : ℤ) - ((3 : ℤ) ^ (K - j) * T u - (-(2 ^ a)) * T v) =
      (2 ^ (a + a) - 3 ^ K) * 3
    linear_combination -e
  have hwpos : (0 : ℤ) < w := by positivity
  have hJdef : J = 2 ^ (a + a - K) * (3 ^ K - 2 ^ K) / D + 1 := rfl
  have hS0 : (0 : ℤ) ≤ 2 ^ (a + a - K) * (3 ^ K - 2 ^ K) :=
    mul_nonneg (by positivity) (sub_nonneg.2 (pow_le_pow_left₀ (by norm_num) (by norm_num) K))
  have hJpos : (0 : ℝ) < J := by
    have := Int.ediv_nonneg hS0 hDpos.le
    have : (0 : ℤ) < J := by rw [hJdef]; omega
    exact_mod_cast this
  have hcoarse : ∀ z0, (((U ×ˢ V).filter fun p => zc p.1 p.2 = z0).card : ℝ) ≤
      2 * (w : ℝ) * (J : ℝ) := by
    intro z0
    have := coarse_fiber hj hKA hDpos hDodd hU hV hf hg hfg hwpos m rfl hL z0
    rw [← hJdef] at this
    exact_mod_cast this
  have hNv : 0 < Nv := Nat.choose_pos (by omega)
  have hNvr : (0 : ℝ) < Nv := by exact_mod_cast hNv
  have hVc : V.card = Nv := L889.card_half a (K - j)
  have hPc : ((U ×ˢ V).card : ℝ) = U.card * Nv := by
    rw [card_product, hVc]; push_cast; rfl
  have hUc : (0 : ℝ) < U.card := by exact_mod_cast hUne.card_pos
  have hPne : (U ×ˢ V).Nonempty := by
    rw [← card_pos]; have : (0 : ℝ) < (U ×ˢ V).card := by rw [hPc]; positivity
    exact_mod_cast this
  set φ : L889.Word a × L889.Word a → ℚ := fun p => Int.fract (X p.1 + Y p.2) with hφdef
  have hconv : conv μ ν = law (U ×ˢ V) φ := funext (conv_law U V X Y)
  have hφ : ∀ p, φ p = ((zc p.1 p.2 : ℤ) : ℚ) / 2 ^ m := by
    intro p
    have e : X p.1 + Y p.2 = ((f p.1 / (w : ℤ) + (-g p.2) % L0 / (w : ℤ) : ℤ) : ℚ) / 2 ^ m := by
      simp only [X, Y]; push_cast; ring
    show Int.fract (X p.1 + Y p.2) = _
    rw [e, fract_int_div]
  have hfib : ∀ x, (((U ×ˢ V).filter fun p => φ p = x).card : ℝ) ≤ 2 * (w : ℝ) * (J : ℝ) := by
    intro x
    by_cases hne : ((U ×ˢ V).filter fun p => φ p = x).Nonempty
    · obtain ⟨p0, hp0⟩ := hne
      refine le_trans ?_ (hcoarse (zc p0.1 p0.2))
      exact_mod_cast card_le_card (fun p hp => by
        rw [mem_filter] at hp hp0 ⊢
        refine ⟨hp.1, ?_⟩
        have h := hp.2.trans hp0.2.symm
        rw [hφ, hφ] at h
        exact_mod_cast (div_left_inj' (by positivity)).1 h)
    · rw [not_nonempty_iff_eq_empty.1 hne, card_empty, Nat.cast_zero]; positivity
  refine ⟨?_, ?_⟩
  · intro z
    rw [hconv]
    unfold law
    rw [hPc]
    exact div_le_div_of_nonneg_right (hfib z) (by positivity)
  intro q hq q'
  have hq0 : 0 < q := by linarith
  have hq1 : 0 < q - 1 := by linarith
  have he0 : 0 < 1 / q' := one_div_pos.2 (div_pos hq0 hq1)
  have hB0 : 0 ≤ B := by positivity
  -- the relative norm bound
  have hratio : lpNorm (conv μ ν) q / lpNorm μ q ≤ B ^ (1 / q') := by
    rw [hconv, lpNorm_law _ _ hq0, lpNorm_law _ _ hq0]
    have hup := lp_upper (U ×ˢ V) hPne φ (2 * (w : ℝ) * (J : ℝ)) hfib q hq
    have hlo := lp_lower U hUne X (U.card) (by exact_mod_cast card_image_le) q hq
    calc _ ≤ (2 * (w : ℝ) * (J : ℝ) / (U ×ˢ V).card) ^ (1 / (q / (q - 1))) /
          (1 / (U.card : ℝ)) ^ (1 / (q / (q - 1))) :=
          div_le_div₀ (by positivity) hup (by positivity) hlo
      _ = B ^ (1 / q') := by
          rw [← Real.div_rpow (by positivity) (by positivity)]
          congr 1
          rw [hPc]
          simp only [B]
          field_simp
  -- the explicit constants
  have hlogK : (K : ℝ) * Real.log 3 < ((a + a : ℕ) : ℝ) * Real.log 2 := by
    have := Real.log_lt_log (by positivity) (show (3 : ℝ) ^ K < (2 : ℝ) ^ (a + a) by
      exact_mod_cast hD3)
    rw [Real.log_pow, Real.log_pow] at this
    exact this
  have hJlt := J_lt a K hKA (by omega) hlogK hDle
  rw [← hJdef] at hJlt
  have hNvlow := nv_lower a K ha16 hF1 hF3
  set E : ℝ := (2 : ℝ) ^ (3 * ((a + a : ℕ) : ℝ) / 8) with hE
  set G : ℝ := (2 : ℝ) ^ (9 * ((a + a : ℕ) : ℝ) / 20) with hG
  have hGpos : 0 < G := by positivity
  have hexp : (2 : ℝ) ^ (-(3 * (A : ℝ)) / 40) = E / G := by
    rw [hE, hG, ← Real.rpow_sub (by norm_num)]
    congr 1
    rw [hAr]
    ring
  have hBlt : B < 6 * (w : ℝ) * ((a : ℝ) + 1) * (2 : ℝ) ^ (-(3 * (A : ℝ)) / 40) := by
    rw [hexp]
    have hwr : (0 : ℝ) < w := by positivity
    show 2 * (w : ℝ) * (J : ℝ) / (Nv : ℝ) < 6 * (w : ℝ) * ((a : ℝ) + 1) * (E / G)
    rw [div_lt_iff₀ hNvr]
    have hNvlow' : G ≤ ((a : ℝ) + 1) * Nv := hNvlow
    have ha1 : (0 : ℝ) < (a : ℝ) + 1 := by positivity
    have h1 : 2 * (w : ℝ) * J * G < 2 * w * (3 * E) * G := by
      have := mul_lt_mul_of_pos_left hJlt (show (0 : ℝ) < 2 * w by positivity)
      nlinarith
    have h2 : 2 * (w : ℝ) * (3 * E) * G ≤ 2 * w * (3 * E) * (((a : ℝ) + 1) * Nv) :=
      mul_le_mul_of_nonneg_left hNvlow' (by positivity)
    rw [show 6 * (w : ℝ) * ((a : ℝ) + 1) * (E / G) * Nv =
      (2 * w * (3 * E) * (((a : ℝ) + 1) * Nv)) / G by field_simp; ring]
    rw [lt_div_iff₀ hGpos]
    linarith
  have hBlt' : B ^ (1 / q') <
      (6 * (w : ℝ) * ((a : ℝ) + 1) * (2 : ℝ) ^ (-(3 * (A : ℝ)) / 40)) ^ (1 / q') :=
    Real.rpow_lt_rpow hB0 hBlt he0
  refine ⟨hratio, hBlt', ?_, ?_⟩
  · intro hA1024 hwA
    have hpoly := poly_le a w hA1024 hwA
    have hle : 6 * (w : ℝ) * ((a : ℝ) + 1) * (2 : ℝ) ^ (-(3 * (A : ℝ)) / 40) ≤
        (2 : ℝ) ^ (-(A : ℝ) / 20) := by
      calc 6 * (w : ℝ) * ((a : ℝ) + 1) * (2 : ℝ) ^ (-(3 * (A : ℝ)) / 40)
          ≤ (2 : ℝ) ^ (((a + a : ℕ) : ℝ) / 40) * (2 : ℝ) ^ (-(3 * (A : ℝ)) / 40) :=
            mul_le_mul_of_nonneg_right hpoly (by positivity)
        _ = (2 : ℝ) ^ (-(A : ℝ) / 20) := by
            rw [← Real.rpow_add (by norm_num)]
            congr 1
            rw [hAr]
            ring
    calc lpNorm (conv μ ν) q / lpNorm μ q ≤ B ^ (1 / q') := hratio
      _ ≤ (6 * (w : ℝ) * ((a : ℝ) + 1) * (2 : ℝ) ^ (-(3 * (A : ℝ)) / 40)) ^ (1 / q') :=
          hBlt'.le
      _ ≤ ((2 : ℝ) ^ (-(A : ℝ) / 20)) ^ (1 / q') :=
          Real.rpow_le_rpow (by positivity) hle he0.le
      _ = (2 : ℝ) ^ (-(A : ℝ) / (20 * q')) := by
          rw [← Real.rpow_mul (by norm_num)]
          congr 1
          have : q' ≠ 0 := (div_pos hq0 hq1).ne'
          field_simp
  · intro θ hθ h
    have hHG : ∀ p ∈ U ×ˢ V, ‖h p.1 * θ p.1 p.2‖ ≤ ‖h p.1‖ := by
      intro p hp
      rw [mem_product] at hp
      rw [norm_mul]
      exact mul_le_of_le_one_right (norm_nonneg _) (hθ _ hp.1 _ hp.2)
    have hop := op_bound (U ×ˢ V) (fun p => zc p.1 p.2) (fun p => h p.1 * θ p.1 p.2)
      (fun p => ‖h p.1‖) hHG (2 * (w : ℝ) * (J : ℝ)) Nv hcoarse q hq
    set Sh : ℝ := ∑ u ∈ U, ‖h u‖ ^ q with hSh
    have hsum : ∑ p ∈ U ×ˢ V, ‖h p.1‖ ^ q = Nv * Sh := by
      rw [sum_product, hSh, mul_sum]
      refine sum_congr rfl fun u _ => ?_
      simp only [sum_const, hVc, nsmul_eq_mul]
    have hnormh : lpNorm (fun u : U => h u) q = Sh ^ (1 / q) := by
      unfold lpNorm
      rw [finsum_eq_sum_of_fintype, sum_coe_sort U (fun u => ‖h u‖ ^ q)]
    have hSh0 : 0 ≤ Sh := sum_nonneg fun u _ => by positivity
    have hkey : (2 * (w : ℝ) * (J : ℝ)) ^ (q - 1) * ((Nv : ℝ)⁻¹) ^ q *
        ∑ p ∈ U ×ˢ V, ‖h p.1‖ ^ q = B ^ (q - 1) * Sh := by
      rw [hsum]
      have hinv : ((Nv : ℝ)⁻¹) ^ q * Nv = ((Nv : ℝ)⁻¹) ^ (q - 1) := by
        rw [Real.rpow_sub_one (by positivity), div_inv_eq_mul]
      have hB : B = 2 * (w : ℝ) * (J : ℝ) * (Nv : ℝ)⁻¹ := div_eq_mul_inv _ _
      rw [hB, Real.mul_rpow (x := 2 * (w : ℝ) * (J : ℝ)) (y := (Nv : ℝ)⁻¹) (by positivity)
        (by positivity), ← hinv]
      ring
    calc _ ≤ _ := hop
      _ = (B ^ (q - 1) * Sh) ^ (1 / q) := by rw [hkey]
      _ = B ^ (1 / q') * Sh ^ (1 / q) := by
          rw [Real.mul_rpow (by positivity) hSh0, ← Real.rpow_mul hB0]
          congr 2
          exact (L889.exp_eq q hq).symm
      _ = _ := by rw [hnormh]

end Collatz.L893
