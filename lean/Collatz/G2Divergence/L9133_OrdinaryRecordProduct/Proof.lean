/-
Collatz/G2Divergence/L9133_OrdinaryRecordProduct/Proof.lean -- proof of
claim L9133.

Wiki claim: wiki/theory/g2_divergence/native_remainder/L9133_ordinary_record_product
(see Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Shifted step: `2 z_(t+1) = z_t + 1` for odd `z_t` and `2 z_(t+1) = 3 z_t`
  for even `z_t`; all `z_t >= 2` (`zShift_step_odd`, `zShift_step_even`,
  `two_le_zShift`).
* Product identity `z_t = mu(t) z_0 P(t)` with
  `P(t) = prod_{j<t, z_j odd} (1 + 1/z_j)` (`zShift_eq_mu_mul_prod`), and
  the consequence `z_t >= mu(t) z_0` (`mu_mul_le_zShift`).
* Telescoping: distinct odd integers in `[a, b]` have
  `prod (1 + 1/v)^2 <= (b+1)/(a-1)` (`prod_odd_bound`), by induction on the
  largest element; with distinctness this bounds `P(t)^2` by `M/(L-1)` and
  gives the record estimate (`record_bound`).
* Divergence equivalence: a repeated state makes the orbit periodic hence
  bounded (`zShift_injective_of_not_bddAbove`); first exceedance times are
  strict records (`tendsto_imp_mu_unbounded`); the converse uses
  `z_t >= mu(t) z_0` and injectivity (`mu_unbounded_imp_tendsto`).
* Zeros: an all-even tail would force `2^k | z_t` for all `k`
  (`exists_odd_zShift`), and `mu` does not decrease across even steps
  (`mu_unbounded_even`).
-/
import Collatz.G2Divergence.L9133_OrdinaryRecordProduct.Statement

namespace Collatz.L9133

theorem collatzT_pos {x : ℕ} (hx : 0 < x) : 0 < collatzT x := by
  unfold collatzT
  split_ifs <;> omega

theorem iterT_pos {n : ℕ} (hn : 0 < n) (t : ℕ) : 0 < collatzT^[t] n := by
  induction t with
  | zero => simpa using hn
  | succ t ih =>
    rw [Function.iterate_succ_apply']
    exact collatzT_pos ih

theorem two_le_zShift {n : ℕ} (hn : 0 < n) (t : ℕ) : 2 ≤ zShift n t := by
  have := iterT_pos hn t
  unfold zShift
  omega

theorem zShift_succ (n t : ℕ) :
    zShift n (t + 1) = collatzT (collatzT^[t] n) + 1 := by
  unfold zShift
  rw [Function.iterate_succ_apply']

/-- Odd `z_t` (even `T^t(n)`): `2 z_(t+1) = z_t + 1`. -/
theorem zShift_step_odd (n t : ℕ) (h : zShift n t % 2 = 1) :
    2 * zShift n (t + 1) = zShift n t + 1 := by
  rw [zShift_succ]
  unfold zShift at h ⊢
  generalize collatzT^[t] n = x at *
  unfold collatzT
  split_ifs <;> omega

/-- Even `z_t` (odd `T^t(n)`): `2 z_(t+1) = 3 z_t`. -/
theorem zShift_step_even (n t : ℕ) (h : zShift n t % 2 = 0) :
    2 * zShift n (t + 1) = 3 * zShift n t := by
  rw [zShift_succ]
  unfold zShift at h ⊢
  generalize collatzT^[t] n = x at *
  unfold collatzT
  split_ifs <;> omega

theorem oddSteps_succ (n t : ℕ) :
    oddSteps n (t + 1) = oddSteps n t + collatzT^[t] n % 2 := by
  unfold oddSteps parityVec
  rw [Finset.sum_range_succ]

theorem mu_succ_odd (n t : ℕ) (h : zShift n t % 2 = 1) :
    mu n (t + 1) = mu n t / 2 := by
  have h' : collatzT^[t] n % 2 = 0 := by unfold zShift at h; omega
  unfold mu
  rw [oddSteps_succ, h']
  field_simp
  ring

theorem mu_succ_even (n t : ℕ) (h : zShift n t % 2 = 0) :
    mu n (t + 1) = 3 * mu n t / 2 := by
  have h' : collatzT^[t] n % 2 = 1 := by unfold zShift at h; omega
  unfold mu
  rw [oddSteps_succ, h']
  field_simp
  ring

theorem mu_pos (n t : ℕ) : 0 < mu n t := by
  unfold mu; positivity

/-- The odd-step product `P(t)`. -/
noncomputable def prodP (n t : ℕ) : ℚ :=
  ∏ j ∈ Finset.range t, if zShift n j % 2 = 1 then 1 + 1 / (zShift n j : ℚ) else 1

theorem prodP_succ (n t : ℕ) :
    prodP n (t + 1) = prodP n t *
      (if zShift n t % 2 = 1 then 1 + 1 / (zShift n t : ℚ) else 1) := by
  unfold prodP
  rw [Finset.prod_range_succ]

theorem one_le_prodP (n t : ℕ) : 1 ≤ prodP n t := by
  induction t with
  | zero => simp [prodP]
  | succ t ih =>
    rw [prodP_succ]
    have : (1 : ℚ) ≤ if zShift n t % 2 = 1 then 1 + 1 / (zShift n t : ℚ) else 1 := by
      split_ifs
      · have : (0 : ℚ) ≤ 1 / (zShift n t : ℚ) := by positivity
        linarith
      · exact le_refl _
    nlinarith

theorem zShift_eq_mu_mul_prod {n : ℕ} (hn : 0 < n) (t : ℕ) :
    (zShift n t : ℚ) = mu n t * zShift n 0 * prodP n t := by
  induction t with
  | zero => simp [mu, prodP, oddSteps]
  | succ t ih =>
    have hz : (zShift n t : ℚ) ≠ 0 := by
      have := two_le_zShift hn t
      positivity
    rw [prodP_succ]
    rcases Nat.mod_two_eq_zero_or_one (zShift n t) with h | h
    · have e := zShift_step_even n t h
      have e' : (2 : ℚ) * zShift n (t + 1) = 3 * zShift n t := by exact_mod_cast e
      rw [mu_succ_even n t h]
      simp only [show ¬ zShift n t % 2 = 1 by omega, ite_false]
      linarith [ih]
    · have e := zShift_step_odd n t h
      have e' : (2 : ℚ) * zShift n (t + 1) = zShift n t + 1 := by exact_mod_cast e
      rw [mu_succ_odd n t h]
      simp only [h, ite_true]
      have : (zShift n t : ℚ) + 1 = zShift n t * (1 + 1 / (zShift n t : ℚ)) := by
        field_simp
      have h2 : (zShift n (t + 1) : ℚ) = zShift n t * (1 + 1 / (zShift n t : ℚ)) / 2 := by
        linarith
      rw [h2, ih]
      ring

theorem mu_mul_le_zShift {n : ℕ} (hn : 0 < n) (t : ℕ) :
    mu n t * zShift n 0 ≤ (zShift n t : ℚ) := by
  rw [zShift_eq_mu_mul_prod hn t]
  have h1 := one_le_prodP n t
  have h2 : (0 : ℚ) < mu n t * zShift n 0 := by
    have := two_le_zShift hn 0
    have := mu_pos n t
    positivity
  nlinarith

/-- Telescoping bound for distinct odd integers in `[a, b]`. -/
theorem prod_odd_bound (a : ℕ) (ha : 2 ≤ a) :
    ∀ (V : Finset ℕ) (b : ℕ), a ≤ b + 2 → (∀ v ∈ V, Odd v ∧ a ≤ v ∧ v ≤ b) →
      ∏ v ∈ V, (1 + 1 / (v : ℚ)) ^ 2 ≤ ((b : ℚ) + 1) / ((a : ℚ) - 1) := by
  intro V
  induction V using Finset.induction_on_max with
  | empty =>
    intro b hab _
    have ha' : (2 : ℚ) ≤ a := by exact_mod_cast ha
    have hab' : (a : ℚ) ≤ b + 2 := by exact_mod_cast hab
    rw [Finset.prod_empty, le_div_iff₀ (by linarith)]
    linarith
  | insert m V' hlt ih =>
    intro b hab hV
    have hm : Odd m ∧ a ≤ m ∧ m ≤ b := hV m (Finset.mem_insert_self _ _)
    obtain ⟨⟨k, hk⟩, ham, hmb⟩ := hm
    have hmnot : m ∉ V' := fun h => lt_irrefl _ (hlt m h)
    rw [Finset.prod_insert hmnot]
    have hm3 : 3 ≤ m := by omega
    have ih' := ih (m - 2) (by omega) (by
      intro v hv
      obtain ⟨⟨c, hc⟩, hav, _⟩ := hV v (Finset.mem_insert_of_mem hv)
      have := hlt v hv
      refine ⟨⟨c, hc⟩, hav, by omega⟩)
    have ha' : (2 : ℚ) ≤ a := by exact_mod_cast ha
    have hmq : (3 : ℚ) ≤ m := by exact_mod_cast hm3
    have hmb' : (m : ℚ) ≤ b := by exact_mod_cast hmb
    have hc : ((m - 2 : ℕ) : ℚ) = (m : ℚ) - 2 := by
      rw [Nat.cast_sub (by omega)]; norm_num
    rw [hc] at ih'
    have hpos : (0 : ℚ) < (a : ℚ) - 1 := by linarith
    have hP : 0 ≤ ∏ v ∈ V', (1 + 1 / (v : ℚ)) ^ 2 := by
      apply Finset.prod_nonneg
      intro v _
      positivity
    have hfac : (1 + 1 / (m : ℚ)) ^ 2 * ((m : ℚ) - 1) ≤ (m : ℚ) + 1 := by
      have hm0 : (0 : ℚ) < m := by linarith
      have : (1 + 1 / (m : ℚ)) ^ 2 * ((m : ℚ) - 1) = (m + 1) ^ 2 * (m - 1) / m ^ 2 := by
        field_simp
      rw [this, div_le_iff₀ (by positivity)]
      nlinarith [sq_nonneg (m : ℚ)]
    calc (1 + 1 / (m : ℚ)) ^ 2 * ∏ v ∈ V', (1 + 1 / (v : ℚ)) ^ 2
        ≤ (1 + 1 / (m : ℚ)) ^ 2 * (((m : ℚ) - 2 + 1) / ((a : ℚ) - 1)) := by
          apply mul_le_mul_of_nonneg_left ih' (by positivity)
      _ = ((1 + 1 / (m : ℚ)) ^ 2 * ((m : ℚ) - 1)) / ((a : ℚ) - 1) := by ring
      _ ≤ ((m : ℚ) + 1) / ((a : ℚ) - 1) := by
          apply div_le_div_of_nonneg_right hfac hpos.le
      _ ≤ ((b : ℚ) + 1) / ((a : ℚ) - 1) := by
          apply div_le_div_of_nonneg_right (by linarith) hpos.le

/-- The record estimate. -/
theorem record_bound {n : ℕ} (hn : 0 < n) (t L : ℕ) (_ht : 0 < t)
    (hinj : ∀ i ≤ t, ∀ j ≤ t, zShift n i = zShift n j → i = j)
    (hmax : ∀ j < t, zShift n j < zShift n t)
    (hex : ∃ j < t, zShift n j = L) (hmin : ∀ j < t, L ≤ zShift n j) :
    (zShift n t : ℚ) * ((L : ℚ) - 1) / (zShift n 0 : ℚ) ^ 2 ≤ mu n t ^ 2 := by
  obtain ⟨j0, hj0, rfl⟩ := hex
  set L := zShift n j0 with hLdef
  have hL2 : 2 ≤ L := two_le_zShift hn j0
  have hLM : L < zShift n t := hmax j0 hj0
  have hZ0 : (2 : ℚ) ≤ zShift n 0 := by exact_mod_cast two_le_zShift hn 0
  have hLq : (2 : ℚ) ≤ L := by exact_mod_cast hL2
  -- the odd shifted values are distinct odd integers in `[L, M)`
  set S := (Finset.range t).filter (fun j => zShift n j % 2 = 1) with hS
  have hP : prodP n t = ∏ v ∈ S.image (zShift n), (1 + 1 / (v : ℚ)) := by
    rw [Finset.prod_image, hS, Finset.prod_filter]
    · rfl
    · intro i hi j hj hij
      have hi' := Finset.mem_filter.mp (Finset.mem_coe.mp hi)
      have hj' := Finset.mem_filter.mp (Finset.mem_coe.mp hj)
      exact hinj i (Finset.mem_range.mp hi'.1).le j (Finset.mem_range.mp hj'.1).le hij
  have hP2 : prodP n t ^ 2 ≤ ((zShift n t : ℚ)) / ((L : ℚ) - 1) := by
    rw [hP, ← Finset.prod_pow]
    have := prod_odd_bound L hL2 (S.image (zShift n)) (zShift n t - 1) (by omega) (by
      intro v hv
      obtain ⟨j, hj, rfl⟩ := Finset.mem_image.mp hv
      simp only [hS, Finset.mem_filter, Finset.mem_range] at hj
      exact ⟨Nat.odd_iff.mpr hj.2, hmin j hj.1, by have := hmax j hj.1; omega⟩)
    have hc : ((zShift n t - 1 : ℕ) : ℚ) + 1 = zShift n t := by
      have : 1 ≤ zShift n t := by omega
      rw [Nat.cast_sub this]; norm_num
    rwa [hc] at this
  have hid := zShift_eq_mu_mul_prod hn t
  have hPpos : (0 : ℚ) < prodP n t := lt_of_lt_of_le one_pos (one_le_prodP n t)
  have hL1 : (0 : ℚ) < (L : ℚ) - 1 := by linarith
  have hM : (0 : ℚ) < zShift n t := by have := two_le_zShift hn t; positivity
  rw [div_le_iff₀ (by positivity)]
  have hkey : mu n t ^ 2 * (zShift n 0 : ℚ) ^ 2 * prodP n t ^ 2 = (zShift n t : ℚ) ^ 2 := by
    rw [hid]; ring
  have hP3 : prodP n t ^ 2 * ((L : ℚ) - 1) ≤ zShift n t := by
    rw [le_div_iff₀ hL1] at hP2; exact hP2
  have : (zShift n t : ℚ) * ((L : ℚ) - 1) * prodP n t ^ 2 ≤
      mu n t ^ 2 * (zShift n 0 : ℚ) ^ 2 * prodP n t ^ 2 := by
    rw [hkey]
    nlinarith
  exact le_of_mul_le_mul_right this (by positivity)

theorem iterT_periodic (n i d : ℕ) (h : collatzT^[i + d] n = collatzT^[i] n) (s : ℕ) :
    collatzT^[i + d + s] n = collatzT^[i + s] n := by
  rw [add_comm (i + d) s, Function.iterate_add_apply, h, ← Function.iterate_add_apply,
    add_comm]

theorem zShift_bdd_of_repeat (n i j : ℕ) (hij : i < j) (h : zShift n i = zShift n j) :
    ∃ B, ∀ t, zShift n t ≤ B := by
  set d := j - i with hd
  have hd0 : 0 < d := by omega
  have h' : collatzT^[i + d] n = collatzT^[i] n := by
    have : zShift n (i + d) = zShift n i := by
      rw [h, hd]; congr 1; omega
    unfold zShift at this; omega
  have hper := iterT_periodic n i d h'
  have hmod : ∀ m, collatzT^[i + m] n = collatzT^[i + m % d] n := by
    intro m
    induction m using Nat.strong_induction_on with
    | _ m ih =>
      by_cases hm : m < d
      · rw [Nat.mod_eq_of_lt hm]
      · have := ih (m - d) (by omega)
        have e : i + m = i + d + (m - d) := by omega
        rw [e, hper, this, Nat.mod_eq_sub_mod (a := m) (show d ≤ m by omega)]
  refine ⟨∑ k ∈ Finset.range (i + d), zShift n k, fun t => ?_⟩
  by_cases ht : t < i + d
  · exact Finset.single_le_sum (f := zShift n) (fun _ _ => Nat.zero_le _)
      (Finset.mem_range.mpr ht)
  · have e : t = i + (t - i) := by omega
    have : zShift n t = zShift n (i + (t - i) % d) := by
      have e2 : collatzT^[t] n = collatzT^[i + (t - i)] n := by congr 1
      unfold zShift; rw [e2, hmod]
    rw [this]
    exact Finset.single_le_sum (f := zShift n) (fun _ _ => Nat.zero_le _)
      (Finset.mem_range.mpr (by have := Nat.mod_lt (t - i) hd0; omega))

theorem zShift_injective_of_unbounded (n : ℕ) (hu : ∀ B, ∃ t, B < zShift n t) :
    Function.Injective (zShift n) := by
  intro i j h
  by_contra hne
  obtain ⟨B, hB⟩ : ∃ B, ∀ t, zShift n t ≤ B := by
    rcases lt_or_gt_of_ne hne with hlt | hlt
    · exact zShift_bdd_of_repeat n i j hlt h
    · exact zShift_bdd_of_repeat n j i hlt h.symm
  obtain ⟨t, ht⟩ := hu B
  exact absurd (hB t) (not_le.mpr ht)

theorem tendsto_imp_unbounded {n : ℕ} (h : Filter.Tendsto (zShift n) Filter.atTop Filter.atTop)
    (B : ℕ) : ∃ t, B < zShift n t :=
  (h.eventually_gt_atTop B).exists

theorem tendsto_imp_mu_unbounded {n : ℕ} (hn : 0 < n)
    (h : Filter.Tendsto (zShift n) Filter.atTop Filter.atTop) (C : ℚ) :
    ∃ t, C < mu n t := by
  have hinj := zShift_injective_of_unbounded n (tendsto_imp_unbounded h)
  have hZ0 : 2 ≤ zShift n 0 := two_le_zShift hn 0
  set K := zShift n 0 + ⌈C⌉₊ ^ 2 * zShift n 0 ^ 2 with hK
  have hex : ∃ t, K < zShift n t := tendsto_imp_unbounded h K
  set t := Nat.find hex with ht
  have htK : K < zShift n t := Nat.find_spec hex
  have ht0 : 0 < t := by
    rcases Nat.eq_zero_or_pos t with h0 | h0
    · rw [h0] at htK; omega
    · exact h0
  have hlt : ∀ j < t, zShift n j < zShift n t := fun j hj =>
    lt_of_le_of_lt (not_lt.mp (Nat.find_min hex hj)) htK
  obtain ⟨j0, hj0, hjmin⟩ := Finset.exists_min_image (Finset.range t) (zShift n)
    ⟨0, Finset.mem_range.mpr ht0⟩
  have hrec := record_bound hn t (zShift n j0) ht0
    (fun i _ j _ hij => hinj hij) hlt ⟨j0, Finset.mem_range.mp hj0, rfl⟩
    (fun j hj => hjmin j (Finset.mem_range.mpr hj))
  refine ⟨t, ?_⟩
  have hL2 : (2 : ℚ) ≤ zShift n j0 := by exact_mod_cast two_le_zShift hn j0
  have hZ0q : (2 : ℚ) ≤ zShift n 0 := by exact_mod_cast hZ0
  have hMq : ((⌈C⌉₊ : ℚ)) ^ 2 * (zShift n 0 : ℚ) ^ 2 < zShift n t := by
    have : (K : ℚ) < zShift n t := by exact_mod_cast htK
    have e : (K : ℚ) = zShift n 0 + (⌈C⌉₊ : ℚ) ^ 2 * (zShift n 0 : ℚ) ^ 2 := by
      rw [hK]; push_cast; ring
    linarith
  have hC : C ≤ (⌈C⌉₊ : ℚ) := Nat.le_ceil C
  have hmu := mu_pos n t
  have hz0pos : (0 : ℚ) < (zShift n 0 : ℚ) ^ 2 := by positivity
  have h1 : (zShift n t : ℚ) ≤ (zShift n t : ℚ) * ((zShift n j0 : ℚ) - 1) := by
    have : (0 : ℚ) < zShift n t := lt_of_le_of_lt (by positivity) hMq
    nlinarith
  have h2 : (⌈C⌉₊ : ℚ) ^ 2 < mu n t ^ 2 := by
    have h3 : (⌈C⌉₊ : ℚ) ^ 2 < (zShift n t : ℚ) / (zShift n 0 : ℚ) ^ 2 := by
      rw [lt_div_iff₀ hz0pos]; exact hMq
    have h4 : (zShift n t : ℚ) / (zShift n 0 : ℚ) ^ 2 ≤
        (zShift n t : ℚ) * ((zShift n j0 : ℚ) - 1) / (zShift n 0 : ℚ) ^ 2 :=
      div_le_div_of_nonneg_right h1 hz0pos.le
    linarith
  by_contra hcon
  have hle : mu n t ≤ C := not_lt.mp hcon
  have hceil : (0 : ℚ) ≤ (⌈C⌉₊ : ℚ) := by positivity
  nlinarith

theorem mu_unbounded_imp_tendsto {n : ℕ} (hn : 0 < n)
    (h : ∀ C : ℚ, ∃ t, C < mu n t) :
    Filter.Tendsto (zShift n) Filter.atTop Filter.atTop := by
  have hu : ∀ B : ℕ, ∃ t, B < zShift n t := by
    intro B
    obtain ⟨t, ht⟩ := h (B : ℚ)
    refine ⟨t, ?_⟩
    have h1 := mu_mul_le_zShift hn t
    have hZ0 : (2 : ℚ) ≤ zShift n 0 := by exact_mod_cast two_le_zShift hn 0
    have : (B : ℚ) < zShift n t := by nlinarith [mu_pos n t]
    exact_mod_cast this
  have hinj := zShift_injective_of_unbounded n hu
  have := hinj.tendsto_cofinite
  rwa [Nat.cofinite_eq_atTop] at this

theorem exists_odd_zShift {n : ℕ} (hn : 0 < n) (t : ℕ) :
    ∃ k, zShift n (t + k) % 2 = 1 := by
  by_contra hcon
  push Not at hcon
  have hev : ∀ k, zShift n (t + k) % 2 = 0 := fun k => by
    have := hcon k; omega
  have hpow : ∀ k, 2 ^ k * zShift n (t + k) = 3 ^ k * zShift n t := by
    intro k
    induction k with
    | zero => simp
    | succ k ih =>
      have := zShift_step_even n (t + k) (hev k)
      calc 2 ^ (k + 1) * zShift n (t + (k + 1))
          = 2 ^ k * (2 * zShift n (t + k + 1)) := by ring_nf
        _ = 3 ^ (k + 1) * zShift n t := by rw [this]; calc 2 ^ k * (3 * zShift n (t + k)) = 3 * (2 ^ k * zShift n (t + k)) := by ring
          _ = _ := by rw [ih]; ring
  have hdvd : 2 ^ zShift n t ∣ zShift n t := by
    have h1 : 2 ^ zShift n t ∣ 3 ^ zShift n t * zShift n t :=
      ⟨_, (hpow (zShift n t)).symm⟩
    exact (Nat.Coprime.pow _ _ (by norm_num : Nat.Coprime 2 3)).dvd_of_dvd_mul_left h1
  have hpos : 0 < zShift n t := by have := two_le_zShift hn t; omega
  have := Nat.le_of_dvd hpos hdvd
  exact absurd this (not_le.mpr (Nat.lt_two_pow_self))

theorem mu_unbounded_even {n : ℕ} (hn : 0 < n) (h : ∀ C : ℚ, ∃ t, C < mu n t) (C : ℚ) :
    ∃ t, Even (collatzT^[t] n) ∧ C < mu n t := by
  obtain ⟨t0, ht0⟩ := h C
  have hex := exists_odd_zShift hn t0
  obtain ⟨k, hk, hkmin⟩ : ∃ k, zShift n (t0 + k) % 2 = 1 ∧
      ∀ j < k, ¬ zShift n (t0 + j) % 2 = 1 :=
    ⟨Nat.find hex, Nat.find_spec hex, fun j hj => Nat.find_min hex hj⟩
  have hmono : ∀ j ≤ k, mu n t0 ≤ mu n (t0 + j) := by
    intro j
    induction j with
    | zero => intro _; simp
    | succ j ih =>
      intro hj
      have hev : zShift n (t0 + j) % 2 = 0 := by
        have := hkmin j (by omega)
        omega
      have := ih (by omega)
      rw [← add_assoc, mu_succ_even n _ hev]
      have := mu_pos n (t0 + j)
      linarith
  refine ⟨t0 + k, ?_, lt_of_lt_of_le ht0 (hmono _ le_rfl)⟩
  unfold zShift at hk
  rw [Nat.even_iff]
  omega

theorem claim : statement := by
  intro n hn
  refine ⟨fun t L ht hinj hmax hex hmin => record_bound hn t L ht hinj hmax hex hmin,
    ⟨fun h => ?_, fun h => ?_⟩, fun h C => ?_⟩
  · rintro ⟨C, hC⟩
    obtain ⟨t, ht⟩ := tendsto_imp_mu_unbounded hn h C
    exact absurd (hC ⟨t, rfl⟩) (not_le.mpr ht)
  · apply mu_unbounded_imp_tendsto hn
    intro C
    by_contra hcon
    push Not at hcon
    exact h ⟨C, by rintro _ ⟨t, rfl⟩; exact hcon t⟩
  · exact mu_unbounded_even hn (tendsto_imp_mu_unbounded hn h) C

end Collatz.L9133
