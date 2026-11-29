/-
Collatz/ModelsComputation/L8713_CompletePairPotential/Proof.lean -- proof of claim L8713.

Wiki claim: wiki/theory/models_computation/moving_scale_hubs/L8713_complete_pair_potential
(see Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Counting layer: for any labeling `g` of sources, the sum of squared
  positive fiber counts is at most the squared number of sources with
  positive label (`sqsum_le`); over disjoint source ranges it splits as
  the old square sum plus the cross-and-newborn sum (`sqsum_union`),
  which is at most `2 a b + b^2` for the positive counts `a`, `b`
  (`cross_le`). The `finsum`s are reduced to finite sums over the image
  (`finsum_pos_eq`).
* Exit layer: a nonzero exit at height `B` is a positive exit, and a
  source surviving at a larger height survives at a smaller one
  (`exitVal_ne_zero_iff`, `pos_mono`).
* Scale identity: the doubled cohort at height `2^j (2A)` is the
  original cohort at height `2^(j+1) A` plus the newborn band
  (`K_double`: `K_(2A,j) = K_(A,j+1) + D_(A,j)`).
* Bounds: `K_(A,j) <= (A-1)^2`, `D_(A,j) <= (2A-1)^2` give absolute
  convergence; later levels are bounded by the surviving counts
  (`K_le_surv`, `D_le_surv`), and the discounted geometric tail gives
  the remainder bounds (`geom_tail`).
* The claim composes: the shifted series identity gives
  `Q_(2A) = mu (Q_A - E_A) + B_A`, the geometric sum gives
  `Q_A <= (12/7) (A-1)^2`.
-/
import Collatz.ModelsComputation.L8713_CompletePairPotential.Statement

namespace Collatz.L8713

/-- Fiber count of `g` over `X`. -/
def fib (g : ℕ → ℤ) (X : Finset ℕ) (f : ℤ) : ℕ := (X.filter fun n => g n = f).card

theorem fib_eq_zero (g : ℕ → ℤ) (X : Finset ℕ) (f : ℤ) (hf : f ∉ X.image g) :
    fib g X f = 0 := by
  unfold fib
  rw [Finset.card_eq_zero, Finset.filter_eq_empty_iff]
  intro n hn h
  exact hf (Finset.mem_image.2 ⟨n, hn, h⟩)

theorem finsum_pos_eq (S : Finset ℤ) (h : ℤ → ℕ) (hS : ∀ f, f ∉ S → h f = 0) :
    ∑ᶠ f ∈ Set.Ioi (0 : ℤ), h f = ∑ f ∈ S.filter (fun f => 0 < f), h f := by
  refine finsum_mem_eq_sum_of_subset _ ?_ ?_
  · intro f hf
    rw [Finset.mem_coe, Finset.mem_filter]
    refine ⟨?_, hf.1⟩
    by_contra hS'
    exact hf.2 (hS f hS')
  · intro f hf
    rw [Finset.mem_coe, Finset.mem_filter] at hf
    exact hf.2

theorem sum_fib (g : ℕ → ℤ) (X : Finset ℕ) :
    ∑ f ∈ (X.image g).filter (fun f => 0 < f), fib g X f = (X.filter fun n => 0 < g n).card := by
  rw [Finset.card_eq_sum_card_fiberwise (f := g) (t := (X.image g).filter (fun f => 0 < f))]
  · refine Finset.sum_congr rfl fun b hb => ?_
    rw [Finset.mem_filter] at hb
    unfold fib
    rw [Finset.filter_filter]
    congr 1
    refine Finset.filter_congr fun n _ => ?_
    constructor
    · exact fun h => ⟨h ▸ hb.2, h⟩
    · exact fun h => h.2
  · intro n hn
    rw [Finset.mem_coe, Finset.mem_filter] at hn
    rw [Finset.mem_coe, Finset.mem_filter]
    exact ⟨Finset.mem_image.2 ⟨n, hn.1, rfl⟩, hn.2⟩

/-- The sum of squared positive fiber counts. -/
noncomputable def sqsum (g : ℕ → ℤ) (X : Finset ℕ) : ℕ :=
  ∑ᶠ f ∈ Set.Ioi (0 : ℤ), fib g X f ^ 2

/-- The number of sources of `X` with positive image. -/
def pos (g : ℕ → ℤ) (X : Finset ℕ) : ℕ := (X.filter fun n => 0 < g n).card

theorem sqsum_le (g : ℕ → ℤ) (X : Finset ℕ) : sqsum g X ≤ pos g X ^ 2 := by
  unfold sqsum
  rw [finsum_pos_eq (X.image g) _ (fun f hf => by rw [fib_eq_zero g X f hf]; rfl)]
  unfold pos
  rw [← sum_fib]
  exact Finset.sum_sq_le_sq_sum_of_nonneg (fun _ _ => Nat.zero_le _)

theorem fib_union (g : ℕ → ℤ) (X Y : Finset ℕ) (h : Disjoint X Y) (f : ℤ) :
    fib g (X ∪ Y) f = fib g X f + fib g Y f := by
  unfold fib
  rw [Finset.filter_union, Finset.card_union_of_disjoint]
  exact Finset.disjoint_filter_filter h

theorem sqsum_union (g : ℕ → ℤ) (X Y : Finset ℕ) (h : Disjoint X Y) :
    sqsum g (X ∪ Y) = sqsum g X +
      ∑ᶠ f ∈ Set.Ioi (0 : ℤ), (2 * fib g X f * fib g Y f + fib g Y f ^ 2) := by
  have hX : ∀ f, f ∉ (X ∪ Y).image g → fib g X f = 0 := fun f hf =>
    fib_eq_zero g X f (fun h' => hf (by
      rw [Finset.image_union]; exact Finset.mem_union_left _ h'))
  have hY : ∀ f, f ∉ (X ∪ Y).image g → fib g Y f = 0 := fun f hf =>
    fib_eq_zero g Y f (fun h' => hf (by
      rw [Finset.image_union]; exact Finset.mem_union_right _ h'))
  unfold sqsum
  rw [finsum_pos_eq ((X ∪ Y).image g) _ (fun f hf => by
        rw [fib_union g X Y h, hX f hf, hY f hf]; rfl),
    finsum_pos_eq ((X ∪ Y).image g) (fun f => fib g X f ^ 2) (fun f hf => by
        rw [hX f hf]; rfl),
    finsum_pos_eq ((X ∪ Y).image g) _ (fun f hf => by
        rw [hX f hf, hY f hf]; rfl),
    ← Finset.sum_add_distrib]
  refine Finset.sum_congr rfl fun f _ => ?_
  rw [fib_union g X Y h]
  ring

theorem cross_le (g : ℕ → ℤ) (X Y : Finset ℕ) :
    ∑ᶠ f ∈ Set.Ioi (0 : ℤ), (2 * fib g X f * fib g Y f + fib g Y f ^ 2) ≤
      2 * pos g X * pos g Y + pos g Y ^ 2 := by
  set S := (X ∪ Y).image g with hS
  have hX : ∀ f, f ∉ S → fib g X f = 0 := fun f hf =>
    fib_eq_zero g X f (fun h' => hf (by
      rw [hS, Finset.image_union]; exact Finset.mem_union_left _ h'))
  have hY : ∀ f, f ∉ S → fib g Y f = 0 := fun f hf =>
    fib_eq_zero g Y f (fun h' => hf (by
      rw [hS, Finset.image_union]; exact Finset.mem_union_right _ h'))
  rw [finsum_pos_eq S _ (fun f hf => by rw [hX f hf, hY f hf]; rfl),
    Finset.sum_add_distrib]
  have hSX : pos g X = ∑ f ∈ S.filter (fun f => 0 < f), fib g X f := by
    unfold pos
    rw [← sum_fib]
    refine Finset.sum_subset ?_ ?_
    · intro f hf
      rw [Finset.mem_filter] at hf
      rw [Finset.mem_filter]
      refine ⟨?_, hf.2⟩
      rw [hS, Finset.image_union]; exact Finset.mem_union_left _ hf.1
    · intro f hf hf'
      refine fib_eq_zero g X f (fun h' => hf' ?_)
      rw [Finset.mem_filter]
      exact ⟨h', (Finset.mem_filter.1 hf).2⟩
  have hSY : pos g Y = ∑ f ∈ S.filter (fun f => 0 < f), fib g Y f := by
    unfold pos
    rw [← sum_fib]
    refine Finset.sum_subset ?_ ?_
    · intro f hf
      rw [Finset.mem_filter] at hf
      rw [Finset.mem_filter]
      refine ⟨?_, hf.2⟩
      rw [hS, Finset.image_union]; exact Finset.mem_union_right _ hf.1
    · intro f hf hf'
      refine fib_eq_zero g Y f (fun h' => hf' ?_)
      rw [Finset.mem_filter]
      exact ⟨h', (Finset.mem_filter.1 hf).2⟩
  have h1 : ∑ f ∈ S.filter (fun f => 0 < f), 2 * fib g X f * fib g Y f ≤
      2 * pos g X * pos g Y := by
    rw [hSX, hSY, mul_assoc, Finset.sum_mul_sum, Finset.mul_sum]
    refine Finset.sum_le_sum fun f hf => ?_
    rw [mul_assoc]
    refine Nat.mul_le_mul_left _ ?_
    exact Finset.single_le_sum (f := fun f' => fib g X f * fib g Y f') (fun _ _ => Nat.zero_le _) hf
  have h2 : ∑ f ∈ S.filter (fun f => 0 < f), fib g Y f ^ 2 ≤ pos g Y ^ 2 := by
    rw [hSY]
    exact Finset.sum_sq_le_sq_sum_of_nonneg (fun _ _ => Nat.zero_le _)
  exact Nat.add_le_add h1 h2

theorem exitVal_ne_zero_iff (q : ℕ) (c : ℤ) (B n : ℕ) (hB : 0 < B) :
    exitVal q c B n ≠ 0 ↔ ∃ k : ℕ, (B : ℤ) ≤ (step q c)^[k] (n : ℤ) := by
  classical
  unfold exitVal
  by_cases h : ∃ k : ℕ, (B : ℤ) ≤ (step q c)^[k] (n : ℤ)
  · rw [dite_eq_left_of_eq_true (eq_true h)]
    refine ⟨fun _ => h, fun _ => ?_⟩
    have := Nat.find_spec h
    have hB' : (0 : ℤ) < B := by exact_mod_cast hB
    omega
  · rw [dite_eq_right_of_eq_false (eq_false h)]
    exact ⟨fun h0 => absurd rfl h0, fun h' => absurd h' h⟩

theorem exitVal_nonneg (q : ℕ) (c : ℤ) (B n : ℕ) : 0 ≤ exitVal q c B n := by
  classical
  unfold exitVal
  by_cases h : ∃ k : ℕ, (B : ℤ) ≤ (step q c)^[k] (n : ℤ)
  · rw [dite_eq_left_of_eq_true (eq_true h)]
    have := Nat.find_spec h
    have hB' : (0 : ℤ) ≤ B := by exact_mod_cast Nat.zero_le B
    omega
  · rw [dite_eq_right_of_eq_false (eq_false h)]

theorem surv_eq_pos (q : ℕ) (c : ℤ) (B lo hi : ℕ) :
    surv q c B lo hi = pos (exitVal q c B) (Finset.Ico lo hi) := by
  unfold surv pos
  congr 1
  refine Finset.filter_congr fun n _ => ?_
  have := exitVal_nonneg q c B n
  omega

theorem pos_mono (q : ℕ) (c : ℤ) (B B' : ℕ) (hB : 0 < B) (h : B ≤ B') (X : Finset ℕ) :
    pos (exitVal q c B') X ≤ pos (exitVal q c B) X := by
  unfold pos
  refine Finset.card_le_card fun n hn => ?_
  rw [Finset.mem_filter] at hn ⊢
  refine ⟨hn.1, ?_⟩
  have h1 := exitVal_nonneg q c B' n
  have h2 : exitVal q c B' n ≠ 0 := by omega
  have h3 := (exitVal_ne_zero_iff q c B' n (by omega)).1 h2
  have h4 : exitVal q c B n ≠ 0 := by
    rw [exitVal_ne_zero_iff q c B n hB]
    obtain ⟨k, hk⟩ := h3
    exact ⟨k, le_trans (by exact_mod_cast h) hk⟩
  have := exitVal_nonneg q c B n
  omega

theorem pos_le_card (g : ℕ → ℤ) (X : Finset ℕ) : pos g X ≤ X.card :=
  Finset.card_filter_le _ _

theorem K_eq (q : ℕ) (c : ℤ) (A j : ℕ) :
    K q c A j = sqsum (exitVal q c (2 ^ j * A)) (Finset.Ico 1 A) := rfl

theorem D_eq (q : ℕ) (c : ℤ) (A j : ℕ) :
    D q c A j = ∑ᶠ f ∈ Set.Ioi (0 : ℤ),
      (2 * fib (exitVal q c (2 ^ (j + 1) * A)) (Finset.Ico 1 A) f *
        fib (exitVal q c (2 ^ (j + 1) * A)) (Finset.Ico A (2 * A)) f +
       fib (exitVal q c (2 ^ (j + 1) * A)) (Finset.Ico A (2 * A)) f ^ 2) := rfl

theorem K_double (q : ℕ) (c : ℤ) (A : ℕ) (hA : 1 ≤ A) (j : ℕ) :
    K q c (2 * A) j = K q c A (j + 1) + D q c A j := by
  rw [K_eq, K_eq, D_eq, show 2 ^ j * (2 * A) = 2 ^ (j + 1) * A by ring,
    ← Finset.Ico_union_Ico_eq_Ico (show 1 ≤ A by omega) (show A ≤ 2 * A by omega)]
  exact sqsum_union _ _ _ (Finset.Ico_disjoint_Ico_consecutive 1 A (2 * A))

theorem K_le (q : ℕ) (c : ℤ) (A j : ℕ) : K q c A j ≤ (A - 1) ^ 2 := by
  rw [K_eq]
  refine (sqsum_le _ _).trans (Nat.pow_le_pow_left ?_ 2)
  simpa using pos_le_card (exitVal q c (2 ^ j * A)) (Finset.Ico 1 A)

theorem D_le (q : ℕ) (c : ℤ) (A : ℕ) (hA : 1 ≤ A) (j : ℕ) : D q c A j ≤ (2 * A - 1) ^ 2 :=
  (Nat.le_add_left _ _).trans ((K_double q c A hA j).symm.le.trans (K_le q c (2 * A) j))

theorem K_le_surv (q : ℕ) (c : ℤ) (A : ℕ) (hA : 1 ≤ A) (J j : ℕ) (hj : J ≤ j) :
    K q c A j ≤ surv q c (2 ^ J * A) 1 A ^ 2 := by
  have hpos : ∀ J : ℕ, 0 < 2 ^ J * A := fun J => Nat.mul_pos (Nat.pow_pos (by omega)) (by omega)
  rw [K_eq, surv_eq_pos _ _ _ _ _]
  refine (sqsum_le _ _).trans (Nat.pow_le_pow_left ?_ 2)
  exact pos_mono q c _ _ (hpos J) (Nat.mul_le_mul_right _ (Nat.pow_le_pow_right (by omega) hj)) _

theorem D_le_surv (q : ℕ) (c : ℤ) (A : ℕ) (hA : 1 ≤ A) (J j : ℕ) (hj : J ≤ j) :
    D q c A j ≤ 2 * surv q c (2 ^ (J + 1) * A) 1 A * surv q c (2 ^ (J + 1) * A) A (2 * A) +
      surv q c (2 ^ (J + 1) * A) A (2 * A) ^ 2 := by
  have hpos : ∀ J : ℕ, 0 < 2 ^ (J + 1) * A := fun J =>
    Nat.mul_pos (Nat.pow_pos (by omega)) (by omega)
  have hle : 2 ^ (J + 1) * A ≤ 2 ^ (j + 1) * A :=
    Nat.mul_le_mul_right _ (Nat.pow_le_pow_right (by omega) (by omega))
  rw [D_eq, surv_eq_pos _ _ _ _ _, surv_eq_pos _ _ _ _ _]
  refine (cross_le _ _ _).trans (Nat.add_le_add ?_ (Nat.pow_le_pow_left ?_ 2))
  · exact Nat.mul_le_mul (Nat.mul_le_mul_left _ (pos_mono q c _ _ (hpos J) hle _))
      (pos_mono q c _ _ (hpos J) hle _)
  · exact pos_mono q c _ _ (hpos J) hle _

/-- Tail bound for a discounted series with bounded nonnegative terms. -/
theorem geom_tail (u : ℕ → ℝ) (C M : ℝ) (J : ℕ) (h0 : ∀ j, 0 ≤ u j) (hC : ∀ j, u j ≤ C)
    (hM : ∀ j, J + 1 ≤ j → u j ≤ M) :
    Summable (fun j : ℕ => (5 / 12 : ℝ) ^ j * u j) ∧
      ∑' j : ℕ, (5 / 12 : ℝ) ^ j * u j - ∑ j ∈ Finset.range (J + 1), (5 / 12 : ℝ) ^ j * u j ≤
        (5 / 12 : ℝ) ^ (J + 1) * M / (1 - 5 / 12) := by
  have hg : Summable (fun j : ℕ => (5 / 12 : ℝ) ^ j) :=
    summable_geometric_of_lt_one (by norm_num) (by norm_num)
  have hs : Summable (fun j : ℕ => (5 / 12 : ℝ) ^ j * u j) :=
    Summable.of_nonneg_of_le (fun j => mul_nonneg (by positivity) (h0 j))
      (fun j => mul_le_mul_of_nonneg_left (hC j) (by positivity)) (hg.mul_right C)
  refine ⟨hs, ?_⟩
  have h1 := hs.sum_add_tsum_nat_add (J + 1)
  have h2 : ∑' j : ℕ, (5 / 12 : ℝ) ^ (j + (J + 1)) * u (j + (J + 1)) ≤
      ∑' j : ℕ, (5 / 12 : ℝ) ^ (j + (J + 1)) * M := by
    refine Summable.tsum_le_tsum (fun j => ?_) ?_ ?_
    · exact mul_le_mul_of_nonneg_left (hM _ (by omega)) (by positivity)
    · exact (hs.comp_injective (add_left_injective (J + 1)))
    · simp_rw [pow_add]
      exact (hg.mul_right _).mul_right M
  have h3 : ∑' j : ℕ, (5 / 12 : ℝ) ^ (j + (J + 1)) * M = (5 / 12 : ℝ) ^ (J + 1) * M / (1 - 5 / 12) := by
    simp_rw [pow_add]
    rw [tsum_mul_right, tsum_mul_right, tsum_geometric_of_lt_one (by norm_num) (by norm_num)]
    field_simp
  linarith

theorem claim : statement := by
  intro q c _ A hA2
  have hA : 1 ≤ A := by omega
  have hg : Summable (fun j : ℕ => (5 / 12 : ℝ) ^ j) :=
    summable_geometric_of_lt_one (by norm_num) (by norm_num)
  have hsub : (((A - 1 : ℕ)) : ℝ) = (A : ℝ) - 1 := by
    rw [Nat.cast_sub hA]; simp
  have hsub2 : (((2 * A - 1 : ℕ)) : ℝ) = 2 * (A : ℝ) - 1 := by
    rw [Nat.cast_sub (by omega)]; push_cast; ring
  have hK0 : ∀ j, 0 ≤ (K q c A j : ℝ) := fun j => Nat.cast_nonneg _
  have hKC : ∀ j, (K q c A j : ℝ) ≤ ((A : ℝ) - 1) ^ 2 := fun j => by
    rw [← hsub]; exact_mod_cast K_le q c A j
  have hD0 : ∀ j, 0 ≤ (D q c A j : ℝ) := fun j => Nat.cast_nonneg _
  have hDC : ∀ j, (D q c A j : ℝ) ≤ (2 * (A : ℝ) - 1) ^ 2 := fun j => by
    rw [← hsub2]; exact_mod_cast D_le q c A hA j
  have hKt := fun J => geom_tail (fun j => (K q c A j : ℝ)) _ _ J hK0 hKC
    (fun j hj => (by exact_mod_cast K_le_surv q c A hA J j (by omega) :
      (K q c A j : ℝ) ≤ (surv q c (2 ^ J * A) 1 A : ℝ) ^ 2))
  have hDt := fun J => geom_tail (fun j => (D q c A j : ℝ)) _ _ J hD0 hDC
    (fun j hj => (by exact_mod_cast D_le_surv q c A hA J j (by omega) :
      (D q c A j : ℝ) ≤ 2 * (surv q c (2 ^ (J + 1) * A) 1 A : ℝ) *
        (surv q c (2 ^ (J + 1) * A) A (2 * A) : ℝ) +
        (surv q c (2 ^ (J + 1) * A) A (2 * A) : ℝ) ^ 2))
  have hsK := (hKt 0).1
  have hsD := (hDt 0).1
  -- the identity
  have hsK1 : Summable (fun j : ℕ => (5 / 12 : ℝ) ^ (j + 1) * (K q c A (j + 1) : ℝ)) :=
    (summable_nat_add_iff 1).2 hsK
  have hQ : Qpot q c A = (K q c A 0 : ℝ) + ∑' j : ℕ, (5 / 12 : ℝ) ^ (j + 1) * (K q c A (j + 1) : ℝ) := by
    unfold Qpot
    rw [hsK.tsum_eq_zero_add]
    simp
  have hQ2 : Qpot q c (2 * A) =
      ∑' j : ℕ, (5 / 12 : ℝ) ^ j * (K q c A (j + 1) : ℝ) + Bpot q c A := by
    unfold Qpot Bpot
    have hs1 : Summable (fun j : ℕ => (5 / 12 : ℝ) ^ j * (K q c A (j + 1) : ℝ)) := by
      have := hsK1.mul_left (12 / 5)
      refine this.congr fun j => ?_
      rw [pow_succ]; ring
    rw [← hs1.tsum_add hsD]
    refine tsum_congr fun j => ?_
    rw [K_double q c A hA j]
    push_cast; ring
  have hshift : ∑' j : ℕ, (5 / 12 : ℝ) ^ (j + 1) * (K q c A (j + 1) : ℝ) =
      5 / 12 * ∑' j : ℕ, (5 / 12 : ℝ) ^ j * (K q c A (j + 1) : ℝ) := by
    rw [← tsum_mul_left]
    refine tsum_congr fun j => ?_
    rw [pow_succ]; ring
  refine ⟨hsK, hsD, ?_, ?_, ?_, fun J => (hKt J).2, fun J => (hDt J).2⟩
  · rw [hQ]
    have : 0 ≤ ∑' j : ℕ, (5 / 12 : ℝ) ^ (j + 1) * (K q c A (j + 1) : ℝ) :=
      tsum_nonneg fun j => mul_nonneg (by positivity) (hK0 _)
    linarith
  · calc Qpot q c A ≤ ∑' j : ℕ, (5 / 12 : ℝ) ^ j * ((A : ℝ) - 1) ^ 2 :=
          hsK.tsum_le_tsum (fun j => mul_le_mul_of_nonneg_left (hKC j) (by positivity))
            (hg.mul_right _)
      _ = 12 / 7 * ((A : ℝ) - 1) ^ 2 := by
          rw [tsum_mul_right, tsum_geometric_of_lt_one (by norm_num) (by norm_num)]
          norm_num
  · rw [hQ2, hQ, hshift]; ring

end Collatz.L8713
